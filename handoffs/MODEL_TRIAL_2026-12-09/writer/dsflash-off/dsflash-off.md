# Writer test: dsflash-off

Run 2026-12-09T16:18:14 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4.1-flash-1017 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 3 |
| Answers lost (plain sentences shown instead) | 0 |
| Passed on the first try | 2 |
| Writer calls | 4 |
| Seconds per answer, middle | 15.9 |
| Findings used, of those handed (middle) | 8 of 8 |
| Words per answer, middle | 701 |
| Words per answer, most | 1172 |
| Sentences per answer, middle | 19 |
| Words per sentence, middle | 36.9 |
| Sentences over 25 words | 71% |
| Figures per answer, middle | 97 |
| Figures per sentence, middle | 5.1 |
| Sentences with more than 2 figures | 64% |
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

### L06 - What should I know about Kalimela?

- used 8 of 8 findings, 1172 words, 24 sentences, 48.8 words per sentence, 213 figures, 80% of the handed figures, 2 tries
- place facts used (58 of 61): A1, A3, A2, A5, A6, A7, J, B, B, B, B, B, B, E5, E1, E2, E3, D, H2, F1, F2, D, A4, G3, G1, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, CT, E4, I4

Kalimela block presents a large plan with comparatively weak execution. It has 852 planned activities, the 5th most of 16 blocks against a middle value of 712, and a planned cost of Rs 7.65 crore, the 2nd highest of 16 blocks against a middle value of Rs 4.48 crore. Yet 392 of those activities (46.0%) carry no cost at all, and spending of Rs 1.76 crore, the 5th highest of 16 blocks against a middle value of Rs 1.40 crore, amounts to 23.0% of planned cost, the 4th lowest of 16 blocks against a middle value of 36.6%. The gap is Rs 5.90 crore below plan. In the one Gram Panchayat on file, this is recorded as 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.

The weakness is recent rather than long-standing. In 2020-2021, 20 activities had Rs 44.90 lakh planned and Rs 42.01 lakh spent, 93.6% of the plan; in 2021-2022, 32 activities had Rs 64.43 lakh planned and Rs 33.21 lakh spent, 51.5%; in 2022-2023, 28 activities had Rs 35.77 lakh planned and Rs 28.84 lakh spent, 80.6%. The plan then expanded sharply: 335 activities in 2023-2024, of which 196 had no cost, with Rs 2.62 crore planned and Rs 28.94 lakh spent, 11.1% of the plan; 268 activities in 2024-2025, 72 with no cost, Rs 3.00 crore planned and Rs 31.60 lakh spent, 10.5%; and 169 activities in 2025-2026, 124 with no cost, Rs 58.60 lakh planned and Rs 11.20 lakh spent, 19.1%. A related signal: 55 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 89.63 lakh of their Rs 1.04 crore planned cost spent (86.0%), alongside 154 works marked ongoing, the 5th most of 16 blocks against a middle value of 104, 13 marked completed out of 17 in the whole sample, and 22 marked abandoned with Rs 2.72 lakh planned on them, 21 of these planned in 2024-2025.

A second pattern is weakness in the record itself. 684 of the 852 activities carry no fund component on file, counted as (not recorded) and accounting for 80.3% of activities; on the scheme side, (not recorded) accounts for 72.7% of the Rs 7.65 crore planned cost (Rs 5.57 crore), and of that planned cost Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore untied grant (87.9%). 49 activities have no LSDG theme mapped, with a planned cost of Rs 34.90 lakh, and 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks against a middle value of 104; the same 168 have a technical approval on file. Approvals on file by approving authority are BDO 91, Sarpanch 72, Engineer 3, all others 2, and Rs 2.08 crore has been sanctioned for approved activities, the 5th highest of 16 blocks against a middle value of Rs 1.51 crore. Only 33.3% of payments are linked to a planned activity, the 6th lowest of 16 blocks against a middle value of 46.5%, while the cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.

A third pattern is that the plan's weight sits in a few sectors and themes where spending is thin or absent. Drinking water holds the largest share of planned cost at 48.8% (Rs 3.74 crore) and of general-component spending at 34.3% (Rs 70.85 lakh), with 166 activities, Rs 3.74 crore planned and Rs 60.98 lakh spent; sanitation follows at 20.0% of general-component spending (Rs 41.40 lakh) and takes 50.5% of tied grant planned (Rs 46.59 lakh) against drinking water's 49.5% (Rs 45.69 lakh), with 118 activities, Rs 52.89 lakh planned and Rs 33.62 lakh spent. Some sectors show nothing spent against their plan: Land improvement has 57 activities and Rs 73.95 lakh planned; poverty alleviation has 114 activities and Rs 37.09 lakh planned; the public distribution system has 5 activities and Rs 3.00 lakh planned; social welfare has 20 activities and Rs 68,500 planned; and agriculture, animal husbandry, fuel and fodder, khadi, non-conventional energy sources, rural housing and welfare of the weaker sections each have activities with no planned cost and nothing spent. Maintenance of community system has 100 activities, Rs 62.03 lakh planned and Rs 11.54 lakh spent; roads 27 activities, Rs 52.19 lakh planned and Rs 19.72 lakh spent; education 42 activities, Rs 29.23 lakh planned and Rs 13.21 lakh spent; water conservation 8 activities, Rs 25.15 lakh planned and Rs 4.21 lakh spent; administrative and technical support 13 activities, Rs 19.40 lakh planned and Rs 12.23 lakh spent; markets and fairs 4 activities, Rs 12.50 lakh planned and Rs 3.47 lakh spent; GP office infrastructure 2 activities, Rs 8.84 lakh planned and Rs 8.64 lakh spent; health 57 activities, Rs 7.71 lakh planned and Rs 5.60 lakh spent; women and child development 55 activities, Rs 5.46 lakh planned and Rs 98,869 spent; rural electrification 7 activities, Rs 1.44 lakh planned and Rs 1.43 lakh spent; and technical training and vocational education 14 activities, Rs 15,000 planned and Rs 15,000 spent. By theme, Water Sufficient Village has 174 activities, Rs 3.99 crore planned and Rs 65.19 lakh spent; Self-sufficient Infrastructure in Village 310 activities, Rs 2.27 crore planned and Rs 51.51 lakh spent; Clean and Green Village 122 activities, Rs 52.89 lakh planned and Rs 33.62 lakh spent; Village with Good Governance 116 activities, Rs 45.93 lakh planned and Rs 8.64 lakh spent; unmapped 49 activities, Rs 34.90 lakh planned and Rs 15.70 lakh spent; Child Friendly Village 55 activities, Rs 5.46 lakh planned and Rs 98,869 spent; and Poverty Free and Enhanced Livelihoods Village 26 activities, Rs 15,000 planned and Rs 15,000 spent. Expected beneficiaries total 8,820, spread without one group standing out, the largest being Theme 1 - Poverty Free and Enhanced Livelihoods Village at 45.1% (3,978 people), then Theme 6 at 15.5% (1,367 people). On asset category, planned cost of Rs 7.65 crore is spread across 22 values, led by Uncategorised at 28.0% (Rs 2.14 crore) and Water Sources & Structures at 23.9% (Rs 1.83 crore). Spending of Rs 2.07 crore is almost entirely Public Works, at 100.0% (Rs 2.06 crore), with Beneficiary Oriented Programmes at Rs 5,000, and Rs 2.07 crore is spread across 24 focus area values, led by Drinking water at 34.3% (Rs 70.85 lakh) and Sanitation at 20.0% (Rs 41.40 lakh), with the remaining 22 together accounting for Rs 94.29 lakh.

Finally, verification exists but is thin relative to the plan: 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks against a middle value of 83, and the block has 1 Gram Panchayat in the data. The practical message is not that any one record is wrong, but that Kalimela combines a large, sector-heavy plan built substantially on activities with no cost, fund component or scheme recorded, an approval trail present for only a minority of activities, and low linkage of payments to planned activity — a combination worth reconciling at the next review rather than reading as evidence of any particular cause.

### T03 - Where is money planned but not spent?

- used 19 of 20 findings, 701 words, 19 sentences, 36.9 words per sentence, 97 figures, 53% of the handed figures, 1 tries

The officer's question — where money is planned but not spent — is best answered not by a single list of Gram Panchayats but by a few recurring patterns. The largest gaps are not spread evenly across the sample; they cluster in particular themes, particular asset categories, and particular places, and several of the same names recur across otherwise unrelated cuts of the data.

The biggest single concentration sits in the "Uncategorised" asset category, where spending measured against plan totals Rs 18.60 crore below plan across the 20 Gram Panchayats. This is not driven by one GP: the largest is Sharagada at 18.7% (Rs 3.49 crore) and the next Boipariguda at 16.8% (Rs 3.13 crore), with the remaining 18 accounting for Rs 11.98 crore. The same category is the largest source of below-plan spending inside several individual GPs — Bheden (37.3%, Rs 2.09 crore), Barimunda (32.8%, Rs 22.81 lakh), Dutimendi (31.5%, Rs 91.35 lakh), Bandhpali (17.9%, Rs 34.71 lakh) and Andhrua (50.1%, Rs 51.17 lakh). In several of these the category also holds a large share of the underlying activities — 79.1% of Bandhpali's 729 activities, 69.9% of Bheden's 838, 58.2% of Andhrua's 493 — so a substantial volume of work is being recorded without a category, which is a records-quality question as much as a spending one.

A second pattern is thematic: certain LSDG themes carry large below-plan totals, and the concentration differs by theme. Theme 4 – Water Sufficient Village is the largest, at Rs 13.11 crore below plan across the 20 GPs, spread without one standing out — Kalimela at 25.5% (Rs 3.34 crore) and Boipariguda at 10.1% (Rs 1.32 crore), with the remaining 18 at Rs 8.45 crore. Theme 3 – Child Friendly Village, at Rs 2.67 crore below plan, looks different depending on how it is cut: across GPs it is spread, with Biswamathpur at 38.7% (Rs 1.04 crore) and Bheden at 13.1% (Rs 35.09 lakh); across blocks, Rangeilunda accounts for 50.3% (Rs 1.34 crore); and across districts, Ganjam accounts for 63.8% (Rs 1.71 crore). Theme 8 – Village with Good Governance, at Rs 2.41 crore below plan across 5 asset category values, is concentrated in Buildings at 68.6% (Rs 1.66 crore).

Third, a small number of GPs and asset categories recur across the cuts. Boipariguda stands out sharply in Rural housing: it accounts for 95.7% of the Rs 2.23 crore below plan in that focus area (Rs 2.13 crore), against 2.0% of the 305 activities, with the other 19 GPs together at Rs 9.50 lakh; within Boipariguda itself, Rural housing is 44.9% of the GP's Rs 4.75 crore below plan, ahead of Drinking water at 26.5% (Rs 1.26 crore). Buildings, at Rs 6.06 crore below plan across the 20 GPs, is spread — Bheden at 15.1% (Rs 91.44 lakh) and Chikilli at 13.2% (Rs 79.87 lakh), with the remaining 18 at Rs 4.34 crore. Recreational Facilities, at Rs 2.90 crore below plan, is concentrated in Biswamathpur at 53.6% (Rs 1.55 crore), and Roads, at Rs 4.74 crore below plan, is spread with Govindapur at 18.5% (Rs 87.72 lakh) and Chikilli at 15.6% (Rs 74.02 lakh). Water Sources & Structures needs care in reading: the Rs 4.34 crore below plan is a net figure running in both directions — 1 GP adds Rs 2.32 lakh and 19 subtract Rs 4.36 crore — and Kalimela alone contributes Rs 1.52 crore below plan, 34.7% of the Rs 4.39 crore moving in total.

Two further points bear on where attention is directed rather than on causes. First, a large block of below-plan spending sits against office internet and computer status "Not ready": Rs 27.80 crore across 10 GPs, spread with Kalimela at 21.2% (Rs 5.90 crore) and Bheden at 20.1% (Rs 5.60 crore), the remaining 8 at Rs 16.30 crore. Second, Rs 5.64 crore below plan is recorded against activity status WORK ABANDONED across 18 GPs, spread with Sharagada at 21.1% (Rs 1.19 crore) and Bheden at 15.6% (Rs 87.81 lakh). These are the records where reconciliation between plans, sanctions and payments is most likely to be needed, and where local practice should be checked at the next review — the data show where the gaps sit, not why.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 371 words, 15 sentences, 24.7 words per sentence, 34 figures, 36% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A6, A5, A7, A6, A5, A7, A4, A4

Comparing Khordha and Cuttack, the two districts are close in scale but differ in how far spending has followed the plan. Khordha records 1,316 planned activities against Cuttack's 1,104, though both sit near the middle of the nine districts on this count. A similar share of activities carries no cost in each district — 546 in Khordha (41.5%) and 465 in Cuttack (42.1%). Planned cost is Rs 5.95 crore in Khordha and Rs 5.35 crore in Cuttack.

The clearest difference is in delivery against plan. Khordha has spent Rs 3.33 crore, or 55.9% of planned cost — the highest share among the nine districts, against a middle value of 35.9% — leaving it Rs 2.63 crore below plan. Cuttack has spent Rs 2.17 crore, or 40.5% of planned cost, leaving it Rs 3.18 crore below plan. Sanctions on file are also higher in Khordha at Rs 4.06 crore, against Rs 2.33 crore in Cuttack.

Within each district, the recorded totals are spread across a small number of Gram Panchayats without any one dominating, and the shares broadly track how much of the activity load each Panchayat holds. In Khordha, the totals are distributed across three Gram Panchayats: planned cost of Rs 5.95 crore, spending of Rs 3.33 crore, spending linked to a planned activity of Rs 3.26 crore, and the Rs 2.63 crore shortfall against plan. Andhrua is the largest in each case — 42.1% of planned cost, 44.7% of spending, and 38.9% of the shortfall — while holding 37.5% of the district's activities. In Cuttack, the totals sit across two Gram Panchayats: planned cost of Rs 5.35 crore, spending of Rs 2.17 crore, spending linked to a planned activity of Rs 2.07 crore, and the Rs 3.18 crore shortfall. Here the split is less even: Govindapur carries 56.2% of planned cost and 65.3% of the shortfall while holding 48.8% of activities, and Dadhapatna carries 57.1% of spending while holding 51.2% of activities.

For review, the useful contrast is that Khordha shows the stronger spending ratio in the sample while still carrying a substantial shortfall against plan, and Cuttack shows a lower spending ratio with a larger shortfall concentrated in one Panchayat. The records do not indicate why either pattern arises.
