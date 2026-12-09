"""Ask model benchmark: the same 100 gold questions through the real /query
pipeline, with every chat call sent to the model under test. Embeddings stay
on OpenAI text-embedding-3-large in every run, so the vector retrieval step is
identical and only the LLM steps differ.

  python bench.py --select                            # write bench_questions.json
  python bench.py --mode MODE [--limit N]             # sequential (in-process TestClient)
  python bench.py --mode MODE --workers 10            # parallel (local uvicorn server)
  python bench.py --mode gemma --workers 10 --provider CoreWeave   # pin one host

Parallel runs keep a follow-up glued to the question before it (same session,
in order); independent chains run side by side. Accuracy is comparable with a
sequential run; per-question latency is NOT (requests queue for each other).
"""
import argparse, contextvars, io, json, os, random, socket, statistics, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

# The runnable mirror of Ask/ (DuckDB cannot open the Drive path, D6).
BENCH = Path(os.environ.get("ASK_BENCH_DIR", r"C:\dev\odisha-bench"))
SCRATCH = Path(__file__).resolve().parent
# Repo root, read only for Insights/.env (OPENROUTER_API_KEY).
ROOT = Path(os.environ.get("ASK_BENCH_ROOT",
                          r"I:\My Drive\ASC Lab\LMIC AI Code repo\Odisha_PRDW"))
os.chdir(BENCH)
sys.path.insert(0, str(BENCH))
os.environ.setdefault("DB_ENGINE", "duckdb_file")
os.environ.setdefault("DB_PATH", "data/panchayat_1.duckdb")
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

OPENROUTER_MODELS = {"gemma": "google/gemma-4-31b-it",
                     "gemma26": "google/gemma-4-26b-a4b-it",
                     "gptoss": "openai/gpt-oss-120b",
                     "nemoultra": "nvidia/nemotron-3-ultra-550b-a55b",
                     "nemosuper": "nvidia/nemotron-3-super-120b-a12b",
                     "dsflash": "deepseek/deepseek-v4.1-flash",
                     "glmflash": "z-ai/glm-5.3-flash",
                     "gemini": "google/gemini-3.8-flash",
                     "sonnet": "anthropic/claude-sonnet-5",
                     "haiku": "anthropic/claude-haiku-4.5",
                     "geminilite": "google/gemini-3.5-flash-lite"}
OPENAI_MODELS = {"luna": "gpt-5.6-luna"}      # reasoning models, called like gpt-5.4-mini
# Sarvam Token Factory (https://api.sarvam.ai/v2, OpenAI-compatible). The key
# must go in the `api-subscription-key` header: a Bearer token alone is
# rejected (tested 2026-11-25), despite the docs. Sarvam does not say what
# precision it serves at, and returns no per-call cost, so cost is computed
# from tokens at the list price (INR per 1M: input, cached input, output).
SARVAM_MODELS = {"sgemma": "gemma4", "s105b": "sarvam-105b", "s105bthink": "sarvam-105b"}
# JSON MODE SWITCHES OFF SARVAM-105B'S THINKING. With response_format
# json_object it returns 0 reasoning tokens at ANY reasoning_effort (tested
# 2026-11-25: 923 reasoning tokens without it, 0 with it at "low" and "high").
# s105b runs it as Ask would call it (JSON mode, so no thinking); s105bthink
# drops response_format so it thinks -- pair it with --reasoning-budget 4000,
# or the rerank call's 500-token cap cuts the thinking off.
SARVAM_NO_JSON_MODE = {"s105bthink"}
SARVAM_PRICE_INR = {"gemma4": (35.0, 10.0, 90.0),
                    "sarvam-105b": (10.0, 0.25, 25.0)}   # introductory, to end-2026
# sarvam-105b thinks by default (effort "low"), so it takes Ask's reasoning
# branch: max_completion_tokens + reasoning_effort "low", like gpt-5.4-mini.
REASONING_SARVAM = {"s105b", "s105bthink"}
DROP_RESPONSE_FORMAT = False   # set by configure() for SARVAM_NO_JSON_MODE
SARVAM_STOP_INR = 150.0   # stop-floor: abort the run once spend passes this
# OpenRouter models that MUST take the reasoning branch. gpt-oss-120b reasons by
# default: on the plain temperature-0/max_tokens path it spent the whole 500-token
# budget thinking and returned EMPTY content (finish_reason="length") — the F1
# failure shape. On the reasoning branch it gets reasoning_effort "low", exactly
# what gpt-5.4-mini gets, and answers in ~3 s.
REASONING_OPENROUTER = {"gptoss", "nemoultra", "nemosuper", "glmflash", "dsflash",
                        "sonnet"}
# sonnet does not accept `temperature` at all on OpenRouter, so the plain
# branch is not merely worse for it, it is wrong. gemini spent 319 thinking
# tokens on the plain branch and 0 on this one.
# dsflash was added after the fact: a one-prompt probe showed 0 thinking tokens,
# but over 100 real questions it truncated 16 calls to EMPTY content on the plain
# path. A probe on one short prompt does not establish that a model never reasons.
PROVIDER = None          # --provider: pin OpenRouter to one host
QUANTIZATION = None      # --quantization: and pin the precision it serves
# --reasoning-budget: floor for max_completion_tokens on the reasoning branch.
# The code's 500 (rerank) / 2000 (extraction) were sized against gpt-5.4-mini at
# effort "low". A model that thinks more verbosely hits the ceiling and returns
# finish_reason="length" with NO content, which the router reads as a failed
# step -- not a wrong answer, a missing one. Nemotron 3 Super truncated 38 calls
# in 100 questions at the stock budget.
REASONING_BUDGET = None
# --temperature: force this temperature on every chat call, on either branch.
# NOT universal: claude-sonnet-5 does not accept `temperature` at all through
# OpenRouter, and Anthropic models reject temperature != 1 while extended
# thinking is on, so a temperature-0 run of a Claude model must stay on the
# plain branch. haiku-4.5, gemini-3.8-flash and gemini-3.5-flash-lite all list
# `temperature` as supported.
TEMPERATURE = None
QFILE = SCRATCH / "bench_questions.json"

# Which question a chat call belongs to. Set per request by the parallel
# runner's middleware; FastAPI runs the sync endpoint in a worker thread with
# a copy of the request's context, so the value reaches the chat wrapper.
CURRENT_N = contextvars.ContextVar("bench_n", default=None)


# -- question selection ------------------------------------------------------
def units_of(specs):
    """Follow-up rows (session == "prev") glued to the row before them."""
    units = []
    for s in specs:
        if s.get("session") == "prev" and units:
            units[-1].append(s)
        else:
            units.append([s])
    return units


def select(n=100, seed=7):
    """Stratified sample of the gold set; follow-up chains sampled as units."""
    specs = json.loads((BENCH / "eval_questions_full.json").read_text(encoding="utf-8"))
    units = units_of(specs)
    strata = {}
    for u in units:
        key = ("followup_chain",) if len(u) > 1 else (u[0]["case_type"], u[0]["lang"])
        strata.setdefault(key, []).append(u)
    rng, frac = random.Random(seed), n / len(specs)
    chosen = []
    for key in sorted(strata):
        pool = strata[key][:]
        rng.shuffle(pool)
        quota, got = round(frac * sum(len(u) for u in pool)), 0
        for u in pool:
            if got >= quota:
                break
            chosen.append(u)
            got += len(u)
    ids = {id(u) for u in chosen}
    rest = [u for u in units if id(u) not in ids]
    rng.shuffle(rest)
    total = sum(len(u) for u in chosen)
    while total < n:
        u = next((x for x in rest if len(x) <= n - total), None)
        if u is None:
            break
        rest.remove(u)
        chosen.append(u)
        total += len(u)
    while total > n:
        u = next(x for x in reversed(chosen)
                 if len(x) == 1 and x[0]["case_type"] == "standard")
        chosen = [c for c in chosen if c is not u]
        total -= 1
    order = {s["n"]: i for i, s in enumerate(specs)}
    rows = [s for u in sorted(chosen, key=lambda u: order[u[0]["n"]]) for s in u]
    QFILE.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(f"wrote {QFILE} ({len(rows)} questions out of {len(specs)})")
    print(" case_type:", dict(Counter(r["case_type"] for r in rows)))
    print(" lang:     ", dict(Counter(r["lang"] for r in rows)))


# -- the chat wrapper (same for every run) -----------------------------------
def _env(path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


class Completions:
    """Retries transport errors (3 tries), logs latency/provider per call, and
    lifts the non-reasoning max_tokens caps (80/200/250) to the budgets the
    reasoning path gets (500/2000/500) so an answer is never cut short by a
    limit that was sized for a different code path."""

    def __init__(self, backend, log, provider=None, quantization=None):
        self.backend, self.log, self.provider = backend, log, provider
        self.quantization = quantization

    def create(self, **kw):
        if "max_tokens" in kw:
            kw["max_tokens"] = 2000 if kw["max_tokens"] == 200 else max(kw["max_tokens"], 500)
        if REASONING_BUDGET:
            # Applies to BOTH branches: a plain-branch model that thinks (gemini
            # spent 319 thinking tokens on one short prompt) truncates against
            # the stock 500/2000 just as a reasoning-branch one does.
            for field in ("max_completion_tokens", "max_tokens"):
                if field in kw:
                    kw[field] = max(kw[field], REASONING_BUDGET)
        if TEMPERATURE is not None:
            kw["temperature"] = TEMPERATURE
        if DROP_RESPONSE_FORMAT:
            kw.pop("response_format", None)
        if self.provider:
            # Pin OpenRouter to ONE host. Some hosts serve the same model badly:
            # ModelRun returns {"query_id":-0} for the template-picking prompt,
            # which the router reads as no_match. Fallbacks off, so a pinned run
            # is really that host; the retry loop below covers a transient miss.
            #
            # A HOST IS NOT A PRECISION. DeepInfra serves this model at fp4 and
            # at fp8, so pinning the name alone leaves the measurement free to
            # land on either — which is the very confound this flag exists to
            # remove. `--quantization` pins the second half.
            pref = {"order": [self.provider], "allow_fallbacks": False}
            if self.quantization:
                pref["quantizations"] = [self.quantization]
            kw.setdefault("extra_body", {})["provider"] = pref
        n, last = CURRENT_N.get(), None
        for attempt in range(3):
            t0 = time.time()
            try:
                r = self.backend.chat.completions.create(**kw)
                extra = getattr(r, "model_extra", None) or {}
                ch = r.choices[0] if r.choices else None
                # FENCE SHIM. claude-haiku-4.5 ignores response_format and wraps
                # its JSON in a ```json fence, which json.loads rejects -- every
                # call would fail for a formatting reason, not a reasoning one.
                # Ask would need the same two lines to use such a model; the
                # counter says how often it was needed.
                fenced = False
                if ch is not None and (ch.message.content or "").lstrip().startswith("```"):
                    body = (ch.message.content or "").strip()
                    body = body.split("```", 2)[1] if body.count("```") >= 2 else body.strip("`")
                    if body.lower().startswith("json"):
                        body = body[4:]
                    try:
                        ch.message.content = body.strip()
                        fenced = True
                    except Exception:
                        pass
                entry = {"n": n, "s": round(time.time() - t0, 2), "attempt": attempt,
                         "provider": extra.get("provider"), "fenced": fenced,
                         "finish": getattr(ch, "finish_reason", None),
                         "empty": not (ch and (ch.message.content or "").strip()),
                         "cost": getattr(r.usage, "cost", None) if r.usage else None}
                if os.environ.get("BENCH_DUMP"):   # debug: keep the raw reply
                    entry["content"] = (ch.message.content or "")[:600] if ch else None
                    entry["reasoning"] = (getattr(ch.message, "reasoning_content", None)
                                          or (ch.message.model_extra or {}).get("reasoning_content")
                                          or "")[:300] if ch else None
                    entry["kw"] = {k: v for k, v in kw.items() if k != "messages"}
                price = SARVAM_PRICE_INR.get(kw.get("model"))
                if price and r.usage:
                    cached = getattr(getattr(r.usage, "prompt_tokens_details", None),
                                     "cached_tokens", 0) or 0
                    entry["provider"] = "Sarvam"
                    entry["cost_inr"] = ((r.usage.prompt_tokens - cached) * price[0]
                                         + cached * price[1]
                                         + r.usage.completion_tokens * price[2]) / 1e6
                self.log.append(entry)
                spent = sum(c.get("cost_inr") or 0 for c in self.log)
                if spent > SARVAM_STOP_INR:
                    raise SystemExit(f"STOP-FLOOR: Sarvam spend Rs {spent:.2f} "
                                     f"passed Rs {SARVAM_STOP_INR}")
                return r
            except Exception as ex:          # transport / HTTP errors only
                last = ex
                self.log.append({"n": n, "s": round(time.time() - t0, 2), "attempt": attempt,
                                 "error": f"{type(ex).__name__}: {str(ex)[:160]}"})
                # BACKOFF ON 429, because an instant retry cannot clear a
                # per-MINUTE cap. OpenRouter meters some models on shared
                # capacity (glm-5.3-flash: 20 requests/min for the whole
                # account), so a burst of workers exhausts it and three
                # immediate retries simply fail three times.
                if "429" in str(ex) or "RateLimit" in type(ex).__name__:
                    time.sleep(5 * (attempt + 1))
        raise last


class Hybrid:
    """Embeddings from the real OpenAI client; chat from `chat_backend`."""

    def __init__(self, oai, chat_backend, log, provider=None, quantization=None):
        self._oai = oai
        self.embeddings = oai.embeddings
        self.chat = SimpleNamespace(
            completions=Completions(chat_backend, log, provider, quantization))

    def __getattr__(self, name):
        return getattr(self._oai, name)


def use_model(model, reasoning=False):
    """Point every chat call site at `model`. The modules import the model names
    by value, so each module's own binding is patched. A non-reasoning model
    goes down the code's temperature-0/max_tokens branch; a reasoning model is
    added to REASONING_MODELS (one shared set object) so it gets exactly the
    gpt-5.4-mini treatment: max_completion_tokens + reasoning_effort "low"."""
    import query_router.config as c
    import query_router.reranker as rr
    import query_router.followup_classifier as fc
    import query_router.entity_extractor as ee
    import query_router.intent_classifier as ic
    for mod, names in ((c, ("ABSTRACTION_MODEL", "EXTRACTION_MODEL", "RERANK_MODEL")),
                       (rr, ("RERANK_MODEL",)), (fc, ("RERANK_MODEL",)),
                       (ee, ("EXTRACTION_MODEL",)), (ic, ("ABSTRACTION_MODEL",))):
        for name in names:
            if hasattr(mod, name):
                setattr(mod, name, model)
    if reasoning:
        c.REASONING_MODELS.add(model)


# -- Sarvam Prism as the template picker --------------------------------------
# Prism (POST /v2/systemone) is a decision model: no text out, one probability
# per option. It replaces ONLY rerank(); entity extraction and follow-up
# classification stay on Sarvam gemma4, so `prism` differs from `sgemma` in the
# template pick alone. Options = the candidates, described exactly as Ask's
# reranker lists them, plus a "no_match" option. Prism's top option is taken
# as-is (no threshold); on no_match the next three by probability become the
# near-miss chips. Every probability is logged so a threshold can be studied
# afterwards without another run. Billed on input tokens only, Rs 4 / 1M.
PRISM_PRICE_INR = 4.0
PRISM_NO_MATCH = ("None of the candidates can answer the user's question exactly, "
                  "or the question is off-topic for this database.")


DECISION_MODEL = "prism"   # set by configure(): "prism" or "msdecision"


def _decision_backend():
    """(model id, url, headers, label) for the decision model under test.
    Both speak the same schema: state + questions{type: choice, criteria}."""
    if DECISION_MODEL == "msdecision":
        key = _env(ROOT / "Insights" / ".env")["OPENROUTER_API_KEY"]
        return ("microsoft/microsoft-decision-1.1",
                "https://openrouter.ai/api/alpha/decisions",
                {"Authorization": f"Bearer {key}"}, "OpenRouter-MSDecision")
    key = _env(ROOT / "Insights" / ".env")["SARVAM_API_KEY"]
    return ("sarvam-prism", "https://api.sarvam.ai/v2/systemone",
            {"api-subscription-key": key}, "Sarvam-Prism")


def prism_rerank(query, candidates, client, examples=None):
    import httpx
    import query_router.reranker as rr
    if not candidates:
        return "no_match", []
    rr._CALL_COUNT += 1
    options = {}
    for qid, question in candidates:
        line = f"{question}"
        ctx = rr._QID_TO_CONTEXT.get(qid)
        if ctx:
            desc, filters = ctx
            if desc:
                line += f"\n↳ {desc}"
            line += f"\naccepts filters: {filters}"
        if examples and examples.get(qid):
            line += rr._found_by(examples[qid])
        options[qid] = line
    options["no_match"] = PRISM_NO_MATCH
    rules = rr._RERANK_SYS if examples is None else rr._RERANK_SYS_WITH_EXAMPLES
    # Drop the two output-format lines written for a chat model's JSON reply.
    rules = "\n".join(l for l in rules.splitlines()
                      if not l.startswith(("Return ONLY a JSON", "- If NONE of the candidates",
                                           "- If the query is entirely off-topic")))
    rules += ("\n- If NONE of the candidates can answer the query exactly, or the query "
              "is off-topic for this database, choose no_match.")
    model, url, headers, label = _decision_backend()
    body = {"model": model, "state": f'User question: "{query}"',
            "questions": {"pick": {"type": "choice", "instructions": rules,
                                   "criteria": options}}}
    log = client.chat.completions.log
    n = CURRENT_N.get()
    for attempt in range(3):
        t0 = time.time()
        try:
            r = httpx.post(url, json=body, timeout=60, headers=headers)
            r.raise_for_status()
            d = r.json()
            ans = d["answers"]["pick"]
            probs = ans["probabilities"]
            usage = d.get("usage") or {}
            tokens = usage.get("input_tokens", 0)
            entry = {"n": n, "s": round(time.time() - t0, 2), "attempt": attempt,
                     "provider": d.get("provider") or label, "site": "rerank",
                     "finish": "stop", "empty": False, "prism_choice": ans["choice"],
                     "prism_probs": dict(sorted(probs.items(), key=lambda kv: -kv[1])),
                     "prism_input_tokens": tokens}
            if label == "Sarvam-Prism":
                entry["cost_inr"] = tokens * PRISM_PRICE_INR / 1e6
            else:
                entry["cost"] = usage.get("cost")      # OpenRouter USD
            log.append(entry)
            ranked = [q for q, _ in sorted(probs.items(), key=lambda kv: -kv[1])
                      if q != "no_match"]
            if ans["choice"] == "no_match":
                return "no_match", ranked[:3]
            return ans["choice"], []
        except Exception as ex:
            log.append({"n": n, "s": round(time.time() - t0, 2), "attempt": attempt,
                        "provider": label, "site": "rerank",
                        "error": f"{type(ex).__name__}: {str(ex)[:200]} "
                                 f"{getattr(getattr(ex, 'response', None), 'text', '')[:200]}"})
            if "429" in str(ex):
                time.sleep(5 * (attempt + 1))
    return "no_match", []


def configure(mode):
    """(model label, chat backend or None for the app's own OpenAI client)."""
    from openai import OpenAI
    if mode in OPENROUTER_MODELS:
        model = OPENROUTER_MODELS[mode]
        use_model(model, reasoning=mode in REASONING_OPENROUTER)
        key = _env(ROOT / "Insights" / ".env")["OPENROUTER_API_KEY"]
        return model, OpenAI(api_key=key, base_url="https://openrouter.ai/api/v1")
    if mode in ("prism", "msdecision"):
        import query_router.router as router
        global DECISION_MODEL
        DECISION_MODEL = mode
        router.rerank = prism_rerank
        mode = "sgemma"   # everything except the template pick runs on gemma4
    if mode in SARVAM_MODELS:
        model = SARVAM_MODELS[mode]
        use_model(model, reasoning=mode in REASONING_SARVAM)   # gemma4: thinking off
        global DROP_RESPONSE_FORMAT
        DROP_RESPONSE_FORMAT = mode in SARVAM_NO_JSON_MODE
        key = _env(ROOT / "Insights" / ".env")["SARVAM_API_KEY"]
        return model, OpenAI(api_key=key, base_url="https://api.sarvam.ai/v2",
                             default_headers={"api-subscription-key": key})
    if mode in OPENAI_MODELS:
        model = OPENAI_MODELS[mode]
        use_model(model, reasoning=True)
        return model, None
    import query_router.config as c
    return c.RERANK_MODEL, None


# -- records -----------------------------------------------------------------
def base_record(spec):
    rec = {k: spec.get(k) for k in ("n", "q", "gold", "lang", "case_type", "bracket")}
    rec.update(acc=spec.get("acc", []), partial=spec.get("partial", False),
               excluded=spec.get("excluded", False))
    if spec.get("expected_clarification"):
        rec["expected_clarification"] = spec["expected_clarification"]
    return rec


def fill_record(rec, resp):
    if resp.status_code != 200:
        rec["error"] = f"HTTP {resp.status_code}: {resp.text[:300]}"
        return
    d = resp.json()
    rows = d.get("result")
    clar = d.get("clarification")
    rec.update(
        tier=d.get("tier"), query_id=d.get("query_id"),
        answer=(d.get("answer") or "")[:400], entities=d.get("entities"),
        n_rows=None if rows is None else len(rows),
        rows_sample=None if rows is None else rows[:3],
        date_range=d.get("date_range"),
        clarification=({"reason": clar.get("reason"),
                        "prompt": (clar.get("prompt") or "")[:200],
                        "options": [{k: v for k, v in (o or {}).items()
                                     if k in ("label", "query", "query_id", "message")}
                                    for o in (clar.get("options") or [])]}
                       if clar else None))


def payload_for(spec, sid):
    """(payload, session id). A follow-up reuses `sid`; anything else starts fresh."""
    if spec.get("session") == "prev" and sid:
        return {"message": spec["q"], "session_id": sid}, sid
    sid = str(uuid4())
    return {"message": spec["q"], "session_id": sid, "reset_context": True}, sid


def write_outputs(tag, mode, model, records, call_log, extra=None):
    from query_router.llm_usage import meter
    out_path = SCRATCH / f"results_{tag}.jsonl"
    out_path.write_text("".join(json.dumps(r, ensure_ascii=False, default=str) + "\n"
                                for r in records), encoding="utf-8")
    lat = [c["s"] for c in call_log if "error" not in c]
    summary = {
        "mode": mode, "model": model, "questions": len(records),
        "verdicts": {v: sum(r["verdict"] == v for r in records)
                     for v in sorted({r["verdict"] for r in records})},
        "wall_s_median": statistics.median(r["wall_s"] for r in records),
        "wall_s_p90": sorted(r["wall_s"] for r in records)[int(0.9 * (len(records) - 1))],
        "wall_s_total": round(sum(r["wall_s"] for r in records), 1),
        "chat_calls": len(lat), "chat_call_s_median": statistics.median(lat) if lat else None,
        "transport_errors": sum("error" in c for c in call_log),
        "empty_responses": sum(c.get("empty", False) for c in call_log),
        "truncated": sum(c.get("finish") == "length" for c in call_log),
        "fenced_replies_unwrapped": sum(c.get("fenced", False) for c in call_log),
        "providers": {p: sum(c.get("provider") == p for c in call_log)
                      for p in {c.get("provider") for c in call_log if "error" not in c}},
        "openrouter_cost_usd": round(sum(c.get("cost") or 0 for c in call_log), 5),
        "sarvam_cost_inr": round(sum(c.get("cost_inr") or 0 for c in call_log), 3),
        **(extra or {}),
        "usage": meter().snapshot(),
    }
    (SCRATCH / f"summary_{tag}.json").write_text(json.dumps(summary, indent=1, default=str),
                                                  encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "usage"}, indent=1, default=str))
    print(meter().report(f"{tag}: token spend"))


def load_questions(limit):
    questions = json.loads(QFILE.read_text(encoding="utf-8"))
    return questions[:limit] if limit else questions


# -- sequential replay (in-process TestClient) -------------------------------
def run(mode, limit=None):
    from fastapi.testclient import TestClient
    import main
    from query_router.llm_usage import meter
    from grade_full_eval import grade

    questions = load_questions(limit)
    tag = (mode + (f"_{PROVIDER}" if PROVIDER else "")
           + (f"_{QUANTIZATION}" if QUANTIZATION else "")
           + (f"_rb{REASONING_BUDGET}" if REASONING_BUDGET else "")
           + (f"_t{TEMPERATURE:g}" if TEMPERATURE is not None else "")
           + (f"_smoke{limit}" if limit else ""))
    model, backend = configure(mode)
    call_log = []
    meter().reset()
    records = []
    with TestClient(main.app) as client:
        real = main._openai_client
        main._openai_client = Hybrid(real, backend or real, call_log, PROVIDER, QUANTIZATION)
        sid = None
        for i, spec in enumerate(questions, 1):
            payload, sid = payload_for(spec, sid)
            rec = base_record(spec)
            n_calls0 = len(call_log)
            t0 = time.time()
            try:
                fill_record(rec, client.post("/query", json=payload, timeout=180))
            except Exception as ex:
                rec["error"] = f"{type(ex).__name__}: {ex}"
            rec["wall_s"] = round(time.time() - t0, 2)
            rec["llm_calls"] = call_log[n_calls0:]
            rec["verdict"] = grade(dict(rec))
            records.append(rec)
            print(f"[{i:>3}/{len(questions)}] {rec['verdict']:<20} {rec['wall_s']:>6.1f}s "
                  f"{(rec.get('query_id') or rec.get('tier') or '-')!s:<10} {spec['q'][:60]}",
                  flush=True)
    write_outputs(tag, mode, model, records, call_log)


# -- parallel replay (local uvicorn server, N worker threads) ----------------
def run_parallel(mode, workers, limit=None):
    import httpx
    import uvicorn
    import main
    from query_router.llm_usage import meter
    from grade_full_eval import grade

    questions = load_questions(limit)
    tag = (f"{mode}_par{workers}" + (f"_{PROVIDER}" if PROVIDER else "")
           + (f"_{QUANTIZATION}" if QUANTIZATION else "")
           + (f"_rb{REASONING_BUDGET}" if REASONING_BUDGET else "")
           + (f"_t{TEMPERATURE:g}" if TEMPERATURE is not None else "")
           + (f"_smoke{limit}" if limit else ""))
    model, backend = configure(mode)
    call_log = []

    class TagRequests:
        """Pure ASGI middleware: X-Bench-N header -> CURRENT_N for this request."""

        def __init__(self, app):
            self.app = app

        async def __call__(self, scope, receive, send):
            if scope["type"] == "http":
                value = dict(scope.get("headers") or []).get(b"x-bench-n")
                if value:
                    CURRENT_N.set(int(value))
            await self.app(scope, receive, send)

    main.app.add_middleware(TagRequests)

    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(main.app, host="127.0.0.1", port=port,
                                           log_level="warning"))
    server.install_signal_handlers = lambda: None    # not the main thread
    threading.Thread(target=server.run, daemon=True).start()
    t_wait = time.time()
    while not server.started:
        if time.time() - t_wait > 600:
            raise RuntimeError("local server did not start within 10 minutes")
        time.sleep(0.2)
    real = main._openai_client
    main._openai_client = Hybrid(real, backend or real, call_log, PROVIDER, QUANTIZATION)
    meter().reset()

    units = units_of(questions)
    records, lock, done = {}, threading.Lock(), [0]
    # STREAMED PER QUESTION, because a run that dies half way through has still
    # SPENT the money for the questions it finished. A claude-sonnet-5 run was
    # killed by OpenRouter's in-flight credit limit after ~$1.11 of answers and
    # left nothing on disk, because results were only written at the end.
    partial_path = SCRATCH / f"partial_{tag}.jsonl"
    partial = partial_path.open("w", encoding="utf-8")

    def run_unit(unit):
        with httpx.Client(base_url=f"http://127.0.0.1:{port}", timeout=300) as http:
            sid = None
            for spec in unit:
                payload, sid = payload_for(spec, sid)
                rec = base_record(spec)
                t0 = time.time()
                try:
                    fill_record(rec, http.post("/query", json=payload,
                                               headers={"x-bench-n": str(spec["n"])}))
                except Exception as ex:
                    rec["error"] = f"{type(ex).__name__}: {ex}"
                rec["wall_s"] = round(time.time() - t0, 2)
                with lock:
                    records[spec["n"]] = rec
                    partial.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
                    partial.flush()
                    done[0] += 1
                    print(f"[{done[0]:>3}/{len(questions)}] #{spec['n']} {rec['wall_s']:>6.1f}s "
                          f"{(rec.get('query_id') or rec.get('tier') or rec.get('error', '-'))!s:<12} "
                          f"{spec['q'][:55]}", flush=True)

    print(f"running {len(questions)} questions as {len(units)} independent units, "
          f"{workers} at a time" + (f", pinned to {PROVIDER}" if PROVIDER else ""))
    t_run = time.time()
    try:
        with ThreadPoolExecutor(workers) as pool:
            list(pool.map(run_unit, units))
    except BaseException as ex:
        print(f"\nRUN INTERRUPTED ({type(ex).__name__}: {str(ex)[:120]}) — "
              f"grading the {len(records)} questions that completed; "
              f"per-question records are in {partial_path.name}", flush=True)
    run_wall = round(time.time() - t_run, 1)
    partial.close()
    server.should_exit = True

    by_n = {}
    for c in call_log:
        by_n.setdefault(c.get("n"), []).append(c)
    ordered = []
    for spec in questions:
        rec = records.get(spec["n"])
        if rec is None:
            continue                      # never ran (interrupted run)
        rec["llm_calls"] = by_n.get(spec["n"], [])
        rec["verdict"] = grade(dict(rec))
        ordered.append(rec)
    print(f"\nwhole run took {run_wall}s; untagged chat calls: {len(by_n.get(None, []))}")
    write_outputs(tag, mode, model, ordered, call_log,
                  extra={"workers": workers, "run_wall_s": run_wall, "provider_pin": PROVIDER,
                         "quantization_pin": QUANTIZATION,
                         "untagged_calls": len(by_n.get(None, []))})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--select", action="store_true")
    ap.add_argument("--mode", choices=("openai", *OPENROUTER_MODELS, *OPENAI_MODELS,
                                       *SARVAM_MODELS, "prism", "msdecision"))
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, help="run in parallel on a local server")
    ap.add_argument("--provider", help="pin OpenRouter to one host, e.g. CoreWeave")
    ap.add_argument("--temperature", type=float,
                    help="force this temperature on every chat call")
    ap.add_argument("--reasoning-budget", type=int,
                    help="floor for max_completion_tokens on the reasoning branch")
    ap.add_argument("--quantization",
                    help="and pin the precision that host serves, e.g. fp8")
    a = ap.parse_args()
    PROVIDER, QUANTIZATION = a.provider, a.quantization
    REASONING_BUDGET, TEMPERATURE = a.reasoning_budget, a.temperature
    if a.select:
        select()
    elif a.workers:
        run_parallel(a.mode, a.workers, a.limit)
    else:
        run(a.mode, a.limit)
