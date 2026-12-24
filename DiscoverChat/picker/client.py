"""The models behind the picker: the one of the settings' ``model`` part, and the
judge's and the writer's own where their parts name one. Every call is logged in full to a
local file. No retry on a paid reply: only a transport error is tried again."""
from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path

import httpx

# How a host says that a reply stopped because it did not match the shape, or
# because the model declined. Such a reply is not used, whatever it holds.
NO_REPLY = {"content_filter", "refusal", "schema_enforcement_failed"}


def paid(usage: dict) -> float:
    """What a reply cost. When the account has its own key with the host, the
    host bills that key and ``cost`` holds only the go-between's fee, often 0."""
    own = (usage.get("cost_details") or {}).get("upstream_inference_cost") if usage.get("is_byok") else 0
    return (usage.get("cost") or 0) + (own or 0)


class Client:
    def __init__(self, spec: dict, log_path, stop_at_usd: float, key: str | None = None, limits=None, own=None):
        """``limits``: {call: its own reply limit}, where a call needs more room.
        ``own``: {call: its own model}; every other call goes to ``spec``. One
        log, one count of the money and one limit hold for all of them."""
        self.spec, self.log, self.limits, self.own = spec, Path(log_path), limits or {}, own or {}
        self.stop_at = stop_at_usd
        self.keys = {s["key_env"]: key or os.environ.get(s["key_env"]) for s in (spec, *self.own.values())}
        for name, k in self.keys.items():
            if not k:
                raise SystemExit(f"STOP: {name} is not set")
        self.log.parent.mkdir(parents=True, exist_ok=True)
        # One file per process: two writing to one file garble it. The limit
        # covers every earlier run, so all the files beside this one are read,
        # by pattern, so that a broken line still counts.
        self.spent = 0.0
        for f in self.log.parent.glob(f"{self.log.stem}*.jsonl"):
            raw = f.read_text(encoding="utf-8", errors="replace")
            self.spent += sum(map(float, re.findall(r'"usd": ([0-9.e-]+)', raw)))
        self.log = self.log.with_name(f"{self.log.stem}_{time.strftime('%H%M%S')}_{os.getpid()}.jsonl")
        self.tag = {}

    @classmethod
    def of(cls, st, log_path, stop_at_usd: float, key: str | None = None) -> "Client":
        """The client that the settings ask for, with the judge's and the writer's own models."""
        own = dict(judge=st.judge_model) if st.judge["step"] == "score" else {}
        if st.writer["model"]:
            own["write"] = st.writer_model
        return cls(st.model, log_path, stop_at_usd, key, dict(judge=st.judge["max_output_tokens"]), own)

    @staticmethod
    def _for(call: str, table: dict, other):
        """What a table by call says of this one: "judge_2" is a "judge" call."""
        return table.get(call.partition("_")[0], other)

    def model_of(self, call: str) -> dict:
        return self._for(call, self.own, self.spec)

    def _headers(self, spec: dict):
        return {"Authorization": f"Bearer {self.keys[spec['key_env']]}"}

    def balance(self) -> dict:
        r = httpx.get(self.spec["base_url"] + "/credits", headers=self._headers(self.spec), timeout=30)
        r.raise_for_status()
        d = r.json()["data"]
        return dict(total=d["total_credits"], used=d["total_usage"],
                    left=d["total_credits"] - d["total_usage"])

    def body(self, call: str, prompt: str, schema: dict | None) -> dict:
        """The request. No ``schema``: the reply is plain text. ``temperature: null`` in the settings leaves the field
        out, for a model that does not take one; without the setting it is 0."""
        s = self.model_of(call)
        body = dict(model=s["id"], messages=[dict(role="user", content=prompt)],
                    temperature=s.get("temperature", 0),
                    max_tokens=max(s["max_output_tokens"], self._for(call, self.limits, 0)),
                    response_format=dict(type="json_schema", json_schema=dict(
                        name=call, strict=True, schema=schema)),
                    usage=dict(include=True))
        if body["temperature"] is None:
            del body["temperature"]
        if schema is None:
            del body["response_format"]
        for k in ("reasoning", "provider"):
            if s.get(k):
                body[k] = s[k]
        return body

    def ask(self, call: str, prompt: str, schema: dict | None, tag=None, keep=None) -> str:
        """``tag``: what to write beside the call in the log. ``keep``: a list that
        gets the call's figures (seconds, tokens, cost)."""
        if self.spent >= self.stop_at:
            raise SystemExit(f"STOP: USD {self.spent:.3f} spent, the limit is {self.stop_at}")
        s, body = self.model_of(call), self.body(call, prompt, schema)
        t0, d, err = time.time(), None, None
        for attempt in range(4):
            try:
                resp = httpx.post(s["base_url"] + "/chat/completions", json=body,
                                  headers=self._headers(s), timeout=s.get("timeout", 120))
                if resp.status_code in (408, 429, 500, 502, 503, 504):
                    err = f"http {resp.status_code}: {resp.text[:200]}"
                    time.sleep(2 ** attempt * 2)
                    continue
                if resp.status_code >= 400:   # refused as it stands: the host's words say why
                    raise RuntimeError(f"http {resp.status_code}: {resp.text[:1000]}")
                d = resp.json()
                if d.get("choices"):
                    break
                err, d = str(d.get("error"))[:300], None
                time.sleep(2 ** attempt * 2)
            except httpx.TransportError as e:
                err = repr(e)
                time.sleep(2 ** attempt * 2)
        rec = dict(self.tag, **(tag or {}), ts=time.strftime("%Y-%m-%dT%H:%M:%S"), call=call, model=s["id"],
                   tries=attempt + 1, seconds=round(time.time() - t0, 2), prompt=prompt, error=err if d is None else None)
        out = ""
        if d is not None:
            u = d.get("usage") or {}
            c = d["choices"][0]
            out = c["message"].get("content") or ""
            why = c.get("finish_reason"), c.get("native_finish_reason")
            rec.update(host=d.get("provider"), reply=out, finish=why[0], finish_said=why[1],
                       tokens_in=u.get("prompt_tokens"), tokens_out=u.get("completion_tokens"),
                       tokens_thinking=(u.get("completion_tokens_details") or {}).get("reasoning_tokens"),
                       usd=paid(u), own_key=bool(u.get("is_byok")))
            self.spent += paid(u)
            if NO_REPLY & set(why):
                out = ""
        if keep is not None:
            keep.append({k: rec.get(k) for k in ("call", "seconds", "tokens_in", "tokens_out",
                                                 "tokens_thinking", "usd", "own_key", "finish", "error")})
        with open(self.log, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return out
