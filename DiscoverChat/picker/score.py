"""Score a picker run against answer keys that hold addresses, never figures."""
from __future__ import annotations

LIST, DETAIL, NOWHERE = "on the list", "only in detail", "nowhere"


class Scorer:
    def __init__(self, picker):
        self.p = picker

    def _same_name(self, a, b) -> bool:
        if a is None or b is None:
            return a is b
        return tuple(a) == tuple(b) or tuple(b) in self.p.names.twins(tuple(a))

    def _fact(self, show, addr, name) -> bool:
        """Does one address shown on a line answer one address of the key?"""
        if show.get("subject") != addr["subject"] or not self._same_name(name, show.get("name")):
            return False
        if show.get("part") and not addr.get("part"):       # about less than the whole name
            return False
        for k in ("measure", "grouping", "member", "stage", "what", "inside_of"):
            if k in addr and show.get(k) != addr[k]:
                return False
        # no grouping, member or stage asked for: the subject's own main address
        if not any(k in addr for k in ("grouping", "member", "stage", "inside_of")):
            return not any(k in show for k in ("grouping", "member", "stage"))
        return True

    def _pattern(self, show, addr, name) -> bool:
        if show.get("pattern") != addr["split"] or show.get("measure") != addr.get("measure", show.get("measure")):
            return False
        if name is not None and show["name"][0] in self.p.t.codes \
                and not self._same_name(name, show["name"]):
            return False
        return (set(addr.get("lead", [])) <= set(show["lead"])
                and set(addr.get("instead", [])) <= set(show["instead"]))

    def _names(self, addr, names):
        if "at" in addr:
            return [tuple(addr["at"])]
        return [tuple(n) for n in names] or [None]

    def must_haves(self, r, key, known_gaps: dict) -> list:
        """For the list alone, before any pick. ``known_gaps``: must-have ->
        the addresses that were nowhere even before the list had a limit; they
        are left out, and every other address must be on the list or in the
        detail attached to a line of it. Returns {say, where, lost} for each."""
        out = []
        for must in key["must"]:
            it, gone = self.item(r, must, key["names"]), known_gaps.get(must["say"])
            if it["opened"] or gone is None:
                continue
            left = [x for k in ("facts", "patterns") for x in it[k] if x["addr"] not in gone]
            if it["facts"] and any(x["addr"] not in gone for x in it["facts"]):
                left = [x for x in it["facts"] if x["addr"] not in gone]
            st = [self.status(x["at"]) for x in left]
            out.append(dict(say=must["say"], lost=[x["addr"] for x, s in zip(left, st) if s == NOWHERE],
                            where=NOWHERE if NOWHERE in st else DETAIL if DETAIL in st else LIST))
        return out

    def where(self, r, addr, names, test) -> dict:
        """Line numbers that hold this address: {visible: set, detail: set}.
        With two names every name must be covered, by one line or by several."""
        per = []
        for nm in self._names(addr, names):
            vis = {i for i, ln in enumerate(r.lines, 1)
                   if any(test(s, addr, nm) for s in ln.shows)}
            det = {i for i, ln in enumerate(r.lines, 1)
                   if any(test(s, addr, nm) for d in ln.details for s in d["shows"])}
            per.append((vis, det - vis))
        return per

    def item(self, r, must, names) -> dict:
        """One must-have: where each of its addresses is, before any pick."""
        out = dict(say=must["say"], facts=[], patterns=[], opened=must.get("opened"))
        for a in must.get("facts", []):
            out["facts"].append(dict(addr=a, at=self.where(r, a, names, self._fact)))
        for a in must.get("patterns", []):
            out["patterns"].append(dict(addr=a, at=self.where(r, a, names, self._pattern)))
        return out

    @staticmethod
    def status(per) -> str:
        if any(not v and not d for v, d in per):
            return NOWHERE
        return LIST if all(v for v, _ in per) else DETAIL

    @staticmethod
    def _covered(per, picked) -> bool:
        return all((v | d) & picked for v, d in per)

    @staticmethod
    def _seen(per, picked) -> bool:
        """Stricter: on the picked line itself, not in its attached detail."""
        return all(v & picked for v, _ in per)

    def score(self, r, key) -> dict:
        """Per must-have: found in the first 8, in the 25. A must-have counts
        on its fact addresses; where it has only patterns, on those (any one
        per name is enough). Addresses that are nowhere are left out."""
        names = key["names"]
        first, both = set(r.first), set(r.first) | set(r.support)
        rows = []
        for must in key["must"]:
            it = self.item(r, must, names)
            row = dict(say=must["say"], gaps=[], in_first=None, in_all=None,
                       pattern_first=None, pattern_all=None)
            if it["opened"]:
                row["kind"] = "opened"
                row["opened"] = all(self._opened(r, a) for a in it["opened"])
                rows.append(row)
                continue
            have = [f for f in it["facts"] if self.status(f["at"]) != NOWHERE]
            row["gaps"] = [f["addr"] for f in it["facts"] if self.status(f["at"]) == NOWHERE]
            pats = [p for p in it["patterns"] if self.status(p["at"]) != NOWHERE]
            row["gaps"] += [p["addr"] for p in it["patterns"] if self.status(p["at"]) == NOWHERE]
            row["status"] = (NOWHERE if not have and not pats else
                             LIST if all(self.status(f["at"]) == LIST for f in have or pats)
                             else DETAIL)
            if pats:
                row["pattern_first"] = all(self._covered(p["at"], first) for p in pats)
                row["pattern_all"] = all(self._covered(p["at"], both) for p in pats)
            if have:
                row["kind"] = "fact"
                row["in_first"] = all(self._covered(f["at"], first) for f in have)
                row["in_all"] = all(self._covered(f["at"], both) for f in have)
                row["seen_first"] = all(self._seen(f["at"], first) for f in have)
                row["seen_all"] = all(self._seen(f["at"], both) for f in have)
            elif pats:
                row["kind"] = "pattern"
                row["in_first"], row["in_all"] = row["pattern_first"], row["pattern_all"]
                row["seen_first"], row["seen_all"] = row["in_first"], row["in_all"]
            else:
                row["kind"] = "gap"
            rows.append(row)
        n = [x for x in rows if x["in_first"] is not None]
        return dict(rows=rows, scored=len(n), first=sum(x["in_first"] for x in n),
                    all=sum(x["in_all"] for x in n),
                    seen_first=sum(x["seen_first"] for x in n),
                    seen_all=sum(x["seen_all"] for x in n))

    # -- the scoring judge: one list of points, best first -------------------------
    @staticmethod
    def _place(per, place: dict, detailed=None):
        """How far down the points one must read to have seen an address for every
        name: the place of the last one found, or None. A line's attached detail
        counts as the line does; with ``detailed``, only where it was handed over."""
        out = 0
        for vis, det in per:
            det = det if detailed is None else det & detailed
            at = [place[i] for i in vis | det if i in place]
            if not at:
                return None
            out = max(out, min(at))
        return out

    def places(self, r, key, points: list, detailed=None) -> dict:
        """Where each must-have and each unusual insight stands among the points:
        1 for the best, None where it is not there. What is nowhere on the list,
        and what only an opened part would show, is left out; as in score(), a
        must-have counts on its facts, and on its patterns where it has no fact."""
        place, out = {i: k for k, i in enumerate(points, 1)}, dict(must=[], unusual=[])
        place.update({j: place[i] for i, js in r.joined.items() if i in place for j in js})    # they stand under it
        for kind in out:
            for item in key.get(kind) or []:
                it = self.item(r, item, key["names"])
                if it["opened"]:
                    continue
                have = [[x["at"] for x in it[k] if self.status(x["at"]) != NOWHERE]
                        for k in ("facts", "patterns")]
                per = have[0] or have[1]
                if not per:
                    if kind == "unusual":
                        raise ValueError(f"not on the list: {key['id']} {item['say']}")
                    continue
                at = [self._place(p, place, detailed) for p in per]
                out[kind].append(dict(say=item["say"], lead=bool(item.get("lead")),
                                      at=None if None in at else max(at)))
        return out

    def _opened(self, r, addr) -> bool:
        for o in r.opened:
            if list(o["part"]) == list(addr["part"]):
                for ln in o["lines"]:
                    for s in ln.shows + [s for d in ln.details for s in d["shows"]]:
                        if s.get("stage") == addr.get("stage"):
                            return True
        return False
