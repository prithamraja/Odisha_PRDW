# Writer test: p-dsflash-none

Run 2026-11-25T11:26:37 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4.1-flash-1017 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 0 |
| Answers lost (plain sentences shown instead) | 3 (3 on 2_numerals_cited, 1 on 1_ids_known) |
| Passed on the first try | 0 |
| Writer calls | 6 |
| Seconds per answer, middle | 16.3 |
| Findings used, of those handed (middle) | None of None |
| Words per answer, middle | None |
| Words per answer, most | None |
| Sentences per answer, middle | None |
| Words per sentence, middle | None |
| Sentences over 25 words | 0% |
| Figures per answer, middle | None |
| Figures per sentence, middle | None |
| Sentences with more than 2 figures | 0% |
| Share of the handed figures that appear, middle | - |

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

- used 12 of 12 findings, 439 words, 14 sentences, 31.4 words per sentence, 29 figures, 39% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

On the expenditure question, the sample does not show any block dominating spending. Across six different views — planned-activity spending in 2020-2021, 2021-2022 and the monthly money flows, report-card spending by year, and spending measured against plan — the totals are spread across 16 blocks without a single standout, and in each case the largest share is modest: Rangeilunda at 38.4% (Rs 16.28 lakh) in 2020-2021; Barpali at 18.3% (Rs 76.26 lakh) in 2021-2022; Bhubaneswar at 13.6% (Rs 3.26 crore) in the monthly money flows; Bhubaneswar at 13.1% (Rs 3.33 crore) in the report card by year; and Rangeilunda at 17.5% (Rs 9.11 crore below plan) on spending measured against plan. In each of these breakdowns the remaining blocks together account for the bulk of the total. The recorded pattern is that a block's total tends to grow with how much of the work it holds, rather than pointing to a small set of high-spending blocks.

Where blocks do draw attention is in consistency across measures rather than in any single large total. Bheden has the highest values on most measures (6 of 9), with the exceptions being planned-activity spending, sanction records and sanctioned amount, where Barpali leads. Bhubaneswar and Rangeilunda lead on several measures (5 of 9), with payment_amount_mean led by Rangeilunda and Tangi Choudwar and no clear pattern on receipt_amount_mean. Bhubaneswar also has the highest cashbook money paid out in most fiscal years (4 of 6), with no clear pattern in 2024-2025 and a different pattern in 2025-2026.

Two further observations bear on how spending records should be read. In most blocks (14 of 16), WORK ONGOING accounts for the majority of voucher-linked spending among activity status values, with Boipariguda and Laxmipur showing no clear pattern. And planned-activity spending is increasing over calendar quarter in most blocks (9 of 16), with Barpali, Bheden, Rangeilunda and 4 others showing a different pattern. Separately, spending measured against plan and spending measured against sanction are each spread evenly across fund components and types of work in nearly all blocks — uneven only in Khallikote for fund components, and in Khallikote and Laxmipur for type of work; these describe how totals are spread, not how much any one block spends.

For review, the practical pointers are therefore not "which block spends most" but which records to reconcile: the concentration of voucher-linked spending under WORK ONGOING in most blocks, the different quarterly patterns in Barpali, Bheden and Rangeilunda, and the blocks that lead consistently across measures — Bheden, Bhubaneswar and Rangeilunda, and Bhubaneswar's cashbook payments. These are sample-level observations across 16 blocks and do not by themselves establish why any pattern occurs.

What the officer sees instead:

```
- Within fiscal year 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh across 16 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 38.4% (Rs 16.28 lakh), then Barpali at 25.7% (Rs 10.91 lakh). The remaining 14 together account for Rs 15.24 lakh. For size: Rangeilunda holds 8.7% of the 1,418 vouchers behind these totals, against 38.4% of spending linked to a planned activity -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Gram Panchayat Report Card by Year, spending totals Rs 25.35 crore across 16 blocks. It is spread across them without one standing out: the largest is Bhubaneswar at 13.1% (Rs 3.33 crore), then Rangeilunda at 10.8% (Rs 2.73 crore). The remaining 14 together account for Rs 19.29 crore. For size: Bhubaneswar holds 10.4% of the 12,704 activities behind these totals, against 13.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2021-2022, spending linked to a planned activity totals Rs 4.16 crore across 16 blocks. It is spread across them without one standing out: the largest is Barpali at 18.3% (Rs 76.26 lakh), then Rangeilunda at 11.1% (Rs 46.15 lakh). The remaining 14 together account for Rs 2.93 crore. For size: Barpali holds 4.3% of the 1,318 vouchers behind these totals, against 18.3% of spending linked to a planned activity -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Gram Panchayat Profile - Who Lives There and What They Have, spending measured against plan totals Rs 51.96 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 17.5% (Rs 9.11 crore below plan), then Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 14 together account for Rs 36.96 crore below plan. For size: Rangeilunda holds 9.2% of the 12,704 activities behind these totals, against 17.5% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, spending linked to a planned activity totals Rs 24.00 crore across 16 blocks. It is spread across them without one standing out: the largest is Bhubaneswar at 13.6% (Rs 3.26 crore), then Rangeilunda at 10.7% (Rs 2.57 crore). The remaining 14 together account for Rs 18.16 crore. For size: Bhubaneswar holds 25.0% of the 8,529 vouchers behind these totals, against 13.6% of spending linked to a planned activity -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all blocks (15/16), spending measured against plan is spread evenly across fund component values -- it belongs to all of them and no single fund component accounts for it. Uneven only in: Khallikote (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (9/16), spending linked to a planned activity is increasing over calendar quarter. Exceptions: Barpali (different pattern); Bheden (different pattern); Rangeilunda (different pattern) and 4 others
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (14/16), WORK ONGOING accounts for the majority of voucher-linked spending among activity status values. Exception: Boipariguda (no clear pattern); Laxmipur (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most measures (6/9), Bheden has the highest several measures among blocks. Exception: spending linked to a planned activity (Barpali has the highest several measures among blocks); sanction records (Barpali has the highest several measures among blocks); sanctioned amount (Barpali has the highest several measures among blocks)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most measures (5/9), Bhubaneswar and Rangeilunda lead in several measures among blocks. Exceptions: payment_amount_mean (Rangeilunda and Tangi Choudwar lead in several measures among blocks); receipt_amount_mean (no clear pattern); sanction records (different pattern) and 1 others
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (4/6), Bhubaneswar has the highest cashbook money paid out among blocks. Exception: 2024-2025 (no clear pattern); 2025-2026 (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (14/16), spending measured against sanction is spread evenly across type of work values -- it belongs to all of them and no single type of work accounts for it. Uneven only in: Khallikote (not evenly spread); Laxmipur (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### L06 - What should I know about Kalimela?

- used 8 of 8 findings, 1083 words, 35 sentences, 30.9 words per sentence, 180 figures, 85% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (37 of 61): A1, A3, A6, A7, A5, J, B, B, B, B, B, B, A2, C, C, C, C, C, C, C, C, F1, F2, A4, D, DS, DS, DS, D, H2, E1, E2, E3, E5, G1, G3, E4

Kalimela block presents a picture of high planning ambition against weak execution and incomplete records. It has 852 planned activities, the 5th most of 16 blocks against a middle value of 712, and a planned cost of Rs 7.65 crore, the 2nd highest of 16 blocks against a middle value of Rs 4.48 crore. Yet spending is 23.0% of planned cost, the 4th lowest of 16 blocks against a middle value of 36.6%, leaving spending Rs 5.90 crore below plan. The block spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks against a middle value of Rs 1.40 crore. All of this sits within a single Gram Panchayat in the data: Kalimela Gram Panchayat records 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.

The spending shortfall is heavily concentrated in recent years. In 2023-2024 there were 335 activities (196 with no cost), Rs 2.62 crore planned and Rs 28.94 lakh spent, 11.1% of the plan. In 2024-2025 there were 268 activities (72 with no cost), Rs 3.00 crore planned and Rs 31.60 lakh spent, 10.5% of the plan. In 2025-2026 there were 169 activities (124 with no cost), Rs 58.60 lakh planned and Rs 11.20 lakh spent, 19.1% of the plan. Earlier years were closer to plan: 20 activities with Rs 44.90 lakh planned and Rs 42.01 lakh spent, 93.6% of the plan in 2020-2021; 32 activities with Rs 64.43 lakh planned and Rs 33.21 lakh spent, 51.5% of the plan in 2021-2022; and 28 activities with Rs 35.77 lakh planned and Rs 28.84 lakh spent, 80.6% of the plan in 2022-2023. A large share of activities carries no cost at all: 392 of them (46.0%) have no cost attached.

Thematic spending is lopsided by sector. Drinking water accounts for 166 activities, Rs 3.74 crore planned and Rs 60.98 lakh spent; land improvement for 57 activities and Rs 73.95 lakh planned with nothing spent; and poverty alleviation for 114 activities and Rs 37.09 lakh planned with nothing spent — the latter cited here only as recorded in the sector listing. Several smaller sectors also show nil spending against a plan: public distribution system (5 activities, Rs 3.00 lakh planned) and social welfare (20 activities, Rs 68,500 planned). By contrast, maintenance of community system shows 100 activities, Rs 62.03 lakh planned and Rs 11.54 lakh spent; sanitation 118 activities, Rs 52.89 lakh planned and Rs 33.62 lakh spent; roads 27 activities, Rs 52.19 lakh planned and Rs 19.72 lakh spent; and education 42 activities, Rs 29.23 lakh planned and Rs 13.21 lakh spent. The breakdown of planned cost across focus areas is spread rather than dominated by one: Drinking water is largest at 48.8% (Rs 3.74 crore), then Land improvement at 9.7% (Rs 73.95 lakh), with the remaining 22 together accounting for Rs 3.18 crore. On the spending side, the general component totals Rs 2.07 crore across 24 focus area values, the largest being Drinking water at 34.3% (Rs 70.85 lakh) and Sanitation at 20.0% (Rs 41.40 lakh), with the remaining 22 together accounting for Rs 94.29 lakh. Tied grant planned of Rs 92.28 lakh is split almost entirely between Sanitation at 50.5% (Rs 46.59 lakh) and Drinking water at 49.5% (Rs 45.69 lakh), with the remaining 22 accounting for Rs 0.

Record incompleteness runs through the planning and payment data. Of the planned cost, 684 rows carry no scheme on file, counted as (not recorded) and accounting for 72.7% of planned cost (Rs 5.57 crore); the same number of rows carry no fund component on file, accounting for 80.3% of activities (684 activities). By asset category, Uncategorised is the largest at 28.0% of planned cost (Rs 2.14 crore) and holds 57.5% of the 852 activities. On approvals, 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks against a middle value of 104, and 168 activities have a technical approval on file; Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks against a middle value of Rs 1.51 crore. Approvals on file are recorded as BDO 91, Sarpanch 72, Engineer 3, all others 2, and by source as XV Finance Commission 125 approvals with Rs 1.39 crore sanctioned, 5TH STATE FINANCE COMMISSION 41 approvals with Rs 66.21 lakh sanctioned, and Own Funds 2 approvals with Rs 2.74 lakh sanctioned. Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%). 49 activities have no LSDG theme mapped, with planned cost of Rs 34.90 lakh; expected beneficiaries total 8,820 people across 7 LSDG theme values, the largest being Theme 1 - Poverty Free and Enhanced Livelihoods Village at 45.1% (3,978 people), then Theme 6 - Self-sufficient Infrastructure in Village at 15.5% (1,367 people), with the remaining 5 together accounting for 3,475 people. Spending on the general component is concentrated in activity type: Public Works accounts for 100.0% of it (Rs 2.06 crore), with Beneficiary Oriented Programmes accounting for Rs 5,000.

Works status and financial records warrant reconciliation. 154 works are marked ongoing, the 5th most of 16 blocks against a middle value of 104, while 13 works are marked completed, out of 17 in the whole sample. 22 works are marked abandoned, with Rs 2.72 lakh planned on them, and 21 of them were planned in 2024-2025. 55 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 89.63 lakh of their Rs 1.04 crore planned cost spent (86.0%). The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, while 33.3% of payments are linked to a planned activity, the 6th lowest of 16 blocks against a middle value of 46.5%. Photo evidence exists for 129 activities (553 uploads), the 5th most of 16 blocks against a middle value of 83.

The upshot for review: Kalimela's high plan value against low spending is not evenly spread — it clusters in 2023-2024, 2024-2025 and 2025-2026, in sectors with nil spending such as land improvement and poverty alleviation, and alongside large volumes of activities without cost, scheme or fund component on file and with only partial payment linkage to planned activity. The block also carries a stock of long-running ongoing works and a small set of abandoned works mostly planned in 2024-2025. These are records to reconcile and practices to check at the next review; the data do not establish why these patterns arise.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- 392 of them (46.0%) have no cost attached.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Public distribution system: 5 activities and Rs 3.00 lakh planned, with nothing spent.
- Social welfare: 20 activities and Rs 68,500 planned, with nothing spent.
- Maintenance of community system: 100 activities, Rs 62.03 lakh planned, Rs 11.54 lakh spent.
- Sanitation: 118 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Roads: 27 activities, Rs 52.19 lakh planned, Rs 19.72 lakh spent.
- Education: 42 activities, Rs 29.23 lakh planned, Rs 13.21 lakh spent.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 41 approvals, Rs 66.21 lakh sanctioned.
- Own Funds: 2 approvals, Rs 2.74 lakh sanctioned.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.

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

- used 7 of 8 findings, 379 words, 15 sentences, 25.3 words per sentence, 48 figures, 64% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A3, A5, A6, A7, A4, A2, A1, A3, A5, A6, A7, A4, A2

Kalimela and Bheden are closely comparable in scale, and both carry a sizeable gap between what was planned and what has been spent. Kalimela has 852 planned activities and Bheden 838; within the six-Gram-Panchayat group recorded as "panchayat bhawan No," Kalimela accounts for 852 activities (22.9% of the 3,721 total) and Bheden 838 (22.5%). Planned cost is Rs 7.65 crore in Kalimela and Rs 7.22 crore in Bheden, together the largest and second-largest shares of the group's Rs 22.92 crore planned cost, at 33.4% and 31.5% respectively.

The shared pattern is a wide planning-to-spending gap. Kalimela has spent Rs 1.76 crore, or 23.0% of planned cost, and Bheden Rs 1.62 crore, or 22.4%. In absolute terms Kalimela's spending is Rs 5.90 crore below plan and Bheden's Rs 5.60 crore below plan; these two account for 38.7% and 36.7% of the group's Rs 15.24 crore shortfall against plan. Sanctioned amounts for activities with an approval on file are Rs 2.08 crore in Kalimela and Rs 1.76 crore in Bheden, and recorded spending is Rs 1.76 crore and Rs 1.62 crore respectively. Because the two blocks hold the largest share of the group's work, their gaps dominate the group totals; the figures are a breakdown of recorded totals, not evidence of why spending lags.

A second pattern is incomplete cost recording. A large share of planned activities carry no cost: 392 of Kalimela's 852 (46.0%) and 466 of Bheden's 838 (55.6%). In the group, activities planned with a cost number 1,759, of which Kalimela holds 460 (26.2%) and Bheden 372 (21.1%). This matters because costed activity counts do not track the blocks' overall activity shares — Kalimela holds 22.9% of the group's 3,721 activities but 26.2% of costed activities, while Bheden holds 22.5% of activities but 21.1% of costed ones. The recorded figures suggest Bheden's planning records are less complete on cost than Kalimela's, which is worth checking at review; it does not establish why.

For context, Kalimela's reported population is 10,681 (31.0% of the group's 34,462) and Bheden's 9,005 (26.1%), and general-component spending is Rs 2.07 crore in Kalimela and Rs 1.72 crore in Bheden. The blocks are similar in scale; the actionable difference is the higher share of uncosted activities in Bheden, alongside the wide planning-to-spending gaps in both.

What the officer sees instead:

```
This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- 392 of them (46.0%) have no cost attached.

Bheden block
- Bheden block has 838 planned activities, the 6th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.22 crore, the 3rd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.62 crore on planned activities, the 7th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.4% of the planned cost, the 2nd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.60 crore below plan.
- Rs 1.76 crore has been sanctioned for the activities with an approval on file, the 7th highest of 16 blocks. The middle value is Rs 1.51 crore.
- 466 of them (55.6%) have no cost attached.

- Within panchayat bhawan No, spending totals Rs 7.68 crore across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 22.9% (Rs 1.76 crore), then Bheden at 21.1% (Rs 1.62 crore). The remaining 4 together account for Rs 4.30 crore. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 22.9% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, planned cost totals Rs 22.92 crore across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 33.4% (Rs 7.65 crore), then Bheden at 31.5% (Rs 7.22 crore). The remaining 4 together account for Rs 8.05 crore. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 33.4% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, spending measured against plan totals Rs 15.24 crore below plan across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 38.7% (Rs 5.90 crore below plan), then Bheden at 36.7% (Rs 5.60 crore below plan). The remaining 4 together account for Rs 3.75 crore below plan. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 38.7% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, activities planned with a cost totals 1,759 activities across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 26.2% (460 activities), then Bheden at 21.1% (372 activities). The remaining 4 together account for 927 activities. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 26.2% of activities planned with a cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, reported population totals 34,462 people across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 31.0% (10,681 people), then Bheden at 26.1% (9,005 people). The remaining 4 together account for 14,776 people. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 31.0% of reported population -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, sanctioned amount totals Rs 8.88 crore across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 23.4% (Rs 2.08 crore), then Bheden at 19.8% (Rs 1.76 crore). The remaining 4 together account for Rs 5.05 crore. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 23.4% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, spending, general component totals Rs 8.53 crore across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 24.2% (Rs 2.07 crore), then Bheden at 20.2% (Rs 1.72 crore). The remaining 4 together account for Rs 4.75 crore. For size: Kalimela holds 22.9% of the 3,721 activities behind these totals, against 24.2% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within panchayat bhawan No, activities planned totals 3,721 activities across 6 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 22.9% (852 activities), then Bheden at 22.5% (838 activities). The remaining 4 together account for 2,031 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```
