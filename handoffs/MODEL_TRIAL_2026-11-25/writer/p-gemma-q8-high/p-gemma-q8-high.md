# Writer test: p-gemma-q8-high

Run 2026-11-25T12:46:24 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | google/gemma-4-31b-it |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 2 |
| Answers lost (plain sentences shown instead) | 1 (1 on 1_ids_known) |
| Passed on the first try | 1 |
| Writer calls | 5 |
| Seconds per answer, middle | 80.9 |
| Findings used, of those handed (middle) | 6.5 of 10.0 |
| Words per answer, middle | 224.5 |
| Words per answer, most | 309 |
| Sentences per answer, middle | 11.5 |
| Words per sentence, middle | 18.9 |
| Sentences over 25 words | 26% |
| Figures per answer, middle | 31.0 |
| Figures per sentence, middle | 2.5 |
| Sentences with more than 2 figures | 44% |
| Share of the handed figures that appear, middle | 50% |

## The instructions the writer was given

```
Turn the analytical findings below into clear, concise prose for a senior government official.

Do not rewrite each finding separately. Identify overlapping or repeated findings, consolidate them into a small number of underlying patterns, and explain those patterns as a coherent narrative. It is very important that you do not make causal claims - none of our data can be used to determine causality. Do not fabricate or overstate data.

Preserve important numbers and exceptions where useful. Ignore ranking metadata such as "not in the ranked shortlist." Avoid database-style language and do not infer causes that are not supported by the findings.

After every figure and every claim, tag the finding it comes from with its id in square brackets, exactly as given, e.g. [1-00235]. A sentence drawing on two findings carries both tags.

Use figures exactly as they appear in the findings. Do not compute new numbers — no percentages, sums, or differences that are not stated in a finding.

Return only the finished prose.
```

## The answers

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 309 words, 14 sentences, 22.1 words per sentence, 44 figures, 67% of the handed figures, 2 tries

Expenditure patterns across the 16 blocks vary by reporting source and period. In the Gram Panchayat Report Card by Year, total spending was Rs 25.35 crore, with Bhubaneswar accounting for 13.1% (Rs 3.33 crore) and Rangeilunda 10.8% (Rs 2.73 crore). Monthly Money Flows show total spending linked to planned activities at Rs 24.00 crore, led by Bhubaneswar at 13.6% (Rs 3.26 crore) and Rangeilunda at 10.7% (Rs 2.57 crore). For fiscal year 2021-2022, spending linked to planned activities totaled Rs 4.16 crore, with Barpali highest at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh). In fiscal year 2020-2021, this spending was Rs 42.43 lakh, with Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh).

Several blocks consistently appear in high-value measures. Bhubaneswar and Rangeilunda lead in several measures across 5/9 categories, and Bhubaneswar had the highest cashbook money paid out across 4/6 fiscal years. Bheden shows the highest several measures among blocks in 6/9 categories, while Barpali holds the highest several measures for sanctioned amount, sanction records, and spending linked to a planned activity. Regarding planning gaps, spending measured against plan was Rs 51.96 crore below plan across 16 blocks, with the largest gaps in Rangeilunda at 17.5% (Rs 9.11 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan).

General operational patterns are similar across most blocks. "WORK ONGOING" accounts for the majority of voucher-linked spending in 14/16 blocks, except in Boipariguda and Laxmipur. Spending measured against sanction is spread evenly across type of work in 14/16 blocks, with exceptions in Khallikote and Laxmipur. Similarly, spending measured against plan is spread evenly across fund component values in 15/16 blocks, with Khallikote being the only exception. Finally, spending linked to planned activity increased over calendar quarters in 9/16 blocks, though this pattern differed in Barpali, Bheden, Rangeilunda, and 4 others.

### L06 - What should I know about Kalimela?

- used 7 of 8 findings, 367 words, 24 sentences, 15.3 words per sentence, 66 figures, 48% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (21 of 61): A1, A3, A5, A6, A7, B, B, B, B, B, B, A2, F1, D, A4, E1, E2, E3, E5, G1, G3

Kalimela block has 852 planned activities with a planned cost of Rs 7.65 crore. Total spending on these activities is Rs 1.76 crore, which is 23.0% of the planned cost and Rs 5.90 crore below plan.

Spending relative to planning has declined over the last few years. In 2020-2021, 93.6% of the plan (Rs 42.01 lakh of Rs 44.90 lakh) was spent. This was 51.5% in 2021-2022 and 80.6% in 2022-2023. For 2023-2024, spending was 11.1% (Rs 28.94 lakh of Rs 2.62 crore), and in 2024-2025, it was 10.5% (Rs 31.60 lakh of Rs 3.00 crore). For 2025-2026, spending is 19.1% (Rs 11.20 lakh of Rs 58.60 lakh).

Drinking water is the primary focus of both planning and expenditure. It accounts for 48.8% (Rs 3.74 crore) of planned costs and 34.3% (Rs 70.85 lakh) of general component spending. Other significant planned expenditure includes land improvement at 9.7% (Rs 73.95 lakh). Sanitation represents 20.0% (Rs 41.40 lakh) of general spending. Tied grants totaling Rs 92.28 lakh are allocated only to sanitation (50.5%, Rs 46.59 lakh) and drinking water (49.5%, Rs 45.69 lakh). Nearly all general spending, 100.0% (Rs 2.06 crore), is categorized as Public Works.

There are significant gaps in the documentation of activities. 392 planned activities (46.0%) have no cost attached. Furthermore, 80.3% of activities (684) have no fund component recorded, and 72.7% of the planned cost (Rs 5.57 crore) has no recorded scheme. Within asset categories, 28.0% (Rs 2.14 crore) are listed as uncategorised.

Regarding approvals and execution, administrative and technical approvals are on file for 168 activities, which is 19.7% of the total activities. These approvals were granted by the BDO (91), Sarpanch (72), and Engineer (3). Rs 2.08 crore has been sanctioned for activities with an approval on file.

Current execution records show 154 ongoing works and 13 completed works. Twenty-two works are marked abandoned with Rs 2.72 lakh planned, 21 of which were planned in 2024-2025. Fifty-five works planned in 2022-2023 or earlier remain ongoing, with 86.0% (Rs 89.63 lakh of Rs 1.04 crore) of their cost spent. The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, but only 33.3% of these payments are linked to a planned activity.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 392 of them (46.0%) have no cost attached.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.

- Within Gram Panchayat Kalimela, spending, general component totals Rs 2.07 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 34.3% (Rs 70.85 lakh), then Sanitation at 20.0% (Rs 41.40 lakh). The remaining 22 together account for Rs 94.29 lakh. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 34.3% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 6 fund component values. It is concentrated: (not recorded) accounts for 80.3% of it (684 activities). The remaining 5 together account for 168 activities. 684 rows carry no fund component on file; they are counted here as (not recorded) and account for 684 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 4 scheme values. It is concentrated: (not recorded) accounts for 72.7% of it (Rs 5.57 crore). The remaining 3 together account for Rs 2.09 crore. 684 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 5.57 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 48.8% (Rs 3.74 crore), then Land improvement at 9.7% (Rs 73.95 lakh). The remaining 22 together account for Rs 3.18 crore. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 48.8% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, expected beneficiaries totals 8,820 people across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 1 - Poverty Free and Enhanced Livelihoods Village at 45.1% (3,978 people), then Theme 6 - Self-sufficient Infrastructure in Village at 15.5% (1,367 people). The remaining 5 together account for 3,475 people. For size: Theme 1 - Poverty Free and Enhanced Livelihoods Village holds 3.1% of the 852 activities behind these totals, against 45.1% of expected beneficiaries -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, spending, general component totals Rs 2.07 crore across 2 activity type values. It is concentrated: Public Works accounts for 100.0% of it (Rs 2.06 crore). The one remaining, Beneficiary Oriented Programmes, accounts for Rs 5,000. For size: Public Works holds 82.3% of the 852 activities behind these totals, against 100.0% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 22 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 28.0% (Rs 2.14 crore), then Water Sources & Structures at 23.9% (Rs 1.83 crore). The remaining 20 together account for Rs 3.68 crore. For size: Uncategorised holds 57.5% of the 852 activities behind these totals, against 28.0% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, tied grant planned totals Rs 92.28 lakh across 24 focus area values. It is spread across them without one standing out: the largest is Sanitation at 50.5% (Rs 46.59 lakh), then Drinking water at 49.5% (Rs 45.69 lakh). The remaining 22 together account for Rs 0. For size: Sanitation holds 13.8% of the 852 activities behind these totals, against 50.5% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### TWO-01 - Compare Kalimela and Bheden

- used 1 of 8 findings, 140 words, 9 sentences, 15.6 words per sentence, 18 figures, 23% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A3, A5, A6, A7, A3, A5, A6, A7, A4, A4, A2, A2

Kalimela block has a reported population of 10,681 and 852 planned activities, while Bheden block has a population of 9,005 and 838 planned activities.

Both blocks show a significant gap between planned costs and actual expenditure. Kalimela’s planned cost is Rs 7.65 crore, with spending at Rs 1.76 crore, which is 23.0% of the plan. This leaves Kalimela Rs 5.90 crore below plan. Similarly, Bheden’s planned cost is Rs 7.22 crore, with spending of Rs 1.62 crore, or 22.4% of the plan, leaving it Rs 5.60 crore below plan. Sanctioned amounts for activities with approval on file are Rs 2.08 crore for Kalimela and Rs 1.76 crore for Bheden.

There are also notable gaps in cost estimation during the planning phase. In Bheden, 466 planned activities (55.6%) have no cost attached. In Kalimela, 392 activities (46.0%) have no cost attached.
