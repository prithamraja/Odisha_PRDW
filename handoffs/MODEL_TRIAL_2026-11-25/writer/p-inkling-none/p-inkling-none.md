# Writer test: p-inkling-none

Run 2026-11-25T12:05:09 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | thinkingmachines/inkling |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 2 |
| Answers lost (plain sentences shown instead) | 1 (1 on 2_numerals_cited) |
| Passed on the first try | 2 |
| Writer calls | 4 |
| Seconds per answer, middle | 9.6 |
| Findings used, of those handed (middle) | 10.0 of 10.0 |
| Words per answer, middle | 402.0 |
| Words per answer, most | 458 |
| Sentences per answer, middle | 13.0 |
| Words per sentence, middle | 31.6 |
| Sentences over 25 words | 69% |
| Figures per answer, middle | 56.0 |
| Figures per sentence, middle | 4.2 |
| Sentences with more than 2 figures | 62% |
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

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 346 words, 10 sentences, 34.6 words per sentence, 37 figures, 51% of the handed figures, 1 tries

Within the 20-Gram-Panchayat sample across 16 blocks, expenditure patterns are spread without a single block consistently accounting for all totals. Rangeilunda and Barpali show the largest shares in specific years, with Rangeilunda at 38.4% (Rs 16.28 lakh) of spending linked to a planned activity in 2020-2021 and Barpali at 18.3% (Rs 76.26 lakh) in 2021-2022, while the remaining blocks share the rest. Rangeilunda also holds 17.5% (Rs 9.11 crore) of spending measured against plan totals that sit Rs 51.96 crore below plan across 16 blocks, and it records 8.7% of 1,418 vouchers in that fiscal year against 38.4% of spending linked to a planned activity. Bhubaneswar appears prominently in broader aggregates, holding 13.1% (Rs 3.33 crore) of spending in the Gram Panchayat Report Card by Year total of Rs 25.35 crore and 13.6% (Rs 3.26 crore) within the Monthly Money Flows total of Rs 24.00 crore. Across most measures, Bheden registers the highest values in 6 of 9 measures, except for spending linked to a planned activity, sanction records, and sanctioned amount, where Barpali is highest. Bhubaneswar and Rangeilunda lead in several measures across 5 of 9 indicators, with Rangeilunda and Tangi Choudwar leading in payment_amount_mean, and Bhubaneswar holds the highest cashbook money paid out in 4 of 6 fiscal years, except 2024-2025 and 2025-2026. Quarterly trends in spending linked to a planned activity are increasing across 9 of 16 blocks, with Barpali, Bheden, Rangeilunda, and four others showing different patterns. Among activity status values, WORK ONGOING accounts for the majority of voucher-linked spending in 14 of 16 blocks, except Boipariguda and Laxmipur. Spending measured against plan is spread evenly across fund component values in 15 of 16 blocks, uneven only in Khallikote, and spending measured against sanction is spread evenly across type of work values in 14 of 16 blocks, uneven only in Khallikote and Laxmipur. These patterns suggest checking Rangeilunda, Barpali, and Bheden records closely, reconciling the large below-plan totals in Rangeilunda and Kalimela, and examining the different quarterly and status patterns in Barpali, Bheden, Rangeilunda, Boipariguda, and Laxmipur at the next block-level review.

### L06 - What should I know about Kalimela?

- used 8 of 8 findings, 882 words, 21 sentences, 42.0 words per sentence, 171 figures, 87% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (42 of 61): I4, J, A1, A3, A5, A6, A7, A4, F1, F2, B, B, B, B, B, B, A2, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, H2, D, D, DS, DS, DS, G1, G3, E1, E2, E3, E5, E4

In the sample, Kalimela block is represented by a single Gram Panchayat, Kalimela Gram Panchayat, with 852 planned activities, the block’s 5th-highest total among 16 blocks against a median of 712. Its planned cost of Rs 7.65 crore is the 2nd highest of 16, well above the median of Rs 4.48 crore, yet spending of Rs 1.76 crore is only 23.0% of that plan — the 4th lowest ratio, with the median at 36.6%, leaving a gap of Rs 5.90 crore below plan. Sanctions on file total Rs 2.08 crore (5th of 16; median Rs 1.51 crore) across 168 activities carrying both administrative and technical approvals — about 19.7% of the 852, the 4th most of 16 blocks against a median of 104; an activity lacking an approval record is not shown to be unapproved, only that the record may be missing.

The block’s profile changed sharply. In 2020-2021 through 2022-2023 it ran 20, 32 and 28 activities with spending at 93.6%, 51.5% and 80.6% of plan. From 2023-2024 onward volumes jumped — 335, 268 and 169 activities — but spending fell to 11.1%, 10.5% and 19.1%, with 196, 72 and 124 of those carrying no cost attached.

Of the 852 activities, 392 (46.0%) have no cost attached. Planned cost is dominated by Drinking water at Rs 3.74 crore (166 activities), with Rs 60.98 lakh spent; other large categories include Land improvement at Rs 73.95 lakh with nothing spent across 57 activities; Sanitation at Rs 52.89 lakh with Rs 33.62 lakh spent from 118 activities; Roads at Rs 52.19 lakh with Rs 19.72 lakh spent from 27; Maintenance of community system at Rs 62.03 lakh with Rs 11.54 lakh spent from 100; and Poverty allevation programme at Rs 37.09 lakh with nothing spent across 114 activities. By theme, Water Sufficient Village accounts for 174 activities with Rs 3.99 crore planned and Rs 65.19 lakh spent; Self-sufficient Infrastructure in Village has 310 activities with Rs 2.27 crore planned and Rs 51.51 lakh spent; Clean and Green Village records 122 activities tied exactly to Sanitation’s Rs 52.89 lakh planned and Rs 33.62 lakh spent; Good Governance holds 116 activities with Rs 45.93 lakh planned and Rs 8.64 lakh spent; Child Friendly Village holds 55 activities with Rs 5.46 lakh planned and Rs 98,869 spent; Poverty Free and Enhanced Livelihoods Village holds 26 activities with Rs 15,000 planned and Rs 15,000 spent; and 49 activities have Rs 34.90 lakh planned but no LSDG theme mapped. Of the planned Rs 7.65 crore, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%). Approvals are mostly by BDO (91) and Sarpanch (72), with 3 by Engineer and all others 2. Financing sources on file show 125 approvals for Rs 1.39 crore under XV Finance Commission, 41 for Rs 66.21 lakh under 5TH STATE FINANCE COMMISSION, and 2 for Rs 2.74 lakh under Own Funds. The cashbook records Rs 4.63 crore received and Rs 5.28 crore paid out, while only 33.3% of payments link to a planned activity — the 6th lowest of 16, with median 46.5%.

Within the Gram Panchayat records, 684 of 852 activities carry no fund component on file (counted as (not recorded)) accounting for 684 activities; 684 rows carry no scheme on file accounting for Rs 5.57 crore of the Rs 7.65 crore planned (72.7%), with the remaining 3 schemes accounting for Rs 2.09 crore; and spending, general component totals Rs 2.07 crore across 24 focus-area values spread without dominance — the largest is Drinking water at 34.3% (Rs 70.85 lakh) and Sanitation at 20.0% (Rs 41.40 lakh), together holding 19.5% of the 852 activities against 54.3% of that spending — with Public Works accounting for 100.0% (Rs 2.06 crore) of the two activity-type values. By focus area across all records, Drinking water holds 48.8% of planned cost (Rs 3.74 crore) against 19.5% of activities, Land improvement 9.7% (Rs 73.95 lakh), and 22 others share Rs 3.18 crore, while tied-grant planned is split 50.5% Sanitation (Rs 46.59 lakh) and 49.5% Drinking water (Rs 45.69 lakh) across the same 24 values. By asset category, Uncategorised holds 57.5% of activities against 28.0% of planned cost (Rs 2.14 crore), Water Sources & Structures 23.9% (Rs 1.83 crore), with 20 others sharing Rs 3.68 crore. Expected beneficiaries total 8,820 people across 7 LSDG themes, led by Theme 1 at 3,978 people (45.1%) with only 3.1% of activities, and Theme 6 at 1,367 people (15.5%).

Execution status confirms the gap: 154 works are marked ongoing (5th of 16; median 104), only 13 of 17 sample-wide completed works sit here, and 22 works are marked abandoned with Rs 2.72 lakh planned — 21 of them planned in 2024-2025 — while 55 works planned in 2022-2023 or earlier remain ongoing with Rs 89.63 lakh spent of Rs 1.04 crore planned (86.0%). Photo evidence exists for 129 activities (553 uploads), the 5th most of 16 blocks (median 83).

The picture for Kalimela is therefore one of high planning volume — especially in Drinking water, Sanitation, and infrastructure — paired with very low execution ratios from 2023-2024 onward, extensive missing cost, scheme and theme records, weak payment-to-plan linkage, and a large backlog of older works still marked ongoing. These are patterns in the records, not explanations of cause.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 1 Gram Panchayat in the data.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 392 of them (46.0%) have no cost attached.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Sanitation: 118 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Roads: 27 activities, Rs 52.19 lakh planned, Rs 19.72 lakh spent.
- Maintenance of community system: 100 activities, Rs 62.03 lakh planned, Rs 11.54 lakh spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Theme 4 - Water Sufficient Village: 174 activities, Rs 3.99 crore planned, Rs 65.19 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 310 activities, Rs 2.27 crore planned, Rs 51.51 lakh spent.
- Theme 5 - Clean and Green Village: 122 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Theme 8 - Village with Good Governance: 116 activities, Rs 45.93 lakh planned, Rs 8.64 lakh spent.
- Theme 3 - Child Friendly Village: 55 activities, Rs 5.46 lakh planned, Rs 98,869 spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 26 activities, Rs 15,000 planned, Rs 15,000 spent.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 41 approvals, Rs 66.21 lakh sanctioned.
- Own Funds: 2 approvals, Rs 2.74 lakh sanctioned.
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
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

- used 8 of 8 findings, 458 words, 16 sentences, 28.6 words per sentence, 75 figures, 96% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A4, A5, A5, A6, A6, A7, A7

Among the 20 Gram Panchayats in the sample marked panchayat bhawan No, Kalimela and Bheden together hold the bulk of planned and recorded figures, yet both show large gaps between plans and actuals. Kalimela lists 852 planned activities, 5th among 16 blocks and well above the block middle value of 712, and Bheden lists 838, 6th highest. These represent 22.9% (852) and 22.5% (838) of the 3,721 activities across the six Gram Panchayats, with the remaining four accounting for 2,031.

Cost records are widely missing. Kalimela has 392 activities (46.0%) with no cost attached, and Bheden has 466 (55.6%). Among activities with a cost entry, Kalimela accounts for 460 (26.2%) and Bheden for 372 (21.1%) of the 1,759 costed activities across the six; the remaining four hold 927. Planned cost is correspondingly high: Kalimela at Rs 7.65 crore (2nd highest of 16 blocks, middle Rs 4.48 crore) and Bheden at Rs 7.22 crore (3rd highest), together making up 33.4% (Rs 7.65 crore) and 31.5% (Rs 7.22 crore) of the Rs 22.92 crore total, with the other four at Rs 8.05 crore.

Sanctioned amounts for activities with an approval on file stand at Rs 2.08 crore for Kalimela (5th highest, middle Rs 1.51 crore) and Rs 1.76 crore for Bheden (7th highest) — 23.4% and 19.8% of the Rs 8.88 crore sanctioned across the six, with the remaining four accounting for Rs 5.05 crore. Actual spending reaches Rs 1.76 crore in Kalimela and Rs 1.62 crore in Bheden, 5th and 7th highest respectively, against a middle value of Rs 1.40 crore. This is 24.2% (Rs 2.07 crore) and 20.2% (Rs 1.72 crore) of the Rs 8.53 crore general-component spending across the six, leaving Rs 4.75 crore for the remaining four. Both blocks also report substantial populations within the group: 10,681 people in Kalimela (31.0%) and 9,005 in Bheden (26.1%) of 34,462 total, with the remaining four at 14,776.

The defining pattern is execution falling far behind planning. Kalimela spends 23.0% of its planned cost, the 4th lowest of 16 blocks, and Bheden spends 22.4%, the 2nd lowest, against a middle rate of 36.6%. The spending shortfall is Rs 5.90 crore for Kalimela and Rs 5.60 crore for Bheden — 38.7% and 36.7% of the Rs 15.24 crore total gap across the six, with the other four together accounting for Rs 3.75 crore below plan, leaving spending Rs 5.60 to Rs 5.90 crore below plan in each block respectively. Across both, activity counts and spending totals align closely with each block’s share of work, while planned costs and missing-cost entries indicate that formal planning records extend well beyond what approvals and expenditures cover. The pattern points to attention on record reconciliation and approval tracking rather than any determination of cause.
