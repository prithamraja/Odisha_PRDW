"""What is fetched for a question, and in what order: on the made-up table."""
import pytest

from DiscoverChat.picker.listing import number
from DiscoverChat.picker.patterns import Patterns, build_store
from . import made_up
from .test_patterns import finding, line

EAST, WEST, CARDIO, ORTHO = (("division", "East"), ("division", "West"),
                             ("specialty", "Cardio"), ("specialty", "Ortho"))


@pytest.fixture(scope="module")
def p():
    return made_up.picker(conf=made_up.with_topics())


def ask(p, names, topic="money"):
    pos = {k: i for i, (k, _) in enumerate(p.topics.items, 1)}
    return p.run("How is it going?", None, dict(names=names, topics=[pos[topic]]))


def heads(r, kind="Facts"):
    return list(dict.fromkeys(ln.group for ln in r.lines if ln.heading == kind))


@pytest.mark.parametrize("names", [[CARDIO, EAST], [EAST, CARDIO]])
def test_a_place_and_a_subject_are_read_together_whatever_the_order(p, names):
    r = ask(p, names)
    assert (r.names, r.narrow) == ([EAST], [CARDIO])
    assert heads(r) == ["Cardio in East division", "East division", "Cardio, all divisions"]
    text = number(r.lines)
    assert text.startswith("Facts: Cardio in East division\n1. Unpaid money:")
    assert "\nFacts: East division\n" in text and "\nFacts: Cardio, all divisions\n" in text


def test_the_facts_are_filled_in_the_agreed_order(p):
    r = ask(p, [EAST, CARDIO])
    units = [("unpaid", None), ("approved", None), ("paid", "is_paid")]
    by = {g: [(ln.subject, ln.measure) for ln in r.lines if ln.group == g and ln.heading == "Facts"]
          for g in heads(r)}
    both, lead, rest = by.values()
    assert both[:3] == lead[:3] == units and rest == units       # on topic first; the subject's only that
    assert len(both) > 3 and len(both) + len(lead) + len(rest) <= p.st.counts["max_facts"]


def test_a_short_list_drops_the_last_groups_first():
    conf = dict(made_up.with_topics(), counts=dict(max_facts=10))
    p = made_up.picker(conf=conf)
    r = ask(p, [EAST, CARDIO])
    whole = len(p.facts.about([EAST], [CARDIO]))
    assert sum(ln.heading == "Facts" for ln in r.lines) == 10
    assert sum(ln.group == "Cardio in East division" for ln in r.lines) == whole
    assert "Cardio, all divisions" not in heads(r)


def test_a_share_says_what_it_is_a_share_of(p):
    df = made_up.frame()
    r = ask(p, [EAST, CARDIO], "steps")
    ln = next(ln for ln in r.lines if ln.subject == "count" and ln.group == "Cardio in East division")
    n, of = ((df.division == "East") & (df.specialty == "Cardio")).sum(), (df.specialty == "Cardio").sum()
    assert f"{n} claims, {n / of:.0%} of the total for Cardio in all divisions together" in ln.text
    rate = next(ln for ln in r.lines if ln.subject == "unpaid" or ln.subject == "count")
    texts = [ln.text for ln in r.lines if ln.group == "Cardio in East division"]
    assert not any("% across all divisions" in t or "total for all divisions" in t for t in texts)
    # the place on its own is still read against everything
    place = next(ln for ln in r.lines if ln.subject == "count" and ln.group == "East division")
    assert "of the total for all divisions together" in place.text and rate


def test_too_few_rows_together_give_one_count_line_then_the_place():
    conf = dict(made_up.with_topics(), counts=dict(narrow_min_rows=300))
    p = made_up.picker(conf=conf)
    r = ask(p, [EAST, CARDIO])
    n = int(p.t.where([EAST, CARDIO]).sum())
    assert r.lines[0].text == f"Number of claims: {n} claims. Too few to say more about."
    assert [ln.group for ln in r.lines[:3]] == ["Cardio in East division", "East division", "East division"]
    # the room left goes to the place's other facts, under the place's heading
    assert heads(r) == ["Cardio in East division", "East division", "Cardio, all divisions"]
    assert sum(ln.group == "East division" for ln in r.lines) > 3


def test_any_number_of_narrowing_names(p):
    r = ask(p, [("year", "2022"), ORTHO, EAST])
    assert r.names == [EAST] and r.narrow == [ORTHO, ("year", "2022")]
    assert heads(r)[0] == "Ortho, 2022, in East division"
    assert heads(r)[-1] == "Ortho, 2022, all divisions"


def test_two_names_of_one_kind_stay_side_by_side_also_when_narrowed(p):
    r = ask(p, [EAST, CARDIO, WEST])
    assert r.names == [EAST, WEST] and r.narrow == [CARDIO]
    assert heads(r)[0] == "East division and West division, Cardio"
    assert "East division:" in r.lines[0].text and "West division:" in r.lines[0].text
    # two subjects in one place: the subjects stand side by side
    r = ask(p, [CARDIO, EAST, ORTHO])
    assert r.names == [CARDIO, ORTHO] and r.narrow == [EAST]
    assert heads(r) == ["Cardio and Ortho, East division", "East division", "Cardio and Ortho"]
    # two of each: every name is used
    r = ask(p, [CARDIO, EAST, ORTHO, WEST])
    assert r.names == [EAST, WEST] and r.narrow == [("specialty", ("Cardio", "Ortho"))]


def test_a_wider_place_adds_nothing_to_a_place_inside_it(p):
    r = ask(p, [("district", "E1"), EAST])
    assert r.names == [("district", "E1")] and r.narrow == []
    # a place outside it is not a narrowing: each on its own, no empty group
    r = ask(p, [("district", "W1"), EAST])
    assert heads(r)[0] != "W1, East division" and len(heads(r)) == 2


def test_with_no_place_the_topics_facts_take_turns(p):
    for names in ([], [CARDIO]):
        r = ask(p, names)
        fs = [(ln.subject, ln.main) for ln in r.lines if ln.heading == "Facts"]
        assert fs[:3] == [("unpaid", True), ("approved", True), ("paid", True)]
        assert fs[3:6] == [("unpaid", False), ("approved", False), ("paid", False)]
        assert len(fs) <= p.st.counts["max_facts"]
    # each fact's splits come with the most uneven one first
    ls = [ln for ln in ask(p, []).lines if ln.subject == "unpaid" and not ln.main]
    assert [ln.order for ln in ls] == sorted(ln.order for ln in ls)


# ---- insights ---------------------------------------------------------------
def store(p, findings, lines, scores):
    p.patterns = Patterns(build_store(findings, lines, scores, {}), p.st, p.t)
    return p


@pytest.fixture()
def q():
    """East: an insight about heart care there, two of its own, one on topic."""
    fs = [finding(1, "year", "amount_paid", "division", ["2021"], [("East", ["2022"])], base=[CARDIO]),
          finding(2, "year", "stay_days", "division", ["2021"], [("East", ["2023"])]),
          finding(3, "specialty", "amount_paid", "division", ["Ortho"], [("East", ["Cardio"])]),
          finding(4, "year", "amount_paid", "division", ["2023"], base=[CARDIO]),
          finding(5, "year", "amount_paid", "specialty", ["2022"], [("Ortho", ["2021"])], base=[EAST])]
    ls = {EAST: [line("differs-instead", "year", "division", ["2021"], [1], ["2022"]),
                 line("differs-instead", "year", "division", ["2021"], [2], ["2023"]),
                 line("differs-instead", "specialty", "division", ["Ortho"], [3], ["Cardio"]),
                 line("inside", "year", "specialty", ["2022"], [5])],
          CARDIO: [line("inside", "year", "division", ["2023"], [4])],
          ORTHO: [line("differs-instead", "year", "specialty", ["2022"], [5], ["2021"])]}
    return store(made_up.picker(conf=made_up.with_topics()), fs, ls, {1: .2, 2: .9, 3: .5, 4: .8, 5: .3})


def said(r):
    return [(ln.group, ln.text) for ln in r.lines if ln.heading == "Insights"]


def test_insights_about_both_come_first_then_the_places_then_the_subjects(q):
    got = said(ask(q, [CARDIO, EAST]))
    assert [g for g, _ in got] == ["Cardio in East division"] * 2 + ["East division"] * 2 + \
        ["Cardio, all divisions"]
    # inside the first two groups: on topic by score, whatever overlaps
    assert "Cardio instead" in got[0][1] and "within Cardio" in got[1][1]
    # the place's on-topic insight comes before a better scored one off topic
    assert got[2][1].startswith("Paid money by year, in East division") and "stay" in got[3][1]


def test_when_the_other_name_is_the_exception_it_is_said_so(q):
    got = said(ask(q, [ORTHO, EAST]))
    assert got[0] == ("Ortho in East division", "Paid money by specialty: in most divisions Ortho is "
                      "largest; in East division, Cardio instead.")
    assert got[1] == ("Ortho in East division", "Paid money by year, within East division: in most "
                      "specialties 2022 is largest; in Ortho, 2021 instead.")
    assert not any("in most specialties 2022 is largest." in t for _, t in got)    # not told twice


def test_an_insight_that_only_touches_both_names_is_not_about_both():
    # mined together, but what it says of East does not speak of Cardio
    fs = [finding(1, "specialty", "amount_paid", "division", ["Ortho"],
                  [("East", ["Dental"]), ("West", ["Cardio"])])]
    ls = {EAST: [line("differs-instead", "specialty", "division", ["Ortho"], [1], ["Dental"])],
          CARDIO: [line("leads", "specialty", "division", ["Ortho"], [1])]}
    p = store(made_up.picker(), fs, ls, {1: .5})
    r = p.run("x", None, dict(names=[EAST, CARDIO], topics=[p.topics.general]))
    assert [g for g, _ in said(r)] == ["East division", "Cardio, all divisions"]


def test_under_a_general_question_every_insight_is_on_topic(q):
    assert "stay" in said(ask(q, [EAST], "overall"))[0][1]        # the best score of all
    assert "stay" in said(ask(q, [EAST], "money"))[-1][1]


def test_an_insight_that_repeats_a_fact_becomes_a_note_on_it():
    df = made_up.frame()
    df.loc[(df.division == "East") & (df.year == "2022"), "amount_approved"] *= 9
    p = made_up.picker(df, made_up.with_topics())
    fact = next(ln for ln in p.facts.about([EAST]) if ln.subject == "approved")
    assert " 2022: " in fact.text                                 # the part the fact names
    said_by = {
        "the same news": (finding(1, "year", "amount_approved", "specialty", ["2022"], base=[EAST]), True),
        "about less than East": (finding(1, "year", "amount_approved", "district", ["2022"],
                                         base=[EAST, CARDIO]), False),
        "another part": (finding(1, "year", "amount_approved", "specialty", ["2021"], base=[EAST]), False),
        "two parts": (finding(1, "year", "amount_approved", "specialty", ["2021", "2022"],
                              base=[EAST]), False),
        "another measure": (finding(1, "year", "amount_paid", "specialty", ["2022"], base=[EAST]), False)}
    for why, (f, merged) in said_by.items():
        store(p, [f], {EAST: [line("inside", "year", f["ext"], f["lead"], [1])]}, {1: .9})
        r = ask(p, [EAST], "overall")
        notes = [d["text"] for ln in r.lines if ln.heading == "Facts" for d in ln.details]
        note = "Approved money by year, in East division: in most specialties 2022 is largest."
        assert (len(said(r)) == 0) == merged and (note in notes) == merged, why


def test_two_names_share_the_room_and_what_rests_on_both_comes_first():
    fs = [finding(1, "year", "amount_paid", "division", ["2021"], [("East", ["2022"]), ("West", ["2023"])])]
    ls = {EAST: [line("differs-instead", "year", "division", ["2021"], [1], ["2022"])],
          WEST: [line("differs-instead", "year", "division", ["2021"], [1], ["2023"])]}
    news = [("specialty", "Cardio"), ("specialty", "Ortho"), ("preauth", "Requested"), ("preauth", "Approved")]
    for i, (b, lead) in enumerate(news * 2, 2):         # every line of East's scores higher
        n = EAST if i < 6 else WEST
        fs.append(finding(i, b, "amount_paid", "year", [lead], base=[n]))
        ls[n].append(line("inside", b, "year", [lead], [i]))
    conf = dict(made_up.with_topics(), counts=dict(max_insights=6))
    p = store(made_up.picker(conf=conf), fs, ls, {i: 1 - i / 10 for i in range(1, 10)})
    got = [t for _, t in said(ask(p, [EAST, WEST], "overall"))]
    assert len(got) == 6
    assert "2022 instead" in got[0] and "2023 instead" in got[1]
    assert ["East" in t for t in got[2:]] == [True, False, True, False]
