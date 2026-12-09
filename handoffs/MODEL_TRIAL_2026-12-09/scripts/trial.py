"""Three-question trial, 9 Dec 2026: Gemma 4 31B, Haiku 5.5, DeepSeek V4.1 Flash 1017
as the Discover chat's judge and writer. Adapted from
handoffs/MODEL_TRIAL_2026-11-25/scripts/pm_sub_trial.py (same router, same floor).

    python trial.py pools                         # freeze today's candidate lists (3 query embeddings)
    python trial.py ping   <model> [...]
    python trial.py judge      <label> <model>    # every model judges the SAME frozen list
    python trial.py writer     <label> <model>    # writes from gpt-6.2-sol's held picks
    python trial.py writer-own <label> <model>    # writes from judge/<label>'s own picks

Runs the project's own code from the mirror, unchanged; no repo file is written.
Env: PM_REASONING, PM_PROVIDER (JSON for OpenRouter), PM_FLOOR (USD, default 2.5).
"""
import json, os, sys, threading, time, urllib.request
from pathlib import Path

MIRROR = r"C:\dev\odisha-d19"
OUT = Path(r"C:\dev\odisha-trial-1209")
QUESTIONS = ["L06", "T03", "TWO-03"]
role = sys.argv[1]
label = sys.argv[2] if role not in ("ping", "pools") else role
RUN_DIR = OUT / role / label
RUN_DIR.mkdir(parents=True, exist_ok=True)
os.environ["DISCOVERCHAT_LOG_DIR"] = str(RUN_DIR / "logs")
sys.path.insert(0, MIRROR)
os.chdir(MIRROR)

from DiscoverChat import config, llm  # noqa: E402

llm._load_env()
from openai import OpenAI  # noqa: E402

_KEY = os.environ["OPENROUTER_API_KEY"]
_or = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=_KEY, timeout=420, max_retries=0)
_lock = threading.Lock()
SPEND = RUN_DIR / "router_calls.jsonl"
REASONING = json.loads(os.environ["PM_REASONING"]) if os.environ.get("PM_REASONING") else None
PROVIDER = json.loads(os.environ["PM_PROVIDER"]) if os.environ.get("PM_PROVIDER") else None
FLOOR = float(os.environ.get("PM_FLOOR", "2.5"))


def remaining() -> float:
    req = urllib.request.Request("https://openrouter.ai/api/v1/credits",
                                 headers={"Authorization": "Bearer " + _KEY})
    d = json.load(urllib.request.urlopen(req, timeout=30))["data"]
    return d["total_credits"] - d["total_usage"]


def guard():
    try:
        left = remaining()
    except Exception:
        return
    if left < FLOOR:
        print(f"STOP: only ${left:.2f} left (floor ${FLOOR}); run ended.", flush=True)
        os._exit(3)


class _Completions:
    def create(self, *, model, messages, max_completion_tokens=None, **kw):
        if "/" not in model:
            raise RuntimeError(f"{model}: GPT models go through the OpenAI key; not run here")
        last = None
        for attempt in range(1, 6):
            started = time.time()
            try:
                guard()
                body = {"usage": {"include": True}}
                if REASONING is not None:
                    body["reasoning"] = REASONING
                if PROVIDER is not None:
                    body["provider"] = PROVIDER
                resp = _or.chat.completions.create(model=model, messages=messages,
                                                   max_tokens=max_completion_tokens,
                                                   extra_body=body, **kw)
                if not getattr(resp, "choices", None) or resp.usage is None:
                    raise RuntimeError("reply with no choices or no usage: "
                                       + str(getattr(resp, "error", ""))[:200])
                u = resp.usage
                extra = getattr(u, "model_extra", None) or {}
                cdet = extra.get("completion_tokens_details") or {}
                rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": model,
                       "attempt": attempt, "seconds": round(time.time() - started, 1),
                       "prompt_tokens": u.prompt_tokens, "completion_tokens": u.completion_tokens,
                       "reasoning_tokens": (cdet or {}).get("reasoning_tokens"),
                       "cost": extra.get("cost", getattr(u, "cost", None)),
                       "provider": getattr(resp, "provider", None)
                       or (getattr(resp, "model_extra", None) or {}).get("provider"),
                       "finish_reason": resp.choices[0].finish_reason}
                with _lock, open(SPEND, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec) + "\n")
                return resp
            except Exception as exc:
                last = exc
                with _lock, open(SPEND, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": model,
                                         "attempt": attempt,
                                         "error": f"{type(exc).__name__}: {str(exc)[:300]}"}) + "\n")
                time.sleep(min(60, 6 * attempt))
        raise last


class _Chat:
    completions = _Completions()


class _Router:
    chat = _Chat()


_real_client = llm.client          # embeddings keep their own client
llm.client = lambda: _Router()


def held_entries():
    from DiscoverChat.experiments import held_picks
    held = held_picks.load_held()
    return held, {e["id"]: e for e in held["entries"]}


def pools():
    from DiscoverChat.retrieval import Retriever
    from DiscoverChat import corpus as corpus_mod
    corpus = corpus_mod.load()
    retriever = Retriever()
    _, by_id = held_entries()
    out = {}
    for qid in QUESTIONS:
        q = by_id[qid]["question"]
        pooled = retriever.pool(q)
        ids = [h.finding.id for h in pooled.hits]
        sol = [f["id"] for f in by_id[qid]["findings"]]
        out[qid] = {"question": q, "pool_ids": ids,
                    "sol_held_picks": sol,
                    "sol_picks_in_today_pool": [i for i in sol if i in set(ids)]}
        print(f"{qid}: pool {len(ids)}; sol's {len(sol)} held picks, "
              f"{len(out[qid]['sol_picks_in_today_pool'])} of them in today's pool")
    (OUT / "pools.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


def ping():
    for model in sys.argv[2:]:
        try:
            rec = llm.call(model, "Reply with the single word: ready", 2000, "ping")
            print(f"{model:40} ok {rec['seconds']:5.1f}s out={rec['response_text'].strip()[:30]!r}")
        except Exception as exc:
            print(f"{model:40} FAILED {type(exc).__name__}: {str(exc)[:200]}")


def judge_run(model):
    from concurrent.futures import ThreadPoolExecutor
    from DiscoverChat import corpus as corpus_mod, judge
    config.JUDGE_MODEL = model
    corpus = corpus_mod.load()
    frozen = json.load(open(OUT / "pools.json", encoding="utf-8"))

    def one(qid):
        p = frozen[qid]
        findings = [corpus.get(i) for i in p["pool_ids"]]
        started = time.time()
        sel = judge.select(p["question"], findings, corpus_size=len(corpus),
                           turn_id=f"trial1209-{label}-{qid}")
        keep = set(sel.kept_ids)
        handed = [i for i in p["pool_ids"] if i in keep][:config.ANSWER_CAP]   # as _retrieve does
        sol = set(p["sol_picks_in_today_pool"])
        print(f"  {qid:7} kept {len(sel.kept_ids):>2} [{sel.source}] "
              f"shared with sol {len(keep & sol)}/{len(sol)}  {time.time() - started:5.1f}s", flush=True)
        return {"id": qid, "question": p["question"], "source": sel.source,
                "kept": sel.kept_ids, "handed_to_writer": handed,
                "made_up_ids": [i for i in sel.kept_ids if i not in set(p["pool_ids"])],
                "shared_with_sol": sorted(keep & sol), "seconds": round(time.time() - started, 1),
                "judge": sel.as_dict()}

    with ThreadPoolExecutor(3) as ex:
        rows = list(ex.map(one, QUESTIONS))
    (RUN_DIR / "judge.json").write_text(json.dumps(
        {"model": model, "reasoning": REASONING, "provider": PROVIDER,
         "judge_prompt_variant": config.JUDGE_PROMPT_VARIANT, "questions": rows}, indent=1),
        encoding="utf-8")


def writer_run(model, own: bool):
    from DiscoverChat.experiments import held_picks, run_writer_trial
    from DiscoverChat import corpus as corpus_mod
    only = list(QUESTIONS)
    if own:
        corpus = corpus_mod.load()
        picks = json.load(open(OUT / "judge" / label / "judge.json", encoding="utf-8"))
        mine = {r["id"]: r["handed_to_writer"] for r in picks["questions"]}
        held, _ = held_entries()
        new = []
        for e in held["entries"]:
            if e["id"] in mine:
                e = dict(e)
                e["findings"] = [{"id": i, "kind": "breakdown" if corpus.get(i).is_decomposition else "pattern", "sentence": corpus.get(i).sentence}
                                 for i in mine[e["id"]] if corpus.get(i) is not None]
            new.append(e)
        only = [q for q in QUESTIONS if mine.get(q)]
        print("own picks handed to the writer:", {q: len(mine.get(q) or []) for q in QUESTIONS})
        patched = dict(held, entries=new)
        held_picks.load_held = lambda: patched
    args = ["--label", label, "--model", model, "--sheets", "--workers", "3",
            "--out-dir", str(RUN_DIR), "--only"] + only
    sys.exit(run_writer_trial.main(args))


if role == "pools":
    llm.client = _real_client
    pools()
elif role == "ping":
    ping()
elif role == "judge":
    judge_run(sys.argv[3])
elif role == "writer":
    writer_run(sys.argv[3], own=False)
elif role == "writer-own":
    writer_run(sys.argv[3], own=True)
