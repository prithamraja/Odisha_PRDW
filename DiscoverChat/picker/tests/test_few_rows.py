"""Few rows (WP-D25): several names together, or a stage that the question names.
What is said on the made-up table; then, on every deployment whose cleaned table
is on this machine, each figure worked out again with plain pandas from the
line's words, sharing no arithmetic with the picker.
"""
import re

import pandas as pd
import pytest
import yaml

from DiscoverChat.picker import settings, words as w
from DiscoverChat.picker.flow import Picker
from DiscoverChat.picker.table import Table
from . import made_up
from .test_fetch import CARDIO, EAST, ORTHO, WEST, ask, heads
from .test_less_and_changed import CASES, VIEWS

PAID, SENT = ("claim_status", "Paid"), ("claim_status", "Submitted")
NOT_PLAIN = re.compile(r"%|[Tt]oo few|highest|lowest|largest|smallest|against|\bnan\b|None")


# ---- the recount -------------------------------------------------------------
def rows(df, where):
    """The rows of a table whose groupings are text."""
    for c, v in where:
        df = df[df[c] == str(v)]
    return df


def add(x) -> float | None:
    return None if x.isna().all() else float(x.sum())


def nothing_or(k) -> str:
    return w.number(k) if k else "none"


def expected(st, d, s, m):
    """How one fact of the line must read, from the rows alone."""
    name = st.measure_name(m) if m else s.name
    if s.kind == "stages":
        n = {v: int((d[s.column].astype(str) == v).sum()) for v in d[s.column].astype(str).unique()}
        if len(n) == 1:
            return [("all " if len(d) > 1 else "") + st.say(s.column, next(iter(n)))]
        assert sum(n.values()) == len(d)
        return [f"{w.number(k)} {st.say(s.column, v)}" for v, k in n.items()]
    if s.kind == "yes_no" and st.roles.kinds[m] == "yes_no":
        for c, v in s.rate_where.items():
            d = d[d[c].isin(v)]
        d = d[d[m].notna()]
        word = s.rate_rows_word or st.rows.many
        return [f"{name}: {nothing_or(int(d[m].sum()))} of {w.number(len(d))} {word}" if len(d)
                else f"{name}: there are no {word}"]
    x = add(d[m] - d[s.to]) if s.kind == "gap" else add(d[m])
    if s.kind == "gap":
        return [f"{s.name}: {w.money(abs(x), st.money)}" if x else f"{s.name}: no"]
    if not x:
        return [f"no {name}" + (" recorded" if x is None else "")]
    if st.roles.kinds[m] == "average":
        return [f"{name} {w.number(x / d[m].notna().sum())}"]
    return [f"{name} {w.money(x, st.money)}" if st.roles.kinds[m] == "money" else f"{w.number(x)} {name}"]


def check(st, df, ln, where, topics=()) -> int:
    """One plain line against the table: all it should say is there, each figure
    is right, and no number is left that was not worked out here. Returns how
    many facts were compared."""
    d, text, wants = rows(df, where), ln.text, []
    assert not NOT_PLAIN.search(text), text
    if not len(d):
        assert text.endswith(f"No {st.rows.many}."), text
        return 1
    n_rows = f"{w.number(len(d))} {st.rows.one if len(d) == 1 else st.rows.many}"
    for k, m in st.small_line:                # every fact of the settings
        s = st.subject(k)
        for x in [m] if m else s.own_measures() or [*s.measures[:1], None][:1]:
            wants += expected(st, d, s, None if s.kind == "stages" else x) if s.kind != "count" else []
    for f in ln.figures:                      # and those a topic adds: the figures say which
        g, m = rows(df, f["where"]), f.get("measure")
        assert set(map(tuple, where)) <= set(map(tuple, f["where"]))
        if f["what"] == "rows":
            assert len(g) == f["value"], (f, text)
            col = [c for c, _ in f["where"] if c not in {c for c, _ in where}]
            if col and col[0] not in {s.column for s in st.subjects}:
                wants.append(f"{w.number(len(g))} of {n_rows}")            # rows with something missing
            continue
        gap = isinstance(m, tuple)
        x = add(g[m[0]] - g[m[1]]) if gap else add(g[m])
        x = x / g[m].notna().sum() if not gap and st.roles.kinds[m] == "average" else x
        assert x == pytest.approx(f["value"]), (f, text)
        s = next(s for s in st.subjects if (s.kind == "gap") == gap and
                 ((s.measures[0], s.to) == m if gap else m in s.measures))
        wants += expected(st, d, s, m[0] if gap else m)
    for t in topics:                          # a topic about something else has added its first fact
        s = st.subject(t.facts[0][0])
        assert s.key in {a["subject"] for a in ln.shows} \
            or {*s.measures, *([s.to] if s.to else [])} <= {a.get("measure") for a in ln.shows}, (t.key, text)
    left = text.lower()
    for want in sorted({n_rows, *wants}, key=len, reverse=True):
        assert want.lower() in text.lower(), (want, text)
        left = left.replace(want.lower(), "")
    for c, v in where:                        # a name may hold a number of its own
        left = left.replace(st.say(c, v).lower(), "")
    assert not re.search(r"\d", left), (left, text)
    return len(set(wants)) + 1


# ---- the made-up table --------------------------------------------------------
def small(few=300, **more):
    """The made-up deployment, where fewer than ``few`` claims are few."""
    return made_up.picker(conf=dict(made_up.with_topics(), counts=dict(narrow_min_rows=few), **more))


def plain(r) -> list:
    return [ln.text for ln in r.lines if ln.opens]


def test_the_plain_line_holds_the_count_the_stages_and_the_money():
    p, df = small(), made_up.frame()
    r = ask(p, [EAST, CARDIO], "overall")
    d = df[(df.division == "East") & (df.specialty == "Cardio")]
    at = d.claim_status.value_counts()
    assert plain(r) == [f"{len(d)} claims: " + "; ".join(f"{k} {v}" for v, k in at.items())
                        + f". Claimed money ${d.amount_claimed.sum() / 1000:.1f} thousand."]
    assert at.is_monotonic_decreasing and check(p.st, df, r.lines[0], [EAST, CARDIO])


@pytest.mark.parametrize("topic,adds", [("money", "Unpaid money: $"), ("steps", None), ("overall", None)])
def test_a_topic_about_something_else_adds_its_first_fact(topic, adds):
    p = small()
    r = ask(p, [EAST, CARDIO], topic)
    base = plain(ask(p, [EAST, CARDIO], "overall"))[0]
    line = plain(r)[0]
    assert line.startswith(base) and (line == base if adds is None else line[len(base):].startswith(f" {adds}"))
    assert check(p.st, made_up.frame(), r.lines[0], [EAST, CARDIO], p.topics.chosen(r.topics))


def topic(*facts):
    return [dict(key="one", name="One", facts=list(facts)),
            dict(key="all", name="All", general=True, facts=["count"])]


@pytest.mark.parametrize("facts,says", [
    ([{"paid": "is_paid"}], "Is paid: {paid} of {n} claims."),
    (["approved"], ", approved money $"),                          # amounts share a sentence
    (["missing"], "{blank} of {n} claims "),
    (["stay"], ", average stay in days {stay:.1f}."),
])
def test_each_kind_of_first_fact_is_said_as_a_count_or_an_amount(facts, says):
    df = made_up.frame()
    p = made_up.picker(conf=dict(yaml.safe_load(made_up.PICKER), counts=dict(narrow_min_rows=300),
                                 topics=topic(*facts)))
    d = df[(df.division == "East") & (df.year == "2022")]
    r = ask(p, [EAST, ("year", "2022")], "one")
    assert says.format(n=len(d), paid=int(d.is_paid.sum()), stay=d.stay_days.mean(),
                       blank=(d.specialty == "Specialty not recorded").sum()) in r.lines[0].text
    assert check(p.st, df, r.lines[0], [EAST, ("year", "2022")], p.topics.chosen(r.topics))


def test_nothing_and_nothing_recorded_are_not_the_same():
    df = made_up.frame()
    here = (df.division == "East") & (df.specialty == "Cardio")
    df.loc[here, ["amount_claimed", "amount_approved", "is_paid"]] = [0.0, float("nan"), 0.0]
    conf = dict(yaml.safe_load(made_up.PICKER), counts=dict(narrow_min_rows=300),
                topics=topic("approved") + [dict(key="two", name="Two", facts=[{"paid": "is_paid"}])])
    p = made_up.picker(df, conf)
    assert "No claimed money, no approved money recorded." in ask(p, [EAST, CARDIO], "one").lines[0].text
    assert f"Is paid: none of {here.sum()} claims." in ask(p, [EAST, CARDIO], "two").lines[0].text


def test_an_amount_of_nothing_gives_way_to_the_next_of_the_same_subject():
    df = made_up.frame()
    df["amount_approved"] = 0.0
    conf = dict(yaml.safe_load(made_up.PICKER), counts=dict(narrow_min_rows=300))
    conf["subjects"].append(dict(key="both", name="Both", kind="amount",
                                 measures=["amount_approved", "amount_paid"]))
    conf["topics"] = topic({"both": "amount_approved"}, {"both": "amount_paid"})
    line = ask(made_up.picker(df, conf), [EAST, CARDIO], "one").lines[0].text
    assert "paid money $" in line and "approved" not in line


def test_all_at_one_stage_and_a_single_row():
    df = made_up.frame()
    here = (df.division == "East") & (df.specialty == "Cardio")
    df.loc[here, "claim_status"] = "Paid"
    p = made_up.picker(df, dict(made_up.with_topics(), counts=dict(narrow_min_rows=300)))
    assert ask(p, [EAST, CARDIO]).lines[0].text.startswith(f"{here.sum()} claims: all Paid. ")
    df = pd.concat([df[~here], df[here].head(1)], ignore_index=True)
    p = made_up.picker(df, dict(made_up.with_topics(), counts=dict(narrow_min_rows=300)))
    assert ask(p, [EAST, CARDIO]).lines[0].text.startswith("1 claim: Paid. ")


def test_rows_with_no_stage_recorded_are_told_too():
    df = made_up.frame()
    here = df.index[(df.division == "East") & (df.specialty == "Cardio")]
    df.loc[here[:3], "claim_status"] = "Step not recorded"
    p = made_up.picker(df, dict(made_up.with_topics(), counts=dict(narrow_min_rows=300)))
    p.st.roles.not_recorded["claim_status"] = ["Step not recorded"]
    r = ask(p, [EAST, CARDIO], "overall")
    assert "; 3 step not recorded. " in r.lines[0].text
    assert sum(f["value"] for f in r.lines[0].figures if f["what"] == "rows") == 2 * len(here)


def test_compared_names_have_a_line_each_and_none_is_said_so():
    df = made_up.frame()
    df = df[~((df.division == "West") & (df.specialty == "Cardio"))]
    p = made_up.picker(df, dict(made_up.with_topics(), counts=dict(narrow_min_rows=300)))
    r = ask(p, [EAST, WEST, CARDIO])
    n = ((df.division == "East") & (df.specialty == "Cardio")).sum()
    assert plain(r)[0].startswith(f"East division. {n} claims: ") and plain(r)[1:] == ["West division. No claims."]
    assert heads(r)[0] == "East division and West division, Cardio" and len(r.lines) > 2
    for ln, nm in zip(r.lines, (EAST, WEST)):
        assert check(p.st, df, ln, [nm, CARDIO])
    # a stage beside them: nothing is said of a name that has no rows
    assert [t for t in plain(ask(p, [EAST, WEST, CARDIO, PAID])) if "West" in t] == ["West division. No claims."]


def test_a_deployment_that_does_not_say_what_the_line_holds_gets_the_count():
    conf = dict(made_up.with_topics(), counts=dict(narrow_min_rows=300))
    conf.pop("small_line")
    p = made_up.picker(conf=conf)
    n = int(p.t.where([EAST, CARDIO]).sum())
    assert plain(ask(p, [EAST, CARDIO], "overall")) == [f"{n} claims."]
    conf["small_line"] = ["nothing"]
    with pytest.raises(ValueError, match="small_line.*nothing"):
        made_up.picker(conf=conf)


def test_a_stage_with_few_rows_and_the_rest_few_too():
    p, df = small(), made_up.frame()
    r, without = ask(p, [EAST, CARDIO, PAID], "steps"), ask(p, [EAST, CARDIO], "steps")
    d = df[(df.division == "East") & (df.specialty == "Cardio")]
    k = (d.claim_status == "Paid").sum()
    assert r.lines[0].text == f"Paid: {k} of {len(d)} claims."
    assert (r.names, r.narrow, r.stages) == ([EAST], [CARDIO], [PAID])
    # and then as if it had not been named
    assert [ln.text for ln in r.lines[1:]] == [ln.text for ln in without.lines] and len(plain(r)) == 2
    assert heads(r) == heads(without)


def test_a_stage_with_few_rows_and_the_rest_not_few():
    p, df = small(100), made_up.frame()
    d = df[(df.division == "East") & (df.specialty == "Cardio")]
    k = (d.claim_status == "Paid").sum()
    assert k < 100 <= len(d)
    r, without = ask(p, [EAST, CARDIO, PAID], "steps"), ask(p, [EAST, CARDIO], "steps")
    assert plain(r) == [f"Paid: {k} of {len(d)} claims."] and plain(without) == []
    facts = lambda r: [ln.text for ln in r.lines if ln.heading == "Facts"]
    assert facts(r)[1:] == facts(without)[:len(facts(r)) - 1]
    assert r.lines[1].group == "Cardio in East division" and r.lines[1].subject == "step"
    assert len(facts(r)) <= p.st.counts["max_facts"]
    # enough rows at the stage: nothing changes
    r = ask(small(k), [EAST, CARDIO, PAID], "steps")
    assert plain(r) == [] and r.stages == [] and heads(r)[0] == "Cardio, Paid, in East division"


def test_a_stage_that_nothing_is_at_yet():
    df = made_up.frame()
    here = (df.division == "East") & (df.specialty == "Cardio")
    df.loc[here, "claim_status"] = "Submitted"
    for few in (30, 300):
        p = made_up.picker(df, dict(made_up.with_topics(), counts=dict(narrow_min_rows=few)))
        r = ask(p, [EAST, CARDIO, PAID], "steps")
        assert r.lines[0].text == f"Paid: none of {here.sum()} claims."
        assert [f["value"] for f in r.lines[0].figures] == [here.sum(), 0]


def test_a_stage_beside_one_name_beside_two_and_two_stages():
    p, df = small(), made_up.frame()
    n = {d: (df.division == d).sum() for d in ("East", "West")}
    k = {(d, s): ((df.division == d) & (df.claim_status == s)).sum() for d in n for s in ("Paid", "Submitted")}
    # one name is no combination: its normal facts follow
    r = ask(p, [EAST, PAID], "steps")
    assert plain(r) == [f"Paid: {k['East', 'Paid']} of {n['East']} claims."]
    assert heads(r) == ["East division"] and [ln.text for ln in r.lines[1:]] == \
        [ln.text for ln in ask(p, [EAST], "steps").lines]
    assert plain(ask(p, [EAST, WEST, PAID], "steps")) == [
        f"{d} division. Paid: {k[d, 'Paid']} of {n[d]} claims." for d in n]
    r = ask(p, [PAID, EAST, SENT], "steps")                   # stages compared: the place leads again
    assert r.names == [EAST] and set(r.stages) == {PAID, SENT}
    assert plain(r) == [" ".join(f"{s}: {k['East', s]} of {n['East']} claims." for _, s in r.stages)]
    # a stage that no subject is about is counted all the same
    r = ask(p, [EAST, ("preauth", "Rejected")], "steps")
    assert plain(r)[0].startswith("Rejected: ") and r.lines[0].subject == "count"
    # and a stage on its own is a name like any other
    assert plain(ask(p, [PAID], "steps")) == []


def test_places_that_have_nothing_in_common_are_left_as_they_were():
    r = ask(small(), [("district", "W1"), EAST, PAID], "steps")
    assert r.stages == [] and plain(r) == []


# ---- the real tables ------------------------------------------------------------
@pytest.fixture(scope="module", params=CASES, ids=lambda c: c[1])
def real(request):
    pack, view = request.param
    st = settings.load(str(pack), view)
    df = pd.read_parquet(VIEWS / st.file)
    text = df.assign(**{c: df[c].astype(str) for c in st.groupings})
    return Picker(Table(df, st.roles, st.groupings), st, None), text


def small_pairs(p):
    """Every place with every value of the first kind that is no place, where
    they have few rows together."""
    what = next(c for c in p.st.match_order if c not in p.st.place_columns)
    for c in p.st.place_columns:
        for v in p.t.values[c]:
            for x in p.t.values[what]:
                if x not in p.st.not_recorded(what) \
                        and p.facts.rows((c, v), [(what, x)]) < p.st.counts["narrow_min_rows"]:
                    yield (c, v), (what, x)


def count_again(p, df, every=1, every_topic=True) -> tuple:
    """(pairs, facts compared). All of them take some minutes; the test takes a part."""
    pairs, facts, ts = 0, 0, p.st.topics
    at = {c: dict(iter(df.groupby(c))) for c in p.st.place_columns}
    for i, (place, what) in enumerate(list(small_pairs(p))[::every]):
        d = at[place[0]][place[1]]
        d = d[d[what[0]] == what[1]]
        for t in ts if every_topic else [ts[i % len(ts)]]:
            [ln] = p.facts.small_lines([place], [what], [t])
            facts += check(p.st, d, ln, [place, what], [t])
        pairs += 1
    return pairs, facts


def test_small_pairs_counted_again(real):
    pairs, facts = count_again(*real, every=5, every_topic=False)
    assert pairs > 100 and facts > 3 * pairs


def test_a_stage_with_few_rows_counted_again(real):
    """Some of each: with the rest few too, and with the rest not few."""
    p, df = real
    what = next(c for c in p.st.match_order if c not in p.st.place_columns)
    few, wide = p.st.counts["narrow_min_rows"], p.st.place_columns[0]
    col = next(c for c in p.st.roles.stages if p.st.kinds[c].name)
    cases = {True: [], False: []}
    for v in p.t.values[wide]:
        for x in p.t.values[what]:
            of = p.facts.rows((wide, v), [(what, x)])
            for stage in p.st.roles.stages[col]:
                if of and p.facts.rows((wide, v), [(what, x), (col, stage)]) < few:
                    cases[of < few].append(((wide, v), (what, x), (col, stage)))
    for small_too, found in cases.items():
        assert len(found) > 50
        for place, thing, stage in found[::len(found) // 6]:
            d = rows(df, [place, thing])
            r = p.run("x", None, dict(names=[place, thing, stage], topics=[p.topics.general]))
            k = len(rows(d, [stage]))
            assert r.lines[0].text == (f"{w.cap(p.st.say(*stage))}: {nothing_or(k)} of {w.number(len(d))} "
                                       f"{p.st.rows.one if len(d) == 1 else p.st.rows.many}.")
            assert len(plain(r)) == 1 + small_too and r.lines[1].group == r.lines[0].group
            if small_too:
                assert check(p.st, d, r.lines[1], [place, thing])
