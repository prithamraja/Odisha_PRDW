"""Part 7.2: no word of a deployment in the code or in a prompt template.

The words come from the deployments' own settings, and from their data when it
is on this machine: column names, every value of every grouping, and the plain
words the settings give to kinds, subjects, measures and money.
"""
import re
from pathlib import Path

import pandas as pd
import pytest
import yaml

from DiscoverChat.picker import settings
from . import made_up
from .conftest import ROOT

HERE = Path(__file__).resolve().parents[1]
PACKS = sorted(p.parent for p in ROOT.glob("Insights/domain_pack_*/picker.yaml"))

# Ordinary English or programming words that a deployment also happens to use.
# Each is generic on its own; adding one needs a reason.
ORDINARY = {
    "general", "other", "yes", "no", "all", "ready", "not ready", "near", "far", "mixed",  # labels
    "stage", "stages", "year", "years",             # any table can have these
    "missing records",
    # what the general topic means, said in the reading prompt's own words
    "how a place or thing is doing overall, or what was found about it",
    "extremum_ratio",                               # a setting of the mining, the same for any data
}


def said(b: dict) -> set:
    """What the settings' texts for the prompts hold (WP-D24, WP-D26): each
    sentence, each quoted example, and each proper name inside a sentence."""
    out = {t["meaning"] for t in b.get("topics") or [] if t.get("meaning")} | set((b.get("meanings") or {}).values())
    for k in (b.get("kinds") or {}).values():             # each hint, and each thing it names (WP-D25)
        for h in (k.get("hints") or {}).values():
            out |= {h, *(x.strip() for x in h.split(","))}
    texts = [b.get(k) or "" for k in ("background", "counting_note", "subject_ask", "topic_ask", "topic_note",
                                      "topic_zero", "topic_last", "officer_needs", "judge_opening")]
    c = b.get("writer") or {}                             # and the writer's, but for the marks of its reply
    texts += [re.sub(r"\b[A-Z ]{4,}:", "", c.get(k) or "") for k in ("background", "whole_note", "example")]
    out |= {*(c.get("terms") or {}), *(v.rstrip(".") for v in (c.get("terms") or {}).values()),
            *(c.get("heading_example") or []), *([c["part_example"]] if c.get("part_example") else [])}
    for text in texts:
        out |= {s.strip(" -").rstrip(".?") for s in re.split(r"\n|(?<=[.?]) ", text)}
        out |= {s.rstrip(".?") for s in re.findall(r'"([^"]*)"', text) if s}
        out |= set(re.findall(r"(?<=[a-z,(] )[A-Z][A-Za-z]+(?: (?:and |& )?[A-Z][a-z]+)*", text))
    return out


def words() -> set:
    out = set()
    for pack in PACKS:
        views = yaml.safe_load((pack / "picker.yaml").read_text(encoding="utf-8"))["views"]
        roles = yaml.safe_load((pack / "describe.yaml").read_text(encoding="utf-8"))
        out |= set(re.findall(r"[A-Za-z]+(?:_[A-Za-z0-9]+)+", str(roles.get("views", roles))))
        for b in (settings.version(b, v) for b in views.values() for v in (settings.BASE, *b.get("versions", {}))):
            for col, k in b["kinds"].items():
                out |= {col, k["one"], k["many"], *k.get("also", []),
                        *map(str, (k.get("words") or {}).values()), *map(str, k.get("words") or {})}
            for s in b["subjects"]:
                out |= {s["name"], s.get("noun", ""), *s.get("measures", [])}
            out |= {t["name"] for t in b.get("topics") or []} | {b.get("records_about", "")} | said(b)
            out |= {*b["measure_words"], *b["measure_words"].values(), b["rows"]["one"], b["rows"]["many"]}
            out |= {s["word"] for s in b["money"]["steps"]}
            out |= {w for a in b["aliases"] for w in a["words"]}
            for f in ROOT.glob("local_only/views_clean/*.parquet"):
                df = pd.read_parquet(f)
                out |= set(df.columns)
                for c in df.columns:
                    if c in b["kinds"]:
                        out |= {str(v).strip() for v in df[c].dropna().unique()}
        out.add(pack.name.rsplit("_", 1)[-1])
    # the describe settings' own keys are the engine's words, not the deployment's
    keys = {"count_measure", "main_measures", "money_chain", "min_rows", "yes_no", "stored_gaps", "row_noun"}
    return {w for w in out if len(w) > 1 and w.lower() not in ORDINARY | keys
            and not re.fullmatch(r"[\d\s.,-]+", w)}


def found(text: str, ws) -> list:
    """Whole words, any case. A two-letter label is also a likely variable
    name, so it counts when it is in capitals or in quotes."""
    low, out = text.lower(), []
    for w in ws:
        if w.lower() not in low:
            continue
        e = re.escape(w.lower())
        if len(w) > 2:
            hit = re.search(rf"(?<![A-Za-z0-9_]){e}(?![A-Za-z0-9_])", low)
        else:
            hit = re.search(rf"(?<![A-Za-z0-9_]){re.escape(w.upper())}(?![A-Za-z0-9_])", text) \
                or re.search(rf"[\"']{e}[\"']", low)
        if hit:
            out.append(w)
    return sorted(out)


FILES = [f for f in sorted(HERE.rglob("*")) if f.suffix in (".py", ".txt", ".yaml", ".md")]


@pytest.fixture(scope="module")
def ws():
    if not PACKS:
        pytest.skip("no deployment settings here")
    return words()


def test_the_scan_has_teeth(ws):
    assert len(ws) > 80
    probe = sorted(ws)[len(ws) // 2]
    assert found(f"a line with {probe} in it", ws)


def test_the_scan_covers_the_texts_of_the_reading_prompt():
    b = dict(topics=[dict(name="x", meaning="how far it got")], counting_note='We count A. "How many?" is 0.',
             background="You help the Board of Trade in Atlantis, Oz.\n\nA row says:\n- Who and when")
    b["kinds"] = dict(x=dict(hints=dict(Bones="broken arms, casts")))
    b["subject_ask"] = 'What is it about? If nothing, give "". In "How are casts?" it is "plaster".'
    b.update(topic_ask="Which would help? Give few", topic_note="Never say more", meanings=dict(x="who limps"),
             topic_zero="Not about ships", topic_last='If in doubt, sail. "How many sails?" is {topic:x}.')
    assert {"how far it got", "We count A", "How many", "Atlantis", "Oz", "Who and when", "Board",
            "broken arms", "casts", "What is it about", "How are casts", "plaster",
            "Which would help", "Give few", "Never say more", "who limps",
            "Not about ships", "If in doubt, sail", "How many sails"} <= said(b)
    b["writer"] = dict(background="You write for the harbour", whole_note="All means both piers", terms=dict(Knot="a speed."),
                       example="EXAMPLE QUESTION: Where is Bluebell?\nHEADING: She is late", part_example="Sails: 26% of it",
                       heading_example=["Half are late", "Lateness"])
    got = said(b)
    assert {"You write for the harbour", "All means both piers", "Knot", "a speed", "Where is Bluebell", "She is late",
            "Sails: 26% of it", "Half are late", "Lateness"} <= got and not any("HEADING" in x for x in got)


@pytest.mark.parametrize("f", FILES, ids=lambda f: str(f.relative_to(HERE)))
def test_no_sample_word(f, ws):
    # the made-up table keeps WP-D21's own column names, one of which is also
    # a common word for a place; that is allowed in the tests only
    own = set(made_up.frame().columns) if f.parent.name == "tests" else set()
    assert found(f.read_text(encoding="utf-8"), ws - own) == []
