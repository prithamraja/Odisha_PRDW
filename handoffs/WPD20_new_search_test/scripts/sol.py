# -*- coding: utf-8 -*-
"""WP-D20, revision 4 on today's model (operator, 2026-12-09: "use today's
LLMs (sol)"): gpt-6.2-sol as round-1 picker and writer, on the OpenAI key,
exactly as the service calls it (DiscoverChat.llm.client(); chat
completions; max_completion_tokens; no reasoning setting, as the service).

Differences from the service's own llm.call, all test-only:
  * every call is also logged to local_only/wpd20/llm_log_sol.jsonl (the
    ledger for this run's USD 4 limit; prompts hold findings, so local);
  * the writer on TWO-01..03 may use the calculator (revision 4 step 8):
    the same calc.py as the Haiku run, through OpenAI function calling.
Price for the limit: USD 2 / 10 per million input / output (operator).
"""
from __future__ import annotations

import hashlib
import json
import threading
import time

from common import OUT

MODEL = "gpt-6.2-sol"
PRICE = (2.0, 10.0)
LOG = OUT / "llm_log_sol.jsonl"
CALC_QUESTIONS = ("TWO-01", "TWO-02", "TWO-03")
MAX_TOOL_ROUNDS = 12
STOP_AT = None      # set by run_arm_r5 --stop-at: refuse a call that could cross it
HEADROOM = 0.16     # USD: the most one writer call here has cost (TWO-01 with the calculator)
_lock = threading.Lock()


def usd(inp: int, out: int) -> float:
    return (inp * PRICE[0] + out * PRICE[1]) / 1e6


def ledger() -> float:
    tot = 0.0
    if LOG.exists():
        for line in LOG.read_text(encoding="utf-8").splitlines():
            u = json.loads(line)["usage"]
            tot += usd(u["prompt_tokens"], u["completion_tokens"])
    return tot


def _tool_spec(tool: dict) -> dict:
    return {"type": "function", "function": {
        "name": tool["name"], "description": tool["description"],
        "parameters": tool["input_schema"]}}


def ask_tools(prompt: str, max_tokens: int, purpose: str, *, turn_id=None,
              attempt=None, tools=None, on_tool=None) -> dict:
    """The calculator turns only. gpt-6.2-sol refuses function tools on chat
    completions while reasoning is on (400: "use /v1/responses or set
    reasoning_effort to 'none'"), so these turns go through the Responses
    endpoint, reasoning left at the model's default as the service leaves
    it. Same record shape as `ask`."""
    from DiscoverChat import llm
    started = time.time()
    items = [{"role": "user", "content": prompt}]
    spec = [{"type": "function", "name": t["name"],
             "description": t["description"],
             "parameters": t["input_schema"]} for t in tools]
    inp = out = reasoning = 0
    rounds = []
    resp = None
    for _ in range(MAX_TOOL_ROUNDS + 1):
        resp = llm.client().responses.create(
            model=MODEL, input=items, tools=spec,
            max_output_tokens=max_tokens)
        u = resp.usage
        inp += u.input_tokens
        out += u.output_tokens
        d = getattr(u, "output_tokens_details", None)
        reasoning += (getattr(d, "reasoning_tokens", 0) or 0) if d else 0
        calls = [o for o in resp.output if o.type == "function_call"]
        if not calls:
            break
        items += [o.model_dump(exclude_none=True) for o in resp.output]
        for c in calls:
            try:
                args = json.loads(c.arguments or "{}")
            except json.JSONDecodeError:
                args = None
            if args is None:
                text, err = "Refused: the arguments were not valid JSON", True
            else:
                text, err = on_tool(c.name, args)
            rounds.append({"input": args, "result": text, "is_error": err})
            items.append({"type": "function_call_output", "call_id": c.call_id,
                          "output": text})
    elapsed = time.time() - started
    finish = "stop"
    if resp.status == "incomplete":
        why = getattr(resp.incomplete_details, "reason", "")
        finish = "length" if why == "max_output_tokens" else str(why)
    record = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "turn_id": turn_id,
        "purpose": purpose, "attempt": attempt, "model": MODEL,
        "endpoint": "responses",
        "max_completion_tokens": max_tokens, "seconds": round(elapsed, 1),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt": prompt, "finish_reason": finish, "stop_reason": finish,
        "response_text": resp.output_text or "", "tool_calls": rounds,
        "usage": {"prompt_tokens": inp, "completion_tokens": out,
                  "total_tokens": inp + out, "reasoning_tokens": reasoning},
    }
    with _lock:
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def ask(prompt: str, max_tokens: int, purpose: str, *, turn_id=None,
        attempt=None, tools=None, on_tool=None) -> dict:
    if tools:
        return ask_tools(prompt, max_tokens, purpose, turn_id=turn_id,
                         attempt=attempt, tools=tools, on_tool=on_tool)
    from DiscoverChat import llm
    started = time.time()
    messages = [{"role": "user", "content": prompt}]
    inp = out = 0
    reasoning = 0
    rounds = []
    resp = None
    for _ in range(MAX_TOOL_ROUNDS + 1):
        kw = dict(model=MODEL, messages=messages,
                  max_completion_tokens=max_tokens)
        if tools:
            kw["tools"] = [_tool_spec(t) for t in tools]
        resp = llm.client().chat.completions.create(**kw)
        u = resp.usage
        inp += u.prompt_tokens
        out += u.completion_tokens
        d = getattr(u, "completion_tokens_details", None)
        reasoning += (getattr(d, "reasoning_tokens", 0) or 0) if d else 0
        msg = resp.choices[0].message
        if not (tools and msg.tool_calls):
            break
        messages.append({"role": "assistant", "content": msg.content,
                         "tool_calls": [tc.model_dump() for tc in msg.tool_calls]})
        for tc in msg.tool_calls:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = None
            if args is None:
                text, err = "Refused: the arguments were not valid JSON", True
            else:
                text, err = on_tool(tc.function.name, args)
            rounds.append({"input": args, "result": text, "is_error": err})
            messages.append({"role": "tool", "tool_call_id": tc.id,
                             "content": text})
    elapsed = time.time() - started
    choice = resp.choices[0]
    record = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "turn_id": turn_id,
        "purpose": purpose, "attempt": attempt, "model": MODEL,
        "max_completion_tokens": max_tokens, "seconds": round(elapsed, 1),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt": prompt, "finish_reason": choice.finish_reason,
        "stop_reason": choice.finish_reason,
        "response_text": choice.message.content or "",
        "tool_calls": rounds,
        "usage": {"prompt_tokens": inp, "completion_tokens": out,
                  "total_tokens": inp + out, "reasoning_tokens": reasoning},
    }
    with _lock:
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def logged(turn_id: str, prompt: str):
    """A call already made and logged with this turn id and this exact
    prompt (so a crashed step is not paid for twice), else None."""
    sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    hit = None
    if LOG.exists():
        for line in LOG.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["turn_id"] == turn_id and r["prompt_sha256"] == sha:
                hit = r
    if hit is not None:
        hit.setdefault("stop_reason", hit["finish_reason"])
    return hit


def install(prompt_cap: int = 32000, calculator: bool = False) -> None:
    """Route DiscoverChat's model calls through `ask` (sol, logged) for this
    process; the service's prompt-size guard stays, at the operator's
    32,000-token test limit."""
    from DiscoverChat import config, llm
    from DiscoverChat.experiments import held_picks
    config.MAX_PROMPT_TOKENS = prompt_cap
    config.WRITER_MODEL = MODEL
    # load the OpenAI client's lazy parts once, before any worker thread
    # (two threads importing them at once raised a module-lock deadlock)
    import openai.resources.chat  # noqa: F401
    import openai.resources.responses  # noqa: F401
    _c = llm.client()
    _ = (_c.chat.completions, _c.responses)
    held_picks.PRICES[MODEL] = PRICE
    if calculator:
        import calc
        calc.install_check()

    def call(model, prompt, max_completion, purpose, *, turn_id=None,
             attempt=None):
        if STOP_AT is not None and ledger() > STOP_AT - HEADROOM:
            raise RuntimeError(f"budget guard: USD {ledger():.3f} spent, cap "
                               f"{STOP_AT}; no call that could cross it")
        n = llm.count_tokens(prompt)
        if n > config.MAX_PROMPT_TOKENS:
            raise ValueError(f"prompt is {n} tokens, over the "
                             f"{config.MAX_PROMPT_TOKENS} cap ({purpose}).")
        if calculator:
            import calc
            calc.set_current(None)
            if (purpose == "write" and turn_id
                    and any(f"-{q}-" in turn_id for q in CALC_QUESTIONS)):
                session = calc.Session.for_turn(turn_id, prompt)
                return ask(calc.with_tool_note(prompt), max_completion,
                           purpose, turn_id=turn_id, attempt=attempt,
                           tools=[calc.TOOL], on_tool=session.run)
        return ask(prompt, max_completion, purpose, turn_id=turn_id,
                   attempt=attempt)

    llm.call = call
