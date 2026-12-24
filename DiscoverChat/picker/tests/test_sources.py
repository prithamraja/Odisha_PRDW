"""Where the figures of an answer come from, the graphs it gets and the record
that a link opens, on the made-up table. No model is called."""
import json
import os
import time

import pytest

from DiscoverChat.picker import charts, records, sources
from DiscoverChat.picker.records import Records
from .test_writer import EAST, WEST, picker, run

LIMITS = dict(most=3, few=1, enough=3, bars=5, time_bars=12, rows=5)
ANSWER = """East division has 250 claims.

### Most of the money of East went to Cardio
Cardio has $406.2 thousand (54%) of the claimed money, and Ortho $216.3 thousand, or 29%.

| Year | Claimed money ($ thousand) | Unpaid money |
|---|---:|---:|
| 2021 | 269.3 | $88.2 thousand (37%) |
| 2023 | 235.5 (31%) | $75.6 thousand |

- Records are missing for 44 of 250 claims; they hold 21% of the unpaid money.
- Nobody counted 777 of them.

[2, 3, 6]"""


@pytest.fixture(scope="module")
def p():
    return picker(counts=dict(max_parts=8))


@pytest.fixture(scope="module")
def reader(p):
    return sources.Reader(p.st, p.t)


@pytest.fixture(scope="module")
def east(p, reader):
    given = sources.given(p, run(p, EAST))
    return given, sources.links(reader, given, sources.rows(ANSWER))


# ---- reading ---------------------------------------------------------------------------
def test_figures_are_read_and_numbers_in_names_are_not(reader):
    def read(text, unit=""):
        return [(text[a:b], f) for a, b, f in reader.figures(text, unit)]
    assert read("In 2021, $1,250.5 thousand (54%), the 2nd largest of 4, under 1% of it.") == [
        ("$1,250.5 thousand", ("money", 1250.5, "thousand")), ("54%", ("share", 54.0, "")),
        ("2nd largest", ("rank", 2, "largest")), ("4", ("number", 4.0, "")), ("under 1%", ("share", 1.0, "under"))]
    assert read("269.3", "thousand") == [("269.3", ("money", 269.3, "thousand"))]
    assert read("54 per cent, 3,000 claims.") == [("54 per cent", ("share", 54.0, "")), ("3,000", ("number", 3000.0, ""))]
    assert read("from 2021 to 2023 and E1") == []


def test_a_line_is_cut_into_the_parts_of_its_names(reader):
    got = sources.parts(reader, "Zone: E1 $130.7 thousand (54%), E2 $109.6 thousand (46%); share paid: lowest E1 65%.")
    assert [(text, label) for text, _, label, _ in got] == [
        ("E1 $130.7 thousand (54%)", ("Zone",)), ("E2 $109.6 thousand (46%)", ("Zone",)), ("lowest E1 65%.", ("Zone", "share paid"))]
    whole = "Paid: 114 claims (46%; 46% across all divisions)"
    assert [x[0] for x in sources.parts(reader, whole)] == ["114 claims (46%; 46% across all divisions)"]


def test_the_lines_of_an_answer_know_the_points_of_their_section():
    got = sources.rows("All.\n\n### A\nOne.\n\n[1, 4]\n\n### B\nTwo [2].\n\n[3]")
    assert got == [("All.", []), ("", []), ("### A", [1, 4]), ("One.", [1, 4]), ("", []), ("### B", [3]), ("Two [2].", [3])]


# ---- the links ---------------------------------------------------------------------------
def test_each_figure_is_tied_to_the_part_that_says_it(east):
    _, links = east
    assert [(x.said, x.source.key, x.part) for x in links if x.prose] == [
        ("250", "0-0", "250 claims, $754.6 thousand claimed money."),
        ("$406.2 thousand", "2-2", "Cardio $406.2 thousand (54%)"), ("54%", "2-2", "Cardio $406.2 thousand (54%)"),
        ("$216.3 thousand", "2-2", "Ortho $216.3 thousand (29%)"), ("29%", "2-2", "Ortho $216.3 thousand (29%)"),
        ("44", "6-0", '44 of 250 claims (18%) are in the group "Specialty not recorded"'),
        ("250", "6-0", '44 of 250 claims (18%) are in the group "Specialty not recorded"'),
        ("21%", "6-0", "they hold 21% of the unpaid money.")]


def test_in_a_table_the_row_the_column_and_the_unit_of_its_head_decide(east):
    _, links = east
    assert [(x.said, x.source.key, x.part.split()[0]) for x in links if not x.prose] == [
        ("269.3", "2-3", "2021"), ("$88.2 thousand", "3-3", "2021"), ("37%", "3-3", "2021"),
        ("235.5", "2-3", "2023"), ("31%", "2-3", "2023"), ("$75.6 thousand", "3-3", "2023")]


def test_a_figure_that_no_line_holds_has_no_link_and_places_are_exact(east):
    _, links = east
    text = [t for t, _ in sources.rows(ANSWER)]
    assert not [x for x in links if "777" in x.said]
    assert all(text[x.row][x.start:x.end] == x.said for x in links)


def test_the_same_number_goes_to_the_place_that_the_sentence_names(p, reader):
    given = sources.given(p, run(p, EAST, WEST))
    text = "East division and West division each have 46% of their claims at Paid.\n\n### Paid\nIn West division, 69 claims are Paid (46%).\n\n[5]"
    got = [x for x in sources.links(reader, given, sources.rows(text)) if x.row == 3]
    assert [(x.said, "West division" in x.label, "Paid" in x.part) for x in got] == [("69", True, True), ("46%", True, True)]


def test_the_two_numbers_of_one_statement_go_to_one_line(p, reader):
    lines = ["Zone, claimed money: E1 is largest in 5 of 6 years.", "Zone, unpaid money: E1 is largest in 4 of 6 years."]
    given = [sources.Source(1, 0, "Claims by zone: see below."), *(sources.Source(1, k, t) for k, t in enumerate(lines, 1))]
    text = "E1 is largest for unpaid money in 4 of the 6 years and for claimed money in 5 of 6 years."
    assert [(x.said, x.source.line) for x in sources.links(reader, given, [(text, [1])])] == [("4", 2), ("6", 2), ("5", 1), ("6", 1)]


def test_the_head_of_a_column_tells_two_equal_figures_of_one_line_apart(p, reader):
    given = [sources.Source(1, 0, "Missing records: 3 of 250 claims (1%) have no year; they hold 1% of the unpaid money.")]
    rows = [(t, [1]) for t in ("| Missing record | Share of claims | Share of unpaid money |", "| --- | --- | --- |", "| Year | 1% | 1% |")]
    assert [x.part for x in sources.links(reader, given, rows)] == ["3 of 250 claims (1%) have no year", "they hold 1% of the unpaid money."]


def test_what_all_means_is_a_source_too(p, reader):
    given = sources.given(p, run(p, EAST))
    [x] = sources.links(reader, given, [("These are results for the 4 zones, not for everyone.", [])])
    assert x.source.text == '"All" means the 4 zones.'


@pytest.mark.parametrize("words", ["party parties", "plan plans planned planning", "share shares shared", "approve approved approving",
                                   "lent lending", "class classes", "stage stages", "type types", "refugee refugees"])
def test_the_forms_of_a_word_are_one(words):
    assert len({sources.stem(x) for x in words.split()}) == 1


# ---- the graphs ---------------------------------------------------------------------------
def test_a_graph_shows_the_whole_split_that_the_text_gives_figures_of(p, reader, east):
    _, links = east
    got = charts.panels(charts.cited(p, reader, [x for x in links if x.prose]), LIMITS, 8)
    assert [(x["kind"], x["label"], x["by"], x["scope"], x["total"], x["row"], x["ids"]) for x in got] == [
        ("ranked", "Claimed money", "specialty", "East division", "$754.6 thousand", 3, ["2-2"])]
    assert [(b["member"], b["value"], b["share"], b["role"]) for b in got[0]["bars"]] == [
        ("Cardio", "$406.2 thousand", "54%", "member"), ("Ortho", "$216.3 thousand", "29%", "member"),
        ("Specialty not recorded", "$132.1 thousand", "18%", "not_recorded")]
    assert (got[0]["shown"], got[0]["of"]) == (2, 2)


def test_an_average_has_no_parts_to_draw_and_a_shortfall_says_its_side(p):
    def split(subject, measure=None, by="district"):
        return charts.breakdown(p, dict(subject=subject, measure=measure or "n_claims", by=by, where=[["division", "East"]]))
    assert split(None, "stay_days") is None
    gap = split("unpaid", "amount_claimed")
    assert (gap["direction"], gap["total"], gap["one_sign"]) == ("not paid", "$240.3 thousand not paid", True)
    assert [(x["member"], x["value"], x["share"]) for x in gap["parts"]] == [
        ("E1", "$130.7 thousand", "54%"), ("E2", "$109.6 thousand", "46%")]


def a_split(n, weight=1, by="Kind", time=False, point=1, blank=False, **more):
    parts = [dict(member=f"M{k}", name=f"{9 - k}", fraction=(n - k) / 10, share="1%", value=str(n - k), zero=k == n - 1, role="member")
             for k in range(n)]
    parts += [dict(member="None", name="-", fraction=0, share="0%", value="0", zero=True, role="not_recorded")] if blank else []
    return dict(dict(label="Cost", by=by, scope="All", total="9", direction=None, time=time, one_sign=True, parts=parts, id=f"{point}-1",
                     weight=weight, row=point, order=(point, 1), key=(by, frozenset(x["name"] for x in parts), "[]")), **more)


def test_the_rules_of_the_graphs():
    def draw(*splits, points=9):
        return charts.panels(list(splits), LIMITS, points)
    [ranked] = draw(a_split(8, blank=True))                       # five largest, and always what is not recorded
    assert [b["member"] for b in ranked["bars"]] == ["M0", "M1", "M2", "M3", "M4", "None"]
    assert (ranked["shown"], ranked["of"]) == (5, 8)
    [time] = draw(a_split(4, time=True))                          # in time order, a year with nothing stays
    assert (time["kind"], [b["member"] for b in time["bars"]]) == ("time", ["M3", "M2", "M1", "M0"])
    [two] = draw(a_split(2, point=4), a_split(2, weight=3, point=6))        # the same two parts: one graph, two rows
    assert (two["kind"], two["members"], [r["id"] for r in two["rows"]], two["row"]) == ("compare", ["M0", "M1"], ["6-1", "4-1"], 4)
    assert draw(a_split(1)) == [] == draw(a_split(4, one_sign=False))       # one part, or parts on both sides of zero
    many = [a_split(4, point=k, weight=w) for k, w in ((1, 1), (2, 5), (3, 1), (4, 2))]
    assert [x["id"] for x in draw(*many)] == ["2-1", "4-1", "1-1"] and [x["id"] for x in draw(*many, points=2)] == ["2-1"]


# ---- the record ---------------------------------------------------------------------------
def test_a_record_shows_the_part_its_line_and_the_figures_behind_it(p, east, tmp_path):
    given, links = east
    kept = Records(p, tmp_path / "r")
    cards = kept.keep("0123456789ab", "How is East?", given, links)
    x = next(x for x in links if x.said == "$88.2 thousand")
    card = cards[x.source.point, x.source.line, x.at]
    assert (card["id"], card["display_sentence"], card["scope"]) == (
        f"a-0123456789ab-3-3-{x.at}", "Unpaid money by Year: 2021 $88.2 thousand (37%)", "East division")
    got = kept.get(card["id"])
    assert (got["question"], got["says"], got["line"]) == ("How is East?", card["display_sentence"], x.source.text)
    assert got["point"].startswith("Unpaid money: $240.3 thousand not paid") and len(got["rest"]) == 4
    assert got["covers"] == [given[0].text, '"All" means the 4 zones.']
    [table] = got["tables"]
    assert (table["title"], table["note"], table["head"]) == (
        "Unpaid money by year, East division", "Total: $240.3 thousand not paid", ["Year", "Unpaid money", "Share", "Share paid"])
    assert table["rows"][0] == ["2021", "$88.2 thousand", "37%", "67%"] and table["marked"] == ["2021"]
    assert len(json.loads((tmp_path / "r" / "0123456789ab.json").read_text(encoding="utf-8"))["parts"]) == len(cards)


def test_the_record_of_a_whole_shows_it_beside_the_others(p, reader, tmp_path):
    given = sources.given(p, run(p, EAST))
    links = sources.links(reader, given, sources.rows("In East, 68% of claims money is paid.\n\n### A\nB."))
    kept = Records(p, tmp_path)
    [card] = kept.keep("0" * 12, "?", given, links).values()
    [table] = kept.get(card["id"])["tables"]
    assert table["title"] == "Unpaid money by division" and table["marked"] == ["East division"]
    assert {r[0] for r in table["rows"]} == {"East division", "West division"}


def test_a_record_is_gone_after_its_time_and_other_files_stay(p, east, tmp_path):
    def aged(name, hours):
        path = tmp_path / name
        path.write_text(path.read_text(encoding="utf-8") if path.is_file() else "{}", encoding="utf-8")
        os.utime(path, (time.time() - hours * 3600,) * 2)
        return path
    kept = Records(p, tmp_path, hours=48)
    card = next(iter(kept.keep("0123456789ab", "?", *east).values()))
    late, early, other = aged("0123456789ab.json", 47.9), aged("aaaaaaaaaaaa.json", 48.1), aged("settings.json", 500)
    assert kept.get(card["id"]) and early.is_file()
    aged("0123456789ab.json", 48.1)
    assert kept.get(card["id"]) is None and late.is_file()        # the link ends on time, the file goes with the next answer
    kept.keep("bbbbbbbbbbbb", "?", *east)
    assert sorted(x.name for x in tmp_path.iterdir()) == ["bbbbbbbbbbbb.json", "settings.json"] and other.is_file()


@pytest.mark.parametrize("record_id", ["a-0123456789ab-1-1-9", "a-ffffffffffff-1-1-0", "a-../../x-1-1-0", "1-02147", ""])
def test_an_unknown_record_is_none(p, east, tmp_path, record_id):
    kept = Records(p, tmp_path)
    kept.keep("0123456789ab", "?", *east)
    assert kept.get(record_id) is None


def test_a_split_leaves_out_the_parts_with_nothing(p, monkeypatch):
    real = charts.breakdown(p, dict(subject="claimed", measure="amount_claimed", by="year", where=[["division", "East"]]))
    real["parts"][-1].update(zero=True, value="$0")
    monkeypatch.setattr(records.charts, "breakdown", lambda *a: real)
    source = sources.Source(2, 3, "Year: 2021", splits=[dict(subject="claimed", measure="amount_claimed", by="year", where=[["division", "East"]])])
    [table] = records.tables(p, source)
    assert table["note"] == "Total: $754.6 thousand; 1 more with nothing" and [r[0] for r in table["rows"]] == ["2021", "2022"]
