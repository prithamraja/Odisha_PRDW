# -*- coding: utf-8 -*-
"""WP-D18 -- readable names and the highest/lowest groups in the search text.

    python -m pytest DiscoverChat/tests/test_search_text.py -q

On the stored findings file and small hand-made figures. No view parquet, no
model, no network.
"""
import copy
import json
import os
import tempfile
import unittest

import numpy as np

from DiscoverChat import config  # noqa: F401  -- puts Insights/src on sys.path
from DiscoverChat import corpus as corpus_mod
from DiscoverChat import gates
import phase5d_retrieval_corpus as p5d
from phase5_ranking import generate_nl_summary
from phase5e_insight_prose import cleaned_sentence


def _figures(n, top=None, bottom=None):
    top = top or [f"Group {chr(65 + i)}" for i in range(min(5, n))]
    bottom = bottom or [f"Group {chr(65 + n - 2)}", f"Group {chr(65 + n - 1)}"]
    return {"what_this_is": p5d.FIGURES_WHAT_THIS_IS,
            "total": "Rs 10.00 crore", "measure_unit": "rupees",
            "how_aggregated": "totalled across rows - an absolute figure",
            "count_breakdown_values": n,
            "top_values": {k: {"value": "Rs 1.00 crore"} for k in top},
            "bottom_values": {k: {"value": "Rs 1,000"} for k in bottom}}


class _FakeCorpus:
    """The gate's view of a corpus, with records of our choosing."""

    def __init__(self, real, records):
        self.stamp = real.stamp
        self.meta = {"findings": len(records)}
        self._findings = [corpus_mod.Finding(i, r) for i, r in enumerate(records)]

    def all(self):
        return iter(self._findings)


class SearchText(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.corpus = corpus_mod.load()
        cls.records = [f.data for f in cls.corpus.all() if not f.is_decomposition]
        cls.by_id = {r["finding_id"]: r for r in cls.records}

    # -- the Highest / Lowest line -------------------------------------------
    def test_lowest_named_unless_already_highest(self):
        # 6 groups: the two lowest are not in the top three, so both are named.
        self.assertEqual(p5d.extremes_line(_figures(6)),
                         "Highest: Group A, Group B, Group C. Lowest: Group F, Group E.")
        # 4 groups: the 3rd is already highest, so only the 4th is lowest.
        self.assertEqual(p5d.extremes_line(_figures(4)),
                         "Highest: Group A, Group B, Group C. Lowest: Group D.")
        # 3 groups: every group is already named highest.
        self.assertEqual(p5d.extremes_line(_figures(3)),
                         "Highest: Group A, Group B, Group C.")

    def test_lowest_named_lowest_first_at_eight_groups(self):
        line = p5d.extremes_line(_figures(9))
        self.assertEqual(line, "Highest: Group A, Group B, Group C. "
                               "Lowest: Group I, Group H.")

    def test_no_line_without_figures(self):
        self.assertEqual(p5d.extremes_line(None), "")
        self.assertEqual(p5d.extremes_line({}), "")

    def test_names_only_never_figures(self):
        line = p5d.extremes_line(_figures(9))
        self.assertNotIn("Rs", line)
        self.assertFalse(any(ch.isdigit() for ch in line))

    def test_varies_finding_has_no_figures(self):
        note = {"note": "Varies across members -- see individual patterns",
                "size_share": {"x": 1}}
        self.assertIsNone(p5d.figures_from_stats(note))
        kept = p5d.figures_from_stats({"top_values": {"A": {}}, "note": "n",
                                       "size_share": {}, "count_breakdown_values": 1})
        self.assertEqual(set(kept), {"what_this_is", "top_values",
                                     "count_breakdown_values"})

    # -- line 1 ----------------------------------------------------------------
    def test_failure_rule(self):
        self.assertTrue(p5d.readable_failure(
            "values have an unusual value at ('2025-03', 'ABOVE') in the months."))
        self.assertTrue(p5d.readable_failure(""))
        self.assertIsNone(p5d.readable_failure(
            "Across every year, Code 101 and Code 105 lead on planned tied funding."))

    def test_line_one_is_readable_and_sentence_unchanged(self):
        r = self.by_id["1-00121"]
        c = p5d.candidate_from_record(r)
        text = p5d.build_embed_text(c, r["view"], r["figures"])
        self.assertEqual(text.split("\n")[0], cleaned_sentence(r))
        self.assertNotIn("overspend_vs_plan", text.split("\n")[0])
        # The record's `sentence` is still the engine's own.
        self.assertEqual(r["sentence"], generate_nl_summary(c))
        self.assertIn("overspend_vs_plan", r["sentence"])

    def test_outlier_keeps_engine_sentence(self):
        outliers = [r for r in self.records if r["pattern_type"] == "OUTLIER"]
        self.assertTrue(outliers)
        for r in outliers:
            c = p5d.candidate_from_record(r)
            line, why = p5d.readable_sentence(c, r["view"])
            self.assertEqual(line, r["sentence"])
            self.assertTrue(why)

    def test_stamp_lists_exactly_the_failures(self):
        listed = {x["finding_id"] for x in
                  self.corpus.stamp["search_text"]["line_1_engine_sentence"]}
        failing = {r["finding_id"] for r in self.records
                   if p5d.readable_failure(cleaned_sentence(r))}
        self.assertEqual(listed, failing)

    def test_store_text_rebuilds_to_its_hash(self):
        import hashlib
        for r in self.records[::97]:
            text = p5d.regenerate_embed_text(r)
            self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(),
                             r["embed_text_sha256"], r["finding_id"])

    def test_figures_say_what_they_are(self):
        with_figs = [r for r in self.records if r.get("figures")]
        self.assertTrue(with_figs)
        for r in with_figs:
            self.assertEqual(r["figures"]["what_this_is"], p5d.FIGURES_WHAT_THIS_IS)
            self.assertLessEqual(set(r["figures"]) - {"what_this_is"}, set(p5d.FIGURE_KEYS))
        for r in self.records:
            if "(varies)" in (r["measure"], r["breakdown"]):
                self.assertIsNone(r.get("figures"), r["finding_id"])

    # -- the seed file -----------------------------------------------------------
    def test_seed_refuses_another_pin(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "seed.npz")
            pin = dict(p5d.semantic_pin(), dims=512)
            np.savez(path, sha256=np.array(["x"]), vectors=np.zeros((1, 4), np.float32),
                     semantic_pin=np.array(json.dumps(pin)))
            with self.assertRaises(SystemExit):
                p5d.seed_vector_cache(path, {}, [{"embed_text_sha256": "x"}])

    def test_seed_fills_only_what_is_missing(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "seed.npz")
            np.savez(path, sha256=np.array(["a", "b", "c"]),
                     vectors=np.ones((3, 4), np.float32),
                     semantic_pin=np.array(json.dumps(p5d.semantic_pin())))
            cache = {"a": np.zeros(4, np.float32)}
            got = p5d.seed_vector_cache(path, cache, [{"embed_text_sha256": "a"},
                                                      {"embed_text_sha256": "b"}])
            self.assertEqual(got["used"], 1)
            self.assertEqual(sorted(cache), ["a", "b"])
            self.assertEqual(float(cache["a"].sum()), 0.0)   # never replaced

    # -- the gate line fails when it should ---------------------------------------
    def _gate(self, records):
        return gates._search_text_readable({"corpus": _FakeCorpus(self.corpus, records)})

    def test_gate_passes_on_the_store_sample(self):
        sample = [r for r in self.records if r["pattern_type"] == "OUTLIER"]
        sample += self.records[:50]
        self.assertIn("search texts rebuilt", self._gate(sample))

    def test_gate_fails_on_a_changed_hash(self):
        r = copy.deepcopy(self.by_id["1-00121"])
        r["embed_text_sha256"] = "0" * 64
        with self.assertRaises(AssertionError):
            self._gate([r] + [x for x in self.records if x["pattern_type"] == "OUTLIER"])

    def test_gate_fails_on_a_name_not_in_its_figures(self):
        """A builder that named some other group would rebuild its own text to
        its own hash -- so the names rule, not the hash, must catch it."""
        import hashlib
        from unittest import mock
        r = copy.deepcopy(self.by_id["1-00121"])
        outliers = [x for x in self.records if x["pattern_type"] == "OUTLIER"]
        with mock.patch.object(p5d, "extremes_line",
                               lambda figures: "Highest: Somewhere Else." if figures else ""):
            r["embed_text_sha256"] = hashlib.sha256(
                p5d.regenerate_embed_text(r).encode("utf-8")).hexdigest()
            with self.assertRaises(AssertionError) as caught:
                self._gate([r] + outliers)
        self.assertIn("Highest names", str(caught.exception))

    def test_gate_fails_when_figures_lose_their_line(self):
        r = copy.deepcopy(self.by_id["1-00121"])
        r["figures"] = None
        with self.assertRaises(AssertionError):
            self._gate([r] + [x for x in self.records if x["pattern_type"] == "OUTLIER"])

if __name__ == "__main__":
    unittest.main()
