# -*- coding: utf-8 -*-
"""WP-D20: a test-only stand-in for DiscoverChat.llm.call that runs every
model call on Claude Sonnet 5.5 (operator, 2026-12-09).

The live service calls OpenAI only and is not changed. A run that wants
Sonnet calls `install()` before anything wraps `llm.call` (the writer test's
CallCounter keeps a reference to whatever `llm.call` is when it starts).

The key is read from the Drive folder's Insights/.env into this process only;
it is never written anywhere. Every call is logged, prompt included, to
local_only/wpd20/llm_log.jsonl (prompts hold findings, so the log stays local).

Thinking: Sonnet 5.5's adaptive thinking, effort "high", set explicitly
(operator, 2026-12-09). Thinking is billed as output and counts against the
call's max_tokens. No server-side fallback to another model: the brief says
every call is Sonnet 5.5, so a refusal is recorded (finish_reason "refusal")
and counted, not rerouted.
"""
from __future__ import annotations

import hashlib
import json
import threading
import time
from pathlib import Path

from common import OUT

MODEL = "claude-sonnet-5-5"
PRICE = (2.0, 10.0)            # USD per 1M input / output tokens (operator)
EFFORT = "high"
DRIVE_ENV = Path(r"I:\My Drive\ASC Lab\LMIC AI Code repo\Odisha_PRDW\Insights\.env")
LOG = OUT / "llm_log.jsonl"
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
        _client = anthropic.Anthropic(api_key=key, max_retries=4)
    return _client


def usd(inp: int, out: int) -> float:
    return (inp * PRICE[0] + out * PRICE[1]) / 1e6


def ask(prompt: str, max_tokens: int, purpose: str, *, turn_id=None,
        attempt=None) -> dict:
    """One Sonnet 5.5 call; returns the record shape of DiscoverChat.llm.call."""
    started = time.time()
    resp = client().messages.create(
        model=MODEL, max_tokens=max_tokens,
        output_config={"effort": EFFORT},
        messages=[{"role": "user", "content": prompt}])
    elapsed = time.time() - started
    text = "".join(b.text for b in resp.content if b.type == "text")
    finish = {"end_turn": "stop", "max_tokens": "length",
              "refusal": "refusal"}.get(resp.stop_reason, resp.stop_reason)
    u = resp.usage
    inp = (u.input_tokens + (u.cache_read_input_tokens or 0)
           + (u.cache_creation_input_tokens or 0))
    record = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "turn_id": turn_id,
        "purpose": purpose, "attempt": attempt, "model": MODEL,
        "max_completion_tokens": max_tokens, "seconds": round(elapsed, 1),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt": prompt, "finish_reason": finish, "response_text": text,
        "stop_reason": resp.stop_reason,
        "usage": {"prompt_tokens": inp, "completion_tokens": u.output_tokens,
                  "total_tokens": inp + u.output_tokens,
                  "reasoning_tokens": None},
    }
    with _lock:
        SPEND["calls"] += 1
        SPEND["input"] += inp
        SPEND["output"] += u.output_tokens
        SPEND["refusals"] += resp.stop_reason == "refusal"
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def install(prompt_cap: int = 32000) -> None:
    """Route DiscoverChat's model calls to Sonnet 5.5 for this process.
    Keeps the service's own prompt-size guard, with the operator's limit."""
    from DiscoverChat import config, llm
    from DiscoverChat.experiments import held_picks
    config.MAX_PROMPT_TOKENS = prompt_cap
    config.WRITER_MODEL = MODEL
    held_picks.PRICES[MODEL] = PRICE

    def call(model, prompt, max_completion, purpose, *, turn_id=None,
             attempt=None):
        n = llm.count_tokens(prompt)
        if n > config.MAX_PROMPT_TOKENS:
            raise ValueError(f"prompt is {n} tokens, over the "
                             f"{config.MAX_PROMPT_TOKENS} cap ({purpose}).")
        return ask(prompt, max_completion, purpose, turn_id=turn_id,
                   attempt=attempt)

    llm.call = call


def spent() -> float:
    return usd(SPEND["input"], SPEND["output"])
