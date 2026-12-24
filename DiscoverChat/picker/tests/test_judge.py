"""The scoring judge on the made-up table: figures on the insight lines, what
code does with the scores, and what the writer gets. No model is called."""
import json
import re

import pytest
import yaml

from DiscoverChat.picker import handover, judge, prompts, replies, settings
from DiscoverChat.picker.facts import Line
from DiscoverChat.picker.fetch import Group
from DiscoverChat.picker.patterns import WHOLE, Patterns, build_store
from . import made_up
from .test_calls import model
from .test_matches import run as share_out, shelf
from .test_patterns import finding, line

EAST, WEST, CARDIO = ("division", "East"), ("division", "West"), ("specialty", "Cardio")


# ---- figures on the insight lines ------------------------------------------------
def said(names, fs, ls, figures=True):
    """The insight lines of some names, from a store of these findings."""
    p = made_up.picker(figures=figures)
    P = Patterns(build_store(fs, ls, {f["fid"]: 1 - f["fid"] / 100 for f in fs}, {}), p.st, p.t)
    return P.lines([(Group([n for n in names if n != WHOLE]), [P.merged(names)], False, None)],
                   set(), set(), False, p.facts)


def amount(where, by, member, m="amount_paid"):
    df = made_up.frame()
    for c, v in where:
        df = df[df[c] == v]
    s = df.groupby(by)[m].sum()
    return s[member], f"{s[member] / s.sum() * 100:.0f}%"


def test_a_count_and_the_amounts_where_the_name_differs():
    f = finding(1, "specialty", "amount_paid", "division", ["Cardio"], [("West", ["Ortho"])])
    ls = {WEST: [line("differs-instead", "specialty", "division", ["Cardio"], [1], ["Ortho"])]}
    x, p = amount([WEST], "specialty", "Ortho")
    [ln] = said([WEST], [f], ls)
    assert ln.text == (f"Paid money by specialty: in 2 of 3 divisions Cardio is largest; in West division, "
                       f"Ortho (${x / 1000:,.1f} thousand, {p}) instead.")
    # the attached detail says the same amount
    assert any(f"Ortho ${x / 1000:,.1f} thousand ({p})" in d["text"] for d in ln.details)
    [ln] = said([WEST], [f], ls, figures=False)
    assert ln.text == ("Paid money by specialty: in most divisions Cardio is largest; in West division, "
                       "Ortho instead.")


def test_the_groups_are_listed_largest_first():
    big, small = "Cardio", "Ortho"
    assert amount([WEST], "specialty", big)[0] > amount([WEST], "specialty", small)[0]
    for order in ([big, small], [small, big]):
        f = finding(1, "specialty", "amount_paid", "division", ["Specialty not recorded", big],
                    [("West", order)], pattern="TOP_TWO")
        [ln] = said([WEST], [f], {WEST: [line("differs-instead", "specialty", "division",
                                              ["Specialty not recorded", big], [1], order)]})
        assert re.search(r"in West division, Cardio \(\$.*\) and Ortho \(\$.*\) instead\.$", ln.text)


def test_the_leading_group_carries_the_figure_for_all_rows_of_its_slice():
    f = finding(1, "year", "amount_paid", "specialty", ["2021"], base=[WEST])
    x, p = amount([WEST], "year", "2021")
    [ln] = said([WEST], [f], {WEST: [line("inside", "year", "specialty", ["2021"], [1])]})
    assert ln.text == (f"Paid money by year, in West division: in 2 of 3 specialties 2021 "
                       f"(${x / 1000:,.1f} thousand, {p} in all) is largest.")
    f = finding(1, "year", "amount_paid", "specialty", ["2021"])        # no name: the whole table
    x, p = amount([], "year", "2021")
    [ln] = said([WHOLE], [f], {WHOLE: [line("inside", "year", "specialty", ["2021"], [1])]})
    assert f"2021 (${x / 1000:,.1f} thousand, {p} in all) is largest." in ln.text


def test_no_single_measure_gives_the_count_only():
    f = finding(1, "specialty", "(varies)", "measure", ["Cardio"], [("stay_days", ["Ortho"])])
    ls = {("measure", "stay_days"): [line("differs-instead", "specialty", "measure", ["Cardio"], [1], ["Ortho"])],
          WEST: [line("inside", "specialty", "measure", ["Cardio"], [1])]}
    [ln] = said([WHOLE, ("measure", "stay_days")], [f], ls)
    assert ln.text == ("Specialty: on 2 of 3 measures Cardio is largest; "
                       "for average stay in days, Ortho instead.")
    [ln] = said([WEST], [f], ls)
    assert ln.text == "Specialty, in West division: on 2 of 3 measures Cardio is largest."


def test_an_average_has_no_share_and_even_has_no_amount():
    f = finding(1, "specialty", "stay_days", "division", ["Cardio"], [("West", ["Ortho"])])
    [ln] = said([WEST], [f], {WEST: [line("differs-instead", "specialty", "division", ["Cardio"], [1], ["Ortho"])]})
    df = made_up.frame()
    mean = df[(df.division == "West") & (df.specialty == "Ortho")].stay_days.mean()
    assert ln.text.endswith(f"in West division, Ortho ({mean:.1f}) instead.") and "%" not in ln.text
    f = finding(1, "year", "amount_paid", "specialty", ["EVEN"], base=[WEST], pattern="EVENNESS")
    [ln] = said([WEST], [f], {WEST: [line("inside", "year", "specialty", ["EVEN"], [1], d="even")]})
    assert ln.text == "Paid money by year, in West division: in 2 of 3 specialties it is spread evenly."


def test_two_lines_that_differ_only_in_figures_are_still_one():
    fs = [finding(i, "specialty", "amount_paid", "division", ["Cardio"], [("West", ["Ortho"])],
                  pattern=p) for i, p in ((1, "OUTSTANDING_FIRST"), (2, "ATTRIBUTION"))]
    fs[1]["n"] = 1
    ls = {WEST: [line("differs-instead", "specialty", "division", ["Cardio"], [1], ["Ortho"]),
                 line("differs-other", "specialty", "division", ["Cardio"], [2], ["Ortho"])]}
    assert len(said([WEST], fs, ls)) == len(said([WEST], fs, ls, figures=False)) == 1


# ---- from the scores to the points -------------------------------------------------
C = dict(settings.JUDGE)


def fact(names=(EAST,)):
    return Line(text="a fact", subject="x", about=frozenset(names))


def insight(names=(EAST,)):
    return Line(text="an insight", subject="", main=False, heading="Insights", about=frozenset(names))


def choose(rows, lines=None, **conf):
    rows = {i: (*r, 0)[:4] for i, r in enumerate(rows, 1)}
    return judge.choose(lines or [insight() for _ in rows], rows, dict(C, **conf))


def test_answers_count_twice():
    rows = [(5, 8, 8), (8, 5, 6), (9, 9, 1)]
    assert choose(rows).points == [3, 2, 1]                       # 26, 27, 28
    assert choose(rows, weight_answers=1).points == [1, 3, 2]     # 21, 19, 19


def test_a_line_that_does_not_answer_is_dropped_whatever_else_it_scores():
    c = choose([(2, 10, 10), (3, 3, 1)])
    assert c.points == [2] and c.dropped == {1: "answers"}


def test_a_line_that_does_not_matter_stays_only_with_a_nine_elsewhere():
    c = choose([(8, 2, 8), (9, 2, 1), (3, 2, 9), (3, 3, 1), (10, 1, 10)])
    assert c.dropped == {1: "matters"} and c.spared == [2, 3, 5]
    assert set(c.points) == {2, 3, 4, 5}


def test_ties_go_to_answers_then_matters_then_unusual_then_the_list():
    # all four add up to 20
    assert choose([(5, 5, 5), (6, 4, 4), (5, 6, 4), (6, 5, 3), (5, 5, 5)]).points == [4, 2, 3, 1, 5]


def test_of_lines_that_repeat_each_other_the_best_stays():
    c = choose([(5, 5, 5), (7, 5, 5, 1), (6, 5, 5, 2), (4, 4, 4)])
    assert c.points == [2, 4] and c.repeats == {1: 2, 3: 2}
    assert c.links == [(2, 1, ""), (3, 2, "")]
    # a dropped line still ties two others together, but is not the one that stays
    c = choose([(2, 9, 9), (5, 5, 5, 1), (6, 5, 5, 1)])
    assert c.points == [3] and c.repeats == {2: 3}


def test_two_facts_never_repeat_each_other():
    c = choose([(5, 5, 5), (7, 5, 5, 1)], [fact(), fact()])
    assert c.points == [2, 1] and c.links == [(2, 1, "both are facts")]
    # a fact and an insight may; and two facts that one insight repeats both stay
    assert choose([(5, 5, 5), (7, 5, 5, 1)], [fact(), insight()]).points == [2]
    c = choose([(5, 5, 5), (7, 5, 5, 1), (6, 5, 5, 1)], [insight(), fact(), fact()])
    assert c.points == [2, 3] and c.repeats == {1: 2}


def test_lines_about_different_names_never_repeat_each_other():
    c = choose([(5, 5, 5), (7, 5, 5, 1)], [insight([EAST]), insight([WEST])])
    assert c.points == [2, 1] and c.links == [(2, 1, "about different names")]
    assert choose([(5, 5, 5), (7, 5, 5, 1)], [insight([EAST]), insight([EAST, CARDIO])]).points == [2, 1]


# ---- a fact and a split of its own are one point --------------------------------------
def total(m="paid", by=("a", "b"), name=EAST):
    """A fact with its total on the line and a detail for each split."""
    at = dict(name=list(name), subject="money", measure=m)
    return Line(text=f"{m} in all", subject="money", main=m == "paid", shows=[at], about=frozenset([name]),
                details=[dict(text=f"{m} by {g} with amounts", shows=[dict(at, grouping=g, member=v, what="share")
                                                                     for v in "xy"]) for g in by])


def split(g="a", m="paid", members="xy", name=EAST):
    at = dict(name=list(name), subject="money", measure=m, grouping=g)
    return Line(text=f"{m}, by {g}", subject="money", main=False, about=frozenset([name]),
                shows=[dict(at, member=v, what="share") for v in members],
                pieces=[dict(text=f"Also {v}.", shows=[dict(at, member=v, what="share")]) for v in members])


def test_a_fact_and_its_splits_take_the_better_place_and_the_next_line_moves_up():
    lines = [total(), split("a"), split("b"), insight(), insight(), insight()]
    rows = [(6, 5, 5), (9, 9, 9), (5, 5, 5), (8, 8, 8), (4, 4, 4), (3, 3, 3)]
    c = choose(rows, lines, max_lines=3)
    assert c.points == [1, 4, 5] and c.joined == {1: [2, 3]}
    assert choose(rows, lines, max_lines=3, join=False).points == [2, 4, 1]
    # the fact first, its split later: the split takes no place
    c = choose([(9, 9, 9), *rows[1:2], *rows[2:]], lines, max_lines=3)
    assert c.points == [1, 4, 5] and c.joined == {1: [2, 3]}
    # nothing left to fill the places with: fewer points
    assert choose(rows[:3], lines[:3]).points == [1]


def test_only_a_split_of_that_very_fact_joins_it():
    for other in (split("a", m="planned"), split("c"), split("a", name=WEST), insight(), total("planned")):
        c = choose([(9, 9, 9), (8, 8, 8)], [total(), other])
        assert c.points == [1, 2] and not c.joined
    # a fact below the cut is not brought in: its split stands alone
    c = choose([(3, 3, 1), (9, 9, 9), (8, 8, 8)], [total(), split("a"), insight()], max_lines=2)
    assert c.points == [2, 3] and not c.joined
    c = choose([(1, 1, 1), (9, 9, 9), (8, 8, 8)], [total(), split("a"), insight()])
    assert c.points == [2, 3] and c.dropped == {1: "answers"}


def test_two_splits_of_one_fact_free_both_their_places():
    lines = [split("a"), split("b"), total(), insight()]
    c = choose([(9, 9, 9), (8, 8, 8), (7, 7, 7), (6, 6, 6)], lines, max_lines=3)
    assert c.points == [3, 4] and c.joined == {3: [1, 2]}


def test_a_joined_split_is_said_once_and_nothing_of_it_is_lost():
    def splits(fact, chosen):
        return tuple([x["text"] for x in part] for part in handover.splits(fact, chosen))
    a, b = "paid by a with amounts", "paid by b with amounts"
    assert splits(total(), []) == ([], [a, b])
    assert splits(total(), [split("b")]) == ([b], [a])
    assert splits(total(), [split("b"), split("a")]) == ([b, a], [])            # the better one first
    # a part that the fact's own detail leaves out is added to it
    assert splits(total(), [split("b", members="xz")]) == ([b + " Also z."], [a])
    # a note on the split stays, and does not keep it from joining
    noted = split("b")
    noted.details = [dict(text="largest in every year", shows=[dict(pattern="b", measure="paid", name=list(EAST))])]
    assert choose([(9, 9, 9), (8, 8, 8)], [total(), noted]).joined == {1: [2]}
    assert splits(total(), [noted]) == ([b], ["largest in every year", a])


def by_topic(**conf):
    """A question with no place in it: each fact's splits are lines of their own."""
    p = scorer(**conf)
    topic = next(i for i, (k, _) in enumerate(p.topics.items, 1) if k == "paid")
    given = dict(names=[CARDIO], topics=[topic])
    return p, given, p.run("x", None, dict(given))


def value_of(ln, show):
    """The share a line gives a part; what is nought is not worth a word."""
    return next((f["value"] for f in ln.figures if f["what"] == "part" and f["part"] == [
        show.get("grouping"), show.get("member")]), 1)


def pairs(r):
    return {(i, j) for i, a in enumerate(r.lines, 1) for j, b in enumerate(r.lines, 1) if judge.told_by(a, b)}


def test_a_whole_run_gives_the_writer_each_split_once():
    p, given, old = by_topic(join=False)
    assert pairs(old) and old.points == list(range(1, len(old.lines) + 1)) and not old.joined
    p, given, r = by_topic()
    own = {j for _, j in pairs(r)}
    assert [ln.text for ln in r.lines] == [ln.text for ln in old.lines]              # the judge sees the same list
    assert own and not own & set(r.points) and {j for js in r.joined.values() for j in js} == own
    assert set(r.points) | own == set(range(1, len(r.lines) + 1))                    # in list order too, with no model
    for limit in (None, 1):                                 # with no room for detail the chosen splits still go in
        text = handover.points(r, limit)[0]
        for fact, ln in ((r.lines[i - 1], r.lines[j - 1]) for i, js in r.joined.items() for j in js):
            told = judge.told_by(fact, ln)
            assert all(text.count(d["text"]) == 1 for d in told) and ln.text not in text
            held = [*fact.shows, *(s for d in told for s in d["shows"]),
                    *(s for x in ln.pieces if x["text"] in text for s in x["shows"])]
            assert all(s in held or not value_of(ln, s) for s in ln.shows)


def test_a_topics_main_line_joins_its_split_where_that_was_chosen():
    p, given, r = by_topic()
    main = p.main_lines(r)[0]
    j = next(j for i, j in sorted(pairs(r)) if i == main)
    got = p.run("x", model(judge=[reply(len(r.lines), **{f"l{main}": (1, 1, 1), f"l{j}": (9, 9, 9)})]), given)
    assert got.choice.dropped == {main: "answers"} and got.points[0] == main and j in got.joined[main]
    assert got.added == [main] and j not in got.points and any("joined its split" in x for x in got.log)


def test_a_place_that_the_main_line_frees_goes_to_the_judges_next_line():
    p, given, r = by_topic()
    main = p.main_lines(r)[0]
    a, b = [j for i, j in sorted(pairs(r)) if i == main][:2]
    rest = [i for i in r.points if i != main][:3]
    n = len(r.lines)
    low = {f"l{i}": (1, 1, 1) for i in range(1, n + 1)}
    rows = {**low, f"l{a}": (9, 9, 9), f"l{b}": (8, 8, 8), **{f"l{i}": (7 - k, 5, 5) for k, i in enumerate(rest)}}
    p, given, _ = by_topic(max_lines=3)
    got = p.run("x", model(judge=[reply(n, **rows)]), given)
    assert got.choice.points == [a, b, rest[0]] and got.points == [main, rest[0], rest[1]]
    assert got.joined == {main: [a, b]} and rest[2] not in got.points
    # a line the judge dropped never fills a place
    low.update({f"l{a}": (9, 9, 9), f"l{b}": (8, 8, 8)})
    assert p.run("x", model(judge=[reply(n, **low)]), given).points == [main]


def test_a_key_finds_a_joined_split_at_the_place_of_its_fact():
    from DiscoverChat.picker.score import Scorer
    p, given, r = by_topic()
    i, js = next(iter(r.joined.items()))
    key = dict(id="q", names=[CARDIO], must=[dict(say="the split", facts=[
        {k: v for k, v in r.lines[js[0] - 1].shows[0].items() if k not in ("name", "part")}])])
    assert Scorer(p).places(r, key, r.points, set())["must"][0]["at"] == r.points.index(i) + 1


def test_no_more_than_the_limit_and_no_filling_up():
    assert len(choose([(5, 5, 5)] * 40).points) == 25
    assert len(choose([(5, 5, 5)] * 10 + [(1, 5, 5)] * 30).points) == 10


# ---- the reply ---------------------------------------------------------------------
def test_rows_that_cannot_be_used():
    rows = [[1, 5, 5, 5, 0], [2, 11, 5, 5, 0], [3, 5, 0, 5, 0], [99, 5, 5, 5, 0], [4, 5, 5], "x",
            [1, 9, 9, 9, 0], [5, 6, 6, 6, 9], [6, 7, 7, 7, 1], ["7", 8, 8, 8, 7]]
    got, notes = replies.repair_scores(dict(scores=rows), 7, .5)
    assert got == {1: (5, 5, 5, 0), 5: (6, 6, 6, 0), 6: (7, 7, 7, 1), 7: (8, 8, 8, 0)}
    assert len(notes) == 8
    assert replies.repair_scores(dict(scores=rows), 7, .1) is None       # too many lines have none
    assert replies.repair_scores(dict(scores=5), 7, .1) is None and replies.repair_scores(None, 7, .1) is None


def scorer(figures=False, topics=False, **conf):
    base = made_up.with_topics() if topics else yaml.safe_load(made_up.PICKER)
    return made_up.picker(conf=dict(base, judge=conf), figures=figures)


def reply(n, **rows):
    """Every line scores 5, 5, 5, but for l3=(9, 9, 9) and so on."""
    return dict(scores=[[i, *(*rows.get(f"l{i}", (5, 5, 5)), 0)[:4]] for i in range(1, n + 1)])


GIVEN = dict(names=[EAST], topics=[1])


def test_the_shape_of_the_reply_pins_the_line_numbers():
    rows = replies.schema_scores(3)["properties"]["scores"]["prefixItems"]
    assert [r["prefixItems"][0]["const"] for r in rows] == [1, 2, 3]
    assert [r["prefixItems"][4]["maximum"] for r in rows] == [0, 1, 2]            # only an earlier line
    assert "prefixItems" not in replies.schema_scores(3, False)["properties"]["scores"]


def test_a_good_run():
    p = scorer()
    n = len(p.run("x", None, GIVEN).lines)
    ask = model(judge=[reply(n, l3=(9, 9, 9), l2=(1, 1, 1))])
    r = p.run("How is East?", ask, GIVEN)
    assert r.points[0] == 3 and 2 not in r.points and r.choice.dropped == {2: "answers"}
    assert r.scores[3] == (9, 9, 9, 0) and ask.seen[0] == "judge" and not r.first
    assert r.prompts["judge"].count("\n1. ") == 1


def test_a_bad_reply_is_asked_once_more_then_the_list_order_is_used():
    p = scorer()
    n = len(p.run("x", None, GIVEN).lines)
    ask = model(judge=["sorry", reply(n, l3=(9, 9, 9))])
    assert p.run("x", ask, GIVEN).points[0] == 3 and ask.seen.count("judge") == 2
    ask = model(judge=["sorry", reply(n - 2)])                       # two rows short of n: over 1 in 10
    r = p.run("x", ask, GIVEN)
    assert r.points == list(range(1, n + 1)) and ask.seen.count("judge") == 2 and not r.scores
    assert any("fell back" in x for x in r.log)


def test_a_line_without_a_row_gets_the_low_scores():
    p = scorer(may_miss=.3)
    n = len(p.run("x", None, GIVEN).lines)
    r = p.run("x", model(judge=[reply(n - 1)]), GIVEN)
    assert r.scores[n] == (3, 3, 1, 0) and r.points[-1] == n


def test_nothing_left_falls_back_to_the_list_order():
    p = scorer()
    n = len(p.run("x", None, GIVEN).lines)
    r = p.run("x", model(judge=[reply(n, **{f"l{i}": (1, 1, 1) for i in range(1, n + 1)})]), GIVEN)
    assert r.points == list(range(1, n + 1)) and any("every line was dropped" in x for x in r.log)


def test_a_topics_main_line_takes_the_last_place():
    p = scorer(max_lines=3)
    topic = next(i for i, (k, _) in enumerate(p.topics.items, 1) if k == "stay")
    given = dict(names=[EAST], topics=[topic])
    r = p.run("x", None, given)
    i = next(i for i, ln in enumerate(r.lines, 1) if ln.subject == "stay" and ln.main)
    r = p.run("x", model(judge=[reply(len(r.lines), **{f"l{i}": (1, 1, 1)})]), given)
    assert len(r.points) == 3 and r.points[-1] == i and r.added == [i]
    assert any("put last" in x for x in r.log)
    r = p.run("x", model(judge=[reply(len(r.lines), **{f"l{i}": (9, 9, 9)})]), given)
    assert r.points[0] == i and not r.added


def test_lines_dealt_out_or_shuffled_get_their_own_scores_back():
    def by_text(call, prompt, schema):
        """Scores a line by its length and ties the second line to the first."""
        got = re.findall(r"^(\d+)\. (.*)$", prompt, re.M)
        return json.dumps(dict(scores=[[int(i), 5, len(t) % 8 + 3, 5, 1 if i == "2" else 0] for i, t in got]))
    whole = scorer().run("x", by_text, GIVEN)
    want = {i: len(ln.text) % 8 + 3 for i, ln in enumerate(whole.lines, 1)}
    assert {i: s[1] for i, s in whole.scores.items()} == want and whole.scores[2][3] == 1
    deal = scorer(calls=3).run("x", by_text, GIVEN)
    assert {i: s[1] for i, s in deal.scores.items()} == want
    assert deal.scores[4][3] == 1 and deal.scores[5][3] == 2                 # each hand's second line
    assert sorted(k for k in deal.prompts if k.startswith("judge")) == ["judge_1", "judge_2", "judge_3"]
    mixed = scorer(shuffle=7).run("x", by_text, GIVEN)
    assert {i: s[1] for i, s in mixed.scores.items()} == want
    assert mixed.prompts["judge"] != whole.prompts["judge"]
    # every one of the hands must be read
    bad = scorer(calls=3).run("x", lambda c, pr, s: "no" if c == "judge_2" else by_text(c, pr, s), GIVEN)
    assert bad.points == list(range(1, len(bad.lines) + 1))


def test_the_prompt_says_who_asks_and_does_without_it():
    base = dict(yaml.safe_load(made_up.PICKER))
    texts = dict(background="You help a claims officer.\n\nA row is one claim.",
                 officer_needs="Officers decide which claims to check.")
    def shown(conf):
        p = made_up.picker(conf=dict(conf, judge=dict(step="score")))
        return p.run("How is East?", None, GIVEN).prompts["judge"]
    full, bare = shown(dict(base, **texts)), shown(base)
    assert full.startswith(texts["background"] + "\n\n" + texts["officer_needs"] + " Your job is to decide")
    assert bare.startswith("Your job is to decide which lines") and "\0" not in bare
    assert full.endswith(bare)
    assert "\n1. " in bare and '{"scores": [[1, 0, 0, 0, 0], [2, 0, 0, 0, 0]]}' in bare


def test_the_judges_own_opening_changes_nothing_else():
    texts = dict(background="You read a question from a claims officer. A row is one claim.\n\nIt says who paid.",
                 officer_needs="Officers decide which claims to check.")
    def shown(**more):
        p = made_up.picker(conf=dict(yaml.safe_load(made_up.PICKER), judge=dict(step="score"), **{**texts, **more}))
        r = p.run("How is East?", None, GIVEN)
        return r.prompts["judge"], [p.read_prompt(r, t) for t in ("read_question", "read_names", "read_topics")]
    (old, read), (new, read_after) = shown(), shown(judge_opening="You help a claims officer.")
    assert new == old.replace("You read a question from a claims officer.", "You help a claims officer.") != old
    assert read_after == read and read[0].startswith(texts["background"])
    assert shown(judge_opening="You help.", background="")[0].startswith("You help.\n\nOfficers decide")


@pytest.mark.parametrize("text,want", [
    ("One. Two.", "New. Two."), ("One?\n\nTwo.", "New.\n\nTwo."), ("One.", "New."), ("", "New."),
    ("Paid 2.5 per row. Two.", "New. Two."), ("No stop", "New. No stop"), ("A list\n- one. two.", "New. A list\n- one. two."),
])
def test_the_first_sentence_gives_way_to_the_opening(text, want):
    assert prompts.opened_by(text, "New.") == want and prompts.opened_by(text, "") == text


def test_the_weights_come_from_the_settings_and_may_be_fractions():
    p = scorer(weight_matters=1.5)
    n = len(p.run("x", None, GIVEN).lines)
    rows = dict(l2=(6, 9, 5), l3=(7, 6, 7), l4=(8, 6, 4))          # 26, 27, 26, or with a half more: 30.5, 30, 29
    assert p.run("x", model(judge=[reply(n, **rows)]), GIVEN).points[:3] == [2, 3, 4]
    assert scorer().run("x", model(judge=[reply(n, **rows)]), GIVEN).points[:3] == [3, 4, 2]


def test_the_settings_of_the_judge_are_checked():
    for bad in (dict(step="guess"), dict(weight=2), dict(model="maker/judge")):
        with pytest.raises(ValueError):
            made_up.picker(conf=dict(yaml.safe_load(made_up.PICKER), judge=bad))


# ---- figures for the writer, not for the judge ------------------------------------------
def seen_and_given(judge, writer):
    """The numbered lines of the judge's prompt, and the writer's text of each."""
    f = finding(1, "specialty", "amount_paid", "division", ["Cardio"], [("West", ["Ortho"])])
    g = finding(2, "year", "amount_paid", "specialty", ["2021"], base=[WEST])
    ls = {WEST: [line("differs-instead", "specialty", "division", ["Cardio"], [1], ["Ortho"]),
                 line("inside", "year", "specialty", ["2021"], [2])]}
    p = made_up.picker(conf=dict(yaml.safe_load(made_up.PICKER), judge=dict(step="score"),
                                 judge_figures=judge, writer_figures=writer))
    p.patterns = Patterns(build_store([f, g], ls, {1: .9, 2: .8}, {}), p.st, p.t)
    r = p.run("How is West?", None, dict(names=[WEST], topics=[1]))
    seen = dict(re.findall(r"^(\d+)\. (.*)$", r.prompts["judge"], re.M))
    given = dict(re.findall(r"^(\d+)\. (.*)$", handover.points(r)[0], re.M))
    assert r.points == list(range(1, len(r.lines) + 1))              # list order: point 3 is line 3
    return seen, given, [str(i) for i, ln in enumerate(r.lines, 1) if ln.heading == "Insights"]


def test_the_judge_and_the_writer_have_a_switch_each():
    plain, plain_too, own = seen_and_given(False, False)
    full, full_too, _ = seen_and_given(True, True)
    assert plain == plain_too and full == full_too and plain.keys() == full.keys() and len(own) == 2
    assert all("$" not in plain[i] and "$" in full[i] for i in own)
    assert all(plain[i] == full[i] for i in plain if i not in own)       # facts always have theirs
    assert seen_and_given(False, True)[:2] == (plain, full)              # line by line, the same numbers
    assert seen_and_given(True, False)[:2] == (full, plain)


def test_figures_change_neither_the_share_nor_the_order_of_the_matches():
    """The room is shared by the plain sentences, and each line knows its match."""
    def lists(**figures):
        p = shelf(max_insights=12)
        for k, v in figures.items():
            setattr(p.st, k, v)
        return [ln for ln in share_out(p, [CARDIO, EAST]).lines if ln.heading == "Insights"]
    off, on = lists(), lists(writer_figures=True)
    assert [(ln.group, ln.text, ln.about) for ln in off] == [(ln.group, ln.judge_text, ln.about) for ln in on]
    assert all(a.text != b.text and " of " in b.text and b.figures for a, b in zip(off, on))
    assert {ln.group: ln.about for ln in on} == {"Cardio in East division": {CARDIO, EAST}, "East division": {EAST},
                                                "Cardio, all divisions": {CARDIO}}


@pytest.mark.parametrize("judge_figures", [False, True])
@pytest.mark.parametrize("writer_figures", [False, True])
def test_an_insight_that_becomes_a_note_on_a_fact_is_said_as_the_writer_gets_it(judge_figures, writer_figures):
    df = made_up.frame()
    df.loc[(df.division == "East") & (df.year == "2022"), "amount_approved"] *= 9
    p = made_up.picker(df, dict(made_up.with_topics(), judge_figures=judge_figures, writer_figures=writer_figures))
    f = finding(1, "year", "amount_approved", "specialty", ["2022"], base=[EAST])
    p.patterns = Patterns(build_store([f], {EAST: [line("inside", "year", "specialty", ["2022"], [1])]}, {1: .9}, {}),
                          p.st, p.t)
    r = share_out(p, [EAST])
    notes = [d["text"] for ln in r.lines if ln.heading == "Facts" for d in ln.details if "in East division: in " in d["text"]]
    assert len(notes) == 1 and ("in most specialties" not in notes[0]) == ("$" in notes[0]) == writer_figures
    assert not any(ln.heading == "Insights" for ln in r.lines)


def test_without_a_word_in_the_settings_only_the_writer_gets_figures():
    conf = dict(yaml.safe_load(made_up.PICKER))
    p = made_up.picker(conf=conf)
    st = settings.build(conf, p.st.roles, "claims.parquet", "claims")
    assert st.writer_figures and not st.judge_figures and not st.judge_opening


# ---- the hand-over --------------------------------------------------------------------
def test_the_handover_gives_every_line_and_detail_from_the_top_until_it_is_full():
    r = scorer().run("How is East?", None, GIVEN)
    whole, all_ = handover.points(r)
    assert "Main points, most important first. Do not make the same point twice.\n1. " in whole
    assert all_ == [i for i in r.points if r.lines[i - 1].details] and len(all_) > 4
    bare = handover.count_tokens(handover.points(r, 1)[0])
    limit = (bare + handover.count_tokens(whole)) // 2
    text, got = handover.points(r, limit)
    assert handover.count_tokens(text) <= limit
    assert 0 < len(got) < len(all_) and got == all_[:len(got)]             # from the top, none skipped
    assert all(r.lines[i - 1].text in text for i in r.points)
    assert text.count("\n   - ") == sum(len(r.lines[i - 1].details) for i in got)     # whole, or none
    assert handover.points(r, 1)[1] == []                                    # no room: lines only
    assert handover.text(r, limit) == text


def test_a_point_says_whom_it_is_about_only_where_the_list_has_several():
    p = scorer(topics=True)
    one = p.run("x", None, dict(names=[EAST], topics=[1]))
    assert "[" not in handover.points(one, 1)[0]
    both = p.run("x", None, dict(names=[EAST, CARDIO], topics=[1]))
    assert "\n1. [Cardio in East division] " in handover.points(both, 1)[0]
