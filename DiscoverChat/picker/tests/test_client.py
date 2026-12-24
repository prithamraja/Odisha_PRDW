"""What is sent to the model, and which replies are used (WP-D29). Nothing is
sent: the transport is replaced."""
import json

import httpx
import pytest

from DiscoverChat.picker import bench, judge_bench
from DiscoverChat.picker.client import Client, paid
from . import made_up

SPEC = dict(id="maker/model", base_url="https://example.test", key_env="NO_KEY", max_output_tokens=400,
            reasoning=dict(effort="none"), provider=dict(order=["host"], allow_fallbacks=False))
SHAPE = dict(type="object")


def client(tmp_path, **more):
    return Client(dict(SPEC, **more), tmp_path / "calls.jsonl", 1.0, key="k")


def test_a_model_without_a_temperature_gets_none(tmp_path):
    body = client(tmp_path, temperature=None).body("read", "Q", SHAPE)
    assert "temperature" not in body
    assert body == {k: v for k, v in client(tmp_path).body("read", "Q", SHAPE).items() if k != "temperature"}


def test_the_request_of_the_usual_model_is_as_before(tmp_path):
    as_before = dict(model="maker/model", messages=[dict(role="user", content="Q")], temperature=0, max_tokens=400,
                     response_format=dict(type="json_schema", json_schema=dict(name="read", strict=True, schema=SHAPE)),
                     usage=dict(include=True), reasoning=dict(effort="none"),
                     provider=dict(order=["host"], allow_fallbacks=False))
    for spec in ({}, dict(temperature=0)):                         # not said, or said
        got = client(tmp_path, **spec).body("read", "Q", SHAPE)
        assert json.dumps(got) == json.dumps(as_before)            # and in the same order
    assert client(tmp_path, temperature=0.3).body("read", "Q", SHAPE)["temperature"] == 0.3


@pytest.mark.parametrize("finish,said,used", [
    ("stop", "stop", True), ("stop", None, True), ("length", "max_tokens", True),
    ("content_filter", "refusal", False), ("stop", "refusal", False), ("error", "schema_enforcement_failed", False),
])
def test_a_reply_that_stopped_for_its_shape_or_was_declined_is_not_used(tmp_path, monkeypatch, finish, said, used):
    text = '{"topics": [1]}'
    reply = dict(choices=[dict(message=dict(content=text), finish_reason=finish, native_finish_reason=said)],
                 usage=dict(cost=0.01))
    monkeypatch.setattr(httpx, "post", lambda *a, **k: httpx.Response(
        200, json=reply, request=httpx.Request("POST", "https://example.test")))
    c = client(tmp_path)
    assert c.ask("read", "Q", SHAPE) == (text if used else "")
    rec = json.loads(c.log.read_text(encoding="utf-8"))            # logged and paid for all the same
    assert rec["reply"] == text and rec["finish_said"] == said and c.spent == 0.01


def test_money_billed_to_the_accounts_own_key_counts_towards_the_limit(tmp_path, monkeypatch):
    said = dict(upstream_inference_cost=0.6)
    assert paid(dict(cost=0, is_byok=True, cost_details=said)) == 0.6
    assert paid(dict(cost=0.03, is_byok=True, cost_details=said)) == pytest.approx(0.63)
    assert paid(dict(cost=0.6, is_byok=False, cost_details=said)) == 0.6          # not counted twice
    assert paid(dict(cost=0.6)) == 0.6 and paid({}) == 0
    reply = dict(choices=[dict(message=dict(content="{}"), finish_reason="stop")],
                 usage=dict(cost=0, is_byok=True, cost_details=said))
    monkeypatch.setattr(httpx, "post", lambda *a, **k: httpx.Response(
        200, json=reply, request=httpx.Request("POST", "https://example.test")))
    c = client(tmp_path)
    c.ask("read", "Q", SHAPE), c.ask("read", "Q", SHAPE)
    with pytest.raises(SystemExit, match="the limit is"):
        c.ask("read", "Q", SHAPE)
    with pytest.raises(SystemExit, match="the limit is"):                         # and a later run reads the log
        client(tmp_path).ask("read", "Q", SHAPE)


def test_the_bench_can_leave_the_temperature_out(tmp_path, monkeypatch):
    st, sent = made_up.picker().st, []
    monkeypatch.setattr(bench.settings, "load", lambda *a: st)
    monkeypatch.setattr(bench.pd, "read_parquet", lambda *a: made_up.frame())
    monkeypatch.setattr(bench, "keys", lambda a: ({}, []))
    monkeypatch.setattr(bench, "coverage", lambda p, qs: sent.append(
        Client(p.st.model, tmp_path / "calls.jsonl", 1.0, key="k").body("read", "Q", SHAPE)))
    for more in ([], ["--no-temperature"]):
        st.model = dict(SPEC, temperature=0)
        bench.main(["coverage", "--pack", "x", "--view", "v", "--views-dir", "d", *more])
    assert sent[0].pop("temperature") == 0 and sent[0] == sent[1]


def test_a_call_with_more_room_of_its_own_still_gets_it(tmp_path):
    c = Client(dict(SPEC, temperature=None), tmp_path / "calls.jsonl", 1.0, key="k", limits=dict(judge=2400))
    assert [c.body(x, "Q", SHAPE)["max_tokens"] for x in ("read", "judge", "judge_2")] == [400, 2400, 2400]


def test_a_request_the_host_refuses_stops_with_its_words(tmp_path, monkeypatch):
    monkeypatch.setattr(httpx, "post", lambda *a, **k: httpx.Response(
        400, text="prefixItems is not supported", request=httpx.Request("POST", "https://example.test")))
    with pytest.raises(RuntimeError, match="http 400: prefixItems is not supported"):
        client(tmp_path).ask("judge", "Q", SHAPE)


def test_the_benchs_set_ups_do_not_leak_into_each_other():
    """The first test's set-ups stay as they ran; the new ones take the settings'
    own opening, weights and figures, whichever set-up came before."""
    def shown(p):
        c = p.st.judge
        return (p.st.judge_opening, p.st.judge_figures, p.st.writer_figures, c["weight_matters"], c["shuffle"],
                c["fixed_rows"], p.st.model.get("temperature", 0), p.st.model["id"])
    conf = dict(made_up.yaml.safe_load(made_up.PICKER), model=SPEC, judge_opening="You help.", judge_figures=False,
                writer_figures=True, judge=dict(step="score", weight_matters=1.5))
    p = made_up.picker(conf=conf)
    new = ("You help.", False, True, 1.5, None)
    for _ in range(2):
        assert shown(judge_bench.set_up(p, "S3x")) == ("", True, True, 1, 7, False, 0, judge_bench.THINKS["id"])
        assert shown(judge_bench.set_up(p, "G")) == (*new, True, 0, "maker/model")
        assert shown(judge_bench.set_up(p, "D")) == (*new, False, 0, judge_bench.THINKS["id"])
        assert shown(judge_bench.set_up(p, "N")) == (*new, False, None, "anthropic/claude-sonnet-5.6")
        assert shown(judge_bench.set_up(p, "O")) == (*new, False, None, "anthropic/claude-opus-5.6")
        assert shown(judge_bench.set_up(p, "M")) == (*new, True, 0, "meta/muse-glimmer-1.5")
        assert shown(judge_bench.set_up(p, "E")) == (*new, True, None, "amazon/ergo-1.0")
        assert shown(judge_bench.set_up(p, "K")) == (*new, True, 0, "meta/muse-spark-open")
        host = p.st.model["provider"]
        assert host == dict(order=["together"], allow_fallbacks=False) and p.st.model["reasoning"] == dict(effort="low")
        assert shown(judge_bench.set_up(p, "S1n")) == ("", False, False, 1, None, True, 0, "maker/model")
