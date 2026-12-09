# Writer test: kimi-low

Run 2026-11-25T11:44:03 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | moonshotai/kimi-k3.1-pro |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 37 |
| Answers lost (plain sentences shown instead) | 13 (13 on 2_numerals_cited, 1 on 1_ids_known) |
| Passed on the first try | 21 |
| Writer calls | 79 |
| Seconds per answer, middle | 48.3 |
| Findings used, of those handed (middle) | 8 of 8 |
| Words per answer, middle | 417 |
| Words per answer, most | 634 |
| Sentences per answer, middle | 16 |
| Words per sentence, middle | 24.6 |
| Sentences over 25 words | 45% |
| Figures per answer, middle | 59 |
| Figures per sentence, middle | 3.3 |
| Sentences with more than 2 figures | 61% |
| Share of the handed figures that appear, middle | 60% |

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

### GEO-06 - How is Biswamathpur performing on spending?

- used 7 of 8 findings, 523 words, 18 sentences, 29.1 words per sentence, 78 figures, 50% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (24 of 61): A1, A2, A3, A5, A6, A7, A4, B, B, B, B, B, C, C, C, C, F1, F2, G1, G3, E1, E2, E3, E5

Biswamathpur’s spending is not low in absolute terms, but it is small relative to an unusually large plan. It has 540 planned activities, the 6th fewest among the 20 Gram Panchayats sampled, against a middle value of 602.5; 296 activities (54.8%) have no cost attached. Its planned cost is Rs 8.65 crore, the highest in the sample and well above the middle value of Rs 3.10 crore. Spending of Rs 1.42 crore is the 6th highest, above the middle value of Rs 1.28 crore, but represents only 16.4% of planned cost—the lowest ratio in the sample, against a middle value of 42.0%—leaving spending Rs 7.23 crore below plan. For activities with approvals on file, Rs 1.84 crore has been sanctioned, the 4th highest in the sample; spending is Rs 42.13 lakh below sanction, with that gap spread across the six years rather than concentrated in one.

The year requiring particular attention is 2023-2024. Total spending is spread across the six years, with 2020-2021 contributing Rs 28.07 lakh (19.8%) and 2022-2023 Rs 26.60 lakh (18.8%). By contrast, 2023-2024 accounts for Rs 4.96 crore, or 68.6%, of the total below-plan amount; it contains 214 activities, including 125 without costs, with Rs 5.16 crore planned and Rs 20.69 lakh spent, equivalent to 4.0% of plan. Spending against plan was 67.9% in 2021-2022, 80.5% in 2022-2023 and 75.1% in 2024-2025, before falling to 14.0% in 2025-2026, when Rs 1.29 crore was planned and Rs 18.12 lakh spent.

The below-plan amount is overwhelmingly associated with Public Works: Rs 7.22 crore, or 99.9%, compared with Rs 93,200 for Beneficiary Oriented Programmes; Public Works holds 77.6% of the activities and accounts for all Rs 1.42 crore of voucher-linked spending. Sanitation is the largest focus-area gap at Rs 2.10 crore, with Rs 2.37 crore planned and Rs 26.79 lakh spent, followed by women and child development at Rs 1.04 crore below plan, with Rs 1.10 crore planned and Rs 6.77 lakh spent. Water Conservation has 10 activities and Rs 61.00 lakh planned with nothing spent; land improvement has 6 activities and Rs 50.00 lakh planned with nothing spent; and the poverty alleviation programme has 46 activities and Rs 13.55 lakh planned with nothing spent.

Record reconciliation should accompany the spending review. Of the 540 activities, 126 (23.3%) have an administrative approval on file and 126 have a technical approval; an absent approval record does not establish that approval was not given. In addition, 414 rows carry no scheme on file and account for Rs 6.81 crore, or 94.2%, of the below-plan amount, so scheme-level conclusions should wait until these entries are checked. The cashbook records Rs 4.15 crore received and Rs 4.39 crore paid out, while 32.3% of payments are linked to a planned activity, below the sample middle value of 42.2%.

Finally, 118 works are marked ongoing and none are marked completed; 14 are marked abandoned, carrying Rs 20.41 lakh of planned cost. Among the ongoing works, 46 were planned in 2022-2023 or earlier and have spent Rs 80.61 lakh of their Rs 84.81 lakh planned cost (95.1%), making their current status and completion records a specific point for verification.

What the officer sees instead:

```
Biswamathpur Gram Panchayat
- Biswamathpur Gram Panchayat has 540 planned activities, the 6th fewest of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 296 of them (54.8%) have no cost attached.
- Its planned cost is Rs 8.65 crore, the highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.42 crore on planned activities, the 6th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 16.4% of the planned cost, the lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 7.23 crore below plan.
- Rs 1.84 crore has been sanctioned for the activities with an approval on file, the 4th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- In 2023-2024: 214 activities (125 with no cost), Rs 5.16 crore planned, Rs 20.69 lakh spent, 4.0% of the plan.
- In 2021-2022: 14 activities, Rs 38.19 lakh planned, Rs 25.94 lakh spent, 67.9% of the plan.
- In 2022-2023: 19 activities, Rs 33.06 lakh planned, Rs 26.60 lakh spent, 80.5% of the plan.
- In 2024-2025: 109 activities (76 with no cost), Rs 29.75 lakh planned, Rs 22.36 lakh spent, 75.1% of the plan.
- In 2025-2026: 148 activities (95 with no cost), Rs 1.29 crore planned, Rs 18.12 lakh spent, 14.0% of the plan.
- Sanitation: 63 activities, Rs 2.37 crore planned, Rs 26.79 lakh spent.
- Women and child development: 76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent.
- Water Conservation: 10 activities and Rs 61.00 lakh planned, with nothing spent.
- Land improvement: 6 activities and Rs 50.00 lakh planned, with nothing spent.
- 126 of the 540 activities (23.3%) have an administrative approval on file, the 6th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 126 activities have a technical approval on file.
- Its cashbook shows Rs 4.15 crore received and Rs 4.39 crore paid out.
- 32.3% of the payments are linked to a planned activity, the 7th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- 118 works are marked ongoing, the 7th most of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 14 works are marked abandoned, with Rs 20.41 lakh planned on them. 7 of them were planned in 2020-2021.
- 46 works planned in 2022-2023 or earlier are still marked ongoing. Rs 80.61 lakh of their Rs 84.81 lakh planned cost has been spent (95.1%).

- Within Gram Panchayat Biswamathpur, spending totals Rs 1.42 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2020-2021 at 19.8% (Rs 28.07 lakh), then 2022-2023 at 18.8% (Rs 26.60 lakh). The remaining 4 together account for Rs 87.12 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending measured against plan totals Rs 7.23 crore below plan across 6 fiscal years. It is concentrated: 2023-2024 accounts for 68.6% of it (Rs 4.96 crore below plan). The remaining 5 together account for Rs 2.27 crore below plan. For size: 2023-2024 holds 39.6% of the 540 activities behind these totals, against 68.6% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending linked to a planned activity totals Rs 1.35 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 33.6% (Rs 45.20 lakh), then 2022-2023 at 25.4% (Rs 34.17 lakh). The remaining 4 together account for Rs 55.25 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending measured against plan totals Rs 7.23 crore below plan across 2 activity type values. It is concentrated: Public Works accounts for 99.9% of it (Rs 7.22 crore below plan). The one remaining, Beneficiary Oriented Programmes, accounts for Rs 93,200 below plan. For size: Public Works holds 77.6% of the 540 activities behind these totals, against 99.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Public Works is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending measured against plan totals Rs 7.23 crore below plan across 3 scheme values. It is concentrated: (not recorded) accounts for 94.2% of it (Rs 6.81 crore below plan). The remaining 2 together account for Rs 42.13 lakh below plan. 414 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 6.81 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending measured against sanction totals Rs 42.13 lakh below sanction across 6 fiscal years. It is spread across them without one standing out: the largest is 2020-2021 at 26.5% (Rs 11.14 lakh below sanction), then 2025-2026 at 24.5% (Rs 10.32 lakh below sanction). The remaining 4 together account for Rs 20.66 lakh below sanction.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending measured against plan totals Rs 7.23 crore below plan across 24 focus area values. It is spread across them without one standing out: the largest is Sanitation at 29.1% (Rs 2.10 crore below plan), then Women and child development at 14.3% (Rs 1.04 crore below plan). The remaining 22 together account for Rs 4.09 crore below plan. For size: Sanitation holds 11.7% of the 540 activities behind these totals, against 29.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sanitation is 11.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, voucher-linked spending totals Rs 1.42 crore across 2 activity type values. It is concentrated: Public Works accounts for 100.0% of it (Rs 1.42 crore). The one remaining, Beneficiary Oriented Programmes, accounts for Rs 0. For size: Public Works holds 77.6% of the 540 activities behind these totals, against 100.0% of voucher-linked spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-07 - What stands out in Boipariguda?

- used 4 of 8 findings, 380 words, 20 sentences, 19.0 words per sentence, 52 figures, 35% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (20 of 58): I4, J, A7, A3, A6, A2, F1, F2, B, C, C, H2, CT, E1, E2, E3, E5, E4, G1, G3

Boipariguda’s data covers one Gram Panchayat, with 647 activities, Rs 6.15 crore planned and Rs 1.41 crore spent—22.8% of the plan and Rs 4.75 crore below it. The planned cost is the 5th highest among 16 blocks, while spending as a share of plan is the 3rd lowest; the corresponding middle values are Rs 4.48 crore and 36.6%. Record completeness also needs attention: 248 activities (38.3%) have no cost attached. Administrative and technical approvals are on file for 115 activities each; the administrative approvals represent 17.8% of activities, although an activity without an approval on file is not necessarily unapproved—the record may simply be missing.

The shortfall is concentrated in 2023-2024. That year has 259 activities, including 69 without costs, Rs 3.98 crore planned and Rs 19.75 lakh spent, or 5.0% of plan. It accounts for 64.7% of total planned cost and 79.7% of the amount below plan, equivalent to Rs 3.78 crore. This makes the 2023-2024 plan, its missing costs and its payment records the clearest starting point for reconciliation.

Two focus areas dominate the remaining financial picture. Rural housing has 6 activities and Rs 2.13 crore planned, with nothing spent; it accounts for 44.9% of the total shortfall, or Rs 2.13 crore. Drinking water has 61 activities, Rs 1.65 crore planned and Rs 39.14 lakh spent, and accounts for a further 26.5% of the shortfall, or Rs 1.26 crore. Separately, 76 activities have no LSDG theme mapped, with Rs 2.43 crore planned and Rs 9.29 lakh spent. This unmapped group holds 11.7% of activities but 39.5% of planned cost, making theme classification another high-value record check.

Work-status reporting presents a different issue. Boipariguda has 115 works marked ongoing, none marked completed and none marked abandoned. Of these, 64 works planned in 2022-2023 or earlier remain ongoing, with Rs 84.10 lakh spent against their Rs 94.38 lakh planned cost, or 89.1%. Photo evidence exists for 86 activities, covering 303 uploads. The older ongoing works therefore warrant a field and records review of current status, completion entries and supporting evidence.

Finally, the cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out. Payment linkage is comparatively strong: 75.8% of payments are linked to a planned activity, the 2nd highest among 16 blocks, against a middle value of 46.5%.

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 1 Gram Panchayat in the data.
- Boipariguda Gram Panchayat: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan.
- Spending is Rs 4.75 crore below plan.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- 248 of them (38.3%) have no cost attached.
- 115 of the 647 activities (17.8%) have an administrative approval on file, the 7th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 115 activities have a technical approval on file.
- In 2023-2024: 259 activities (69 with no cost), Rs 3.98 crore planned, Rs 19.75 lakh spent, 5.0% of the plan.
- Rural housing: 6 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 61 activities, Rs 1.65 crore planned, Rs 39.14 lakh spent.
- 76 activities have no LSDG theme mapped; their planned cost is Rs 2.43 crore.
- Unmapped theme: 76 activities, Rs 2.43 crore planned, Rs 9.29 lakh spent.
- 115 works are marked ongoing, the 7th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 64 works planned in 2022-2023 or earlier are still marked ongoing. Rs 84.10 lakh of their Rs 94.38 lakh planned cost has been spent (89.1%).
- 86 activities have photo evidence (303 uploads), the 8th most of 16 blocks. The middle value is 83.
- Its cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out.
- 75.8% of the payments are linked to a planned activity, the 2nd highest of 16 blocks. The middle value is 46.5%.

- Within Gram Panchayat Boipariguda, spending measured against plan totals Rs 4.75 crore below plan across 22 focus area values. It is spread across them without one standing out: the largest is Rural housing at 44.9% (Rs 2.13 crore below plan), then Drinking water at 26.5% (Rs 1.26 crore below plan). The remaining 20 together account for Rs 1.35 crore below plan. For size: Rural housing holds 0.9% of the 647 activities behind these totals, against 44.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rural housing is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, expected beneficiaries totals 3,866 people across 7 LSDG theme values. It is spread across them without one standing out: the largest is Unmapped LSDG theme at 32.6% (1,260 people), then Theme 6 - Self-sufficient Infrastructure in Village at 31.8% (1,230 people). The remaining 5 together account for 1,376 people. For size: Unmapped LSDG theme holds 11.7% of the 647 activities behind these totals, against 32.6% of expected beneficiaries -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending measured against plan totals Rs 4.75 crore below plan across 6 fiscal years. It is concentrated: 2023-2024 accounts for 79.7% of it (Rs 3.78 crore below plan). The remaining 5 together account for Rs 96.22 lakh below plan. For size: 2023-2024 holds 40.0% of the 647 activities behind these totals, against 79.7% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending, general component totals Rs 1.62 crore across 4 type of work values. It is spread across them without one standing out: the largest is Maintenance at 46.6% (Rs 75.45 lakh), then New/Fresh at 35.1% (Rs 56.90 lakh). The remaining 2 together account for Rs 29.64 lakh. For size: Maintenance holds 17.2% of the 647 activities behind these totals, against 46.6% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending, general component totals Rs 1.62 crore across 2 activity type values. It is concentrated: Public Works accounts for 100.0% of it (Rs 1.62 crore). The one remaining, Beneficiary Oriented Programmes, accounts for Rs 0. For size: Public Works holds 77.0% of the 647 activities behind these totals, against 100.0% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, planned cost totals Rs 6.15 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Unmapped LSDG theme at 39.5% (Rs 2.43 crore), then Theme 4 - Water Sufficient Village at 29.4% (Rs 1.81 crore). The remaining 5 together account for Rs 1.92 crore. For size: Unmapped LSDG theme holds 11.7% of the 647 activities behind these totals, against 39.5% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, planned cost totals Rs 6.15 crore across 6 fiscal years. It is concentrated: 2023-2024 accounts for 64.7% of it (Rs 3.98 crore). The remaining 5 together account for Rs 2.17 crore. For size: 2023-2024 holds 40.0% of the 647 activities behind these totals, against 64.7% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending linked to a planned activity totals Rs 1.18 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2022-2023 at 32.6% (Rs 38.62 lakh), then 2021-2022 at 20.0% (Rs 23.70 lakh). The remaining 4 together account for Rs 55.97 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-12 - What does the analysis say about Haldikudar?

- used 6 of 8 findings, 499 words, 20 sentences, 24.9 words per sentence, 70 figures, 43% of the handed figures, 1 tries
- place facts used (26 of 62): A1, A2, A3, A4, A5, A6, A7, F1, F2, D, DS, DS, H2, C, C, C, E1, E2, E3, E5, E4, G1, G3, I2, H3, H4

Haldikudar has one of the smaller spending programmes in the 20-Gram-Panchayat sample, although its spending against plan is slightly above the sample midpoint. It has 582 planned activities—the 10th fewest, against a median of 602.5—but 356 activities (61.2%) have no cost attached. Its planned cost is Rs 1.66 crore, the lowest in the sample and below the median of Rs 3.10 crore; Rs 99.95 lakh has been sanctioned and Rs 75.12 lakh spent, the 3rd and 2nd lowest amounts respectively. Spending equals 45.3% of planned cost, compared with the sample median of 42.0%, leaving Rs 90.62 lakh below plan.

Record completeness is a prominent issue alongside the financial figures. Only 94 activities (16.2%) have an administrative approval on file, and the same 94 have technical approval; an absent approval record does not establish that approval was never given. The recorded approvals comprise 65 by the Sarpanch, 27 by the Gram Panchayat and 2 by the BDO, with Rs 67.44 lakh sanctioned through 73 XV Finance Commission approvals and Rs 32.51 lakh through 21 Fifth State Finance Commission approvals. Separately, 488 activities—83.8% of the total—have no fund component recorded, and these rows account for Rs 65.78 lakh, or 72.6%, of the amount below plan. All 10,455 expected beneficiaries are also attached to rows with no scheme recorded, while 53 activities with Rs 14.68 lakh planned have no LSDG theme mapped.

Sanitation and drinking water are the clearest areas for financial reconciliation. Sanitation accounts for Rs 28.32 lakh below plan (31.2% of the total gap) and drinking water for Rs 25.12 lakh (27.7%); their recorded spending is Rs 15.45 lakh against Rs 43.77 lakh planned and Rs 13.22 lakh against Rs 38.33 lakh planned respectively. By asset category, Water Sources & Structures accounts for Rs 21.81 lakh below plan, or 24.1% of the gap. Spending is also Rs 24.83 lakh below sanction overall, led by Sanitation at Rs 9.19 lakh and Drinking water at Rs 7.47 lakh. Roads present a different picture, with Rs 16.89 lakh spent against Rs 24.42 lakh planned across 11 activities.

The works register warrants attention because 92 works are marked ongoing, none is marked completed, and 9 are marked abandoned with Rs 9.50 lakh planned on them; 5 of the abandoned works date from 2020-2021. Among the ongoing works, 57 were planned in 2022-2023 or earlier and have spent Rs 40.99 lakh of their Rs 56.42 lakh planned cost (72.7%). Photo evidence covers 53 activities through 424 uploads, the 3rd fewest activities with evidence in the sample, against a median of 79.

Two other checks arise from the records. The cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out, with 73.7% of payments linked to a planned activity—the 5th highest linkage in the sample, against a median of 42.2%. The GP’s own unchecked profile reports 2,500 household toilets and 2,300 tap connections for 1,464 households, figures that should be verified alongside the planning and works records rather than treated as independently confirmed coverage.

### GEO-18 - Is Laxmipur behind on anything?

- used 5 of 6 findings, 363 words, 19 sentences, 19.1 words per sentence, 42 figures, 42% of the handed figures, 1 tries
- place facts used (13 of 62): A3, A5, A6, A4, A7, B, B, E1, E2, E5, A1, A2, E4

Laxmipur is **not behind other blocks on recorded spending relative to plan**, but it still has a substantial gap to its own plan. It has spent Rs 1.75 crore against a planned cost of Rs 3.36 crore: spending is the 6th highest of 16 blocks, while the 52.1% spending ratio is the 3rd highest, against a middle value of 36.6%. Sanctions are also comparatively high at Rs 1.88 crore, the 6th highest of 16 blocks. Nevertheless, recorded spending remains Rs 1.61 crore below plan.

The shortfall is most visible in recent years and in water and sanitation. The largest yearly gaps are in 2025-2026, at Rs 65.79 lakh below plan, and 2023-2024, at Rs 61.40 lakh. Spending in those years was respectively 24.0% and 33.4% of plan. By focus area, drinking water accounts for Rs 48.04 lakh below plan and sanitation for Rs 44.29 lakh; no single area accounts for the entire gap. Drinking water supply structures alone account for Rs 34.96 lakh below plan, followed by Liquid Waste Management at Rs 23.14 lakh.

Much of the plan-versus-spending gap sits on activities without a sanctioning authority recorded. Such rows account for Rs 1.45 crore, or 90.1%, of the gap, across 642 activities; the Sarpanch-recorded portion accounts for Rs 15.98 lakh. Measured against sanction rather than plan, the total shortfall is Rs 15.98 lakh, of which drinking water accounts for Rs 9.93 lakh, or 62.1%; drinking-water spending is 82.8% of sanction. The immediate review should therefore distinguish missing or incomplete approval records from approved activities where spending remains below sanction, particularly in drinking water.

Work-status records also need checking. Laxmipur has 167 works marked ongoing, the 4th most of 16 blocks, and none marked completed. Of these, 90 works planned in 2022-2023 or earlier remain ongoing despite Rs 96.18 lakh having been spent against their Rs 1.06 crore planned cost, or 91.0%. Separately, 447 of the 808 activities have no cost attached. Photo evidence is comparatively strong, covering 158 activities through 312 uploads, the 3rd most among the blocks. Laxmipur is therefore not a general spending laggard; attention should focus on recent water and sanitation plans, long-running works and incomplete planning and approval records.

### GEO-19 - Mendarajpur - show me what the analysis found.

- used 6 of 8 findings, 703 words, 30 sentences, 23.4 words per sentence, 106 figures, 70% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (27 of 61): A1, A3, A4, A5, A6, A7, A2, F1, F2, G1, G3, H2, B, B, B, B, B, C, C, C, C, D, E1, E2, E5, E3, E4

**Mendarajpur Gram Panchayat — analysis as of 2026-09-11.** Comparisons are within the 20-Gram-Panchayat sample, not Odisha as a whole.

**Overall financial position.** Mendarajpur has 623 planned activities, the 10th most of 20 Gram Panchayats, against a middle value of 602.5. Its planned cost is Rs 3.19 crore, close to the sample middle value of Rs 3.10 crore. Rs 1.72 crore has been sanctioned for activities with an approval on file, the 7th highest in the sample, while Rs 1.32 crore has been spent on planned activities, the 10th highest. Spending is 41.2% of planned cost, compared with a sample middle value of 42.0%, and is Rs 1.88 crore below plan.

**Record gaps need attention alongside the spending gap.** Of the planned activities, 421 (67.6%) have no cost attached. Administrative approval is on file for 139 of the 623 activities (22.3%), and 139 activities have a technical approval on file. An activity without an approval on file is not thereby known to be unapproved; the record may simply be missing. The cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out, while 38.3% of payments are linked to a planned activity, compared with a sample middle value of 42.2%. A further 37 activities have no LSDG theme mapped, with a planned cost of Rs 11.11 lakh.

Much of the below-plan amount sits in entries without a recorded sanctioning authority: 484 entries have no sanctioning authority on file and account for Rs 1.47 crore below plan, or 78.5% of the total; the remaining five sanctioning-authority categories together account for Rs 40.44 lakh below plan. In the output-type breakdown, Code 101 accounts for Rs 1.58 crore, or 84.0%, of the below-plan amount, while holding 23.9% of the 623 activities; its spending-to-plan ratio is 40.0%. These breakdowns locate the gap in the records but do not establish its cause.

Measured against sanction rather than plan, spending is Rs 40.44 lakh below sanction across 22 focus areas. Sanitation accounts for Rs 9.04 lakh (22.4%), drinking water for Rs 8.88 lakh (21.9%), and the remaining 20 focus areas together for Rs 22.52 lakh.

**Recent years and particular focus areas warrant review.** The largest annual components of the below-plan amount are 2025-2026 at Rs 74.56 lakh (39.7%) and 2023-2024 at Rs 62.24 lakh (33.1%); the other four years together account for Rs 51.09 lakh. In 2025-2026, 115 activities, including 75 with no cost, have Rs 87.68 lakh planned and Rs 13.11 lakh spent, or 15.0% of the plan. In 2023-2024, 212 activities, including 178 with no cost, have Rs 75.08 lakh planned and Rs 12.84 lakh spent, or 17.1%. For comparison, spending was 66.3% of plan in 2020-2021, 87.3% in 2021-2022 and 78.7% in 2022-2023.

Water Conservation is the largest focus-area component of the below-plan amount at Rs 40.75 lakh (21.7%), although it holds only 1.3% of the activities; its spending-to-plan ratio is 0.0%. Its eight activities have Rs 40.75 lakh planned and nothing spent. Women and child development follows at Rs 30.86 lakh below plan (16.4%), with 117 activities, Rs 36.86 lakh planned and Rs 6.01 lakh spent. Agriculture and land improvement also show nothing spent, with Rs 10.00 lakh planned across 23 activities and Rs 10.00 lakh across seven activities respectively.

Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%). Drinking water accounts for Rs 30.27 lakh (50.5%) of tied-grant planning and sanitation for Rs 28.87 lakh (48.2%); the remaining 20 focus areas together account for Rs 75,000.

**Work-status records require reconciliation.** Mendarajpur has 131 works marked ongoing, the 5th most in the sample, and no works marked completed. These include 66 works planned in 2022-2023 or earlier, on which Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%). Eight works are marked abandoned, with Rs 5.34 lakh planned on them; seven were planned in 2020-2021. Photo evidence is available for 107 activities through 248 uploads, the 4th most in the sample.

The next review could therefore prioritise the entries missing sanctioning authority and payment-activity links, the older ongoing and abandoned works, and the recent annual and focus-area records identified above, checking work statuses against the available photo and financial evidence.

What the officer sees instead:

```
Mendarajpur Gram Panchayat
- Mendarajpur Gram Panchayat has 623 planned activities, the 10th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 3.19 crore, the 10th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 1.72 crore has been sanctioned for the activities with an approval on file, the 7th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 1.32 crore on planned activities, the 10th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 41.2% of the planned cost, the 9th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 1.88 crore below plan.
- 421 of them (67.6%) have no cost attached.
- 139 of the 623 activities (22.3%) have an administrative approval on file, the 4th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 139 activities have a technical approval on file.
- Its cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out.
- 38.3% of the payments are linked to a planned activity, the 10th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- 37 activities have no LSDG theme mapped; their planned cost is Rs 11.11 lakh.
- In 2025-2026: 115 activities (75 with no cost), Rs 87.68 lakh planned, Rs 13.11 lakh spent, 15.0% of the plan.
- In 2023-2024: 212 activities (178 with no cost), Rs 75.08 lakh planned, Rs 12.84 lakh spent, 17.1% of the plan.
- In 2020-2021: 52 activities, Rs 74.64 lakh planned, Rs 49.50 lakh spent, 66.3% of the plan.
- In 2021-2022: 12 activities, Rs 21.14 lakh planned, Rs 18.45 lakh spent, 87.3% of the plan.
- In 2022-2023: 20 activities, Rs 25.98 lakh planned, Rs 20.44 lakh spent, 78.7% of the plan.
- Water Conservation: 8 activities and Rs 40.75 lakh planned, with nothing spent.
- Women and child development: 117 activities, Rs 36.86 lakh planned, Rs 6.01 lakh spent.
- Agriculture: 23 activities and Rs 10.00 lakh planned, with nothing spent.
- Land improvement: 7 activities and Rs 10.00 lakh planned, with nothing spent.
- Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%).
- 131 works are marked ongoing, the 5th most of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 66 works planned in 2022-2023 or earlier are still marked ongoing. Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%).
- 8 works are marked abandoned, with Rs 5.34 lakh planned on them. 7 of them were planned in 2020-2021.
- 107 activities have photo evidence (248 uploads), the 4th most of 20 Gram Panchayats. The middle value is 79.

- Within Gram Panchayat Mendarajpur, spending measured against plan totals Rs 1.88 crore below plan across 6 sanctioning authority values. It is concentrated: (not recorded) accounts for 78.5% of it (Rs 1.47 crore below plan). The remaining 5 together account for Rs 40.44 lakh below plan. 484 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 1.47 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending measured against plan totals Rs 1.88 crore below plan across 7 output type values. It is concentrated: Code 101 accounts for 84.0% of it (Rs 1.58 crore below plan). The remaining 6 together account for Rs 30.03 lakh below plan. For size: Code 101 holds 23.9% of the 623 activities behind these totals, against 84.0% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Code 101 is 40.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending measured against plan totals Rs 1.88 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 39.7% (Rs 74.56 lakh below plan), then 2023-2024 at 33.1% (Rs 62.24 lakh below plan). The remaining 4 together account for Rs 51.09 lakh below plan. For size: 2025-2026 holds 18.5% of the 623 activities behind these totals, against 39.7% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending linked to a planned activity totals Rs 1.23 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 28.0% (Rs 34.33 lakh), then 2021-2022 at 25.2% (Rs 31.00 lakh). The remaining 4 together account for Rs 57.48 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending measured against plan totals Rs 1.88 crore below plan across 22 focus area values. It is spread across them without one standing out: the largest is Water Conservation at 21.7% (Rs 40.75 lakh below plan), then Women and child development at 16.4% (Rs 30.86 lakh below plan). The remaining 20 together account for Rs 1.16 crore below plan. For size: Water Conservation holds 1.3% of the 623 activities behind these totals, against 21.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Water Conservation is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending measured against sanction totals Rs 40.44 lakh below sanction across 22 focus area values. It is spread across them without one standing out: the largest is Sanitation at 22.4% (Rs 9.04 lakh below sanction), then Drinking water at 21.9% (Rs 8.88 lakh below sanction). The remaining 20 together account for Rs 22.52 lakh below sanction. For size: Sanitation holds 10.1% of the 623 activities behind these totals, against 22.4% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sanitation is 69.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, tied grant planned totals Rs 59.89 lakh across 22 focus area values. It is spread across them without one standing out: the largest is Drinking water at 50.5% (Rs 30.27 lakh), then Sanitation at 48.2% (Rs 28.87 lakh). The remaining 20 together account for Rs 75,000. For size: Drinking water holds 6.6% of the 623 activities behind these totals, against 50.5% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, untied grant planned totals Rs 2.60 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 39.9% (Rs 1.04 crore), then Theme 4 - Water Sufficient Village at 22.5% (Rs 58.37 lakh). The remaining 5 together account for Rs 97.56 lakh. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 42.2% of the 623 activities behind these totals, against 39.9% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-20 - Anything notable about Sharagada?

- used 5 of 8 findings, 511 words, 22 sentences, 23.2 words per sentence, 63 figures, 46% of the handed figures, 1 tries
- place facts used (22 of 61): A1, A2, A3, A4, A5, A6, A7, B, B, B, B, CT, D, C, E2, E3, E5, F1, F2, H1, G1, G3

Sharagada has the largest activity list in the 20-Gram-Panchayat sample: 920 planned activities, against a middle value of 602.5. However, 722 activities, or 78.5%, have no cost attached. Its planned cost is nevertheless Rs 6.51 crore, the fourth highest in the sample and above the middle value of Rs 3.10 crore. Scheme information is also incomplete: 827 rows have no scheme recorded and together account for Rs 3.77 crore, or 57.9% of planned cost. The activity count and the financial plan therefore need to be examined separately, alongside the missing cost and scheme fields.

Recorded sanctions and spending are the highest in the sample: Rs 2.74 crore has been sanctioned for activities with approvals on file, against a middle value of Rs 1.37 crore, while Rs 1.88 crore has been spent on planned activities, against a middle value of Rs 1.28 crore. Despite those high absolute amounts, spending is 28.9% of planned cost, the seventh-lowest ratio in the sample and below the middle value of 42.0%, leaving spending Rs 4.63 crore below plan. This gap is concentrated rather than evenly spread: 2020-2021 accounts for Rs 2.54 crore, or 54.9%, of it, when that year had Rs 2.90 crore planned and Rs 35.79 lakh spent. Annual spending ratios subsequently varied widely, from 12.3% in 2020-2021 to 76.5% in 2023-2024 and 72.4% in 2024-2025, before standing at 28.1% in 2025-2026.

The largest financial area for review is infrastructure and maintenance. Theme 6, Self-sufficient Infrastructure in Village, contains 243 activities with Rs 4.18 crore planned and Rs 82.17 lakh spent; it accounts for Rs 3.36 crore, or 72.6%, of the total amount below plan, with spending at 19.6% of its plan. Untied grant accounts for Rs 5.00 crore, or 76.9%, of planned cost, and 85.0% of that untied-grant plan—Rs 4.25 crore—is classified under Maintenance. More specifically, maintenance of community systems has 89 activities, Rs 3.02 crore planned and Rs 27.89 lakh spent.

Work-status records also warrant checking. No works are marked completed, while 19 are marked abandoned with Rs 1.19 crore planned on them; six of those abandoned works were planned in 2025-2026. Another 36 works planned in 2022-2023 or earlier remain marked ongoing even though Rs 87.38 lakh of their Rs 91.43 lakh planned cost, or 95.6%, has been spent. Separately, 72.7% of general-component spending—Rs 2.07 crore of Rs 2.84 crore—is associated with works marked ongoing.

Finally, approval and payment records require reconciliation. Only 93 of the 920 activities, or 10.1%, have an administrative approval on file, and 93 have a technical approval on file; this does not establish that the others are unapproved, because approval records may simply be missing. Five activities have an approval cost recorded without an approval record. The cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out, while only 29.7% of payments are linked to a planned activity, against a sample middle value of 42.2%. The next review should therefore focus on the large infrastructure and maintenance balances, the status of older and abandoned works, and the linkage between cashbook payments, approvals and planned activities.

### GEO-22 - What has been found in Attabira block?

- used 8 of 8 findings, 619 words, 26 sentences, 23.8 words per sentence, 90 figures, 76% of the handed figures, 2 tries
- place facts used (24 of 63): I4, J, A1, A3, A5, A6, A7, A2, B, B, B, F1, F2, D, A4, H1, H2, G1, G3, E1, E2, E5, E3, E4

Attabira’s figures are effectively those of Hirlipali Gram Panchayat, the block’s 1 GP in the data: both show 777 activities, Rs 2.46 crore planned, Rs 1.19 crore spent and spending at 48.3% of plan. The activity count is the 8th highest among 16 blocks, whose middle value is 712, but planned cost is the 4th lowest against a middle value of Rs 4.48 crore, and spending is the 5th lowest against Rs 1.40 crore. Spending as a share of plan is nevertheless the 5th highest, compared with a middle value of 36.6%; the recorded amount below plan is Rs 1.27 crore.

Costing is a prominent planning-record gap: 563 activities, or 72.5%, have no cost attached. This is particularly visible in recent plans—2023-2024 has 212 activities, 150 without cost; 2024-2025 has 233, 204 without cost; and 2025-2026 has 243, 209 without cost. The below-plan amount is largest in 2023-2024 at Rs 47.21 lakh, or 37.1%, followed by 2022-2023 at Rs 26.51 lakh, or 20.8%; the other four years together account for Rs 53.65 lakh. By focus area, Drinking water accounts for Rs 35.94 lakh below plan, or 28.2%, and Sanitation for Rs 23.84 lakh, or 18.7%. Drinking water also holds 10.7% of the activities, so its large share of the amount below plan should be read alongside the volume of work it contains.

Approval and classification records also require reconciliation. Administrative approval is on file for 89 of the 777 activities, or 11.5%, the 4th fewest among 16 blocks against a middle value of 104; 89 activities also have technical approval on file. An absent approval record does not establish that an activity was unapproved—the record may simply be missing. The approvals recorded are all attributed to the BDO, with Rs 1.25 crore sanctioned for activities having an approval on file. Separately, 688 activities, or 88.5%, have no scheme recorded. The 688 rows without a sanctioning authority account for Rs 1.17 crore below plan, or 91.8% of that total, while BDO-recorded rows account for Rs 10.48 lakh below plan. There are also 5 activities with an approval cost but no approval record, and 62 activities with no LSDG theme mapped, carrying Rs 34.45 lakh in planned cost.

The cashbook provides a broader financial view, showing Rs 1.58 crore received and Rs 1.60 crore paid out; 74.3% of payments are linked to a planned activity, the 3rd highest linkage among 16 blocks against a middle value of 46.5%. In the separate activity-linked spending view, expenditure totals Rs 1.06 crore across six fiscal years and is comparatively evenly spread: 2023-2024 accounts for Rs 26.50 lakh, or 24.9%, and 2022-2023 for Rs 25.73 lakh, or 24.2%.

Work-status entries warrant field verification. Attabira has 89 works marked ongoing and none marked completed. Another 52 works planned in 2022-2023 or earlier remain marked ongoing, with Rs 63.37 lakh of their Rs 70.00 lakh planned cost spent, or 90.5%. There are 29 works marked abandoned, carrying Rs 40.19 lakh in planned cost; 16 were planned in 2022-2023, representing 55.2% of the abandoned activities. Photo evidence is available for 76 activities through 166 uploads, the 6th fewest activities with evidence among 16 blocks against a middle value of 83.

Two cross-block concentrations stand out for follow-up. Attabira accounts for Rs 10.30 lakh, or 91.2%, of the Rs 11.30 lakh planned on abandoned Markets and fairs works across seven blocks, while holding 22.2% of the 36 activities behind that comparison. The sample’s single abandoned Agriculture activity is also in Attabira; the other 15 blocks have none. The immediate review priorities are therefore to reconcile missing cost, approval, scheme and sanctioning-authority records, and to verify older ongoing and abandoned works—particularly in Markets and fairs—alongside the absence of completed-status entries.

### GEO-24 - Is Lahunipara block an exception to anything?

- used 7 of 7 findings, 255 words, 11 sentences, 23.2 words per sentence, 17 figures, 62% of the handed figures, 1 tries
- place facts used (6 of 59): I4, J, A2, A3, A5, A6

Lahunipara’s records cover one Gram Panchayat, Haldikudar, and 356 of its 582 activities (61.2%) have no cost attached. 

Yes—its clearest exceptions concern the composition and classification of its plan and spending. It is the only one of the 16 blocks where Code 101 and Code 105 do not lead either total planned cost or untied-grant planned cost among output types. It also departs from the usual pattern in which those codes lead general-component spending. 

The same applies to types of work: Maintenance and New/Fresh do not lead Lahunipara’s total planned cost or untied-grant planned cost, unlike in most blocks. Balisankara is also an exception on both measures, while Khallikote is an additional exception for untied-grant planning. 

Lahunipara’s weakest spending relative to plan follows a different pattern too. Code 101 and Code 104 are its lowest-spending output types measured against plan, rather than the Code 101 and Code 105 pairing seen in 14 of the 16 blocks; its type-of-work pattern likewise differs from the usual Maintenance and New/Fresh pairing. 

These are repeated classification-pattern exceptions, not evidence that Lahunipara is unusual on every financial measure. Its planned cost of Rs 1.66 crore is the lowest of the 16 blocks and its spending of Rs 75.12 lakh is the second lowest, but its spending equals 45.3% of planned cost—the seventh-highest share, against a middle value of 36.6%. At review, the useful checks are therefore whether its output-type and work-type coding accurately reflects the local plan, and whether the large number of uncosted activities affects comparisons with other blocks.

### GEO-26 - How do the GPs in Sheragada block look?

- used 3 of 8 findings, 574 words, 25 sentences, 23.0 words per sentence, 83 figures, 43% of the handed figures, 2 tries
- place facts used (29 of 60): I4, J, A1, A3, A4, A5, A6, A7, A2, F1, F2, D, H1, B, B, B, B, CT, CT, C, C, C, E1, E2, E3, E5, E4, G1, G3

Sheragada’s results are effectively those of one Gram Panchayat: the data contain only Sharagada GP, with 920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent and spending equal to 28.9% of plan. The activity count is the 4th highest among 16 blocks, against a middle value of 712, while planned cost is also 4th highest, against a middle value of Rs 4.48 crore. For activities with an approval on file, Rs 2.74 crore has been sanctioned, and absolute spending is also 4th highest among the 16 blocks. However, the 28.9% spending-to-plan ratio is the 7th lowest, below the middle value of 36.6%, and spending is Rs 4.63 crore below plan.

The headline figures need to be read alongside substantial gaps in costing and approval records. Of the planned activities, 722 (78.5%) have no cost attached. Only 93 of the 920 activities (10.1%) have an administrative approval on file, although 93 also have a technical approval recorded. The approvals on file comprise 84 by the Gram Panchayat and 9 by the Sarpanch; five other activities have an approval cost recorded without an approval record. An activity without an approval on file is not necessarily unapproved—the record may simply be missing—so these are reconciliation points rather than findings of non-approval.

Activity numbers and financial size peaked in different years. The 2023-2024 and 2024-2025 plans account for 433 activities (47.1%) and 276 activities (30.0%) respectively, with the remaining four years accounting for 211. By contrast, 2020-2021 carries the largest planned cost: Rs 2.90 crore, or 44.5%, with Rs 35.79 lakh spent, equal to 12.3% of that year’s plan. In 2023-2024, 387 of the 433 activities had no cost, while spending was Rs 44.41 lakh against Rs 58.06 lakh planned, or 76.5%; in 2024-2025, 246 of 276 activities had no cost and spending was 72.4% of plan. In 2025-2026, the record shows 123 activities, 89 without cost, and Rs 21.42 lakh spent against Rs 76.25 lakh planned, or 28.1%.

The sector profile also separates activity volume from money. Theme 8, Village with Good Governance, accounts for 461 activities, or 50.1% of the total, but has only Rs 2.12 lakh planned and nothing spent. Theme 6, Self-sufficient Infrastructure in Village, has 243 activities, Rs 4.18 crore planned and Rs 82.17 lakh spent. Within that infrastructure picture, maintenance of community systems alone has 89 activities, Rs 3.02 crore planned and Rs 27.89 lakh spent, making it an important area for plan-versus-spending review. Sanitation records Rs 55.79 lakh spent against Rs 99.16 lakh planned, and drinking water Rs 39.12 lakh against Rs 87.11 lakh.

Work-status and payment records provide the clearest review agenda. The block has 85 works marked ongoing, none marked completed, and 19 marked abandoned with Rs 1.19 crore planned on them; six of the abandoned works were planned in 2025-2026. Among the ongoing works, 36 were planned in 2022-2023 or earlier, and Rs 87.38 lakh of their Rs 91.43 lakh planned cost—95.6%—has been spent, so their current status and supporting evidence warrant verification. Photo evidence is attached to 80 activities through 195 uploads. Separately, the cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out, while only 29.7% of payments are linked to a planned activity, compared with a middle value of 46.5% across the 16 blocks. The next review should therefore prioritise costing and approval-file completion, verification of old ongoing and abandoned works, and reconciliation of cashbook payments with planned activities and supporting records.

### GEO-29 - How is Khordha district doing overall?

- used 5 of 8 findings, 491 words, 20 sentences, 24.6 words per sentence, 63 figures, 33% of the handed figures, 1 tries
- place facts used (30 of 63): I4, J, A1, A2, A3, A4, A5, A6, A7, B, B, B, B, B, C, C, C, C, C, E1, E2, E3, E5, E4, G1, G3, F1, F2, H1, H2

Khordha shows comparatively high recorded spending against plan, alongside a large absolute gap, many uncosted activities and several records requiring reconciliation. The data cover only Bhubaneswar block and three Gram Panchayats—Andhrua, Barimunda and Itipur—so they should not be read as a district-wide picture. 

The district has 1,316 planned activities, the 4th most among nine districts, against a middle value of 1,129; 546 activities (41.5%) have no cost attached. Planned cost is Rs 5.95 crore, while Rs 4.06 crore has been sanctioned for activities with an approval on file and Rs 3.33 crore has been spent; both sanctioned and spent amounts are the 3rd highest among the nine districts. Spending equals 55.9% of planned cost—the highest district ratio, against a middle value of 35.9%—but remains Rs 2.63 crore below plan. No single Gram Panchayat accounts for the overall position: Andhrua holds 37.5% of activities, Rs 2.51 crore of planned cost and Rs 1.49 crore of spending, while the below-plan amounts are Rs 1.02 crore in Andhrua, Rs 90.99 lakh in Itipur and Rs 69.45 lakh in Barimunda. 

Annual performance has varied considerably. Spending was 80.2% of plan in 2020-2021 and 62.8% in 2022-2023, but 49.6% in 2023-2024 and 35.1% in 2025-2026; the intervening 2024-2025 figure was 68.7%. The three largest sector plans are sanitation, with Rs 1.27 crore planned and Rs 56.77 lakh spent; drinking water, with Rs 1.12 crore planned and Rs 76.04 lakh spent; and roads, with Rs 1.09 crore planned and Rs 85.43 lakh spent. Sanitation alone accounts for Rs 70.08 lakh below plan, followed by drinking water at Rs 35.86 lakh. Water conservation has 13 activities and Rs 11.46 lakh planned with nothing spent, while the poverty alleviation programme has 53 activities and Rs 9.00 lakh planned with nothing spent. 

Work-status records warrant field verification. Khordha has 353 works marked ongoing and only one marked completed, plus 21 marked abandoned with Rs 36.38 lakh planned on them; 10 abandoned works date from 2022-2023. Of particular relevance for review, 145 works planned in 2022-2023 or earlier remain marked ongoing, with Rs 1.85 crore spent against their Rs 2.15 crore planned cost (86.0%). Photo evidence is comparatively extensive: 293 activities have 4,154 uploads, the 2nd most among the nine districts. 

The clearest reconciliation priority is the connection between plans and payments. The cashbook records Rs 13.97 crore received and Rs 14.41 crore paid out, but only 23.1% of payments are linked to a planned activity—the lowest among nine districts, against a middle value of 47.0%. Administrative approvals are on file for 355 activities (27.0%) and technical approvals for 354; an absent approval record does not establish that approval was never given. In addition, 48 activities have an approval cost without an approval record, and 77 activities with Rs 59.20 lakh planned have no LSDG theme mapped. The next review should therefore focus on payment-to-plan linkage, missing cost and approval details, and the current position of older ongoing and abandoned works.

### GEO-30 - What has the analysis found in Koraput?

- used 7 of 8 findings, 583 words, 24 sentences, 24.3 words per sentence, 88 figures, 67% of the handed figures, 1 tries
- place facts used (28 of 63): I4, A1, A2, A3, A4, A5, A6, A7, J, J, D, B, B, C, C, F1, F2, D, H1, H2, CT, E1, E2, E3, E5, E4, G1, G3

Koraput’s records combine a large planning pipeline with relatively low recorded spending and substantial gaps in costing and work-status information. The district data covers 2 blocks and 2 Gram Panchayats. 

**Planning and spending.** Koraput has 1,455 planned activities, the 3rd most among 9 districts, against a middle value of 1,129; 695 activities, or 47.8%, have no cost attached. Planned cost is Rs 9.51 crore, the 3rd highest, while Rs 3.50 crore has been sanctioned for activities with approvals on file and Rs 3.16 crore has been spent. Spending equals 33.2% of planned cost, the 4th-lowest share among the 9 districts and below the middle value of 35.9%, leaving spending Rs 6.36 crore below plan. Recorded spending is also Rs 37.43 lakh below sanction, divided between Rs 21.44 lakh in Boipariguda and Rs 15.98 lakh in Laxmipur. 

**The shortfall is concentrated by place, year and focus area.** Boipariguda accounts for Rs 4.75 crore, or 74.7%, of the district’s spending-against-plan shortfall, while holding 44.5% of its activities; it has 647 activities, Rs 6.15 crore planned and Rs 1.41 crore spent, or 22.8% of plan. Laxmipur accounts for the remaining Rs 1.61 crore shortfall and has 808 activities, Rs 3.36 crore planned and Rs 1.75 crore spent, or 52.1% of plan. Boipariguda also holds Rs 5.23 crore, or 67.6%, of the district’s Rs 7.74 crore in untied-grant planning, compared with Rs 2.51 crore in Laxmipur. Across the district, untied grants account for 81.3% of planned cost and tied grants for 18.7%. 

The year 2023-2024 accounts for Rs 4.90 crore, or 51.5%, of Koraput’s planned cost and Rs 4.40 crore, or 69.2%, of its spending-against-plan shortfall. That year lists 454 activities, including 173 without costs, and spending of Rs 50.50 lakh, or 10.3% of plan. Recorded spending was also low in 2025-2026: Rs 28.29 lakh against Rs 1.25 crore planned, or 22.6%, across 333 activities, 197 of them without costs. 

Rural housing is the largest focus-area gap: 24 activities have Rs 2.13 crore planned and nothing spent, accounting for 33.5% of Koraput’s shortfall. Koraput accounts for 95.7% of the rural-housing shortfall across all 9 districts while holding 7.9% of the 305 activities behind that total. Drinking water follows within the district, with Rs 1.74 crore below plan, or 27.4% of Koraput’s shortfall; its records show 126 activities, Rs 2.61 crore planned and Rs 86.97 lakh spent. 

**Records requiring reconciliation.** A total of 281 activities, or 19.3%, have administrative approvals on file, and 281 have technical approvals; the recorded approving authorities are Sarpanch for 256 activities and BDO for 25. An absent approval record does not establish that approval was not given, but 5 activities additionally have an approval cost recorded without an approval record. Another 149 activities have no LSDG theme mapped and carry Rs 2.48 crore in planned cost, with Rs 12.74 lakh spent. 

There are 282 works marked ongoing and none marked completed or abandoned. Of these, 154 were planned in 2022-2023 or earlier and remain ongoing, with Rs 1.80 crore spent against Rs 2.00 crore planned, or 90.1%. Photo evidence exists for 244 activities through 615 uploads. The cashbook records Rs 6.26 crore received and Rs 5.66 crore paid out, with 55.8% of payments linked to a planned activity—the 2nd-highest share among the 9 districts. 

For review, the clearest priorities are to reconcile Boipariguda’s 2023-2024 plan and spending records, check the rural-housing entries showing no expenditure, address missing costs and theme mappings, and verify the status of long-running works against approvals, payments and photographs.

### GEO-32 - Sundergarh district - what should I look at?

- used 7 of 8 findings, 513 words, 23 sentences, 22.3 words per sentence, 71 figures, 54% of the handed figures, 1 tries
- place facts used (21 of 64): I4, A1, A3, A4, A5, A6, A7, A2, F1, F2, C, C, E1, E2, E3, E5, E4, B, B, G1, G3

Start by reconciling Sundargarh’s planning and approval records before interpreting its spending gap. The district records cover 2 blocks and 2 Gram Panchayats. They contain 1,129 planned activities, with Rs 3.88 crore planned, Rs 2.07 crore sanctioned for activities with an approval on file, and Rs 1.69 crore spent; spending is 43.5% of planned cost and Rs 2.19 crore below plan. However, 623 activities (55.2%) have no cost attached, while 162 activities (14.3%) have an administrative approval and 162 have a technical approval on file. An activity without an approval on file is not known to be unapproved—the document may simply be missing. Of particular importance, 967 rows have no sanctioning authority recorded and account for Rs 1.81 crore below plan; separately, spending against sanction is Rs 37.66 lakh below sanction. The first review should therefore check missing costs, approval documents and sanctioning-authority fields rather than treating the entire gap below plan as an implementation shortfall.

Drinking water and sanitation are the clearest sector priorities. Drinking water has 88 activities, Rs 1.04 crore planned and Rs 39.63 lakh spent; sanitation has 207 activities, Rs 80.40 lakh planned and Rs 25.22 lakh spent. Drinking water accounts for Rs 64.45 lakh below plan (29.4% of the district gap), followed by sanitation at Rs 55.17 lakh (25.2%). They also have the two largest gaps against sanction: sanitation at Rs 12.29 lakh (32.6%) and drinking water at Rs 8.79 lakh (23.3%). Roads warrant a parallel voucher and work-record check: they account for the largest voucher-linked spending, Rs 39.90 lakh (23.6%), and the largest share of untied-grant planning among focus areas, Rs 57.84 lakh (22.3%).

At Gram Panchayat level, distinguish the gap against plan from the gap against sanction. Karuabahal accounts for Rs 1.28 crore below plan (58.6%), and Haldikudar for Rs 90.62 lakh (41.4%). Against sanction, Haldikudar accounts for Rs 24.83 lakh (65.9%) and Karuabahal for Rs 12.82 lakh (34.1%); Haldikudar’s spending is 75.2% of sanction. Both Gram Panchayats need plan reconciliation, with Haldikudar particularly relevant for reviewing spending against recorded sanctions.

Physical-status reporting then needs field verification. The records show 160 works marked ongoing, none marked completed, and 17 marked abandoned with Rs 29.26 lakh planned on them; 7 of the abandoned works were planned in 2021-2022. In addition, 95 works planned in 2022-2023 or earlier remain marked ongoing, with Rs 94.33 lakh of their Rs 1.18 crore planned cost spent (80.3%). Check whether these statuses and completion records are current, and compare them with the available evidence: 103 activities have photo evidence, comprising 603 uploads.

Recent years deserve particular attention during this exercise. In 2024-2025, 148 of 245 activities had no cost, with Rs 87.63 lakh planned, Rs 28.13 lakh spent and spending at 32.1% of plan; in 2025-2026, 253 of 357 activities had no cost, with Rs 50.17 lakh planned, Rs 18.01 lakh spent and spending at 35.9%. Finally, use the cashbook to support voucher reconciliation: it shows Rs 2.91 crore received and Rs 2.54 crore paid out, with 66.5% of payments linked to a planned activity, the highest proportion among the 9 districts.

### L01 - What should I know about Kandhamal?

- used 5 of 8 findings, 423 words, 17 sentences, 24.9 words per sentence, 59 figures, 39% of the handed figures, 1 tries
- place facts used (29 of 62): I4, J, A1, A3, A5, A4, A6, A7, B, B, B, B, B, B, C, C, C, C, E1, E5, E2, E3, E4, A2, H2, F1, H1, G1, G3

Kandhamal’s data covers only Khajuripada block and one Gram Panchayat, so it is a narrow view of the district. It records 573 planned activities with a planned cost of Rs 3.48 crore—the second-lowest planned cost among nine districts—and Rs 58.17 lakh spent, the lowest. Spending is 16.7% of planned cost, also the lowest among the nine, and Rs 2.90 crore below plan; Rs 1.14 crore is sanctioned for activities with an approval on file, again the lowest. 

Recent annual records show particularly low spending against plan. In 2025-2026, 106 activities carried Rs 1.06 crore in planned cost but Rs 5.10 lakh in spending, or 4.8%; in 2023-2024, spending was Rs 9.95 lakh against Rs 87.75 lakh planned, or 11.3%. Spending was 21.3% of plan in 2024-2025, compared with 25.3% in 2020-2021, 33.5% in 2021-2022 and 32.7% in 2022-2023. 

Drinking water and maintenance of community systems dominate the costed portfolio: drinking water has Rs 89.50 lakh planned and Rs 18.76 lakh spent, while maintenance has Rs 68.83 lakh planned and Rs 13.70 lakh spent. Roads have Rs 33.50 lakh planned across four activities with nothing spent, and land improvement has Rs 46.25 lakh planned with Rs 98,599 spent. Theme 6—Self-sufficient Infrastructure in Village—accounts for Rs 1.90 crore, or 67.9%, of the Rs 2.80 crore in untied-grant planning; tied-grant planning is recorded only in drinking water, at Rs 39.48 lakh, and sanitation, at Rs 29.01 lakh. 

The work-status and evidence records warrant field verification. Of 132 works marked ongoing, 42 were planned in 2022-2023 or earlier; these older works have spent Rs 24.82 lakh of their Rs 38.51 lakh planned cost, or 64.4%. Seventeen works are marked abandoned with Rs 24.81 lakh planned, including 16 planned in 2022-2023, while only three works are marked completed. Photo evidence exists for 75 activities through 239 uploads, the fewest activities with evidence among the nine districts. 

Record completeness should be reconciled alongside implementation. Costs are missing for 241 activities, or 42.1%, including 167 of the 241 activities planned in 2023-2024; 437 activities have neither a scheme nor a fund component recorded, and 34 activities with Rs 5.70 lakh planned have no LSDG theme mapped. Only 136 activities have an administrative approval on file, although this does not establish that the others are unapproved because records may be missing; two activities have an approval cost but no approval record. Finally, the cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out, with 47.0% of payments linked to a planned activity, making payment-to-activity linkage another item for review.

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 400 words, 15 sentences, 26.7 words per sentence, 52 figures, 84% of the handed figures, 2 tries

Within the sample, no single block leads every expenditure view. Bhubaneswar and Rangeilunda are the largest contributors to overall spending, Rangeilunda and Barpali lead the year-specific planned-activity figures, and Rangeilunda, followed by Kalimela, accounts for the largest amounts below plan.

Overall spending totals Rs 25.35 crore across 16 blocks, with Bhubaneswar at 13.1% (Rs 3.33 crore) and Rangeilunda at 10.8% (Rs 2.73 crore), and no single block standing out. The monthly planned-activity view is similar: Rs 24.00 crore in total, with Bhubaneswar at 13.6% (Rs 3.26 crore) and Rangeilunda at 10.7% (Rs 2.57 crore); Bhubaneswar holds 25.0% of the 8,529 vouchers against 13.6% of the spending. Bhubaneswar also has the highest cashbook money paid out in 4/6 fiscal years, with no clear pattern in 2024-2025 and a different pattern in 2025-2026.

The annual figures provide sharper voucher-reconciliation leads. In 2020-2021, planned-activity spending totals Rs 42.43 lakh, with Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh); Rangeilunda holds 8.7% of the 1,418 vouchers against 38.4% of the spending. In 2021-2022, the total is Rs 4.16 crore, led by Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh); Barpali holds 4.3% of the 1,318 vouchers against 18.3% of the spending. These spending-versus-voucher shares warrant reconciling the totals with the underlying records, but do not by themselves indicate irregularity.

Rangeilunda also leads the below-plan measure: spending is Rs 51.96 crore below plan across 16 blocks, with Rangeilunda at 17.5% (Rs 9.11 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan); Rangeilunda holds 9.2% of the 12,704 activities. More broadly, Bheden leads on several measures in 6/9 cases, but Barpali leads its exceptions for planned-activity spending, sanction records and sanctioned amount; Bhubaneswar and Rangeilunda lead on several measures in 5/9 cases, while Rangeilunda and Tangi Choudwar lead on average payment amount.

Planned-activity spending is not uniformly increasing: it rises over calendar quarter in 9/16 blocks, with Barpali, Bheden and Rangeilunda among the exceptions showing different patterns. Separately, WORK ONGOING accounts for the majority of voucher-linked spending in 14/16 blocks, with no clear pattern in Boipariguda and Laxmipur. For spending measured against plan, Khallikote is the sole exception to an even spread across fund components; for spending measured against sanction, Khallikote and Laxmipur are the exceptions to an even spread across work types. These are local distribution checks, not indications of higher spending.

### L03 - What is unusual about water supply works?

- used 11 of 11 findings, 368 words, 16 sentences, 23.0 words per sentence, 45 figures, 71% of the handed figures, 2 tries

Water is prominent in local plans, but spending records show substantial gaps against both plans and sanctions. Drinking water and Sanitation lead tied-grant planning in 19/20 Gram Panchayats; Bheden is the exception, where Roads and Sanitation lead. The same two focus areas have the lowest spending against sanction in 7/9 districts, with different lowest-spending combinations in Ganjam and Rayagada. Untied-grant planning follows a different pattern: Theme 6 - Self-sufficient Infrastructure in Village leads in 18/20 Gram Panchayats, while Kalimela is led by Theme 4 - Water Sufficient Village and Boipariguda by an unmapped theme.

Within Theme 4 - Water Sufficient Village, spending is Rs 1.39 crore below sanction across 13 asset categories. Drinking water supply structures account for Rs 66.60 lakh below sanction, or 47.8%, followed by Water Sources & Structures at Rs 53.00 lakh below sanction, or 38.0%; spending on drinking water supply structures is 78.2% when expressed as a ratio rather than an amount.

For drinking water supply structures specifically, spending is Rs 2.26 crore below plan across 20 Gram Panchayats. Laxmipur accounts for Rs 34.96 lakh below plan, or 15.5%, and Bandhpali for Rs 24.70 lakh, or 10.9%; Laxmipur’s corresponding ratio is 36.0%. Measured against sanction, the shortfall is Rs 66.60 lakh, with Andhrua accounting for Rs 14.10 lakh, or 21.2%, and a ratio of 42.1%; Itipur accounts for Rs 6.39 lakh, or 9.6%.

Record completeness also needs attention. Among drinking water supply structure records, 104 rows have no sanctioning authority on file; these account for Rs 1.58 crore below plan, or 69.8% of the shortfall attributed across sanctioning-authority values. The same unrecorded group accounts for all Rs 3.77 lakh of planned money on abandoned works. By location, that abandoned-work amount is confined to Chikilli, with Rs 2.15 lakh or 57.2%, and Govindapur, with Rs 1.61 lakh or 42.8%.

Two further patterns merit targeted checking rather than a general conclusion about performance. Voucher-linked spending on drinking water supply structures totals Rs 2.42 crore, with Sharagada recording Rs 31.18 lakh, or 12.9%, and Kalimela Rs 20.83 lakh, or 8.6%. Separately, the entire Rs 1.79 lakh of SC-labelled spending in this asset category is recorded in Kalyansinghpur, with the other 19 Gram Panchayats together recording Rs 0.

### L04 - what should I know about Cuttack?

- used 7 of 8 findings, 634 words, 27 sentences, 23.5 words per sentence, 88 figures, 58% of the handed figures, 1 tries
- place facts used (30 of 63): I4, A1, A3, A2, A4, A5, A6, A7, J, J, C, C, C, C, CT, D, E1, E2, E3, E5, E4, B, B, B, G1, G3, F1, F2, H1, H2

Cuttack’s records cover two blocks and two Gram Panchayats, so these findings describe a small part of the district rather than district-wide performance. They contain 1,104 planned activities, the fourth-fewest among nine districts, with a planned cost of Rs 5.35 crore. A substantial recording gap is that 465 activities, or 42.1%, have no cost attached. Against plan, Rs 2.33 crore has been sanctioned for activities with approvals on file and Rs 2.17 crore has been spent; spending is 40.5% of planned cost, above the nine-district middle value of 35.9%, but remains Rs 3.18 crore below plan. 

The clearest geographical contrast is between the two blocks. Baranga recorded 565 activities, Rs 2.34 crore planned and Rs 1.24 crore spent, equivalent to 52.9% of plan; Tangi Choudwar recorded 539 activities, Rs 3.00 crore planned and Rs 92.85 lakh spent, or 30.9%. At Gram Panchayat level, Govindapur holds Rs 3.00 crore, or 56.2%, of planned cost, while Dadhapatna holds Rs 2.34 crore, or 43.8%. Dadhapatna accounts for 57.1% of spending and Govindapur for 42.9%; Govindapur’s shortfall against plan is Rs 2.07 crore, compared with Rs 1.10 crore in Dadhapatna. Govindapur also accounts for 4,269 of the 6,003 people reported across the two Gram Panchayats, or 71.1% of the population. This makes the lower spending ratio in Tangi Choudwar and Govindapur’s larger shortfall useful starting points for review, without treating either as evidence of why spending differs. 

Planning is concentrated in infrastructure and sanitation. Roads account for only 65 activities but Rs 1.53 crore planned and Rs 55.04 lakh spent; roads also represent 41.6% of the Rs 3.69 crore of untied-grant planning while holding 5.9% of activities. Drinking water has 103 activities, Rs 92.11 lakh planned and Rs 49.66 lakh spent. Sanitation is the largest activity group, with 343 activities, or 31.1% of the total, but records Rs 23.63 lakh spent against Rs 91.72 lakh planned; maintenance of community systems has 162 activities, Rs 41.62 lakh planned and Rs 14.47 lakh spent. Theme 6, Self-sufficient Infrastructure in Village, contains 481 activities, Rs 3.11 crore planned and Rs 1.23 crore spent, and accounts for 84.3% of untied-grant planning. Overall, Rs 1.65 crore of planned cost is tied grant and Rs 3.69 crore is untied grant. 

Work-status records warrant direct verification. Cuttack has 181 works marked ongoing and none marked completed, alongside 125 marked abandoned with Rs 47.92 lakh planned on them; 95 of the abandoned works were planned in 2023–2024. In addition, 90 works planned in 2022–2023 or earlier remain marked ongoing, with Rs 1.24 crore spent against their Rs 1.34 crore planned cost, or 92.1%. Photo evidence exists for 166 activities through 394 uploads, providing a starting set for checking whether work status, expenditure and field evidence agree. 

The annual pattern also points to 2023–2024 for closer examination: that year has 551 activities, including 275 without costs, with Rs 1.30 crore planned and Rs 33.19 lakh spent, or 25.5% of plan. Spending ratios were 48.1% in 2024–2025 and 52.1% in 2025–2026, while missing costs persisted in 103 and 87 activities respectively. 

Finally, reconciliation of financial and approval records is a priority. The cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out, but only 23.8% of payments are linked to a planned activity—the second-lowest share among nine districts, against a middle value of 47.0%. Administrative and technical approvals are on file for 181 activities each, meaning 16.4% of activities have an administrative approval recorded; activities without a record should not automatically be treated as unapproved because the record may be missing. Three activities have an approval cost but no approval record, and 38 activities with Rs 7.02 lakh planned have no LSDG theme mapped. Together with the missing activity costs, these are specific record sets for the next review to reconcile before drawing conclusions about implementation.

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 326 words, 15 sentences, 21.7 words per sentence, 42 figures, 97% of the handed figures, 2 tries

Sanction records are spread across districts rather than dominated by one: there are 2,040 sanctions across 9 districts, with Bargarh accounting for 17.7% (362 sanctions), Ganjam for 17.5% (356 sanctions), and the remaining 7 districts together for 1,322 sanctions. Bargarh’s share broadly matches its workload: it holds 18.1% of the 8,529 vouchers, compared with 17.7% of sanction records.

The picture is more differentiated when sanctions are viewed by sanctioning authority. Sarpanch sanctions total Rs 16.77 crore across 9 districts, led by Khordha at 21.7% (Rs 3.64 crore) and Koraput at 19.0% (Rs 3.19 crore); the remaining 7 districts together account for Rs 9.94 crore. Khordha also holds 23.3% of the 1,319 activities behind these totals. BDO sanctions are much more concentrated geographically: of Rs 5.36 crore across 4 districts, Bargarh accounts for 68.8% (Rs 3.69 crore), while the remaining 3 together account for Rs 1.68 crore. Bargarh holds 66.0% of the 347 activities behind the BDO total. Thus, the overall absence of a dominant district should not obscure the concentration of BDO sanctions in Bargarh.

Over fiscal years, both total sanctioned amount and average sanctioned amount per Gram Panchayat-year are decreasing in 5 of 9 districts. Kandhamal is the exception on both measures, showing an increase, while Khordha and Ganjam show no clear pattern on either measure.

The composition of sanctioned work is broadly consistent across districts. Code 101 has the highest sanctioned amount among output types in 7 of 9 districts, with Khordha and Ganjam following different patterns. Code 101 and Code 105 together lead in 8 of 9 districts; Malkangiri is the exception, where Code 101 and Code 104 lead. New/Fresh work has the highest sanctioned amount among work types in 7 of 9 districts, again with Khordha and Ganjam as the exceptions. Khordha and Ganjam therefore stand out both for their lack of a clear fiscal-year trend and for their different work composition, while Malkangiri’s distinction is limited to the leading output-type combination.

### L06 - What should I know about Kalimela?

- used 4 of 8 findings, 489 words, 21 sentences, 23.3 words per sentence, 86 figures, 35% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (27 of 61): I4, J, A1, A3, A6, A7, A4, B, B, B, B, B, B, A2, C, C, C, E1, E2, E3, E5, E4, H2, F1, F2, G1, G3

Kalimela’s records cover one Gram Panchayat, also named Kalimela, with 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent and spending at 23.0% of plan. The block has the 5th-most planned activities and the 2nd-highest planned cost among 16 blocks, but the 4th-lowest spending share; the corresponding medians are 712 activities, Rs 4.48 crore and 36.6%. Spending is Rs 5.90 crore below plan, while Rs 2.08 crore has been sanctioned for activities with an approval on file. 

The yearly pattern changed markedly after 2022-2023. Spending was 93.6% of plan in 2020-2021, 51.5% in 2021-2022 and 80.6% in 2022-2023. In 2023-2024, there were 335 activities, including 196 with no cost, with Rs 2.62 crore planned and Rs 28.94 lakh spent, or 11.1%; in 2024-2025, there were 268 activities, including 72 with no cost, with Rs 3.00 crore planned and Rs 31.60 lakh spent, or 10.5%. In 2025-2026, 169 activities, including 124 with no cost, had Rs 58.60 lakh planned and Rs 11.20 lakh spent, or 19.1%. Across the full record, 392 activities, or 46.0%, have no cost attached. 

Drinking water is the largest focus area by planned cost: 166 activities, Rs 3.74 crore planned and Rs 60.98 lakh spent. It accounts for 48.8% of planned cost while holding 19.5% of the activities. Two other sizeable entries show nothing spent: land improvement has 57 activities and Rs 73.95 lakh planned, while the poverty alleviation programme has 114 activities and Rs 37.09 lakh planned. 

Work-status records also warrant verification. Kalimela has 154 works marked ongoing, 13 marked completed out of 17 completed works in the whole sample, and 22 marked abandoned with Rs 2.72 lakh planned on them; 21 of the abandoned works were planned in 2024-2025. Another 55 works planned in 2022-2023 or earlier remain marked ongoing, with Rs 89.63 lakh of their Rs 1.04 crore planned cost spent, or 86.0%. Photo evidence is available for 129 activities through 553 uploads, the 5th-most among the 16 blocks, against a median of 83 activities. 

Record reconciliation is therefore as important as the spending review. Separately, 684 rows have no fund component on file, representing 80.3% of activities, and 684 rows have no scheme on file; the rows without a scheme account for Rs 5.57 crore, or 72.7% of planned cost. Uncategorised assets hold 57.5% of activities and 28.0% of planned cost, or Rs 2.14 crore, while 49 activities have no LSDG theme mapped and carry Rs 34.90 lakh in planned cost. 

Approval and payment links also need attention. Administrative approval is on file for 168 of the 852 activities, or 19.7%, and 168 activities have technical approval on file; an activity without an approval on file is not known to be unapproved, as the record may simply be missing. The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, with 33.3% of payments linked to a planned activity—the 6th-lowest share among 16 blocks, against a median of 46.5%.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 1 Gram Panchayat in the data.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 392 of them (46.0%) have no cost attached.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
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

### L07 - How are untied funds being used?

- used 15 of 15 findings, 413 words, 17 sentences, 24.3 words per sentence, 62 figures, 73% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Untied planning is led by Theme 6 - Self-sufficient Infrastructure in Village in 18/20 Gram Panchayats; Boipariguda instead has Unmapped LSDG theme in the lead, while Kalimela is led by Theme 4 - Water Sufficient Village. Theme 6 accounts for Rs 30.07 crore of untied grant planned, almost entirely through Public Works at 99.7% (Rs 29.98 crore); Beneficiary Oriented Programmes account for Rs 9.00 lakh. However, scheme details need reconciliation: 4,036 Theme 6 rows have no scheme recorded, and this group accounts for 62.6% of planned untied funds, or Rs 18.84 crore.

The type-of-work pattern is broadly oriented towards new works, with New/Fresh highest in 6/7 LSDG themes; Theme 1 - Poverty Free and Enhanced Livelihoods Village is the exception, with no clear pattern. Maintenance and New/Fresh lead in 8/9 districts, with Sundargarh showing a different pattern. Across all social composition groups, ALL/ General public accounts for the majority of untied grant planned. Code 101 and Code 105 are the leading output types in 18/20 Gram Panchayats; Boipariguda is led by Code 101 and Code 103, while Haldikudar has a different pattern.

Asset classification is another area requiring attention. Under the Uncategorised asset category, Rs 17.92 crore is planned across 30 focus areas, led by Maintenance of community system at 21.0% (Rs 3.77 crore) and Rural housing at 12.4% (Rs 2.23 crore); the remaining 28 focus areas together account for Rs 11.92 crore.

Theme 8 - Village with Good Governance shows a more specific infrastructure emphasis. Its Rs 3.57 crore of untied grant planned is concentrated in Buildings, which account for 74.2% (Rs 2.64 crore) but only 7.2% of the 1,748 activities. By focus area, GP Office Infrastructure accounts for 57.3% (Rs 2.04 crore) and Poverty allevation programme for 42.7% (Rs 1.52 crore). Untied funds account for 88.3% (Rs 1.19 crore) of the theme’s Rs 1.35 crore in general-component spending and 92.9% (Rs 1.07 crore) of its Rs 1.15 crore in voucher-linked spending. Spending is Rs 21.03 lakh below sanction overall, including Rs 13.35 lakh below sanction for Untied and Rs 7.67 lakh below sanction for Other; untied spending against sanction is 88.9%.

Boipariguda warrants particular attention because of its concentration in two planning categories. It accounts for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore planned for Rural housing, while holding 2.0% of the 305 activities. It also accounts for 66.4% (Rs 2.29 crore) of the Rs 3.44 crore planned for Beneficiary Oriented Programmes, while holding 4.5% of the 3,286 activities.

What the officer sees instead:

```
- Within LSDG theme Theme 8 - Village with Good Governance, untied grant planned totals Rs 3.57 crore across 5 asset category values. It is concentrated: Buildings accounts for 74.2% of it (Rs 2.64 crore). The remaining 4 together account for Rs 92.15 lakh. For size: Buildings holds 7.2% of the 1,748 activities behind these totals, against 74.2% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending, general component totals Rs 1.35 crore across 3 tied or untied grant values. It is concentrated: Untied accounts for 88.3% of it (Rs 1.19 crore). The remaining 2 together account for Rs 15.81 lakh. 1,681 rows carry no tied or untied grant on file; they are counted here as (not recorded) and account for Rs 0. For size: Untied holds 94.0% of the 67 activities behind these totals, against 88.3% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across 5 scheme values. It is concentrated: (not recorded) accounts for 62.6% of it (Rs 18.84 crore). The remaining 4 together account for Rs 11.24 crore. 4,036 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 18.84 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, voucher-linked spending totals Rs 1.15 crore across 3 tied or untied grant values. It is concentrated: Untied accounts for 92.9% of it (Rs 1.07 crore). The remaining 2 together account for Rs 8.14 lakh. 1,681 rows carry no tied or untied grant on file; they are counted here as (not recorded) and account for Rs 0. For size: Untied holds 94.0% of the 67 activities behind these totals, against 92.9% of voucher-linked spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, untied grant planned totals Rs 3.57 crore across 2 focus area values. It is spread across them without one standing out: the largest is GP Office Infrastructure at 57.3% (Rs 2.04 crore), then Poverty allevation programme at 42.7% (Rs 1.52 crore). For size: GP Office Infrastructure holds 6.2% of the 1,748 activities behind these totals, against 57.3% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, untied grant planned totals Rs 2.23 crore across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore). The remaining 19 together account for Rs 9.50 lakh. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against sanction totals Rs 21.03 lakh below sanction across 3 tied or untied grant values. It is spread across them without one standing out: the largest is Untied at 63.5% (Rs 13.35 lakh below sanction), then Other at 36.5% (Rs 7.67 lakh below sanction). The one remaining, (not recorded), accounts for Rs 0. 1,681 rows carry no tied or untied grant on file; they are counted here as (not recorded) and account for Rs 0. For size: Untied holds 94.0% of the 67 activities behind these totals, against 63.5% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Untied is 88.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across 2 activity type values. It is concentrated: Public Works accounts for 99.7% of it (Rs 29.98 crore). The one remaining, Beneficiary Oriented Programmes, accounts for Rs 9.00 lakh. For size: Public Works holds 80.8% of the 4,693 activities behind these totals, against 99.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Uncategorised, untied grant planned totals Rs 17.92 crore across 30 focus area values. It is spread across them without one standing out: the largest is Maintenance of community system at 21.0% (Rs 3.77 crore), then Rural housing at 12.4% (Rs 2.23 crore). The remaining 28 together account for Rs 11.92 crore. For size: Maintenance of community system holds 11.2% of the 8,439 activities behind these totals, against 21.0% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all Gram Panchayats (18/20), Code 101 and Code 105 lead in untied grant planned among output type values. Exception: Boipariguda (Code 101 and Code 103 lead in untied grant planned among output type values); Haldikudar (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within activity type Beneficiary Oriented Programmes, untied grant planned totals Rs 3.44 crore across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 66.4% of it (Rs 2.29 crore). The remaining 19 together account for Rs 1.16 crore. For size: Boipariguda holds 4.5% of the 3,286 activities behind these totals, against 66.4% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all Gram Panchayats (18/20), Theme 6 - Self-sufficient Infrastructure in Village has the highest untied grant planned among LSDG theme values. Exception: Boipariguda (Unmapped LSDG theme has the highest untied grant planned among LSDG theme values); Kalimela (Theme 4 - Water Sufficient Village has the highest untied grant planned among LSDG theme values)
   (ranked 20 of 32 in the current feed)

- Across most districts (8/9), Maintenance and New/Fresh lead in untied grant planned among type of work values. Exception: Sundargarh (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), New/Fresh has the highest untied grant planned among type of work values. Exception: Theme 1 - Poverty Free and Enhanced Livelihoods Village (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, ALL/ General public accounts for the majority of untied grant planned among who the work is for values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-02 - What does the analysis say about photo evidence?

- used 19 of 20 findings, 390 words, 16 sentences, 24.4 words per sentence, 55 figures, 66% of the handed figures, 2 tries

Photo evidence is recorded for 1,675 activities across all 20 Gram Panchayats, without one GP dominating: Laxmipur accounts for 9.4% (158 activities), Kalimela for 7.7% (129), and the remaining 18 GPs together for 1,388 activities; the same total of 1,675 is recorded under Costed activities.

Activity coverage and photograph volume need to be read separately. Under XV Finance Commission, 1,254 activities have photo evidence across 19 GPs, led by Laxmipur with 8.7% (109 activities) and Kalimela with 8.5% (107). The scheme’s 7,090 geotagged photo uploads are much more concentrated: Itipur accounts for 49.7% (3,527 uploads), followed by Kalimela with 6.9% (488), while Itipur holds 6.4% of the 1,502 activities behind these totals. Itipur’s activity and upload records are therefore a clear candidate for reconciliation, although this concentration alone does not establish why the volume is high.

Several administrative patterns recur. Sarpanch accounts for the majority of geotagged uploads in every fiscal year and has the highest activities with photo evidence in 6/7 LSDG themes; Theme 1 - Poverty Free and Enhanced Livelihoods Village shows no clear pattern. XV Finance Commission accounts for the majority of uploads in 5/6 fiscal years, except 2024-2025, while Drinking water and Sanitation lead among focus areas in 5/6 years, except 2025-2026. WORK ONGOING accounts for the majority of uploads in 17/20 GPs, with no clear pattern in Boipariguda, Chikilli or Laxmipur. Code 101 leads in 19/20 GPs, except Chikilli; at district level, Code 101 and Code 105 lead in 8/9 districts, while Kandhamal is led by Code 101 and Code 106. Maintenance and New/Fresh similarly lead in 8/9 districts, with Kandhamal showing a different pattern. Tied Grant accounts for the majority of uploads across all social composition groups, and Mixed leads among those groups in 6/7 themes, except Theme 4 - Water Sufficient Village.

Some categories have very small or highly concentrated photo-evidence counts. Within Theme 8 - Village with Good Governance, all 59 activities with photo evidence are Public Works; GP Office Infrastructure accounts for 83.1% (49 activities), and Poverty allevation programme for 10 activities. Beneficiary Oriented Programmes has only 2 activities with photo evidence—one each in Govindapur and Itipur—Agriculture has 1, in Itipur, and Uncategorised has 2, both in Dadhapatna. These small totals are suitable for record checks at review, but should not be treated as evidence about implementation quality or its causes.

### MEA-03 - Anything about technical sanction?

- used 17 of 17 findings, 444 words, 17 sentences, 26.1 words per sentence, 73 figures, 92% of the handed figures, 1 tries

Sarpanch accounts for the majority of activities with technical approval in all fiscal years. In Theme 6 - Self-sufficient Infrastructure in Village, Sarpanch accounts for 63.0% (413 activities) of the 656 approvals, with the remaining 11 sanctioning authorities accounting for 243 activities. The theme’s scheme pattern is more evenly divided: XV Finance Commission accounts for 52.4% (344 activities), 5TH STATE FINANCE COMMISSION for 45.4% (298 activities), and the remaining 3 schemes together for 14 activities. Across fiscal years more broadly, XV Finance Commission holds the majority in 5/6 years, with 2024-2025 showing no clear pattern. Theme 4 - Water Sufficient Village is more concentrated, with XV Finance Commission accounting for 83.2% (475 activities) of 571 approvals and the remaining 4 schemes accounting for 96 activities. Theme 8 - Village with Good Governance has 67 approvals: 5TH STATE FINANCE COMMISSION accounts for 50.7% (34 activities), XV Finance Commission for 44.8% (30 activities), and the remaining 4 schemes together for 3 activities.

Drinking water and Sanitation lead among focus areas in all fiscal years. Code 101 accounts for the majority of approvals in 19/20 Gram Panchayats; Chikilli is the exception, with no clear pattern. At district level, Code 101 and Code 105 lead in 7/9 districts, while Sundargarh and Malkangiri instead have Code 101 and Code 104 leading. Code 110 has only 2 approved activities across the 20 Gram Panchayats—1 each in Boipariguda and Kalimela, representing 50.0% each—with 0 activities across the remaining 18. WORK ONGOING accounts for the majority of approvals in 17/20 Gram Panchayats; Boipariguda, Chikilli and Laxmipur show no clear status pattern.

Across social composition groups, Mixed accounts for the majority of approvals in all fiscal years, Tied Grant has the highest count among fund components, and Other has the lowest count among tied or untied grant values. Approval records peak at 2024-2025 in 2/3 social composition groups, while Mixed shows no clear pattern. In 6/7 LSDG themes, 10,000 people and above and Under 2,500 people are the lowest population bands; the exception is Theme 1 - Poverty Free and Enhanced Livelihoods Village, where 5,000 to 10,000 people and Under 2,500 people are lowest.

For review, Chikilli is the recurring Gram Panchayat exception: it has the lowest approval count in 5/6 fiscal years, with no clear pattern in 2023-2024, and also departs from the Code 101 and WORK ONGOING patterns. Record reconciliation should also note that Theme 6 has 4,036 rows with no scheme on file and 4,036 rows with no sanctioning authority on file, each accounting for 0 approved activities. Theme 4 and Theme 8 have 1,002 and 1,681 rows respectively with no scheme on file, again accounting for 0 approved activities.

### MEA-05 - How is the tied grant behaving?

- used 19 of 20 findings, 496 words, 18 sentences, 27.6 words per sentence, 77 figures, 52% of the handed figures, 1 tries

In this sample, tied-grant planning is broadly dispersed, with concentration emerging in particular panchayats, work categories and record fields rather than one panchayat dominating throughout. Within the Tied Grant fund component, Rs 10.91 crore is planned across 19 Gram Panchayats; Sharagada is the largest at 10.3% (Rs 1.13 crore), followed by Biswamathpur at 7.6% (Rs 82.71 lakh). Annual planned amounts are Rs 3.12 crore in 2020-2021, Rs 3.26 crore in 2021-2022, Rs 3.13 crore in 2022-2023, Rs 2.46 crore in 2023-2024, Rs 2.52 crore in 2024-2025 and Rs 3.18 crore in 2025-2026, each spread across 20 Gram Panchayats.

Bheden and Sharagada warrant attention in specific slices. Bheden accounts for 25.0% (Rs 79.27 lakh) of the 2025-2026 planned amount while holding 8.2% of that year’s 2,914 activities. In the separate work-type and status views, it accounts for 13.3% (Rs 1.54 crore) of the Rs 11.58 crore planned for New/Fresh work against 6.4% of 11,047 activities, and 19.5% (Rs 84.86 lakh) of the Rs 4.36 crore under Activity Approved against 6.8% of 10,108 activities. Sharagada’s clearest concentration is in Maintenance: it holds 22.7% (Rs 1.24 crore) of the Rs 5.49 crore planned amount, compared with 9.9% of the 1,207 activities. These funding-share and activity-share differences identify records to examine; they do not establish why the differences occur.

Sanctioning is more concentrated, and missing authority fields are a substantial reconciliation issue. Sarpanch accounts for 56.7% (Rs 6.19 crore) of planned funds within the Tied Grant component and 61.0% of its 960 activities, and holds the majority among sanctioning authorities in 5 of 6 fiscal years. The exception is 2020-2021, where 209 rows without a recorded sanctioning authority account for 35.7% (Rs 1.11 crore), ahead of Sarpanch at 32.1% (Rs 1.00 crore). Within Theme 5 - Clean and Green Village, 1,507 rows without a recorded authority account for Rs 4.02 crore, or 45.6% of its Rs 8.82 crore planned total. Sharagada also has 827 rows without a recorded authority, accounting for Rs 37.70 lakh; within its Rs 1.50 crore planned total, Gram Panchayat accounts for 63.4% (Rs 95.21 lakh).

The output-type profile is otherwise consistent: Code 101 accounts for the majority of tied-grant planned amounts across all Gram Panchayats, and Codes 101 and 105 lead in 18 of 20, with Dadhapatna and Dutimendi showing different patterns. A much sharper pocket of concentration appears in planning for ST beneficiaries: of Rs 26.16 lakh across five Gram Panchayats, Kalyansinghpur accounts for 95.8% (Rs 25.07 lakh), while holding 22.9% of the 218 activities.

The spending-against-plan evidence is narrower in scope. Within the Gram Panchayat sanctioning-authority subset, spending is Rs 52.53 lakh below plan across tied, untied and other grant values; Tied accounts for Rs 29.10 lakh below plan, or 55.4%, with a reported spending-against-plan ratio of 78.2% and 52.4% of the 170 activities. For the next review, the clearest record checks are the Bheden and Sharagada concentrations, Kalyansinghpur’s ST entries, the missing sanctioning-authority fields, and the differing output-type patterns in Dadhapatna and Dutimendi.

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 451 words, 17 sentences, 26.5 words per sentence, 65 figures, 88% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Untied-grant planning in the sample shows a broadly consistent orientation towards village infrastructure. Theme 6 - Self-sufficient Infrastructure in Village has the highest untied grant planned in 18/20 Gram Panchayats; Boipariguda instead has Unmapped LSDG theme highest, while Kalimela is led by Theme 4 - Water Sufficient Village. Code 101 accounts for the majority of untied grant planned among output types in 19/20 Gram Panchayats, with Boipariguda the exception. Codes 101 and 105 lead in 18/20 Gram Panchayats; Boipariguda is led by Codes 101 and 103, and Haldikudar follows a different pattern. Maintenance and New/Fresh are the leading work types in 8/9 districts, with Sundargarh the exception. Across all social composition groups, ALL/ General public and General lead among beneficiary categories, while Mixed accounts for the majority of untied grant planned in 5/6 fiscal years, with 2024-2025 following a different pattern.

Boipariguda is the clearest geographic concentration. Rural housing records untied grant planned of Rs 2.23 crore across 20 Gram Panchayats, of which Boipariguda accounts for 95.7% (Rs 2.13 crore); the remaining 19 together account for Rs 9.50 lakh. Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of the planned amount. By contrast, untied grant planned under Other totals Rs 1.02 crore across 8 Gram Panchayats and is less concentrated: Mendarajpur accounts for 40.5% (Rs 41.10 lakh), Sharagada for 17.3% (Rs 17.56 lakh), and the remaining 6 together for Rs 42.93 lakh.

Missing classification fields are a substantial records issue. In 2023-2024, untied grant planned totals Rs 19.27 crore; 4,183 rows have no sanctioning authority recorded, accounting for Rs 16.48 crore, or 85.5% of the total, while the remaining 4 sanctioning authority values account for Rs 2.79 crore. Under Theme 6 - Self-sufficient Infrastructure in Village, 4,036 rows lack a sanctioning authority and account for Rs 18.84 crore, or 62.6% of the Rs 30.07 crore total; the remaining 11 values account for Rs 11.24 crore. The same gap is pronounced in Biswamathpur, where 414 rows without a sanctioning authority account for Rs 6.73 crore, or 86.9% of the Gram Panchayat’s Rs 7.75 crore total. In Bheden, 742 rows have no scheme recorded and account for Rs 4.37 crore, or 80.7% of its Rs 5.41 crore total.

Spending records show a related classification gap under Theme 8 - Village with Good Governance: general-component spending totals Rs 1.35 crore, with Untied accounting for 88.3% (Rs 1.19 crore) and 94.0% of the 67 activities; another 1,681 rows have no tied or untied grant recorded and account for Rs 0. The immediate review priorities are therefore to reconcile sanctioning-authority and scheme entries, examine Boipariguda’s rural-housing concentration and unmapped theme, and check the named local exceptions against the otherwise common planning pattern.

What the officer sees instead:

```
- Within tied or untied grant Other, untied grant planned totals Rs 1.02 crore across 8 Gram Panchayats. It is spread across them without one standing out: the largest is Mendarajpur at 40.5% (Rs 41.10 lakh), then Sharagada at 17.3% (Rs 17.56 lakh). The remaining 6 together account for Rs 42.93 lakh. For size: Mendarajpur holds 45.3% of the 53 activities behind these totals, against 40.5% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, untied grant planned totals Rs 7.75 crore across 4 sanctioning authority values. It is concentrated: (not recorded) accounts for 86.9% of it (Rs 6.73 crore). The remaining 3 together account for Rs 1.01 crore. 414 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 6.73 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, untied grant planned totals Rs 2.23 crore across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore). The remaining 19 together account for Rs 9.50 lakh. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across 12 sanctioning authority values. It is concentrated: (not recorded) accounts for 62.6% of it (Rs 18.84 crore). The remaining 11 together account for Rs 11.24 crore. 4,036 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 18.84 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Bheden, untied grant planned totals Rs 5.41 crore across 3 scheme values. It is concentrated: (not recorded) accounts for 80.7% of it (Rs 4.37 crore). The remaining 2 together account for Rs 1.04 crore. 742 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 4.37 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending, general component totals Rs 1.35 crore across 3 tied or untied grant values. It is concentrated: Untied accounts for 88.3% of it (Rs 1.19 crore). The remaining 2 together account for Rs 15.81 lakh. 1,681 rows carry no tied or untied grant on file; they are counted here as (not recorded) and account for Rs 0. For size: Untied holds 94.0% of the 67 activities behind these totals, against 88.3% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2023-2024, untied grant planned totals Rs 19.27 crore across 5 sanctioning authority values. It is concentrated: (not recorded) accounts for 85.5% of it (Rs 16.48 crore). The remaining 4 together account for Rs 2.79 crore. 4,183 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 16.48 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all Gram Panchayats (18/20), Code 101 and Code 105 lead in untied grant planned among output type values. Exception: Boipariguda (Code 101 and Code 103 lead in untied grant planned among output type values); Haldikudar (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of untied grant planned among output type values. Exception: Boipariguda (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (18/20), Theme 6 - Self-sufficient Infrastructure in Village has the highest untied grant planned among LSDG theme values. Exception: Boipariguda (Unmapped LSDG theme has the highest untied grant planned among LSDG theme values); Kalimela (Theme 4 - Water Sufficient Village has the highest untied grant planned among LSDG theme values)
   (ranked 20 of 32 in the current feed)

- Across most fiscal years (5/6), Mixed accounts for the majority of untied grant planned among social composition groups. Exception: 2024-2025 (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, ALL/ General public and General lead in untied grant planned among who the work is for values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (8/9), Maintenance and New/Fresh lead in untied grant planned among type of work values. Exception: Sundargarh (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-07 - What is happening with receipts?

- used 19 of 19 findings, 347 words, 14 sentences, 24.8 words per sentence, 65 figures, 53% of the handed figures, 2 tries

Receipt records in the 20-Gram-Panchayat sample comprise 3,911 receipt vouchers and Rs 66.48 crore in cashbook money received. At panchayat level, neither measure is dominated by one place: Bheden has the largest voucher share at 12.7% (498 vouchers), followed by Itipur at 9.9% (388 vouchers), while Andhrua receives the most money at 10.2% (Rs 6.79 crore), followed by Bheden at 9.2% (Rs 6.08 crore).

Recorded annual voucher totals are 816 in 2020-2021, 776 in 2021-2022, 626 in 2022-2023, 573 in 2023-2024, 555 in 2024-2025 and 565 in 2025-2026. Alongside these counts, cashbook money received and the mean receipt amount increase across most time-unit measures (2/3), with fiscal year the exception where there is no clear pattern.

The clearest timing pattern is the bunching of receipts in March. The largest monthly shares include 2021-03 with 31.9% (260 vouchers) of 2020-2021 receipts, 2024-03 with 61.3% (351 vouchers) of 2023-2024 receipts, and 2026-03 with 51.5% (291 vouchers) of 2025-2026 receipts. Mendarajpur provides a panchayat-level example: 2025-03 accounts for 27.7% (72 vouchers) and 2026-03 for 21.2% (55 vouchers) of its 260 vouchers across 72 calendar months. Both receipt vouchers and cashbook money received show a 12-month seasonal pattern in three of four population-size bands; panchayats with 10,000 people and above follow a different pattern.

Geographic concentration is more visible at block and district level. Bhubaneswar accounts for 25.9% (1,013 vouchers) of all receipt vouchers and Rangeilunda for 14.1% (550 vouchers); Bhubaneswar also has the highest cashbook money received among blocks in four of six fiscal years, with no clear pattern in 2024-2025 and a different pattern in 2025-2026. In 2025-2026, Rangeilunda leads with 28.7% (162 vouchers), followed by Bhubaneswar with 17.7% (100 vouchers). Within Bargarh, Bheden accounts for 68.7% (498 vouchers) of the district’s 725 receipt vouchers. Across all fiscal years, the 2,500 to 5,000 and 5,000 to 10,000 population bands lead in both receipt vouchers and cashbook money received.

For review, the March voucher clusters and the concentrations in Bhubaneswar, Rangeilunda and Bheden identify useful places to reconcile vouchers with cashbook entries; the patterns alone do not establish any irregularity.

### MEA-08 - Any pattern in payments?

- used 14 of 14 findings, 380 words, 20 sentences, 19.0 words per sentence, 49 figures, 71% of the handed figures, 2 tries

Payments in the 20-Gram-Panchayat sample show a recurring within-year calendar pattern, but no single month dominates the overall record. Monthly and quarterly views show seasonality in cashbook payments, voucher counts and average payment amounts; the fiscal-year view shows no clear pattern for any of the three. Voucher counts also show an increasing pattern in the monthly and quarterly views, but not at fiscal-year level. Across 72 calendar months, cashbook payments total Rs 68.58 crore and vouchers total 8,529. Spending linked to a planned activity separately totals Rs 24.00 crore over the same period.

The seasonality is not uniform across all Panchayats. It appears in three of the four population-size bands, with Panchayats of 10,000 people and above showing a different pattern. It also appears in two of the three social-composition groups for both cashbook payments and vouchers; SC-majority Panchayats are the exception, showing no clear cashbook pattern and a different voucher pattern. These exceptions merit checking at review rather than assuming that one payment calendar applies everywhere.

At sample level, the monthly spread remains broad. The largest month for cashbook payments is 2022-03 at 6.6% (Rs 4.49 crore), followed by 2026-03 at 5.9% (Rs 4.02 crore). For vouchers, the largest months are 2026-03 at 5.8% (493 vouchers) and 2025-03 at 5.1% (436 vouchers). Planned-activity spending is similarly spread, with 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh).

Local records nevertheless show much sharper concentrations. In Mendarajpur, 2026-03 accounts for 18.5% (Rs 63.42 lakh) of cashbook payments and 2025-03 for 14.8% (Rs 50.85 lakh). In Rangeilunda block, 2026-03 accounts for 19.5% (184 vouchers) and 2025-03 for 18.6% (176 vouchers). Andhrua provides a useful counterexample to a March-only reading: its largest voucher month is 2025-07 at 15.2% (134 vouchers), followed by 2025-03 at 7.0% (62 vouchers). These are the clearest places to reconcile vouchers, cashbook entries, sanctions and supporting work evidence around the stated months.

No Panchayat overwhelmingly dominates the sample’s payments: Andhrua accounts for 10.0% (Rs 6.89 crore) of cashbook payments and Sharagada for 9.2% (Rs 6.34 crore). Andhrua also holds 10.4% of the 8,529 vouchers, close to its 10.0% share of cashbook payments, so its spending share should be read alongside the volume of recorded work rather than treated as an anomaly on its own.

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 405 words, 16 sentences, 25.3 words per sentence, 63 figures, 90% of the handed figures, 1 tries

Administrative approvals in the sample are concentrated in a consistent set of work types. Code 101 accounts for the majority of activities with administrative approval in 19/20 Gram Panchayats, with Chikilli the only exception; Codes 101 and 105 lead in 7/9 districts, while Codes 101 and 104 lead in Sundargarh and Malkangiri. Code 105 records 558 approved activities across all 20 Gram Panchayats, led by Sharagada with 11.1% (62 activities) and Boipariguda with 9.9% (55 activities); the remaining 18 together account for 441 activities. Code 110, by contrast, has only 2 approved activities—one each in Boipariguda and Kalimela, giving each 50.0%—with the remaining 18 Gram Panchayats recording none. 

The institutional and funding picture is similarly consistent. The Sarpanch accounts for the majority of approved activities in every fiscal year and has the highest number in 6/7 LSDG themes; Theme 1 - Poverty Free and Enhanced Livelihoods Village is the exception. Drinking water and Sanitation lead among focus areas in every fiscal year, while XV Finance Commission accounts for the majority of approved activities in 5/6 years, with no clear pattern in 2024-2025. WORK ONGOING is the majority status among approved activities in 17/20 Gram Panchayats, with Boipariguda, Chikilli and Laxmipur showing no clear status pattern. 

Within Theme 8 - Village with Good Governance, the 67 approved activities are entirely Public Works. GP Office Infrastructure accounts for 79.1% (53 activities), with Poverty allevation programme accounting for 14; General beneficiaries account for 77.6% (52 activities), with the remaining three beneficiary groups together accounting for 15. Untied grants account for 94.0% (63 activities), the other two grant categories together account for 4, and the 1,681 rows without a tied or untied grant recorded account for 0 approved activities. These approvals are spread across 16 blocks: Laxmipur accounts for 31.3% (21 activities), Rangeilunda for 14.9% (10 activities), and the remaining 14 blocks together for 36. 

Two features merit attention when reconciling year-wise records. Chikilli has the lowest number of approved activities among Gram Panchayats in 5/6 fiscal years, with no clear pattern in 2023-2024; it is also the exception to the otherwise widespread Code 101 majority. Average administrative-approval records per Gram Panchayat-year peak in 2024-2025 for 2/3 social-composition groups, while Mixed shows no clear pattern. Separately, the wider Gram Panchayat Profile contains 2,101 approval records: Near locations account for 68.9% (1,448 records) and Far locations for 653, while Near locations hold 70.2% of the 12,704 activities behind these totals.

### MEA-10 - What has been found about training?

- used 17 of 17 findings, 328 words, 16 sentences, 20.5 words per sentence, 55 figures, 60% of the handed figures, 1 tries

Training records in the 20-Gram-Panchayat sample are concentrated under costless activities, which account for 1,03,907 trainees, compared with 23,681 under costed activities. Bandhpali has the largest costless share at 26.9% (27,980 trainees), followed by Bheden at 16.5% (17,155); Bandhpali holds 7.6% of the associated activities. Among costed activities, Hirlipali accounts for 19.9% (4,714 trainees) and Chikilli for 18.2% (4,306), with Hirlipali holding 3.8% of the associated activities.

Theme 3 – Child Friendly Village is prominent in both groups: it accounts for 57.7% of costed trainees (13,658) while holding 3.7% of the activities, and 35.5% of costless trainees (36,919) while holding 11.7% of the activities. Theme 6 – Self-sufficient Infrastructure in Village follows closely in the costless group at 33.5% (34,767 trainees). Theme 3 has the highest trainee count across all social-composition groups; ALL/General public accounts for the majority of trainees in every group, and Women and child development is consistently the leading focus area. Activity Approved accounts for the majority of trainees in 17 of the 20 Gram Panchayats, with no clear status pattern in Barimunda, Boipariguda and Laxmipur.

Some themes show much sharper concentrations. Theme 8 – Village with Good Governance records 19,519 trainees, of whom Bargarh accounts for 73.9% (14,415), and 2023–2024 accounts for 58.7% (11,462). Its trainee total is divided between Public Works at 59.5% (11,618) and Beneficiary Oriented Programmes at 40.5% (7,901), and all 19,519 are recorded under Poverty allevation programme. Within Theme 4 – Water Sufficient Village, Dadhapatna accounts for 99.4% of the 1,207 trainees (1,200 people). Within Theme 6, Health accounts for 51.5% of 38,347 trainees (19,757 people). Separately, all 152 trainees under Gram Panchayat sanctioning authority are recorded under Technical training and vocational education.

Two classification gaps warrant reconciliation before scheme- or fund-level training comparisons are used. In Theme 8, 1,681 rows have no scheme on file, covering 19,512 of the 19,519 trainees. In Theme 3, 996 rows have no fund component on file, covering all 50,577 trainees in that view.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 8 of 9 findings, 267 words, 10 sentences, 26.7 words per sentence, 22 figures, 44% of the handed figures, 1 tries

XV Finance Commission implementation in the sample covers 1,502 planned activities across 19 Gram Panchayats, with a planned cost of Rs 19.83 crore and sanctions totalling Rs 19.80 crore. Recorded general-component spending totals Rs 19.51 crore, while spending measured against plan is Rs 3.61 crore below plan across these panchayats; nine activities remain under approval. 

The gap against plan is spread across the panchayats rather than concentrated in one. Sharagada accounts for the largest share, at 18.7% or Rs 67.77 lakh below plan, with a spending-to-plan ratio of 68.4%; Dutimendi follows at 11.0% or Rs 39.63 lakh below plan, and the remaining 17 panchayats together account for Rs 2.54 crore below plan. Sharagada also has the largest planned cost, sanctioned amount and general-component spending, but holds 4.7% of the activities, so its absolute amounts should be read alongside the scale of its programme. Activity volume is likewise dispersed: Kalimela has 125 activities, or 8.3%, followed by Laxmipur with 109, or 7.3%. Of the nine activities under approval, Bandhpali has three and Haldikudar two, with four across the remaining panchayats. 

The spending-against-plan position also warrants attention over time: XV Finance Commission has the lowest spending measured against plan among scheme values in five of six fiscal years, although 2024-2025 shows no clear pattern. For local review, Govindapur is a relevant place to examine implementation progress because XV Finance Commission accounts for 50 of its 69 ongoing activities, or 72.5%. Officials could therefore prioritise reconciliation of the Sharagada and Dutimendi spending records, check the status of the nine approvals, and review progress on Govindapur’s ongoing XV Finance Commission works.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 376 words, 17 sentences, 22.1 words per sentence, 45 figures, 89% of the handed figures, 2 tries

In the 20-Gram-Panchayat sample, drinking water receives most of the money under the Water Sufficient Village theme, but spending remains well below plan. It accounts for 87.7% of the 1,575 activities and 86.6% of the Rs 20.09 crore planned cost—Rs 17.40 crore—while Water Conservation accounts for Rs 2.69 crore. Recorded spending under the general component totals Rs 8.27 crore, with drinking water accounting for 95.8%, or Rs 7.92 crore, and Water Conservation Rs 34.93 lakh.

Drinking water is especially dominant in tied-grant plans, receiving Rs 8.42 crore, or 99.6% of the Rs 8.45 crore total, compared with Rs 3.55 lakh for Water Conservation. Its share is smaller in untied-grant plans: Rs 8.98 crore, or 77.2% of Rs 11.63 crore, with Water Conservation receiving Rs 2.65 crore. Sanctions show a concentration similar to spending: of Rs 8.05 crore sanctioned, drinking water accounts for 95.7%, or Rs 7.70 crore, and Water Conservation Rs 34.93 lakh.

The main concern is therefore the gap between plans and expenditure. Drinking water spending is Rs 10.69 crore below plan—81.5% of the theme’s Rs 13.11 crore shortfall—and stands at 38.6% of plan. Against sanctions, drinking water is Rs 1.31 crore below, with spending at 83.0% of sanction; Water Conservation is Rs 8.21 lakh below sanction. The much larger recorded gap is against plan rather than sanction, making planned activities and their sanction status the priority records to reconcile.

The drinking-water plan shortfall is spread across all 20 Gram Panchayats rather than confined to one location. Kalimela is the largest contributor at Rs 3.13 crore below plan, or 29.3% of the total, with spending at 16.3% of plan; it holds 12.0% of the 1,381 activities. Boipariguda accounts for Rs 1.26 crore below plan, or 11.8%, while the remaining 18 Gram Panchayats together account for Rs 6.30 crore. Kalimela warrants particular attention, but the review should extend beyond it.

The broader records reinforce this mixed picture. Drinking water has the highest voucher-linked spending across all social composition groups, yet drinking water and sanitation are the lowest in spending against plan across those groups. Drinking water and sanitation lead voucher-linked spending in 5/6 fiscal years, with 2025-2026 the exception, and lead tied-grant planning in 19/20 Gram Panchayats; Bheden is the exception, where roads and sanitation lead.

### T01 - Is spending on track?

- used 13 of 13 findings, 449 words, 15 sentences, 29.9 words per sentence, 48 figures, 44% of the handed figures, 1 tries

In this 20-Gram-Panchayat sample, spending is below plan across several views of the records, with the largest amounts attached to approved and new work rather than work already underway. Activities marked “Activity Approved” account for Rs 41.61 crore below plan across all 20 Gram Panchayats, while “New/Fresh” work accounts for Rs 34.36 crore and costed activities for Rs 51.96 crore; by comparison, work marked “WORK ONGOING” accounts for Rs 4.24 crore below plan. Activity Approved is the lowest-spending status in 18 of the 20 Gram Panchayats, with Boipariguda and Laxmipur the exceptions, where no clear status pattern appears. The first reconciliation should therefore cover the approved pipeline as well as progress on works already underway.

Biswamathpur and Kalimela recur among the largest Gram-Panchayat contributors to these below-plan amounts. For approved activities, Biswamathpur accounts for Rs 6.74 crore and Kalimela for Rs 5.46 crore; for new work, the corresponding figures are Rs 5.43 crore and Rs 3.95 crore; and for costed activities, Rs 7.23 crore and Rs 5.90 crore. Their scale warrants record-by-record review, but amounts and ratios should not be read interchangeably: Biswamathpur’s recorded ratio is 0.0% for approved activities, compared with 17.9% for new work and 16.4% for costed activities.

At district level, Bargarh and Ganjam are lowest on spending against plan in six of seven LSDG themes; the exception is Theme 4 – Water Sufficient Village, where Ganjam and Malkangiri are lowest. Ganjam accounts for 63.8% of the Rs 2.67 crore below plan under Theme 3 – Child Friendly Village, and is also the largest district contributor under Theme 5 – Clean and Green Village, at Rs 3.17 crore of Rs 8.62 crore, followed by Bargarh at Rs 1.82 crore. Under Theme 8 – Village with Good Governance, Bargarh contributes Rs 84.50 lakh and Ganjam Rs 49.35 lakh of the Rs 2.41 crore below plan.

Theme 6 – Self-sufficient Infrastructure in Village has Rs 20.13 crore below plan across 16 blocks, led in amount by Sheragada at Rs 3.36 crore and Rangeilunda at Rs 3.11 crore. A substantial records issue sits within this theme: 4,036 rows have no scheme recorded and account for Rs 18.51 crore below plan, or 91.9% of the theme total, making scheme-field reconciliation necessary before interpreting the scheme-wise position. Theme 4 records Rs 13.11 crore below plan across 16 blocks, with Kalimela at Rs 3.34 crore and Rangeilunda at Rs 1.85 crore.

Rural housing presents a different, highly localised pattern: of Rs 2.23 crore below plan, Boipariguda alone accounts for Rs 2.13 crore, or 95.7%, while holding 2.0% of the 305 activities; its recorded ratio is nevertheless 0.0%. This points to a specific Boipariguda review, distinct from the wider district- and theme-level checks.

### T02 - How is Chikilli doing?

- used 7 of 8 findings, 516 words, 21 sentences, 24.6 words per sentence, 76 figures, 48% of the handed figures, 2 tries
- place facts used (28 of 65): A1, A3, A2, D, A5, A6, A7, A4, C, C, C, B, B, B, B, E1, E2, E3, E5, E4, F1, F2, H1, H2, G1, G3, H3, H4

Chikilli has a comparatively large plan: 640 activities, the 9th most of 20 Gram Panchayats against a middle value of 602.5, with Rs 5.51 crore planned, the 6th highest against a middle value of Rs 3.10 crore. However, 329 activities (51.4%) have no cost attached, so the plan is only partly costed. Of the planned cost, Rs 1.06 crore is tied grant (19.2%) and Rs 4.45 crore is untied grant (80.8%). 

Recorded spending on planned activities is Rs 1.39 crore, the 9th highest of 20 Gram Panchayats and just above the middle value of Rs 1.28 crore. This is 25.2% of planned cost—the 6th lowest share, against a middle value of 42.0%—leaving spending Rs 4.12 crore below plan. Nothing has been sanctioned on record. 

The shortfall is concentrated in infrastructure. Theme 6 – Self-sufficient Infrastructure in Village holds 48.4% of activities but accounts for 59.5% of planned cost (Rs 3.27 crore) and 63.4% of the amount below plan (Rs 2.61 crore); its spending ratio is 20.2%. Within individual focus areas, Maintenance of community system accounts for Rs 98.63 lakh below plan, or 23.9% of the total shortfall, followed by Roads at Rs 74.02 lakh, or 18.0%. Several smaller plans show no spending at all, including Health with 80 activities and Rs 31.80 lakh planned, Women and child development with 65 activities and Rs 13.51 lakh, and Land improvement with 12 activities and Rs 14.54 lakh. 

Recent years also show low spending against plan: after 76.2% in 2022-2023, the recorded shares were 23.7% in 2023-2024, 16.2% in 2024-2025 and 12.0% in 2025-2026. The largest yearly shortfall is in 2024-2025, at Rs 1.38 crore below plan, accounting for 33.5% of the overall gap. 

Work status and supporting records need particular attention. Chikilli has 65 works marked ongoing—the fewest of 20 Gram Panchayats, against a middle value of 95.5—none marked completed, and 25 marked abandoned with Rs 46.72 lakh planned on them; 13 of the abandoned works were planned in 2021-2022. Among the ongoing works, 35 were planned in 2022-2023 or earlier, and Rs 70.25 lakh of their Rs 83.53 lakh planned cost has been spent (84.1%). Work ongoing also accounts for Rs 1.52 crore, or 93.1%, of the Rs 1.63 crore general-component spending. No activities have photo evidence, administrative approvals or technical approvals on file; absence of an approval record does not establish that approval was never given. In addition, 71 activities have an approval cost recorded without an approval record, and 65 activities with Rs 50.00 lakh planned have no LSDG theme mapped. 

For the next review, the immediate checks are therefore the missing sanctions and approvals, the status of older ongoing and abandoned works, and the uncosted and unmapped activities. The cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out, with 50.1% of payments linked to a planned activity—the 8th highest share of 20 Gram Panchayats, against a middle value of 42.2%—so payment linkage should be part of that reconciliation. Finally, the Gram Panchayat’s own unchecked profile reports both 1,752 household toilets and 1,752 tap connections for 1,653 households, figures worth verifying locally.

### T03 - Where is money planned but not spent?

- used 14 of 20 findings, 402 words, 15 sentences, 26.8 words per sentence, 48 figures, 27% of the handed figures, 2 tries

These findings describe the 20-Gram-Panchayat sample, not the state. The first review priority is how activities are classified. Gram Panchayats recorded as “Not ready” for office internet and computer facilities show Rs 27.80 crore below plan across 10 Gram Panchayats, led by Kalimela at Rs 5.90 crore and Bheden at Rs 5.60 crore; Uncategorised assets show Rs 18.60 crore below plan across 20 Gram Panchayats, led by Sharagada at Rs 3.49 crore and Boipariguda at Rs 3.13 crore. These classifications cut across locations, so reconciliation of readiness and asset-category entries should accompany the spending review. Bheden illustrates the overlap: its Rs 5.60 crore gap includes Rs 2.09 crore under Uncategorised assets and Rs 91.44 lakh under Buildings.

Water-related planning has substantial gaps across several places. Theme 4 – Water Sufficient Village is Rs 13.11 crore below plan, with Kalimela contributing Rs 3.34 crore, or 25.5%, and Boipariguda Rs 1.32 crore, or 10.1%. Water Sources & Structures net to Rs 4.34 crore below plan, but this is not a uniform shortfall: one Gram Panchayat is Rs 2.32 lakh above plan while 19 together subtract Rs 4.36 crore; Kalimela is the largest individual contributor at Rs 1.52 crore below plan.

Other sectoral gaps are more geographically concentrated. Rural housing is Rs 2.23 crore below plan, of which Boipariguda accounts for Rs 2.13 crore, or 95.7%; within Boipariguda’s overall Rs 4.75 crore gap, Rural housing contributes Rs 2.13 crore and Drinking water Rs 1.26 crore. Theme 3 – Child Friendly Village is Rs 2.67 crore below plan: Ganjam accounts for Rs 1.71 crore, or 63.8%, Rangeilunda block for Rs 1.34 crore, or 50.3%, and Biswamathpur is the largest Gram Panchayat contributor at Rs 1.04 crore, or 38.7%. Buildings are Rs 6.06 crore below plan overall, while within Theme 8 – Village with Good Governance they account for Rs 1.66 crore, or 68.6%, of that theme’s gap; these views overlap and should not be added together.

Abandoned works offer a separate verification list: activities marked WORK ABANDONED are Rs 5.64 crore below plan across 18 Gram Panchayats, with Sharagada at Rs 1.19 crore and Bheden at Rs 87.81 lakh. Roads are more dispersed, totalling Rs 4.74 crore below plan, led by Govindapur at Rs 87.72 lakh and Chikilli at Rs 74.02 lakh. At the next review, officials can therefore combine record reconciliation with place-specific checks in Boipariguda, Kalimela, Bheden and Sharagada, while examining abandoned works separately.

### T04 - How is Barpali block doing?

- used 5 of 8 findings, 627 words, 25 sentences, 25.1 words per sentence, 94 figures, 54% of the handed figures, 2 tries
- place facts used (29 of 62): A1, A2, A3, A4, A5, A6, A7, B, B, C, C, C, C, C, C, C, J, J, E1, E2, E3, E5, E4, F1, F2, H1, H2, G1, G3

Barpali has 1,447 planned activities, the most of 16 blocks, against a middle value of 712; however, 1,067 of them (73.7%) have no cost attached. Its planned cost is Rs 5.49 crore, the 8th highest of 16 blocks, while Rs 2.96 crore has been sanctioned for activities with an approval on file, the 3rd highest. Spending on planned activities is Rs 2.64 crore, also the 3rd highest, and equals 48.1% of planned cost—the 6th highest proportion, against a middle value of 36.6%. Spending remains Rs 2.85 crore below plan. 

Recent years show both heavy uncosted activity entry and uneven spending against plan. In 2024-2025, Barpali recorded 469 activities, of which 426 had no cost, and spent Rs 43.85 lakh against Rs 64.07 lakh planned, or 68.4%. In 2025-2026, it recorded 369 activities, of which 297 had no cost, and spent Rs 37.10 lakh against Rs 1.17 crore planned, or 31.6%. The below-plan amount is spread across 6 fiscal years rather than concentrated in one: 2025-2026 accounts for 28.2% of it, or Rs 80.35 lakh below plan, followed by 2023-2024 at 22.0%, or Rs 62.62 lakh below plan. 

Drinking water and sanitation carry substantial allocations: drinking water has 259 activities, Rs 1.72 crore planned and Rs 73.46 lakh spent, while sanitation has 172 activities, Rs 1.10 crore planned and Rs 45.81 lakh spent. Rural electrification provides a small fully spent example, with 7 activities and Rs 2.30 lakh both planned and spent. Planned amounts with nothing spent warrant checking in land improvement—73 activities and Rs 9.23 lakh planned—animal husbandry—5 activities and Rs 6.00 lakh—social forestry and farm forestry—4 activities and Rs 3.34 lakh—and welfare of the weaker sections—9 activities and Rs 1.73 lakh. 

Between the two Gram Panchayats, spending is shared without either dominating: Bandhpali accounts for 53.1%, or Rs 1.40 crore, and Bhatigaon for 46.9%, or Rs 1.24 crore. Bandhpali nevertheless holds 61.0% of planned cost against 50.4% of activities, and accounts for 68.2% of the below-plan amount—Rs 1.94 crore below plan—while Bhatigaon is Rs 90.49 lakh below plan. Bandhpali’s spending is 41.9% of its plan, compared with 57.7% in Bhatigaon, and all 6 activities recorded as under approval are in Bandhpali. 

Work-status records need particular attention. Barpali has 171 works marked ongoing, the 3rd most of 16 blocks against a middle value of 104, but no works are marked completed. Another 40 works are marked abandoned, with Rs 79.58 lakh planned on them; 19 were planned in 2022-2023. Of particular interest for reconciliation, 76 works planned in 2022-2023 or earlier remain marked ongoing even though Rs 1.30 crore of their Rs 1.41 crore planned cost has been spent, or 92.0%. Photo evidence is available for 147 activities through 417 uploads, the 4th most of 16 blocks, which provides material for field and record verification. 

Approval and classification records also require cleanup. Only 180 of the 1,447 activities (12.4%) have an administrative approval on file, although this is the 3rd most of 16 blocks; 176 activities have a technical approval on file. An activity without an approval on file is not known to be unapproved—the record may simply be missing. Separately, 1 activity has an approval cost recorded without an approval record, and 173 activities have no LSDG theme mapped, with Rs 28.96 lakh planned on them. 

The cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out, and 80.4% of payments are linked to a planned activity—the highest proportion of 16 blocks, against a middle value of 46.5%. For the next review, the priorities are therefore to cost the large uncosted pipeline, reconcile older high-spend works still shown ongoing and the absence of completed-work statuses, examine Bandhpali’s larger below-plan balance, and correct the approval and theme-mapping anomalies, building on the comparatively strong payment linkage.

### T05 - Which places are behaving differently from the rest?

- used 19 of 20 findings, 548 words, 20 sentences, 27.4 words per sentence, 67 figures, 96% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Boipariguda stands out most strongly in Rural housing: spending measured against plan is Rs 2.23 crore below plan across 20 Gram Panchayats, with Boipariguda accounting for 95.7% of this total, or Rs 2.13 crore below plan; the remaining 19 together account for Rs 9.50 lakh below plan. Boipariguda holds 2.0% of the 305 activities behind these totals, while its ratio measure is 0.0%. Boipariguda also dominates the Code 103 breakdown: the total is Rs 2.73 crore below plan across 20 Gram Panchayats, of which it accounts for 81.8%, or Rs 2.23 crore below plan, while the remaining 19 together account for Rs 49.81 lakh below plan. It holds 10.7% of the 763 activities, and its ratio measure is 0.2%.

Other category breakdowns point to different places. Across 3 SC-majority Gram Panchayats, spending measured against plan is Rs 5.43 crore below plan; Dutimendi accounts for 53.5%, or Rs 2.90 crore below plan, the remaining 2 account for Rs 2.52 crore below plan, and Dutimendi holds 35.6% of the 1,610 activities. Across 6 Gram Panchayats far from a bus stop, the total is Rs 14.14 crore below plan; Biswamathpur accounts for 51.1%, or Rs 7.23 crore below plan, the remaining 5 account for Rs 6.91 crore below plan, and Biswamathpur holds 14.3% of the 3,781 activities, with a ratio measure of 16.4%. Across 2 ST-majority Gram Panchayats, the total is Rs 6.80 crore below plan; Kalimela accounts for 86.7%, or Rs 5.90 crore below plan, Haldikudar accounts for Rs 90.62 lakh below plan, and Kalimela holds 59.4% of the 1,434 activities, with a ratio measure of 23.0%.

Chikilli is the recurring exception to the otherwise even distribution of spending within Gram Panchayats. It alone is uneven across fund components for spending measured against plan, and alone is uneven across focus areas, output types, fund components and fiscal years for spending measured against sanction. For spending measured against sanction, Chikilli and Laxmipur are uneven across types of work, while Boipariguda, Chikilli and Laxmipur are uneven across activity status. For spending measured against plan, activity status is uneven only in Boipariguda and Laxmipur, and type of work only in Laxmipur.

The lowest-spending categories are also broadly shared, with a limited set of local exceptions. Code 101 is lowest against plan in 19/20 Gram Panchayats; Boipariguda is the exception, with Code 103 lowest. When two output types are considered, Code 101 and Code 105 are lowest against plan in 17/20 Gram Panchayats; Boipariguda and Karuabahal instead have Code 101 and Code 103, while Haldikudar has Code 101 and Code 104. Against sanction, Code 101 and Code 105 are lowest in 17/20 Gram Panchayats; Kalimela and Kalyansinghpur instead have Code 101 and Code 104, while Chikilli has no clear pattern. Maintenance and New/Fresh are lowest against plan in 16/20 Gram Panchayats, with different patterns in Haldikudar, Itipur, Karuabahal and one other Gram Panchayat. Activity Approved is lowest against plan in 17/20 Gram Panchayats, with no clear pattern in Boipariguda and Laxmipur and a different pattern in Itipur.

For review, the records most directly highlighted are Boipariguda’s Rural housing and Code 103 entries, the category-specific totals for Dutimendi, Biswamathpur and Kalimela, and the repeated distribution exceptions in Chikilli, Laxmipur and Boipariguda. These are descriptive differences within the records and do not establish why they occur.

What the officer sees instead:

```
- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within output type Code 103, spending measured against plan totals Rs 2.73 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 81.8% of it (Rs 2.23 crore below plan). The remaining 19 together account for Rs 49.81 lakh below plan. For size: Boipariguda holds 10.7% of the 763 activities behind these totals, against 81.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within social composition SC-majority, spending measured against plan totals Rs 5.43 crore below plan across 3 Gram Panchayats. It is concentrated: Dutimendi accounts for 53.5% of it (Rs 2.90 crore below plan). The remaining 2 together account for Rs 2.52 crore below plan. For size: Dutimendi holds 35.6% of the 1,610 activities behind these totals, against 53.5% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within distance to a bus stop Far, spending measured against plan totals Rs 14.14 crore below plan across 6 Gram Panchayats. It is concentrated: Biswamathpur accounts for 51.1% of it (Rs 7.23 crore below plan). The remaining 5 together account for Rs 6.91 crore below plan. For size: Biswamathpur holds 14.3% of the 3,781 activities behind these totals, against 51.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within social composition ST-majority, spending measured against plan totals Rs 6.80 crore below plan across 2 Gram Panchayats. It is concentrated: Kalimela accounts for 86.7% of it (Rs 5.90 crore below plan). The one remaining, Haldikudar, accounts for Rs 90.62 lakh below plan. For size: Kalimela holds 59.4% of the 1,434 activities behind these totals, against 86.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 23.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all Gram Panchayats (19/20), spending measured against plan is spread evenly across fund component values -- it belongs to all of them and no single fund component accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against sanction is spread evenly across focus area values -- it belongs to all of them and no single focus area accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (18/20), spending measured against plan is spread evenly across activity status values -- it belongs to all of them and no single activity status accounts for it. Uneven only in: Boipariguda (not evenly spread); Laxmipur (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), Code 101 and Code 105 are lowest in spending measured against plan among output type values. Exception: Boipariguda (Code 101 and Code 103 are lowest in spending measured against plan among output type values); Karuabahal (Code 101 and Code 103 are lowest in spending measured against plan among output type values); Haldikudar (Code 101 and Code 104 are lowest in spending measured against plan among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (16/20), Maintenance and New/Fresh are lowest in spending measured against plan among type of work values. Exceptions: Haldikudar (different pattern); Itipur (different pattern); Karuabahal (different pattern) and 1 others
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against plan is spread evenly across type of work values -- it belongs to all of them and no single type of work accounts for it. Uneven only in: Laxmipur (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against sanction is spread evenly across output type values -- it belongs to all of them and no single output type accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against sanction is spread evenly across fund component values -- it belongs to all of them and no single fund component accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), Code 101 has the lowest spending measured against plan among output type values. Exception: Andhrua (Code 105 has the lowest spending measured against plan among output type values); Itipur (Code 105 has the lowest spending measured against plan among output type values); Sharagada (Code 105 has the lowest spending measured against plan among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Code 101 has the lowest spending measured against plan among output type values. Exception: Boipariguda (Code 103 has the lowest spending measured against plan among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), Activity Approved has the lowest spending measured against plan among activity status values. Exception: Boipariguda (no clear pattern); Laxmipur (no clear pattern); Itipur (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), Code 101 and Code 105 are lowest in spending measured against sanction among output type values. Exception: Kalimela (Code 101 and Code 104 are lowest in spending measured against sanction among output type values); Kalyansinghpur (Code 101 and Code 104 are lowest in spending measured against sanction among output type values); Chikilli (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against sanction is spread evenly across fiscal years -- it belongs to all of them and no single fiscal year accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (18/20), spending measured against sanction is spread evenly across type of work values -- it belongs to all of them and no single type of work accounts for it. Uneven only in: Chikilli (not evenly spread); Laxmipur (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), spending measured against sanction is spread evenly across activity status values -- it belongs to all of them and no single activity status accounts for it. Uneven only in: Boipariguda (not evenly spread); Chikilli (not evenly spread); Laxmipur (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### T06 - Which blocks account for the shortfall?

- used 1 of 1 findings, 102 words, 4 sentences, 25.5 words per sentence, 11 figures, 100% of the handed figures, 2 tries

The Rs 51.96 crore shortfall against plan is spread across 16 blocks, with no single block dominating. Rangeilunda accounts for the largest share, at 17.5% (Rs 9.11 crore below plan), followed by Kalimela at 11.3% (Rs 5.90 crore below plan); the remaining 14 blocks together account for Rs 36.96 crore below plan.

Rangeilunda’s position should be read alongside its workload: it holds 9.2% of the 12,704 activities behind these totals, compared with 17.5% of the shortfall. Rangeilunda and Kalimela therefore warrant particular attention, but review cannot rest on those two blocks alone because the shortfall is distributed across the others as well.

### T07 - Where does the gap sit?

- used 14 of 15 findings, 417 words, 15 sentences, 27.8 words per sentence, 67 figures, 53% of the handed figures, 2 tries

The shortfall is spread across the 20-Gram-Panchayat sample rather than concentrated in one panchayat. Costed activities total Rs 51.96 crore below plan: Biswamathpur accounts for 13.9% (Rs 7.23 crore below plan), Kalimela for 11.3% (Rs 5.90 crore below plan), and the remaining 18 together for Rs 38.84 crore below plan. Location adds little separation: Near panchayats account for 72.8% of the shortfall (Rs 37.82 crore below plan) while holding 70.2% of the 12,704 activities; Far panchayats account for Rs 14.14 crore below plan.

The broad pattern recurs across classifications, so these amounts should not be added together. New/Fresh work is Rs 34.36 crore below plan, led by Biswamathpur at 15.8% (Rs 5.43 crore) and Kalimela at 11.5% (Rs 3.95 crore); Code 101 similarly totals Rs 30.97 crore below plan, with the same two panchayats largest. By theme, Theme 6 - Self-sufficient Infrastructure in Village is Rs 20.13 crore below plan, with Sharagada largest at 16.7% (Rs 3.36 crore), followed by Biswamathpur at 13.2% (Rs 2.66 crore). Theme 4 - Water Sufficient Village is Rs 13.11 crore below plan, with Kalimela at 25.5% (Rs 3.34 crore) and Boipariguda at 10.1% (Rs 1.32 crore). Sharagada also leads Code 105, which is Rs 15.11 crore below plan, with 27.7% (Rs 4.19 crore), and Uncategorised assets, which are Rs 18.60 crore below plan, with 18.7% (Rs 3.49 crore).

Two narrower concentrations warrant specific checks. Rural housing is Rs 2.23 crore below plan, but Boipariguda accounts for 95.7% of it (Rs 2.13 crore), with the remaining 19 panchayats together at Rs 9.50 lakh below plan. Within Boipariguda, Rural housing accounts for 44.9% of its Rs 4.75 crore shortfall despite holding 0.9% of its 647 activities; Drinking water follows at 26.5% (Rs 1.26 crore below plan). Missing scheme entries also mark substantial records: under Theme 6, 4,036 rows without a scheme account for Rs 18.51 crore below plan, or 91.9% of that theme’s shortfall. Under Theme 8 - Village with Good Governance, 1,681 such rows account for Rs 2.20 crore below plan, or 91.3%; separately, Buildings account for 68.6% of that theme’s shortfall (Rs 1.66 crore) while holding 7.2% of its 1,748 activities.

At district level, Bargarh and Ganjam are lowest in spending measured against plan in 6 of 7 LSDG themes; the exception is Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest. Review can therefore combine broad reconciliation in the recurring panchayats with focused examination of Boipariguda’s rural-housing records and the unschematised Theme 6 and Theme 8 entries.

### T08 - Break down spending by block

- used 3 of 3 findings, 150 words, 7 sentences, 21.4 words per sentence, 31 figures, 100% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Recorded spending totals Rs 25.35 crore across 16 blocks, without one block standing out. Bhubaneswar accounts for the largest share at 13.1% (Rs 3.33 crore), followed by Rangeilunda at 10.8% (Rs 2.73 crore); the remaining 14 blocks together account for Rs 19.29 crore.

Within Ganjam, spending totals Rs 6.00 crore across 3 blocks: Rangeilunda accounts for 45.5% (Rs 2.73 crore), Sheragada for 31.3% (Rs 1.88 crore), and Khallikote for Rs 1.39 crore. Bargarh records Rs 5.44 crore across 3 blocks: Barpali accounts for 48.4% (Rs 2.64 crore), Bheden for 29.7% (Rs 1.62 crore), and Attabira for Rs 1.19 crore.

Spending shares broadly correspond with the volume of recorded activities. Bhubaneswar holds 10.4% of the 12,704 activities behind the overall totals, against 13.1% of spending. Similarly, Rangeilunda holds 42.7% of Ganjam’s 2,723 activities against 45.5% of its spending, while Barpali holds 47.3% of Bargarh’s 3,062 activities against 48.4% of its spending.

What the officer sees instead:

```
- Within the whole of Gram Panchayat Report Card by Year, spending totals Rs 25.35 crore across 16 blocks. It is spread across them without one standing out: the largest is Bhubaneswar at 13.1% (Rs 3.33 crore), then Rangeilunda at 10.8% (Rs 2.73 crore). The remaining 14 together account for Rs 19.29 crore. For size: Bhubaneswar holds 10.4% of the 12,704 activities behind these totals, against 13.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, spending totals Rs 6.00 crore across 3 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 45.5% (Rs 2.73 crore), then Sheragada at 31.3% (Rs 1.88 crore). The one remaining, Khallikote, accounts for Rs 1.39 crore. For size: Rangeilunda holds 42.7% of the 2,723 activities behind these totals, against 45.5% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Bargarh, spending totals Rs 5.44 crore across 3 blocks. It is spread across them without one standing out: the largest is Barpali at 48.4% (Rs 2.64 crore), then Bheden at 29.7% (Rs 1.62 crore). The one remaining, Attabira, accounts for Rs 1.19 crore. For size: Barpali holds 47.3% of the 3,062 activities behind these totals, against 48.4% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T09 - How is the total split across districts?

- used 1 of 1 findings, 70 words, 3 sentences, 23.3 words per sentence, 10 figures, 90% of the handed figures, 1 tries

Recorded spending totals **Rs 25.35 crore across 9 districts**, with no single district dominating the total. **Ganjam accounts for the largest share at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore); the remaining seven districts together account for Rs 13.90 crore**.

Ganjam’s spending share is broadly in line with its share of recorded work: it holds **21.4% of the 12,704 activities**, compared with **23.7% of spending**.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 396 words, 17 sentences, 23.3 words per sentence, 56 figures, 69% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The shortfall in this 20-Gram-Panchayat sample is broad-based rather than attributable to one Panchayat. Costed activities are Rs 51.96 crore below plan: Biswamathpur accounts for 13.9% (Rs 7.23 crore below plan), Kalimela for 11.3% (Rs 5.90 crore below plan), and the remaining 18 Gram Panchayats together for Rs 38.84 crore below plan. The same spread is evident across LSDG themes, with no single Gram Panchayat accounting for the overall position.

Theme 6 - Self-sufficient Infrastructure in Village is a major area for reconciliation. It is Rs 20.13 crore below plan, with Sharagada contributing Rs 3.36 crore below plan (16.7%), Biswamathpur Rs 2.66 crore (13.2%), and the remaining 18 Gram Panchayats Rs 14.12 crore. Alongside this geographic spread, there is a substantial records gap: 4,036 rows have no sanctioning authority on file and account for Rs 18.51 crore below plan, representing 91.9% of the Rs 20.15 crore moving in total. Seven contributions subtract Rs 20.14 crore and one adds Rs 96,382, producing the net Rs 20.13 crore below plan across 12 sanctioning-authority values. Completing and reconciling the missing sanctioning-authority information should therefore be a priority for Theme 6.

Theme 4 - Water Sufficient Village is Rs 13.11 crore below plan across the 20 Gram Panchayats. Kalimela is the largest contributor at Rs 3.34 crore below plan (25.5%), followed by Boipariguda at Rs 1.32 crore (10.1%); the remaining 18 together account for Rs 8.45 crore below plan. At district level, Bargarh and Ganjam are lowest on spending measured against plan in 6/7 themes; Theme 4 is the exception, where Ganjam and Malkangiri are lowest.

Year-wise views point to different places rather than one consistent Panchayat-level driver. In 2025-2026, spending is Rs 11.14 crore below plan, with Bheden at Rs 3.22 crore below plan (28.9%) and Biswamathpur at Rs 1.11 crore (10.0%). In 2020-2021, the total is Rs 7.81 crore below plan, with Sharagada at Rs 2.54 crore below plan (32.5%) and Biswamathpur at Rs 90.17 lakh (11.5%).

Rural housing is the clear exception to this dispersed pattern. Its Rs 2.23 crore shortfall is concentrated in Boipariguda, which accounts for 95.7% (Rs 2.13 crore below plan), while the remaining 19 Gram Panchayats together account for Rs 9.50 lakh below plan. Boipariguda’s rural-housing records therefore warrant a focused check, while the wider response should combine Theme 6 record reconciliation with broader review of Theme 4 and the districts identified above.

What the officer sees instead:

```
One thing to be clear about: the breakdown below shows where the amount sits — which parts add up to it, and in what proportion. It does not establish what produced it. This analysis finds patterns and does not measure what causes what.

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan nets to Rs 20.13 crore below plan across 12 sanctioning authority values. This measure is signed: a positive figure is spending above plan and a negative figure is spending below plan. The parts run in both directions, so this net figure is not a size: 1 of them add Rs 96,382 and 7 subtract Rs 20.14 crore. The largest single contribution is (not recorded) at Rs 18.51 crore below plan, which is 91.9% of the Rs 20.15 crore moving in total. 4,036 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 18.51 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Boipariguda at 10.1% (Rs 1.32 crore below plan). The remaining 18 together account for Rs 8.45 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 16.7% (Rs 3.36 crore below plan), then Biswamathpur at 13.2% (Rs 2.66 crore below plan). The remaining 18 together account for Rs 14.12 crore below plan. For size: Sharagada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2020-2021, spending measured against plan totals Rs 7.81 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 32.5% (Rs 2.54 crore below plan), then Biswamathpur at 11.5% (Rs 90.17 lakh below plan). The remaining 18 together account for Rs 4.37 crore below plan. For size: Sharagada holds 5.1% of the 571 activities behind these totals, against 32.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 12.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2025-2026, spending measured against plan totals Rs 11.14 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 28.9% (Rs 3.22 crore below plan), then Biswamathpur at 10.0% (Rs 1.11 crore below plan). The remaining 18 together account for Rs 6.81 crore below plan. For size: Bheden holds 8.2% of the 2,914 activities behind these totals, against 28.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bheden is 1.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costed, spending measured against plan totals Rs 51.96 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 13.9% (Rs 7.23 crore below plan), then Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 18 together account for Rs 38.84 crore below plan. For size: Biswamathpur holds 4.3% of the 5,630 activities behind these totals, against 13.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all LSDG theme values, spending measured against plan is spread evenly across Gram Panchayats -- it belongs to all of them and no single Gram Panchayat accounts for it
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), Bargarh and Ganjam are lowest in spending measured against plan among districts. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in spending measured against plan among districts)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### T11 - How is tied grant planned split across fiscal years?

- used 1 of 1 findings, 69 words, 3 sentences, 23.0 words per sentence, 10 figures, 100% of the handed figures, 1 tries

In the 20-Gram-Panchayat sample, tied-grant planning totals Rs 10.91 crore across 6 fiscal years and is spread fairly evenly, with no single year dominating. The largest share is in 2021-2022: 19.3% (Rs 2.11 crore), compared with an even share of 16.7%. That year accounts for 11.5% of the 960 activities, against 19.3% of the planned amount, so its share of planned value is larger than its share of activities.

### T13 - Tell me about untied grants.

- used 17 of 17 findings, 517 words, 24 sentences, 21.5 words per sentence, 87 figures, 78% of the handed figures, 1 tries

These findings cover planned untied grants in a 20-Gram-Panchayat sample; the percentages describe that sample, not the state.

The planning profile is broadly consistent. Theme 6 - Self-sufficient Infrastructure in Village has the highest untied-grant planned amount among LSDG themes in 18/20 Gram Panchayats; the exceptions are Boipariguda, where Unmapped LSDG theme is highest, and Kalimela, where Theme 4 - Water Sufficient Village is highest. Code 101 accounts for the majority among output types in 19/20 Gram Panchayats, with Boipariguda the exception. Code 101 and Code 105 lead in 19/20 Gram Panchayats, with Haldikudar the exception. Across all social composition groups, ALL/ General public accounts for the majority of untied-grant planned amounts.

Boipariguda contains two particularly concentrated pockets. Within output type Code 103, planned untied grants total Rs 2.73 crore, of which Boipariguda accounts for 81.5%, or Rs 2.22 crore, while holding 10.7% of the 763 activities. Within Rural housing, the total is Rs 2.23 crore, and Boipariguda accounts for 95.7%, or Rs 2.13 crore, while holding 2.0% of the 305 activities.

Other views are more dispersed but identify different places for attention. In 2023-2024, planned untied grants total Rs 19.27 crore across 20 Gram Panchayats: Biswamathpur is largest at 26.2% (Rs 5.05 crore), followed by Boipariguda at 19.9% (Rs 3.84 crore); Biswamathpur holds 4.6% of the 4,607 activities. Uncategorised assets contain Rs 17.92 crore across 20 Gram Panchayats, led by Sharagada at 17.8% (Rs 3.19 crore) and Boipariguda at 17.2% (Rs 3.09 crore); Sharagada holds 9.5% of the 8,439 activities.

The fund and grant classifications also show mostly spread-out totals. Basic Grant (untied) totals Rs 8.91 crore across 19 Gram Panchayats, led by Sharagada at 11.4% (Rs 1.02 crore) and Kalimela at 6.8% (Rs 60.54 lakh). The Untied grant view totals Rs 16.95 crore across 19 Gram Panchayats, with Sharagada at 8.5% (Rs 1.44 crore) and Kalimela at 7.1% (Rs 1.21 crore). The smaller Other category totals Rs 1.02 crore across 8 Gram Panchayats; Mendarajpur accounts for 40.5% (Rs 41.10 lakh) and 45.3% of its 53 activities, followed by Sharagada at 17.3% (Rs 17.56 lakh).

Missing sanctioning-authority information is a repeated documentation gap. Of the Rs 19.27 crore recorded for 2023-2024, 85.5% (Rs 16.48 crore) is attached to 4,183 rows with no sanctioning authority on file. For 2025-2026, the corresponding figures are 79.6% (Rs 8.34 crore) of Rs 10.48 crore, across 2,634 rows. Within Theme 6, 62.6% (Rs 18.84 crore) of Rs 30.07 crore has no sanctioning authority recorded, covering 4,036 rows. Biswamathpur shows the same gap: 86.9% (Rs 6.73 crore) of its Rs 7.75 crore is across 414 such rows. The pattern is less pronounced in 2022-2023, where (not recorded) represents 41.2% (Rs 1.89 crore) of Rs 4.59 crore across 263 rows, and Sarpanch represents 31.3% (Rs 1.43 crore). Separately, the cross-year comparison identifies Sarpanch as having the highest untied-grant planned amount among sanctioning-authority values.

For the next review, the clearest record checks are the missing sanctioning-authority entries, the Uncategorised asset records, and Boipariguda’s Code 103 and Rural housing plans, examining planned amounts alongside activity counts rather than treating either as sufficient on its own.

### T14 - Anything I should be looking at in Ganjam?

- used 7 of 8 findings, 517 words, 19 sentences, 27.2 words per sentence, 71 figures, 48% of the handed figures, 1 tries
- place facts used (22 of 70): A1, A2, A3, A5, A6, A7, F1, F2, H1, B, B, CT, C, C, E1, E2, E3, E5, J, J, G1, G3

Ganjam’s records combine a large planning pipeline with substantial gaps in costing, approvals and work-status information. The district has 2,723 planned activities—the 2nd most among 9 districts, against a middle value of 1,129—but 1,768 of them (64.9%) have no cost attached. Its planned cost of Rs 23.85 crore and spending of Rs 6.00 crore are both the highest among the 9 districts, yet spending is only 25.2% of plan, the 3rd lowest, leaving spending Rs 17.85 crore below plan. Only 358 activities (13.1%) have an administrative approval on file, 358 have a technical approval, and 76 have an approval cost recorded without an approval record. These are records to reconcile, not evidence that every other activity is unapproved, because an approval record may simply be missing.

The largest yearly shortfall is in 2023-2024, which accounts for Rs 6.44 crore, or 36.1%, of the district’s below-plan spending; that year has 1,090 activities, including 809 without costs, with Rs 7.45 crore planned and Rs 1.01 crore spent. The pattern continues in 2025-2026: 538 activities, 370 without costs, Rs 3.70 crore planned and Rs 61.96 lakh spent, or 16.7% of plan. By sector, Theme 6—Self-sufficient Infrastructure in Village—accounts for Rs 9.08 crore, or 50.9%, of the below-plan spending; it has 1,038 activities, Rs 11.81 crore planned and Rs 2.73 crore spent. Maintenance of community system also warrants attention, with Rs 4.55 crore planned and Rs 66.95 lakh spent, while water conservation has Rs 1.12 crore planned and nothing spent.

Work statuses need particular verification. Ganjam has 399 works marked ongoing—the most among the 9 districts—none marked completed, and 66 marked abandoned with Rs 1.91 crore planned on them, including 20 planned in 2020-2021. Another 183 works planned in 2022-2023 or earlier remain ongoing even though Rs 3.27 crore of their Rs 3.66 crore planned cost has been spent (89.2%). Sharagada accounts for 62.1% of the planned money on abandoned works, or Rs 1.19 crore, while holding 33.8% of the district’s activities, making it a clear place to begin checking those records.

The below-plan amount is otherwise spread across the four Gram Panchayats: Biswamathpur accounts for Rs 7.23 crore below plan and Sharagada Rs 4.63 crore, while Sharagada also accounts for Rs 85.77 lakh, or 51.0%, of spending below sanction. At block level, Rangeilunda records Rs 11.84 crore planned and Rs 2.73 crore spent, and holds 56.5% of the sanctioned amount; Khallikote records Rs 5.51 crore planned and Rs 1.39 crore spent, but accounts for Rs 0 in the sanction breakdown.

Finally, payment records should be reconciled with plans and works. Ganjam’s cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out, but only 35.4% of payments are linked to a planned activity, against a middle value of 47.0% across the 9 districts. Spending linked to planned activities totals Rs 5.65 crore, including Rs 2.57 crore in Rangeilunda, Rs 1.78 crore in Sheragada and Rs 1.30 crore in Khallikote. The practical review priorities are therefore to complete missing costs and approval records, verify long-running and abandoned works, examine Sharagada and Biswamathpur first, and reconcile Khallikote’s sanction and spending records.

### T15 - What is the position on abandoned works?

- used 20 of 20 findings, 465 words, 20 sentences, 23.2 words per sentence, 82 figures, 65% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

In the sample, works explicitly recorded as **WORK ABANDONED** carry Rs 5.85 crore of planned money across 18 Gram Panchayats. Sharagada accounts for 20.3% (Rs 1.19 crore), Bheden for 15.0% (Rs 87.81 lakh), and the remaining 16 Gram Panchayats together for Rs 3.78 crore. Separately, Rs 25.45 lakh is recorded against abandoned works whose activity status is **WORK ONGOING**, concentrated in Kalyansinghpur at 42.5% (Rs 10.81 lakh) and Bandhpali at 37.9% (Rs 9.64 lakh); these status and abandonment entries should be reconciled.

New/Fresh works carry Rs 3.07 crore of planned money on abandoned works across 20 Gram Panchayats, led by Bheden at 23.6% (Rs 72.52 lakh) and Bandhpali at 16.9% (Rs 51.89 lakh). Maintenance carries Rs 2.56 crore, with a much sharper concentration in Sharagada at 43.1% (Rs 1.10 crore), followed by Kalyansinghpur at 11.1% (Rs 28.39 lakh). Upgradation is smaller at Rs 38.49 lakh across 17 Gram Panchayats, but Chikilli accounts for 47.1% (Rs 18.14 lakh) and Hirlipali for 40.3% (Rs 15.50 lakh). New/Fresh also has the highest number of abandoned activities in 5 of 6 fiscal years; the exception is 2022-2023, when Maintenance is highest.

The local concentrations differ by purpose. Under Self-sufficient Infrastructure in Village, Rs 2.30 crore is recorded, with Sharagada at 33.8% (Rs 77.65 lakh) and Kalyansinghpur at 11.2% (Rs 25.81 lakh). Under Clean and Green Village, Rs 1.87 crore is recorded, led by Bheden at 17.4% (Rs 32.54 lakh) and Sharagada at 10.8% (Rs 20.12 lakh). Sharagada also accounts for 63.9% (Rs 56.07 lakh) of the Rs 87.77 lakh under Maintenance of community system, while Roads total Rs 51.85 lakh, led by Bheden at 30.5% (Rs 15.82 lakh) and Kalyansinghpur at 21.2% (Rs 11.00 lakh). By activity count, however, Sanitation is the leading focus area in 7 of 9 districts; Koraput and Kandhamal show no clear pattern.

Bargarh has the highest planned money on abandoned works among districts across the LSDG themes. Within Village with Good Governance, Rs 42.00 lakh spans 6 fiscal years, with 2021-2022 accounting for 63.6% (Rs 26.72 lakh); Bargarh accounts for 55.0% (Rs 23.11 lakh) and Rayagada for 28.3% (Rs 11.89 lakh). Bargarh also accounts for 59.2% (Rs 6.75 lakh) of the Rs 11.40 lakh under Child Friendly Village.

Two record-level checks stand out. Within Good Governance, 69.3% (Rs 29.11 lakh) has no sanctioning authority recorded, covering 1,681 rows. Among Sarpanch-sanctioned works, Rs 80.44 lakh is recorded across 17 Gram Panchayats, with Sharagada accounting for 83.4% (Rs 67.09 lakh). Finally, Code 101 accounts for the majority of planned money on abandoned works in 17 of 20 Gram Panchayats—Andhrua, Boipariguda and Laxmipur excepted—and the majority of abandoned activities in 8 of 9 districts, with Koraput the exception. Code 101 is highest by activity count in 5 of 6 fiscal years; in 2022-2023, Code 105 is highest.

What the officer sees instead:

```
- Within LSDG theme Theme 8 - Village with Good Governance, planned money on abandoned works totals Rs 42.00 lakh across 6 fiscal years. It is concentrated: 2021-2022 accounts for 63.6% of it (Rs 26.72 lakh). The remaining 5 together account for Rs 15.28 lakh. For size: 2021-2022 holds 1.7% of the 1,748 activities behind these totals, against 63.6% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work New/Fresh, planned money on abandoned works totals Rs 3.07 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 23.6% (Rs 72.52 lakh), then Bandhpali at 16.9% (Rs 51.89 lakh). The remaining 18 together account for Rs 1.82 crore. For size: Bheden holds 6.4% of the 11,047 activities behind these totals, against 23.6% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, planned money on abandoned works totals Rs 2.30 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 33.8% (Rs 77.65 lakh), then Kalyansinghpur at 11.2% (Rs 25.81 lakh). The remaining 18 together account for Rs 1.26 crore. For size: Sharagada holds 5.2% of the 4,693 activities behind these totals, against 33.8% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 5 - Clean and Green Village , planned money on abandoned works totals Rs 1.87 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 17.4% (Rs 32.54 lakh), then Sharagada at 10.8% (Rs 20.12 lakh). The remaining 18 together account for Rs 1.34 crore. For size: Bheden holds 6.8% of the 2,127 activities behind these totals, against 17.4% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work Upgradation, planned money on abandoned works totals Rs 38.49 lakh across 17 Gram Panchayats. It is spread across them without one standing out: the largest is Chikilli at 47.1% (Rs 18.14 lakh), then Hirlipali at 40.3% (Rs 15.50 lakh). The remaining 15 together account for Rs 4.85 lakh. For size: Chikilli holds 10.6% of the 104 activities behind these totals, against 47.1% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, planned money on abandoned works totals Rs 42.00 lakh across 9 districts. It is spread across them without one standing out: the largest is Bargarh at 55.0% (Rs 23.11 lakh), then Rayagada at 28.3% (Rs 11.89 lakh). The remaining 7 together account for Rs 7.00 lakh. For size: Bargarh holds 20.5% of the 1,748 activities behind these totals, against 55.0% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work Maintenance, planned money on abandoned works totals Rs 2.56 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 43.1% (Rs 1.10 crore), then Kalyansinghpur at 11.1% (Rs 28.39 lakh). The remaining 18 together account for Rs 1.17 crore. For size: Sharagada holds 9.9% of the 1,207 activities behind these totals, against 43.1% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Maintenance of community system, planned money on abandoned works totals Rs 87.77 lakh across 20 Gram Panchayats. It is concentrated: Sharagada accounts for 63.9% of it (Rs 56.07 lakh). The remaining 19 together account for Rs 31.70 lakh. For size: Sharagada holds 6.5% of the 1,367 activities behind these totals, against 63.9% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Roads, planned money on abandoned works totals Rs 51.85 lakh across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 30.5% (Rs 15.82 lakh), then Kalyansinghpur at 21.2% (Rs 11.00 lakh). The remaining 18 together account for Rs 25.03 lakh. For size: Bheden holds 8.0% of the 339 activities behind these totals, against 30.5% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, planned money on abandoned works totals Rs 42.00 lakh across 5 sanctioning authority values. It is concentrated: (not recorded) accounts for 69.3% of it (Rs 29.11 lakh). The remaining 4 together account for Rs 12.89 lakh. 1,681 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 29.11 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status WORK ONGOING, planned money on abandoned works totals Rs 25.45 lakh across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalyansinghpur at 42.5% (Rs 10.81 lakh), then Bandhpali at 37.9% (Rs 9.64 lakh). The remaining 18 together account for Rs 5.00 lakh. For size: Kalyansinghpur holds 4.4% of the 2,110 activities behind these totals, against 42.5% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within sanctioning authority Sarpanch, planned money on abandoned works totals Rs 80.44 lakh across 17 Gram Panchayats. It is concentrated: Sharagada accounts for 83.4% of it (Rs 67.09 lakh). The remaining 16 together account for Rs 13.35 lakh. For size: Sharagada holds 0.7% of the 1,319 activities behind these totals, against 83.4% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status WORK ABANDONED, planned money on abandoned works totals Rs 5.85 crore across 18 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 20.3% (Rs 1.19 crore), then Bheden at 15.0% (Rs 87.81 lakh). The remaining 16 together account for Rs 3.78 crore. For size: Sharagada holds 4.5% of the 420 activities behind these totals, against 20.3% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, planned money on abandoned works totals Rs 11.40 lakh across 9 districts. It is concentrated: Bargarh accounts for 59.2% of it (Rs 6.75 lakh). The remaining 8 together account for Rs 4.65 lakh. For size: Bargarh holds 25.4% of the 1,041 activities behind these totals, against 59.2% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all LSDG theme values, Bargarh has the highest planned money on abandoned works among districts
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), Code 101 accounts for the majority of planned money on abandoned works among output type values. Exception: Andhrua (no clear pattern); Boipariguda (no clear pattern); Laxmipur (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (7/9), Sanitation has the highest activities abandoned among focus area values. Exception: Koraput (no clear pattern); Kandhamal (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), New/Fresh has the highest activities abandoned among type of work values. Exception: 2022-2023 (Maintenance has the highest activities abandoned among type of work values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (8/9), Code 101 accounts for the majority of activities abandoned among output type values. Exception: Koraput (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), Code 101 has the highest activities abandoned among output type values. Exception: 2022-2023 (Code 105 has the highest activities abandoned among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### TWO-01 - Compare Kalimela and Bheden

- used 5 of 8 findings, 305 words, 12 sentences, 25.4 words per sentence, 37 figures, 38% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A4, A5, A4, A5, A6, A7, A6, A7

Kalimela and Bheden are similar in planning scale: Kalimela has 852 planned activities, the 5th most of 16 blocks, while Bheden has 838, the 6th most; both are above the middle value of 712. Kalimela’s planned cost is Rs 7.65 crore, the 2nd highest, and Bheden’s is Rs 7.22 crore, the 3rd highest, against a middle value of Rs 4.48 crore. Within the six Gram Panchayats under panchayat bhawan No, they are also the two largest by planned activities, planned cost and reported population, with Kalimela reporting 10,681 people and Bheden 9,005. 

Bheden has the larger gap in basic cost information: 466 activities (55.6%) have no cost attached, compared with 392 (46.0%) in Kalimela. Correspondingly, Kalimela has 460 activities planned with a cost and Bheden 372 within the six-Gram-Panchayat breakdown. This makes Bheden’s uncosted activity records a particular point for reconciliation, although Kalimela also has a substantial number without costs. 

Both blocks combine large plans with low spending relative to those plans. Kalimela has Rs 2.08 crore sanctioned and Rs 1.76 crore spent, both the 5th highest of 16 blocks; Bheden has Rs 1.76 crore sanctioned and Rs 1.62 crore spent, both the 7th highest. Kalimela’s spending is 23.0% of planned cost and Rs 5.90 crore below plan, while Bheden’s is 22.4% and Rs 5.60 crore below plan; the middle spending level across the 16 blocks is 36.6%. Bheden therefore has the lower spending ratio, ranking 2nd lowest, while Kalimela ranks 4th lowest and carries the larger below-plan amount. Together they account for most of the recorded shortfall in the six-Gram-Panchayat breakdown: Kalimela represents 38.7% and Bheden 36.7%, with the remaining four together at Rs 3.75 crore below plan. The next review should accordingly examine uncosted activities, approvals and spending records in both blocks, without treating these figures as evidence of why spending is low.

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 425 words, 16 sentences, 26.6 words per sentence, 53 figures, 87% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A4, A4, A5, A5, A6, A7, A6, A7

Chikilli has 640 planned activities, the 9th most of 20 Gram Panchayats, while Hirlipali has 777, the 5th most; both are above the sample middle value of 602.5. Chikilli’s planned cost is Rs 5.51 crore, the 6th highest, whereas Hirlipali’s is Rs 2.46 crore, the 7th lowest; the sample middle value is Rs 3.10 crore. Cost information is incomplete in both, but more extensive gaps appear in Hirlipali: 329 activities (51.4%) have no cost attached in Chikilli, compared with 563 (72.5%) in Hirlipali. 

The approval records differ sharply. Chikilli has nothing sanctioned on record, while Hirlipali has Rs 1.25 crore sanctioned for activities with an approval on file, the 8th lowest of 20 Gram Panchayats against a middle value of Rs 1.37 crore. Chikilli has the lowest sanctioned amount and lowest proposed cost at sanction across all fiscal years. It also has the lowest activities with technical approval and administrative approval in most fiscal years (5/6), with 2023-2024 showing no clear pattern for either measure. 

Chikilli spent Rs 1.39 crore on planned activities, the 9th highest, compared with Hirlipali’s Rs 1.19 crore, the 7th lowest; the sample middle value is Rs 1.28 crore. Relative to plan, however, Chikilli’s spending is 25.2%, the 6th lowest, and Rs 4.12 crore below plan. Hirlipali’s spending is 48.3% of planned cost, the 7th highest and above the sample middle value of 42.0%, leaving it Rs 1.27 crore below plan. 

Both spread general-component spending across 7 LSDG themes without one standing out: the total is Rs 1.63 crore in Chikilli and Rs 1.30 crore in Hirlipali. In Chikilli, Theme 6 - Self-sufficient Infrastructure in Village accounts for 46.9% (Rs 76.32 lakh), followed by Theme 5 - Clean and Green Village at 19.2% (Rs 31.28 lakh), with the remaining 5 themes together accounting for Rs 55.28 lakh. In Hirlipali, Theme 6 accounts for 33.7% (Rs 43.89 lakh), closely followed by Theme 4 - Water Sufficient Village at 32.0% (Rs 41.67 lakh), with the remaining 5 together at Rs 44.56 lakh. Chikilli is also the sole exception among the Gram Panchayats to the otherwise even spread of spending against both plan and sanction across fund components; this concerns how spending is distributed, not how much any component spends. 

For review, Chikilli’s absent sanction record and its consistently low approval positions are the clearest records to reconcile, alongside its large gap between planned cost and spending. In Hirlipali, the high proportion of activities without attached costs is the more prominent planning-record issue, even though its spending represents a larger share of planned cost.

### TWO-03 - Compare Khordha and Cuttack districts

- used 6 of 8 findings, 304 words, 15 sentences, 20.3 words per sentence, 37 figures, 53% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A1, A3, A4, A5, A4, A5, A6, A6, A7, A7, A2, A2

Khordha has a larger planned programme and higher recorded sanctions and spending than Cuttack. It has 1,316 planned activities with a planned cost of Rs 5.95 crore, compared with 1,104 activities and Rs 5.35 crore in Cuttack. For activities with an approval on file, Khordha has Rs 4.06 crore sanctioned and Rs 3.33 crore spent, against Rs 2.33 crore sanctioned and Rs 2.17 crore spent in Cuttack. Spending equals 55.9% of planned cost in Khordha—the highest among the nine districts—and 40.5% in Cuttack. Nevertheless, both remain below plan: by Rs 2.63 crore in Khordha and Rs 3.18 crore in Cuttack.

Cost completeness is a common records issue. Khordha has 546 activities (41.5%) without a cost attached, while Cuttack has 465 (42.1%). This makes uncosted activities a shared point for reconciliation alongside the review of sanctions and payments.

Within each district, spending is distributed across the covered Gram Panchayats rather than dominated by one. In Khordha, Andhrua accounts for the largest shares of planned cost and spending—42.1% (Rs 2.51 crore) and 44.7% (Rs 1.49 crore), respectively—followed by Barimunda and Itipur. In Cuttack, Govindapur holds 56.2% of planned cost (Rs 3.00 crore), while Dadhapatna accounts for 57.1% of spending (Rs 1.24 crore), with Govindapur accounting for the remaining 42.9% (Rs 92.85 lakh).

The below-plan amounts also have different local concentrations. Govindapur accounts for 65.3% of Cuttack’s shortfall (Rs 2.07 crore below plan), compared with Dadhapatna’s 34.7% (Rs 1.10 crore); Govindapur’s spending measured against plan is 30.9% as a ratio. In Khordha, the shortfall is more evenly spread: Andhrua accounts for 38.9% (Rs 1.02 crore), Itipur for 34.7% (Rs 90.99 lakh), and Barimunda for Rs 69.45 lakh; Andhrua’s corresponding ratio is 59.3%. The next review can therefore examine uncosted activities in both districts, while checking the Panchayat-level records underlying Govindapur’s larger shortfall and Khordha’s more distributed gap.

### VAG-02 - What should I raise at the next review meeting?

- used 16 of 16 findings, 582 words, 20 sentences, 29.1 words per sentence, 72 figures, 65% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Put Theme 6 – Self-sufficient Infrastructure in Village at the top of the review: spending is Rs 20.13 crore below plan across 16 blocks, without a single dominant block; Sheragada accounts for Rs 3.36 crore below plan and Rangeilunda for Rs 3.11 crore, while the remaining 14 blocks account for Rs 13.67 crore. By focus area, Maintenance of community system accounts for Rs 7.12 crore below plan and Roads for Rs 4.74 crore, with the remaining six focus areas accounting for Rs 8.27 crore. Sharagada Gram Panchayat warrants specific attention: its shortfall is Rs 4.63 crore, of which Maintenance of community system accounts for Rs 2.74 crore, although that focus area holds 9.7% of the Gram Panchayat’s 920 activities. Alongside work progress, ask for scheme details to be reconciled: 4,036 Theme 6 rows have no scheme recorded, and these account for Rs 18.51 crore, or 91.9%, of the theme’s shortfall. 

Use the district pattern to decide where to seek explanations. Bargarh and Ganjam are lowest in spending measured against plan in 6/7 LSDG themes; the exception is Theme 4 – Water Sufficient Village, where Ganjam and Malkangiri are lowest. Rangeilunda recurs as a local point for review. Within Theme 3 – Child Friendly Village, it accounts for Rs 1.34 crore, or 50.3%, of the Rs 2.67 crore shortfall while holding 18.5% of the 1,041 activities; at district level, Ganjam accounts for Rs 1.71 crore, or 63.8%, of that theme’s shortfall. Rangeilunda also accounts for Rs 2.36 crore, or 27.4%, of Theme 5 – Clean and Green Village’s Rs 8.62 crore shortfall, followed by Bheden at Rs 93.73 lakh, or 10.9%; the remaining 14 blocks account for Rs 5.32 crore. 

For Theme 8 – Village with Good Governance, combine expenditure review with a check of sanctions and work records. Its shortfall is Rs 2.41 crore, with Bheden the largest block contributor at Rs 59.78 lakh, or 24.8%, followed by Kalimela at Rs 37.29 lakh, or 15.5%. Buildings account for Rs 1.66 crore, or 68.6%, of the shortfall while holding 7.2% of the 1,748 activities, and Public Works account for Rs 2.10 crore, or 87.1%. In parallel, 1,681 rows have no sanctioning authority recorded and account for Rs 2.20 crore, or 91.3%, of the shortfall; these records should be reconciled before drawing conclusions about individual works or authorities. 

Water and housing require a different line of questioning because their patterns are less concentrated overall but include strong local exceptions. Theme 4 – Water Sufficient Village is Rs 13.11 crore below plan across 20 Gram Panchayats: Kalimela accounts for Rs 3.34 crore, or 25.5%, Boipariguda for Rs 1.32 crore, or 10.1%, and the remaining 18 Gram Panchayats for Rs 8.45 crore. Drinking water and Sanitation are also the lowest focus areas in spending measured against plan across all social composition groups. In Rural housing, by contrast, Boipariguda accounts for Rs 2.13 crore, or 95.7%, of the Rs 2.23 crore shortfall while holding 2.0% of the 305 activities; the other 19 Gram Panchayats together account for Rs 9.50 lakh. 

Finally, use planned allocations to frame, rather than explain, these spending patterns. Theme 6 has the highest untied grant planned in 18/20 Gram Panchayats; the exceptions are Boipariguda, where the Unmapped LSDG theme is highest, and Kalimela, where Theme 4 – Water Sufficient Village is highest. The review should therefore distinguish broad infrastructure and water shortfalls from the concentrated cases in Rangeilunda, Sharagada, Boipariguda and Kalimela, while treating missing scheme and sanctioning-authority fields as immediate record-reconciliation items.

What the officer sees instead:

```
- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 16 blocks. It is concentrated: Rangeilunda accounts for 50.3% of it (Rs 1.34 crore below plan). The remaining 15 together account for Rs 1.33 crore below plan. For size: Rangeilunda holds 18.5% of the 1,041 activities behind these totals, against 50.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rangeilunda is 8.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Bheden at 24.8% (Rs 59.78 lakh below plan), then Kalimela at 15.5% (Rs 37.29 lakh below plan). The remaining 14 together account for Rs 1.44 crore below plan. For size: Bheden holds 2.2% of the 1,748 activities behind these totals, against 24.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bheden is 0.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 asset category values. It is concentrated: Buildings accounts for 68.6% of it (Rs 1.66 crore below plan). The remaining 4 together account for Rs 75.69 lakh below plan. For size: Buildings holds 7.2% of the 1,748 activities behind these totals, against 68.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 37.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 8 focus area values. It is spread across them without one standing out: the largest is Maintenance of community system at 35.4% (Rs 7.12 crore below plan), then Roads at 23.5% (Rs 4.74 crore below plan). The remaining 6 together account for Rs 8.27 crore below plan. For size: Maintenance of community system holds 29.1% of the 4,693 activities behind these totals, against 35.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Maintenance of community system is 25.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 sanctioning authority values. It is concentrated: (not recorded) accounts for 91.3% of it (Rs 2.20 crore below plan). The remaining 4 together account for Rs 21.03 lakh below plan. 1,681 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 2.20 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Sheragada at 16.7% (Rs 3.36 crore below plan), then Rangeilunda at 15.4% (Rs 3.11 crore below plan). The remaining 14 together account for Rs 13.67 crore below plan. For size: Sheragada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sheragada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 5 - Clean and Green Village , spending measured against plan totals Rs 8.62 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 27.4% (Rs 2.36 crore below plan), then Bheden at 10.9% (Rs 93.73 lakh below plan). The remaining 14 together account for Rs 5.32 crore below plan. For size: Rangeilunda holds 6.0% of the 2,127 activities behind these totals, against 27.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rangeilunda is 16.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Boipariguda at 10.1% (Rs 1.32 crore below plan). The remaining 18 together account for Rs 8.45 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 2 activity type values. It is concentrated: Public Works accounts for 87.1% of it (Rs 2.10 crore below plan). The one remaining, Beneficiary Oriented Programmes, accounts for Rs 31.04 lakh below plan. For size: Public Works holds 27.3% of the 1,748 activities behind these totals, against 87.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Public Works is 35.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 9 districts. It is concentrated: Ganjam accounts for 63.8% of it (Rs 1.71 crore below plan). The remaining 8 together account for Rs 96.92 lakh below plan. For size: Ganjam holds 28.6% of the 1,041 activities behind these totals, against 63.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Ganjam is 9.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, spending measured against plan totals Rs 4.63 crore below plan across 22 focus area values. It is concentrated: Maintenance of community system accounts for 59.3% of it (Rs 2.74 crore below plan). The remaining 21 together account for Rs 1.88 crore below plan. For size: Maintenance of community system holds 9.7% of the 920 activities behind these totals, against 59.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Maintenance of community system is 9.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 5 scheme values. It is concentrated: (not recorded) accounts for 91.9% of it (Rs 18.51 crore below plan). The remaining 4 together account for Rs 1.62 crore below plan. 4,036 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 18.51 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most LSDG theme values (6/7), Bargarh and Ganjam are lowest in spending measured against plan among districts. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in spending measured against plan among districts)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Drinking water and Sanitation are lowest in spending measured against plan among focus area values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (18/20), Theme 6 - Self-sufficient Infrastructure in Village has the highest untied grant planned among LSDG theme values. Exception: Boipariguda (Unmapped LSDG theme has the highest untied grant planned among LSDG theme values); Kalimela (Theme 4 - Water Sufficient Village has the highest untied grant planned among LSDG theme values)
   (ranked 20 of 32 in the current feed)

(as of 2026-09-11)
```

### VAG-03 - Where is the biggest problem?

- used 10 of 10 findings, 424 words, 16 sentences, 26.5 words per sentence, 57 figures, 60% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The largest recorded gap is in activities where office internet and computer readiness is “Not ready”: spending measured against plan is Rs 27.80 crore below plan across 10 Gram Panchayats. The gap is spread rather than dominated by one Panchayat: Kalimela accounts for 21.2% (Rs 5.90 crore below plan), Bheden for 20.1% (Rs 5.60 crore below plan), and the remaining 8 together for Rs 16.30 crore below plan; Kalimela’s ratio is 23.0%. 

The next major area is Theme 6 – Self-sufficient Infrastructure in Village, at Rs 20.13 crore below plan across both 20 Gram Panchayats and 16 blocks. This too is spread across locations. Sharagada accounts for 16.7% (Rs 3.36 crore below plan), followed by Biswamathpur at 13.2% (Rs 2.66 crore below plan); at block level, Rangeilunda follows Sheragada with 15.4% (Rs 3.11 crore below plan). 

Other substantial gaps show a mix of dispersed and concentrated patterns. Among Gram Panchayats recording “Far” for distance to a bus stop, spending is Rs 14.14 crore below plan across 6 Panchayats, with Biswamathpur alone accounting for 51.1% (Rs 7.23 crore below plan). Theme 4 – Water Sufficient Village is Rs 13.11 crore below plan across 20 Panchayats, led by Kalimela at 25.5% (Rs 3.34 crore below plan) and Boipariguda at 10.1% (Rs 1.32 crore below plan). Theme 5 – Clean and Green Village is Rs 8.62 crore below plan across 16 blocks, with Rangeilunda contributing 27.4% (Rs 2.36 crore below plan). 

Two smaller totals are much more concentrated and lend themselves to focused record checks. Theme 3 – Child Friendly Village is Rs 2.67 crore below plan across 16 blocks, with Rangeilunda accounting for 50.3% (Rs 1.34 crore below plan). Rural housing is Rs 2.23 crore below plan across 20 Panchayats, of which Boipariguda accounts for 95.7% (Rs 2.13 crore below plan), despite holding 2.0% of the 305 activities behind the totals. 

Separately, Theme 8 – Village with Good Governance has Rs 42.00 lakh of planned money on abandoned works across 20 Panchayats, without one dominant location: Kalyansinghpur accounts for 28.3% (Rs 11.89 lakh) and Bheden for 28.2% (Rs 11.83 lakh). At district level, Bargarh and Ganjam are lowest in spending measured against plan in 6 of 7 LSDG themes; the exception is Theme 4, where Ganjam and Malkangiri are lowest. 

The first review should therefore cover the widespread gaps in “Not ready” internet and computer activities and Theme 6, alongside targeted reconciliation in Biswamathpur, Rangeilunda and Boipariguda where particular gaps are concentrated. These findings identify where recorded spending differs from plan; they do not establish why.

What the officer sees instead:

```
- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, planned money on abandoned works totals Rs 42.00 lakh across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalyansinghpur at 28.3% (Rs 11.89 lakh), then Bheden at 28.2% (Rs 11.83 lakh). The remaining 18 together account for Rs 18.28 lakh. For size: Kalyansinghpur holds 1.0% of the 1,748 activities behind these totals, against 28.3% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 16.7% (Rs 3.36 crore below plan), then Biswamathpur at 13.2% (Rs 2.66 crore below plan). The remaining 18 together account for Rs 14.12 crore below plan. For size: Sharagada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 16 blocks. It is concentrated: Rangeilunda accounts for 50.3% of it (Rs 1.34 crore below plan). The remaining 15 together account for Rs 1.33 crore below plan. For size: Rangeilunda holds 18.5% of the 1,041 activities behind these totals, against 50.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rangeilunda is 8.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within office internet and computer Not ready, spending measured against plan totals Rs 27.80 crore below plan across 10 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 21.2% (Rs 5.90 crore below plan), then Bheden at 20.1% (Rs 5.60 crore below plan). The remaining 8 together account for Rs 16.30 crore below plan. For size: Kalimela holds 13.3% of the 6,392 activities behind these totals, against 21.2% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 23.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 5 - Clean and Green Village , spending measured against plan totals Rs 8.62 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 27.4% (Rs 2.36 crore below plan), then Bheden at 10.9% (Rs 93.73 lakh below plan). The remaining 14 together account for Rs 5.32 crore below plan. For size: Rangeilunda holds 6.0% of the 2,127 activities behind these totals, against 27.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rangeilunda is 16.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Boipariguda at 10.1% (Rs 1.32 crore below plan). The remaining 18 together account for Rs 8.45 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within distance to a bus stop Far, spending measured against plan totals Rs 14.14 crore below plan across 6 Gram Panchayats. It is concentrated: Biswamathpur accounts for 51.1% of it (Rs 7.23 crore below plan). The remaining 5 together account for Rs 6.91 crore below plan. For size: Biswamathpur holds 14.3% of the 3,781 activities behind these totals, against 51.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Sheragada at 16.7% (Rs 3.36 crore below plan), then Rangeilunda at 15.4% (Rs 3.11 crore below plan). The remaining 14 together account for Rs 13.67 crore below plan. For size: Sheragada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sheragada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most LSDG theme values (6/7), Bargarh and Ganjam are lowest in spending measured against plan among districts. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in spending measured against plan among districts)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### VAG-04 - Is money moving steadily or in year-end bursts?

- used 10 of 10 findings, 424 words, 16 sentences, 26.5 words per sentence, 73 figures, 98% of the handed figures, 1 tries

Across the sample, spending linked to a planned activity is broadly spread over time rather than concentrated in a single year-end burst. It totals Rs 24.00 crore over 72 calendar months: the largest month is 2025-03 at 4.4% (Rs 1.05 crore), followed by 2026-03 at 4.2% (Rs 99.60 lakh), while the remaining 70 months account for Rs 21.95 crore. The quarterly view is similar, with 2026-Q1 largest at 8.3% (Rs 1.99 crore), followed by 2025-Q1 at 8.0% (Rs 1.92 crore); the other 22 quarters together account for Rs 20.08 crore. Thus, March and the first calendar quarter lead the individual periods without dominating planned-activity spending overall.

Cashbook payouts require separate attention because they show clearer seasonality. Cashbook money paid out shows a seasonal pattern in 2/3 time-unit views across several measures, although there is no clear fiscal-year pattern. On a calendar-month basis, this seasonality appears in 3/4 population-size bands; Gram Panchayats with 10,000 people and above follow a different pattern. More broadly, 6/9 measures have outliers at 2025-03 and 2026-03, while 8/9 have an upward outlier at 2026-Q1; spending linked to a planned activity is the exception in the quarterly comparison. The timing is not uniform across record types: planned-activity spending instead has an upward outlier at 2022-01, sanction records have outliers at 2022-09 and 2025-08, and sanctioned amount follows a different pattern.

There are nevertheless specific periods and places with stronger bunching. In fiscal year 2020-2021, planned-activity spending totalled Rs 42.43 lakh, with 2021-02 accounting for 50.9% (Rs 21.59 lakh) and 2021-03 for 33.2% (Rs 14.08 lakh); the remaining 10 months together accounted for Rs 6.76 lakh. Fiscal year 2023-2024 was more spread out: of Rs 3.66 crore, 2024-02 accounted for 15.3% (Rs 55.84 lakh) and 2024-03 for 10.6% (Rs 38.88 lakh), leaving Rs 2.71 crore across the other 10 months. In Andhrua, the two largest quarters are both first calendar quarters, but neither dominates the total: of Rs 1.49 crore over 24 quarters, 2026-Q1 accounts for 18.8% (Rs 27.88 lakh) and 2025-Q1 for 17.6% (Rs 26.11 lakh), with Rs 94.56 lakh across the remaining 22. An earlier upward outlier at 2021-Q1 also appears in 5/9 measures, but payment vouchers, planned-activity spending and sanction records are among the exceptions.

For review, the key distinction is between broadly distributed planned-activity spending and seasonal or outlier behaviour in cashbook and other measures. The flagged March and first-quarter periods should be reconciled with the relevant payment and sanction records, with separate attention to 2020-2021 and Andhrua, rather than treating year-end concentration as uniform across the sample.

### VAG-06 - Anything worth my attention this quarter?

- used 11 of 11 findings, 451 words, 16 sentences, 28.2 words per sentence, 71 figures, 81% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The largest gap among the themes shown is in **Theme 6 – Self-sufficient Infrastructure in Village**, where spending is Rs 20.13 crore below plan across 16 blocks. Sheragada accounts for 16.7% (Rs 3.36 crore below plan) and Rangeilunda for 15.4% (Rs 3.11 crore below plan); the remaining 14 blocks together account for Rs 13.67 crore below plan, so attention should not be limited to the two largest contributors. **Theme 5 – Clean and Green Village** is Rs 8.62 crore below plan across 20 Gram Panchayats, with Biswamathpur accounting for 25.0% (Rs 2.15 crore below plan), Bheden for 10.9% (Rs 93.73 lakh below plan), and the remaining 18 together for Rs 5.53 crore below plan. 

Two narrower concentrations merit scrutiny. In **Theme 3 – Child Friendly Village**, spending is Rs 2.67 crore below plan across 9 districts, with Ganjam accounting for 63.8% (Rs 1.71 crore below plan) and the other 8 districts together for Rs 96.92 lakh below plan. Ganjam holds 28.6% of the 1,041 activities behind these totals, while its spending measured against plan as a ratio is 9.4%. More broadly, Bargarh and Ganjam are lowest in spending measured against plan among districts in 6/7 LSDG themes; the exception is Theme 4 – Water Sufficient Village, where Ganjam and Malkangiri are lowest. 

**Boipariguda requires separate reconciliation.** Its spending is Rs 4.75 crore below plan across 22 focus areas, principally Rural housing at 44.9% (Rs 2.13 crore below plan) and Drinking water at 26.5% (Rs 1.26 crore below plan); the remaining 20 focus areas together account for Rs 1.35 crore below plan. Across all 20 Gram Panchayats, Rural housing is Rs 2.23 crore below plan, and Boipariguda alone accounts for 95.7% of that amount (Rs 2.13 crore below plan), despite holding 2.0% of the 305 activities behind the totals. 

In **Theme 8 – Village with Good Governance**, spending is Rs 2.41 crore below plan. Buildings account for 68.6% (Rs 1.66 crore below plan) while holding 7.2% of the 1,748 activities; their spending measured against plan as a ratio is 37.4%. There is also a clear record-completeness issue: 1,681 rows have no sanctioning authority on file, and these account for 91.3% of the theme’s below-plan amount, or Rs 2.20 crore below plan. These records should be reconciled alongside the review of building works. 

Finally, spending linked to a planned activity is increasing over calendar quarter in 6/9 districts, with Bargarh, Koraput and Cuttack following different patterns. An above-side outlier appears in 2026-Q1 for 8/9 measures, but spending linked to a planned activity is the exception. That spending totals Rs 24.00 crore across 24 calendar quarters; 2026-Q1 is the largest quarter at 8.3% (Rs 1.99 crore), followed by 2025-Q1 at 8.0% (Rs 1.92 crore).

What the officer sees instead:

```
- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 9 districts. It is concentrated: Ganjam accounts for 63.8% of it (Rs 1.71 crore below plan). The remaining 8 together account for Rs 96.92 lakh below plan. For size: Ganjam holds 28.6% of the 1,041 activities behind these totals, against 63.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Ganjam is 9.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 asset category values. It is concentrated: Buildings accounts for 68.6% of it (Rs 1.66 crore below plan). The remaining 4 together account for Rs 75.69 lakh below plan. For size: Buildings holds 7.2% of the 1,748 activities behind these totals, against 68.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 37.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 sanctioning authority values. It is concentrated: (not recorded) accounts for 91.3% of it (Rs 2.20 crore below plan). The remaining 4 together account for Rs 21.03 lakh below plan. 1,681 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 2.20 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending measured against plan totals Rs 4.75 crore below plan across 22 focus area values. It is spread across them without one standing out: the largest is Rural housing at 44.9% (Rs 2.13 crore below plan), then Drinking water at 26.5% (Rs 1.26 crore below plan). The remaining 20 together account for Rs 1.35 crore below plan. For size: Rural housing holds 0.9% of the 647 activities behind these totals, against 44.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rural housing is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, spending linked to a planned activity totals Rs 24.00 crore across 24 calendar quarters. It is spread across them without one standing out: the largest is 2026-Q1 at 8.3% (Rs 1.99 crore), then 2025-Q1 at 8.0% (Rs 1.92 crore). The remaining 22 together account for Rs 20.08 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 5 - Clean and Green Village , spending measured against plan totals Rs 8.62 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 25.0% (Rs 2.15 crore below plan), then Bheden at 10.9% (Rs 93.73 lakh below plan). The remaining 18 together account for Rs 5.53 crore below plan. For size: Biswamathpur holds 3.1% of the 2,127 activities behind these totals, against 25.0% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 11.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Sheragada at 16.7% (Rs 3.36 crore below plan), then Rangeilunda at 15.4% (Rs 3.11 crore below plan). The remaining 14 together account for Rs 13.67 crore below plan. For size: Sheragada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sheragada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most districts (6/9), spending linked to a planned activity is increasing over calendar quarter. Exception: Bargarh (different pattern); Koraput (different pattern); Cuttack (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most measures (8/9), several measures has an outlier at 2026-Q1 (above) in calendar quarter. Exception: spending linked to a planned activity (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), Bargarh and Ganjam are lowest in spending measured against plan among districts. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in spending measured against plan among districts)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```
