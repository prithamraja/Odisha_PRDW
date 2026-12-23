"""What the writer gets: the first lines with full detail, the support lines as
one line each, and any opened part. Built and measured here; no writer runs."""
from __future__ import annotations


def count_tokens(text: str) -> int:
    try:
        import tiktoken
        return len(tiktoken.get_encoding("o200k_base").encode(text))
    except Exception:
        return len(text) // 4


def text(r) -> str:
    out = [f"Question: {r.question}", "",
           "Main points, most important first. Lead with these."]
    for k, i in enumerate(r.first, 1):
        ln = r.lines[i - 1]
        out.append(f"{k}. {ln.text}")
        out += [f"   - {d['text']}" for d in ln.details]
    if r.support:
        out += ["", "Support. Use any that help; leave out the rest."]
        out += [f"- {r.lines[i - 1].text}" for i in r.support]
    for o in r.opened:
        out += ["", f"Inside {o['label']}"]
        out += [f"- {ln.text}" for ln in o["lines"]]
    return "\n".join(out)
