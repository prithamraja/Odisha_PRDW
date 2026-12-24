"""How the insights are shared out (WP-D31): the matches of a question and their
order, how many lines each one gives, the order inside a match, and what happens
without the embedding service. No service is called: its vectors are made up.
"""
import json
import time

import httpx
import numpy as np
import pytest

from DiscoverChat.picker import closeness
from DiscoverChat.picker.fetch import Fetch
from DiscoverChat.picker.patterns import Patterns, build_store, save_store, scaled, share
from . import made_up
from .test_fetch import CARDIO, EAST, ORTHO, WEST
from .test_patterns import finding, line

Y21, Y22, NOT_OK, W1 = ("year", "2021"), ("year", "2022"), ("preauth", "Rejected"), ("district", "W1")


# ---- the matches of a question, the closest first ------------------------------
def matches(names, **more):
    p = made_up.picker(conf=dict(made_up.with_topics(), **more))
    f = Fetch(p.st, p.facts, p.names, p.topics, None)
    return [g.label for g in f.matches(*p.names.split_roles(names))]


@pytest.mark.parametrize("names,says", [
    ([], ["all divisions together"]),
    ([EAST], ["East division"]),
    ([CARDIO, EAST], ["Cardio in East division", "East division", "Cardio, all divisions"]),
    ([Y22, CARDIO, EAST], ["Cardio, 2022, in East division", "Cardio in East division", "2022 in East division",
                           "Cardio, 2022, all divisions", "East division"]),
    ([NOT_OK, Y22, CARDIO, EAST], [
        "Cardio, 2022, Rejected, in East division", "Cardio, 2022, in East division",
        "Cardio, Rejected, in East division", "2022, Rejected, in East division", "Cardio, 2022, Rejected, all divisions"]),
])
def test_more_names_come_first_then_the_order_of_kinds(names, says):
    assert matches(names) == says


def test_the_order_of_kinds_and_the_limit_are_settings():
    assert matches([Y22, CARDIO, EAST], counts=dict(max_matches=9))[4:] == [
        "East division", "Cardio, all divisions", "2022, all divisions"]
    assert matches([Y22, CARDIO, EAST], counts=dict(max_matches=2)) == [
        "Cardio, 2022, in East division", "Cardio in East division"]
    assert matches([CARDIO, EAST], match_order=["specialty", "division"])[1:] == [
        "Cardio, all divisions", "East division"]


def test_names_side_by_side_count_as_one():
    assert matches([EAST, WEST]) == ["East division and West division"]
    assert matches([EAST, WEST, CARDIO]) == ["East division and West division, Cardio",
                                             "East division and West division", "Cardio, all divisions"]
    assert matches([EAST, CARDIO, ORTHO]) == ["Cardio and Ortho, East division", "East division", "Cardio and Ortho"]


def test_a_match_that_cannot_exist_is_left_out_unless_it_is_all_the_names():
    assert matches([W1, EAST]) == ["East division, W1", "East division", "W1"]
    got = matches([W1, EAST, CARDIO], counts=dict(max_matches=9))
    assert len(got) == 6 and "W1" in got[0] and "East" in got[0]
    assert not any("W1" in g and "East" in g for g in got[1:])


# ---- how many lines each match gives ---------------------------------------------
MANY = 999


@pytest.mark.parametrize("why,have,room,gives", [
    ("three matches", [6, MANY, MANY], 60, [6, 36, 18]),
    ("five matches", [0, MANY, MANY, MANY, MANY], 100, [0, 40, 30, 20, 10]),
    ("five matches after the first", [10, MANY, MANY, MANY, MANY], 60, [10, 20, 15, 10, 5]),
    ("the largest remainders get what is over", [0, MANY, MANY, MANY, MANY], 7, [0, 3, 2, 1, 1]),
    ("the closer match on a tie", [0, MANY, MANY, MANY], 3, [0, 2, 1, 0]),
    ("the spare goes to the other", [0, 500, 6], 60, [0, 54, 6]),
    ("the spare is split in the same ratio", [0, 10, MANY, MANY, MANY], 100, [0, 10, 45, 30, 15]),
    ("the spare is passed on twice", [0, 10, 40, MANY, MANY], 100, [0, 10, 40, 33, 17]),
    ("an empty match passes on all of its share", [6, 0, MANY], 60, [6, 0, 54]),
    ("all of them together do not fill the room", [1, 2, 3], 60, [1, 2, 3]),
    ("the first match alone fills it", [75, 9, 9], 60, [60, 0, 0]),
    ("the first match is empty", [0, MANY, MANY], 60, [0, 40, 20]),
    ("one match", [75], 60, [60]),
    ("one match with little", [12], 60, [12]),
    ("nothing at all", [0, 0, 0], 60, [0, 0, 0]),
])
def test_how_the_room_is_shared(why, have, room, gives):
    assert share(have, room) == gives, why


# ---- the lines -----------------------------------------------------------------------
NEWS = [("year", "2021"), ("year", "2022"), ("year", "2023"), ("preauth", "Requested"), ("preauth", "Approved"),
        ("claim_status", "Paid")]
NEAR = [.2, 1.0, .3, .1, .4, 0]               # how close each is to the subject; their scores are
DOWN = [1.0, .9, .8, .7, .6, .5]              # in this order
CLOSEST = [.9, .6, .8, 1.0, .7, .5]           # and by closeness alone they would be in this one


def shelf(**counts):
    """Six insights about East, six about heart care, six about heart care in East."""
    fs, ls, scores, near = [], {}, {}, {}
    for base in ([EAST], [CARDIO], [EAST, CARDIO]):
        for i, (b, v) in enumerate(NEWS):
            fid = len(fs) + 1
            fs.append(finding(fid, b, "amount_paid" if i % 2 else "stay_days", "district", [v], base=base))
            for n in base:
                x = line("inside", b, "district", [v], [fid])
                x["line_id"] = f"{n[1]}{fid}"
                ls.setdefault(n, []).append(x)
                near[x["line_id"]] = NEAR[i]
            scores[fid] = DOWN[i]
    conf = dict(made_up.with_topics(), counts=dict(counts))
    p = made_up.picker(conf=conf)
    p.patterns = Patterns(build_store(fs, ls, scores, {}), p.st, p.t)
    rows = np.array([[near[i], 0] for i in near], np.float32)
    p.patterns.vectors = closeness.Vectors(list(near), range(len(near)), rows)
    return p


class Fake:
    """The embedding service, made up. Remembers what it was asked."""
    def __init__(self, v=(1, 0), wait=0, error=None):
        self.v, self.wait, self.error, self.asked = v, wait, error, []

    def __call__(self, text):
        self.asked.append(text)
        time.sleep(self.wait)
        if self.error:
            raise self.error
        return self.v


def run(p, names, subject="", read=None, embed=None, topic="overall"):
    pos = {k: i for i, (k, _) in enumerate(p.topics.items, 1)}
    how = [dict(words=subject, read=list(read), how="typed")] if read else []
    return p.run("How is it going?", None, dict(names=names, topics=[pos[topic]], subject=subject, how=how), embed)


def by_match(r):
    out = {}
    for ln in r.lines:
        if ln.heading == "Insights":
            out.setdefault(ln.group, []).append(ln)
    return out


def scores(lines):
    return [round(ln.score, 1) for ln in lines]


def test_the_matches_share_the_list_and_nothing_is_told_twice():
    p = shelf(max_insights=12)
    got = by_match(run(p, [CARDIO, EAST]))
    assert {g: len(x) for g, x in got.items()} == {
        "Cardio in East division": 6, "East division": 4, "Cardio, all divisions": 2}
    assert len({ln.text for x in got.values() for ln in x}) == 12
    # with room for all of them, each is there once, in the closest match that holds it
    got = by_match(run(shelf(), [CARDIO, EAST]))
    assert [len(x) for x in got.values()] == [6, 6, 6]
    assert not any("Cardio" in ln.text for ln in got["East division"])


def test_the_facts_do_not_change_with_the_insights():
    p = shelf()
    facts = lambda r: [(ln.group, ln.text) for ln in r.lines if ln.heading == "Facts"]
    a = facts(run(p, [CARDIO, EAST]))
    b = facts(run(p, [CARDIO, EAST], "heart care", CARDIO, Fake()))
    p.patterns = None
    assert a == b == facts(run(p, [CARDIO, EAST]))


def test_closeness_has_a_say_only_where_the_match_does_not_hold_the_subject():
    fake = Fake()
    got = by_match(run(shelf(), [CARDIO, EAST], "heart care", CARDIO, fake))
    assert fake.asked == ["heart care (Cardio)"]              # one call, the subject and its name alone
    assert scores(got["Cardio in East division"]) == scores(got["Cardio, all divisions"]) == DOWN
    assert scores(got["East division"]) == [.9, 1.0, .8, .6, .7, .5]


def test_the_two_places_are_added_with_their_weight():
    # places by score 1, .8, .6, .4, .2, 0; by closeness .4, 1, .6, .2, .8, 0
    say = lambda **c: scores(by_match(run(shelf(**c), [CARDIO, EAST], "heart care", CARDIO, Fake()))["East division"])
    assert say() == [.9, 1.0, .8, .6, .7, .5]
    assert say(closeness_weight=0) == DOWN
    assert say(closeness_weight=1) == CLOSEST


def test_a_subject_with_no_name_is_compared_by_itself_in_every_match():
    fake = Fake()
    got = by_match(run(shelf(closeness_weight=1), [CARDIO, EAST], "bandages", None, fake))
    assert fake.asked == ["bandages"]
    assert all(scores(x) == CLOSEST for x in got.values()) and len(got) == 3


@pytest.mark.parametrize("names,subject,read", [
    ([CARDIO, EAST], "", None),               # no subject
    ([CARDIO], "heart care", CARDIO),         # every match holds it
    ([], "bandages", None),                      # no names: as before
])
def test_no_call_where_it_would_change_nothing(names, subject, read):
    fake = Fake()
    r = run(shelf(), names, subject, read, fake)
    assert fake.asked == [] and r.log == ([f"subject not placed: {subject!r}"] if subject and not read else [])
    assert all(scores(x) == sorted(scores(x), reverse=True) for x in by_match(r).values())


def test_lines_on_the_topic_stay_first_and_a_match_without_the_leading_name_gives_only_those():
    r = run(shelf(closeness_weight=1), [CARDIO, EAST], "heart care", CARDIO, Fake(), topic="money")
    got = by_match(r)
    assert scores(got["East division"]) == [.9, .7, .5, .6, .8, 1.0]      # paid money, then length of stay
    assert scores(got["Cardio, all divisions"]) == [.9, .7, .5]


@pytest.mark.parametrize("fake,why", [
    (Fake(error=httpx.ConnectError("down")), "ConnectError"),
    (Fake(error=SystemExit("STOP")), "SystemExit"),
    (Fake(wait=1), "no answer in 0.05 seconds"),
    (Fake(v=(1, 0, 0)), "no usable vector"),
    (Fake(v=(float("nan"), 0)), "no usable vector"),
    (Fake(v=None), "no usable vector"),
])
def test_when_the_service_fails_the_score_decides_and_the_log_says_so(fake, why):
    p = shelf(closeness_seconds=.05)
    text = lambda r: [ln.text for ln in r.lines]
    t0 = time.time()
    r = run(p, [CARDIO, EAST], "heart care", CARDIO, fake)
    assert time.time() - t0 < .9
    assert text(r) == text(run(p, [CARDIO, EAST], "heart care", CARDIO))
    assert [x for x in r.log if "vector for the subject" in x and x.endswith(why)] == r.log


def test_without_vectors_nothing_is_asked():
    p, fake = shelf(), Fake()
    p.patterns.vectors = None
    assert run(p, [CARDIO, EAST], "heart care", CARDIO, fake).lines and fake.asked == []


def test_places_from_one_to_nought():
    assert scaled([5, 9, 1]) == [.5, 1, 0]
    assert scaled([5, 5, 1]) == [1, 1, 0] and scaled([3]) == [1] and scaled([]) == []


# ---- the vectors ------------------------------------------------------------------------
def test_one_vector_a_line_from_its_own_sentence():
    p, sent = shelf(), []

    def documents(texts):
        sent.append(texts)
        return np.eye(len(texts), dtype=np.float32)
    g = [p.topics.general]
    lines = p.patterns.alone(p.topics.measures(g), p.topics.columns(g))
    assert len(lines) == len({i for i, _ in lines}) == sum(map(len, p.patterns.by_name.values()))
    shown = {ln.text for x in by_match(run(p, [EAST])).values() for ln in x}
    assert shown <= {t for _, t in lines}
    v = closeness.build([*lines, ("one more", lines[0][1])], documents)
    assert len(sent[0]) == len(set(sent[0])) == v.size                # a shared sentence is sent once
    first = np.eye(v.size, dtype=np.float32)[0]
    assert v.closeness(["one more"], first) == v.closeness([lines[0][0]], first) == 1
    assert v.closeness([lines[1][0]], first) == 0
    assert v.closeness([lines[1][0], lines[0][0]], first) == 1        # copies merged: the closest


def test_vectors_of_another_store_or_model_are_refused(tmp_path):
    p, store = shelf(), tmp_path / "store.json.gz"
    keys = []
    for score in (.5, .6):
        save_store(build_store([finding(1, "year", "amount_paid", "district", ["2021"])],
                               {EAST: [line("inside", "year", "district", ["2021"], [1])]}, {1: score}, {}), store)
        keys += [Patterns.load(store, p.st, p.t).key for _ in range(2)]
    assert keys[0] == keys[1] != keys[2]
    v, pin, path = p.patterns.vectors, dict(model="a", size=2), tmp_path / "v.npz"
    v.save(path, keys[0], pin)
    back = closeness.Vectors.load(path, keys[0], pin)
    assert back.row == v.row and np.array_equal(back.matrix, v.matrix)
    with pytest.raises(ValueError, match="another store"):
        closeness.Vectors.load(path, keys[2], pin)
    with pytest.raises(ValueError, match="another pin"):
        closeness.Vectors.load(path, keys[0], dict(pin, model="b"))


def test_the_service_asks_as_the_pin_says(monkeypatch):
    pin, seen, codes = closeness.pin(), [], [429, 200, 200, 429]
    monkeypatch.setattr(pin, "_load_env", lambda: None)
    monkeypatch.setenv(pin.EMBED_API_KEY_VAR, "not-a-key")
    monkeypatch.setattr(closeness.time, "sleep", lambda s: seen.append(s))

    def answer(request):
        body = json.loads(request.content)
        seen.append(body)
        rows = [dict(index=i, embedding=[3.0] + [0.0] * (pin.EMBED_DIMS - 1)) for i in range(len(body["input"]))]
        return httpx.Response(codes.pop(0), json=dict(data=rows[::-1], usage=dict(cost=.001)))
    s = closeness.Service()
    s.http = httpx.Client(transport=httpx.MockTransport(answer))
    assert s.documents(["a", "b"]).shape == (2, pin.EMBED_DIMS) and s.usd == .001
    assert seen[1] == 5 and seen[0] == seen[2]                        # told to wait: waits, and asks again
    assert (seen[0]["model"], seen[0]["dimensions"], seen[0]["input"]) == (pin.EMBED_MODEL, pin.EMBED_DIMS, ["a", "b"])
    assert s.question("c")[0] == 1 and seen[3]["input"] == [pin.QUERY_INSTRUCTION + "c"]
    with pytest.raises(httpx.HTTPStatusError):                        # a question does not wait
        s.question("c")
    assert codes == [] and len(seen) == 5
