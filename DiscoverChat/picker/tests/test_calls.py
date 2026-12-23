"""The three calls with a stand-in model: repair, retry, fallback, names."""
import json

import pytest
import yaml

from DiscoverChat.picker import replies
from . import made_up


@pytest.fixture(scope="module")
def p():
    return made_up.picker()


def model(**by_call):
    """A stand-in: each call answers from its own list, the last one repeating."""
    seen = []

    def ask(call, prompt, schema):
        seen.append(call)
        got = by_call.get(call, ["{}"])
        k = min(seen.count(call), len(got)) - 1
        return got[k] if isinstance(got[k], str) else json.dumps(got[k])
    ask.seen = seen
    return ask


FULL = dict(first=list(range(1, 9)), support=list(range(9, 26)))


@pytest.fixture(scope="module")
def small():
    """The same table with a shorter pick, so that Call 2 has a choice."""
    conf = yaml.safe_load(made_up.PICKER)
    conf["counts"] = dict(n_first=2, n_support=2)
    return made_up.picker(conf=conf)


def test_a_good_run(small):
    ask = model(call1=[dict(names=["East"], topics=[3])],
                call2=[dict(first=[5, 1], support=[2, 4])], call3=[dict(open=[1])])
    r = small.run("Is East division paying on time?", ask)
    assert r.names == [("division", "East")] and not r.stopped
    assert r.first == [5, 1] and set(r.support) >= {2, 4}
    assert ask.seen[:2] == ["call1", "call2"] and len(r.opened) <= 2


def test_call_2_falls_back_to_list_order(small):
    ask = model(call1=[dict(names=["East"], topics=[3])], call2=["no"], call3=["no"])
    r = small.run("Is East division paying on time?", ask)
    assert r.first == [1, 2] and ask.seen.count("call2") == 2 and not r.opened


def test_a_topics_main_line_goes_to_support(small):
    ask = model(call2=[dict(first=[1, 2], support=[3, 4])], call3=[dict(open=[])])
    r = small.run("x", ask, dict(names=[("division", "East")], topics=[8]))
    i = next(i for i, ln in enumerate(r.lines, 1) if ln.subject == "stay" and ln.main)
    assert i in r.first + r.support and (i in r.added) == (i > 4)
    r = small.run("x", model(call2=[dict(first=[7, 6], support=[5, 4])], call3=[dict(open=[])]),
                  dict(names=[("division", "East")], topics=[1]))
    assert set(r.added) <= set(r.support) and not set(r.added) & set(r.first)


def test_none_of_these_stops_before_the_list(p):
    ask = model(call1=[dict(names=[], topics=[0])])
    r = p.run("What is the price of tea?", ask)
    assert r.stopped and not r.lines and ask.seen == ["call1"]


def test_unreadable_reply_is_asked_once_more_then_code_takes_over(p):
    ask = model(call1=["sorry", "sorry"])
    r = p.run("How is East doing?", ask)
    assert ask.seen.count("call1") == 2
    assert not r.stopped and r.topics == [p.topics.general]
    assert r.first == list(range(1, len(r.first) + 1))


def test_second_try_is_used(p):
    ask = model(call1=["oops", dict(names=["West"], topics=[1])])
    assert p.run("How is West doing?", ask).names == [("division", "West")]


def test_repair_of_call_1():
    n, t, notes = replies.repair1(dict(names=["East", "Mars"], topics=[0, 2, 2, 99, "3", 4, 5]), 9, 3, "How is East?")
    assert n == ["East"] and t == [2, 3, 4] and len(notes) == 4


def test_repair_of_call_2_is_always_full_and_never_repeats():
    f, s, notes = replies.repair2(dict(first=[5, 5, 70, "x", 2], support=[2, 9]), 30, 8, 17)
    assert f[:2] == [5, 2] and len(f) == 8 and len(s) == 17
    assert len(set(f + s)) == 25 and s[0] == 9
    assert replies.repair2(dict(first=[], support=[1]), 30, 8, 17) is None
    f, s, _ = replies.repair2(FULL, 40, 8, 17)
    assert (f, s) == (FULL["first"], FULL["support"])


def test_repair_of_call_3():
    assert replies.repair3(dict(open=[9, 1, 1, 2, 3]), 4, 2)[0] == [1, 2]
    assert replies.repair3(dict(open=[]), 4, 2)[0] == []
    assert replies.repair3({}, 4, 2) is None


@pytest.mark.parametrize("copied,question,want", [
    (["East"], "How is East?", [("division", "East")]),
    (["East division"], "How is East division?", [("division", "East")]),
    (["heart care"], "How is heart care going?", [("specialty", "Cardio")]),
    (["Cardoi"], "How is Cardoi going?", []),               # too far to guess
    (["zones"], "Which zones lag?", []),                    # a kind word is not a name
    (["E1", "W2"], "Compare zones E1 and W2", [("district", "E1"), ("district", "W2")]),
])
def test_code_decides_what_a_name_means(p, copied, question, want):
    assert p.names.match(copied, question)["names"] == want
