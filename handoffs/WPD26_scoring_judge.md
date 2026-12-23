# WP-D26 brief: a judge that scores every line (offline build and test)

**Written:** 23 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Number:** this package began as WP-D25. Another session's package has that number (`WPD25_sector_hints_and_small_lines.md`, working in `C:\dev\odisha-d23`), so this one is WP-D26. Its clone keeps the name `odisha-d25`.
**Builds on:** WP-D22 (the picker), WP-D23 (the list) and WP-D24 (the reading prompt). Read `handoffs/WPD22_REPORT.md` and `handoffs/WPD23_REPORT.md` first. Where they differ from this brief, this brief wins.

## Goal

In WP-D22 the model was asked to **pick** 8 lines and then 17 more. No model clearly beat code's own order, and unusual insights rarely reached the top.

The new judge **scores** instead. The model gives every line three scores and points out repeats. Code does the rest: drops, removes repeats, adds up, sorts, and sends up to 25 lines to the writer.

Why unusual insights were lost, from WP-D22's saved runs:

- About half of the insights that set the named place apart were not picked at all. Only 5 to 8% were in the first 8.
- None of the 1,734 insight lines shown to the models carried an amount or a count. Every fact line did. So a model could not see that one insight was about Rs 85 lakh and another about 14 works.

## The operator's decisions

1. The model scores every line from 1 to 10 on **ANSWERS**, **MATTERS** and **UNUSUAL**.
2. The prompt says who the officer is and what they decide.
3. Insight lines carry their figures, so the model can judge size and rarity.
4. The model never combines or rewrites lines. It only says which earlier line makes the same point.
5. A line below 3 on ANSWERS is dropped. A line below 3 on MATTERS is dropped, unless it has 9 or 10 on ANSWERS or on UNUSUAL.
6. Total = ANSWERS twice + MATTERS + UNUSUAL.
7. **Up to 25 lines go to the writer, best first. There is no longer a "first 8" and "support 17".**
8. The test must be able to see lost insights, so the keys get unusual insights of their own.

## Out of scope

Reading the question (WP-D23 and WP-D24), the list's limits (60 insights, 20 facts), opening a part (Call 3), the writer, the live service, and the mining. Leave Call 3 in the code, but do not run it in this test. Do not count the key items marked `opened`.

## Rules for the package

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, its settings (`Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml`) and `handoffs/WPD26_REPORT.md`.
2. **Work in a new local clone,** never in the Drive folder: `C:\dev\odisha-d25`, cloned from the Drive repository, branch `report_tests`, with `core.autocrlf=false`. It should start at `080f012` or later. Copy the data you need from `C:\dev\odisha-d23\local_only\`; do not change that folder.
3. **Data and raw model logs stay in** `C:\dev\odisha-d25\local_only\` and are never committed. Check `git status` and `git diff --cached --stat` before every commit.
4. **Commit on `report_tests`. Never push. Never touch `master`.** **Do not merge into the Drive repository.** WP-D25 is changing the same files and will merge first. Leave your commits in your clone and say so in your reply; the PM will tell you when to combine them. The Drive folder holds other sessions' untracked files: do not add, move, change or delete them.
5. **Money.** The operator approved up to **USD 1.00 in total** for this package on 23 December 2026. Start a fresh log folder and set the client's stop limit to 1.00. Check the OpenRouter balance first and stop if it is under USD 3, because the live search shares the account. Pilot 3 questions (K02, K05, K08) on each set-up before the full run. Same key and host as WP-D22; never print, log or commit the key. Send no personal details with requests.
6. **Nothing about Odisha in code or prompt templates.** The department's words live in settings. A deployment that leaves a text out gets a prompt without it.
7. **The sample is only a sample.** No special handling of any value seen in this data.
8. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
9. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

## Part 1: figures on the insight lines (code only)

`Patterns.sentence` says "in most districts" and gives no amounts. `Patterns.details` already works out both. Put them on the line itself.

| Today | New |
|---|---|
| Spending by sector: in most districts Drinking water and Sanitation are the top two; in Khordha district, Drinking water and Roads instead. | Spending by sector: in 5 of 9 districts Drinking water and Sanitation are the top two; in Khordha district, Roads (Rs 85.4 lakh, 26%) and Drinking water (Rs 76.0 lakh, 23%) instead. |
| Works abandoned by type of work: in most blocks new works is largest; in Khordha district, maintenance works instead. | Works abandoned by type of work: in 9 of 16 blocks new works is largest; in Khordha district, maintenance works (14, 67%) instead. |

Rules:

- **The count** ("5 of 9") comes from the finding the sentence is said by, not from another finding attached to the line.
- **Amount and share** go on the groups named for the asked place. If no place is asked, they go on the leading groups, for all rows of that slice. List the groups largest first.
- **No single measure** ("on most measures"): give the count only ("on 18 of 20 measures"). Never make up an amount.
- **Averages** get no share. "Spread evenly" gets the count only.
- **Take the figures from the cleaned table** with the function that `details` uses, so the line and its detail cannot disagree.
- **Duplicates:** the list removes lines with the same text. Compare the text without figures, as today, so the same lines are on the list as before.
- Put it behind a setting, `insight_figures`, default true. With it off, the list must be exactly WP-D23's.

Check: work out every printed count, amount and share again with separate code, for all names in WP-D23's audit. None may be wrong. Report how much longer the lists get.

## Part 2: the judge

### The prompt (`prompts/judge_score.txt`), word for word

```
{background}

{officer_needs} Your job is to decide which lines below are most pertinent to their question.

An officer asked: {question}

Each line is one fact or pattern worked out from the records.

{numbered_list}

Give every line three scores from 1 to 10.

ANSWERS: does it help answer this question?
9-10 = answers it directly
6-8 = answers part of it, or helps explain the answer
3-5 = background: right place or subject, but not what was asked
1-2 = about something else

MATTERS: would it affect what the officer does next?
9-10 = a clear reason to act: a lot of money or work is stuck, or something is going far better or worse than elsewhere
6-8 = a large amount, or a large share sits in one part
3-5 = worth knowing, but nothing to act on
1-2 = says very little: evenly spread, almost no difference, or a tiny amount

UNUSUAL: does it set this place or group apart?
9-10 = the only one, the highest or lowest, or unlike nearly all others
6-8 = different from most others
3-5 = slightly different
1-2 = much the same as others, or the line does not say

A big number alone is not a 9 or 10. Good news counts as much as bad news. Use the whole range. Use only what the line says.

SAME AS: if an earlier line makes the same point, give its number. Otherwise 0. Two lines on one subject that make different points are not the same.

Reply with JSON only, one row for every line, in order: [line, ANSWERS, MATTERS, UNUSUAL, SAME AS]
{"scores": [[1, 0, 0, 0, 0], [2, 0, 0, 0, 0]]}
```

- `{background}` is the setting WP-D24 added, unchanged.
- `{officer_needs}` is a new setting. For this deployment: "Officers decide which places to follow up, where money is stuck and what to fix first. They are busy people with limited attention."
- The reply is rows of numbers, not named fields, because a named reply for 80 lines is about 2,600 tokens and this one is about 1,200. At the speeds seen in WP-D22 that is about 45 seconds against 20 on Gemma.
- Raise the reply limit for this call to fit 80 rows. The reading step's limit of 400 stays as it is.

### What code does with the reply, in this order

1. **Read it.** Rows out of range or for a line not on the list are ignored and logged. If more than 1 line in 10 has no row, try once more, then fall back to code's own order. A line still without a row gets 3, 3, 1.
2. **Drop** by decision 5.
3. **Remove repeats.** Lines linked by SAME AS form a group. Keep the one with the highest total and leave the others out. **Ignore a SAME AS** when both lines are facts (facts are built so that they never repeat), or when the two lines are about different places or names. "Roads instead" for Khordha and for Cuttack are two points, not one.
4. **Total and sort.** Total = ANSWERS twice + MATTERS + UNUSUAL. Ties: higher ANSWERS, then MATTERS, then UNUSUAL, then list order.
5. **Take the first 25,** or fewer if fewer are left. Do not fill up with dropped lines. If nothing is left, fall back to code's order.
6. **Keep the existing safety rule:** the main line of a chosen topic is never lost. If it is missing, it takes the last place. Log it, and report how often this happens.

Every weight and cut-off above is a setting (`counts` or a new `judge` part), with these values as defaults.

### The hand-over

- One list of up to 25 points, best first, under: "Main points, most important first. Do not make the same point twice."
- Every point gets its one line. Then detail is added from the top down until the hand-over reaches 13,000 tokens (a setting; it leaves about 3,000 of the 16,000 for the writer's own instructions). A point's detail goes in whole or not at all.
- By my count, full detail on 25 lines fits for 10 of the 12 test questions. The two comparisons would need 19,000 to 23,000.

Keep the old picking step in the code, chosen by a setting, so the two can be compared.

## Part 3: the keys (before any model call)

### Unusual insights, a new part of each question: `unusual`

I chose these from the lists the present code builds. All ten are on their lists. Store addresses only, as before. Add an optional `measure` to a pattern address, so that "Roads instead" for spending is not met by a line about ongoing works.

| Question | Unusual insight | Address |
|---|---|---|
| K02 Kalimela | Abandoned works are mostly solid waste (20 of 22) | works abandoned, by `asset_category_label`, instead: Solid Waste Management |
| K05 Khordha | Roads leads spending, ahead of drinking water and sanitation | `total_expenditure`, by `focus_area_name`, instead: Roads |
| K06 Boipariguda | Most untied grants have no theme mapped (Rs 2.43 crore, 46%); in 18 of 20 GPs infrastructure leads | `fund_untied_total`, by `theme`, instead: Theme not mapped |
| K07 Biswamathpur | The clean and green theme is mostly approved, not started (Rs 1.92 crore, 79%) | `total_cost`, by `status_label`, instead: Activity Approved |
| K08 Lahunipara | Good Governance has the most activities | `n_activities`, by `theme`, instead: Theme 8 |
| K08 Lahunipara | Hardly any maintenance works (2%); 14 of 16 blocks differ | `n_activities`, by `work_type_label`, instead: New/Fresh and Work type not recorded |
| K09 Khordha | Roads leads spending | as K05, at Khordha |
| K09 Cuttack | Roads leads spending | as K05, at Cuttack |
| K09 Cuttack | Abandoned works are mostly household sanitation (93, 74%) | works abandoned, by `asset_category_label`, instead: Household Sanitation, at Cuttack |
| K10 Kalimela | Abandoned works are mostly solid waste | as K02, at Kalimela |

K01, K03, K04, K11 and K12 have none: their unusual insights are narrow or do not bear on the question.

### Lead points: mark `lead: true` on these must-haves

They should be near the very top. WP-D22's bench ignored order.

| Question | Lead points |
|---|---|
| K01 | share of plan spent and unspent money; missing sanction records |
| K02 | size of plan and share spent; drinking water in the plan and its share spent |
| K03 | total unspent; by GP; by sector |
| K04 | share of activities and of plan and of spending; share of its plan spent |
| K05 | share of plan spent; roads leads its spending |
| K06 | rural housing holds much of the shortfall; share of plan spent |
| K07 | lowest share of plan spent on the largest plan |
| K08 | Good Governance has the most activities; smallest plan of the blocks |
| K09 | share of plan spent; roads in the plan |
| K10 | share of plan spent; largest sector in each plan |
| K11 | planned and sanctioned and spent; infrastructure leads |
| K12 | share of works with a photo; the GP with no photo at all |

That is 24.

Do not change a key after seeing a model's scores. If one is wrong or unfair, score it as written and say so.

## Part 4: the test

Use each question's right names and topics from the key, so that only the judge is tested. Same list for every row.

| | Set-up | Runs |
|---|---|---|
| C | Code's order: the first 25 lines of the list, no model | 1, free |
| P1, P2 | WP-D22's picking prompt, on Gemma and on DeepSeek low | 1 each |
| S1 | Scoring, Gemma 4 31B, no reasoning, one call | 3 |
| S2 | Scoring, Gemma, list split into three calls at the same time | 3 |
| S3 | Scoring, DeepSeek V4.1 Flash 1017, low reasoning, one call | 3 |
| S1x, S3x | S1 and S3 with the lines in a shuffled order (fixed seed) | 1 each |
| S1n, S3n | S1 and S3 with `insight_figures` off | 1 each |

- **S2** is there for speed. Deal the lines out in turn, so that each call sees facts and insights. SAME AS works only inside one call, so report the repeats that get through.
- **S1n and S3n** show what the figures on the insight lines are worth. The operator asked for this comparison.
- **The shuffle** shows whether a line scores well because of what it says or because it comes first. Numbers in the prompt always run from 1.

### What counts as a pass (average of the runs)

My own free count of code's order, on today's lists: must-haves 63 of 64 in the first 25 and 59 in the first 8; unusual insights 7 of 10 in the first 25 and **0 of 10 in the first 8**.

| Measure | Target |
|---|---|
| Must-haves in the 25, of 64 | 60 |
| Lead points in the first 5, of 24 | better than code's order |
| Unusual insights in the 25, of 10 | 8 |
| Unusual insights in the first 8, of 10 | 4 |
| Same lines in the 25, normal order against shuffled | 80% |
| Replies that could not be used after one retry | 0 |

Also report, with no target:

- the spread of each score: how many lines get each value, and how many lines tie at 25th place
- how much a line's scores move between runs
- how many lines each rule dropped, how many SAME AS links were made, and how many of those were wrong (read them all, for one run of each set-up)
- average scores of facts against insights
- **the plain sum** (ANSWERS + MATTERS, no UNUSUAL) and **ANSWERS counted once**, worked out from the same replies at no cost
- seconds (middle, 19 in 20 under, slowest), tokens and cost for each question
- the size of the hand-over, and how many points got their detail

**Tuning:** at most two changes to the prompt, one at a time, on the six `tune` questions only. Look at the other six once, at the end. If a change does not help, go back to the text above.

**If no scoring set-up beats code's order** on both lead points and unusual insights, say so plainly. Do not keep adjusting.

### Existing checks

Gates and tests as before: 52 of 54 with the same two known reds, 341 existing tests, 99 picker tests. Add tests on the made-up table for: figures on lines, each drop rule, the 9-or-10 exception, repeats (including the two cases where SAME AS is ignored), ties, a bad reply, and the hand-over's limit.

## Part 5: the report (`handoffs/WPD26_REPORT.md`)

For a reader who does not read code: plain English, short, the answer first. Leave it uncommitted.

1. In short: does scoring beat code's order and picking? Which set-up do you recommend, and at what speed?
2. The results table, with every set-up.
3. **The top 10 lines for four questions** (K02, K05, K08, K09), code's order next to the best scoring set-up, with the three scores. The operator will read these, so give the whole line.
4. What went wrong, with examples.
5. Decisions needed, each with your recommendation.
6. Cost, time and your own choices.

Quote at most 80 insight lines in all.
