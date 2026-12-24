"""The flow as a part of the chat service: opened once at start-up, then one
question in, what the page shows out.

It changes no word of an answer. It takes the numbers of the points out of the
text that is read, ties each figure to the line it was taken from, adds the
graphs, and says so in plain words when a question is outside the records.
"""
from __future__ import annotations

import logging
from types import SimpleNamespace

from . import answer, bench, charts, sources
from .client import Client
from .records import Records

_log = logging.getLogger(__name__)
OUTSIDE = "This question is outside our records. They are about {records_about}."


class Unavailable(RuntimeError):
    """No answer could be made: the model service refused, or the money limit is reached."""


class Service:
    def __init__(self, picker, client, embed=None, records=None, graphs=None, record_hours=48):
        """``records``: the folder that keeps what the figures were taken from,
        for ``record_hours``. ``graphs``: their limits (charts.panels); None for no graphs."""
        self.picker, self.client, self.embed, self.graphs = picker, client, embed, graphs
        self.records = Records(picker, records, record_hours) if records else None
        self.reader = sources.Reader(picker.st, picker.t)

    @classmethod
    def open(cls, pack, view, views_dir, patterns, vectors, log, stop_at_usd, records=None, graphs=None,
             record_hours=48) -> "Service":
        """Everything is read here, so that a missing file or key stops the start-up."""
        a = SimpleNamespace(pack=str(pack), view=view, views_dir=str(views_dir), patterns=str(patterns),
                            vectors=str(vectors) if vectors else None)
        picker = answer.load(a)
        embed = bench.embedder(a)          # before the client: it is what reads the keys' file
        return cls(picker, Client.of(picker.st, log, stop_at_usd), embed, records, graphs, record_hours)

    def reply(self, question: str, turn: str) -> dict:
        """``text``: what is read. ``linked``: the same with each figure as a link,
        "[39%](#1-4-2)", to its card in ``cards``. ``panels``: the graphs, each with
        ``row``, the line of the text that it stands under. ``turn``: twelve
        letters or digits (0-9, a-f) that tell this answer from the others."""
        try:
            x = answer.one(self.picker, self.client, self.embed, question)
        except (Exception, SystemExit) as e:      # the client stops a command with SystemExit; a service goes on
            raise Unavailable(str(e) or type(e).__name__) from e
        about = {k: x[k] for k in ("names", "narrow", "topics", "missed", "points", "log")}
        spent = {k: x[k] for k in ("seconds", "usd", "steps")}
        if x["stopped"]:
            text = OUTSIDE.format(records_about=self.picker.st.records_about)
            return dict(outside=True, text=text, linked="", cards={}, panels=[], about=about, spent=spent)
        rows = sources.rows(x["answer"])
        shown = dict(text="\n".join(t for t, _ in rows), linked="", cards={}, panels=[])
        try:
            shown.update(self._sources(question, turn, x["result"], rows))
        except Exception:                         # an answer without its links is still the answer
            _log.exception("no sources for %s", turn)
        return dict(outside=False, about=about, spent=spent, **shown)

    def _sources(self, question, turn, r, rows) -> dict:
        given = sources.given(self.picker, r)
        links = sources.links(self.reader, given, rows)
        cards = self.records.keep(turn, question, given, links) if self.records else {}
        out = [t for t, _ in rows]
        for x in reversed(links if cards else []):
            t = out[x.row]
            out[x.row] = f"{t[:x.start]}[{t[x.start:x.end]}](#{x.source.key}-{x.at}){t[x.end:]}"
        # A graph stands where a section tells it. The figures of a table are laid out already.
        head = next((n for n, (t, _) in enumerate(rows) if t.startswith("#")), 0)
        told = [x for x in links if x.prose and x.row >= head]
        panels = charts.panels(charts.cited(self.picker, self.reader, told), self.graphs, len(r.points)) if self.graphs else []
        ids = {}                                  # a graph opens the record of the first figure taken from its line
        for x in links if cards else []:
            ids.setdefault(x.source.key, cards[x.source.point, x.source.line, x.at]["id"])
        for part in [p for panel in panels for p in (panel, *panel.get("rows", ())) if "id" in p]:
            part["id"] = ids.get(part["id"], part["id"])
        for panel in panels:
            panel["ids"] = [ids.get(i, i) for i in panel["ids"]]
        return dict(linked="\n".join(out) if cards else "", panels=panels,
                    cards={f"{p}-{n}-{k}": c for (p, n, k), c in cards.items()})
