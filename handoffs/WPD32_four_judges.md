# WP-D32 brief: Gemma, DeepSeek, Sonnet and Opus as the scoring judge

**Written:** 24 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D26, the scoring judge (`WPD26_scoring_judge.md` and `WPD26_scoring_judge_REPORT.md`). Its rules still hold. Where they differ, this brief wins.

**Parts 1 and 2 were approved by the operator on 24 December 2026, with up to USD 3.00 of model calls. Part 3 is not approved.**

## Goal

WP-D26 tested the judge on Gemma 4 31B and DeepSeek V4.1 Flash. The operator wants Claude Sonnet 5.6 and Claude Opus 5.6 beside them, to see how much a stronger model adds. All four get the same new prompt, the same lists and the same sums.

## The operator's decisions

1. **The judge gets its own opening sentence.** The old one was written for the step that reads the question.
2. **Weights:** ANSWERS 2, MATTERS 1.5, UNUSUAL 1.
3. **Sonnet and Opus are tested too.**

Proposed by the PM and approved with this package: **the judge does not see the figures on insight lines, and the writer still does.** In WP-D26 the figures did not help either model score.

## Rules

- **Where:** `C:\dev\odisha-d25`, branch `report_tests`, on top of `7ef2e96`. Do not merge, do not push, never touch `master`. Leave the Drive folder and every other clone as they are.
- **Same lists as WP-D26.** Use the store in that clone. WP-D31 is changing how the 60 insights are shared out; do not bring that in, or the results cannot be compared.
- **Nothing about Odisha in code or prompt templates.** The new sentence lives in the settings.
- Data and raw logs stay in `local_only/` and are never committed. Never print, log or commit a key.
- Do not tune the prompt on these results.

## Part 1: changes (no model calls)

1. **Opening.** The first sentence of the judge's prompt becomes: "You are helping an officer of the Panchayati Raj and Drinking Water Department in Odisha, India." The rest of the prompt stays word for word. The reading step uses the same background text and must not change: check that its prompt is the same, byte for byte, before and after.
2. **Weights:** 2, 1.5 and 1 in the settings.
3. **Two switches instead of one for the figures:** one for the lines the judge sees (off), one for the lines the writer gets (on). Line numbers must match between the two.
4. **The client.** Take over three things from the Drive repository's `DiscoverChat/picker/client.py` (commits `6c2375d` and `0998c9c`): a request without a temperature, the cost of calls billed to the account's own key, and the reply that is not used after a refusal. Without the second one the stop limit does not see Claude's cost.
5. All existing tests pass. Add tests for 1 to 4.

## Part 2: the scoring runs (paid)

The 12 questions of WP-D26, one call each, names and topics from the key.

| Set-up | Model | Thinking | Runs |
|---|---|---|---|
| G | `google/gemma-4-31b-it`, host as in WP-D26 | off | 3 |
| D | `deepseek/deepseek-v4.1-flash-1017`, as in WP-D26 | low | 3 |
| N | `anthropic/claude-sonnet-5.6` on OpenRouter, no temperature | low | 1 |
| O | `anthropic/claude-opus-5.6` on OpenRouter, no temperature | low | 1 |

- **Stop limit: USD 3.00 for everything,** in a fresh log folder. Expected: Sonnet 0.40 to 0.90, Opus 0.80 to 1.85, the other two about 0.35 together.
- **Who pays:** OpenRouter bills Claude calls to the operator's own Anthropic key. Neither the OpenRouter balance nor its cost field shows them. Check that the client counts them on the first call.
- **Pilot first:** K02, K05 and K08 on N and O. Work out the full cost from the tokens used. If the whole package would pass USD 3.00, stop and report.
- If a host refuses the reply's shape, use the simpler shape (`fixed_rows: false`), then no shape at all. The code that checks the reply stays the same. Say in the report which one was used.
- Run the four set-ups at the same time, with a few questions at a time in each.

## What to report (`handoffs/WPD32_REPORT.md`)

Plain English, results first, one table:

1. **Right lines** in the top 3 (of 35), in the top 8 (of 72) and in the 25 (of 72). Use the key from `WPD26_what_the_picker_sees.md`. It was made by another session, so it does not favour this judge.
2. **WP-D26's own measures:** must-haves in the 25, lead points in the first 5, unusual insights in the first 8 and in the 25.
3. **Seconds** (middle and slowest) and **USD per question.**
4. Replies that failed, and how many lines each model dropped, called repeats, or scored 9 or 10.
5. Code's order and WP-D26's results beside them.
6. **For K02, K05 and K08:** the first 10 lines from each of the four models, side by side, with their scores.
7. For G and D, how far the three runs differ. **N and O ran once. Do not call a gap real if it is no larger than the spread between G's or D's runs.**

No pass mark. The operator decides from the table and the side-by-side lines.

## Part 3: written answers side by side (not approved, for later)

About six new questions, answered by one fixed writer from each judge's lines, with no labels, for the operator to compare. The PM picks the judges for it after Part 2, writes the details and brings the cost to the operator first.

## Addition, 24 December 2026: three more models

Asked for by the operator after Part 2. Same 12 questions, prompt, weights, hidden figures and measures as Part 2, so that the results go in the same table.

| Set-up | Model on OpenRouter | Thinking | Runs |
|---|---|---|---|
| M | `meta/muse-glimmer-1.5` (30B, open weights) | low, cannot be switched off | 3 |
| E | `amazon/ergo-1.0` | cannot be switched off; ask for low and see if it is followed | 1 |
| K | `meta/muse-spark-open` (816B, open weights) | low, cannot be switched off | 1 |

- **Stop limit: USD 1.00 for all three,** in a fresh log folder. Expected: 0.10 to 0.35 for M, 0.10 to 0.40 for each of the others. Pilot K02, K05 and K08 on each first; stop and report if the whole would pass USD 1.00.
- Stop if the OpenRouter balance is under USD 5: the live search shares the account.
- Results are added to `WPD32_REPORT.md` as a new section.

## Addition 2, 24 December 2026: Mistral 5 Flash as judge

Asked for by the operator after Muse Glimmer was chosen as the judge. In another session the operator chose Mistral 5 Flash (low thinking) as the writer, so this also shows whether one model could do both jobs. Glimmer stays the judge in the settings whatever the result; the operator decides.

| Set-up | Model on OpenRouter | Thinking | Runs |
|---|---|---|---|
| F | `mistralai/mistral-5-flash`, host `mistral/zdr` only (it keeps no data; never `mistral/contributor`) | low, cannot be switched off; takes no temperature | 3 |

- Same 12 questions, prompt, weights, hidden figures and measures as M. Check first that the prompts are identical to M's saved ones.
- `c3847f5` (a fact and its own split become one point) came after the other judges ran. It works after the scoring, so score F once and report it twice, with no extra calls: `join: false`, to stand in the same table as the other judges, and `join: true`, next to the saved scores of G, D, N, O, M and K put through the same step.
- **Stop limit: USD 0.30,** in a fresh log folder. Expected: about 0.05 to 0.15. Pilot K02, K05 and K08 first; stop and report if the whole would pass the limit.
- Stop if the OpenRouter balance is under USD 5: the live search shares the account.
- Results are added to `WPD32_REPORT.md` as section 9.
