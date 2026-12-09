# WP-D20 report: does the new search keep more nuance?

**Ran:** 2026-12-09, in the mirror `C:\dev\odisha-d19`, by the coding agent. **Test only:** no service file changed, no store rebuilt, nothing committed or pushed.
**Brief:** `handoffs/WPD20_new_search_test.md`, revisions 1 to 5. This report has three parts: **Part 0**, revision 4 on today's model gpt-6.2-sol (operator, 2026-12-09); **Part 0b**, the same comparison with the writer set-up made equal on both arms; **Part 0c**, a reading of those answers; **Part 0d**, the new search with WP-D21's plain facts added; **Part 1**, revisions 4 and 5 on Haiku 5.5; **Part 2**, the earlier revision 3 report on Sonnet 5.5, unchanged.
**Spend:** Parts 0 to 0d USD 4.91 of the operator's USD 5 (gpt-6.2-sol, OpenAI key; the cap was raised from USD 4 for Part 0d). Revision 3 USD 5.96 (Sonnet 5.5, 119 calls). Revisions 4 and 5 USD 0.94 (Haiku 5.5, 234 calls): USD 0.30 for the prompt tuning (T7, budget USD 1) and USD 0.64 for the rerun (budget USD 4).

# Part 0. Revision 4 on today's model (gpt-6.2-sol)

**Asked by the operator (2026-12-09):** "use today's LLMs (sol) with the new approach". Agreed in chat: revision 4 exactly (code keeps 60 lines by the engine's score; the model picks 25; the writer writes from those 25 with the whole place sheet; calculator on TWO-01 to TWO-03), with gpt-6.2-sol as both picker and writer. Budget USD 4. The operator first chose the new arm only, then, told that no comparable sol run of today's arm existed, also ran today's arm on sol.

**Set-up:** gpt-6.2-sol on the OpenAI key, called exactly as the service calls it (chat completions, `max_completion_tokens`, no reasoning setting). Writer prompt: **the live prompt** (it was tuned on sol), not the Haiku prompt. Writer budget 9,000 (the service's). Same 60 lines per question as Part 1 (`r4_lines_by_q.pkl`), same round-1 prompt with 25. Pilot (L06, TWO-01, OPN-03) first: USD 0.19, projecting about USD 1.6 for the new arm.

## The answer in short

1. **Sol passes the number check on every answer, on both arms:** 24 of 24 kept on today's search and 24 of 24 on the new search (Haiku: 16 and 12; Sonnet: 2 and 2). Only 2 answers needed a second try, both on today's arm.
2. **The new search keeps much more nuance on sol too:** **167** of the named places' odd-one-out groups (466 facts) against **32** (66 facts) for today's search. The new search keeps more in 14 questions, today's in 2 (GEO-12 and GEO-26), and 8 are level (all at 0, or equal).
3. **Sol's picker made no id errors** (600 valid picks of 600) and left out far fewer headline lines: of revision 3's 10 broadest "does X instead" lines per question, **80 of 212** were not covered by a pick (Haiku 136, Sonnet 128). 45 of these 80 were cut by the overlap step before the picker saw them, so the picker itself passed over only 35.
4. **Sol writes short answers.** Middle values: 202 words and 22 figures on today's search, 255 words and 28 figures on the new search (Haiku and Sonnet: 480 to 635 words, 60 to 85 figures). Fewer figures means fewer chances to fail the number check. Its sentences are longer: about 19.5 words (Haiku about 16, Sonnet 13 to 14).
5. **The calculator was used:** once on each comparison question, 3 calls, 0 refused. Example, TWO-01: "Kalimela budgeted Rs 2.53 crore more for drinking water than Bheden" (Rs 3.74 crore minus Rs 1.21 crore, both from the place sheets).
6. **Cost:** USD 1.56 in all: new arm USD 1.25 (round 1 0.40, writer 0.85), today's arm USD 0.31. A new-arm answer costs about USD 0.05 (pick 0.017 + write 0.035); today's about USD 0.013.

## Measures

Counted exactly as in Parts 1 and 2. Columns: groups about the names; sol today's arm, groups (facts); sol new arm, groups (facts); Haiku A / B (Part 1); Sonnet A / B (Part 2); broadest "instead" lines the sol picker left out (in brackets: of those, cut before the picker).

| Id | Groups about the names | Sol A | Sol B | Haiku A / B | Sonnet A / B | Broad 'instead' left out |
|---|---|---|---|---|---|---|
| L01 | 141 | 0 (0) | 23 (43) | 0 / 13 | 0 / 5 | 7 of 10 (5) |
| L04 | 48 | 7 (12) | 7 (19) | 0 / 0 | 0 / 5 | 8 of 10 (7) |
| L06 | 93 | 0 (0) | 18 (56) | 0 / 11 | 0 / 15 | 4 of 10 (4) |
| T02 | 59 | 0 (0) | 0 (0) | 0 / 0 | 0 / 4 | 3 of 10 (0) |
| T04 | 20 | 0 (0) | 0 (0) | 0 / 0 | 0 / 0 | 6 of 10 (2) |
| T13 | 16 | 1 (1) | 3 (4) | 3 / 1 | 3 / 4 | 3 of 3 (0) |
| T14 | 38 | 0 (0) | 1 (1) | 1 / 3 | 0 / 5 | 6 of 10 (6) |
| GEO-06 | 23 | 0 (0) | 0 (0) | 0 / 0 | 0 / 1 | 6 of 9 (1) |
| GEO-07 | 61 | 0 (0) | 0 (0) | 0 / 0 | 0 / 4 | 2 of 10 (1) |
| GEO-12 | 76 | 8 (12) | 0 (0) | 0 / 0 | 0 / 8 | 2 of 10 (0) |
| GEO-18 | 48 | 0 (0) | 10 (10) | 0 / 2 | 0 / 6 | 2 of 10 (0) |
| GEO-19 | 25 | 0 (0) | 0 (0) | 0 / 3 | 0 / 0 | 3 of 10 (1) |
| GEO-20 | 69 | 0 (0) | 2 (33) | 0 / 0 | 0 / 2 | 3 of 10 (2) |
| GEO-22 | 62 | 0 (0) | 2 (31) | 0 / 0 | 0 / 9 | 4 of 10 (2) |
| GEO-24 | 76 | 4 (5) | 9 (21) | 9 / 21 | 11 / 21 | 2 of 10 (0) |
| GEO-26 | 69 | 6 (27) | 0 (0) | 0 / 0 | 0 / 14 | 3 of 10 (2) |
| GEO-29 | 67 | 0 (0) | 3 (3) | 0 / 0 | 0 / 2 | 4 of 10 (4) |
| GEO-30 | 40 | 5 (8) | 12 (24) | 2 / 7 | 3 / 15 | 7 of 10 (4) |
| GEO-32 | 43 | 0 (0) | 16 (30) | 0 / 7 | 0 / 7 | 5 of 10 (4) |
| OPN-01 | 2 | 0 (0) | 0 (0) | 0 / 0 | 0 / 0 | 0 of 0 (0) |
| OPN-03 | 3 | 0 (0) | 0 (0) | 1 / 0 | 1 / 0 | 0 of 0 (0) |
| TWO-01 | 155 | 0 (0) | 36 (82) | 0 / 27 | 0 / 49 | 0 of 10 (0) |
| TWO-02 | 121 | 0 (0) | 4 (33) | 6 / 23 | 6 / 31 | 0 of 10 (0) |
| TWO-03 | 115 | 1 (1) | 21 (76) | 1 / 14 | 1 / 21 | 0 of 10 (0) |
| **All 24** | 1,470 | **32** (66) | **167** (466) | 23 / 132 | 25 / 228 | 80 of 212 (45) |

- **Kept:** sol A 24, sol B 24 (Haiku 16 / 12; Sonnet 2 / 2). On Haiku and Sonnet the table counts the writer's last try where the answer was lost; on sol every answer is one the officer would see.
- **Round 1's picks by kind (sol):** "inside" 275, "differs ... instead" 196, other "differs" 95, "leads" 34. Sol picks the "instead" lines far more than the other two models (Haiku 119 of 530, Sonnet 148 of 480).
- **Records cited:** today's arm 117 finding ids; new arm 118 fact-line ids (of 600 handed: sol cites about 5 of the 25 lines per answer).
- **Slice check:** today's arm failed 14 of 14, new arm 62 of 86. Still too strict, as before.
- **Read with care:** sol's short answers carry fewer points of every kind, so the 167 against 32 compares two sol answers of similar length; it is not comparable with Haiku's and Sonnet's longer answers point for point.

## The three answer pairs (sol)

Answers as the officer would see them, tags removed.

#### L06, arm A, today's search (held judge picks): kept, 1 attempt(s)

This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block is represented in the sample by Kalimela Gram Panchayat alone. Its 852 planned activities carry a planned cost of Rs 7.65 crore, the second highest among the blocks in the sample, although 392 activities (46.0%) have no cost recorded. Spending on planned activities was Rs 1.76 crore, or 23.0% of planned cost, against a sample midpoint of 36.6%. Spending was below one-fifth of planned cost in each year from 2023-2024 through 2025-2026. 

Drinking water is the first area to review: it accounts for 48.8% of planned cost, with Rs 3.74 crore planned and Rs 60.98 lakh spent. Land improvement is another item to check, with Rs 73.95 lakh planned and no spending recorded. 

At the next review, reconcile the plan, approval and payment records. Activities with no scheme recorded account for Rs 5.57 crore (72.7%) of planned cost. Administrative approvals are on file for 168 activities (19.7%); a missing record does not establish that approval was absent. Only 33.3% of cashbook payments are linked to a planned activity, against a sample midpoint of 46.5%. Also verify the status of 55 works planned in 2022-2023 or earlier that are still marked ongoing, with 86.0% of their planned cost already spent.

(as of 2026-09-11)

#### L06, arm B, new search (25 lines picked from 60): kept, 1 attempt(s)

This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block in Malkangiri district is represented in the sample by Kalimela Gram Panchayat alone. It has 852 planned activities, of which 392 (46.0%) have no cost recorded. Its planned cost of Rs 7.65 crore is the second highest among the 16 sampled blocks. Recorded spending was Rs 1.76 crore, or 23.0% of planned cost, compared with the sample midpoint of 36.6%. Spending was 11.1% of plan in 2023-2024, 10.5% in 2024-2025, and 19.1% in 2025-2026.

Drinking water is the largest spending priority in the plan, with Rs 3.74 crore planned (48.8% of planned cost) and Rs 60.98 lakh spent. Kalimela also stands out in the sample for putting the Water Sufficient Village theme first in its untied-grant plans, while Self-sufficient Infrastructure in Village led in 14 of 16 sampled blocks. Land improvement is another area to check: Rs 73.95 lakh was planned, but no spending is recorded.

At the next review, check work status against photo evidence and reconcile cashbook payments with planned activities. Works marked ongoing accounted for more than half of both sanctioned amounts and geotagged photo uploads in all 6 fiscal years. That makes the 55 works planned in 2022-2023 or earlier that are still marked ongoing a useful starting point: recorded spending on them has reached 86.0% of planned cost. Separately, only 33.3% of cashbook payments are linked to a planned activity, against a sample midpoint of 46.5%. Administrative approvals are on file for 168 activities (19.7%); an absent record does not establish that approval was not granted.

(as of 2026-09-11)

#### TWO-01, arm A, today's search (held judge picks): kept, 1 attempt(s)

This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela and Bheden planned similar numbers of activities: 852 in Kalimela and 838 in Bheden. Kalimela had the higher recorded planned cost, at Rs 7.65 crore against Rs 7.22 crore in Bheden. Missing cost figures were more common in Bheden, where 466 activities (55.6%) had no cost attached, compared with 392 (46.0%) in Kalimela.

Kalimela recorded higher sanctions and spending: Rs 2.08 crore sanctioned and Rs 1.76 crore spent, compared with Rs 1.76 crore sanctioned and Rs 1.62 crore spent in Bheden. Both spent well below the sample’s middle value of 36.6% of planned cost: Kalimela spent 23.0% and Bheden 22.4%. Kalimela had the larger gap in rupee terms, at Rs 5.90 crore below plan, against Rs 5.60 crore in Bheden.

Among the six sampled Gram Panchayats recorded as having no panchayat bhawan, Kalimela and Bheden had the largest spending gaps and the highest recorded planned costs. At the next review, reconcile planned costs, sanctions and spending in both blocks, and start the check of missing cost entries with Bheden.

(as of 2026-09-11)

#### TWO-01, arm B, new search (25 lines picked from 60): kept, 1 attempt(s)

This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela and Bheden had similarly sized plans and spent similar shares of their planned costs, both below the sample median of 36.6%. Kalimela planned 852 activities costing Rs 7.65 crore and spent Rs 1.76 crore (23.0% of plan). Bheden planned 838 activities costing Rs 7.22 crore and spent Rs 1.62 crore (22.4%). Activity counts include entries with no cost attached: 46.0% in Kalimela and 55.6% in Bheden. Each block is represented by one Gram Panchayat in the sample.

The spending shortfall warrants a review of different years in each block. Kalimela recorded spending of only 11.1% of plan in 2023-2024 and 10.5% in 2024-2025. In Bheden, start with 2025-2026: Rs 3.26 crore was planned, but only 1.2% was recorded as spent.

Kalimela’s plan was more concentrated on water: Water Sufficient Village accounted for 52.1% of planned cost, while Bheden’s largest theme was village infrastructure at 32.6%. Kalimela budgeted Rs 2.53 crore more for drinking water than Bheden, yet recorded almost the same spending: Rs 60.98 lakh in Kalimela and Rs 61.10 lakh in Bheden. Bheden also stands out for putting roads and sanitation, rather than drinking water and sanitation, first in tied-grant plans for activities marked approved.

For the next review, prioritise Bheden’s abandoned-work records: it had 52 works marked abandoned with Rs 87.81 lakh planned, against Kalimela’s 22 with Rs 2.72 lakh planned. Bheden had no works marked completed; Kalimela had 13, out of 17 in the sample. In both blocks, verify the status of older works still marked ongoing: recorded spending on these works had reached 94.1% of planned cost in Bheden and 86.0% in Kalimela. Reconcile cashbook payments with planned activities in both blocks, starting with Bheden, where 25.7% of payments were linked to a planned activity, compared with 33.3% in Kalimela.

(as of 2026-09-11)

#### OPN-03, arm A, today's search (held judge picks): kept, 1 attempt(s)

Drinking water receives most of the money recorded under the Water Sufficient Village theme, but spending is well below plan in the 20-Gram-Panchayat sample. It accounts for 86.6% of the theme’s planned cost, 95.7% of sanctioned funds and 95.8% of recorded general-component spending (Rs 7.92 crore). Its share of planned tied grants is 99.6%, compared with 77.2% of planned untied grants.

The key distinction is between share and delivery against budget: drinking-water spending was 38.6% of plan, leaving a gap of Rs 10.69 crore. On the separate spending-against-sanction measure, it was 83.0% of the sanctioned amount, or Rs 1.31 crore below sanction.

At the next review, start by reconciling plans, sanctions and spending in Kalimela and Boipariguda, which recorded the largest gaps against plan: Rs 3.13 crore and Rs 1.26 crore, respectively. Keep the other Gram Panchayats in scope: together they were Rs 6.30 crore below plan.

(as of 2026-09-11)

#### OPN-03, arm B, new search (25 lines picked from 60): kept, 1 attempt(s)

Drinking water had the largest share of planned costs in the sampled Gram Panchayats: Rs 17.40 crore (22.5%), ahead of sanitation at Rs 13.28 crore (17.2%). The two were also the leading priorities for planned tied grants in 9 of 9 sampled districts and 6 of 6 fiscal years. That establishes drinking water’s place in the plans, but not whether it received a comparable share of actual spending or enough to meet local needs. 

In the separate funding breakdowns for drinking water, tied grants accounted for Rs 6.08 crore (78.6%) of planned costs by grant type, while the XV Finance Commission accounted for Rs 6.70 crore (86.6%) by scheme. New works accounted for Rs 11.51 crore (66.2%) of the overall drinking-water plan, compared with Rs 5.01 crore (28.8%) for maintenance. 

At the next review, reconcile payments and work status: Rs 6.57 crore (97.8%) of voucher-linked drinking-water spending was recorded against works marked ongoing. Bargarh is a priority for checking abandoned works: it accounted for more than half of the planned drinking-water amount on abandoned works in 3 of 4 work categories, although Malkangiri had the largest overall drinking-water plan at Rs 3.74 crore (21.5%), ahead of Bargarh at Rs 3.66 crore (21.0%).

(as of 2026-09-11)


## What went wrong or surprised

1. **The first calculator call failed.** gpt-6.2-sol refuses function tools on the chat-completions endpoint while reasoning is on (error 400: "use /v1/responses or set reasoning_effort to 'none'"). The calculator turns (TWO-01 to TWO-03 only) were moved to OpenAI's Responses endpoint, reasoning left at the model's default. TWO-01 was rerun; the failed try cost nothing. If the calculator goes live, the service would need the same change for those turns.
2. **A crash after round 1's pilot** (a missing field in my record) lost the saved picks, not the calls. The 3 replies were reused from the local call log rather than paid for again (`sol.logged`).
3. **Sol thinks very little at the service's setting:** a middle value of 70 reasoning tokens per writer call.
4. **Twin questions still differ:** GEO-20 and GEO-26 (same activities) score 2 and 0 on the new arm; GEO-12 and GEO-24 score 0 and 9. One run per question is noisy.

## Decisions for the operator

1. **Is sol's length right for the officer?** About 250 words with about 28 figures on the new search. Haiku and Sonnet wrote twice as much and failed the check far more often.
2. **The overlap step** (unchanged from Part 1): it still cuts 45 of the broadest "instead" lines before the picker. With sol as picker, it is now the larger cause of lost headline lines.
3. **The calculator:** sol uses it, sparingly and correctly. Keeping it means moving those turns to the Responses endpoint in the service.
4. **Next step:** the new search on sol is ready to be measured on more than one run per question, or tried in the page.

**Files.** Here (not committed): `handoffs/WPD20_new_search_test/scripts/sol.py` (the sol runner with the Responses-endpoint calculator path), updated `arm_b_r4.py`, `run_arm_r5.py`, `t6_r5.py` (all take `--model sol`), counts in `WPD20_sol_counts.json`. Local only: `llm_log_sol.jsonl`, `round1_r4_sol/`, `armb_records_sol.json`, `writer_trials/sol_*`, `t6_sol.json`.

---

# Part 0b. Search and ranking alone: the same models, the same writer set-up

**Asked by the operator (2026-12-09):** "compare the new search and ranking approach while keeping the LLM part constant".

**What is held constant on both arms:** gpt-6.2-sol everywhere (it is also the judge that made today's held picks: a vector search over the top 100, then the sol judge keeps 6 to 20); the live writer prompt; the 9,000-token writer budget; **the same number of records handed to the writer per question** (the judge's kept count, 367 in all); **the whole place sheet** of every named place; **the calculator** on TWO-01 to TWO-03.

**What differs, and only this:**
- **Today's search and ranking:** vector search, then the sol judge's picks, in the judge's order. All of them reach the writer: the service's limit of 8 was lifted for this run.
- **The new search and ranking:** the name index, then fact lines cleaned and scored by the engine's own score, 60 kept with the overlap rule, then sol's round-1 order. The writer gets the first n of round 1's 25, where n is the judge's count for that question. Each line carries its 5 broadest findings and rupee figures worked out by code; that detail is part of the new approach.
- The picking prompts differ (the judge's prompt against the round-1 prompt). Each belongs to its approach.

In Part 0, by contrast, today's arm handed at most 8 records and, on the two-place questions, only rows A1 to A7 of each sheet, with no calculator.

## Result

| | Today's search | New search |
|---|---|---|
| Answers kept | 24 of 24 | 23 of 24 (GEO-20 lost on the number check) |
| Odd-one-out groups (facts) about the named places | **68** (115) | **138** (438) |
| Questions where this arm keeps more | 4 (TWO-01, GEO-06, GEO-22, GEO-30) | 11 |
| Level | 9 (8 of them at 0 on both arms) | |
| Words per answer (middle) | 226 | 252 |
| Words per sentence (middle) | 18.8 | 20.4 |
| Figures per answer (middle) | 24 | 28 |
| Writer input tokens, 24 questions | 133,374 | 257,128 |
| USD (writer; new arm also round 1) | 0.41 | 0.67 + 0.40 |

- **The new search still keeps about twice as much** of the odd-one-out detail with everything else equal: 138 groups against 68.
- **About half of Part 0's gap came from the set-up, not the search.** Today's arm went from 32 to 68 groups once it handed the writer all of the judge's picks, the whole sheets and the calculator. TWO-01 shows it most: 0 groups in Part 0, 26 here, more than the new arm's 18. Which of the three changes mattered most was not measured apart.
- **The new search costs more per answer:** its records carry findings and figures, so the writer's input is about twice as long, and round 1 is an extra call (about USD 0.017 a question).
- One run per question; the twin questions still differ (GEO-12 and GEO-24: 0 and 32 on the new arm).

| Id | Records handed (both arms) | Today: groups (facts) | New: groups (facts) | Part 0, today / new |
|---|---|---|---|---|
| L06 | 18 | 3 (3) | 26 (69) | 0 / 18 |
| OPN-03 | 12 | 0 (0) | 0 (0) | 0 / 0 |
| TWO-01 | 18 | 26 (61) | 18 (20) | 0 / 36 |
| L01 | 18 | 0 (0) | 3 (17) | 0 / 23 |
| L04 | 20 | 6 (10) | 11 (24) | 7 / 7 |
| T02 | 20 | 0 (0) | 0 (0) | 0 / 0 |
| T04 | 15 | 0 (0) | 0 (0) | 0 / 0 |
| T13 | 17 | 1 (1) | 2 (2) | 1 / 3 |
| T14 | 15 | 0 (0) | 2 (2) | 0 / 1 |
| GEO-06 | 16 | 4 (6) | 0 (0) | 0 / 0 |
| GEO-07 | 20 | 4 (6) | 4 (6) | 0 / 0 |
| GEO-12 | 20 | 0 (0) | 0 (0) | 8 / 0 |
| GEO-18 | 6 | 0 (0) | 0 (0) | 0 / 10 |
| GEO-19 | 8 | 0 (0) | 0 (0) | 0 / 0 |
| GEO-20 | 13 | 0 (0) | 2 (33), lost | 0 / 2 |
| GEO-22 | 12 | 7 (7) | 2 (31) | 0 / 2 |
| GEO-24 | 7 | 9 (11) | 32 (68) | 4 / 9 |
| GEO-26 | 19 | 0 (0) | 8 (39) | 6 / 0 |
| GEO-29 | 20 | 2 (2) | 4 (20) | 0 / 3 |
| GEO-30 | 19 | 3 (5) | 2 (3) | 5 / 12 |
| GEO-32 | 15 | 0 (0) | 0 (0) | 0 / 16 |
| OPN-01 | 9 | 0 (0) | 0 (0) | 0 / 0 |
| TWO-02 | 11 | 0 (0) | 4 (33) | 0 / 4 |
| TWO-03 | 19 | 3 (3) | 18 (71) | 1 / 21 |
| **All 24** | 367 | **68** (115) | **138** (438) | 32 / 167 |

**Spend:** USD 1.09 for this comparison; USD 2.64 of the operator's USD 4 for Parts 0 and 0b together. Runs: `writer_trials/m_A_*`, `m_B_*`; measures `t6_matched.json` (local only). New switches in `run_arm_r5.py`: `--cap`, `--full-sheet`, `--match-held`; in `t6_r5.py`: `--match-held`.

---

# Part 0c. Which answers are better? A reading of the 24 matched pairs (sol)

**Asked by the operator (2026-12-09):** "compare both runs on sol and tell me which one is better". Read by the coding agent, pair by pair, from Part 0b (same models, same records count, same sheets and calculator). One reader, one run per question: a judgement, not a measurement.

**Verdict: today's search gave the better answer on 10 questions, the new search on 6, and 8 were about equal.**

| Better answer | Questions |
|---|---|
| Today's search (10) | OPN-03, OPN-01, GEO-18, GEO-30, T14, GEO-22, GEO-20 (the new one was lost), GEO-06, GEO-19, GEO-32 (the last three only slightly) |
| New search (6) | GEO-24, L06, T13, GEO-12, GEO-07 and GEO-26 (the last two only slightly) |
| About equal (8) | L01, L04, T02, T04, GEO-29, TWO-01, TWO-02, TWO-03 |

**Why today's search wins more often.** Most questions ask about spending or progress, and today's picks include stored breakdowns that say where the gap between plan and spending sits. Examples:
- GEO-30 (Koraput): "Boipariguda accounted for 74.7% of the district's gap against plan", and "2023-2024 accounted for 69.2% of the gap".
- GEO-22 (Attabira): "activities with no sanctioning authority on file account for Rs 1.17 crore of that gap (91.8%)".
- T14 (Ganjam): Khallikote shows "Rs 0 in sanctions but Rs 1.30 crore in payments linked to planned activities".
- OPN-03 (drinking water): today's answer says spending was 38.6% of plan, Rs 10.69 crore below. The new answer talks about shares of the plan and population bands, and never says whether the money was spent: it does not answer the question. The same thing happened in revision 3.

**Why the new search wins where it does.** Its strength is how a place differs from the rest. Examples:
- GEO-24 ("Is Lahunipara block an exception to anything?"): "'Unknown' takes the place of Maintenance among the leading work types … in 14 of 16 blocks". Today's answer says the same in codes ("Codes 101 and 105 are not the leading pair").
- L06 (Kalimela): the two headlines, "Water Sufficient Village also led Kalimela's untied-grant plans, whereas Self-sufficient Infrastructure in Village led in 14 of the 16 sampled blocks", and the unknown work type ahead of maintenance. Today's answer has neither.
- T13 (untied grants): a real overview (untied grants are 58.7% of planned cost; which themes, work types and sanctioning authorities lead). Today's answer is mostly about missing sanction records.

**Weak spots of the new search:**
- it misses the breakdowns of the gap (above);
- some odd-one-out sentences add little, e.g. "upgrades are among the two largest categories by planned cost" of abandoned works (TWO-02);
- some are hard to read, e.g. GEO-30: "Code 103 ranked ahead of maintenance works in planned cost, but maintenance works and Code 101 ranked in the top two for sanctioned amounts …";
- one answer lost (GEO-20).

**Why the new search has none of the gap breakdowns (checked in the code and data):**
1. **It never reads the breakdown store.** Fact lines are built only from the mined patterns (the full list of 116,662). The breakdowns (ids d1-, d3-, d4-) are a separate store of code-computed splits, such as "the gap below plan, split by focus area". The brief (T3b) scoped fact lines to mined findings.
2. **T1 removed every mined pattern about the gap.** Step 1 dropped all 20,634 findings on `overspend_vs_plan` and `overspend_vs_sanction` because of the negative-number fault, so even the mined version of this story is gone.
3. **The rupee figures that code adds** use planned cost or spending (`MONEY_ORDER`), never the gap.
4. **The place sheet** gives only the total gap (row A7: "Spending is Rs 5.90 crore below plan"), not where it sits.

**Are they the key missing piece? Mostly yes.** Of the 107 records today's answers cited, 92 are breakdowns, and 53 of those split the gap (45 below plan, 8 below sanction). On the 10 questions where today's answer was better, 36 of its 55 cited records (65%) are gap breakdowns. On the 6 where the new answer was better, today's answer drew on only 6 of 30 (20%). Other breakdowns (shares of planned cost, untied grants, counts) are missing too, but the new search's code-added figures partly cover those (e.g. "Drinking water 48.8% of planned cost").

**What this suggests:** the two searches find different things. Today's search finds where the money gap sits (breakdowns); the new search finds how a place differs (mined patterns). The best answer is likely the new search plus the stored breakdowns for the named names. That is decision 3 of revision 3, still open.

---

# Part 0d. The new search with plain facts (sol)

**Asked by the operator (2026-12-09):** "re-run the new run with relevant plain facts in addition to the 60 insights passed to the LLM". Budget raised by the operator to USD 5. **Spent: USD 4.91 in all** (this part: USD 2.26, picker 0.93 and writer 1.33).

**What changed from Part 0b's new arm, and nothing else:** the plain facts from WP-D21 (`C:\dev\odisha-d21\local_only\view1_plain_facts_d21.json`, 22,520 facts) for each name the question asks about were added:
- to round 1, as background after the 60 lines (sol picked again; 0 invalid ids);
- to the writer, as extra place-fact lines beside the place sheets (ids `p-pf-…`, so the number check and the place-facts paragraph treat them as sheet lines). Sector, scheme and fund questions, which have no place sheet, now get their plain facts too.

Same as Part 0b otherwise: sol everywhere, the live writer prompt, the same number of records per question as the judge kept, whole place sheets, the calculator. Today's side is Part 0b's run, not rerun.

**How the plain facts were turned into lines** (`plainfacts.py`, test only): WP-D21 stores figures, not sentences, so code writes one sentence per fact, about 120 to 140 per name (9,000 to 12,000 tokens; 15,000 to 20,000 for two names). For a place, the sheet of its highest same-rows twin is used (Kalimela GP → Malkangiri district), so shares and ranks compare it with something. Example: "Malkangiri district, spending against plan by focus area: in all Rs 5.90 crore below plan; adds most below: Drinking water Rs 3.13 crore (52.6% of the amount below); …".

## Result

| | Today's search (0b) | New search (0b) | New search + plain facts |
|---|---|---|---|
| Answers kept | 24 | 23 | **24** |
| Odd-one-out groups (facts) | 68 (115) | 138 (438) | 92 (273) |
| Fact lines cited | – | 104 | 65 |
| Words / figures per answer (middle) | 226 / 24 | 252 / 28 | 262 / 27 |
| USD per answer | about 0.047 (judge estimated) | 0.045 | 0.094 |

**My reading of the 24 pairs against today's (one reader, one run):** the new search with plain facts is better on 10 questions, today's on 2, and 12 are about equal (Part 0c had today's better on 10 and the new one on 6).
- **It now has the gap splits** that made today's answers better: "Of the Rs 10.69 crore gap against plan, Rs 9.35 crore was on activities with no sanction record" (OPN-03); "2023-2024 … accounts for 79.7% of the gap" (GEO-07); "Rangeilunda accounted for Rs 9.11 crore (51.0%) of Ganjam's gap" (T14).
- **It keeps the differences:** the Lahunipara and Kalimela exceptions are still there, and OPN-01 and T13 are now full answers.
- **New search better (10):** OPN-01, GEO-24, L06, T13, GEO-12, GEO-07, GEO-20, GEO-18, L04, GEO-29 (the last four only slightly).
- **Today's better (2): T04 and GEO-26, both because of a fault of mine (below).**
- **About equal (12):** OPN-03, GEO-30, T14, GEO-22, GEO-06, GEO-19, GEO-32, L01, T02, TWO-01, TWO-02, TWO-03.
- The odd-one-out count fell (138 to 92) because the writer cited plain facts in place of some fact lines. Here it no longer tracks answer quality.

## A fault of mine in this run

The plain-fact "size" line said, for Barpali block, "It covers 2 of 4 GPs" and dropped what the 4 counts: the GPs in Bargarh district's sample. Two answers then said something false: "covering 2 of its 4 Gram Panchayats" (T04) and "The sample covers only 1 of Sheragada block's 4 GPs … so it does not show how the other GPs are doing" (GEO-26). The number check could not catch it, because the figures are in the cited line. **Fixed in `plainfacts.py`** (now "2 of the 4 GPs in Bargarh district's sample"); the two answers were not rerun (USD 0.09 was left under the cap).

## Other things seen

- **Cost:** about twice today's per answer (USD 0.094 against about 0.047), almost all from sending 120 to 140 plain facts per name to both the picker and the writer. Sending them to the writer only, or only the fact types the answers used (gaps, blanks, size, shares, over time), would cut this.
- **Two writer calls failed in the pilot** on a threading fault inside the OpenAI library (nothing billed); fixed by loading it once before the threads start, and rerun.
- **A budget guard** was added: no call is made once less than USD 0.16 of the cap is left.
- **One odd sentence:** T14 says "In the records for areas near a bus stop, maintenance led…": a fact line's slice (remoteness = near) written as it is stored.

**Files (local only):** `round1_r4_sol_pf/`, `armb_records_sol_pf.json`, `writer_trials/pf_B_*`, `t6_plainfacts.json`. **Here:** `scripts/plainfacts.py` and the updated runners.

---

# Part 1. Revisions 4 and 5: Haiku 5.5 as picker and writer, 60 lines by the engine's score

## The answer in short

1. **Haiku with a tuned prompt passes the number check far more often than Sonnet did.** Today's search (arm A) kept 16 of 24 answers (Sonnet: 2 of 24). The new search (arm B) kept 12 of 24 (Sonnet: 2 of 24).
2. **The new search still keeps much more nuance.** Arm B's answers carry 132 of the named places' "odd one out" points (place, what it does instead, split). Arm A's carry 23. Arm B keeps more in 11 questions, arm A in 2 (OPN-03 and T13), and 11 are level (all 11 at 0 on both arms). On Sonnet in revision 3 the figures were 228 against 25.
3. **But the new arm fell from 228 to 132.** Three likely causes, not measured apart:
   - the counting rule misses Haiku's way of writing: it says "this GP" or "it" where Sonnet named the place (example below);
   - Haiku's picker failed on 3 of the 24 questions and sent the writer almost nothing (below);
   - the overlap step cut some headline lines before the picker saw them (below).
4. **The tuned prompt did not hold up as well on new questions.** It kept 10 of 10 on the tuning questions and 7 of 14 on the 14 hold-out questions. On the full arm A rerun it kept 16 of 24. One run per question is noisy.
5. **The calculator was never used.** In all 6 comparison runs (3 questions, 2 budgets) the writer was offered it and made no call.
6. **Haiku is cheap here.** The whole rerun, both arms, cost USD 0.64. A round-1 pick cost about USD 0.002, a writer answer about USD 0.006 to 0.016.

## T7: tuning the writer prompt for Haiku

**What was done:** the live prompt was copied, never edited, into `wpd20/writer_prompts/haiku_v1.txt`. Arm A's held picks ran with `--sheets`, Haiku 5.5, effort "medium". Rounds ran on the 10 tuning questions; the other 14 were kept back.

| Round | Prompt | Kept (of 10) | What the failures were | What changed next |
|---|---|---|---|---|
| 0 | live prompt (`haiku_v1`) | 4 | several ids in one bracket ("[p-gp-117835-A3, d1-29225]"); figures tagged to the next sheet line (852 is in line A1, cited to A2); years and year spans with no tag, mostly in a closing suggestion; made-up spans ("2023-2026") | the brief's five rules, plus one id per bracket |
| 1 | `haiku_v2` | 6 | a total repeated from another line ("1,768 of the 2,723 activities" cited only to A2); made-up ids (a p- prefix on a finding id); years in the closing suggestion | a worked example for totals; "copy ids character for character"; a closing suggestion in words only |
| 2 | `haiku_v3` | 6 | numbered lists ("1.", "2." read as figures); untagged bullets; the same total problem | "-" bullets only; a wrong/right id example; a last read-through step |
| 3 | `haiku_v4` (final) | **10** | none on the final try | stopped: at least 9 of 10 |
| Hold-out | `haiku_v4` | **7 of 14** | almost all one kind: a bullet copied from a sheet line with its tag left off, e.g. "- 66 works planned in 2022-2023 or earlier are still marked ongoing." (69 of 71 unsupported figures were untagged) | none (the hold-out is not tuned on) |

- Effort "high" was not tried: "medium" did not stall (it reached 10 of 10).
- Rounds 1 and 2 both kept 6, but different questions failed each time, so the noise between runs is about as large as one prompt change.

| Middle values | Words | Words per sentence | Figures per answer |
|---|---|---|---|
| Revision 3, arm A (Sonnet, live prompt) | 483 | 13.4 | 67 |
| Revision 3, arm B (Sonnet, live prompt) | 557 | 14.3 | 83.5 |
| T7 round 0 (Haiku, live prompt, 10 questions) | 469 | 16.2 | 64 |
| T7 final, tuning 10 | 497.5 | 16.4 | 58 |
| T7 final, hold-out 14 | 490.5 | 16.1 | 60 |
| Rerun arm A (Haiku, `haiku_v4`) | 480 | 15.9 | 62 |
| Rerun arm B (Haiku, `haiku_v4`, double budget) | 634.5 | 16.9 | 78 |

Haiku writes slightly longer sentences than Sonnet (about 16 words against 13 to 14).

**The final prompt in full** (`haiku_v4.txt`; on a turn with place facts the service adds its place-facts paragraph before the last line, as for the live prompt):

```
Turn the analytical findings below into clear, concise prose for a senior government official.

Do not rewrite each finding separately. Identify overlapping or repeated findings, consolidate them into a small number of underlying patterns, and explain those patterns as a coherent narrative. It is very important that you do not make causal claims - none of our data can be used to determine causality. Do not fabricate or overstate data.

Preserve important numbers and exceptions where useful. Ignore ranking metadata such as "not in the ranked shortlist." Avoid database-style language and do not infer causes that are not supported by the findings.

After every figure and every claim, tag the finding it comes from with its id in square brackets, exactly as given, e.g. [1-00235]. A sentence drawing on two findings carries both tags.

How to tag (the answer is checked by code, figure by figure):
- Put one id in each pair of square brackets. Two ids are written [a] [b], never [a, b] or [a; b]. Never write an id in round brackets or in the text itself. Copy each id character for character from the record. Never make up an id or join two ids together: a finding id such as d1-15114 never gets a p- prefix. Wrong: [p-district-313-d1-14747]. Right: [d1-14747].
- Every sentence and every bullet that contains a figure ends with the tag of the record that states that figure. A bullet counts as a sentence. Years, year spans, ranks and counts are figures too.
- Cite the record that states the figure, not a neighbouring one. Before you tag, check that each figure in the sentence appears, written the same way, in a record you cite. If a sentence uses figures from two records, cite both. If you repeat a figure from an earlier sentence, such as the total number of activities, cite its record again. For example, if [p-block-1-A1] says the block has 2,723 activities and [p-block-1-A2] says 1,768 have no cost, write "1,768 of the 2,723 activities have no cost [p-block-1-A1] [p-block-1-A2]."
- Write years, year spans, ranks ("4th lowest") and counts exactly as the record writes them. Never join years into a new span such as "2023-2026".
- No figures or years in headings. A sentence with no tag must contain no figure and no year.
- Use "-" bullets for lists. Do not number lists, points or headings: a list number is read as a figure.
- If you end with a suggestion for the officer, write it in words only, with no figures and no years: "the most recent years", "the older works still marked ongoing".
- Last step: before you return the answer, read it once more, sentence by sentence and bullet by bullet. Every figure must appear in a record tagged in that same sentence or bullet. Add the missing tag, or take the figure out.

Example of a tagged list:
Two focus areas show no spending:
- Land improvement, with 57 activities and Rs 73.95 lakh planned [p-block-3843-C-land-improvement].
- Poverty alleviation, with 114 activities and Rs 37.09 lakh planned [p-block-3843-C-poverty-alleviation].

Use figures exactly as they appear in the findings. Do not compute new numbers — no percentages, sums, or differences that are not stated in a finding.

Return only the finished prose.
```

**The change against the live prompt** (lines added; nothing removed or reworded):

```diff
@@ -6,6 +6,21 @@
 
 After every figure and every claim, tag the finding it comes from with its id in square brackets, exactly as given, e.g. [1-00235]. A sentence drawing on two findings carries both tags.
 
+How to tag (the answer is checked by code, figure by figure):
+- Put one id in each pair of square brackets. Two ids are written [a] [b], never [a, b] or [a; b]. Never write an id in round brackets or in the text itself. Copy each id character for character from the record. Never make up an id or join two ids together: a finding id such as d1-15114 never gets a p- prefix. Wrong: [p-district-313-d1-14747]. Right: [d1-14747].
+- Every sentence and every bullet that contains a figure ends with the tag of the record that states that figure. A bullet counts as a sentence. Years, year spans, ranks and counts are figures too.
+- Cite the record that states the figure, not a neighbouring one. Before you tag, check that each figure in the sentence appears, written the same way, in a record you cite. If a sentence uses figures from two records, cite both. If you repeat a figure from an earlier sentence, such as the total number of activities, cite its record again. For example, if [p-block-1-A1] says the block has 2,723 activities and [p-block-1-A2] says 1,768 have no cost, write "1,768 of the 2,723 activities have no cost [p-block-1-A1] [p-block-1-A2]."
+- Write years, year spans, ranks ("4th lowest") and counts exactly as the record writes them. Never join years into a new span such as "2023-2026".
+- No figures or years in headings. A sentence with no tag must contain no figure and no year.
+- Use "-" bullets for lists. Do not number lists, points or headings: a list number is read as a figure.
+- If you end with a suggestion for the officer, write it in words only, with no figures and no years: "the most recent years", "the older works still marked ongoing".
+- Last step: before you return the answer, read it once more, sentence by sentence and bullet by bullet. Every figure must appear in a record tagged in that same sentence or bullet. Add the missing tag, or take the figure out.
+
+Example of a tagged list:
+Two focus areas show no spending:
+- Land improvement, with 57 activities and Rs 73.95 lakh planned [p-block-3843-C-land-improvement].
+- Poverty alleviation, with 114 activities and Rs 37.09 lakh planned [p-block-3843-C-poverty-alleviation].
+
 Use figures exactly as they appear in the findings. Do not compute new numbers — no percentages, sums, or differences that are not stated in a finding.
 
 Return only the finished prose.
```

## Revision 4: how the 60 lines were chosen (code only)

| Step | Lines, 24 questions |
|---|---|
| T4 lines (revision 3) | 4,363 |
| After merging copies (same fact at GP, block and district twins, or across compared groups) | 2,696 (PM: 2,637) |
| Dropped: "differs" lines saying only "no clear leader" | 384 |
| Dropped: the named place has fewer than 30 activities in the line's broadest slice | 108 |
| After step 1 | **2,204** (PM: 2,158; Kalimela 114, PM 118) |
| Chosen (60 per question, or all when fewer) | 1,370 |

- **Score:** each finding's conciseness was recomputed on the cleaned finding (n of m and the odd ones out left after T1), using the engine's own `compute_conciseness` and VIEW1 settings, times the impact stored in the full list. A line's score is its best finding's.
- **Choice:** cross lines first on the two-name questions (39, 30 and 50 of them); money lines first on GEO-06 (28); then the greedy rule of `rank_metainsights` with `compute_pairwise_overlap`. On many questions the last lines were taken with a margin at or below zero (their overlap with lines already taken was as large as their own score). The brief says stop at 60, so they were still taken. `rank_metainsights` itself would have stopped there.
- **The overlap step costs headline lines.** Of the 10 broadest "does X instead" lines per question (after merging), **161 of 210** made the 60. By score alone (no overlap) it would have been **202 of 210**, as the PM found (201). Worst: L04 3 of 10, T14 4 of 10, L01, L06, GEO-30 and GEO-32 6 of 10.
  - Example: Kalimela's type-of-work line ("in most places the top two are Maintenance and New/Fresh; in Kalimela, New/Fresh and Unknown instead", 13 measures, all work) is one of the PM's three broadest Kalimela lines. It did not reach the 60 at any of its three levels (GP, block, district). The output-type line, which it overlaps, did.
- **Sheets:** the whole sheet of every named place, 58 to 70 lines for one place and 123 to 129 for two. OPN-01, OPN-03 and T13 have no sheet (Part E is not built). Tokens per question: lines about 3,400 to 5,200, sheets about 2,100 to 4,700.

## Revision 5: round 1 on Haiku

Same prompt as revision 3, with 25 in place of 20 (in full in Part 2 below).

- **Haiku's picker failed on 3 of 24 questions.** The brief says drop invalid ids and do not top up, so these went to the writer as they came:
  - **GEO-12:** it left "fl-" off every id ("10385" for fl-10385). All 25 dropped; the writer got no lines, only the sheet.
  - **T14 and GEO-32:** it picked mostly place-sheet ids ("p-district-313-E3"), which are not fact lines. 2 and 4 valid picks.
  - GEO-30: 1 sheet id among 25.
  - Sonnet in revision 3 made no such error (480 valid of 480).
- **Picks by kind** (530 valid picks; revision 3's Sonnet figures over 480 picks in brackets):
  - "inside" 274 (171);
  - "differs ... instead" 119 (148);
  - other "differs" 94 (86);
  - "leads" 43 (75).
  Haiku leans much more to "inside" lines (52% of picks; Sonnet 36%).
- **Broadest "does X instead" lines left out:** of revision 3's 10 broadest per question, **136 of 212** were not covered by any pick (Sonnet: 128 of 212). 45 of the 136 never reached the picker (cut by the overlap step); 28 are on the three questions where the picker failed (10 of these 28 also never reached the picker). On GEO-18 all 10 were left out again, as with Sonnet.

## The writers

| | Arm A (today) | Arm B, budget 9,000 | Arm B, budget 18,000 |
|---|---|---|---|
| Kept / lost | **16 / 8** | 11 / 13 | **12 / 12** |
| Calls that hit the budget | 1 | 14 (6 empty replies) | 0 |
| Prompt per writer call (average) | about 6,000 tokens | about 17,100 | about 17,200 |
| Records handed (middle) | 8 | 25 | 25 |
| Writer USD | 0.15 | 0.22 | 0.22 |

- Arm B hit the budget far more often than arm A at the service's 9,000 tokens. Haiku spent the whole budget thinking and wrote nothing on 6 tries. So, as the brief says, arm B was run again at double the budget, with the same round-1 picks. The tables use the double-budget run; the single-budget run gives 116 groups (267 facts) on the main measure.
- Every lost answer, on both arms, was lost on the same check as in revision 3 (`2_numerals_cited`).
- **The calculator:** offered on TWO-01 to TWO-03, in both arm B runs. **0 calls**, so 0 refused, and no comparison sentence rests on it. The writers compared by quoting each place's own figures side by side. Built and tested (`calc.py`): figures not in a record are refused, and the number check accepts a result only when its sentence cites it.

## Measures

Counted exactly as in revision 3 (same facts, same matching rule, same text: the kept answer, or the writer's last try when lost). Columns: facts / groups about the names; groups (facts) kept by arm A and by arm B (double budget); arm B groups at single budget; revision 3's Sonnet groups A / B; kept?; arm B's lines through step 1 and step 3; round 1's valid picks; broadest "instead" lines left out (in brackets: of those, not in the 60).

| Id | Facts / groups | A: groups (facts) | B: groups (facts) | B 9k | r3 A / B | A kept? | B kept? | Lines: T4 → step 1 → 60 | Round 1 valid picks | Broad 'instead' left out |
|---|---|---|---|---|---|---|---|---|---|---|
| L06 | 451 / 93 | 0 (0) | 11 (32) | 0 | 0 / 15 | lost | lost | 250 → 114 → 60 | 25 | 7 of 10 (4) |
| OPN-03 | 14 / 3 | 1 (1) | 0 (0) | 0 | 1 / 0 | yes | lost | 184 → 73 → 60 | 25 | 0 of 0 (0) |
| TWO-01 | 624 / 155 | 0 (0) | 27 (57) | 15 | 0 / 49 | yes | yes | 387 → 179 → 60 | 25 | 6 of 10 (0) |
| L01 | 647 / 141 | 0 (0) | 13 (38) | 0 | 0 / 5 | lost | lost | 284 → 119 → 60 | 25 | 7 of 10 (5) |
| L04 | 219 / 48 | 0 (0) | 0 (0) | 4 | 0 / 5 | yes | yes | 153 → 105 → 60 | 25 | 9 of 10 (7) |
| T02 | 373 / 59 | 0 (0) | 0 (0) | 0 | 0 / 4 | yes | lost | 129 → 46 → 46 | 25 | 4 of 10 (0) |
| T04 | 52 / 20 | 0 (0) | 0 (0) | 1 | 0 / 0 | yes | lost | 102 → 69 → 60 | 25 | 6 of 10 (2) |
| T13 | 72 / 16 | 3 (4) | 1 (1) | 2 | 3 / 4 | lost | yes | 195 → 108 → 60 | 25 | 3 of 3 (0) |
| T14 | 170 / 38 | 1 (1) | 3 (3) | 1 | 0 / 5 | yes | lost | 214 → 138 → 60 | 2 (23 invalid) | 9 of 10 (6) |
| GEO-06 | 76 / 23 | 0 (0) | 0 (0) | 0 | 0 / 1 | lost | yes | 74 → 51 → 51 | 25 | 6 of 9 (1) |
| GEO-07 | 360 / 61 | 0 (0) | 0 (0) | 0 | 0 / 4 | lost | lost | 136 → 64 → 60 | 25 | 8 of 10 (1) |
| GEO-12 | 302 / 76 | 0 (0) | 0 (0) | 0 | 0 / 8 | yes | yes | 130 → 48 → 48 | 0 (25 invalid) | 10 of 10 (0) |
| GEO-18 | 249 / 48 | 0 (0) | 2 (2) | 0 | 0 / 6 | yes | yes | 112 → 47 → 47 | 25 | 10 of 10 (0) |
| GEO-19 | 95 / 25 | 0 (0) | 3 (4) | 1 | 0 / 0 | yes | yes | 74 → 50 → 50 | 25 | 6 of 10 (1) |
| GEO-20 | 340 / 69 | 0 (0) | 0 (0) | 0 | 0 / 2 | lost | yes | 172 → 85 → 60 | 25 | 7 of 10 (2) |
| GEO-22 | 295 / 62 | 0 (0) | 0 (0) | 0 | 0 / 9 | yes | lost | 142 → 65 → 60 | 25 | 5 of 10 (2) |
| GEO-24 | 302 / 76 | 9 (37) | 21 (57) | 30 | 11 / 21 | lost | lost | 130 → 48 → 48 | 25 | 0 of 10 (0) |
| GEO-26 | 340 / 69 | 0 (0) | 0 (0) | 0 | 0 / 14 | yes | yes | 172 → 85 → 60 | 25 | 3 of 10 (2) |
| GEO-29 | 323 / 67 | 0 (0) | 0 (0) | 0 | 0 / 2 | yes | lost | 192 → 105 → 60 | 25 | 6 of 10 (4) |
| GEO-30 | 285 / 40 | 2 (2) | 7 (18) | 18 | 3 / 15 | yes | lost | 125 → 77 → 60 | 24 (1 invalid) | 8 of 10 (4) |
| GEO-32 | 244 / 43 | 0 (0) | 7 (23) | 0 | 0 / 7 | lost | yes | 151 → 98 → 60 | 4 (21 invalid) | 9 of 10 (4) |
| OPN-01 | 7 / 2 | 0 (0) | 0 (0) | 0 | 0 / 0 | yes | yes | 239 → 109 → 60 | 25 | 0 of 0 (0) |
| TWO-02 | 668 / 121 | 6 (10) | 23 (87) | 41 | 6 / 31 | yes | lost | 271 → 111 → 60 | 25 | 4 of 10 (0) |
| TWO-03 | 542 / 115 | 1 (1) | 14 (49) | 3 | 1 / 21 | yes | yes | 345 → 210 → 60 | 25 | 3 of 10 (0) |
| **All 24** | 7,050 / 1,470 | **23** (56) | **132** (371) | 116 | 25 / 228 | 16 | 12 | 4,363 → 2,204 → 1,370 | 530 (70 invalid ids) | 136 of 212 (45) |

- **Records cited:** arm A 157 finding ids; arm B 189 fact-line ids.
- **Slice check** (a sentence citing a record whose slice is not all work names that slice): arm A failed 20 of 20, arm B 105 of 157. As in revision 3, the check as written would block most answers on either arm.
- **The counting rule misses Haiku's wording.** Example, GEO-26 (Sheragada), arm B, kept: "Maintenance is the largest type of work at Rs 5.50 crore (84.5%) of planned cost, reversing the pattern seen in most blocks." and "Its general-component works show Rs 67.09 lakh (43.8%) under abandoned status, against 6.3% across all GPs." Both are odd-one-out points, but neither sentence names Sheragada, so both count 0. GEO-20, GEO-22 and GEO-26 score 0 on arm B this way. Read the arm B totals as a floor.
- **One run per question is noisy.** GEO-12 and GEO-24 have the same inputs on arm A (twins): 0 and 9 groups.

## Cost

| | Calls | Input tokens | Output tokens | USD |
|---|---|---|---|---|
| T7, 4 rounds on 10 questions | 64 | 367,815 | 336,098 | 0.205 |
| T7, hold-out 14 | 27 | 162,369 | 155,539 | 0.094 |
| Round 1, 24 picks | 24 | 242,174 | 34,211 | 0.041 |
| Arm A writer, 24 | 43 | 256,863 | 253,722 | 0.153 |
| Arm B writer, 24, budget 9,000 | 39 | 666,768 | 306,042 | 0.220 |
| Arm B writer, 24, budget 18,000 | 37 | 637,941 | 319,096 | 0.223 |
| **Total** | **234** | | | **0.936** |

Haiku's output (thinking included) is about as long as its input, so output is about three quarters of the cost.

## The three answer pairs

Answers only, tags removed; arm A from the rerun, arm B from the double-budget run. "Lost" means the officer would see the plain sentences; the text is the writer's last try.

#### L06, arm A, today\'s search (held judge picks): lost on the number check, this is the writer's last try; attempts 2

Kalimela's data comes from one Gram Panchayat, so block and panchayat totals are the same. The main concern is spending. The block has 852 planned activities, the 5th most of 16 blocks, and a planned cost of Rs 7.65 crore, the 2nd highest of 16. Of the 852 activities, 46.0% have no cost attached. Only Rs 1.76 crore has been spent, 23.0% of the planned cost, the 4th lowest of 16 blocks, leaving Rs 5.90 crore below plan.

The shortfall is most visible in recent years. Spending reached 93.6% of plan in 2020-2021, 51.5% in 2021-2022 and 80.6% in 2022-2023. The ratios are much lower after that:

- 2023-2024 had 335 activities, 196 with no cost, and 11.1% of plan spent.
- 2024-2025 had 268 activities, 72 with no cost, and 10.5% of plan spent.
- 2025-2026 had 169 activities, 124 with no cost, and 19.1% of plan spent.

Spending is also uneven across focus areas. Drinking water is the largest by planned cost, with 166 activities, Rs 3.74 crore planned and Rs 60.98 lakh spent. Land improvement, with 57 activities and Rs 73.95 lakh planned, and the poverty alleviation programme, with 114 activities and Rs 37.09 lakh planned, have no spending at all. The public distribution system, with 5 activities and Rs 3.00 lakh planned, also shows nothing spent.

The Gram Panchayat breakdown of general-component spending gives Rs 2.07 crore in total, with Drinking water at 34.3% (Rs 70.85 lakh) and Sanitation at 20.0% (Rs 41.40 lakh). Public Works accounts for 100.0% of that spending. This total is higher than the block's Rs 1.76 crore spent, so the two sets of figures should be reconciled before either is relied on.

Works status raises a further question. 154 works are marked ongoing, the 5th most of 16 blocks. Of these, 55 works planned in 2022-2023 or earlier are still marked ongoing, and Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent,

#### L06, arm B, new search (25 lines picked from 60): lost on the number check, this is the writer's last try; attempts 2

**Kalimela block, Malkangiri district**

Kalimela is one of the larger blocks in the sample, but its main feature is how little of its planned work has reached spending. The block has one Gram Panchayat in the data.

**Scale and money**

- Kalimela has 852 planned activities, the 5th most of 16 blocks, and Rs 7.65 crore planned, the 2nd highest.
- Of the 852 activities, 392 (46.0%) have no cost attached.
- It has spent Rs 1.76 crore, which is 23.0% of the plan and the 4th lowest of 16 blocks. That leaves Rs 5.90 crore below plan.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out. Only 33.3% of payments are linked to a planned activity, the 6th lowest of 16 blocks.

**Spending by year**

- Spending was 93.6% of plan in 2020-2021, then fell to 11.1% in 2023-2024, 10.5% in 2024-2025 and 19.1% in 2025-2026.
- The recent years carry many activities, and many have no cost: 335 in 2023-2024, 196 of them with no cost; 268 in 2024-2025, 72 with no cost; and 169 in 2025-2026, 124 with no cost.

**Focus areas**

- Drinking water is the largest focus area, with 166 activities, Rs 3.74 crore planned and Rs 60.98 lakh spent. It accounts for 48.8% of planned cost in the Gram Panchayat.
- Two focus areas show nothing spent: land improvement, with 57 activities and Rs 73.95 lakh planned, and the poverty alleviation programme, with 114 activities and Rs 37.09 lakh planned.

**Work status and older works**

- 154 works are marked ongoing.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them, and 21 of these were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent, or 86.0%.
- 129 activities have photo evidence, with 553 uploads.

**Approvals and sanctions**

- 168 of the 852 activities (19.7%) have an administrative approval on file, and 168 have a technical approval on file. An activity without an approval on file is not known to be unapproved; the record may simply be missing.
- Approvals on file were given by the BDO (91), the Sarpanch (72), the Engineer (3) and others (2).
- Rs 2.08 crore has been sanctioned for activities with an approval on file.
- XV Finance Commission accounts for 125 approvals and Rs 1.39 crore sanctioned. The 5th State Finance Commission has 41 approvals and Rs 66.21 lakh sanctioned. Own Funds has 2 approvals and Rs 2.74 lakh sanctioned.
- 49 activities have no LSDG theme mapped, with Rs 34.90 lakh planned on them.

**Patterns in Kalimela Gram Panchayat compared with the wider sample**

- In most Gram Panchayats, Activity Approved is the leading status. In Kalimela, WORK ONGOING leads, with 2,155 expected beneficiaries (86.7%) among costed activities.
- WORK ONGOING also holds the largest share of planned cost by status, at Rs 1.92 crore (25.1%), against Activity Approved at Rs 5.46 crore (71.4%).
- Theme 4 (Water Sufficient Village) is the largest theme at Rs 3.99 crore (52.1%). Theme 6 is usually the top theme elsewhere, and here it is Rs 2.27 crore (29.7%).
- Code 101 is the largest output type at Rs 5.16 crore (67.4%). Maintenance works (Code 105) come next at Rs 1.98 crore (25.9%), then unknown work type (Code 104) at Rs 44.19 lakh (5.8%).
- New/Fresh work is the largest type of work at Rs 5.18 crore (67.7%).
- In uncategorised tied grant work, maintenance is usually the largest, but Kalimela shows a different pattern: New/Fresh Rs 1.20 lakh (50.6%), unknown Rs 87,037 (36.7%) and maintenance Rs 30,000 (12.7%).
- The Sarpanch is the leading sanctioning authority in 2024-2025, with Rs 25.04 lakh (74.8%). Across the Gram Panchayat, the BDO leads with Rs 1.32 crore (63.0%) and the Sarpanch follows with Rs 71.57 lakh (34.3%).

These findings describe the 20-Gram-Panchayat sample and cannot establish why the pattern exists. Suggested next steps for the officer: reconcile the older works still marked ongoing against field records; check the focus areas with no spending; verify the approvals and the entries with unknown work type; and review payments not linked to a planned activity.

#### TWO-01, arm A, today\'s search (held judge picks): kept; attempts 2

This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela and Bheden are two of the six Gram Panchayats in the sample under panchayat bhawan No, and they are the two largest by most measures. Their block-level records show a similar pattern: both have many planned activities without a cost, and both have spent well below plan.

- Kalimela has 852 planned activities, the 5th most of the 16 blocks, and Bheden has 838, the 6th most.
- Among the six Gram Panchayats, Kalimela holds 22.9% of activities and Bheden 22.5%.
- A large share of activities in both blocks have no cost attached: 392 in Kalimela (46.0%) and 466 in Bheden (55.6%).
- Kalimela's planned cost of Rs 7.65 crore is the 2nd highest of the 16 blocks, and Bheden's Rs 7.22 crore is the 3rd highest. Across the six Gram Panchayats, these amounts are 33.4% and 31.5% of planned cost.
- Kalimela has Rs 2.08 crore sanctioned, the 5th highest, and Bheden Rs 1.76 crore, the 7th highest. Across the group, Kalimela's sanctioned amount is 23.4% and Bheden's 19.8%.
- Kalimela spent Rs 1.76 crore, the 5th highest, and Bheden Rs 1.62 crore, the 7th highest. Across the group, these are 22.9% and 21.1% of spending.
- Spending against plan is 23.0% in Kalimela, the 4th lowest of the 16 blocks, and 22.4% in Bheden, the 2nd lowest. Both are below the middle value of 36.6%.
- Kalimela is Rs 5.90 crore below plan and Bheden Rs 5.60 crore below plan. Across the group, these gaps are 38.7% and 36.7% of the group's spending measured against plan.
- Activities planned with a cost number 460 in Kalimela (26.2%) and 372 in Bheden (21.1%). Reported population is 10,681 in Kalimela (31.0%) and 9,005 in Bheden (26.1%).
- On the general component, Kalimela spent Rs 2.07 crore (24.2%) and Bheden Rs 1.72 crore (20.2%).

The group findings note that each Gram Panchayat's total grows with how much of the work it holds, so larger shares partly reflect size. Because Kalimela and Bheden hold nearly equal shares of activities, the main differences lie in cost attachment and spending.

Officials may wish to ask both blocks to reconcile their planned-but-unspent amounts and to confirm why so many activities have no cost attached, with Bheden's share of such activities the higher of the two.

(as of 2026-09-11)

#### TWO-01, arm B, new search (25 lines picked from 60): kept; attempts 1

This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

**Kalimela and Bheden: overview**

Each block has a single Gram Panchayat in the sample. The two blocks are close in total planned cost and spending share, but they differ in how their works are progressing and documented. The figures describe the sample, not the state.

**Scale and spending**

- Kalimela plans Rs 7.65 crore across 852 activities. Bheden plans Rs 7.22 crore across 838 activities.
- Spending is 23.0% of plan in Kalimela and 22.4% in Bheden. The shortfall against plan is Rs 5.90 crore in Kalimela and Rs 5.60 crore in Bheden.
- Kalimela sanctioned Rs 2.08 crore against activities with an approval on file and spent Rs 1.76 crore. Bheden sanctioned Rs 1.76 crore and spent Rs 1.62 crore.
- Bheden has a higher share of activities with no cost attached: 55.6%, against 46.0% in Kalimela.

**Status of works**

- Kalimela has 154 works marked ongoing and 13 marked completed. Bheden has 96 marked ongoing and none marked completed.
- Bheden has 52 abandoned works, with Rs 87.81 lakh planned on them, and 26 of these were planned in 2021-2022. Kalimela has 22 abandoned works, with Rs 2.72 lakh planned, and 21 of these were planned in 2024-2025.
- Works planned in 2022-2023 or earlier and still marked ongoing number 55 in Kalimela, with Rs 89.63 lakh of Rs 1.04 crore spent (86.0%). In Bheden there are 57, with Rs 98.66 lakh of Rs 1.05 crore spent (94.1%).
- In Kalimela GP, works marked ongoing lead on several measures, including sanctioned amount, in every fiscal year examined.
- In Bheden GP, activities marked approved make up the largest share of planned cost at Rs 4.55 crore (63.1%), with work ongoing at Rs 1.76 crore (24.3%) and work abandoned at Rs 87.81 lakh (12.2%).
- In Bheden GP, new works lead planned cost at Rs 5.06 crore (70.0%), with maintenance at Rs 1.71 crore (23.7%).

**Approvals and photo evidence**

- Administrative approval is on file for 168 of 852 Kalimela activities (19.7%). In Bheden it is on file for 96 of 838 activities (11.5%). An activity with no approval on file is not known to be unapproved, since the record may simply be missing.
- The approving authorities differ. In Kalimela, the BDO approved 91 and the Sarpanch 72. In Bheden, the Sarpanch approved 62 and the BDO 29.
- Kalimela has 129 activities with photo evidence, comprising 553 uploads. Bheden has 88 activities with photo evidence, comprising 205 uploads.

**Money trail and funding**

- Kalimela's cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out. Bheden's shows Rs 6.08 crore received and Rs 6.29 crore paid out. Both blocks paid out more than they received.
- 33.3% of Kalimela's payments are linked to a planned activity, against 25.7% in Bheden.
- Tied grant makes up 12.1% of Kalimela's planned cost and 25.0% of Bheden's.
- Kalimela has 49 activities with no LSDG theme mapped, planned at Rs 34.90 lakh. Bheden has 95, planned at Rs 39.33 lakh.
- In Kalimela GP, XV Finance Commission is the largest scheme across most measures, at Rs 1.40 crore (67.0%) of planned cost.

**Timing**

- In 2023-2024, Kalimela had 335 activities (196 with no cost) and spent 11.1% of plan. Bheden had 232 activities (168 with no cost) and spent 38.0% of plan.
- In 2025-2026, Bheden spent 1.2% of its Rs 3.26 crore planned. Kalimela spent 19.1% of its plan in the same year.
- In Bheden GP, Theme 6 planned cost is concentrated in 2025-2026, at Rs 1.19 crore (50.5%).
- Kalimela GP shows health photo uploads of 9 in 2023-2024 and 9 in 2024-2025, and none in 2025-2026. Bheden GP shows 8 in 2024-2025 and none in 2022-2023 or 2023-2024.

**Themes and focus areas**

- Drinking water is planned at 166 activities worth Rs 3.74 crore in Kalimela. In Bheden it is 140 activities worth Rs 1.21 crore.
- Kalimela's largest theme is Theme 4 (Water Sufficient Village), at Rs 3.99 crore (52.1%) of all work. Bheden's largest is Theme 6 (Self-sufficient Infrastructure), at Rs 2.35 crore (32.6%).
- Kalimela's uncategorised works follow a different pattern from most GPs. In Bheden's uncategorised works, Theme 4 leads.
- Kalimela has Rs 73.95 lakh of land improvement and Rs 37.09 lakh of poverty alleviation planned with nothing spent. Bheden has Rs 12.65 lakh of land improvement and Rs 36.50 lakh of poverty alleviation planned with nothing spent.

**Points to check at the next review**

- Reconcile Bheden's abandoned works, particularly the older ones, with their approval and payment records.
- Confirm whether the activities with no cost in both blocks are genuinely costless or have missing cost records.
- Review the older works still marked ongoing in both blocks, where most of the planned cost has already been spent.
- Check Bheden's cashbook, where payments linked to planned activities are the lower share of the two blocks.

(as of 2026-09-11)

#### OPN-03, arm A, today\'s search (held judge picks): kept; attempts 1

In this 20-Gram-Panchayat sample, drinking water holds most of the Water Sufficient Village money, but it also accounts for most of the shortfall against plan. The percentages describe the sample, not the state.

Drinking water accounts for 95.8% of the Rs 8.27 crore recorded as general spending under the theme. It holds 87.7% of the 1,575 activities behind the theme's totals, and 86.6% of planned cost. Its share of spending is therefore broadly in line with its share of the work.

The share varies by grant type. Drinking water takes 99.6% of tied grant planned amounts, but only 77.2% of untied grant planned amounts. That untied share sits below its 87.7% share of activities. The findings do not explain why.

The shortfall is large. Spending is Rs 13.11 crore below plan across the theme. Drinking water accounts for Rs 10.69 crore of that, or 81.5%. Against sanctions, the theme is Rs 1.39 crore below, and drinking water accounts for 94.1% of that gap. Across all social composition groups, drinking water and sanitation are the lowest in spending measured against plan.

Within drinking water, the shortfall is spread across the Gram Panchayats rather than sitting in one place. Kalimela accounts for 29.3% (Rs 3.13 crore below plan), Boipariguda for 11.8% (Rs 1.26 crore), and the remaining 18 together for Rs 6.30 crore. Kalimela holds 12.0% of the 1,381 activities behind these totals.

On voucher-linked spending, drinking water has the highest amount across all social composition groups. It leads in 5/6 fiscal years, with the most recent year the exception, where the pattern differs.

- Drinking water and sanitation lead tied grant planned amounts in 19/20 Gram Panchayats, the exception being Bheden, where the lead is held by roads and sanitation.

Suggested check for the next review: reconcile the untied grant records for drinking water against plan and sanction in the Gram Panchayats carrying the largest shortfall, and examine the most recent fiscal year's voucher records separately from earlier years.

(as of 2026-09-11)

#### OPN-03, arm B, new search (25 lines picked from 60): lost on the number check, this is the writer's last try; attempts 2

**Is drinking water getting its share?**

On planned cost, drinking water is the largest focus area in the sample, ahead of sanitation, and this holds across most of the groupings tested. It is planned at Rs 17.40 crore, or 22.5%, against Rs 13.28 crore (17.2%) for sanitation. This describes what is planned, not what has been spent or completed.

**Where the money comes from**

- Tied grants supply most of the drinking water planned cost: Rs 6.08 crore (78.6%), against Rs 1.58 crore (20.4%) untied.
- The fund breakdown is Tied Grant at Rs 6.08 crore (78.6%), DEVOLUTION OF FUND at Rs 95.65 lakh (12.4%), and Basic Grant (untied) at Rs 61.95 lakh (8.0%).
- By scheme, the XV Finance Commission accounts for Rs 6.70 crore (86.6%) and the 5TH STATE FINANCE COMMISSION for Rs 95.65 lakh (12.4%).
- In Ganjam, tied grants make up Rs 1.16 crore (90.6%) of drinking water planned cost.

**What the money is spent on**

- Water sources and structures lead, with Rs 7.21 crore (41.4%). Drinking water supply structure follows at Rs 4.68 crore (26.9%), and uncategorised items at Rs 2.82 crore (16.2%).
- By intended beneficiary, works for the general public (ALL/ General public) carry Rs 10.37 crore (59.6%), General Rs 5.74 crore (33.0%), and st Rs 89.34 lakh (5.1%).
- Scheduled-caste and scheduled-tribe labelled works are the two smallest groups in most social composition groups.

**Status of the works**

- By planned cost, Activity Approved accounts for Rs 8.55 crore (49.1%), WORK ONGOING for Rs 7.77 crore (44.6%), and WORK ABANDONED for Rs 95.43 lakh (5.5%).
- By voucher-linked spending, WORK ONGOING accounts for Rs 6.57 crore (97.8%), against Rs 6.27 lakh (0.9%) for WORK ABANDONED.
- Bargarh holds most of the planned money on abandoned drinking water works in most type-of-work groups.

**Districts, authorities and years**

- By planned cost, Malkangiri leads with Rs 3.74 crore (21.5%), followed by Bargarh at Rs 3.66 crore (21.0%) and Ganjam at Rs 2.87 crore (16.5%).
- Among works sanctioned by engineers, Ganjam accounts for Rs 63.68 lakh (73.0%).
- Sarpanches sanctioned Rs 4.60 crore (59.5%), BDOs Rs 1.67 crore (21.6%), and engineers Rs 87.22 lakh (11.3%).
- Across fiscal years, 2023-2024 holds Rs 4.25 crore (24.4%), 2024-2025 Rs 4.21 crore (24.2%), and 2025-2026 Rs 3.21 crore (18.5%).
- For works meant for the general public, 2020-2021 and 2021-2022 are the two smallest years in most measures.

**Caveats**

These figures come from a 20-Gram-Panchayat sample, so the percentages describe that sample and not the state. The findings show patterns in the records but cannot explain why they occur.

**Suggestion for the officer**

At the next review, it would be useful to reconcile the planned tied-grant figures against recorded payments, check the ongoing works in the districts named above, and look closely at the abandoned works and the most recent years.


## What went wrong or surprised

1. **The hold-out drop.** 10 of 10 on the tuning questions, 7 of 14 on the hold-out. The rules the hold-out broke were already in the prompt; Haiku drops them in long answers, mostly in bullets copied from sheet lines.
2. **Haiku's picker confuses the two kinds of id.** The round-1 prompt shows fact lines (fl-...) and then the place sheet (p-...), both in square brackets. Twice Haiku picked mostly sheet lines; once it stripped the fl- prefix.
3. **A wrong sentence the number check cannot see.** L06, arm B: "WORK ONGOING also holds the largest share of planned cost by status, at Rs 1.92 crore (25.1%), against Activity Approved at Rs 5.46 crore (71.4%)." Every figure is right and cited; "largest" is wrong.
4. **The overlap step works against the main concern.** It exists to stop one topic filling the list. Here it also pushed out 41 of the broadest "instead" lines that score alone would keep, including Kalimela's type-of-work headline.
5. **The calculator was ignored.** The prompt note follows "do not compute new numbers", which may be why. It was not tuned, since the brief gives it no tuning round.
6. **Arm A's sheets on two-place questions** are the service's (rows A1 to A7 only); arm B got the whole sheet of both places (revision 4 step 4). This is a difference between the arms on TWO-01 to TWO-03 that the brief sets on purpose.

## What in the brief was wrong or unclear

1. **"Stop at 60, or when the lines run out"** differs from `rank_metainsights`, which stops when no line adds more than it overlaps. I followed the brief. On many questions some of the last lines were taken with a margin at or below zero.
2. **Merging copies:** "the same kind" was read with "differs ... instead" and other "differs" as different kinds. The PM's counts (2,637 and 2,158) are close to mine (2,696 and 2,204) but not equal; the brief does not give the PM's exact key.
3. **The 30-activity floor** was read as the named place's activities in the line's broadest slice (rows of the slice and the place together), for every kind of line.
4. **"Same prompt as revision 3"** for round 1, on Haiku, invites the id mix-up above. Saying the ids to return start with "fl-", and that the place sheet is background only, would likely fix it. I did not change it, because the brief fixes the prompt.
5. **T7 step 2's "the same records as revision 3"**: arm A's held picks are unchanged, so this holds.
6. **One small fix of my own, during the run:** my first pick check counted only ids starting with "fl-", so it under-reported dropped ids. Fixed and re-checked from the saved replies (`arm_b_r4.py reparse`); the picks themselves did not change.

## How it was run

- **Service code was not touched.** Test-only files in `DiscoverChat/experiments/wpd20/`:
  - `haiku.py`: the Haiku 5.5 stand-in for the model call, effort "medium", its own call log `llm_log_r5.jsonl`;
  - `calc.py`: the calculator and the wrapped number check (this process only);
  - `run_arm_r5.py`: the writer runs, through `run_writer_trial.py --sheets` and its own `--prompt-file`; for arm B, the insight limit at 25 and the whole sheet;
  - `r4_select.py`: steps 1 to 4;
  - `arm_b_r4.py`: round 1 and the records (the detail and rupee figures come from revision 3's `arm_b.Detail`, unchanged);
  - `t6_r5.py`: the measures;
  - `writer_prompts/haiku_v1.txt` to `haiku_v4.txt`.
- **The key** was read from the Drive folder's `Insights\.env` into the process only.
- **No Haiku call was refused.**

**Files.** Here (not committed): this report; the six new scripts and the four prompts in `handoffs/WPD20_new_search_test/scripts/`; counts only in `handoffs/WPD20_new_search_test/WPD20_r5_counts.json`. Local only, in `C:\dev\odisha-d19\local_only\wpd20\`: the 60 lines per question (`r4_lines_by_q.pkl`), round 1's replies (`round1_r4/`), arm B's records (`armb_records_r5.json`), the writer runs (`writer_trials/r5_*`), the call log with every prompt (`llm_log_r5.jsonl`), and the full measures with every left-out line (`t6_r5_2x.json`, `t6_r5_1x.json`).

## Decisions for the operator

1. **The writer.** Haiku with `haiku_v4` keeps about two answers in three on today's picks, at about USD 0.006 an answer. Options:
   - keep tuning on a fresh tuning set (the remaining failures are untagged bullets copied from sheet lines);
   - accept bullets that copy a sheet line word for word as cited to that line (a check change);
   - try effort "high" (not tried yet).
2. **The overlap step.** Keep the paper's overlap rule (variety, but 41 headline lines lost), use score alone (202 of 210 kept), or take the broadest "instead" lines first and then apply overlap to the rest?
3. **Round 1 on Haiku.** Fix the prompt so ids start with "fl-" and the sheet is background only, or move the picker back to Sonnet? Haiku also picks more "inside" lines than Sonnet (52% against 36%).
4. **The counting rule.** Count a sentence that says "this GP" or "it" after the place was named in the previous sentence? Without that, Haiku's answers score lower than they read.
5. **The calculator.** Drop it, or tell the writer more plainly when to use it? Today it changed nothing.

---

# Part 2. Revision 3 (Sonnet 5.5): the earlier report, unchanged

## The answer in short

- **Yes, by a wide margin.** Over the 24 questions, the new search's answers carry **228** of the named places' "odd one out" points (distinct place, what it does instead, split). Today's search carries **25**. The new arm keeps more in 20 questions, today's arm in 1, and 3 are level at 0.
- **Example:** for Kalimela, the new arm says that most places have maintenance works in their top two output types, while Kalimela has Code 104 (unknown work type) instead. It also says Kalimela leans to the water theme where most places lean to infrastructure. Today's arm says neither.
- **But almost every answer, on both arms, failed the service's number check.** 44 of the 48 answers were "lost": the officer would see the plain fall-back sentences, not the writer's prose. Sonnet 5.5 leaves some figures without a tag, mostly in bullet lists. Each arm lost 22 of 24. So the comparison above is between **what the writer wrote**, not what the officer would see. This needs a decision before anything ships on Sonnet (see "What went wrong").
- **Round 1 left out many of the broadest odd-one-out lines.** Of the 10 broadest "does X instead" lines per question, it skipped 128 of 212. The writer often still covered the same fact through a narrower line, but not always.
- **On the open question about drinking water (OPN-03), today's answer is better.** Its held picks include stored breakdowns (Drinking water's share of the gap between plan and spending). Fact lines are built from mined patterns only, so the new arm never sees those breakdowns.

## What was done

**Revision 1 (cards):**

| Step | Result |
|---|---|
| T1 clean | 116,662 → 83,424 findings, 149,009 real odd ones out |
| T2 cards | 1,561 cards; every odd one out on a card (176,771 checked, 0 failures); the brief's worked example reproduced exactly |
| T3 index | four DuckDB tables, 2.7 seconds, 19.9 MB |
| T4 sizes | too large to send: whole cards 32.6 million tokens for the 24 questions |

T1, step by step:

| T1 step | Removed |
|---|---|
| 1. Findings on the two overspend measures | 20,634 findings |
| 1b. The two overspend measures inside "across measures" findings | 58,518 odd ones out, 522 followers |
| 2. Members with no activities in the slice | 4,671 places, plus 4,173 of other kinds |
| 3. Measures all zero in the slice | 105,142 odd ones out |
| 4. Slices with exactly the same activities, merged | 12,604 findings |
| Dropped at the end (fewer than half follow) | 0 |

**Revision 2 (fact lines), T3b and T4:**

- **Fact lines:** 24,473 over 210 names, built in 3 seconds. By kind:
  - "differs, with what it does instead": 3,319
  - other "differs": 6,249
  - "leads": 1,158
  - "inside": 13,747
- **Check:** passed. 392,066 cases of a name in a finding were checked, with 0 failures.
- **Lines per name (middle value):** 76 for a GP, 91 for a block, 160 for a district, 18 for a sector, 11 for a scheme.
- **PM's figures reproduced:**
  - 2,579 findings behind the three Kalimela twins.
  - Exactly 208 more with the new "instead" case.
  - 249 lines when the three twins are one name.
  - The same three broadest Kalimela lines.
  - For Kalimela and Drinking water: 141 findings mention both, with 24 Drinking water lines.
- **T4 per question:** 74 to 387 lines, 4,363 in all. That is 304,579 tokens by the service's counter, and 520,963 by Sonnet's own counter with the place sheets. Six questions are over the old 16,000-token limit.

**Revision 3 (two rounds, Sonnet 5.5), T5 and T6:**

1. **Round 1:** Sonnet picks 20 fact lines per question. The prompt is below.
2. **Code checks the picks:** all 480 picks were valid ids; none dropped.
3. **Code adds the detail:** each picked line gets its 5 broadest findings and rupee figures from the activities table.
4. **Round 2:** the live writer, through `run_writer_trial.py --sheets`.
5. **Arm A:** the held judge picks through the same path, on Sonnet.

**Operator settings, 2026-12-09:**

- Every call on Sonnet 5.5, with thinking "high".
- Budget USD 7.
- The writer's prompt limit raised to 32,000 tokens for both arms, inside the test process only.

**Round 1 prompt, in full:**

```
An officer in Odisha's Panchayati Raj department asked:

"{question}"

Below are the facts our analysis found about what the question names, one per line, each with an id in square brackets. After them is the place sheet: key figures for the place, for background.

Pick the 20 fact lines most worth reporting to this officer, judged by what the question asks. Think it through. Put them in order of importance.

Reply with the 20 ids only, one per line, most important first. Nothing else.

FACT LINES
[fl-00001] ...

PLACE SHEET
...
```

(The place-sheet sentence and block are left out when the question names no place.)

## The pilot

L06, TWO-01 and OPN-03 on both arms:

- **Cost:** USD 0.69 in all (round 1 0.23, arm A 0.18, arm B 0.29), projecting about USD 4.90 for all 24.
- **Answers lost:** 3 of 3 on arm A and 2 of 3 on arm B. Arm B did not fall back more than arm A, so the brief's "double the budget" rerun was not needed.
- **Token budget:** no call reached its budget (all 119 calls ended normally).

The other 21 questions were then run. The final cost was USD 5.96.

## Measures

**How the main measure was counted:**

- **The facts:** every finding behind the question's "differs" lines, one fact per (named place, what it does instead or "different pattern" / "no clear leader", split, slice). 7,050 facts in 1,470 groups over the 24 questions.
- **The matching rule:** a fact counts when one sentence names the place, or a same-rows twin (Kalimela, or Malkangiri). It must also name either every "instead" value, or a word for the split plus a value of the slice. For all work, the slice needs no word.
- **Groups:** one sentence about a split matches every slice of it. "Groups" counts each (place, does, split) once, and is the fairer number.
- **Known misses:** paraphrase ("repairs"), a place named in the sentence before, other spellings of a slice ("2023-24").
- **Text measured:** the kept answer, or for a lost answer the writer's last try.

| Id | Facts / groups about the names | A: groups (facts) kept | B: groups (facts) kept | A records cited | B lines cited | A kept? | B kept? | A writer USD | B round 1 + writer USD | Broadest 'instead' lines round 1 left out |
|---|---|---|---|---|---|---|---|---|---|---|
| L01 | 647 / 141 | 0 (0) | 5 (6) | 7 | 13 | lost | lost | 0.074 | 0.230 | 6 of 10 |
| L04 | 219 / 48 | 0 (0) | 5 (14) | 7 | 5 | lost | lost | 0.075 | 0.161 | 5 of 10 |
| L06 | 451 / 93 | 0 (0) | 15 (90) | 3 | 4 | lost | lost | 0.076 | 0.190 | 7 of 10 |
| T02 | 373 / 59 | 0 (0) | 4 (4) | 5 | 11 | lost | lost | 0.075 | 0.169 | 7 of 10 |
| T04 | 52 / 20 | 0 (0) | 0 (0) | 7 | 5 | lost | yes | 0.090 | 0.155 | 6 of 10 |
| T14 | 170 / 38 | 0 (0) | 5 (15) | 8 | 10 | lost | lost | 0.075 | 0.187 | 5 of 10 |
| GEO-06 | 76 / 23 | 0 (0) | 1 (1) | 6 | 6 | lost | lost | 0.077 | 0.155 | 7 of 9 |
| GEO-07 | 360 / 61 | 0 (0) | 4 (6) | 3 | 7 | lost | lost | 0.076 | 0.186 | 7 of 10 |
| GEO-12 | 302 / 76 | 0 (0) | 8 (20) | 6 | 8 | lost | lost | 0.081 | 0.183 | 7 of 10 |
| GEO-18 | 249 / 48 | 0 (0) | 6 (6) | 5 | 4 | lost | lost | 0.069 | 0.168 | 10 of 10 |
| GEO-19 | 95 / 25 | 0 (0) | 0 (0) | 7 | 11 | lost | lost | 0.081 | 0.165 | 6 of 10 |
| GEO-20 | 340 / 69 | 0 (0) | 2 (33) | 5 | 5 | lost | lost | 0.081 | 0.174 | 5 of 10 |
| GEO-22 | 295 / 62 | 0 (0) | 9 (73) | 7 | 11 | lost | lost | 0.071 | 0.180 | 6 of 10 |
| GEO-24 | 302 / 76 | 11 (13) | 21 (62) | 7 | 7 | yes | lost | 0.056 | 0.182 | 6 of 10 |
| GEO-26 | 340 / 69 | 0 (0) | 14 (91) | 1 | 7 | lost | lost | 0.085 | 0.190 | 5 of 10 |
| GEO-29 | 323 / 67 | 0 (0) | 2 (6) | 5 | 6 | lost | lost | 0.076 | 0.179 | 7 of 10 |
| GEO-30 | 285 / 40 | 3 (3) | 15 (26) | 8 | 9 | lost | lost | 0.077 | 0.165 | 5 of 10 |
| GEO-32 | 244 / 43 | 0 (0) | 7 (8) | 5 | 13 | lost | lost | 0.076 | 0.177 | 5 of 10 |
| TWO-01 | 624 / 155 | 0 (0) | 49 (150) | 5 | 19 | lost | lost | 0.050 | 0.241 | 5 of 10 |
| TWO-02 | 668 / 121 | 6 (8) | 31 (108) | 8 | 18 | lost | lost | 0.055 | 0.196 | 5 of 10 |
| TWO-03 | 542 / 115 | 1 (1) | 21 (81) | 6 | 15 | lost | lost | 0.062 | 0.207 | 4 of 10 |
| OPN-01 | 7 / 2 | 0 (0) | 0 (0) | 9 | 18 | yes | lost | 0.047 | 0.159 | 0 of 0 |
| OPN-03 | 14 / 3 | 1 (1) | 0 (0) | 12 | 16 | lost | yes | 0.049 | 0.087 | 0 of 0 |
| T13 | 72 / 16 | 3 (4) | 4 (9) | 17 | 17 | lost | lost | 0.077 | 0.155 | 2 of 3 |
| **All 24** | 7,050 / 1,470 | **25** (30) | **228** (809) | 159 | 245 | 2 kept | 2 kept | 1.71 | 4.24 | 128 of 212 |

**What the service's writer test already reports:**

| | Arm A | Arm B |
|---|---|---|
| Answers kept / lost | 2 / 22 | 2 / 22 |
| Records handed (middle) | 8 (the service's limit when a place sheet goes too) | 20 |
| Records used (middle) | 6.5 | 9.5 |
| Words per answer (middle) | 483 | 557 |
| Words per sentence (middle) | 13.5 | 14.3 |
| Figures per answer (middle) | 67 | 83.5 |
| Share of handed figures used (middle) | 47% | 26% |

**Size and cost:**

| | Input tokens | Output tokens | USD |
|---|---|---|---|
| Arm A, writer (48 calls) | 249,145 | 121,414 | 1.71 |
| Arm B, round 1 (24 calls) | 525,158 | 22,777 | 1.28 |
| Arm B, writer (47 calls) | 702,689 | 155,996 | 2.97 |
| **Total** | | | **5.96** |

- Per writer call, arm A's prompt is about 5,900 tokens and arm B's about 15,100. No arm B prompt went past the 32,000 limit.
- A one-line slice check counted whether each sentence citing a record names that record's slice. Arm A failed 25 of 25 checks; arm B failed 110 of 166. Writers rarely say "in all work" or name a two-filter slice. As written, the check would block most answers on either arm.

## The three answer pairs

Answers only, tags removed. Five of the six were lost on the number check: the text is the writer's last try.

### L06: What should I know about Kalimela?

**Arm A, today's search (held judge picks)** *(lost on the number check after 2 tries: the officer would see the plain sentences instead; this is the writer's last try)*

**Kalimela: what to know**

**Large plan, low spending.** Kalimela block has 852 planned activities, the 5th most of 16 blocks. Its planned cost is Rs 7.65 crore, the 2nd highest of 16. It has spent Rs 1.76 crore, which is 23.0% of planned cost and the 4th lowest of 16 blocks. The middle value is 36.6%. Spending is Rs 5.90 crore below plan. The block has 1 Gram Panchayat in the data, and that panchayat's figures are the same as the block's: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent. The block picture is therefore a single-panchayat picture.

**The gap sits mostly in recent plans.** Plans from 2020-2021 to 2022-2023 are small, with 20, 32 and 28 activities. Spending reached 93.6%, 51.5% and 80.6% of plan in those years. In 2023-2024 the plan is 335 activities and Rs 2.62 crore, with 11.1% spent. In 2024-2025 it is 268 activities and Rs 3.00 crore, with 10.5% spent. In 2025-2026 it is 169 activities and Rs 58.60 lakh, with 19.1% spent.

Work status shows a similar mix. 154 works are marked ongoing, the 5th most of 16 blocks. 55 works planned in 2022-2023 or earlier are still marked ongoing, although Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%). These may be worth checking for status updates. 13 works are marked completed, out of 17 in the whole sample. 22 are marked abandoned, and 21 of those were planned in 2024-2025.

**Some sectors carry the money, and some have no spending.** Drinking water is the largest area, with 166 activities, Rs 3.74 crore planned and Rs 60.98 lakh spent. It is 48.8% of planned cost in the panchayat, against 19.5% of activities. Sanitation has 118 activities and Rs 52.89 lakh planned, of which Rs 33.62 lakh is spent. Two areas show nothing spent:
- Land improvement, with 57 activities and Rs 73.95 lakh planned.
- Poverty alleviation programme, with 114 activities and Rs 37.09 lakh planned.

**Records are incomplete in ways that limit what can be concluded.**
- 392 of the 852 activities (46.0%) have no cost attached. Many of these are in 2023-2024, where 196 activities have no cost.
- 168 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. A missing approval may only mean a missing record.
- 684 activities carry no fund component on file. 684 rows carry no scheme, and they account for Rs 5.57 crore of planned cost.
- 49 activities have no theme mapped, with Rs 34.90 lakh planned.
- Only 33.3% of payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%. The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.

**Suggested focus for review:** reconcile payments with planned activities, and update the status of the older works still marked ongoing. Also fill in the missing costs, approvals, schemes and fund components, so the low spending share can be read against complete records.

**Arm B, new search (20 fact lines picked by round 1)** *(lost on the number check after 2 tries: the officer would see the plain sentences instead; this is the writer's last try)*

**Kalimela: what to know**

**Scale and spending.** Kalimela block has 852 planned activities, the 5th most of 16 blocks. Of these, 392 (46.0%) have no cost attached. The planned cost is Rs 7.65 crore, 2nd highest of 16 blocks, and Rs 1.76 crore has been spent. That is 23.0% of plan, the 4th lowest of 16 blocks, against a middle value of 36.6%. Spending is Rs 5.90 crore below plan. The block has one Gram Panchayat in the data, Kalimela GP, which holds the same 852 activities. Everything below describes this one GP within a 20-GP sample.

**The shortfall is concentrated in recent years.** Spending was 93.6% of plan in 2020-2021 and 80.6% in 2022-2023. In 2023-2024 there were 335 activities, 196 with no cost, and spending was 11.1% of plan. In 2024-2025 there were 268 activities and spending was 10.5%. In 2025-2026 it was 19.1%.

**Water-heavy planning, with some focus areas showing no spending.** Drinking water is the largest focus area, with Rs 3.74 crore planned and Rs 60.98 lakh spent. By theme, Water Sufficient Village leads planned cost at Rs 3.99 crore (52.1%). In most GPs the leading theme is Self-sufficient Infrastructure instead. Spending tied to vouchers follows the same pattern: Water Sufficient Village has Rs 65.19 lakh (37.1%) in Kalimela, but Self-sufficient Infrastructure leads across all GPs together. Two large focus areas show nothing spent:
- Land improvement: 57 activities, Rs 73.95 lakh planned.
- Poverty alleviation programme: 114 activities, Rs 37.09 lakh planned.

**Classification worth reconciling.** Most GPs have maintenance works among their top two output types. Kalimela instead has Code 101 and Code 104, which is an unknown work type. Code 104 accounts for Rs 44.19 lakh (5.8%) of planned cost. By type of work, "Unknown" likewise appears in Kalimela's top two. Separately, 49 activities have no theme mapped, with Rs 34.90 lakh planned.

**Works still marked ongoing.** 154 works are marked ongoing, the 5th most of 16 blocks. Only 13 are marked completed, out of 17 in the whole sample. Of the ongoing works, 55 were planned in 2022-2023 or earlier. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%). These are candidates for a status check. Also, 22 works are marked abandoned, 21 of them planned in 2024-2025.

**Approvals and payments.**
- 168 of the 852 activities (19.7%) have an administrative approval on file. A missing approval may simply mean a missing record. 168 activities have a technical approval on file.
- Approvals on file were given by the BDO (91) and Sarpanch (72), with Engineer 3 and all others 2.
- The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out. Only 33.3% of payments are linked to a planned activity, the 6th lowest of 16 blocks, against a middle value of 46.5%.
- 129 activities have photo evidence, the 5th most of 16 blocks.

**Suggested focus at review.** Three things stand out:
- Reconcile the cashbook payments with the planned activities.
- Check the status of the older works still marked ongoing.
- Look at why recent-year spending is so low relative to plan.

*Broadest 'differs ... instead' lines round 1 did not pick:*

- Output type: in most districts the top two are Code 101 and Code 105 (maintenance works); in Malkangiri district (same activities as Kalimela GP; Kalimela block), Code 101 and Code 104 (unknown work type) instead. Holds on 14 measures, in 22 slices, including all work (8 of 9 districts).
- Output type: in most blocks the top two are Code 101 and Code 105 (maintenance works); in Kalimela block (same activities as Kalimela GP; Malkangiri district), Code 101 and Code 104 (unknown work type) instead. Holds on 13 measures, in 17 slices, including all work (14 of 16 blocks).
- Type of work: in most districts the top two are Maintenance and New/Fresh; in Malkangiri district (same activities as Kalimela GP; Kalimela block), New/Fresh and Unknown instead. Holds on 13 measures, in 11 slices, including all work (7 of 9 districts).
- Type of work: in most blocks the top two are Maintenance and New/Fresh; in Kalimela block (same activities as Kalimela GP; Malkangiri district), New/Fresh and Unknown instead. Holds on 12 measures, in 5 slices, including all work (12 of 16 blocks).
- LSDG theme: in most districts the top is Theme 6 - Self-sufficient Infrastructure in Village; in Malkangiri district (same activities as Kalimela GP; Kalimela block), Theme 4 - Water Sufficient Village instead. Holds on 5 measures, in 11 slices, including all work (7 of 9 districts).
- LSDG theme: in most blocks the top is Theme 6 - Self-sufficient Infrastructure in Village; in Kalimela block (same activities as Kalimela GP; Malkangiri district), Theme 4 - Water Sufficient Village instead. Holds on 2 measures, in 8 slices, including all work (14 of 16 blocks).
- Asset category: in most districts the top is Uncategorised; in Malkangiri district (same activities as Kalimela GP; Kalimela block), Solid Waste Management instead. Holds on 2 measures, in 5 slices, including all work (5 of 9 districts).

### TWO-01: Compare Kalimela and Bheden

**Arm A, today's search (held judge picks)** *(lost on the number check after 2 tries: the officer would see the plain sentences instead; this is the writer's last try)*

**Kalimela and Bheden: overall picture**

The two are very alike. Both have large plans, many activities with no cost recorded, and spending well below the planned cost. Kalimela is slightly larger on most measures.

**Size of plans**
- Kalimela has 852 planned activities, the 5th most of 16 blocks. Bheden has 838, the 6th most. The middle value is 712.
- Kalimela's planned cost is Rs 7.65 crore, the 2nd highest of 16. Bheden's is Rs 7.22 crore, the 3rd highest. The middle value is Rs 4.48 crore.

**Activities with no cost attached**
- In Kalimela, 392 activities (46.0%) have no cost. In Bheden, 466 (55.6%) have none.
- The records show 460 costed activities for Kalimela and 372 for Bheden. A large part of each plan therefore cannot be checked against spending. Bheden's share without a cost is the higher of the two.

**Spending against plan**
- Kalimela spent Rs 1.76 crore, which is 23.0% of its planned cost and the 4th lowest of 16 blocks.
- Bheden spent Rs 1.62 crore, which is 22.4% of its planned cost and the 2nd lowest of 16.
- The middle value across blocks is 36.6%.
- Spending is Rs 5.90 crore below plan in Kalimela and Rs 5.60 crore below plan in Bheden.
- Sanctions on file are Rs 2.08 crore for Kalimela, the 5th highest, and Rs 1.76 crore for Bheden, the 7th highest. The middle value is Rs 1.51 crore.

**Position within their group**
- The findings place both in a group of 6 Gram Panchayats labelled "panchayat bhawan No". They are its two largest on every total reported, though no single one stands out.
 - Spending: Kalimela is 22.9% (Rs 1.76 crore) and Bheden 21.1% (Rs 1.62 crore) of Rs 7.68 crore.
 - Planned cost: Kalimela is 33.4% (Rs 7.65 crore) and Bheden 31.5% (Rs 7.22 crore) of Rs 22.92 crore.
 - Shortfall against plan: Kalimela is 38.7% (Rs 5.90 crore) and Bheden 36.7% (Rs 5.60 crore) of Rs 15.24 crore.
 - Reported population: Kalimela has 10,681 people and Bheden 9,005.

**Where to direct attention**
Both places show a wide gap between planned cost and spending, alongside many activities with no cost recorded. The shortfall figures are therefore best read with that gap in the records in mind. The sample data cannot explain why the shortfall exists. Reconciling the uncosted activities, starting with Bheden's 466 and Kalimela's 392, would be a sensible first step.

**Arm B, new search (20 fact lines picked by round 1)** *(lost on the number check after 2 tries: the officer would see the plain sentences instead; this is the writer's last try)*

**Kalimela and Bheden: a comparison**

**Overall picture.** The two blocks look alike in size and in spending, and both lag on spending against plan. Kalimela (Malkangiri district) has 852 planned activities and Bheden (Bargarh district) has 838, against a middle value of 712 across the 16 blocks. Planned cost is Rs 7.65 crore in Kalimela, the 2nd highest of 16, and Rs 7.22 crore in Bheden, the 3rd highest. The middle value is Rs 4.48 crore. Spending is 23.0% of planned cost in Kalimela (4th lowest) and 22.4% in Bheden (2nd lowest), against a middle value of 36.6%. Spending falls Rs 5.90 crore below plan in Kalimela and Rs 5.60 crore below plan in Bheden. Kalimela spent Rs 1.76 crore on planned activities and Bheden Rs 1.62 crore. Rs 2.08 crore is sanctioned for approved activities in Kalimela and Rs 1.76 crore in Bheden.

**Costing gaps.** Many planned activities carry no cost: 392 (46.0%) in Kalimela and 466 (55.6%) in Bheden. Planned-cost figures therefore describe only the costed part of each plan.

**Both plans are mostly new work, but Kalimela's mix differs from most blocks.** In Kalimela, New/Fresh work is Rs 5.18 crore (67.7%) of planned cost, Maintenance Rs 1.98 crore (25.9%) and Unknown Rs 44.19 lakh (5.8%). New/Fresh is the largest category on all 20 measures there. Bheden is similar: New/Fresh Rs 5.06 crore (70.0%), Maintenance Rs 1.71 crore (23.7%) and Unknown Rs 37.60 lakh (5.2%). New/Fresh holds over half of the total on all 18 measures.

Kalimela is also an exception to the usual pattern by output type. In most blocks the top two are Code 101 and Code 105 (maintenance works). Kalimela's top two are Code 101 and Code 104 (unknown work type) on several measures. In planned cost, Code 101 is Rs 5.16 crore (67.4%), Code 105 Rs 1.98 crore (25.9%) and Code 104 Rs 44.19 lakh (5.8%). Bheden joins Kalimela on this for ongoing and started activities in 2025-2026. The Bheden counts are tiny, however: 2 ongoing activities under Code 101, 2 under Code 104 and 1 under Code 105. For Bheden's ongoing work, Code 101 is Rs 1.47 crore (83.5%) of planned cost, and the same Rs 1.47 crore (83.5%) is New/Fresh.

**Themes and focus areas: Kalimela leans to water, Bheden is more spread.** Across blocks, Theme 6 (Self-sufficient Infrastructure in Village) is usually the largest by planned cost, at 39.4% overall.
- Kalimela differs: Theme 4 (Water Sufficient Village) is Rs 3.99 crore (52.1%) of planned cost, ahead of Theme 6 at Rs 2.27 crore (29.7%). Theme 4 also leads Kalimela's voucher-linked spending at Rs 65.19 lakh (37.1%), whereas Theme 6 leads in the blocks taken together at 40.8%.
- Bheden has no theme above half. Theme 6 is Rs 2.35 crore (32.6%), Theme 4 Rs 1.89 crore (26.2%) and Theme 5 (Clean and Green Village) Rs 1.32 crore (18.3%).

Bheden's tied grants for approved-but-not-started work also differ from most blocks. For works meant for the general public, Activity Approved is the largest status at Rs 78.72 lakh (72.0%), while WORK ONGOING leads in most blocks. Its top focus areas for approved activities are Sanitation (Rs 34.50 lakh, 40.7%) and Roads (Rs 30.00 lakh, 35.4%). In 15 of 16 blocks the top two are Drinking water and Sanitation. Bheden's top two themes for tied grants are Theme 5 and Theme 6, where most blocks have Theme 4 and Theme 5. Among activities in the "Uncategorised" asset category, Bheden's technical approvals lean to Theme 4 (4 of 6, 66.7%) and Drinking water. Most blocks show Unmapped theme and Administrative & Technical Support on top. These counts are small.

**Standing within their own groups.** Kalimela is the largest block on activities completed and expected beneficiaries in 2 of 3 tied/untied grant groups, and on activities completed in 4 of 6 fiscal years. It is not the largest on money. Its sanctioned amount is Rs 2.08 crore (7.2%), against Rs 4.06 crore (14.1%) in Bhubaneswar. Its tied grant planned is Rs 92.28 lakh (5.2%), against Rs 2.13 crore (12.1%) in Bhubaneswar.

Bheden is the largest block in Bargarh district by planned cost, at Rs 7.22 crore (47.6%) against Barpali's Rs 5.49 crore (36.2%). Among BDO-sanctioned work in mixed-composition panchayats, it is one of the two smallest blocks on 14 of 18 measures. Its planned cost there is Rs 40.15 lakh (10.0%), against Barpali's Rs 2.04 crore (50.6%).

**Where to look.** Both blocks have large plans and low spending relative to plan, and many uncosted activities. Reviews could start with reconciling the Kalimela and Bheden activities that have no cost attached. Both blocks' work classified as "unknown" in output type or type of work could also be checked. For Bheden specifically, the approved-but-not-started tied-grant works for general public use deserve a look. All figures describe the 20-GP sample only.

*Broadest 'differs ... instead' lines round 1 did not pick:*

- Output type: in most GPs the top two are Code 101 and Code 105 (maintenance works); in Kalimela GP (same activities as Kalimela block; Malkangiri district), Code 101 and Code 104 (unknown work type) instead. Holds on 13 measures, in 15 slices, including all work (18 of 20 GPs).
- Type of work: in most GPs the top two are Maintenance and New/Fresh; in Kalimela GP (same activities as Kalimela block; Malkangiri district), New/Fresh and Unknown instead. Holds on 12 measures, in 4 slices, including all work (14 of 20 GPs).
- LSDG theme: in most GPs the top is Theme 6 - Self-sufficient Infrastructure in Village; in Kalimela GP (same activities as Kalimela block; Malkangiri district), Theme 4 - Water Sufficient Village instead. Holds on 2 measures, in 8 slices, including all work (18 of 20 GPs).
- LSDG theme: in most GPs the top is Unmapped theme; in Bheden GP (same activities as Bheden block), Theme 4 - Water Sufficient Village instead. Holds on 8 measures, in 1 slice, including asset category: Uncategorised (14 of 20 GPs).
- Focus area: in most GPs the top is Administrative & Technical Support; in Bheden GP (same activities as Bheden block), Drinking water instead. Holds on 8 measures, in 1 slice, including asset category: Uncategorised (14 of 20 GPs).

### OPN-03: Is drinking water getting its share of the money?

**Arm A, today's search (held judge picks)** *(lost on the number check after 2 tries: the officer would see the plain sentences instead; this is the writer's last try)*

**Short answer:** In the sample, drinking water gets most of the money in the water theme. The larger question for review is the gap between what was planned and what has been spent.

**Drinking water dominates the money.** Within the Water Sufficient Village theme, drinking water holds 87.7% of the 1,575 activities. Its share of money is similar or higher at most stages:
- Planned cost: 86.6% (Rs 17.40 crore of Rs 20.09 crore).
- Tied grant planned: 99.6% (Rs 8.42 crore of Rs 8.45 crore).
- Sanctioned amount: 95.7% (Rs 7.70 crore of Rs 8.05 crore).
- Spending: 95.8% (Rs 7.92 crore of Rs 8.27 crore).

The exception is untied grant planned, where drinking water has 77.2% (Rs 8.98 crore), and Water Conservation has Rs 2.65 crore. Elsewhere in the sample, drinking water and Sanitation lead in tied grant planned in 19 of 20 Gram Panchayats. The exception is Bheden, where Roads and Sanitation lead. Drinking water also has the highest voucher-linked spending across all social composition groups. Drinking water and Sanitation lead voucher-linked spending in 5 of 6 fiscal years, with 2025-2026 showing a different pattern.

**The gap is between plan and spending.** Spending in the water theme is Rs 13.11 crore below plan, and drinking water accounts for 81.5% of that shortfall (Rs 10.69 crore). Drinking water's spending-to-plan ratio is 38.6%. Across all social composition groups, drinking water and Sanitation are the lowest in spending measured against plan.

The gap against sanctions is much smaller. Spending is Rs 1.39 crore below sanction, with drinking water at Rs 1.31 crore (94.1%) of it. Its spending-to-sanction ratio is 83.0%. These findings describe the size of the gaps, not their reasons.

**Where the plan shortfall sits.** Across the 20 Gram Panchayats, the Rs 10.69 crore drinking water shortfall against plan is spread without one standing out. Kalimela is the largest at 29.3% (Rs 3.13 crore), followed by Boipariguda at 11.8% (Rs 1.26 crore). The remaining 18 together account for Rs 6.30 crore. Kalimela holds 12.0% of the 1,381 activities behind these totals, and its ratio is 16.3%.

**Where to look.** Planning and sanctioning appear to favour drinking water. Review attention is better spent on why spending falls so far below plan, starting with Kalimela and Boipariguda, and on the 2025-2026 voucher pattern. These figures describe a 20-Gram-Panchayat sample, not the state.

**Arm B, new search (20 fact lines picked by round 1)**

**Short answer:** In this 20-Gram-Panchayat sample, drinking water has the largest share of planned cost, but Sanitation is close behind and ahead on tied-grant planning. Percentages describe the sample, not the state.

**Overall share.** Drinking water accounts for Rs 17.40 crore (22.5%) of planned cost, ahead of Sanitation at Rs 13.28 crore (17.2%). Drinking water and Sanitation are the top two focus areas in 14 of 22 measures, and in all 6 fiscal years on several measures. For tied-grant planning, they are the top two in all 20 GPs, all 16 blocks and all 9 districts. The same holds across all social composition groups and population-size bands.

**Where the lead is narrower.** On tied-grant planning, Sanitation (Rs 8.82 crore, 49.9%) is slightly ahead of Drinking water (Rs 8.42 crore, 47.7%). The shared top-two pattern also weakens on other measures. For approvals and ongoing works, it holds in 7 of 9 districts, 11 or 12 of 16 blocks and 13 of 20 GPs. Khordha, Cuttack, Sundargarh, Kandhamal, Rayagada and one more district show a different pattern in some findings. Sanitation is the largest focus area for planned money on abandoned works in 3 of 4 "who the work is for" groups.

**How drinking-water money is made up.** Within drinking water, tied grants account for Rs 6.08 crore (78.6%) of planned cost, against Rs 1.58 crore (20.4%) untied. By scheme, XV Finance Commission accounts for Rs 6.70 crore (86.6%) and the 5th State Finance Commission for Rs 95.65 lakh (12.4%). On the fund-component view, Devolution of Fund is Rs 95.65 lakh (12.4%) and the untied Basic Grant Rs 61.95 lakh (8.0%).

**Status and type of work.** Drinking-water planned cost is Rs 8.55 crore (49.1%) in "Activity Approved", Rs 7.77 crore (44.6%) in "Work Ongoing" and Rs 95.43 lakh (5.5%) in "Work Abandoned". By type, New/Fresh work is Rs 11.51 crore (66.2%) and Maintenance Rs 5.01 crore (28.8%). Within maintenance works, drinking water (Rs 5.01 crore, 22.3%) is just behind "Maintenance of community system" (Rs 5.23 crore, 23.3%).

**A local exception to check.** In Ganjam, under the Devolution of Fund component, drinking water has only Rs 2.89 lakh (2.3%), against Rs 23.19 lakh (18.2%) for Maintenance of community system.


## What went wrong or surprised

1. **The number check fails almost every Sonnet answer.**
   - What fails: figures with no tag in their sentence, mostly bullet points and run-on summaries. One example: "- Spending is Rs 1.76 crore, 23.0% of planned cost and the 4th lowest of 16 blocks." carries no tag.
   - The check is right to fail them. The live writer prompt was tuned on gpt-6.2-sol, and Sonnet 5.5 doesn't follow its "tag every figure" rule well enough.
   - Both arms suffer equally, so the nuance comparison holds. But no Sonnet answer of this kind could be shown to an officer today.
2. **Round 1 often passes over the headline lines.**
   - Of the 10 broadest "does X instead" lines per question, it skipped 128 of 212. For GEO-18 (Laxmipur) it skipped all 10.
   - It picked 171 "inside" lines, 148 "differs ... instead", 86 other "differs" and 75 "leads".
   - For L06 it picked 12 "inside" lines, and left out the district- and block-level output-type lines. The writer still wrote the output-type point, from a GP-level line it did pick.
3. **The new arm loses the stored breakdowns.** Today's held picks for OPN-03, OPN-01 and T13 lean on breakdown records ("drinking water's share of the shortfall"). Fact lines hold only mined patterns. On OPN-03 the new arm talks about shares of the money but not about the gap between plan and spending, which today's arm does.
4. **One run per question is noisy.**
   - GEO-12 and GEO-24 name the same activities and got identical inputs, yet arm B kept 8 groups on one and 21 on the other.
   - GEO-20 and GEO-26 are also twins: 2 groups against 14.
   - Differences of a few groups on one question mean little; the 228 against 25 total does.
5. **Twins in the sample.**
   - Kalimela GP, Kalimela block and Malkangiri district are the same activities.
   - Haldikudar GP = Lahunipara block; Sharagada GP = Sheragada block; Hirlipali GP = Attabira block; Kandhamal district = Dutimendi GP = Khajuripada block; Khordha district = Bhubaneswar block.
   - Each fact line from a twin says so ("in Malkangiri district (same activities as Kalimela GP; Kalimela block)"). The writer generally used it correctly.
6. **Sonnet counts tokens about 1.5 times higher than the service's counter** on these texts. The PM's size estimate (168,000) was in the service's units and also low: the real figure is 304,579.

## What in the brief was wrong or unclear

1. **T1 step 2 named places only.** I applied the "no rows in the slice" rule to every compared column. The fault is the same: a sector compared inside a theme has the same problem. It removed 4,173 more.
2. **A3's first form was not in T1.** That form is a member with rows but no data for the measure: Chikilli has no sanction record at all. I built it as an option; it was not used in the test. It would remove 14,070 more odd ones out, 948 of them Chikilli's, and halve Chikilli's facts (373 to 194).
3. **Revision 1's "every card, uncapped" could not run.** A card is a story across all places. For Kalimela, the 280 cards that mention it hold 1.67 million tokens.
4. **"Rests on the same findings" (T4, two-name questions)** gives 2 pairs if it means identical finding sets, and the PM's 32 if it means shared findings. I used shared. No "inside" line was dropped in the three two-name questions, because the overlapping pairs were all "differs" or "leads" on both sides.
5. **Top, bottom and even** were kept in the keys of "differs" and "inside" lines too, not only "leads". "A is the largest" and "A is the smallest" are not the same fact. It changed no count in the Kalimela check.
6. **Arm A's eight records.** With a place sheet the service hands the writer at most 8 insights (`PROFILE_INSIGHT_CAP`). Arm A therefore wrote from 8 of its 15 to 20 held picks, as the service would. Arm B's limit was raised to 20 in the test process, so all picks reached the writer.
7. **Figures for "inside" lines:** the named place's split and "the whole compared group taken together" are the same rows, so one block is given.
8. **Figures for "leads" lines:** where the named member is not the largest on the measure shown, the line says "largest other", not "next largest". Example: Kalimela block's sanctioned amount is Rs 2.08 crore, and Bhubaneswar's Rs 4.06 crore.

## How it was run

- **`run_writer_trial.py` was not edited.** A wrapper (`run_arm.py`) swaps, for its own process only:
  - the model call, for a Sonnet 5.5 stand-in (`sonnet.py`);
  - the prompt limit, to 32,000;
  - for arm B, the held picks, for the fact-line records, with the insight limit at 20.
- **The key** was read from the Drive folder's `Insights\.env` into the process only. It is in no file.
- **No server-side fallback to another model was used,** so that every call stayed on Sonnet 5.5. No call was refused.

## Files

**Here (not committed):**

- this report;
- `handoffs/WPD20_new_search_test/scripts/` (13 scripts, no findings inside);
- `handoffs/WPD20_new_search_test/WPD20_counts.json` (counts only).

**Local only, in `C:\dev\odisha-d19\local_only\wpd20\`:**

- the cleaned findings, cards, index and fact lines;
- round 1's picks;
- arm B's records;
- every writer run (`writer_trials/`);
- the call log with every prompt (`llm_log.jsonl`);
- the full measures, with every left-out line (`t6_all.json`).

## Decisions for the operator

1. **The number check on Sonnet.** Either tune the writer prompt for Sonnet (a writer test like the earlier ones), keep gpt-6.2-sol as the writer, or loosen how the check treats bullet lists. Until then, Sonnet answers would almost all fall back.
2. **Round 1's priorities.** It passed over more than half of the broadest odd-one-out lines. You said picker rules come later. This report is the evidence for that stage.
3. **Stored breakdowns.** Should the new search also fetch breakdown records for the named names? They are what answered OPN-03 well today.
4. **A3's first form** (no data for the measure). Apply it in the next build or not?
