# -*- coding: utf-8 -*-
"""The switch between the two flows (DISCOVERCHAT_FLOW). No model calls.

    python -m unittest DiscoverChat.tests.test_flow_switch
"""
import unittest
from unittest import mock

from fastapi import HTTPException

from DiscoverChat import config, main
from DiscoverChat.picker.service import Unavailable
from DiscoverChat.session import SessionStore


class _Flow:
    def __init__(self, got):
        self.got = got

    records = None

    def reply(self, question, turn):
        if isinstance(self.got, Exception):
            raise self.got
        return dict(dict(linked="", cards={}, panels=[]), **self.got, about={"points": 25}, spent={"usd": 0.006})


def _chat(got):
    state = {"picker": _Flow(got), "sessions": SessionStore()}
    with mock.patch.object(main, "STATE", state):
        return main.chat(main.AskRequest(message="How is it going?", session_id="s1"))


class FlowSwitchTests(unittest.TestCase):
    def test_the_findings_flow_is_the_default(self):
        self.assertEqual(config.FLOW, "findings")
        self.assertEqual(config.knobs()["flow"], "findings")

    def test_an_answer_of_the_new_flow(self):
        got = _chat(dict(outside=False, text="All.\n\n### A\nOne."))
        self.assertEqual(got.answer, f"All.\n\n### A\nOne.\n\n({config.run_stamp_line()})")
        self.assertEqual((got.move, got.answer_format, got.session_id), ("report", "sections", "s1"))
        self.assertEqual((got.findings, got.citations, got.layout, got.retrieval["points"]), ([], {}, {}, 25))

    def test_its_figures_and_graphs_open_records(self):
        card = dict(id="a-0123456789ab-1-0-0", sentence="Cost: 3", display_sentence="Cost: 3", scope="All", standing="")
        bars = dict(kind="ranked", id=card["id"], ids=[card["id"]], row=3)
        pair = dict(kind="compare", ids=[card["id"], "2-1"], row=3, rows=[dict(id=card["id"]), dict(id="2-1")])
        got = _chat(dict(outside=False, text="All.\n\n### A\nIt is 3.", linked="All.\n\n### A\nIt is [3](#1-0-0).",
                         cards={"1-0-0": card}, panels=[bars, pair]))
        url = config.record_url(card["id"])
        self.assertEqual(got.answer_tagged.split("\n")[-1], "It is [3](#1-0-0).")
        self.assertEqual((got.citations["1-0-0"]["url"], got.citations["1-0-0"]["stamp"]), (url, config.run_stamp_line()))
        self.assertEqual({k: got.layout[k] for k in ("version", "cards", "warnings")}, dict(version=1, cards=[], warnings=[]))
        self.assertEqual(got.layout["panels"][0]["url"], url)
        self.assertEqual([r["url"] for r in got.layout["panels"][1]["rows"]], [url, ""])      # no record: no link

    def test_the_record_page_shows_the_figures_and_escapes_them(self):
        kept = dict(id="a-0123456789ab-1-0-0", question="<b>How?", made="2026-12-24", says="Cost: 3", line="Cost: 3 & more", point="",
                    rest=["Year: 2021 1"], covers=["All"],
                    tables=[dict(title="Cost by year", note="Total: 3", head=["Year", "Cost"], rows=[["2021", "1"], ["2022", "2"]],
                                 marked=["2022"])])
        flow = mock.Mock(records=mock.Mock(get=lambda i: kept if i == kept["id"] else None))
        state = {"picker": flow, "retriever": mock.Mock(corpus={}), "sheets": None}
        with mock.patch.object(main, "STATE", state):
            self.assertEqual(main.record(kept["id"]), kept)
            page = main.record(kept["id"], format="html").body.decode("utf-8")
            with self.assertRaises(HTTPException) as e:
                main.record("a-0123456789ab-9-9-9")
            gone = main.record("a-0123456789ab-9-9-9", format="html")
        self.assertEqual((e.exception.status_code, gone.status_code), (404, 404))
        self.assertIn("This link has expired", gone.body.decode("utf-8"))
        self.assertIn("work for 48 hours", gone.body.decode("utf-8"))
        self.assertIn("kept for 48 hours", page)
        self.assertIn("<tr class=on><td>2022</td><td>2</td></tr>", page)
        self.assertIn("&lt;b&gt;How?", page)
        self.assertIn("Cost: 3 &amp; more", page)
        self.assertNotIn("<b>", page)

    def test_outside_the_records_is_plain_text(self):
        got = _chat(dict(outside=True, text="Outside.", linked=""))
        self.assertEqual((got.move, got.answer_format), ("outside", ""))

    def test_no_answer_is_an_error_without_its_inner_words(self):
        with self.assertLogs(main._log, "ERROR"), self.assertRaises(HTTPException) as e:
            _chat(Unavailable("STOP: USD 5 spent"))
        self.assertEqual(e.exception.status_code, 503)
        self.assertNotIn("USD", e.exception.detail)


if __name__ == "__main__":
    unittest.main()
