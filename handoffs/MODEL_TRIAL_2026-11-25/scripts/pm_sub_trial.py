"""PM trial: what happens if gpt-6.2-sol is replaced by another model.

    python pm_sub_trial.py ping   <model> [<model> ...]
    python pm_sub_trial.py judge  <label> <model> [workers]
    python pm_sub_trial.py writer <label> <model> [workers]

Runs the project's OWN tests, unchanged, from the PM mirror:
  judge  = DiscoverChat/experiments/run_judge_arm.py (61 questions, mechanical gold)
  writer = DiscoverChat/experiments/run_writer_trial.py --sheets (50 held questions)

The only thing this file adds is a router: a model id with a "/" in it goes to
OpenRouter, anything else to OpenAI. No repo file is written or changed; every
output goes under C:\\dev\\odisha-sub-trial. The key is read from the project's
.env and is never printed.

Environment:
  PM_REASONING   JSON sent as OpenRouter's `reasoning` setting, e.g. {"effort":"low"}
  PM_PROVIDER    JSON sent as OpenRouter's `provider` routing setting,
                 e.g. {"quantizations":["fp8","fp16","bf16","fp32","int8"]}
  PM_ONLY        question ids to run (space separated); default all
  PM_FLOOR       stop the run when the account's remaining credit falls under this (USD, default 6)
"""
import json, os, sys, threading, time, urllib.request
from pathlib import Path

MIRROR = r"C:\dev\odisha-d15d-pm"
OUT = Path(r"C:\dev\odisha-sub-trial")
role = sys.argv[1]
label = sys.argv[2] if role != "ping" else "ping"
RUN_DIR = OUT / role / label
RUN_DIR.mkdir(parents=True, exist_ok=True)
os.environ["DISCOVERCHAT_LOG_DIR"] = str(RUN_DIR / "logs")   # read when llm is imported
sys.path.insert(0, MIRROR)
os.chdir(MIRROR)

from DiscoverChat import config, llm  # noqa: E402

llm._load_env()
from openai import OpenAI  # noqa: E402

_KEY = os.environ["OPENROUTER_API_KEY"]
_or = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=_KEY, timeout=420, max_retries=0)
_oa = None
_lock = threading.Lock()
SPEND = RUN_DIR / "router_calls.jsonl"
REASONING = json.loads(os.environ["PM_REASONING"]) if os.environ.get("PM_REASONING") else None
PROVIDER = json.loads(os.environ["PM_PROVIDER"]) if os.environ.get("PM_PROVIDER") else None
ONLY = os.environ.get("PM_ONLY", "").split()
FLOOR = float(os.environ.get("PM_FLOOR", "6"))
_n = 0


def remaining() -> float:
    req = urllib.request.Request("https://openrouter.ai/api/v1/credits",
                                 headers={"Authorization": "Bearer " + _KEY})
    d = json.load(urllib.request.urlopen(req, timeout=30))["data"]
    return d["total_credits"] - d["total_usage"]


def guard():
    """Every 15 calls: stop the whole run if the account is running low."""
    global _n
    with _lock:
        _n += 1
        due = _n % 15 == 1
    if due:
        try:
            left = remaining()
        except Exception:
            return
        if left < FLOOR:
            print(f"STOP: only ${left:.2f} left on the account (floor ${FLOOR}); run ended.", flush=True)
            os._exit(3)


class _Completions:
    def create(self, *, model, messages, max_completion_tokens=None, **kw):
        last = None
        for attempt in range(1, 9):
            started = time.time()
            try:
                if "/" in model:
                    guard()
                    body = {"usage": {"include": True}}
                    if REASONING is not None:
                        body["reasoning"] = REASONING
                    if PROVIDER is not None:
                        body["provider"] = PROVIDER
                    resp = _or.chat.completions.create(
                        model=model, messages=messages,
                        max_tokens=max_completion_tokens, extra_body=body, **kw)
                else:
                    global _oa
                    if _oa is None:
                        _oa = OpenAI()
                    resp = _oa.chat.completions.create(
                        model=model, messages=messages,
                        max_completion_tokens=max_completion_tokens, **kw)
                if not getattr(resp, "choices", None) or resp.usage is None:
                    raise RuntimeError("reply with no choices or no usage: "
                                       + str(getattr(resp, "error", ""))[:200])
                u = resp.usage
                extra = getattr(u, "model_extra", None) or {}
                rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": model,
                       "attempt": attempt, "seconds": round(time.time() - started, 1),
                       "prompt_tokens": u.prompt_tokens,
                       "completion_tokens": u.completion_tokens,
                       "cost": extra.get("cost", getattr(u, "cost", None)),
                       "provider": getattr(resp, "provider", None)
                       or (getattr(resp, "model_extra", None) or {}).get("provider"),
                       "finish_reason": resp.choices[0].finish_reason}
                with _lock, open(SPEND, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec) + "\n")
                return resp
            except Exception as exc:                      # a transport fault is retried,
                last = exc                                # so it is not scored as the model's
                with _lock, open(SPEND, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
                                         "model": model, "attempt": attempt,
                                         "error": f"{type(exc).__name__}: {str(exc)[:300]}"}) + "\n")
                time.sleep(min(60, 6 * attempt))
        raise last


class _Chat:
    completions = _Completions()


class _Router:
    chat = _Chat()


llm.client = lambda: _Router()


def ping():
    for model in sys.argv[2:]:
        try:
            rec = llm.call(model, "Reply with the single word: ready", 2000, "ping")
            print(f"{model:40} ok  {rec['seconds']:5.1f}s  out={rec['response_text'].strip()[:30]!r} "
                  f"usage={rec['usage']}")
        except Exception as exc:
            print(f"{model:40} FAILED {type(exc).__name__}: {str(exc)[:200]}")


def judge_run(model, workers):
    from concurrent.futures import ThreadPoolExecutor
    import numpy as np
    from DiscoverChat import corpus as corpus_mod, judge
    from DiscoverChat.retrieval import Retriever
    from DiscoverChat.experiments import run_judge_arm as arm
    config.JUDGE_MODEL = model
    corpus = corpus_mod.load()
    retriever = Retriever()
    questions = json.load(open(arm.QUESTIONS_PATH, encoding="utf-8"))["questions"]
    cache = OUT / "judge_query_vectors.npz"              # one set of vectors for every model
    qvecs = None
    if cache.exists():
        loaded = np.load(cache)
        if set(loaded.files) == {q["id"] for q in questions}:
            qvecs = {k: loaded[k] for k in loaded.files}
    if qvecs is None:
        qvecs = {}
        for q in questions:
            slots = retriever.extractor.extract(q["text"])
            qvecs[q["id"]] = retriever.embedder.query(slots.expanded)
        np.savez(cache, **qvecs)
    if model == "PREP":
        print("query vectors ready:", len(qvecs)); return
    if ONLY:
        questions = [q for q in questions if q["id"] in ONLY]
    pools = {q["id"]: retriever.pool(q["text"], query_vector=qvecs[q["id"]]) for q in questions}

    def one(q):
        pooled = pools[q["id"]]
        by_id = {h.finding.id: h for h in pooled.hits}
        started = time.time()
        selection = judge.select(q["text"], [h.finding for h in pooled.hits],
                                 corpus_size=len(corpus), turn_id=f"armD-{q['id']}")
        kept_rows = [by_id[i].finding.row for i in selection.kept_ids if i in by_id]
        print(f"  {q['id']:8} pool {len(pooled.hits):>3} -> kept {len(kept_rows):>2} "
              f"[{selection.source}] {time.time() - started:5.1f}s", flush=True)
        return {"id": q["id"], "kind": q["kind"], "text": q["text"],
                "pool": len(pooled.hits),
                "pool_ids": [h.finding.id for h in pooled.hits],
                "kept": selection.kept_ids, "kept_rows": kept_rows,
                "seconds": round(time.time() - started, 1),
                "judge": selection.as_dict()}

    with ThreadPoolExecutor(workers) as pool:
        rows = list(pool.map(one, questions))
    payload = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "judge_model": model, "reasoning": REASONING,
               "judge_prompt_variant": config.JUDGE_PROMPT_VARIANT,
               "judge_prompt_sha256": judge.prompt_sha256(),
               "candidate_floor": config.CANDIDATE_FLOOR, "candidate_pool": config.CANDIDATE_POOL,
               "questions": rows, "metrics": arm.metrics(corpus, questions, rows)}
    (RUN_DIR / "judge_arm_results.json").write_text(json.dumps(payload, indent=1), encoding="utf-8")
    print(json.dumps(payload["metrics"], indent=1)[:1500])


def writer_run(model, workers):
    from DiscoverChat.experiments import run_writer_trial
    args = ["--label", label, "--model", model, "--sheets",
            "--workers", str(workers), "--out-dir", str(RUN_DIR)]
    if ONLY:
        args += ["--only"] + ONLY
    sys.exit(run_writer_trial.main(args))


if role == "ping":
    ping()
elif role == "judge":
    judge_run(sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 6)
elif role == "writer":
    writer_run(sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 6)
