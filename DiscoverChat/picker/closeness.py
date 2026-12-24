"""How close an insight is in meaning to what a question is about.

A build step makes one vector for each insight line of the pattern store, once
for each data refresh. A question then takes one call, for its subject alone.
The model, its host and its instruction are the project's own pin: they are
read from the engine and never repeated here.

    python -m DiscoverChat.picker.closeness --pack … --view … --views-dir … \\
        --patterns STORE --first 64                 what a few lines cost
        --patterns STORE --out VECTORS --stop USD   all of them, saved
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import httpx
import numpy as np

from .client import paid
from .settings import ENGINE


def pin():
    """The engine's module that holds the embedding pin."""
    if str(ENGINE) not in sys.path:
        sys.path.insert(0, str(ENGINE))
    import phase5d_retrieval_corpus
    return phase5d_retrieval_corpus


# ---- the lines' vectors ------------------------------------------------------
class Vectors:
    """One vector for each line of one pattern store."""

    def __init__(self, ids: list, rows, matrix):
        """``rows``: for each line, its row in ``matrix``. Lines that say the
        same share a row."""
        self.row, self.matrix, self.size = dict(zip(ids, map(int, rows))), matrix, matrix.shape[1]

    def closeness(self, ids: list, subject) -> float:
        """Of one line: that of the closest of the copies it was merged from."""
        return float((self.matrix[[self.row[i] for i in ids]] @ subject).max())

    def save(self, path, key: str, meaning: dict):
        with open(path, "wb") as fh:
            np.savez(fh, ids=np.array(list(self.row)), rows=np.array(list(self.row.values()), np.int32),
                     matrix=self.matrix, stamp=json.dumps(dict(store=key, pin=meaning), sort_keys=True))

    @classmethod
    def load(cls, path, key: str, meaning: dict) -> "Vectors":
        """Refused when they were made from another store, or by another model
        or instruction than the questions will be."""
        with np.load(path) as z:
            stamp = json.loads(str(z["stamp"]))
            for what, want in (("store", key), ("pin", meaning)):
                if stamp[what] != want:
                    raise ValueError(f"{path}: these vectors belong to another {what}; build them again")
            return cls(z["ids"].tolist(), z["rows"], z["matrix"])


def build(lines: list, documents) -> Vectors:
    """lines: (id, sentence). ``documents``: sentences -> their vectors. A
    sentence that several lines share is sent once."""
    row = {}
    for _, text in lines:
        row.setdefault(text, len(row))
    return Vectors([i for i, _ in lines], [row[text] for _, text in lines], documents(list(row)))


# ---- the service ---------------------------------------------------------------
class Service:
    """The project's embedding service, with everything from its pin."""

    def __init__(self, stop_at_usd: float = float("inf")):
        self.pin, self.usd, self.stop_at = pin(), 0.0, stop_at_usd
        self.pin._load_env()
        key = os.environ.get(self.pin.EMBED_API_KEY_VAR)
        if not key:
            raise SystemExit(f"STOP: {self.pin.EMBED_API_KEY_VAR} is not set")
        self.http = httpx.Client(headers={"Authorization": f"Bearer {key}"}, timeout=60)

    def _ask(self, texts: list, tries: int):
        p = self.pin
        for attempt in range(tries):
            r = self.http.post(f"{p.EMBED_BASE_URL}/embeddings", json=dict(
                model=p.EMBED_MODEL, input=texts, dimensions=p.EMBED_DIMS, encoding_format="float",
                provider=p.EMBED_PROVIDER_ROUTE))
            if r.status_code != 429 or attempt == tries - 1:
                break
            time.sleep(min(5 * 2 ** attempt, 60))        # so many a minute, and no more
        r.raise_for_status()
        d = r.json()
        self.usd += paid(d.get("usage") or {})
        got = [x["embedding"] for x in sorted(d.get("data") or [], key=lambda x: x["index"])]
        if len(got) != len(texts) or {len(v) for v in got} != {p.EMBED_DIMS}:
            raise ValueError(f"{len(got)} vectors for {len(texts)} texts, or of another length than the pin's")
        return p.l2_normalise(np.asarray(got, np.float32))

    def question(self, text: str):
        """One text of a question: one try, with the pin's instruction."""
        return self._ask([self.pin.QUERY_INSTRUCTION + text], 1)[0]

    def documents(self, texts: list):
        """Plain texts, as the pin wants its documents; four requests at a time."""
        def one(i):
            if self.usd >= self.stop_at:
                raise SystemExit(f"STOP: USD {self.usd:.4f} spent, the limit is {self.stop_at}")
            return self._ask(texts[i:i + self.pin.EMBED_BATCH], self.pin.EMBED_MAX_RETRIES)
        with ThreadPoolExecutor(4) as ex:
            return np.vstack(list(ex.map(one, range(0, len(texts), self.pin.EMBED_BATCH))))


def in_time(embed, text: str, size: int, seconds: float) -> tuple:
    """(vector, "") or, when the service fails or is late, (None, why). A late
    call is left behind: nobody waits for it."""
    got = []

    def call():
        try:
            v = np.asarray(embed(text), np.float32)
            got.append((v, "") if v.shape == (size,) and np.isfinite(v).all() else (None, "no usable vector"))
        except (Exception, SystemExit) as e:
            got.append((None, type(e).__name__))
    t = threading.Thread(target=call, daemon=True)
    t.start()
    t.join(seconds)
    return got[0] if got else (None, f"no answer in {seconds:g} seconds")


def main(argv=None) -> int:
    from .bench import load
    ap = argparse.ArgumentParser()
    for x in ("--pack", "--view", "--views-dir", "--patterns"):
        ap.add_argument(x, required=True)
    ap.add_argument("--out", help="where the vectors go; they are data, so not into the repository")
    ap.add_argument("--first", type=int, help="only so many sentences, to see the cost; nothing is saved")
    ap.add_argument("--stop", type=float, default=0.10, help="USD")
    a = ap.parse_args(argv)
    if not a.first and not a.out:
        ap.error("--out or --first")
    p = load(argparse.Namespace(**vars(a), templates=None, model=None))
    g = [p.topics.general]
    lines = p.patterns.alone(p.topics.measures(g), p.topics.columns(g))
    texts = list(dict.fromkeys(t for _, t in lines))
    print(f"{len(lines)} lines, {len(texts)} different sentences, {sum(map(len, texts))} characters")
    s, t0 = Service(a.stop), time.time()
    if a.first:
        s.documents(texts[:a.first])
        n = sum(map(len, texts[:a.first]))
        print(f"{a.first} sentences, {n} characters: USD {s.usd:.7f}; all of them: "
              f"about USD {s.usd / n * sum(map(len, texts)):.4f}")
        return 0
    build(lines, s.documents).save(a.out, p.patterns.key, s.pin.semantic_pin())
    print(f"saved {a.out}, {os.path.getsize(a.out) / 1e6:.0f} MB, USD {s.usd:.4f}, {time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
