# Writer test: dsflash-low

Run 2026-12-09T16:19:28 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4.1-flash-1017 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 2 |
| Answers lost (plain sentences shown instead) | 1 (1 on 1_ids_known, 1 on 2_numerals_cited) |
| Passed on the first try | 2 |
| Writer calls | 4 |
| Seconds per answer, middle | 45.5 |
| Findings used, of those handed (middle) | 11.0 of 14.0 |
| Words per answer, middle | 434.5 |
| Words per answer, most | 515 |
| Sentences per answer, middle | 10.5 |
| Words per sentence, middle | 41.1 |
| Sentences over 25 words | 76% |
| Figures per answer, middle | 80.0 |
| Figures per sentence, middle | 7.6 |
| Sentences with more than 2 figures | 81% |
| Share of the handed figures that appear, middle | 70% |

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

### L06 - What should I know about Kalimela?

- used 8 of 8 findings, 565 words, 18 sentences, 31.4 words per sentence, 118 figures, 91% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (28 of 61): I4, A1, A3, A5, A6, A7, A2, B, B, B, B, B, B, F1, F2, A4, D, G3, G1, C, C, D, E1, E2, E3, E5, E4, H2

In this 20-GP sample, Kalimela block has one Gram Panchayat in the data, and its record is one of a large plan with a wide plan-to-spending gap: 852 planned activities and Rs 7.65 crore planned cost against Rs 1.76 crore spent, or 23.0% of plan, leaving Rs 5.90 crore below plan. Of those activities, 392 (46.0%) have no cost attached. Recent plan years show low spending alongside many no-cost activities: 2023-2024 had 335 activities (196 no cost), Rs 2.62 crore planned and Rs 28.94 lakh spent (11.1%); 2024-2025 had 268 activities (72 no cost), Rs 3.00 crore planned and Rs 31.60 lakh spent (10.5%); 2025-2026 had 169 activities (124 no cost), Rs 58.60 lakh planned and Rs 11.20 lakh spent (19.1%). Earlier years show higher spending against plan: 2020-2021 93.6%, 2021-2022 51.5%, and 2022-2023 80.6%.

Record completeness and reconciliation are the first practical checks. A large share of the plan is not classified in scheme or fund-component fields: 684 activities (80.3%) have no fund component on file, and 684 entries with no scheme account for Rs 5.57 crore, 72.7% of planned cost. Asset categories are also partly uncategorised: Uncategorised is 28.0% of planned cost (Rs 2.14 crore) and 57.5% of activities, with Water Sources & Structures next at 23.9% (Rs 1.83 crore). Only 168 of 852 activities (19.7%) have administrative approval on file and 168 have technical approval; an activity with no approval on file is not known to be unapproved—the record may simply be missing. Sanctions on file total Rs 2.08 crore, with approvals by BDO 91, Sarpanch 72, Engineer 3, all others 2. Payments show only 33.3% linked to planned activity, while the cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.

Planned cost is spread across 24 focus areas but concentrated: Drinking water is 48.8% (Rs 3.74 crore), Land improvement 9.7% (Rs 73.95 lakh), and the remaining 22 together Rs 3.18 crore; Drinking water holds 19.5% of activities against 48.8% of planned cost. Drinking water has 166 activities with Rs 3.74 crore planned and Rs 60.98 lakh spent; Land improvement has 57 activities and Rs 73.95 lakh planned with nothing spent; Poverty alleviation programme has 114 activities and Rs 37.09 lakh planned with nothing spent. General-component spending is Rs 2.07 crore: Drinking water 34.3% (Rs 70.85 lakh), Sanitation 20.0% (Rs 41.40 lakh), and the other 22 Rs 94.29 lakh; Public Works accounts for 100.0% of that spending (Rs 2.06 crore), with Beneficiary Oriented Programmes at Rs 5,000. Tied grant planned is Rs 92.28 lakh across focus areas—Sanitation 50.5% (Rs 46.59 lakh) and Drinking water 49.5% (Rs 45.69 lakh), with the other 22 at Rs 0; overall, tied grant is 12.1% (Rs 92.28 lakh) and untied grant 87.9% (Rs 6.73 crore).

Implementation records also merit attention: 154 works are marked ongoing, 13 completed out of 17 in the whole sample, and 22 abandoned with Rs 2.72 lakh planned, 21 of them planned in 2024-2025. Among older works, 55 planned in 2022-2023 or earlier are still marked ongoing, with Rs 89.63 lakh of their Rs 1.04 crore planned cost spent (86.0%). Photo evidence exists for 129 activities (553 uploads). Expected beneficiaries total 8,820 across 7 LSDG themes; Theme 1 is 45.1% (3,978 people) while holding 3.1% of activities, Theme 6 is 15.5% (1,367), and the remaining 5 are 3,475; 49 activities have no LSDG theme mapped, with Rs 34.90 lakh planned.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 1 Gram Panchayat in the data.
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- 392 of them (46.0%) have no cost attached.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.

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

### T03 - Where is money planned but not spent?

- used 14 of 20 findings, 354 words, 9 sentences, 39.3 words per sentence, 65 figures, 35% of the handed figures, 1 tries

In this 20-Gram-Panchayat sample, the largest single below-plan location is the office internet and computer “Not ready” group, at Rs 27.80 crore across 10 Gram Panchayats, spread with Kalimela at 21.2% (Rs 5.90 crore below plan) and Bheden at 20.1% (Rs 5.60 crore below plan) the largest. A recurring second location is the Uncategorised asset line, at Rs 18.60 crore below plan across 20 Gram Panchayats, spread with Sharagada at 18.7% (Rs 3.49 crore) and Boipariguda at 16.8% (Rs 3.13 crore) largest; Uncategorised is also the largest line in several individual Gram Panchayats — Bandhpali at Rs 34.71 lakh (17.9%), Barimunda at Rs 22.81 lakh (32.8%), Dutimendi at Rs 91.35 lakh (31.5%), Andhrua at Rs 51.17 lakh (50.1%) and Bheden at Rs 2.09 crore (37.3%).

Among themes and asset classes, Water Sufficient Village has Rs 13.11 crore below plan across 20 Gram Panchayats, spread with Kalimela at 25.5% (Rs 3.34 crore) and Boipariguda at 10.1% (Rs 1.32 crore) largest. Water Sources & Structures nets to Rs 4.34 crore below plan, but the figure is signed: 1 entry adds Rs 2.32 lakh and 19 entries subtract Rs 4.36 crore, with Kalimela the largest single contribution at Rs 1.52 crore below plan (34.7% of the Rs 4.39 crore moving in total). Buildings has Rs 6.06 crore below plan across 20 Gram Panchayats, spread with Bheden at 15.1% (Rs 91.44 lakh) and Chikilli at 13.2% (Rs 79.87 lakh) largest; within Village with Good Governance, Buildings accounts for 68.6% of Rs 2.41 crore below plan (Rs 1.66 crore). Roads has Rs 4.74 crore below plan across 20 Gram Panchayats, spread with Govindapur at 18.5% (Rs 87.72 lakh) and Chikilli at 15.6% (Rs 74.02 lakh) largest. Work Abandoned has Rs 5.64 crore below plan across 18 Gram Panchayats, spread with Sharagada at 21.1% (Rs 1.19 crore) and Bheden at 15.6% (Rs 87.81 lakh) largest.

Some pockets are much more concentrated. Rural housing has Rs 2.23 crore below plan across 20 Gram Panchayats, with Boipariguda accounting for 95.7% (Rs 2.13 crore) and the remaining 19 together Rs 9.50 lakh; as a ratio rather than amount, Boipariguda is 0.0%, while Boipariguda’

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 515 words, 12 sentences, 42.9 words per sentence, 95 figures, 96% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A1, A3, A6, A6, A2, A2, A4, A4, A5, A5, A7, A7

Khordha shows a larger planned portfolio and higher spending as a share of planned cost than Cuttack in this sample. Khordha has 1,316 planned activities, the 4th most of 9 districts, with planned cost of Rs 5.95 crore, the 5th highest of 9; Cuttack has 1,104 planned activities, the 4th fewest of 9, with planned cost of Rs 5.35 crore, the 4th lowest of 9. Both have a similar uncosted-activity share: 546 of Khordha’s activities (41.5%) have no cost attached, and 465 of Cuttack’s (42.1%) have no cost attached. Sanctioned amounts for activities with approval on file are Rs 4.06 crore in Khordha (3rd highest of 9) and Rs 2.33 crore in Cuttack (5th highest of 9); spending on planned activities is Rs 3.33 crore in Khordha (3rd highest) and Rs 2.17 crore in Cuttack (5th highest). Spending is 55.9% of planned cost in Khordha, highest of 9 districts, and 40.5% in Cuttack, 4th highest of 9; both remain below plan, by Rs 2.63 crore in Khordha and Rs 3.18 crore in Cuttack.

At GP level, the recorded spending, planned-cost and planned-linked spending totals are spread across the GPs without one standing out. In Cuttack, Rs 2.17 crore spending is split across 2 Gram Panchayats: Dadhapatna at 57.1% (Rs 1.24 crore) and Govindapur at 42.9% (Rs 92.85 lakh); planned cost of Rs 5.35 crore is Govindapur at 56.2% (Rs 3.00 crore) and Dadhapatna at 43.8% (Rs 2.34 crore); and spending linked to a planned activity totals Rs 2.07 crore, with Dadhapatna at 58.3% (Rs 1.20 crore) and Govindapur at 41.7% (Rs 86.26 lakh). In Khordha, Rs 3.33 crore spending is split across 3 Gram Panchayats: Andhrua at 44.7% (Rs 1.49 crore), Barimunda at 32.3% (Rs 1.08 crore), and Itipur at Rs 76.58 lakh; planned cost of Rs 5.95 crore is Andhrua at 42.1% (Rs 2.51 crore), Barimunda at 29.7% (Rs 1.77 crore), and Itipur at Rs 1.68 crore; and spending linked to a planned activity totals Rs 3.26 crore, with Andhrua at 45.5% (Rs 1.49 crore), Barimunda at 31.4% (Rs 1.02 crore), and Itipur at Rs 75.26 lakh. In these records, GP shares are broadly in line with each GP’s share of activities or vouchers, with exceptions: in Cuttack, Dadhapatna holds 51.2% of activities but 57.1% of spending and 42.5% of vouchers but 58.3% of planned-linked spending, while Govindapur holds 48.8% of activities but 56.2% of planned cost; in Khordha, Andhrua holds 37.5% of activities but 44.7% of spending and 41.4% of vouchers but 45.5% of planned-linked spending.

The below-plan amounts differ in concentration. Cuttack’s Rs 3.18 crore below-plan total is concentrated in Govindapur at 65.3% (Rs 2.07 crore below plan), with Dadhapatna at 34.7% (Rs 1.10 crore below plan); Govindapur holds 48.8% of activities but 65.3% of the below-plan total, and its ratio is 30.9%. Khordha’s Rs 2.63 crore below-plan total is spread across Andhrua at 38.9% (Rs 1.02 crore below plan), Itipur at 34.7% (Rs 90.99 lakh below plan), and Barimunda at Rs 69.45 lakh below plan; Andhrua holds 37.5% of activities against 38.9% of the below-plan total, and its ratio is 59.3%.
