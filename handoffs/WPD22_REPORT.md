# WP-D22 report: can a small model choose what goes in an answer?

Run on 2026-12-22. Model: Gemma 4 31B (host Parasail, 8-bit, thinking off, temperature 0). Offline only; nothing live changed. Nothing pushed or deployed.

**Added later the same day:** the same test with reasoning on, for Gemma and for DeepSeek V4.1 Flash 1017. See "Second test: models that reason first". It changes the recommendation: use a model to read the question, and code to choose the lines.

## In short (first test: Gemma without reasoning)

**Gemma did not beat code at choosing the lines.** Of 64 must-have facts over 12 questions:

| | In the first 8 | In all 25 |
|---|---|---|
| Code alone, given perfect topics | **57** | **64** |
| Code alone, on the topics Gemma chose | 50 | 57 |
| Gemma, prompts as in the brief (arm B, average of 3 runs) | 51 | 60 |
| Gemma, revised prompt (arm C, average of 3 runs) | 51 | 60 |
| Gemma choosing lines, given perfect topics (1 run) | 51 | 56 |

- **On equal terms it is a tie or worse.** With the same topics, Gemma has 51 and code 50. With perfect topics, code has 57 and Gemma 51.
- **Where Gemma helped:** one question. "Where is money planned but not spent?" was read as Planned cost and Spending, not Shortfall. List order then found 0 of 7, and Gemma found all 7 further down the list.
- **Where Gemma hurt:** Lahunipara (2 of 5 facts reach the writer, against 5 for code) and untied funds (0 of 5 in the first 8, against 4). On both it chose 7 or 8 patterns for the first 8 and passed over the main figures.
- **Reading the question went well for names** (24 of 24 right) and badly for "we cannot answer this": 0 of 20 stopped with the brief's wording, 16 of 20 with the revised wording, no wrong stops. The brief asks for 18, so **gate 5 is not met**.
- **Cost:** USD 0.05 for the whole test; about USD 0.0004 and 5 to 6 seconds for each question.

**What to decide**

1. **Who chooses the lines?** After the second test I recommend code, with one small change to its order (below).
2. **Who reads the question?** I recommend DeepSeek V4.1 Flash 1017 at low reasoning. It meets the stop rule, 19 of 20.
3. **Share of sanctioned money spent:** count only works with a sanction record (as built), or all spending (as in the brief's figures)? See "Differences from the brief's figures".
4. **The subjects list** at the end of this report needs your check.

## Second test: models that reason first

Same 12 questions, 3 runs each, same prompt (the revised one), same host (Parasail, 8-bit). Only the model and its reasoning changed.

| Of 64 must-haves | First 8 | All 25 | Seen on the line itself, 8 / 25 | Unanswerable stopped, of 20 | Time to pick, middle / slowest | Cost per question, all calls |
|---|---|---|---|---|---|---|
| Gemma, no reasoning (first test) | 51 | 60 | 30 / 35 | 16 | 3 s / 8 s | USD 0.0004 |
| Gemma, reasoning high | 51 | 61 | 31 / 42 | 18 | 70 s / 301 s | USD 0.003 |
| DeepSeek, reasoning low | 52 | 63 | 35 / 44 | 19 | 13 s / 25 s | USD 0.005 |
| DeepSeek, reasoning high | 55 | 61 | 36 / 43 | 19 | 25 s / 61 s | USD 0.011 |
| Code, on DeepSeek low's topics | 50 | 63 | 30 / 38 | | none | none |
| **Code, taking turns between topics, on DeepSeek low's topics** | **56** | **63** | 31 / 41 | | none | none |

- **Reasoning helps with reading the question.** All three reach the 18 of 20 in the gate, with no wrong stop on the 24 and every name right. All three also find the Shortfall topic that Gemma missed without reasoning. On the ten extra questions they stopped 8 (Gemma), 9 and 9 (DeepSeek).
- **Reasoning helps a little with choosing lines.** For Lahunipara, most of the main figures now reach the writer (4 to 5 of 5, against 2). Untied funds stays weak: 0, 0 and 1.3 of 5 in the first 8.
- **The models still do not clearly beat code, and code's order had a simple flaw.** With several topics, code listed every line of the first topic before the second. So "Where is money planned but not spent?" scored 0 in the first 8 even with the right topic. If code takes turns between topics instead, it goes from 50 to 56, with no question getting worse. That is level with or above every model by the brief's rule, at no time or cost.
- **By what is visible on the line, DeepSeek is ahead of code** in the first 8 (35 or 36 against 31).
- **The runs agree less:** 80 to 84% of the first 8 lines, against 97% for Gemma without reasoning. The same question can get a different answer.
- **Nobody opened drinking water for Laxmipur,** in any run of any model.
- DeepSeek at high reasoning once used all 16,000 tokens thinking and gave no answer; the retry worked.

**Read with care:** I found the "taking turns" change after seeing the results, on these same questions. It changes only one question's score. It is measured, but not yet in the code, and should be confirmed on new questions.

**Cost of the second test:** USD 0.81. Both tests together: USD 0.86. USD 2.24 is left on the account.

## How far to trust this

- Twelve questions is a small test. One question moves the total by up to 7.
- **The keys lean towards facts:** 60 of the 64 scored must-haves are facts and 4 are patterns. Code lists facts first, so the keys suit it. When the question is "is it an exception to anything?", choosing eight exceptions is not a foolish answer.
- **The brief's rule is generous.** A fact counts if it sits in the detail attached to a chosen line. Counting only what is visible on the line, all scores drop: code with perfect topics 35 and 44, code on Gemma's topics 30 and 37, Gemma 30 and 35. By this count too, Gemma does not beat code.
- The untied-funds score of 0 is a little harsh. Gemma chose the pattern "Spending by theme, in untied grants: in most GPs Theme 6 is largest", while the key asks for the same thing in sanctioned money.
- There are no patterns about shortfalls in this test. The mining came before its fixes, and WP-D20 removed every spent-against-plan finding.

## Results per question

Must-haves found: first 8 / all 25. The first six are the tuning questions; the last six were looked at once, at the end. Scores of arm C are the average of 3 runs.

| Question | Scored | Code, perfect topics | Code, Gemma's topics | Gemma (arm C) |
|---|---|---|---|---|
| Is Laxmipur behind on anything? | 5 | 5 / 5 | 5 / 5 | 5 / 5 |
| What should I know about Kalimela? | 6 | 5 / 6 | 5 / 6 | 5 / 6 |
| Where is money planned but not spent? | 7 | 6 / 7 | 0 / 0 | 7 / 7 |
| How is Khordha district doing overall? | 6 | 6 / 6 | 6 / 6 | 6 / 6 |
| Is Lahunipara block an exception to anything? | 5 | 2 / 5 | 2 / 5 | 1 / 2 |
| How are untied funds being used? | 5 | 5 / 5 | 4 / 5 | 0 / 5 |
| Is drinking water getting its share of the money? | 4 | 4 / 4 | 4 / 4 | 3 / 3 |
| What stands out in Boipariguda? | 5 | 5 / 5 | 5 / 5 | 5 / 5 |
| How is Biswamathpur performing on spending? | 5 | 5 / 5 | 5 / 5 | 5 / 5 |
| Compare Khordha and Cuttack districts | 5 | 5 / 5 | 5 / 5 | 5 / 5 |
| Compare Kalimela and Bheden | 6 | 5 / 6 | 5 / 6 | 5 / 6 |
| What does the analysis say about photo evidence? | 5 | 4 / 5 | 4 / 5 | 4.3 / 5 |

**Other measures**

| Measure | Result |
|---|---|
| Three runs agree on the first 8 | 97% of lines (arm C), 99% (arm B). The model is steady, so its misses are not chance |
| Patterns chosen, average | 1.8 of the first 8, 13 of the 25. It does not skip patterns, so no minimum is needed. But it is uneven: 7 or 8 on two questions, none on seven |
| Names | right on all 12 and all 24 |
| Topics | the same as the key on 7 of 12. The other five: Laxmipur (General instead of Spending and Shortfall), planned but not spent (above), untied funds and drinking water (Spending only), Biswamathpur (Shortfall missing) |
| Wrong stops | none on the 12 or the 24 |
| Opening a part | 2 parts on most questions. Laxmipur's key part, drinking water, was on the menu in all 3 runs and **never opened**; it chose "approved, not started" and "No sanction record" |
| Repairs, retries, fallbacks | none. Every reply of Call 2 was valid as it came (gate 6 met) |
| Hand-over to the writer | 3,000 to 14,500 tokens; the largest is Khordha against Cuttack. The limit is 16,000 |

| Call | Tokens in | Tokens out | Middle time | Cost |
|---|---|---|---|---|
| 1 Names and topics | 250 | 17 | 1.3 s | USD 0.00004 |
| 2 Pick 25 | 2,900 | 100 | 3.1 s | USD 0.00033 |
| 3 Open a part | 180 | 9 | 1.1 s | USD 0.00003 |

## The two prompt changes (arm C)

I read "at most two rounds, one change at a time" as two changes in all.

1. **Call 1, the stop rule: kept.** "Use 0 only when none of the topics could help" became: "The records hold only what topics 1 to 12 name. If the question asks for some other fact, the answer is 0, even when it names a place or thing in the records. 13 is only for a question about how a place or thing is doing overall, or what was found about it." Stops went from 0 to 16 of 20. On ten further questions, written before the change was run, it stopped 8 of 10. The four it still let through: ration cards, applying for a house, land prices, the Chief Minister.
2. **Call 2, cover different sides: dropped.** One added sentence asked the first 8 to cover how much, how it compares, where it is concentrated and what is unusual. On the six tuning questions the first 8 rose from 24.0 to 25.3 of 34, but the 25 fell from 31.0 to 26.0, all of it on untied funds. I dropped it because the writer sees all 25. I set that rule after seeing the numbers.

The prompt files in the code are still the brief's. The two revised sets are in `prompts_round1` and `prompts_round2`, under `handoffs/WPD22_small_model_picker/` in `C:\dev\odisha-d22`, where all the code is.

## Three worked questions

### 1. What should I know about Kalimela? A good result

Topic: General. 75 lines on the list. Gemma chose 1, 2, 3, 4, 5, 6, 7, 9, which is almost list order:

- 1 Number of activities: 852 activities, 7% of the total, 2nd largest of 20 GPs. Work for SC households: 11% of them, against 1% across all GPs.
- 2 Planned cost: Rs 7.65 crore, 2nd largest of 20 GPs. Maintenance works: 26% of it, with 8% of the activities.
- 4 Shortfall: Rs 5.90 crore below plan; 23% of the plan is spent, 5th lowest of 20 GPs (33% across all GPs). Drinking water: 53% of it, with 19% of the activities.
- 6 Stage of work: most are approved, not started (77%). Completed: 13, the highest of 20 GPs; that is 13 of the 17 in all GPs together.
- 7 Missing records: 684 of 852 activities (80%) have no sanction record; they hold 94% of the shortfall.

Missed in the first 8: the pattern that the water theme is on top here, where most places have infrastructure. It is in the 25.

### 2. Is Lahunipara block an exception to anything? Worse than code

39 lines: 15 facts, 24 patterns. Gemma chose 16 to 23, the first eight patterns in order, then all the other patterns and one fact. Four of its eight:

- 16 Number of activities by type of work: in most blocks maintenance works and new works are the top two; in Lahunipara block, new works and Work type not recorded instead.
- 17 Number of activities by theme: in most blocks Theme 6 is largest; in Lahunipara block, Theme 8 - Village with Good Governance instead.
- 20 Planned tied grants by sector, within approved, not started: in most GPs Sanitation is largest; in Lahunipara block, Drinking water instead.
- 23 Expected beneficiaries by theme, within activities with no cost: in most blocks Theme 6 is largest; in Lahunipara block, Theme not mapped instead.

The writer never receives these three facts, which code's order does give:

- 2 Planned cost: Rs 1.66 crore, **the smallest of 16 blocks**.
- 4 Shortfall: 45% of the plan is spent, 7th highest of 16 blocks. So spending is not unusual.
- 12 Works with a photo: 53 of 92 ongoing works (58%), 3rd lowest of 16 blocks.

### 3. Where is money planned but not spent? Better than code

Topics chosen: Planned cost and Spending; Shortfall was missed. So 38 lines about those two came first, and code's first 8 held nothing on the shortfall. Gemma chose 39, 42, 5, 41, 18, 1, 40, 70, which begins with:

- 39 Shortfall: Rs 51.96 crore below plan; 33% of the plan is spent. Maintenance works: 29% of it, with 10% of the activities.
- 42 Missing records: 10,603 of 12,704 activities (83%) have no sanction record; they hold 90% of the shortfall.
- 5 Planned cost, by stage: approved, not started 54%, ongoing 38% and abandoned 8% hold the most.

Most of its seven must-haves are in the detail attached to line 39. With the right topic, they would have been visible lines of their own.

## Is every key fact on the list?

Of the 68 must-haves: 44 are visible on a line, 20 only in attached detail, 1 needs a part to be opened, and 3 are nowhere. Gaps, left out of the scores:

1. Drinking water's share of each GP's plan (49% in Kalimela to 10% in Chikilli).
2. Share of the sanitation plan spent, for both Khordha and Cuttack.
3. Spending on works with no photo.
4. Part of one more item: Sanitation's share of tied grants, in the drinking water question.

## Differences from the brief's figures

106 of 111 sample figures come out the same.

- **Four are the share of sanctioned money spent.** The code counts only works that have a sanction record; the brief counts all spending. Laxmipur: 91%, 5th highest, against 93%, 3rd highest. Khordha: 82% both ways, but 4th lowest against 3rd lowest. Cuttack: 92% against 93%. The largest gap is Ganjam, 73% against 95%, because Chikilli spent Rs 1.39 crore with no sanction record. It is one setting (`rate_rows`). With the other choice three of the four match; Laxmipur's rank still differs.
- **One is rounding.** Itipur uploaded 3,596 of 8,267 photos, 43.498%, so 43% and not 44%.

## Gate

| | Result |
|---|---|
| 1 Live checks and tests as before | Met: 52 of 54 with the same two known reds, 341 tests, hashes unchanged |
| 2 Sample figures | Met: five differences, explained above |
| 3 Figures match the cleaned table | Met: 20,670 figures and 186,476 printed shares and rates worked out again with separate code, none wrong; 27,588 figures agree with WP-D21's file |
| 4 Not Odisha-only | Met, all four: made-up claims table, no sample words in code or prompts, changed data, a deployment with less |
| 5 Call 1 | Not met by Gemma without reasoning (16 of 20). **Met with reasoning on:** Gemma 18, DeepSeek 19, no wrong stops |
| 6 Call 2 replies valid | Met, with no repair needed |
| 7 Arms reported | Met |

**Changed data:** with two GPs removed, one sector renamed, a new sector and year added and Laxmipur's amounts tripled, 75 key facts moved and 14 no longer exist (for example everything on Lahunipara, whose only GP was removed). Nothing failed.

## Choices to check

**The brief's own defaults, built as written**

1. Rank against everyone on the same step, across the whole table.
2. A stand-out part holds at least 10% of the amount; 95% and 90% cut-offs for the skip rules.
3. No name in the question: one line per grouping for on-topic subjects; parts under 2% of the amount are left out of highest and lowest rates.
4. Two names: one line per subject shows both.
5. Pattern lines lose their counting tail.
6. With 25 lines or fewer, the model only orders the first 8.
7. A topic's main line is added to support if the model leaves it out.

**Choices I made where the brief was silent**

8. Share of sanctioned money spent: only works with both amounts (decision 3 above).
9. A stand-out part must also be 5 points above its share of the rows.
10. Parts that only restate the subject are skipped, such as "ongoing works hold most of the spending". The list is in the settings.
11. The shortfall line chooses its stand-out part first and the count line last, so that two lines do not tell the same part.
12. Two names: the line shows the part whose share differs most between them.
13. A grouping that is more than half "not recorded" gets no whole-table line.
14. Pattern lines that say nothing ("a different kind of pattern", unlabelled codes, a misspelt name) are dropped before the 60 are chosen.
15. With no name in the question, the "Prefer a line that says something particular about…" sentence is left out.
16. If one word fits two names, the settings' order decides, and the log notes that the live service would ask the user.
17. "Payments by month" is offered as a topic but brings no lines yet; it lives in another table.

## Problems met

- **Two lines are weak news.** Administrative approval is 100% everywhere, and "Planned tied grants: Rs 0" shows up for untied grants. Both use a place on the list.
- **Bugs found and fixed while checking:** comparing two stages of work crashed; on questions with no name, some pattern lines had an empty name.
- **Call log:** I ran three test processes at once and they garbled one entry in the shared log. No result was affected. Each process now writes its own file, and the spending limit counts all of them.
- The live search uses the same OpenRouter account: USD 2.24 is left.

## The subjects list to check

Drafted by code, then renamed and grouped by hand.

```yaml
    subjects:
      - {key: count, name: Number of activities, kind: count}
      - {key: planned, name: Planned cost, kind: amount, measures: [total_cost]}
      - {key: spending, name: Spending, kind: amount, measures: [total_expenditure], out_of: total_cost}
      - key: shortfall
        name: Shortfall
        kind: gap
        measures: [total_cost]
        to: total_expenditure
        noun: the shortfall
        direction: {below: below plan, above: above plan}
        rate_say: "{p} of the plan is spent"
        rate_name: share of plan spent
      - key: sanctioned
        name: Sanctioned money
        kind: link
        measures: [fund_sanctioned_total]
        to: total_expenditure
        out_of: total_cost
        rate_say: "{p} of it is spent"
        rate_name: share of sanctioned money spent
      - {key: stage, name: Stage of work, kind: stages, column: status_label}
      - {key: missing, name: Missing records, kind: blanks}
      - key: grants
        name: Grants and schemes
        kind: amount
        measures: [fund_tied_total, fund_untied_total]
        groupings: [tied_untied, sanctioned_scheme_name, fund_component_name]
      - key: approvals
        name: Approvals
        kind: yes_no
        measures: [is_admin_approved, has_technical_approval]
        rate_rows_word: activities with a sanction record
        rate_name: share approved
      - key: photos
        name: Photo evidence
        kind: yes_no
        measures: [has_progress_evidence, evidence_uploads]
        rate_where: {status_label: [WORK ONGOING]}
        rate_rows_word: ongoing works
        rate_name: share of ongoing works with a photo
      - key: people
        name: Training and beneficiaries
        kind: amount
        measures: [trainees_total, beneficiaries_expected]
```
