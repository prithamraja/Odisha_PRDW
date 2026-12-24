# WP-D29 brief: version 3 of the reading prompt (Grants wording), on Gemma and on Sonnet 5.6

**Written:** 24 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D28 (`handoffs/WPD28_places_and_topics.md`, `handoffs/WPD28_REPORT.md`). All its rules for the package still hold, with the values below. Where they differ, this brief wins.

## Goal

In WP-D28, version 2 read "How are untied funds being used?" as General, because the new description of Grants said only where money comes from. Fix that one description, and run the test on Gemma 4 31B and on Claude Sonnet 5.6.

## The operator's decisions

1. **Only the Grants description changes.** The other two fixes from WP-D28 (listing districts again; ignoring a sector when no subject is written) are **not** wanted now. Do not build them.
2. Run on Gemma 4 31B and on Sonnet 5.6, side by side, with cost beside performance.

## Part 1: the change

Add **version 3** (`v3`) in `picker.yaml`: `v2`, with this meaning for Grants and schemes:

```
tied and untied grants and named schemes: how much, and how they were used
```

Nothing else changes. Keep `v1` and `v2` as they are. **Leave `version: base` on:** the operator decides after seeing the results.

## Part 2: the questions

All 236 from WP-D28, and **10 new ones about grants** (set G). Commit the key before any call. Topics are scored strictly, as in WP-D28's set T: at least one "needed", none outside "needed" and "allowed".

| # | Question | Right names | Needed | Allowed |
|---|---|---|---|---|
| G1 | How is the tied money being used in Ganjam? | Tied; district Ganjam | Grants | Spending |
| G2 | What happened to the untied grants in Koraput? | Untied; district Koraput | Grants | Spending, Stage of work |
| G3 | How are Finance Commission funds being used in Bargarh? | district Bargarh; with or without the XV Finance Commission scheme | Grants | Spending, Sanctioned money |
| G4 | Is State Finance Commission money being spent in Khordha? | the 5th State Finance Commission scheme; district Khordha | Grants, or Spending | Shortfall, Sanctioned money |
| G5 | How do GPs use their own funds? | Own Funds, as a scheme or as a fund component | Grants | Spending |
| G6 | Rayagada mein untied paisa kahan gaya? (where did the untied money go in Rayagada) | Untied; district Rayagada | Grants | Spending |
| G7 | What share of Sundargarh's plan is tied? | Tied; district Sundargarh | Grants | Planned cost |
| G8 | How much did Cuttack spend on works? | district Cuttack | Spending | |
| G9 | How are the planned works in Malkangiri doing? | district Malkangiri | General, or Stage of work | Falling behind |
| G10 | Which scheme pays for the most works? | none | Grants | Number of activities |

G8 and G9 check that the new wording does not pull in questions that are not about grants.

If an answer proves wrong or unfair, score it as written and say so.

## Part 3: the runs, all at the same time

| | Questions | Calls | Stop limit |
|---|---|---|---|
| Gemma, v2 | the 10 new ones, 3 times | 30 | USD 0.02 |
| Gemma, v3 | the 10 new ones and WP-D28's 54, 3 times; the older 182, once | 374 | USD 0.13 |
| Sonnet 5.6, v3 | all 246 once; then the 64 twice more if the limit allows | 246 to 374 | USD 2.25 |

At most **USD 2.40** in total. Pilot 3 old questions for each of the two v3 rows first. Own process and own log for each row. Stop everything if the OpenRouter balance falls under USD 8.

**Sonnet's settings**

- `anthropic/claude-sonnet-5.6` on OpenRouter, pinned to the host `anthropic`, no fallbacks, with the same fixed reply shape.
- Reasoning `{"effort": "low"}`. Thinking cannot be switched off on this model.
- **Leave `temperature` out of the request.** The model does not accept a value other than its default. The client sends 0 today, so it needs a way to leave it out; today's requests for Gemma must not change.
- Room for the reply: 4,000 tokens, because thinking counts.
- A reply can also stop because it did not match the shape, or because the model declined. Treat both as a failed reply: one second try, then count it.
- After the pilot, work out what the full run will cost. If it will not fit, do one pass only and say so.
- Gemma stays the model in `picker.yaml`.

## What to report

No pass or fail this time: the operator will decide. Report plainly.

1. **One table** with Gemma today, Gemma v2, Gemma v3 and Sonnet v3 (and GLM and Muse on v2 from WP-D28, marked as an earlier version of the prompt): every measure of WP-D28's pass table, the strict score on set T and on set G, how many of the 236 were fully right on the first run, cost for 1,000 questions, tokens in / out / thinking, seconds (middle, 19 in 20 under, slowest), and failed or retried replies.
2. **Did the Grants wording work?** The three grant questions that v2 lost, the 10 new ones on v2 and v3, and anything that got worse from v2 to v3.
3. **Every question where Sonnet and Gemma v3 differ in being right,** both ways round.
4. **Every remaining miss of Gemma v3:** the question, what Gemma answered, and what the officer would get.
5. Your choices, the cost and the time.

Gates and tests as in WP-D28: 52 of 54 with the same two known reds, 341 existing tests, 158 picker tests plus yours. Add a test that `v3` differs from `v2` in the Grants line only, and one that a model without a temperature gets none.

Write `handoffs/WPD29_REPORT.md`, in plain English for the operator, at most two pages before any appendix. Copy it to the Drive folder and leave it uncommitted.
