# -*- coding: utf-8 -*-
"""WP-D20 revision 5: a test-only stand-in for DiscoverChat.llm.call that runs
every model call on Claude Haiku 5.5 (operator, 2026-12-09: "do it for
haiku", then "let's use haiku in both places").

Same shape as sonnet.py (revision 3), with three differences:
  * model claude-haiku-5-5, effort "medium" (Haiku 5.5's default, set
    explicitly), adaptive thinking on (the model's default);
  * its own call log, local_only/wpd20/llm_log_r5.jsonl, so revision 5's
    spend is counted apart from revision 3's;
  * the writer may be offered the calculator (revision 4 step 8): on a turn
    whose turn_id names one of CALC_QUESTIONS, the call is a tool loop. The
    results are kept per turn and handed to the number check as extra
    records (calc.install_check), in this process only.

The key is read from the Drive folder's Insights/.env into this process only;
it is never written anywhere. A refusal is recorded and counted, not
rerouted (Haiku 5.5 has no server-side fallback).
"""
from __future__ import annotations

import hashlib
import json
import threading
import time
from pathlib import Path

from common import OUT

MODEL = "claude-haiku-5-5"
PRICE = (0.10, 0.50)           # USD per 1M input / output tokens (< 100k prompt)
EFFORT = "medium"
DRIVE_ENV = Path(r"I:\My Drive\ASC Lab\LMIC AI Code repo\Odisha_PRDW\Insights\.env")
LOG = OUT / "llm_log_r5.jsonl"
CALC_QUESTIONS = ("TWO-01", "TWO-02", "TWO-03")
MAX_TOOL_ROUNDS = 12
_lock = threading.Lock()
_client = None
SPEND = {"calls": 0, "input": 0, "output": 0, "refusals": 0}


def client():
    global _client
    if _client is None:
        import anthropic
        key = None
        for line in DRIVE_ENV.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("ANTHROPIC_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
        if not key:
            raise SystemExit("STOP: no ANTHROPIC_API_KEY in Insights/.env")
        _client = anthropic.Anthropic(api_key=key, max_retries=6)
    return _client


def usd(inp: int, out: int) -> float:
    return (inp * PRICE[0] + out * PRICE[1]) / 1e6


def ledger(log: Path = LOG) -> float:
    tot = 0.0
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            u = json.loads(line)["usage"]
            tot += usd(u["prompt_tokens"], u["completion_tokens"])
    return tot


def _usage_in(u) -> int:
    return (u.input_tokens + (u.cache_read_input_tokens or 0)
            + (u.cache_creation_input_tokens or 0))


def ask(prompt: str, max_tokens: int, purpose: str, *, turn_id=None,
        attempt=None, effort: str | None = None, tools=None,
        on_tool=None) -> dict:
    """One Haiku 5.5 exchange; returns the record shape of DiscoverChat.llm.call.

    With `tools` and `on_tool(name, input) -> (text, is_error)`, runs the
    manual tool loop until the model stops asking; usage is summed over the
    rounds and the final text is the reply."""
    started = time.time()
    messages = [{"role": "user", "content": prompt}]
    inp = out = 0
    rounds = []
    resp = None
    for _ in range(MAX_TOOL_ROUNDS + 1):
        kw = dict(model=MODEL, max_tokens=max_tokens,
                  output_config={"effort": effort or EFFORT},
                  messages=messages)
        if tools:
            kw["tools"] = tools
        resp = client().messages.create(**kw)
        inp += _usage_in(resp.usage)
        out += resp.usage.output_tokens
        if not (tools and resp.stop_reason == "tool_use"):
            break
        messages.append({"role": "assistant", "content": resp.content})
        results = []
        for b in resp.content:
            if b.type != "tool_use":
                continue
            text, is_error = on_tool(b.name, b.input)
            rounds.append({"input": b.input, "result": text,
                           "is_error": is_error})
            results.append({"type": "tool_result", "tool_use_id": b.id,
                            "content": text, "is_error": is_error})
        messages.append({"role": "user", "content": results})
    elapsed = time.time() - started
    text = "".join(b.text for b in resp.content if b.type == "text")
    finish = {"end_turn": "stop", "max_tokens": "length",
              "refusal": "refusal"}.get(resp.stop_reason, resp.stop_reason)
    record = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "turn_id": turn_id,
        "purpose": purpose, "attempt": attempt, "model": MODEL,
        "effort": effort or EFFORT,
        "max_completion_tokens": max_tokens, "seconds": round(elapsed, 1),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt": prompt, "finish_reason": finish, "response_text": text,
        "stop_reason": resp.stop_reason, "tool_calls": rounds,
        "usage": {"prompt_tokens": inp, "completion_tokens": out,
                  "total_tokens": inp + out, "reasoning_tokens": None},
    }
    with _lock:
        SPEND["calls"] += 1
        SPEND["input"] += inp
        SPEND["output"] += out
        SPEND["refusals"] += resp.stop_reason == "refusal"
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def install(prompt_cap: int = 32000, effort: str | None = None,
            calculator: bool = False) -> None:
    """Route DiscoverChat's model calls to Haiku 5.5 for this process. Keeps
    the service's own prompt-size guard, with the operator's limit. With
    `calculator`, the writer on CALC_QUESTIONS turns gets the calculator."""
    global EFFORT
    if effort:
        EFFORT = effort
    from DiscoverChat import config, llm
    from DiscoverChat.experiments import held_picks
    config.MAX_PROMPT_TOKENS = prompt_cap
    config.WRITER_MODEL = MODEL
    held_picks.PRICES[MODEL] = PRICE
    if calculator:
        import calc
        calc.install_check()

    def call(model, prompt, max_completion, purpose, *, turn_id=None,
             attempt=None):
        n = llm.count_tokens(prompt)
        if n > config.MAX_PROMPT_TOKENS:
            raise ValueError(f"prompt is {n} tokens, over the "
                             f"{config.MAX_PROMPT_TOKENS} cap ({purpose}).")
        if calculator:
            import calc
            calc.set_current(None)
        if (calculator and purpose == "write" and turn_id
                and any(f"-{q}-" in turn_id for q in CALC_QUESTIONS)):
            import calc
            session = calc.Session.for_turn(turn_id, prompt)
            return ask(calc.with_tool_note(prompt), max_completion, purpose,
                       turn_id=turn_id, attempt=attempt,
                       tools=[calc.TOOL], on_tool=session.run)
        return ask(prompt, max_completion, purpose, turn_id=turn_id,
                   attempt=attempt)

    llm.call = call
