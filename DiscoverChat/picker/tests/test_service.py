"""The flow behind the chat service. No model is called."""
import re

import pytest

from DiscoverChat.picker import service
from .test_calls import model, said
from .test_writer import ORDERED, REPLY, picker


class Stands:
    """In the client's place: the same call, from a list of replies."""
    def __init__(self, **by_call):
        self.reply = model(**by_call)

    def ask(self, call, prompt, schema, tag=None, keep=None):
        out = self.reply(call, prompt, schema)
        keep.append(dict(call=call, seconds=1.0, usd=0.01))
        return out


@pytest.fixture(scope="module")
def p():
    return picker(counts=dict(max_parts=0))


TURN = "0123456789ab"
GRAPHS = dict(most=3, few=1, enough=3, bars=5, time_bars=12, rows=5)
FIGURES = ("East has 250 claims, and Submitted has 136 of them (54%).\n\n[1, 5]\nHEADING: Most are Submitted\n\n"
           "OVERVIEW:\nThis covers East.")


def east(p, reply=REPLY, **more):
    calls = Stands(read=[said("East", [9], "division", "East")], judge=["no"], write=[reply])
    return service.Service(p, calls, **more).reply("How is East?", TURN)


def test_the_text_is_the_answer_without_the_numbers_of_its_points(p):
    got = east(p)
    assert not got["outside"] and (got["linked"], got["cards"], got["panels"]) == ("", {}, [])
    assert got["text"] == ORDERED.replace("\n\n[1, 4]", "").replace("\n\n[2]", "")
    assert "[see note]" in got["text"] and "### Half is paid" in got["text"]
    assert got["about"]["names"] == [("division", "East")] and got["about"]["points"] > 0
    assert got["spent"]["usd"] == 0.04 and set(got["spent"]["steps"]) == {"reading", "choosing", "writing"}


def test_each_figure_is_a_link_to_a_card_and_a_graph_opens_a_record(p, tmp_path):
    got = east(p, FIGURES, records=tmp_path, graphs=GRAPHS)
    links = re.findall(r"\[([^]]+)\]\(#([^)]+)\)", got["linked"])
    assert [x for x, _ in links] == ["250", "136", "54%"] and {k for _, k in links} == set(got["cards"])
    assert re.sub(r"\[([^]]+)\]\(#[^)]+\)", r"\1", got["linked"]) == got["text"]
    svc = service.Service(p, None, records=tmp_path)
    assert all(svc.records.get(c["id"])["says"] == c["display_sentence"] for c in got["cards"].values())
    [graph] = got["panels"]
    assert graph["kind"] == "compare" and graph["members"] == ["Submitted", "Paid"]
    assert got["text"].split("\n")[graph["row"]].startswith("East has 250 claims")
    assert graph["ids"] == [r["id"] for r in graph["rows"]] and svc.records.get(graph["ids"][0])


def test_an_answer_goes_out_when_its_sources_fail(p, tmp_path, monkeypatch, caplog):
    monkeypatch.setattr(service.sources, "links", lambda *a: 1 / 0)
    got = east(p, FIGURES, records=tmp_path, graphs=GRAPHS)
    assert got["text"].startswith("This covers East.") and (got["linked"], got["cards"], got["panels"]) == ("", {}, [])
    assert "no sources for" in caplog.text


def test_a_question_outside_the_records(p):
    got = service.Service(p, Stands(read=[dict(names=[], topics=[0])])).reply("What is the price of tea?", TURN)
    assert got["outside"] and got["cards"] == {} and got["text"] == f"This question is outside our records. They are about {p.st.records_about}."


@pytest.mark.parametrize("stop", [SystemExit("STOP: USD 5"), RuntimeError("http 401")])
def test_a_refused_call_is_an_error_and_not_the_end_of_the_service(p, stop):
    class Refuses:
        def ask(self, *a, **k):
            raise stop
    with pytest.raises(service.Unavailable, match=str(stop)[:4]):
        service.Service(p, Refuses()).reply("How is East?", TURN)
