"""Score a stopped run from its saved log. NO model call, no cost.

    python pm_sub_replay.py writer <label> <model>
    python pm_sub_replay.py judge  <label> <model>

Every reply the model gave before the run was stopped is in
C:\\dev\\odisha-sub-trial\\<role>\\<label>\\logs\\calls.jsonl, with its prompt.
This replays the project's own test with those saved replies in place of live
calls. A question whose reply is not in the log (in flight when stopped, or
refused for credit) is listed as NOT RUN and left out of every number.
"""
import atexit, hashlib, json, os, sys, threading, time
from collections import defaultdict, deque
from pathlib import Path
from types import SimpleNamespace

MIRROR = r"C:\dev\odisha-d15d-pm"
OUT = Path(r"C:\dev\odisha-sub-trial")
role, label, model = sys.argv[1], sys.argv[2], sys.argv[3]
SRC = OUT / role / label / "logs" / "calls.jsonl"
RUN_DIR = OUT / ("replay-" + role) / label
RUN_DIR.mkdir(parents=True, exist_ok=True)
os.environ["DISCOVERCHAT_LOG_DIR"] = str(RUN_DIR / "logs")
sys.path.insert(0, MIRROR)
os.chdir(MIRROR)

from DiscoverChat import config, llm  # noqa: E402

saved = defaultdict(deque)
n_saved = 0
for line in open(SRC, encoding="utf-8"):
    r = json.loads(line)
    if r["model"] != model:
        continue
    saved[r["prompt_sha256"]].append(r)
    n_saved += 1
print(f"saved replies of {model}: {n_saved}")

_tl = threading.local()
_lock = threading.Lock()
missing = []


class NotLogged(RuntimeError):
    pass


class _Completions:
    def create(self, *, model, messages, max_completion_tokens=None, **kw):
        sha = hashlib.sha256(messages[0]["content"].encode("utf-8")).hexdigest()
        with _lock:
            rec = saved[sha].popleft() if saved[sha] else None
            if rec is None:
                missing.append(getattr(_tl, "turn_id", None))
        if rec is None:
            raise NotLogged("no saved reply for this prompt")
        u = rec["usage"]
        return SimpleNamespace(
            choices=[SimpleNamespace(finish_reason=rec["finish_reason"],
                                     message=SimpleNamespace(content=rec["response_text"]))],
            usage=SimpleNamespace(prompt_tokens=u["prompt_tokens"],
                                  completion_tokens=u["completion_tokens"],
                                  total_tokens=u["total_tokens"],
                                  completion_tokens_details=SimpleNamespace(
                                      reasoning_tokens=u.get("reasoning_tokens"))))


llm.client = lambda: SimpleNamespace(chat=SimpleNamespace(completions=_Completions()))
_call = llm.call


def call(model, prompt, max_completion, purpose, *, turn_id=None, attempt=None):
    _tl.turn_id = turn_id
    return _call(model, prompt, max_completion, purpose, turn_id=turn_id, attempt=attempt)


llm.call = call
atexit.register(lambda: (RUN_DIR / "not_run.json").write_text(
    json.dumps(sorted({m for m in missing if m})), encoding="utf-8"))

if role == "writer":
    from DiscoverChat.experiments import run_writer_trial
    run_writer_trial.main(["--label", label, "--model", model, "--sheets",
                           "--workers", "1", "--out-dir", str(RUN_DIR)])
else:
    import numpy as np
    from DiscoverChat import corpus as corpus_mod, judge
    from DiscoverChat.retrieval import Retriever
    from DiscoverChat.experiments import run_judge_arm as arm
    config.JUDGE_MODEL = model
    corpus = corpus_mod.load()
    retriever = Retriever()
    questions = json.load(open(arm.QUESTIONS_PATH, encoding="utf-8"))["questions"]
    loaded = np.load(OUT / "judge_query_vectors.npz")
    rows = []
    for q in questions:
        pooled = retriever.pool(q["text"], query_vector=loaded[q["id"]])
        by_id = {h.finding.id: h for h in pooled.hits}
        before = len(missing)
        selection = judge.select(q["text"], [h.finding for h in pooled.hits],
                                 corpus_size=len(corpus), turn_id=f"armD-{q['id']}")
        rows.append({"id": q["id"], "kind": q["kind"], "text": q["text"],
                     "pool": len(pooled.hits),
                     "kept": selection.kept_ids,
                     "kept_rows": [by_id[i].finding.row for i in selection.kept_ids if i in by_id],
                     "not_run": len(missing) > before and selection.source != "judge",
                     "judge": selection.as_dict()})
    done = [r for r in rows if not r["not_run"]]
    ids = {r["id"] for r in done}
    payload = {"judge_model": model, "questions": done,
               "not_run": [r["id"] for r in rows if r["not_run"]],
               "metrics": arm.metrics(corpus, [q for q in questions if q["id"] in ids], done)}
    (RUN_DIR / "judge_arm_results.json").write_text(json.dumps(payload, indent=1), encoding="utf-8")
    print("scored", len(done), "of", len(rows), "| not run:", len(rows) - len(done))
    print(json.dumps(payload["metrics"])[:900])
