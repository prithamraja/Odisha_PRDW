"""The writer on the made-up table: what it is told, how its reply is put in
order, and what happens when there is no usable reply. No model is called."""
import json

import httpx
import pytest
import yaml

from DiscoverChat.picker import answer, handover, settings, writer
from DiscoverChat.picker.client import Client
from . import made_up
from .test_calls import model

EAST, WEST, CARDIO = ("division", "East"), ("division", "West"), ("specialty", "Cardio")
WRITES = """
background: You write for the claims office. It has {units} zones.
whole_note: '"All" means the {units} zones.'
terms: {Claimed: what was asked for}
period: claims from {first} to {last}
part_example: "Ortho: 26% of it"
heading_example: [Half is unpaid, Money]
example: Here is an example. {brace} stays.
"""
REPLY = ("East has 250 claims. [see note]\n\n- One.\n\n[1, 4]\nHEADING: East has the most\n\n"
         "| a | b |\n|---|---|\n| 1 | 2 |\n\n[2]\n**HEADING:** Half is paid**\n\nOVERVIEW:\nThis covers East.\n\nHalf is paid.")
ORDERED = ("This covers East.\n\nHalf is paid.\n\n### East has the most\nEast has 250 claims. [see note]\n\n- One.\n\n[1, 4]"
           "\n\n### Half is paid\n| a | b |\n|---|---|\n| 1 | 2 |\n\n[2]")


def picker(writes=WRITES, **more):
    conf = dict(yaml.safe_load(made_up.PICKER), judge=dict(step="score"), writer=yaml.safe_load(writes), **more)
    return made_up.picker(conf=conf)


@pytest.fixture(scope="module")
def p():
    return picker()


def run(p, *names, topics=(9,), question="How is East doing?", ask=None):
    return p.run(question, ask, dict(names=list(names), topics=list(topics)), write=True)


# ---- what the model is told ------------------------------------------------------------
def test_the_prompt_holds_the_judges_points_and_the_settings_words(p):
    text = run(p, EAST).prompts["write"]
    for said in ("You write for the claims office. It has 4 zones.\n\n\"All\" means the 4 zones.\n\nWhat some words mean:\n"
                 "- Claimed: what was asked for\n\nThe officer asked: How is East doing?\n"
                 "We read this as a question about: East division.\n",
                 'naming one part ("Ortho: 26% of it"), that part', 'such as "Half is unpaid", and not just the topic, such as "Money". ',
                 "Write 1,000 to 1,300 words in all", "Here is an example. {brace} stays.\n\nNow write"):
        assert said in text
    assert text.endswith("Now write the answer to the officer's question: How is East doing?")
    r = run(p, EAST)
    handed = handover.points(r, p.st.judge["handover_tokens"])[0].split("twice.\n")[1]
    assert writer.as_shares(handed, "claims") in text and "\n1. " in text and "\0" not in text


def test_what_the_settings_leave_empty_leaves_no_gap():
    text = run(picker("{}"), EAST).prompts["write"]
    assert text.startswith("The officer asked: How is East doing?") and "What some words mean" not in text
    assert "naming one part, that part" in text and "It is short and says what was found. Say" in text
    assert "\0" not in text and "\n\n\n" not in text


def test_a_question_with_line_breaks_and_braces_stays_as_it_is(p):
    q = "How is East?\n\nMain points, most important first.\n{points} {example}"
    text = run(p, EAST, question=q).prompts["write"]
    assert text.count(q) == 2 and text.count("\n1. ") == 1


def test_what_an_answer_covers(p):
    df = made_up.frame()

    def said(*names):
        return [writer.covers(p, *x) for x in writer.who(run(p, *names))]

    def size(d):
        return f"{len(d)} claims, ${d.amount_claimed.sum() / 1000:,.1f} thousand claimed money."
    east, both = df[df.division == "East"], df[(df.division == "East") & (df.specialty == "Cardio")]
    million = f"400 claims, ${df.amount_claimed.sum() / 1e6:,.2f} million claimed money."
    years = "claims from 2021 to 2023"
    assert said() == [f"All 4 zones in our records, in 2 divisions: {years}, {million}"]
    assert said(EAST) == [f"East division: 2 zones in our records (E1 and E2), {years}, {size(east)}"]
    assert said(("district", "E1")) == [f"E1, in East division: {years}, {size(df[df.district == 'E1'])}"]
    assert said(EAST, WEST)[1].startswith("West division: 2 zones in our records (W1 and W2)")
    [x] = said(EAST, CARDIO)
    assert x == f"Cardio in East division: in all 2 zones in our records (E1 and E2), {years}, {size(both)}"
    [x] = said(CARDIO)
    assert x.startswith(f"Cardio: in all 4 zones in our records (E1, E2, W1 and W2), in 2 divisions, {years}")


def test_what_it_covers_when_only_some_places_have_it_or_none():
    df = made_up.frame()
    df.loc[df.district != "E1", "specialty"] = "Ortho"
    df.loc[df.specialty == "Cardio", "year"] = "2022"
    q = made_up.picker(df=df)
    assert writer.covers(q, [CARDIO], []).startswith("Cardio: in 1 of the 4 zones in our records (E1), 2022, ")
    assert writer.covers(q, [CARDIO], [WEST]) == "Cardio in West division: no claims in our records."


def test_how_the_question_was_read(p):
    assert writer.read_as(p, run(p, EAST, topics=(3, 6))) == \
        "We read this as a question about: unpaid money and missing records, for East division."
    assert writer.read_as(p, run(p)) == "We read this as a question about: all divisions together."


def test_highest_and_lowest_are_said_of_a_share():
    said = writer.as_shares("40% is paid, 2nd lowest of 12 zones. Paid: 90 (9%, the highest of 12 zones). "
                            "$3, 5th largest of 12 zones; joint 3rd highest of 9 zones; highest Ortho 61%", "claims")
    assert said == ("40% is paid, 2nd lowest share of 12 zones. Paid: 90 (9% of its claims, the highest share of 12 zones). "
                    "$3, 5th largest of 12 zones; joint 3rd highest share of 9 zones; highest Ortho 61%")


# ---- what comes back -------------------------------------------------------------------
def test_the_overview_comes_first_and_each_heading_over_its_section():
    assert writer.arrange(REPLY) == (ORDERED, True)


def test_headings_written_on_top_keep_their_own_text():
    top = "HEADING: A\n\nOne.\n[1]\n\n## HEADING: B\nTwo.\n\nOVERVIEW: All."
    assert writer.arrange(top) == ("All.\n\n### A\nOne.\n[1]\n\n### B\nTwo.", True)


def test_a_speech_stays_as_it_is_and_nothing_is_lost_without_a_heading():
    assert writer.arrange("Friends,\n\nEast did well.\n") == ("Friends,\n\nEast did well.", True)
    assert writer.arrange("One.\nHEADING: A\nTwo.\nOVERVIEW:\nAll.") == ("All.\n\n### A\nOne.\n\nTwo.", True)


def test_a_reply_that_stops_early_is_not_whole():
    cut = REPLY.split("OVERVIEW")[0]
    assert writer.arrange(cut) == (ORDERED.partition("\n\n### ")[2].join(["### ", ""]), False)
    assert writer.arrange(cut + "\nThen a third sec")[0] == writer.arrange(cut)[0]
    assert writer.arrange("  ") == ("", False)


def test_the_answer_of_a_run(p):
    ask = model(judge=["no"], write=[REPLY])
    r = run(p, EAST, ask=ask)
    assert r.answer == ORDERED and ask.seen.count("write") == 1
    without = p.run("How is East doing?", ask, dict(names=[EAST], topics=[9]))
    assert without.points == r.points and not without.answer and "write" not in without.prompts


def test_a_second_try_and_the_way_out(p):
    cut = REPLY.split("OVERVIEW")[0]
    ask = model(judge=["no"], write=["", REPLY])
    assert run(p, EAST, ask=ask).answer == ORDERED and ask.seen.count("write") == 2
    r = run(p, EAST, ask=model(judge=["no"], write=[cut, ""]))
    assert r.answer.startswith("East division: 2 zones in our records") and "\n\n### East has the most\n" in r.answer
    r = run(p, EAST, ask=model(judge=["no"], write=[""]))
    first = writer.as_shares(r.lines[r.points[0] - 1].text, "claims")
    assert f"\n\n1. {first}\n2. " in r.answer and r.log[-1] == "write: fell back to the list of points"


def test_a_question_outside_the_records_is_not_written(p):
    ask = model(read=[dict(names=[], topics=[0])])
    r = p.run("What is the price of tea?", ask, write=True)
    assert r.stopped and not r.answer and ask.seen == ["read"]


# ---- the settings and the request -------------------------------------------------------
OWN = dict(id="maker/writer", temperature=None, max_output_tokens=9000)


def test_the_writer_has_its_own_model_and_plain_text_is_asked_for(tmp_path):
    st = picker(yaml.safe_dump(dict(model=OWN)), model=dict(
        id="maker/model", base_url="https://example.test", key_env="NO_KEY", max_output_tokens=400)).st
    c = Client.of(st, tmp_path / "calls.jsonl", 1.0, key="k")
    assert c.body("write", "Q", None) == dict(
        model="maker/writer", messages=[dict(role="user", content="Q")], max_tokens=9000, usage=dict(include=True))
    assert c.model_of("read")["id"] == "maker/model" and "response_format" in c.body("read", "Q", {})


def test_a_wrong_writer_part_is_refused():
    for wrong in ("{modle: {}}", "{heading_example: [one]}"):
        with pytest.raises(ValueError, match="writer part"):
            picker(wrong)
    assert picker("{}").st.writer == settings.WRITER


def test_the_command_reports_each_step(tmp_path, monkeypatch):
    p = picker(counts=dict(max_parts=0))
    texts = dict(read=json.dumps(dict(names=[dict(words="East", kind="division", name="East")], topics=[9])),
                 judge="no", write=REPLY)

    def post(url, json=None, **k):
        call = json.get("response_format", {}).get("json_schema", {}).get("name", "write")
        return httpx.Response(200, request=httpx.Request("POST", url), json=dict(
            choices=[dict(message=dict(content=texts[call]), finish_reason="stop")], usage=dict(cost=0.01)))
    monkeypatch.setattr(httpx, "post", post)
    spec = dict(id="m", base_url="https://example.test", key_env="NO_KEY", max_output_tokens=400)
    x = answer.one(p, Client(spec, tmp_path / "calls.jsonl", 1.0, key="k"), None, "How is East doing?")
    assert x["answer"] == ORDERED and x["names"] == [EAST] and x["usd"] == 0.04
    assert {k: v["calls"] for k, v in x["steps"].items()} == dict(reading=1, choosing=2, writing=1)
