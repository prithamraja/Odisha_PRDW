"""Part 7.1: another deployment, by settings only."""
import re

import pytest

from DiscoverChat.picker import prompts
from . import made_up

QUESTIONS = {
    "one name": dict(names=[("division", "East")], topics=["unpaid"]),
    "bottom step": dict(names=[("district", "W1")], topics=[]),
    "no name": dict(names=[], topics=["unpaid", "claimed"]),
    "two names": dict(names=[("district", "E1"), ("district", "W2")], topics=[]),
    "two stages": dict(names=[("claim_status", "Submitted"), ("claim_status", "Paid")], topics=[]),
}


@pytest.fixture(scope="module")
def p():
    return made_up.picker()


def run(p, q):
    pos = {k: i for i, (k, _) in enumerate(p.topics.items, 1)}
    g = dict(names=q["names"], topics=[pos[t] for t in q["topics"]] or [p.topics.general])
    return p.run("How are payments going?", None, g)


@pytest.mark.parametrize("name", QUESTIONS)
def test_facts_list_and_three_prompts_build(p, name):
    r = run(p, QUESTIONS[name])
    assert r.lines and r.first
    texts = [ln.text for ln in r.lines] + [d["text"] for ln in r.lines for d in ln.details]
    assert not [t for t in texts if re.search(r"\bnan\b|None|\{|\}", t)]
    reads = [p.read_prompt(r, t) for t in ("read_question", "read_names", "read_topics")]
    call2 = prompts.call2(p.st, r.question, r.lines, r.names)
    call3 = prompts.call3(p.st, r.question, r.menu or [dict(label="East division")])
    assert "Unpaid money" in reads[0] and "zone: E1; E2; W1; W2" in reads[0]
    for text in (*reads, call2, call3):
        assert not re.search(r"\{[a-z_0-9]+\}|\0", text)


def test_the_figures_are_the_tables(p):
    df = made_up.frame()
    e = df[df.division == "East"]
    lines = {ln.subject: ln for ln in run(p, QUESTIONS["one name"]).lines}
    # matched rows: claims that have both amounts; paid is 0 when nothing was approved
    assert f"{e.amount_paid.sum() / e.amount_claimed.sum():.0%} of claims money is paid" in lines["unpaid"].text
    assert f"{(e.amount_claimed - e.amount_paid).sum() / 1000:.1f} thousand not paid" in lines["unpaid"].text
    assert "250 claims" in lines["count"].text
    # an average is a mean, and has no share and no stand-out part
    stay = [f for f in lines["stay"].figures if f["what"] == "total"][0]
    assert stay["value"] == pytest.approx(e.stay_days.mean())
    assert "%" not in lines["stay"].text


def test_blank_group_is_never_the_stand_out_part(p):
    for q in QUESTIONS.values():
        for ln in run(p, q).lines:
            if ln.subject != "missing":
                assert "Specialty not recorded:" not in ln.text


def test_a_member_with_no_money_record_has_no_figure_not_zero(p):
    df = made_up.frame()
    df.loc[df.district == "W1", "amount_approved"] = float("nan")
    q = made_up.picker(df)
    r = run(q, QUESTIONS["bottom step"])
    text = next(ln.text for ln in r.lines if ln.subject == "approved")
    assert "no figure" in text and "$0" not in text


def test_an_opened_part_uses_the_frame_of_that_part(p):
    df = made_up.frame()
    part = ("specialty", "Cardio")
    lines = {ln.subject: ln for ln in p.facts.build([("division", "West")], [], part)}
    n = ((df.division == "West") & (df.specialty == "Cardio")).sum()
    assert f"{n} claims" in lines["count"].text


def test_without_a_topics_part_each_subject_is_a_topic(p):
    assert [k for k, _ in p.topics.items] == [s.key for s in p.st.subjects] + ["general"]
    n = [k for k, _ in p.topics.items].index("unpaid") + 1
    assert p.topics.facts([n]) == [("unpaid", None)] and not p.topics.is_general([n])
    assert len(p.topics.subjects([p.topics.general])) == len(p.st.subjects)


def test_topics_and_their_facts_come_from_the_settings():
    t = made_up.picker(conf=made_up.with_topics()).topics
    assert t.numbered().splitlines()[1] == "2. Where claims are" and t.general == 3
    assert t.facts([1]) == [("unpaid", None), ("approved", None), ("paid", "is_paid")]
    assert t.measures([1]) == {"amount_claimed", "amount_paid", "amount_approved", "is_paid"}
    # the count's measure, and the column the stages are kept in
    assert t.measures([2]) == {"n_claims"} and t.columns([2]) == {"claim_status"}
    # two topics take turns, and a fact they share comes once
    assert t.facts([2, 3]) == [("step", None), ("count", None), ("claimed", "amount_claimed"),
                               ("unpaid", None)]


@pytest.mark.parametrize("change,message", [
    (lambda c: c["topics"][0]["facts"].append("nothing"), "nothing"),
    (lambda c: c["topics"][0]["facts"].append({"paid": "amount_paid"}), "amount_paid"),
    (lambda c: c["topics"][2].pop("general"), "general"),
])
def test_a_wrong_topic_in_the_settings_is_refused(change, message):
    conf = made_up.with_topics()
    change(conf)
    with pytest.raises(ValueError, match=message):
        made_up.picker(conf=conf)


def test_a_wrong_column_in_the_settings_is_refused():
    import yaml
    b = yaml.safe_load(made_up.PICKER)
    b["subjects"][1]["measures"] = ["amount_clamed"]
    with pytest.raises(ValueError, match="amount_clamed"):
        made_up.picker(conf=b)
