# Writer test: inkling-low

Run 2026-11-25T12:10:43 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | thinkingmachines/inkling |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 27 |
| Answers lost (plain sentences shown instead) | 23 (20 on 2_numerals_cited, 8 on 1_ids_known) |
| Passed on the first try | 21 |
| Writer calls | 79 |
| Seconds per answer, middle | 15.4 |
| Findings used, of those handed (middle) | 8 of 8 |
| Words per answer, middle | 340 |
| Words per answer, most | 896 |
| Sentences per answer, middle | 13 |
| Words per sentence, middle | 25.6 |
| Sentences over 25 words | 47% |
| Figures per answer, middle | 56 |
| Figures per sentence, middle | 4.0 |
| Sentences with more than 2 figures | 67% |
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

- used 6 of 8 findings, 730 words, 26 sentences, 28.1 words per sentence, 138 figures, 73% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (40 of 61): A1, A2, A3, A4, A5, A6, A7, B, D, DS, DS, F1, F2, D, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, H2, E1, E2, E3, E5, E4, G1, G3

Biswamathpur Gram Panchayat reports 540 planned activities, 6th fewest in the 20-GP sample and below the median of 602.5; 296 (54.8%) carry no cost, yet its planned cost is Rs 8.65 crore — the highest in the sample — against a median of Rs 3.10 crore. Sanctioned approvals cover Rs 1.84 crore (4th highest; median Rs 1.37 crore), and spending on planned activities is Rs 1.42 crore (6th highest; median Rs 1.28 crore). That spending equals 16.4% of plan, the lowest in the sample versus a median of 42.0%, leaving Rs 7.23 crore below plan.

The shortfall is not evenly spread. By fiscal year, 2023-2024 holds 39.6% of the 540 activities but accounts for 68.6% of the Rs 7.23-crore gap (Rs 4.96 crore below plan); the other five years together account for Rs 2.27 crore below plan. By activity type, Public Works holds 77.6% of activities and 99.9% of the gap (Rs 7.22 crore), at a 16.4% spend-to-plan ratio, while Beneficiary Oriented Programmes show Rs 93,200 below plan. By scheme, 414 rows lack a scheme entry — counted as (not recorded) — and they carry 94.2% of the gap (Rs 6.81 crore). Of the Rs 8.65-crore plan, Rs 7.75 crore (89.6%) is untied grant and Rs 89.99 lakh (10.4%) tied; XV Finance Commission approvals cover Rs 1.35 crore across 97 items, and 5th State Finance Commission Rs 48.86 lakh across 29. Only 126 activities (23.3%) have an administrative approval on file, and 126 have technical approval, with approvals recorded mainly by Engineer (76) and Gram Panchayat (49).

Spending linked to planned activities totals Rs 1.35 crore across years, spread without one year dominating: 2025-2026 is largest at 33.6% (Rs 45.20 lakh), then 2022-2023 at 25.4% (Rs 34.17 lakh). Overall spending of Rs 1.42 crore is spread across years, led by 2020-2021 at 19.8% (Rs 28.07 lakh) and 2022-2023 at 18.8% (Rs 26.60 lakh). By focus area, Sanitation holds 11.7% of activities but 29.1% of the gap (Rs 2.10 crore), with Rs 26.79 lakh spent of Rs 2.37 crore planned; Women and child development adds Rs 1.04 crore of the gap with Rs 6.77 lakh spent of Rs 1.10 crore planned. Drinking water shows Rs 32.28 lakh spent of Rs 94.36 lakh; social welfare Rs 10.13 lakh of Rs 94.02 lakh; roads Rs 6.86 lakh of Rs 73.21 lakh; health Rs 4.20 lakh of Rs 57.03 lakh; education is closer at Rs 37.16 lakh of Rs 41.34 lakh. Several sectors show zero spend despite plans: Water Conservation (Rs 61.00 lakh), Land improvement (Rs 50.00 lakh), Poverty allevation programme (Rs 13.55 lakh), Non-conventional energy sources (Rs 4.60 lakh), and Agriculture (Rs 100). Theme-level figures mirror this: Theme 6 (Self-sufficient Infrastructure) holds 222 activities with Rs 65.64 lakh spent of Rs 3.31 crore; Theme 5 (Clean and Green) 65 activities with Rs 26.79 lakh of Rs 2.42 crore; Theme 4 (Water Sufficient) 57 activities with Rs 32.28 lakh of Rs 1.55 crore; Theme 3 (Child Friendly) 76 activities with Rs 6.77 lakh of Rs 1.10 crore; Theme 1 shows Rs 100 planned and nothing spent. Unmapped theme applies to 41 activities (Rs 5.59 lakh planned, Rs 3.86 lakh spent).

Work-status records are incomplete. There are 118 works marked ongoing (7th most; median 95.5), none marked completed, and 14 marked abandoned with Rs 20.41 lakh planned, 7 of them from 2020-2021. Among older works, 46 planned in 2022-2023 or earlier remain ongoing; their planned cost is Rs 84.81 lakh and Rs 80.61 lakh (95.1%) has been spent. Photo evidence exists for 90 activities (223 uploads), 7th most in the sample (median 79).

Cashbook records show Rs 4.15 crore received and Rs 4.39 crore paid out; only 32.3% of payments are linked to a planned activity, the 7th lowest of 20 (median 42.2%). Voucher-linked spending of Rs 1.42 crore is entirely in Public Works [d3-01671? No, d1-28824 says voucher-linked spending Rs 1.42 crore across 2 activity types, Public Works 100%]. Meanwhile 54.8% of activities have no cost attached, and 41 activities have no LSDG theme mapped.

In sum, Biswamathpur’s records show the sample’s largest planned outlay but its lowest execution rate against plan, driven mainly by 2023-2024 Public Works entries lacking scheme documentation, with widespread zero-spend sectors, no completed works on file, substantial old ongoing works, low payment-to-plan linkage, and incomplete approval and theme mapping. These patterns point to reconciliation priorities rather than confirmed causes.

What the officer sees instead:

```
Biswamathpur Gram Panchayat
- Biswamathpur Gram Panchayat has 540 planned activities, the 6th fewest of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 296 of them (54.8%) have no cost attached.
- Its planned cost is Rs 8.65 crore, the highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 1.84 crore has been sanctioned for the activities with an approval on file, the 4th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 1.42 crore on planned activities, the 6th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 16.4% of the planned cost, the lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 7.23 crore below plan.
- In 2023-2024: 214 activities (125 with no cost), Rs 5.16 crore planned, Rs 20.69 lakh spent, 4.0% of the plan.
- Of the planned cost, Rs 89.99 lakh is tied grant (10.4%) and Rs 7.75 crore is untied grant (89.6%).
- XV Finance Commission: 97 approvals, Rs 1.35 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 29 approvals, Rs 48.86 lakh sanctioned.
- 126 of the 540 activities (23.3%) have an administrative approval on file, the 6th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 126 activities have a technical approval on file.
- Approvals on file, by who approved: Engineer 76, Gram Panchayat 49, 12 1.
- Sanitation: 63 activities, Rs 2.37 crore planned, Rs 26.79 lakh spent.
- Women and child development: 76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent.
- Drinking water: 47 activities, Rs 94.36 lakh planned, Rs 32.28 lakh spent.
- Social welfare: 33 activities, Rs 94.02 lakh planned, Rs 10.13 lakh spent.
- Roads: 17 activities, Rs 73.21 lakh planned, Rs 6.86 lakh spent.
- Health: 69 activities, Rs 57.03 lakh planned, Rs 4.20 lakh spent.
- Education: 44 activities, Rs 41.34 lakh planned, Rs 37.16 lakh spent.
- Water Conservation: 10 activities and Rs 61.00 lakh planned, with nothing spent.
- Land improvement: 6 activities and Rs 50.00 lakh planned, with nothing spent.
- Poverty allevation programme: 46 activities and Rs 13.55 lakh planned, with nothing spent.
- Non-conventional energy sources: 2 activities and Rs 4.60 lakh planned, with nothing spent.
- Agriculture: 25 activities and Rs 100 planned, with nothing spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 222 activities, Rs 3.31 crore planned, Rs 65.64 lakh spent.
- Theme 5 - Clean and Green Village: 65 activities, Rs 2.42 crore planned, Rs 26.79 lakh spent.
- Theme 4 - Water Sufficient Village: 57 activities, Rs 1.55 crore planned, Rs 32.28 lakh spent.
- Theme 3 - Child Friendly Village: 76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 29 activities and Rs 100 planned, with nothing spent.
- Unmapped theme: 41 activities, Rs 5.59 lakh planned, Rs 3.86 lakh spent.
- 41 activities have no LSDG theme mapped; their planned cost is Rs 5.59 lakh.
- 118 works are marked ongoing, the 7th most of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 14 works are marked abandoned, with Rs 20.41 lakh planned on them. 7 of them were planned in 2020-2021.
- 46 works planned in 2022-2023 or earlier are still marked ongoing. Rs 80.61 lakh of their Rs 84.81 lakh planned cost has been spent (95.1%).
- 90 activities have photo evidence (223 uploads), the 7th most of 20 Gram Panchayats. The middle value is 79.
- Its cashbook shows Rs 4.15 crore received and Rs 4.39 crore paid out.
- 32.3% of the payments are linked to a planned activity, the 7th lowest of 20 Gram Panchayats. The middle value is 42.2%.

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

- used 5 of 8 findings, 442 words, 17 sentences, 26.0 words per sentence, 79 figures, 41% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (42 of 58): A1, A2, J, A3, A5, A6, A7, A4, B, B, B, B, B, B, C, C, C, C, C, C, C, C, C, H2, CT, CT, CT, CT, DS, DS, E1, E2, E3, E5, E4, F1, F2, D, G1, G3, D, I4

Boipariguda block is represented by a single Gram Panchayat with 647 planned activities, of which 248 (38.3%) carry no cost. The planned cost is Rs 6.15 crore (5th highest among 16 blocks) yet only Rs 1.41 crore has been spent—22.8% of plan, the 3rd lowest—leaving Rs 4.75 crore below plan. Sanctioned amount is Rs 1.62 crore.

The shortfall is heavily concentrated in 2023-2024: that year holds 259 activities (69 with no cost), Rs 3.98 crore planned, but only Rs 19.75 lakh spent (5.0%). This year alone accounts for 64.7% of the block’s planned cost and 79.7% of the Rs 4.75 crore gap. By contrast, 2020-2021 to 2022-2023 show spend ratios of 70.9%, 49.7%, and 69.2%, while 2024-2025 and 2025-2026 are at 67.9% and 19.6% respectively.

Sector patterns mirror this: rural housing has Rs 2.13 crore planned and nothing spent; drinking water is Rs 1.65 crore planned against Rs 39.14 lakh spent; sanitation (105 activities) is Rs 64.74 lakh planned and Rs 29.83 lakh spent; and several sectors—including poverty alleviation, agriculture, welfare of weaker sections, technical training, roads, and public distribution—show planned amounts but zero spending. The unmapped theme covers 76 activities with Rs 2.43 crore planned and Rs 9.29 lakh spent; Theme 4 (Water Sufficient Village) is Rs 1.81 crore planned and Rs 48.34 lakh spent, Theme 6 (Self-sufficient Infrastructure) Rs 91.97 lakh planned and Rs 41.03 lakh spent; Theme 1 (Poverty Free) is Rs 4.17 lakh planned with nothing spent, and Theme 3 (Child Friendly) is Rs 9.47 lakh planned with Rs 1.00 lakh spent. Overall spending, general component is Rs 1.62 crore, all in public works (maintenance Rs 75.45 lakh, new/fresh Rs 56.90 lakh).

Work-status records show 115 ongoing works, none completed and none abandoned. Of 64 works planned in 2022-2023 or earlier that remain ongoing, Rs 84.10 lakh of Rs 94.38 lakh planned has been spent (89.1%). Photo evidence exists for 86 activities (303 uploads). Only 115 activities (17.8%) have an administrative approval on file and 115 have technical approval; approvals are mostly by Sarpanch (90) and BDO (25), and absence of a record does not confirm lack of approval. Cashbook records show Rs 2.41 crore received and Rs 1.85 crore paid out, with 75.8% of payments linked to a planned activity. Expected beneficiaries total 3,866, with 1,260 in the unmapped theme (32.6%) and 1,230 in Theme 6 (31.8%). The tied grant portion of planned cost is Rs 92.36 lakh (15.0%) against Rs 5.23 crore untied (85.0%).

In summary, Boipariguda shows high planned commitments—especially in 2023-2024 and rural housing—paired with very low execution, numerous missing costs, stalled older works, and sparse approval records, all within a single GP sample.

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 647 planned activities, the 8th fewest of 16 blocks. The middle value for these 16 is 712.
- 248 of them (38.3%) have no cost attached.
- Boipariguda Gram Panchayat: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.41 crore on planned activities, the 8th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.75 crore below plan.
- Rs 1.62 crore has been sanctioned for the activities with an approval on file, the 8th highest of 16 blocks. The middle value is Rs 1.51 crore.
- In 2023-2024: 259 activities (69 with no cost), Rs 3.98 crore planned, Rs 19.75 lakh spent, 5.0% of the plan.
- In 2020-2021: 28 activities, Rs 45.83 lakh planned, Rs 32.47 lakh spent, 70.9% of the plan.
- In 2021-2022: 45 activities, Rs 54.10 lakh planned, Rs 26.88 lakh spent, 49.7% of the plan.
- In 2022-2023: 44 activities, Rs 35.77 lakh planned, Rs 24.75 lakh spent, 69.2% of the plan.
- In 2024-2025: 176 activities (132 with no cost), Rs 42.92 lakh planned, Rs 29.17 lakh spent, 67.9% of the plan.
- In 2025-2026: 95 activities (47 with no cost), Rs 38.40 lakh planned, Rs 7.53 lakh spent, 19.6% of the plan.
- Rural housing: 6 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 61 activities, Rs 1.65 crore planned, Rs 39.14 lakh spent.
- Sanitation: 105 activities, Rs 64.74 lakh planned, Rs 29.83 lakh spent.
- Poverty allevation programme: 35 activities and Rs 5.97 lakh planned, with nothing spent.
- Agriculture: 24 activities and Rs 3.12 lakh planned, with nothing spent.
- Welfare of the weaker sections: 10 activities and Rs 1.45 lakh planned, with nothing spent.
- Technical training and vocational education: 17 activities and Rs 1.04 lakh planned, with nothing spent.
- Roads: 3 activities and Rs 57,000 planned, with nothing spent.
- Public distribution system: 8 activities and Rs 20,005 planned, with nothing spent.
- 76 activities have no LSDG theme mapped; their planned cost is Rs 2.43 crore.
- Theme 4 - Water Sufficient Village: 76 activities, Rs 1.81 crore planned, Rs 48.34 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 207 activities, Rs 91.97 lakh planned, Rs 41.03 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 41 activities and Rs 4.17 lakh planned, with nothing spent.
- Theme 3 - Child Friendly Village: 97 activities, Rs 9.47 lakh planned, Rs 1.00 lakh spent.
- XV Finance Commission: 75 approvals, Rs 1.04 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 40 approvals, Rs 58.29 lakh sanctioned.
- 115 works are marked ongoing, the 7th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 64 works planned in 2022-2023 or earlier are still marked ongoing. Rs 84.10 lakh of their Rs 94.38 lakh planned cost has been spent (89.1%).
- 86 activities have photo evidence (303 uploads), the 8th most of 16 blocks. The middle value is 83.
- 115 of the 647 activities (17.8%) have an administrative approval on file, the 7th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 115 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 90, BDO 25.
- Its cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out.
- 75.8% of the payments are linked to a planned activity, the 2nd highest of 16 blocks. The middle value is 46.5%.
- Of the planned cost, Rs 92.36 lakh is tied grant (15.0%) and Rs 5.23 crore is untied grant (85.0%).
- Boipariguda block has 1 Gram Panchayat in the data.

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

- used 6 of 8 findings, 490 words, 17 sentences, 28.8 words per sentence, 81 figures, 33% of the handed figures, 1 tries
- place facts used (44 of 62): A1, A3, A4, A5, A6, A7, A2, B, B, B, F1, F2, H2, E1, E2, E3, E5, E4, C, C, C, G1, G3, H3, H4, I1, I2, I3, C, C, C, C, C, C, C, C, C, C, C, C, D, DS, DS, D

Haldikudar Gram Panchayat operates at the lowest end of the 20-GP sample on planning and spending scale: 582 activities (10th fewest; middle 602.5), planned cost of Rs 1.66 crore (lowest; middle Rs 3.10 crore), sanctioned Rs 99.95 lakh (3rd lowest; middle Rs 1.37 crore), and actual spending of Rs 75.12 lakh (2nd lowest; middle Rs 1.28 crore). Overall spending is 45.3% of the planned cost—near the middle value of 42.0%—but leaves a gap of Rs 90.62 lakh below plan. More than half the activities, 356 (61.2%), have no cost attached, and in recent years the share of zero-cost entries is very high: 169 of 184 in 2023-24, 56 of 107 in 2024-25, and 131 of 194 in 2025-26.

Record completeness is weak. Only 94 of 582 activities (16.2%, 8th fewest; middle 96) have an administrative approval on file, and technical approvals match that same count. Fund-component records are missing for 488 activities (83.8%), which together account for Rs 65.78 lakh of the Rs 90.62 lakh shortfall. Theme mapping is missing for 53 activities (Rs 14.68 lakh planned). The sanction profile is spread but led by Theme 6 (Self-sufficient Infrastructure) at Rs 38.88 lakh and Theme 5 (Clean and Green Village) at Rs 24.64 lakh.

Execution shows no completed works, 92 marked ongoing (8th fewest; middle 95.5), and 9 abandoned works carrying Rs 9.50 lakh planned, five of those planned in 2020-2021. A further 57 works planned in 2022-2023 or earlier remain ongoing, with Rs 40.99 lakh spent out of Rs 56.42 lakh planned (72.7%). Photo evidence covers only 53 activities (3rd fewest; middle 79) with 424 uploads.

Spending-to-plan gaps cluster in sanitation (Rs 28.32 lakh below plan, 35.3% ratio) and drinking water (Rs 25.12 lakh below, part of the spread), together accounting for much of the Rs 90.62 lakh gap, while roads show closer alignment. Cashbook records show Rs 1.28 crore received and Rs 1.02 crore paid out, with 73.7% of payments linked to a planned activity (5th highest; middle 42.2%). The GP’s self-reported profile claims 2,500 household toilets and 2,300 tap connections against 1,464 households, plus a population of 3,207 and ST-majority, near-bus-stop classification—none verified here. Several categories—including libraries, health, rural electrification, cultural activities, and water conservation—carry planned costs but zero spending; agriculture, fuel/fodder, non-conventional energy, poverty alleviation, PDS, rural housing, and weaker-sections welfare show neither planned cost nor spending. Funding is 37.1% tied grant (Rs 61.52 lakh) and 62.9% untied grant (Rs 1.04 crore), with XV Finance Commission providing Rs 67.44 lakh across 73 approvals and 5th State Finance Commission Rs 32.51 lakh across 21 approvals; approvals on file are mainly by Sarpanch (65), Gram Panchayat (27), and BDO (2).

In summary, Haldikudar is a low-volume, low-spend GP with extensive missing cost, approval, theme, and fund-component records, a large share of recent zero-cost entries, no completed works, significant older ongoing works, and concentrated under-spending in sanitation and drinking water—requiring reconciliation of records and verification of self-reported service coverage.

### GEO-18 - Is Laxmipur behind on anything?

- used 3 of 6 findings, 307 words, 11 sentences, 27.9 words per sentence, 48 figures, 19% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (30 of 62): A1, A2, A3, A4, A5, A6, A7, F1, F2, G1, G3, E1, E2, E3, E5, E4, B, B, C, C, C, C, C, C, C, C, C, C, H2, H1

Laxmipur is not behind in every measure, but several gaps stand out. Its 808 planned activities rank 7th among 16 blocks, yet 447 (55.3%) carry no cost. Planned cost is Rs 3.36 crore (7th lowest; median Rs 4.48 crore), with Rs 1.88 crore sanctioned and Rs 1.75 crore spent—both 6th highest—so spending reaches 52.1% of plan, the 3rd highest rate, though still Rs 1.61 crore below plan. Only 166 activities have administrative or technical approval on file; the cashbook shows Rs 3.85 crore received and Rs 3.80 crore paid, but just 46.1% of payments link to a planned activity. No works are marked completed; 167 are ongoing (4th most), including 90 planned in 2022-2023 or earlier that have spent 91.0% (Rs 96.18 lakh of Rs 1.06 crore) yet remain open. Photo evidence is relatively high: 158 activities with 312 uploads.

Year-on-year, execution was strong through 2022-2023 (around 77-81%), then fell sharply: 2023-2024 spent only 33.4% (Rs 30.75 lakh of Rs 92.14 lakh), and 2025-2026 only 24.0% (Rs 20.75 lakh of Rs 86.55 lakh). The Rs 1.61 crore total shortfall is spread across themes and sectors—Theme 4 (Water) and Theme 6 (Infrastructure) together account for much of it, with drinking water and sanitation the largest sector gaps, and 2025-2026 and 2023-2024 the biggest year gaps. Many sectors record zero spend despite listed activities: water conservation (Rs 3.51 lakh planned), technical training (Rs 2,000), animal husbandry, agriculture, fisheries, fuel/fodder, public distribution, rural housing, social forestry, and welfare of weaker sections all show nothing spent. Meanwhile 73 activities have no LSDG theme mapped (Rs 5.31 lakh), and 5 approvals show a cost with no approval record.

So Laxmipur’s execution rate is comparatively high, but the large uncosted share, missing approvals, stalled older works near completion, sharp recent-year drops, and several fully unspent sectors are the items to reconcile and review.

What the officer sees instead:

```
This answer is about Laxmipur block. For the Gram Panchayat, ask about "Laxmipur GP".

Laxmipur block
- Laxmipur block has 808 planned activities, the 7th most of 16 blocks. The middle value for these 16 is 712.
- 447 of them (55.3%) have no cost attached.
- Its planned cost is Rs 3.36 crore, the 7th lowest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 1.88 crore has been sanctioned for the activities with an approval on file, the 6th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.75 crore on planned activities, the 6th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 52.1% of the planned cost, the 3rd highest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 1.61 crore below plan.
- 166 of the 808 activities (20.5%) have an administrative approval on file, the 5th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 166 activities have a technical approval on file.
- Its cashbook shows Rs 3.85 crore received and Rs 3.80 crore paid out.
- 46.1% of the payments are linked to a planned activity, the 8th lowest of 16 blocks. The middle value is 46.5%.
- 167 works are marked ongoing, the 4th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 90 works planned in 2022-2023 or earlier are still marked ongoing. Rs 96.18 lakh of their Rs 1.06 crore planned cost has been spent (91.0%).
- 158 activities have photo evidence (312 uploads), the 3rd most of 16 blocks. The middle value is 83.
- In 2023-2024: 195 activities (104 with no cost), Rs 92.14 lakh planned, Rs 30.75 lakh spent, 33.4% of the plan.
- In 2025-2026: 238 activities (150 with no cost), Rs 86.55 lakh planned, Rs 20.75 lakh spent, 24.0% of the plan.
- Water Conservation: 9 activities and Rs 3.51 lakh planned, with nothing spent.
- Technical training and vocational education: 33 activities and Rs 2,000 planned, with nothing spent.
- Animal husbandry: 9 activities and Rs 1,869 planned, with nothing spent.
- Agriculture: 24 activities and Rs 1,000 planned, with nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 7 activities, with no planned cost and nothing spent.
- Public distribution system: 15 activities, with no planned cost and nothing spent.
- Rural housing: 18 activities, with no planned cost and nothing spent.
- Social forestry and farm forestry: 1 activity, with no planned cost and nothing spent.
- Welfare of the weaker sections: 8 activities, with no planned cost and nothing spent.
- 73 activities have no LSDG theme mapped; their planned cost is Rs 5.31 lakh.
- 5 activities have an approval cost recorded with no approval record.

- Within Gram Panchayat Laxmipur, spending measured against plan totals Rs 1.61 crore below plan across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 4 - Water Sufficient Village at 32.0% (Rs 51.55 lakh below plan), then Theme 6 - Self-sufficient Infrastructure in Village at 28.7% (Rs 46.21 lakh below plan). The remaining 5 together account for Rs 63.17 lakh below plan. For size: Theme 4 - Water Sufficient Village holds 9.2% of the 808 activities behind these totals, against 32.0% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Theme 4 - Water Sufficient Village is 48.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Laxmipur, spending measured against plan totals Rs 1.61 crore below plan across 25 focus area values. It is spread across them without one standing out: the largest is Drinking water at 29.9% (Rs 48.04 lakh below plan), then Sanitation at 27.5% (Rs 44.29 lakh below plan). The remaining 23 together account for Rs 68.60 lakh below plan. For size: Drinking water holds 8.0% of the 808 activities behind these totals, against 29.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water is 49.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Laxmipur, spending measured against plan totals Rs 1.61 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 40.9% (Rs 65.79 lakh below plan), then 2023-2024 at 38.2% (Rs 61.40 lakh below plan). The remaining 4 together account for Rs 33.74 lakh below plan. For size: 2025-2026 holds 29.5% of the 808 activities behind these totals, against 40.9% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Laxmipur, spending measured against plan totals Rs 1.61 crore below plan across 23 asset category values. It is spread across them without one standing out: the largest is Drinking water supply structure at 21.7% (Rs 34.96 lakh below plan), then Liquid Waste Management at 14.4% (Rs 23.14 lakh below plan). The remaining 21 together account for Rs 1.03 crore below plan. For size: Drinking water supply structure holds 3.2% of the 808 activities behind these totals, against 21.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water supply structure is 36.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Laxmipur, spending measured against plan totals Rs 1.61 crore below plan across 2 sanctioning authority values. It is concentrated: (not recorded) accounts for 90.1% of it (Rs 1.45 crore below plan). The one remaining, Sarpanch, accounts for Rs 15.98 lakh below plan. 642 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 1.45 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Laxmipur, spending measured against sanction totals Rs 15.98 lakh below sanction across 25 focus area values. It is concentrated: Drinking water accounts for 62.1% of it (Rs 9.93 lakh below sanction). The remaining 24 together account for Rs 6.06 lakh below sanction. For size: Drinking water holds 8.0% of the 808 activities behind these totals, against 62.1% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water is 82.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-19 - Mendarajpur - show me what the analysis found.

- used 7 of 8 findings, 396 words, 13 sentences, 30.5 words per sentence, 57 figures, 39% of the handed figures, 1 tries
- place facts used (27 of 61): A1, A3, A2, F1, A4, A5, A6, A7, G1, B, B, B, D, C, C, C, C, C, C, C, E1, E2, E3, E5, E4, G3, H2

Mendarajpur Gram Panchayat records 623 planned activities—near the sample median of 602.5—with a planned cost of Rs 3.19 crore, also near the middle. However, 421 activities (67.6%) carry no cost, and only 139 (22.3%) have an administrative approval on file; 484 rows lack any sanctioning authority record altogether. Sanctioned approvals cover Rs 1.72 crore, yet spending on planned activities stands at Rs 1.32 crore—41.2% of plan and Rs 1.88 crore below it—while the cashbook shows Rs 3.06 crore received against Rs 3.44 crore paid out. The gap is not uniform: measured against plan, Code 101 carries 84.0% of the shortfall (Rs 1.58 crore), and records with no sanction authority listed—counted as “(not recorded)”—account for 78.5% (Rs 1.47 crore). By fiscal year, 2025-2026 and 2023-2024 together hold much of the under-execution at 39.7% and 33.1% of the gap respectively; those same recent years show execution rates of just 15.0% and 17.1%, despite 212 activities each, many with no cost attached.

Sectorally, tied grants (Rs 59.89 lakh) concentrate in drinking water (50.5%) and sanitation (48.2%), while untied grants (Rs 2.60 crore) lean heavily on Theme 6 infrastructure (39.9%) and Theme 4 water (22.5%). Actual spending, however, diverges: water conservation (Rs 40.75 lakh planned), agriculture (Rs 10.00 lakh), and land improvement (Rs 10.00 lakh) record zero expenditure; women and child development spends only Rs 6.01 lakh against Rs 36.86 lakh planned; and poverty alleviation spends just Rs 24,756 against Rs 9.29 lakh planned. Sanitation and drinking water also fall well below sanction—Rs 9.04 lakh and Rs 8.88 lakh respectively—though they remain among the better-funded lines.

Work-status records reinforce concern: 131 works are marked ongoing (5th highest in the sample), none are marked completed, and 8 are abandoned with Rs 5.34 lakh planned—seven of those planned back in 2020-2021. Among older works, 66 activities planned in 2022-2023 or earlier remain ongoing, with Rs 88.40 lakh spent against Rs 1.07 crore planned (83.0%), suggesting prolonged incompletion rather than fresh delay. Photo evidence exists for 107 activities (248 uploads), but linkage to planned spending remains weak—only 38.3% of payments connect to a planned activity. Thirty-seven activities also lack any mapped theme, accounting for Rs 11.11 lakh planned.

In sum, Mendarajpur shows substantial planning volume near sample norms, but record completeness, approval documentation, execution rates—especially in recent years and in water, agriculture, and social sectors—and work-completion tracking all warrant direct reconciliation at review.

### GEO-20 - Anything notable about Sharagada?

- used 5 of 8 findings, 398 words, 16 sentences, 24.9 words per sentence, 61 figures, 42% of the handed figures, 1 tries
- place facts used (27 of 61): A1, A2, A3, A4, A5, A6, A7, CT, B, C, C, C, C, CT, F1, F2, H1, E1, E2, E3, E5, E4, G1, G3, H2, I1, I2

Sharagada Gram Panchayat stands out in the 20-unit sample with 920 planned activities—the highest count, well above the middle value of 602.5—yet 722 of them (78.5%) carry no cost attached. Its planned cost of Rs 6.51 crore ranks 4th (middle value Rs 3.10 crore), sanctions reach Rs 2.74 crore (highest in the sample; middle Rs 1.37 crore), and actual spending is Rs 1.88 crore (also the highest; middle Rs 1.28 crore). Despite that, spending equals only 28.9% of the plan—the 7th lowest in the sample, below the 42.0% middle value—leaving a Rs 4.63 crore gap.

The gap is not evenly spread. Theme 6 (Self-sufficient Infrastructure) accounts for Rs 3.36 crore of the Rs 4.63 crore shortfall—72.6%—while holding 26.4% of activities. By fiscal year, 2020-2021 alone contributes 54.9% of the total gap (Rs 2.54 crore), despite representing just 3.2% of activities that year. Across work types, untied-grant maintenance dominates planning at Rs 4.25 crore (85.0% of Rs 5.00 crore untied) but spending there is limited. Education and agriculture show Rs 15.02 lakh and Rs 3.00 lakh planned respectively, with nothing spent; poverty alleviation lists 460 activities and Rs 2.02 lakh planned, also with nothing spent.

Execution records are sparse: only 93 activities (10.1%, 7th fewest; middle 96) have administrative approval on file, and the same number have technical approval; the record absence does not confirm non-approval. No works are marked completed, 85 are ongoing (5th fewest; middle 95.5), and 19 are abandoned carrying Rs 1.19 crore planned, including 6 planned in 2025-2026. Among older works, 36 activities planned in 2022-2023 or earlier remain ongoing, with Rs 87.38 lakh of Rs 91.43 lakh planned already spent (95.6%). Photo evidence exists for 80 activities across 195 uploads—near the sample middle of 79—with Theme 6 and Theme 5 contributing the bulk.

Financial reconciliation needs attention: the cashbook records Rs 5.53 crore received against Rs 6.34 crore paid out, and only 29.7% of payments are linked to a planned activity (6th lowest; middle 42.2%). Thirty-four activities have no LSDG theme mapped, totaling Rs 1.10 lakh. The GP reports a population of 11,767 and 2,486 households, self-reported and unchecked. Overall, Sharagada combines the sample’s largest planning volume with high sanctioned and spent totals, yet shows widespread missing costs, low approval documentation, no completed works, substantial abandoned and long-running ongoing works, and weak payment-to-plan linkage—patterns that merit targeted record reconciliation rather than conclusions about cause.

### GEO-22 - What has been found in Attabira block?

- used 7 of 8 findings, 437 words, 14 sentences, 31.2 words per sentence, 82 figures, 47% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (27 of 63): A1, A2, A3, A4, A5, A6, A7, B, B, B, C, C, C, C, C, C, J, F1, F2, H2, E1, E2, E3, E5, E4, G1, G3

Attabira block records 777 planned activities—8th among 16 blocks, near the median of 712 —but 563 (72.5%) have no cost attached, leaving a planned cost of only Rs 2.46 crore (4th lowest; median Rs 4.48 crore). Sanctioned approvals cover just Rs 1.25 crore (6th lowest; median Rs 1.51 crore), and actual spending is Rs 1.19 crore (5th lowest; median Rs 1.40 crore). That spending equals 48.3% of plan—5th highest, above the 36.6% median—while remaining Rs 1.27 crore below plan. By year, 2023-2024 shows 212 activities (150 with no cost) with Rs 64.67 lakh planned and Rs 17.46 lakh spent (27.0%), and 2024-2025 shows 233 activities (204 with no cost) with Rs 31.95 lakh planned and Rs 19.18 lakh spent (58.7%); the earlier 2021-2022 was closer to plan at 97.9%. Drinking water, sanitation, and community-system maintenance carry the largest sectoral plans—Rs 73.05 lakh, Rs 41.75 lakh, and Rs 19.39 lakh respectively—while agriculture, family welfare, and rural housing show no spending despite planned costs. The block’s single Gram Panchayat in the sample, Hirlipali, mirrors these figures: 777 activities, Rs 2.46 crore planned, Rs 1.19 crore spent, 48.3%. Record completeness is weak: 688 activities (88.5%) have no scheme recorded; 89 have administrative approval (11.5%, 4th fewest) and 89 have technical approval; 62 activities lack an LSDG theme mapping (Rs 34.45 lakh planned). Work status shows 89 ongoing (5th fewest; median 104), none completed, and 29 abandoned with Rs 40.19 lakh planned—16 of those abandoned in 2022-2023. Of 52 older works (2022-2023 or earlier) still marked ongoing, Rs 63.37 lakh of Rs 70.00 lakh planned has been spent (90.5%). Photo evidence covers only 76 activities (166 uploads), 6th fewest. Financial linkage is relatively high—74.3% of cashbook payments (Rs 1.60 crore paid out against Rs 1.58 crore received) are tied to planned activities, 3rd highest —yet spending is Rs 1.27 crore below plan, with 91.8% of that gap linked to the “not recorded” sanctioning authority (688 rows, Rs 1.17 crore below plan) versus BDO (Rs 10.48 lakh below plan). The gap is spread across years, led by 2023-2024 at Rs 47.21 lakh below plan and 2022-2023 at Rs 26.51 lakh below plan, and across focus areas led by drinking water at Rs 35.94 lakh below plan and sanitation at Rs 23.84 lakh below plan. Abandoned-work exposure is concentrated: Attabira holds 100% of agriculture abandoned activities in the sample and 91.2% of markets-and-fairs abandoned planned money (Rs 10.30 lakh of Rs 11.30 lakh). Overall, Attabira combines high activity volume with extensive missing-cost records, weak approval documentation, substantial older unfinished works, and a large plan-to-spend gap driven mainly by unrecorded scheme and sanction entries.

What the officer sees instead:

```
Attabira block
- Attabira block has 777 planned activities, the 8th most of 16 blocks. The middle value for these 16 is 712.
- 563 of them (72.5%) have no cost attached.
- Its planned cost is Rs 2.46 crore, the 4th lowest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 1.25 crore has been sanctioned for the activities with an approval on file, the 6th lowest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.19 crore on planned activities, the 5th lowest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 48.3% of the planned cost, the 5th highest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 1.27 crore below plan.
- In 2023-2024: 212 activities (150 with no cost), Rs 64.67 lakh planned, Rs 17.46 lakh spent, 27.0% of the plan.
- In 2024-2025: 233 activities (204 with no cost), Rs 31.95 lakh planned, Rs 18.74 lakh spent, 58.7% of the plan.
- In 2021-2022: 14 activities, Rs 25.75 lakh planned, Rs 25.20 lakh spent, 97.9% of the plan.
- Drinking water: 83 activities, Rs 73.05 lakh planned, Rs 37.11 lakh spent.
- Sanitation: 143 activities, Rs 41.75 lakh planned, Rs 17.91 lakh spent.
- Maintenance of community system: 96 activities, Rs 19.39 lakh planned, Rs 9.98 lakh spent.
- Agriculture: 16 activities and Rs 2.50 lakh planned, with nothing spent.
- Family welfare: 1 activity and Rs 2.00 lakh planned, with nothing spent.
- Rural housing: 11 activities and Rs 1.00 lakh planned, with nothing spent.
- Hirlipali Gram Panchayat: 777 activities, Rs 2.46 crore planned, Rs 1.19 crore spent, 48.3% of the plan.
- 89 of the 777 activities (11.5%) have an administrative approval on file, the 4th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 89 activities have a technical approval on file.
- 62 activities have no LSDG theme mapped; their planned cost is Rs 34.45 lakh.
- 89 works are marked ongoing, the 5th fewest of 16 blocks. The middle value is 104.
- No works are marked completed.
- 29 works are marked abandoned, with Rs 40.19 lakh planned on them. 16 of them were planned in 2022-2023.
- 52 works planned in 2022-2023 or earlier are still marked ongoing. Rs 63.37 lakh of their Rs 70.00 lakh planned cost has been spent (90.5%).
- 76 activities have photo evidence (166 uploads), the 6th fewest of 16 blocks. The middle value is 83.
- Its cashbook shows Rs 1.58 crore received and Rs 1.60 crore paid out.
- 74.3% of the payments are linked to a planned activity, the 3rd highest of 16 blocks. The middle value is 46.5%.

- Within block Attabira, spending linked to a planned activity totals Rs 1.06 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2023-2024 at 24.9% (Rs 26.50 lakh), then 2022-2023 at 24.2% (Rs 25.73 lakh). The remaining 4 together account for Rs 54.18 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Attabira, spending measured against plan totals Rs 1.27 crore below plan across 2 sanctioning authority values. It is concentrated: (not recorded) accounts for 91.8% of it (Rs 1.17 crore below plan). The one remaining, BDO, accounts for Rs 10.48 lakh below plan. 688 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 1.17 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Attabira, spending measured against plan totals Rs 1.27 crore below plan across 25 focus area values. It is spread across them without one standing out: the largest is Drinking water at 28.2% (Rs 35.94 lakh below plan), then Sanitation at 18.7% (Rs 23.84 lakh below plan). The remaining 23 together account for Rs 67.59 lakh below plan. For size: Drinking water holds 10.7% of the 777 activities behind these totals, against 28.2% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water is 50.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Attabira, activities abandoned totals 29 activities across 6 fiscal years. It is concentrated: 2022-2023 accounts for 55.2% of it (16 activities). The remaining 5 together account for 13 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Attabira, activities planned totals 777 activities across 4 scheme values. It is concentrated: (not recorded) accounts for 88.5% of it (688 activities). The remaining 3 together account for 89 activities. 688 rows carry no scheme on file; they are counted here as (not recorded) and account for 688 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Attabira, spending measured against plan totals Rs 1.27 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2023-2024 at 37.1% (Rs 47.21 lakh below plan), then 2022-2023 at 20.8% (Rs 26.51 lakh below plan). The remaining 4 together account for Rs 53.65 lakh below plan. For size: 2023-2024 holds 27.3% of the 777 activities behind these totals, against 37.1% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Agriculture, activities abandoned totals 1 activities across 16 blocks. It is concentrated: Attabira accounts for 100.0% of it (1 activities). The remaining 15 together account for 0 activities. For size: Attabira holds 5.0% of the 321 activities behind these totals, against 100.0% of activities abandoned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Markets and fairs, planned money on abandoned works totals Rs 11.30 lakh across 7 blocks. It is concentrated: Attabira accounts for 91.2% of it (Rs 10.30 lakh). The remaining 6 together account for Rs 1.00 lakh. For size: Attabira holds 22.2% of the 36 activities behind these totals, against 91.2% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-24 - Is Lahunipara block an exception to anything?

- used 7 of 7 findings, 329 words, 14 sentences, 23.5 words per sentence, 41 figures, 25% of the handed figures, 2 tries
- place facts used (27 of 59): A1, A2, A3, A4, A5, A6, A7, E1, E2, E3, E4, F1, F2, G1, G3, J, I4, C, C, C, C, C, C, C, C, C, H2

Lahunipara block stands out as a consistent outlier across the 20-Gram-Panchayat sample patterns. In nearly all blocks, specific work-type and output-code categories dominate untied-grant planning and spending, but Lahunipara repeatedly shows a different pattern. It also diverges in spending-to-plan ratios: where most blocks show the same codes and work types at the lowest spending levels, Lahunipara’s lowest ratios align with different codes and categories.

Within the block’s own records, 582 activities are planned—the 6th fewest of 16 blocks, with a median of 712—yet 356 (61.2%) carry no cost. Planned cost is Rs 1.66 crore (lowest of 16; median Rs 4.48 crore) and sanctioned approvals total Rs 99.95 lakh (3rd lowest; median Rs 1.51 crore). Spending is Rs 75.12 lakh (2nd lowest; median Rs 1.40 crore), which is 45.3% of plan—above the 36.6% median—while remaining Rs 90.62 lakh below plan. No works are marked completed, 92 are ongoing (6th fewest; median 104), and 9 are abandoned with Rs 9.50 lakh planned, five of those dating to 2020-2021. Only 53 activities have photo evidence (3rd fewest; median 83). Approval coverage is limited: 94 activities have administrative approval on file (6th fewest; median 104) and 94 have technical approval. Cashbook records show Rs 1.28 crore received and Rs 1.02 crore paid out, with 73.7% of payments linked to a planned activity (4th highest; median 46.5%). The block’s single Gram Panchayat, Haldikudar, holds all 582 activities. Sectorally, sanitation, drinking water, and roads account for notable planned and spent figures, but libraries, health, rural electrification, cultural activities, and water conservation show planned costs with zero spending, and 241 poverty-alleviation activities carry no planned cost and nothing spent. Theme mapping also shows 53 activities with no LSDG theme mapped, at Rs 14.68 lakh planned.

Given these departures from dominant block-level patterns—coupled with high shares of zero-cost plans, zero completed works, and uneven sector execution—Lahunipara warrants reconciliation of its planning classifications, approval files, and work-status records rather than being treated as conforming to the sample norm.

### GEO-26 - How do the GPs in Sheragada block look?

- used 4 of 8 findings, 427 words, 16 sentences, 26.7 words per sentence, 91 figures, 42% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (35 of 60): A1, A2, A3, A4, A5, A6, A7, J, B, B, B, B, E1, E2, E3, E5, E4, F1, F2, D, H1, H2, CT, CT, C, C, C, C, C, G1, G3, D, DS, DS, DS

Sheragada block records 920 planned activities, the 4th highest among 16 blocks (median 712), but 722 (78.5%) carry no cost. Planned cost is Rs 6.51 crore (4th highest; median Rs 4.48 crore) with Rs 2.74 crore sanctioned and Rs 1.88 crore spent—only 28.9% of plan, 7th lowest (median 36.6%)—leaving Rs 4.63 crore below plan. The single GP, Sharagada, holds all 920 activities, Rs 6.51 crore planned and Rs 1.88 crore spent at 28.9%.

Spending is back-loaded in recent years yet uneven: 2020-2021 had Rs 2.90 crore planned but only Rs 35.79 lakh spent (12.3%); 2023-2024 had Rs 58.06 lakh planned with Rs 44.41 lakh spent (76.5%). Most activities cluster in 2023-2024 (433, 47.1%) and 2024-2025 (276, 30.0%), many without costs—387 and 246 respectively—while earlier years show far fewer records.

Work status is weak: 85 ongoing (4th fewest; median 104), none marked completed, and 19 abandoned with Rs 1.19 crore planned—including 6 planned in 2025-2026. Of older works, 36 planned in 2022-2023 or earlier remain ongoing despite Rs 87.38 lakh of Rs 91.43 lakh (95.6%) already spent. Only 80 activities have photo evidence (195 uploads), 8th fewest (median 83).

Approvals are sparse: 93 activities (10.1%) have administrative approval on file (median 104) and 93 have technical approval; Gram Panchayat holds 84 approvals (90.3% of 93), Sarpanch 9. Five activities show approval costs without approval records, and 34 have no LSDG theme mapped (Rs 1.10 lakh).

By theme, Theme 8 (Village with Good Governance) dominates with 461 activities but only Rs 2.12 lakh planned and nothing spent; Theme 6 (Self-sufficient Infrastructure) has 243 activities, Rs 4.18 crore planned, Rs 82.17 lakh spent. Education (15 activities, Rs 15.02 lakh) and agriculture (22 activities, Rs 3.00 lakh) show zero spending; poverty alleviation lists 460 activities with Rs 2.02 lakh planned and nothing spent. Sanitation (54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent) and drinking water (52 activities, Rs 87.11 lakh planned, Rs 39.12 lakh spent) absorb notable shares.

Financial reconciliation is weak: cashbook shows Rs 5.53 crore received but Rs 6.34 crore paid out, and only 29.7% of payments link to a planned activity (5th lowest; median 46.5%). Grant mix is Rs 1.50 crore tied (23.1%) and Rs 5.00 crore untied (76.9%), with XV Finance Commission providing Rs 2.15 crore across 71 approvals.

Overall, Sheragada shows high activity volume with very low cost attachment, large unspent balances, old works still open near full expenditure, missing approvals and theme mappings, and poor linkage between cashbook outflows and planned activities—all warranting record reconciliation and status verification rather than assuming implementation failure.

What the officer sees instead:

```
Sheragada block
- Sheragada block has 920 planned activities, the 4th most of 16 blocks. The middle value for these 16 is 712.
- 722 of them (78.5%) have no cost attached.
- Its planned cost is Rs 6.51 crore, the 4th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.74 crore has been sanctioned for the activities with an approval on file, the 4th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.88 crore on planned activities, the 4th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 28.9% of the planned cost, the 7th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.63 crore below plan.
- Sharagada Gram Panchayat: 920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent, 28.9% of the plan.
- In 2020-2021: 29 activities, Rs 2.90 crore planned, Rs 35.79 lakh spent, 12.3% of the plan.
- In 2023-2024: 433 activities (387 with no cost), Rs 58.06 lakh planned, Rs 44.41 lakh spent, 76.5% of the plan.
- In 2024-2025: 276 activities (246 with no cost), Rs 48.26 lakh planned, Rs 34.94 lakh spent, 72.4% of the plan.
- In 2025-2026: 123 activities (89 with no cost), Rs 76.25 lakh planned, Rs 21.42 lakh spent, 28.1% of the plan.
- 85 works are marked ongoing, the 4th fewest of 16 blocks. The middle value is 104.
- No works are marked completed.
- 19 works are marked abandoned, with Rs 1.19 crore planned on them. 6 of them were planned in 2025-2026.
- 36 works planned in 2022-2023 or earlier are still marked ongoing. Rs 87.38 lakh of their Rs 91.43 lakh planned cost has been spent (95.6%).
- 80 activities have photo evidence (195 uploads), the 8th fewest of 16 blocks. The middle value is 83.
- 93 of the 920 activities (10.1%) have an administrative approval on file, the 5th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 93 activities have a technical approval on file.
- Approvals on file, by who approved: Gram Panchayat 84, Sarpanch 9.
- 5 activities have an approval cost recorded with no approval record.
- 34 activities have no LSDG theme mapped; their planned cost is Rs 1.10 lakh.
- Theme 8 - Village with Good Governance: 461 activities and Rs 2.12 lakh planned, with nothing spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 243 activities, Rs 4.18 crore planned, Rs 82.17 lakh spent.
- Education: 15 activities and Rs 15.02 lakh planned, with nothing spent.
- Agriculture: 22 activities and Rs 3.00 lakh planned, with nothing spent.
- Poverty allevation programme: 460 activities and Rs 2.02 lakh planned, with nothing spent.
- Sanitation: 54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent.
- Drinking water: 52 activities, Rs 87.11 lakh planned, Rs 39.12 lakh spent.
- Its cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.
- 29.7% of the payments are linked to a planned activity, the 5th lowest of 16 blocks. The middle value is 46.5%.
- Of the planned cost, Rs 1.50 crore is tied grant (23.1%) and Rs 5.00 crore is untied grant (76.9%).
- XV Finance Commission: 71 approvals, Rs 2.15 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 21 approvals, Rs 54.94 lakh sanctioned.
- Own Funds: 1 approval, Rs 4.34 lakh sanctioned.

- Within block Sheragada, activities planned totals 920 activities across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 8 - Village with Good Governance at 50.1% (461 activities), then Theme 6 - Self-sufficient Infrastructure in Village at 26.4% (243 activities). The remaining 5 together account for 216 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Sheragada, activities ongoing totals 85 activities across 3 sanctioning authority values. It is concentrated: Gram Panchayat accounts for 98.8% of it (84 activities). The remaining 2 together account for 1 activities. 827 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for 0 activities. For size: Gram Panchayat holds 90.3% of the 93 activities behind these totals, against 98.8% of activities ongoing -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within sanctioning authority Gram Panchayat, planned cost totals Rs 2.97 crore across 4 blocks. It is concentrated: Sheragada accounts for 68.9% of it (Rs 2.05 crore). The remaining 3 together account for Rs 92.36 lakh. For size: Sheragada holds 49.4% of the 170 activities behind these totals, against 68.9% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Sheragada, activities planned totals 920 activities across 6 fiscal years. It is spread across them without one standing out: the largest is 2023-2024 at 47.1% (433 activities), then 2024-2025 at 30.0% (276 activities). The remaining 4 together account for 211 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Sheragada, spending, general component totals Rs 2.84 crore across 3 sanctioning authority values. It is concentrated: Gram Panchayat accounts for 72.0% of it (Rs 2.05 crore). The remaining 2 together account for Rs 79.66 lakh. 827 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 10.57 lakh. For size: Gram Panchayat holds 90.3% of the 93 activities behind these totals, against 72.0% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Sheragada, planned cost totals Rs 6.51 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2020-2021 at 44.5% (Rs 2.90 crore), then 2021-2022 at 14.9% (Rs 97.02 lakh). The remaining 4 together account for Rs 2.64 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, GPDP plans totals 41 plans across 4 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 31.7% (13 plans), then Biswamathpur at 24.4% (10 plans). The remaining 2 together account for 18 plans. For size: Sharagada holds 33.8% of the 2,723 activities behind these totals, against 31.7% of GPDP plans -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Sheragada, spending totals Rs 1.88 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2023-2024 at 23.6% (Rs 44.41 lakh), then 2020-2021 at 19.0% (Rs 35.79 lakh). The remaining 4 together account for Rs 1.08 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-29 - How is Khordha district doing overall?

- used 8 of 8 findings, 600 words, 20 sentences, 30.0 words per sentence, 118 figures, 37% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (40 of 63): A1, A2, A3, A4, A5, A6, A7, B, B, B, B, B, B, C, C, C, C, C, C, C, C, C, C, F1, F2, H1, H2, D, E1, E2, E3, E5, E4, G1, G3, D, DS, DS, J, I4

Khordha district records 1,316 planned activities, the 4th highest among 9 districts, with a median district value of 1,129. Of these, 546 (41.5%) have no cost attached, and planned cost is Rs 5.95 crore, matching the district median and ranking 5th of 9. Sanctioned amounts for approved activities reach Rs 4.06 crore, 3rd highest (median Rs 2.33 crore), while actual spending on planned activities is Rs 3.33 crore, also 3rd highest (median Rs 2.17 crore). At 55.9%, spending-to-plan is the highest among the 9 districts, against a median of 35.9%, yet it remains Rs 2.63 crore below plan.

Year-wise, volumes rose sharply after 2022-2023: 2023-2024 had 556 activities (214 with no cost), Rs 1.22 crore planned and Rs 60.25 lakh spent (49.6%); 2024-2025 had 245 activities (153 with no cost), Rs 80.76 lakh planned and Rs 55.50 lakh spent (68.7%); and 2025-2026 had 303 activities (179 with no cost), Rs 89.81 lakh planned and Rs 31.48 lakh spent (35.1%). Earlier years show 54, 76, and 82 activities respectively, with spending ratios of 80.2%, 41.9%, and 62.8%.

Across the 3 Gram Panchayats in the sample—Andhrua (493 activities, 37.5%), Barimunda, and Itipur—the Rs 5.95 crore plan, Rs 4.06 crore sanctioned, Rs 3.33 crore spent, and Rs 2.63 crore shortfall are spread without one GP dominating, though Andhrua holds the largest shares. By fiscal year, the Rs 2.63 crore gap is spread, with 2023-2024 at Rs 61.33 lakh and 2025-2026 at Rs 58.33 lakh. By sector, sanitation carries the largest gap at Rs 70.08 lakh (26.7% of the total gap) with 327 activities, followed by drinking water at Rs 35.86 lakh; roads and maintenance also show planned-spend differences. Several sectors record zero spending despite plans: water conservation (13 activities, Rs 11.46 lakh), poverty alleviation (53 activities, Rs 9.00 lakh), animal husbandry, rural electrification, libraries, technical training, and others.

On approvals and documentation, 355 activities (27.0%) have an administrative approval on file—3rd highest of 9 districts (median 181)—while 354 have technical approval; however, 48 activities record an approval cost without an approval record, and 77 activities have no LSDG theme mapped (Rs 59.20 lakh planned). Approval authorities listed are Sarpanch (307), Engineer (47), and SARAPNCH (1). Work-status records show 353 ongoing works (3rd highest, median 181), only 1 completed out of 17 sample-wide, and 21 abandoned with Rs 36.38 lakh planned, 10 of them from 2022-2023; 145 works planned in 2022-2023 or earlier remain ongoing, with Rs 1.85 crore of Rs 2.15 crore planned already spent (86.0%). Photo evidence is relatively strong: 293 activities with 4,154 uploads, 2nd highest (median 166).

Financial reconciliation needs attention: the cashbook records Rs 13.97 crore received and Rs 14.41 crore paid out. Only 23.1% of payments are linked to a planned activity—the lowest of 9 districts (median 47.0%)—with Rs 3.26 crore linked across years, concentrated in 2025-2026 (Rs 1.01 crore) and 2024-2025 (Rs 87.79 lakh). Funding is 35.9% tied grant (Rs 2.13 crore) and 64.1% untied grant (Rs 3.82 crore), with XV Finance Commission providing 270 approvals (Rs 2.86 crore sanctioned) and 5th State Finance Commission 85 approvals (Rs 1.20 crore). The sample covers Bhubaneswar block with 1,316 activities, Rs 5.95 crore planned, Rs 3.33 crore spent, at 55.9%.

Overall pattern: Khordha has high planning volume and the strongest spending-to-plan ratio in the sample, but a substantial Rs 2.63 crore remains unspent, approvals and theme-mapping are incomplete for hundreds of records, payments are poorly linked to plans, and work-completion tracking is weak, with many older works still marked ongoing and significant sectoral spending gaps. Reconciliation of approval records, theme mapping, cashbook-payment linkage, and work-status updates should be prioritized.

What the officer sees instead:

```
Khordha district
- Khordha district has 1,316 planned activities, the 4th most of 9 districts. The middle value for these 9 is 1,129.
- 546 of them (41.5%) have no cost attached.
- Its planned cost is Rs 5.95 crore, the 5th highest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 4.06 crore has been sanctioned for the activities with an approval on file, the 3rd highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 3.33 crore on planned activities, the 3rd highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 55.9% of the planned cost, the highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.63 crore below plan.
- In 2023-2024: 556 activities (214 with no cost), Rs 1.22 crore planned, Rs 60.25 lakh spent, 49.6% of the plan.
- In 2024-2025: 245 activities (153 with no cost), Rs 80.76 lakh planned, Rs 55.50 lakh spent, 68.7% of the plan.
- In 2025-2026: 303 activities (179 with no cost), Rs 89.81 lakh planned, Rs 31.48 lakh spent, 35.1% of the plan.
- In 2020-2021: 54 activities, Rs 90.97 lakh planned, Rs 72.97 lakh spent, 80.2% of the plan.
- In 2021-2022: 76 activities, Rs 98.88 lakh planned, Rs 41.39 lakh spent, 41.9% of the plan.
- In 2022-2023: 82 activities, Rs 1.13 crore planned, Rs 71.07 lakh spent, 62.8% of the plan.
- Sanitation: 327 activities, Rs 1.27 crore planned, Rs 56.77 lakh spent.
- Drinking water: 100 activities, Rs 1.12 crore planned, Rs 76.04 lakh spent.
- Roads: 81 activities, Rs 1.09 crore planned, Rs 85.43 lakh spent.
- Maintenance of community system: 204 activities, Rs 47.18 lakh planned, Rs 22.72 lakh spent.
- Water Conservation: 13 activities and Rs 11.46 lakh planned, with nothing spent.
- Poverty allevation programme: 53 activities and Rs 9.00 lakh planned, with nothing spent.
- Animal husbandry: 1 activity and Rs 1.64 lakh planned, with nothing spent.
- Rural electrification: 17 activities and Rs 12,000 planned, with nothing spent.
- Libraries: 3 activities and Rs 10,500 planned, with nothing spent.
- Technical training and vocational education: 21 activities and Rs 1,000 planned, with nothing spent.
- 355 of the 1,316 activities (27.0%) have an administrative approval on file, the 3rd most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 354 activities have a technical approval on file.
- 48 activities have an approval cost recorded with no approval record.
- 77 activities have no LSDG theme mapped; their planned cost is Rs 59.20 lakh.
- Approvals on file, by who approved: Sarpanch 307, Engineer 47, SARAPNCH 1.
- 353 works are marked ongoing, the 3rd most of 9 districts. The middle value is 181.
- 1 work is marked completed, out of 17 in the whole sample.
- 21 works are marked abandoned, with Rs 36.38 lakh planned on them. 10 of them were planned in 2022-2023.
- 145 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.85 crore of their Rs 2.15 crore planned cost has been spent (86.0%).
- 293 activities have photo evidence (4,154 uploads), the 2nd most of 9 districts. The middle value is 166.
- Its cashbook shows Rs 13.97 crore received and Rs 14.41 crore paid out.
- 23.1% of the payments are linked to a planned activity, the lowest of 9 districts. The middle value is 47.0%.
- Of the planned cost, Rs 2.13 crore is tied grant (35.9%) and Rs 3.82 crore is untied grant (64.1%).
- XV Finance Commission: 270 approvals, Rs 2.86 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 85 approvals, Rs 1.20 crore sanctioned.
- Bhubaneswar block: 1,316 activities, Rs 5.95 crore planned, Rs 3.33 crore spent, 55.9% of the plan.
- Khordha district has 1 block and 3 Gram Panchayats in the data.

- Within district Khordha, spending measured against plan totals Rs 2.63 crore below plan across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 38.9% (Rs 1.02 crore below plan), then Itipur at 34.7% (Rs 90.99 lakh below plan). The one remaining, Barimunda, accounts for Rs 69.45 lakh below plan. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 38.9% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending totals Rs 3.33 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 44.7% (Rs 1.49 crore), then Barimunda at 32.3% (Rs 1.08 crore). The one remaining, Itipur, accounts for Rs 76.58 lakh. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 44.7% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, planned cost totals Rs 5.95 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 42.1% (Rs 2.51 crore), then Barimunda at 29.7% (Rs 1.77 crore). The one remaining, Itipur, accounts for Rs 1.68 crore. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 42.1% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending measured against plan totals Rs 2.63 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2023-2024 at 23.4% (Rs 61.33 lakh below plan), then 2025-2026 at 22.2% (Rs 58.33 lakh below plan). The remaining 4 together account for Rs 1.43 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending measured against plan totals Rs 2.63 crore below plan across 26 focus area values. It is spread across them without one standing out: the largest is Sanitation at 26.7% (Rs 70.08 lakh below plan), then Drinking water at 13.7% (Rs 35.86 lakh below plan). The remaining 24 together account for Rs 1.57 crore below plan. For size: Sanitation holds 24.8% of the 1,316 activities behind these totals, against 26.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sanitation is 44.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, sanctioned amount totals Rs 4.06 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 43.2% (Rs 1.76 crore), then Barimunda at 29.1% (Rs 1.18 crore). The one remaining, Itipur, accounts for Rs 1.13 crore. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 43.2% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, activities planned totals 1,316 activities across 3 Gram Panchayats. It is spread evenly across them -- no single Gram Panchayat accounts for it. The largest, Andhrua, holds 37.5% (493 activities), against an even share of 33.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending linked to a planned activity totals Rs 3.26 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 30.8% (Rs 1.01 crore), then 2024-2025 at 26.9% (Rs 87.79 lakh). The remaining 4 together account for Rs 1.38 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-30 - What has the analysis found in Koraput?

- used 8 of 8 findings, 551 words, 26 sentences, 21.2 words per sentence, 95 figures, 74% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (33 of 63): A1, A2, A3, A4, A5, A6, A7, J, J, C, F1, F2, H1, H2, E1, E2, E3, E5, E4, G1, G3, DS, DS, D, CT, CT, CT, CT, C, C, C, C, C

Koraput is a high-volume, low-execution district in the sample. It records 1,455 planned activities, the 3rd most of 9 districts, with 47.8% (695) carrying no cost. Planned cost is Rs 9.51 crore (3rd highest; median Rs 5.95 crore), sanctioned amount for activities with approval on file is Rs 3.50 crore, and spending is Rs 3.16 crore (4th highest; median Rs 2.17 crore). Overall spending is 33.2% of planned cost, 4th lowest of 9 (median 35.9%), leaving spending Rs 6.36 crore below plan.

The gap is not evenly spread. By block, Boipariguda holds 647 activities with Rs 6.15 crore planned but only Rs 1.41 crore spent (22.8%), while Laxmipur has 808 activities, Rs 3.36 crore planned and Rs 1.75 crore spent (52.1%). The district-level shortfall of Rs 6.36 crore is 74.7% in Boipariguda (Rs 4.75 crore) versus Rs 1.61 crore in Laxmipur. By year, 2023-2024 dominates both plan and gap: Rs 4.90 crore planned (51.5% of the district total) and Rs 4.40 crore of the total Rs 6.36 crore below-plan (69.2%). By sector, Rural housing shows Rs 2.13 crore planned and nothing spent, accounting for 95.7% of the Rs 2.23 crore below-plan seen across districts in that focus area. Drinking water is Rs 1.74 crore below plan (27.4% of the district gap). Together these two sectors make up much of the Rs 6.36 crore shortfall, with the remaining 23 focus areas combining to Rs 2.48 crore below plan. Untied grant planned totals Rs 7.74 crore, with 67.6% (Rs 5.23 crore) in Boipariguda. Spending versus sanction is Rs 37.43 lakh below sanction, split roughly 57.3% Boipariguda (Rs 21.44 lakh) and 42.7% Laxmipur (Rs 15.98 lakh).

Record completeness is weak. Only 19.3% of activities (281) have an administrative approval on file; technical approvals match that count (281). Five activities show an approval cost with no approval record. 149 activities have no LSDG theme mapped, with Rs 2.48 crore planned. Among the 695 activities with no cost, 64.3% (447) are in Laxmipur and 35.7% (248) in Boipariguda. Work-status tracking shows 282 works marked ongoing (4th most of 9), zero completed, zero abandoned. Of the older backlog, 154 works planned in 2022-2023 or earlier remain ongoing, with Rs 1.80 crore of their Rs 2.00 crore planned cost spent (90.1%). Photo evidence exists for 244 activities (615 uploads). Cashbook figures show Rs 6.26 crore received and Rs 5.66 crore paid out, with 55.8% of payments linked to a planned activity (2nd highest of 9; median 47.0%). Financial sources include XV Finance Commission (184 approvals, Rs 2.24 crore sanctioned) and 5th State Finance Commission (97 approvals, Rs 1.26 crore sanctioned); approvals on file are mostly by Sarpanch (256) versus BDO (25). Thematic spending shows large planned amounts with low outlays in Water Sufficient Village (Rs 2.80 crore planned, Rs 96.17 lakh spent), Self-sufficient Infrastructure (531 activities, Rs 1.88 crore planned, Rs 90.58 lakh spent), and Child Friendly Village (191 activities, Rs 26.34 lakh planned, Rs 5.53 lakh spent); Theme 1 shows Rs 4.20 lakh planned with nothing spent. Several categories—Rural housing, Agriculture, Welfare of weaker sections, Technical training, Public distribution, Animal husbandry—record planned amounts but zero spending.

In short, Koraput’s records show substantial planning and sanction volumes, but execution measured against plan is weak—especially in 2023-2024 and in Boipariguda—while approvals, theme mapping, and work-completion tracking remain largely incomplete.

What the officer sees instead:

```
Koraput district
- Koraput district has 1,455 planned activities, the 3rd most of 9 districts. The middle value for these 9 is 1,129.
- 695 of them (47.8%) have no cost attached.
- Its planned cost is Rs 9.51 crore, the 3rd highest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 3.50 crore has been sanctioned for the activities with an approval on file, the 4th highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 3.16 crore on planned activities, the 4th highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 33.2% of the planned cost, the 4th lowest of 9 districts. The middle value is 35.9%.
- Spending is Rs 6.36 crore below plan.
- Boipariguda block: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan.
- Laxmipur block: 808 activities, Rs 3.36 crore planned, Rs 1.75 crore spent, 52.1% of the plan.
- Rural housing: 24 activities and Rs 2.13 crore planned, with nothing spent.
- 281 of the 1,455 activities (19.3%) have an administrative approval on file, the 4th most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 281 activities have a technical approval on file.
- 5 activities have an approval cost recorded with no approval record.
- 149 activities have no LSDG theme mapped; their planned cost is Rs 2.48 crore.
- 282 works are marked ongoing, the 4th most of 9 districts. The middle value is 181.
- No works are marked completed.
- No works are marked abandoned.
- 154 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.80 crore of their Rs 2.00 crore planned cost has been spent (90.1%).
- 244 activities have photo evidence (615 uploads), the 4th most of 9 districts. The middle value is 166.
- Its cashbook shows Rs 6.26 crore received and Rs 5.66 crore paid out.
- 55.8% of the payments are linked to a planned activity, the 2nd highest of 9 districts. The middle value is 47.0%.
- XV Finance Commission: 184 approvals, Rs 2.24 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 97 approvals, Rs 1.26 crore sanctioned.
- Approvals on file, by who approved: Sarpanch 256, BDO 25.
- Theme 4 - Water Sufficient Village: 150 activities, Rs 2.80 crore planned, Rs 96.17 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 531 activities, Rs 1.88 crore planned, Rs 90.58 lakh spent.
- Theme 3 - Child Friendly Village: 191 activities, Rs 26.34 lakh planned, Rs 5.53 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 98 activities and Rs 4.20 lakh planned, with nothing spent.
- Agriculture: 48 activities and Rs 3.13 lakh planned, with nothing spent.
- Welfare of the weaker sections: 18 activities and Rs 1.45 lakh planned, with nothing spent.
- Technical training and vocational education: 50 activities and Rs 1.06 lakh planned, with nothing spent.
- Public distribution system: 23 activities and Rs 20,005 planned, with nothing spent.
- Animal husbandry: 11 activities and Rs 1,869 planned, with nothing spent.

- Within district Koraput, spending measured against plan totals Rs 6.36 crore below plan across 25 focus area values. It is spread across them without one standing out: the largest is Rural housing at 33.5% (Rs 2.13 crore below plan), then Drinking water at 27.4% (Rs 1.74 crore below plan). The remaining 23 together account for Rs 2.48 crore below plan. For size: Rural housing holds 1.6% of the 1,455 activities behind these totals, against 33.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rural housing is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Koraput, spending measured against plan totals Rs 6.36 crore below plan across 2 blocks. It is concentrated: Boipariguda accounts for 74.7% of it (Rs 4.75 crore below plan). The one remaining, Laxmipur, accounts for Rs 1.61 crore below plan. For size: Boipariguda holds 44.5% of the 1,455 activities behind these totals, against 74.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 22.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Koraput, spending measured against plan totals Rs 6.36 crore below plan across 6 fiscal years. It is concentrated: 2023-2024 accounts for 69.2% of it (Rs 4.40 crore below plan). The remaining 5 together account for Rs 1.96 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 9 districts. It is concentrated: Koraput accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 8 together account for Rs 9.50 lakh below plan. For size: Koraput holds 7.9% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Koraput is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Koraput, planned cost totals Rs 9.51 crore across 6 fiscal years. It is concentrated: 2023-2024 accounts for 51.5% of it (Rs 4.90 crore). The remaining 5 together account for Rs 4.61 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Koraput, untied grant planned totals Rs 7.74 crore across 2 blocks. It is concentrated: Boipariguda accounts for 67.6% of it (Rs 5.23 crore). The one remaining, Laxmipur, accounts for Rs 2.51 crore. For size: Boipariguda holds 44.5% of the 1,455 activities behind these totals, against 67.6% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Koraput, spending measured against sanction totals Rs 37.43 lakh below sanction across 2 blocks. It is spread across them without one standing out: the largest is Boipariguda at 57.3% (Rs 21.44 lakh below sanction), then Laxmipur at 42.7% (Rs 15.98 lakh below sanction). For size: Boipariguda holds 44.5% of the 1,455 activities behind these totals, against 57.3% of spending measured against sanction -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Koraput, activities planned without a cost totals 695 activities across 2 blocks. It is spread across them without one standing out: the largest is Laxmipur at 64.3% (447 activities), then Boipariguda at 35.7% (248 activities). For size: Laxmipur holds 55.5% of the 1,455 activities behind these totals, against 64.3% of activities planned without a cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-32 - Sundergarh district - what should I look at?

- used 6 of 8 findings, 363 words, 13 sentences, 27.9 words per sentence, 73 figures, 48% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (28 of 64): A1, A2, A3, A4, A6, A7, E1, E2, E3, E5, F1, F2, E4, G1, G3, D, J, J, B, B, B, C, C, C, C, C, C, C

Sundargarh records 1,129 planned activities, the middle value among nine districts, but 623 (55.2%) carry no cost. Planned cost is Rs 3.88 crore (third lowest), sanctioned amount is Rs 2.07 crore, and spending is Rs 1.69 crore — 43.5% of plan, with a shortfall of Rs 2.19 crore. No works are marked completed; 160 are ongoing, 17 are abandoned (Rs 29.26 lakh planned, seven from 2021-2022), and 95 older works remain ongoing despite Rs 94.33 lakh of Rs 1.18 crore already spent (80.3%). Only 162 activities (14.3%) have an administrative approval on file and 162 have technical approval; sanctioning-authority records are missing for 967 activities, which account for Rs 1.81 crore (82.8%) of the Rs 37.66 lakh below-sanction gap. Photo evidence exists for 103 activities (603 uploads).

Cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid, with 66.5% of payments linked to a planned activity. Of planned cost, Rs 1.29 crore is tied grant (33.3%) and Rs 2.59 crore untied (66.7%); within untied grant, Theme 6 holds Rs 1.37 crore (52.9%) though only 20.9% of activities, while Roads hold 22.3% (Rs 57.84 lakh) and Drinking water 13.8% (Rs 35.67 lakh). Voucher-linked spending of Rs 1.69 crore is led by Roads (Rs 39.90 lakh, 23.6%) and Drinking water (Rs 39.63 lakh, 23.5%). The plan-spend gap is widest in Drinking water (Rs 64.45 lakh below plan, 29.4% of total gap; 38.1% ratio) and Sanitation (Rs 55.17 lakh, 25.2%; 67.2% ratio). By block, Balisankara has 547 activities with Rs 93.75 lakh spent (42.2%) and Lahunipara 582 with Rs 75.12 lakh (45.3%). Recent years show rising uncosted activities: 2023-2024 had 363 activities (222 with no cost), 2024-2025 had 245 (148 with no cost), and 2025-2026 had 357 (253 with no cost), with spending ratios near 50.9%, 32.1%, and 35.9% respectively. Multiple sectors — rural housing, agriculture, libraries, rural electrification, markets and fairs, cultural activities, and poverty alleviation — show activities planned but zero spent.

Check at review: reconcile the 623 uncosted activities, close the Rs 1.81 crore gap tied to missing sanction records, verify why 95 pre-2023 works remain ongoing, and confirm spending in drinking water, sanitation, and roads where large planned amounts remain unspent.

What the officer sees instead:

```
Sundargarh district
- Sundargarh district has 1,129 planned activities, the 5th most of 9 districts. The middle value for these 9 is 1,129.
- 623 of them (55.2%) have no cost attached.
- Its planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 2.07 crore has been sanctioned for the activities with an approval on file, the 3rd lowest of 9 districts. The middle value is Rs 2.33 crore.
- Spending is 43.5% of the planned cost, the 3rd highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.19 crore below plan.
- 160 works are marked ongoing, the 4th fewest of 9 districts. The middle value is 181.
- No works are marked completed.
- 17 works are marked abandoned, with Rs 29.26 lakh planned on them. 7 of them were planned in 2021-2022.
- 95 works planned in 2022-2023 or earlier are still marked ongoing. Rs 94.33 lakh of their Rs 1.18 crore planned cost has been spent (80.3%).
- 162 of the 1,129 activities (14.3%) have an administrative approval on file, the 3rd fewest of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 162 activities have a technical approval on file.
- 103 activities have photo evidence (603 uploads), the 3rd fewest of 9 districts. The middle value is 166.
- Its cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid out.
- 66.5% of the payments are linked to a planned activity, the highest of 9 districts. The middle value is 47.0%.
- Of the planned cost, Rs 1.29 crore is tied grant (33.3%) and Rs 2.59 crore is untied grant (66.7%).
- Balisankara block: 547 activities, Rs 2.22 crore planned, Rs 93.75 lakh spent, 42.2% of the plan.
- Lahunipara block: 582 activities, Rs 1.66 crore planned, Rs 75.12 lakh spent, 45.3% of the plan.
- In 2023-2024: 363 activities (222 with no cost), Rs 55.73 lakh planned, Rs 28.39 lakh spent, 50.9% of the plan.
- In 2024-2025: 245 activities (148 with no cost), Rs 87.63 lakh planned, Rs 28.13 lakh spent, 32.1% of the plan.
- In 2025-2026: 357 activities (253 with no cost), Rs 50.17 lakh planned, Rs 18.01 lakh spent, 35.9% of the plan.
- Rural housing: 15 activities and Rs 8.00 lakh planned, with nothing spent.
- Agriculture: 32 activities and Rs 3.00 lakh planned, with nothing spent.
- Libraries: 2 activities and Rs 3.00 lakh planned, with nothing spent.
- Rural electrification: 9 activities and Rs 2.00 lakh planned, with nothing spent.
- Markets and fairs: 1 activity and Rs 2.00 lakh planned, with nothing spent.
- Cultural activities: 1 activity and Rs 91,844 planned, with nothing spent.
- Poverty allevation programme: 371 activities and Rs 2,400 planned, with nothing spent.

- Within district Sundargarh, untied grant planned totals Rs 2.59 crore across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 52.9% of it (Rs 1.37 crore). The remaining 6 together account for Rs 1.22 crore. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 20.9% of the 1,129 activities behind these totals, against 52.9% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, untied grant planned totals Rs 2.59 crore across 27 focus area values. It is spread across them without one standing out: the largest is Roads at 22.3% (Rs 57.84 lakh), then Drinking water at 13.8% (Rs 35.67 lakh). The remaining 25 together account for Rs 1.65 crore. For size: Roads holds 2.1% of the 1,129 activities behind these totals, against 22.3% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, spending measured against plan totals Rs 2.19 crore below plan across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Karuabahal at 58.6% (Rs 1.28 crore below plan), then Haldikudar at 41.4% (Rs 90.62 lakh below plan). For size: Karuabahal holds 48.4% of the 1,129 activities behind these totals, against 58.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Karuabahal is 42.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, spending measured against plan totals Rs 2.19 crore below plan across 27 focus area values. It is spread across them without one standing out: the largest is Drinking water at 29.4% (Rs 64.45 lakh below plan), then Sanitation at 25.2% (Rs 55.17 lakh below plan). The remaining 25 together account for Rs 99.40 lakh below plan. For size: Drinking water holds 7.8% of the 1,129 activities behind these totals, against 29.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water is 38.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, spending measured against plan totals Rs 2.19 crore below plan across 4 sanctioning authority values. It is concentrated: (not recorded) accounts for 82.8% of it (Rs 1.81 crore below plan). The remaining 3 together account for Rs 37.66 lakh below plan. 967 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 1.81 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, spending measured against sanction totals Rs 37.66 lakh below sanction across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Haldikudar at 65.9% (Rs 24.83 lakh below sanction), then Karuabahal at 34.1% (Rs 12.82 lakh below sanction). For size: Haldikudar holds 51.6% of the 1,129 activities behind these totals, against 65.9% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Haldikudar is 75.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, voucher-linked spending totals Rs 1.69 crore across 27 focus area values. It is spread across them without one standing out: the largest is Roads at 23.6% (Rs 39.90 lakh), then Drinking water at 23.5% (Rs 39.63 lakh). The remaining 25 together account for Rs 89.33 lakh. For size: Roads holds 2.1% of the 1,129 activities behind these totals, against 23.6% of voucher-linked spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Sundargarh, spending measured against sanction totals Rs 37.66 lakh below sanction across 27 focus area values. It is spread across them without one standing out: the largest is Sanitation at 32.6% (Rs 12.29 lakh below sanction), then Drinking water at 23.3% (Rs 8.79 lakh below sanction). The remaining 25 together account for Rs 16.58 lakh below sanction. For size: Sanitation holds 18.3% of the 1,129 activities behind these totals, against 32.6% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sanitation is 67.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### L01 - What should I know about Kandhamal?

- used 6 of 8 findings, 394 words, 18 sentences, 21.9 words per sentence, 80 figures, 47% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (29 of 62): A1, A2, A3, A4, A5, A6, A7, B, B, B, E1, E2, E3, E5, E4, F1, F2, G1, G3, D, C, C, C, C, C, C, I4, J, H2

Kandhamal stands out for exceptionally low plan volume and execution. It records 573 planned activities—2nd fewest of 9 districts, median 1,129—with 241 (42.1%) carrying no cost. Planned cost is Rs 3.48 crore (2nd lowest; median Rs 5.95 crore), sanctioned amount Rs 1.14 crore (lowest; median Rs 2.33 crore), and actual spending Rs 58.17 lakh (lowest; median Rs 2.17 crore), just 16.7% of plan (lowest; median 35.9%) and Rs 2.90 crore below plan. Year-wise, spending remains weak: 2020-2021 25.3%, 2021-2022 33.5%, 2022-2023 32.7%, 2023-2024 11.3% (241 activities, 167 with no cost), 2024-2025 21.3%, and 2025-2026 4.8% through. The 2023-2024 spike in costless activities—167 of 241—drives much of the missing-cost problem.

Execution and record-keeping gaps are pronounced. Only 3 works are marked completed out of 17 sample-wide; 132 are ongoing (2nd fewest; median 181) and 17 abandoned with Rs 24.81 lakh planned, 16 of those planned in 2022-2023. Among older works, 42 planned in 2022-2023 or earlier remain ongoing, with Rs 24.82 lakh spent of Rs 38.51 lakh planned (64.4%). Photo evidence is the weakest in the sample: 75 activities with 239 uploads, versus median 166. Administrative approvals exist for only 136 of 573 activities (23.7%; 2nd fewest; median 181), though missing records do not confirm absence of approval. Scheme and fund-component records are largely blank: 437 activities have no scheme recorded and 437 have no fund component recorded. Cashbook entries show Rs 1.69 crore received and Rs 1.24 crore paid out, with only 47.0% of payments linked to a planned activity (median 47.0%).

Theme concentration is visible but spending is thin. Untied grant of Rs 2.80 crore (80.3% of plan) is heavily in Theme 6—Self-sufficient Infrastructure in Village—at Rs 1.90 crore (67.9%), holding 37.5% of activities. Drinking water dominates tied grant (Rs 39.48 lakh of Rs 68.50 lakh, 57.6%) and overall planned cost (Rs 89.50 lakh, 25.7%). Roads show Rs 33.50 lakh planned with nothing spent; administrative/technical support shows Rs 2.88 lakh planned with nothing spent; poverty alleviation, agriculture, animal husbandry, fisheries, and several other categories show activities but no planned cost or spending.

The district’s single block and Gram Panchayat in this data—Khajuripada—mirror the district totals: 573 activities, Rs 3.48 crore planned, Rs 58.17 lakh spent, 16.7% execution. Overall, Kandhamal requires reconciliation of missing approvals, cost records, scheme mapping (34 unmapped, Rs 5.70 lakh), and long-stalled works before further spending can be tracked reliably.

What the officer sees instead:

```
Kandhamal district
- Kandhamal district has 573 planned activities, the 2nd fewest of 9 districts. The middle value for these 9 is 1,129.
- 241 of them (42.1%) have no cost attached.
- Its planned cost is Rs 3.48 crore, the 2nd lowest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 1.14 crore has been sanctioned for the activities with an approval on file, the lowest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 58.17 lakh on planned activities, the lowest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 16.7% of the planned cost, the lowest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.90 crore below plan.
- In 2020-2021: 25 activities, Rs 29.29 lakh planned, Rs 7.41 lakh spent, 25.3% of the plan.
- In 2025-2026: 106 activities (42 with no cost), Rs 1.06 crore planned, Rs 5.10 lakh spent, 4.8% of the plan.
- In 2023-2024: 241 activities (167 with no cost), Rs 87.75 lakh planned, Rs 9.95 lakh spent, 11.3% of the plan.
- 132 works are marked ongoing, the 2nd fewest of 9 districts. The middle value is 181.
- 3 works are marked completed, out of 17 in the whole sample.
- 17 works are marked abandoned, with Rs 24.81 lakh planned on them. 16 of them were planned in 2022-2023.
- 42 works planned in 2022-2023 or earlier are still marked ongoing. Rs 24.82 lakh of their Rs 38.51 lakh planned cost has been spent (64.4%).
- 75 activities have photo evidence (239 uploads), the fewest of 9 districts. The middle value is 166.
- 136 of the 573 activities (23.7%) have an administrative approval on file, the 2nd fewest of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 136 activities have a technical approval on file.
- Its cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out.
- 47.0% of the payments are linked to a planned activity, the 5th highest of 9 districts. The middle value is 47.0%.
- Of the planned cost, Rs 68.50 lakh is tied grant (19.7%) and Rs 2.80 crore is untied grant (80.3%).
- Roads: 4 activities and Rs 33.50 lakh planned, with nothing spent.
- Administrative & Technical Support: 5 activities and Rs 2.88 lakh planned, with nothing spent.
- Poverty allevation programme: 25 activities and Rs 1,500 planned, with nothing spent.
- Agriculture: 13 activities, with no planned cost and nothing spent.
- Animal husbandry: 2 activities, with no planned cost and nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- Kandhamal district has 1 block and 1 Gram Panchayat in the data.
- Khajuripada block: 573 activities, Rs 3.48 crore planned, Rs 58.17 lakh spent, 16.7% of the plan.
- 34 activities have no LSDG theme mapped; their planned cost is Rs 5.70 lakh.

- Within district Kandhamal, untied grant planned totals Rs 2.80 crore across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 67.9% of it (Rs 1.90 crore). The remaining 6 together account for Rs 89.87 lakh. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 37.5% of the 573 activities behind these totals, against 67.9% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, activities planned totals 573 activities across 3 scheme values. It is concentrated: (not recorded) accounts for 76.3% of it (437 activities). The remaining 2 together account for 136 activities. 437 rows carry no scheme on file; they are counted here as (not recorded) and account for 437 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, spending linked to a planned activity totals Rs 51.44 lakh across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 30.1% (Rs 15.49 lakh), then 2024-2025 at 25.9% (Rs 13.34 lakh). The remaining 4 together account for Rs 22.61 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, planned cost totals Rs 3.48 crore across 25 focus area values. It is spread across them without one standing out: the largest is Drinking water at 25.7% (Rs 89.50 lakh), then Maintenance of community system at 19.8% (Rs 68.83 lakh). The remaining 23 together account for Rs 1.90 crore. For size: Drinking water holds 14.0% of the 573 activities behind these totals, against 25.7% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, activities planned totals 573 activities across 4 fund component values. It is concentrated: (not recorded) accounts for 76.3% of it (437 activities). The remaining 3 together account for 136 activities. 437 rows carry no fund component on file; they are counted here as (not recorded) and account for 437 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, tied grant planned totals Rs 68.50 lakh across 25 focus area values. It is spread across them without one standing out: the largest is Drinking water at 57.6% (Rs 39.48 lakh), then Sanitation at 42.4% (Rs 29.01 lakh). The remaining 23 together account for Rs 0. For size: Drinking water holds 14.0% of the 573 activities behind these totals, against 57.6% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, activities ongoing totals 132 activities across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 4 - Water Sufficient Village at 40.2% (53 activities), then Theme 5 - Clean and Green Village  at 28.0% (37 activities). The remaining 5 together account for 42 activities. For size: Theme 4 - Water Sufficient Village holds 18.2% of the 573 activities behind these totals, against 40.2% of activities ongoing -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Kandhamal, costless activities totals 241 activities across 6 fiscal years. It is concentrated: 2023-2024 accounts for 69.3% of it (167 activities). The remaining 5 together account for 74 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 311 words, 13 sentences, 23.9 words per sentence, 45 figures, 80% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Expenditure is spread across all 16 blocks but concentrates in a few. In 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh, with Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh), while Rangeilunda holds 8.7% of 1,418 vouchers. In 2021-2022, that spending totals Rs 4.16 crore, with Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh), against Barpali’s 4.3% of 1,318 vouchers. The Gram Panchayat Report Card records Rs 25.35 crore, led by Bhubaneswar at 13.1% (Rs 3.33 crore) and Rangeilunda at 10.8% (Rs 2.73 crore), with Bhubaneswar holding 10.4% of 12,704 activities. Monthly Money Flows show Rs 24.00 crore, Bhubaneswar 13.6% (Rs 3.26 crore) and Rangeilunda 10.7% (Rs 2.57 crore), though Bhubaneswar accounts for 25.0% of 8,529 vouchers. Meanwhile, spending measured against plan is Rs 51.96 crore below plan, with Rangeilunda at 17.5% (Rs 9.11 crore below) and Kalimela at 11.3% (Rs 5.90 crore below), Rangeilunda holding 9.2% of activities.

In most blocks, spending linked to a planned activity is increasing over calendar quarter, except Barpali, Bheden, Rangeilunda, and four others. For 14 of 16 blocks, WORK ONGOING dominates voucher-linked spending; Boipariguda and Laxmipur show no clear pattern. Bheden leads on several measures except where Barpali leads on spending linked to a planned activity, sanction records, and sanctioned amount. Bhubaneswar and Rangeilunda lead on several measures together, with Rangeilunda and Tangi Choudwar leading on payment_amount_mean, and no clear pattern for receipt_amount_mean or sanction records. Bhubaneswar records the highest cashbook money paid out across four of six fiscal years, with different patterns in 2024-2025 and 2025-2026. Spending measured against plan is spread evenly across fund components in 15/16 blocks, uneven only in Khallikote, and spread evenly across work types in 14/16 blocks, uneven in Khallikote and Laxmipur. Rangeilunda, Barpali, and Bhubaneswar consistently carry the largest shares and warrant reconciliation checks.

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

### L03 - What is unusual about water supply works?

- used 11 of 11 findings, 257 words, 9 sentences, 28.6 words per sentence, 35 figures, 59% of the handed figures, 1 tries

Water supply works—specifically the Drinking water supply structure category—show consistent underspending and record gaps across the 20-GP sample. Spending is Rs 66.60 lakh below sanction and Rs 2.26 crore below plan; within Theme 4 - Water Sufficient Village, this category alone accounts for Rs 66.60 lakh (47.8%) of a total Rs 1.39 crore shortfall against sanctions. The gap is spread across Gram Panchayats, with Andhrua (21.2%, Rs 14.10 lakh) and Itipur (9.6%, Rs 6.39 lakh) leading the sanction deficit, and Laxmipur (15.5%, Rs 34.96 lakh) and Bandhpali (10.9%, Rs 24.70 lakh) leading the plan deficit. At district level, Drinking water and Sanitation are the lowest-spending focus area against sanction in 7 of 9 districts, except Ganjam and Rayagada. Meanwhile voucher-linked spending in this category reaches Rs 2.42 crore, led by Sharagada (12.9%, Rs 31.18 lakh) and Kalimela (8.6%, Rs 20.83 lakh).

Record completeness is weak: 104 rows lack a sanctioning authority on file, all counted as (not recorded). These missing-authority records hold the entire Rs 3.77 lakh in planned money on abandoned drinking-water works—Chikilli (57.2%, Rs 2.15 lakh) and Govindapur (42.8%, Rs 1.61 lakh)—and 69.8% (Rs 1.58 crore) of the plan-spending gap. The SC-labelled spending component is minimal at Rs 1.79 lakh and is entirely in Kalyansinghpur (100%). Planning priorities largely align elsewhere—19 of 20 GPs rank Drinking water and Sanitation first in tied grant planning, with Bheden as the exception, and untied grants mostly fall under Theme 6 except in Boipariguda and Kalimela —but the execution and documentation of water-supply assets lag markedly behind those plans.

### L04 - what should I know about Cuttack?

- used 6 of 8 findings, 399 words, 17 sentences, 23.5 words per sentence, 59 figures, 46% of the handed figures, 2 tries
- place facts used (32 of 63): A1, A3, A2, A5, A6, A7, F1, F2, H1, H2, G1, G3, E1, E2, E3, E5, E4, C, C, C, C, CT, C, C, C, C, C, C, B, J, J, D

Cuttack district records 1,104 planned activities, 4th lowest among the nine districts, with Rs 5.35 crore in planned cost. Of these, 465 activities (42.1%) carry no cost. Spending stands at Rs 2.17 crore, leaving Rs 3.18 crore below plan and a spending-to-plan ratio of 40.5%. The gap is spread across both Gram Panchayats in the sample, with Govindapur accounting for Rs 2.07 crore of the shortfall and Dadhapatna Rs 1.10 crore; Govindapur’s spending rate is 30.9% of plan.

Document completeness needs attention: only 181 activities (16.4%) show an administrative approval on file, and the same number show technical approval; absence of a record is not proof of non-approval. Three activities have an approval cost without an approval record, and 38 activities lack an LSDG theme mapping, carrying Rs 7.02 lakh in planned cost. The cashbook shows Rs 8.58 crore received against Rs 9.11 crore paid out, yet only 23.8% of payments link to a planned activity—the second lowest share among the districts.

Work status is heavily skewed: 181 works are marked ongoing and none completed; 125 are marked abandoned with Rs 47.92 lakh planned, 95 of them originating in 2023-2024. Among older works, 90 planned in 2022-2023 or earlier remain ongoing despite Rs 1.24 crore of Rs 1.34 crore planned cost already spent (92.1%). Photo evidence covers 166 activities with 394 uploads.

Sectorally, sanitation (343 activities), maintenance of community systems (162), and drinking water (103) dominate activity counts, while roads hold the largest untied grant plan at Rs 1.53 crore. Theme 6 (Self-sufficient Infrastructure in Village) concentrates 481 activities and Rs 3.11 crore in planned untied grant—84.3% of that grant pool. By contrast, several sectors—including water conservation, libraries, agriculture, social forestry, animal husbandry, and technical training—record activities with zero spending.

Yearly patterns show 2023-2024 as an outlier with 551 activities (275 with no cost) but only Rs 33.19 lakh spent against Rs 1.30 crore planned (25.5%). The two blocks diverge: Tangi Choudwar reports Rs 3.00 crore planned with 30.9% realized, while Baranga reports Rs 2.34 crore planned with 52.9% realized. The two Gram Panchayats—Govindapur and Dadhapatna—together account for all 1,104 activities, with Govindipur holding 48.8% of activities but 56.2% of planned cost and 57.1% of spending, while Dadhapatna holds 51.2% of activities with 43.8% of planned cost and 42.9% of spending. Overall, tie grants make up Rs 1.65 crore (30.9%) and untied Rs 3.69 crore (69.1%) of the plan.

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 206 words, 7 sentences, 29.4 words per sentence, 29 figures, 66% of the handed figures, 1 tries

Sanction records are spread across districts for overall flows—Bargarh holds 17.7% (362) and Ganjam 17.5% (356) of 2,040 sanctions across nine districts, with the rest sharing 1,322 —and for Sarpanch-authorized amounts totaling Rs 16.77 crore, where Khordha is 21.7% (Rs 3.64 crore) and Koraput 19.0% (Rs 3.19 crore). By contrast, BDO-authorized sanctions totaling Rs 5.36 crore are concentrated: Bargarh accounts for 68.8% (Rs 3.69 crore) across four districts.

Over fiscal years, sanctioned amounts are decreasing in 5 of 9 districts, with Kandhamal increasing and Khordha, Ganjam, and one other showing no clear pattern; the same pattern holds for average sanctioned amount per Gram Panchayat-year, falling in 5 of 9 districts, rising in Kandhamal, and unclear in Khordha, Ganjam, and one other.

By output type, Code 101 carries the highest sanctioned amount in 7 of 9 districts, excepting Khordha and Ganjam. In 8 of 9 districts, Code 101 and Code 105 lead together; Malkangiri differs, with Code 101 and Code 104 leading. For type of work, New/Fresh is highest in 7 of 9 districts, again with different patterns in Khordha and Ganjam. The repeated divergence in Khordha and Ganjam, alongside Kandhamal’s opposing trend, suggests these districts warrant closer reconciliation of sanction records and classification practices at review.

### L06 - What should I know about Kalimela?

- used 7 of 8 findings, 675 words, 28 sentences, 24.1 words per sentence, 136 figures, 52% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (53 of 61): A1, A2, A3, A5, A6, A7, B, B, B, B, H2, F1, F2, D, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, E1, E2, E3, E5, E4, D, DS, DS, DS, G1, G3, J, I4

Kalimela block carries 852 planned activities, the 5th highest of 16 blocks, yet 392 (46.0%) have no cost attached. Planned cost is Rs 7.65 crore (2nd highest; middle Rs 4.48 crore), but spending is Rs 1.76 crore (5th highest; middle Rs 1.40 crore) — only 23.0% of plan, the 4th lowest of 16 blocks (middle 36.6%), leaving Rs 5.90 crore below plan. Execution collapsed in recent years: 2023-2024 had 335 activities (196 with no cost), Rs 2.62 crore planned but Rs 28.94 lakh spent (11.1%); 2024-2025 had 268 activities (72 with no cost), Rs 3.00 crore planned but Rs 31.60 lakh spent (10.5%); 2025-2026 had 169 activities (124 with no cost), Rs 58.60 lakh planned but Rs 11.20 lakh spent (19.1%). By contrast, 2020-2021 spent 93.6%.

Record completeness is weak: 684 activities carry no fund component recorded (80.3%); 684 rows carry no scheme recorded, accounting for Rs 5.57 crore (72.7% of planned cost); 49 activities have no LSDG theme mapped, with Rs 34.90 lakh planned. Only 168 activities have administrative approval on file (19.7%) and 168 have technical approval; approvals come mainly from BDO (91) and Sarpanch (72).

Sectorally, drinking water dominates: Rs 3.74 crore planned and Rs 60.98 lakh spent across 166 activities; it holds 48.8% of planned cost but 19.5% of activities. Land improvement (Rs 73.95 lakh planned) and poverty alleviation programme (Rs 37.09 lakh planned) show zero spending. Sanitation is Rs 52.89 lakh planned, Rs 33.62 lakh spent. Roads: Rs 52.19 lakh planned, Rs 19.72 lakh spent. Maintenance of community system: Rs 62.03 lakh planned, Rs 11.54 lakh spent. Education: Rs 29.23 lakh planned, Rs 13.21 lakh spent. Water conservation: Rs 25.15 lakh planned, Rs 4.21 lakh spent. Administrative and technical support: Rs 19.40 lakh planned, Rs 12.23 lakh spent. Several sectors — agriculture, animal husbandry, fuel and fodder, khadi, non-conventional energy, rural housing, welfare of weaker sections, public distribution system, social welfare — have activities but no planned cost and nothing spent. GP office infrastructure is near full execution (Rs 8.84 lakh planned, Rs 8.64 lakh spent). Technical training and vocational education spent its full Rs 15,000.

By theme, Theme 4 (Water Sufficient Village) holds Rs 3.99 crore planned, Rs 65.19 lakh spent; Theme 6 (Self-sufficient Infrastructure) Rs 2.27 crore planned, Rs 51.51 lakh spent; Theme 5 (Clean and Green) Rs 52.89 lakh planned, Rs 33.62 lakh spent; Theme 8 (Good Governance) Rs 45.93 lakh planned, Rs 8.64 lakh spent; Theme 3 (Child Friendly) Rs 5.46 lakh planned, Rs 98,869 spent; Theme 1 (Poverty Free) Rs 15,000 planned and spent.

Of 852 activities, 154 works are marked ongoing (5th most; middle 104), only 13 completed (of 17 in the sample), and 22 abandoned with Rs 2.72 lakh planned — 21 planned in 2024-2025. 55 works planned in 2022-2023 or earlier remain ongoing, with Rs 89.63 lakh of Rs 1.04 crore planned already spent (86.0%). Photo evidence exists for 129 activities (553 uploads).

Fund flow: tied grant is Rs 92.28 lakh (12.1%) and untied grant Rs 6.73 crore (87.9%). Sanctioned approvals include XV Finance Commission Rs 1.39 crore (125 approvals), 5th State Finance Commission Rs 66.21 lakh (41 approvals), and Own Funds Rs 2.74 lakh (2 approvals). Cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out; only 33.3% of payments are linked to a planned activity (6th lowest of 16; middle 46.5%).

Within the single Gram Panchayat (Kalimela GP) in the data — 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent (23.0%) — spending by general component is almost entirely Public Works (Rs 2.06 crore of Rs 2.07 crore), and by focus area drinking water and sanitation dominate tied and untied totals. Uncategorised assets account for Rs 2.14 crore (28.0%) of planned cost despite 57.5% of activities. Expected beneficiaries total 8,820, with Theme 1 holding 45.1% (3,978 people) but only 3.1% of activities.

In short: Kalimela shows high planning volume, severe under-execution in 2023-2026, widespread missing cost/scheme/fund records, large unlinked cash outflows, and sectoral stagnation in land improvement and poverty programmes despite substantial drinking-water and sanitation allocations.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- 392 of them (46.0%) have no cost attached.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Sanitation: 118 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Roads: 27 activities, Rs 52.19 lakh planned, Rs 19.72 lakh spent.
- Maintenance of community system: 100 activities, Rs 62.03 lakh planned, Rs 11.54 lakh spent.
- Education: 42 activities, Rs 29.23 lakh planned, Rs 13.21 lakh spent.
- Water Conservation: 8 activities, Rs 25.15 lakh planned, Rs 4.21 lakh spent.
- Administrative & Technical Support: 13 activities, Rs 19.40 lakh planned, Rs 12.23 lakh spent.
- Agriculture: 12 activities, with no planned cost and nothing spent.
- Animal husbandry: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 5 activities, with no planned cost and nothing spent.
- Khadi: 1 activity, with no planned cost and nothing spent.
- Non-conventional energy sources: 4 activities, with no planned cost and nothing spent.
- Rural housing: 5 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 15 activities, with no planned cost and nothing spent.
- Public distribution system: 5 activities and Rs 3.00 lakh planned, with nothing spent.
- Social welfare: 20 activities and Rs 68,500 planned, with nothing spent.
- GP Office Infrastructure: 2 activities, Rs 8.84 lakh planned, Rs 8.64 lakh spent.
- Technical training and vocational education: 14 activities, Rs 15,000 planned, Rs 15,000 spent.
- Theme 4 - Water Sufficient Village: 174 activities, Rs 3.99 crore planned, Rs 65.19 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 310 activities, Rs 2.27 crore planned, Rs 51.51 lakh spent.
- Theme 5 - Clean and Green Village: 122 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Theme 8 - Village with Good Governance: 116 activities, Rs 45.93 lakh planned, Rs 8.64 lakh spent.
- Theme 3 - Child Friendly Village: 55 activities, Rs 5.46 lakh planned, Rs 98,869 spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 26 activities, Rs 15,000 planned, Rs 15,000 spent.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 41 approvals, Rs 66.21 lakh sanctioned.
- Own Funds: 2 approvals, Rs 2.74 lakh sanctioned.
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Kalimela block has 1 Gram Panchayat in the data.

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

- used 15 of 15 findings, 417 words, 13 sentences, 32.1 words per sentence, 57 figures, 59% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

In the 20-Gram-Panchayat sample, untied funds cluster in a few themes and locations, with notable recording gaps and concentration in specific panchayats.

Under Theme 8 – Village with Good Governance, untied grant planned is Rs 3.57 crore, with Buildings at 74.2% (Rs 2.64 crore) and GP Office Infrastructure at 57.3% (Rs 2.04 crore). Spending shows a parallel concentration: the Untied category accounts for 88.3% of general component spending (Rs 1.19 crore of Rs 1.35 crore) and 92.9% of voucher-linked spending (Rs 1.07 crore of Rs 1.15 crore). Meanwhile, spending measured against sanction is Rs 21.03 lakh below sanction, with Untied contributing 63.5% of that gap (Rs 13.35 lakh). Activity counts are smaller: Untied holds 94.0% of 67 activities behind these totals.

Theme 6 – Self-sufficient Infrastructure in Village carries Rs 30.07 crore in untied grant planned, but 62.6% (Rs 18.84 crore) is recorded as (not recorded) scheme across 4,036 rows, while Public Works makes up 99.7% (Rs 29.98 crore) of activity-type totals.

Geographic and structural concentration is sharp. Boipariguda alone holds 95.7% of Rural housing untied grant planned (Rs 2.13 crore of Rs 2.23 crore) and 66.4% of Beneficiary Oriented Programmes (Rs 2.29 crore of Rs 3.44 crore). It is also one of the exceptions where Code 101 and Code 105 do not lead—Boipariguda shows Code 101 and Code 103, and Haldikudar differs —and where Theme 6 is not the highest theme (Unmapped LSDG theme is highest there), with Kalimela being the other exception (Theme 4 – Water Sufficient Village).

Across broader patterns: in 18 of 20 Gram Panchayats Code 101 and Code 105 lead untied grant planned among output types; in 8 of 9 districts Maintenance and New/Fresh lead among work types, except Sundargarh; in 6 of 7 LSDG themes New/Fresh is highest, except Theme 1 – Poverty Free and Enhanced Livelihoods Village; and across all social composition groups ALL/General public is the majority for “who the work is for”. In Uncategorised assets, Rs 17.92 crore is spread across 30 focus areas, with Maintenance of community system at 21.0% (Rs 3.77 crore) and Rural housing at 12.4% (Rs 2.23 crore).

Taken together, the sample shows untied use heavily weighted toward Theme 6 and Theme 8, dominated by Public Works and Building/Office infrastructure, with Boipariguda as a clear outlier, widespread (not recorded) scheme entries in Theme 6, and consistent work-type and output-code patterns broken only in specific panchayats and districts. As of 2026-09-11, these are observed allocations and spending patterns in the sample, not explanations of cause.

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

- used 20 of 20 findings, 415 words, 17 sentences, 24.4 words per sentence, 68 figures, 71% of the handed figures, 2 tries

Photo evidence is sparse and heavily concentrated across the 20-Gram-Panchayat sample. Overall, 1,675 activities have photo evidence, spread without a single dominant panchayat: Laxmipur accounts for 9.4% (158 activities) and Kalimela for 7.7% (129), with the remaining 18 together holding 1,388. All of these sit within the Costed category, which records the same 1,675 activities with an identical distribution. Outside this core, coverage is minimal: in Uncategorised assets only 2 activities exist, both in Dadhapatna (100.0%); in Agriculture only 1 activity exists, in Itipur (100.0%); and in Beneficiary Oriented Programmes only 2 activities exist, split evenly between Govindapur and Itipur at 50.0% each. By contrast, within LSDG Theme 8 – Village with Good Governance, 59 activities carry photo evidence, with GP Office Infrastructure holding 83.1% (49) and the remainder in Poverty alleviation programme (10); all 59 fall under Public Works.

Under the XV Finance Commission scheme, 1,254 activities with photo evidence appear across 19 Gram Panchayats, led by Laxmipur at 8.7% (109) and Kalimela at 8.5% (107). Geotagged photo uploads for the same scheme are far more skewed: 7,090 uploads across 19 Gram Panchayats, with Itipur alone at 49.7% (3,527), followed by Kalimela at 6.9% (488).

Cross-cutting patterns show consistent dominance with specific exceptions. Code 101 leads in 19 of 20 Gram Panchayats, except Chikilli. Sarpanch is the majority sanctioning authority across all years and in 6 of 7 LSDG themes, except Theme 1 – Poverty Free and Enhanced Livelihoods Village. Work status is mostly Work Ongoing in 17 of 20 Gram Panchayats, with no clear pattern in Boipariguda, Chikilli, and Laxmipur. Drinking water and Sanitation lead in 5 of 6 fiscal years, except 2025-2026; XV Finance Commission leads among schemes in 5 of 6 years, except 2024-2025. Among social composition groups, Mixed dominates in 6 of 7 themes, except Theme 4 – Water Sufficient Village. Population bands of 2,500 to 5,000 and 5,000 to 10,000 lead in 6 of 7 themes, except Theme 1 where 10,000 and above and 2,500 to 5,000 lead. At district level, Code 101 and Code 105 lead in 8 of 9 districts, except Kandhamal (Code 101 and Code 106), and Maintenance and New/Fresh lead in 8 of 9 districts, except Kandhamal. Tied Grant accounts for the majority across all social composition groups.

In summary, photo evidence is present mainly in costed works, with marked panchayat-level clustering in Itipur for geotagged uploads and in Laxmipur and Kalimela for overall activity counts, while several categories and locations show near-absence of records.

### MEA-03 - Anything about technical sanction?

- used 16 of 17 findings, 500 words, 16 sentences, 31.2 words per sentence, 72 figures, 92% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Technical-sanction records in the 20-Gram-Panchayat sample cluster heavily by scheme, authority, theme and geography, with several consistent patterns and clear exceptions.

Under LSDG Theme 6 — Self-sufficient Infrastructure in Village — 656 activities carry technical approval across 5 scheme values: XV Finance Commission at 52.4% (344 activities) and 5TH STATE FINANCE COMMISSION at 45.4% (298 activities), with the remaining 3 together at 14 activities. Sanctioning authority is even more concentrated: Sarpanch accounts for 63.0% (413 activities) across 12 authority values, with the other 11 together at 243; across all fiscal years, Sarpanch holds the majority among sanctioning-authority values. In Theme 4 — Water Sufficient Village — 571 activities are recorded, with XV Finance Commission accounting for 83.2% (475 activities) and the remaining 4 schemes together at 96. Theme 8 — Village with Good Governance — shows 67 activities spread across 6 schemes, led by 5TH STATE FINANCE COMMISSION at 50.7% (34 activities) and XV Finance Commission at 44.8% (30 activities), with the rest at 3.

Across fiscal years, scheme-level patterns are stable but not uniform: XV Finance Commission accounts for the majority of technically approved activities in 5 of 6 years, with 2024-2025 as the exception. Focus-area patterns are consistent: Drinking water and Sanitation lead in activities with technical approval across all fiscal years. Among social-composition groups, Mixed holds the majority across all fiscal years, and technical-approval records peak at 2024-2025 in 2 of 3 social-composition groups, with Mixed showing no clear pattern. Among fund-component values, Tied Grant is highest across all social-composition groups; among tied-or-untied grant values, Other is lowest across all groups. Population-size bands show lower technical-approval activity in 10,000 people and above and Under 2,500 people across 6 of 7 theme values, except Theme 1 where 5,000 to 10,000 people and Under 2,500 people are lowest.

At the Gram-Panchayat level, Chikilli stands out with the lowest activities with technical approval in 5 of 6 fiscal years, except 2023-2024. Output-type patterns are broad but have local breaks: across 19 of 20 Gram Panchayats, Code 101 accounts for the majority, except Chikilli; for activity status, WORK ONGOING is the majority in 17 of 20 Gram Panchayats, with no clear pattern in Boipariguda, Chikilli, and Laxmipur. Among districts, Code 101 and Code 105 lead in 7 of 9 districts, while Sundargarh and Malkangiri show Code 101 and Code 104 leading. Within output type Code 110, only 2 activities are recorded, split evenly between Boipariguda and Kalimela at 50.0% each; 4,036 rows carry no scheme on file and are counted as (not recorded) with 0 activities in the theme-level scheme breakdowns.

Officials should reconcile records where authority and scheme concentrations diverge from these sample patterns — especially in Chikilli, Boipariguda, Laxmipur, Sundargarh, and Malkangiri — and verify that missing scheme, sanctioning-authority, or output-type entries (notably the 4,036 and 1,002 unrecorded rows in Theme 6 and Theme 4, and 1,681 in Theme 8) are addressed in the next review. The patterns describe the sample as of 2026-09-11 and do not establish causality.

What the officer sees instead:

```
- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, activities with technical approval totals 656 activities across 5 scheme values. It is spread across them without one standing out: the largest is XV Finance Commission at 52.4% (344 activities), then 5TH STATE FINANCE COMMISSION at 45.4% (298 activities). The remaining 3 together account for 14 activities. 4,036 rows carry no scheme on file; they are counted here as (not recorded) and account for 0 activities. For size: XV Finance Commission holds 52.4% of the 657 activities behind these totals, against 52.4% of activities with technical approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, activities with technical approval totals 656 activities across 12 sanctioning authority values. It is concentrated: Sarpanch accounts for 63.0% of it (413 activities). The remaining 11 together account for 243 activities. 4,036 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for 0 activities. For size: Sarpanch holds 63.0% of the 657 activities behind these totals, against 63.0% of activities with technical approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all fiscal years, Sarpanch accounts for the majority of activities with technical approval among sanctioning authority values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within LSDG theme Theme 4 - Water Sufficient Village, activities with technical approval totals 571 activities across 5 scheme values. It is concentrated: XV Finance Commission accounts for 83.2% of it (475 activities). The remaining 4 together account for 96 activities. 1,002 rows carry no scheme on file; they are counted here as (not recorded) and account for 0 activities. For size: XV Finance Commission holds 83.2% of the 573 activities behind these totals, against 83.2% of activities with technical approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with technical approval totals 67 activities across 6 scheme values. It is spread across them without one standing out: the largest is 5TH STATE FINANCE COMMISSION at 50.7% (34 activities), then XV Finance Commission at 44.8% (30 activities). The remaining 4 together account for 3 activities. 1,681 rows carry no scheme on file; they are counted here as (not recorded) and account for 0 activities. For size: 5TH STATE FINANCE COMMISSION holds 50.7% of the 67 activities behind these totals, against 50.7% of activities with technical approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most fiscal years (5/6), Chikilli has the lowest activities with technical approval among Gram Panchayats. Exception: 2023-2024 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within output type Code 110, activities with technical approval totals 2 activities across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Boipariguda at 50.0% (1 activities), then Kalimela at 50.0% (1 activities). The remaining 18 together account for 0 activities. For size: Boipariguda holds 4.0% of the 3,733 activities behind these totals, against 50.0% of activities with technical approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all fiscal years, Drinking water and Sanitation lead in activities with technical approval among focus area values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), XV Finance Commission accounts for the majority of activities with technical approval among scheme values. Exception: 2024-2025 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), 10,000 people and above and Under 2,500 people are lowest in activities with technical approval among population size bands. Exception: Theme 1 - Poverty Free and Enhanced Livelihoods Village (5,000 to 10,000 people and Under 2,500 people are lowest in activities with technical approval among population size bands)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Other has the lowest activities with technical approval among tied or untied grant values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of activities with technical approval among output type values. Exception: Chikilli (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), WORK ONGOING accounts for the majority of activities with technical approval among activity status values. Exception: Boipariguda (no clear pattern); Chikilli (no clear pattern); Laxmipur (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all fiscal years, Mixed accounts for the majority of activities with technical approval among social composition groups
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most social composition groups (2/3), technical approval records forms a peak at 2024-2025 over fiscal year. Exception: Mixed (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Tied Grant has the highest activities with technical approval among fund component values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (7/9), Code 101 and Code 105 lead in activities with technical approval among output type values. Exception: Sundargarh (Code 101 and Code 104 lead in activities with technical approval among output type values); Malkangiri (Code 101 and Code 104 lead in activities with technical approval among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-05 - How is the tied grant behaving?

- used 20 of 20 findings, 282 words, 10 sentences, 28.2 words per sentence, 69 figures, 44% of the handed figures, 1 tries

Tied grant planned in the 20-GP sample totals Rs 10.91 crore, spread across 19 Gram Panchayats without one dominant; Sharagada holds the largest share at 10.3% (Rs 1.13 crore), followed by Biswamathpur at 7.6% (Rs 82.71 lakh). By fiscal year the spread persists—2020-2021 (Rs 3.12 crore, Bheden 9.7%); 2021-2022 (Rs 3.26 crore, Sharagada 10.7%); 2022-2023 (Rs 3.13 crore, Sharagada 13.3%); 2023-2024 (Rs 2.46 crore, Govindapur 6.9%); 2024-2025 (Rs 2.52 crore, Sharagada 7.2%); and 2025-2026 (Rs 3.18 crore, Bheden 25.0%, Rs 79.27 lakh). Activity status shows concentration in approved works (Bheden 19.5%, Rs 84.86 lakh) and ongoing works (Sharagada 8.7%, Rs 95.21 lakh); by work type, New/Fresh is led by Bheden (13.3%, Rs 1.54 crore) and Maintenance by Sharagada (22.7%, Rs 1.24 crore). Sanctioning authority is largely with Sarpanch at 56.7% (Rs 6.19 crore, 61.0% of 960 activities), though in Sharagada Gram Panchayat holds 63.4% (Rs 95.21 lakh) with 827 rows lacking authority on file (Rs 37.70 lakh). In 2020-2021 authority records are split: (not recorded) 35.7% (Rs 1.11 crore across 209 rows) versus Sarpanch 32.1%; for Theme 5 Clean and Green Village, (not recorded) reaches 45.6% (Rs 4.02 crore, 1,507 rows) against Sarpanch 28.9%. Most years (5/6) show Sarpanch majority, except 2020-2021. Under Gram Panchayat sanctioning authority, spending falls Rs 52.53 lakh below plan, with Tied contributing Rs 29.10 lakh (55.4%) of the gap across 170 activities and a tied spending-to-plan ratio of 78.2%. Output types are dominated by Code 101 overall and by Code 101 and Code 105 together in 18 of 20 GPs, except Dadhapatna and Dutimendi. One outlier, Kalyansinghpur, holds 95.8% (Rs 25.07 lakh) of tied grant for the beneficiary group “st”. The analysis was run as of 2026-09-11.

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 296 words, 12 sentences, 24.7 words per sentence, 59 figures, 83% of the handed figures, 1 tries

Untied grant records in the 20-Gram-Panchayat sample show heavy missing-field concentration and sharp geographic clustering, with recurring local exceptions. Across sanctioning authorities, scheme names, and LSDG themes, “(not recorded)” dominates planned totals: in Biswamathpur it accounts for Rs 6.73 crore of Rs 7.75 crore (86.9%) across 414 rows; in Bheden Rs 4.37 crore of Rs 5.41 crore (80.7%) across 742 rows with no scheme; in Theme 6 (Self-sufficient Infrastructure) Rs 18.84 crore of Rs 30.07 crore (62.6%) across 4,036 rows; and in 2023-2024 Rs 16.48 crore of Rs 19.27 crore (85.5%) across 4,183 rows. In Theme 8 (Good Governance), spending-general component totals Rs 1.35 crore, with Untied at Rs 1.19 crore (88.3%) across 67 activities, while 1,681 rows carry no tied/untied grant value.

Geographic concentration is stark. In Rural housing, Boipariguda holds Rs 2.13 crore of Rs 2.23 crore (95.7%) despite only 2.0% of 305 activities; the other 19 Gram Panchayats share Rs 9.50 lakh. In tied/untied grant Other, Mendarajpur alone holds Rs 41.10 lakh (40.5%) and 45.3% of 53 activities, followed by Sharagada at Rs 17.56 lakh (17.3%), with six others splitting Rs 42.93 lakh.

Across Gram Panchayats, Code 101 and Code 105 usually lead untied grant planned among output types (18/20), though Boipariguda shows Code 101 and 103, and Haldikudar differs; Code 101 alone is majority in 19/20, except Boipariguda. Theme 6 leads in 18/20 Gram Panchayats, except Boipariguda (Unmapped theme) and Kalimela (Theme 4). Among fiscal years, Mixed dominates in 5/6, with 2024-2025 differing. Social-composition patterns show ALL/General public and General leading across all groups, and Maintenance and New/Fresh lead in 8/9 districts except Sundargarh. These repeated Boipariguda, Kalimela, Haldikudar, and Sundargarh deviations, together with the widespread “not recorded” shares, point to records that need reconciliation rather than uniform practice. Analysis run 2026-09-11.

### MEA-07 - What is happening with receipts?

- used 19 of 19 findings, 303 words, 18 sentences, 16.8 words per sentence, 81 figures, 68% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Receipt-voucher volumes are distributed across the 20 Gram Panchayats in every fiscal year shown, with a consistent concentration in a few panchayats and sharp end-of-period spikes. For 2024-2025 there are 555 vouchers; Mendarajpur is 14.1% (78) and Biswamathpur 13.5% (75). For 2022-2023 there are 626 vouchers; Andhrua is 15.0% (94) and Kalimela 14.9% (93). For 2021-2022 there are 776 vouchers; Barimunda is 16.0% (124) and Bheden 13.9% (108). Across all monthly flows there are 3,911 vouchers; Bheden leads at 12.7% (498) and Itipur 9.9% (388). At block level in 2025-2026, 565 vouchers spread across 16 blocks with Rangeilunda at 28.7% (162) and Bhubaneswar 17.7% (100); overall block totals are 3,911 vouchers, with Bhubaneswar 25.9% (1,013) and Rangeilunda 14.1% (550). In district Bargarh, 725 vouchers are heavily concentrated: Bheden accounts for 68.7% (498).

Temporal concentration is pronounced. In 2023-2024, 573 vouchers cluster in 2024-03 at 61.3% (351). In 2025-2026, 565 vouchers cluster in 2026-03 at 51.5% (291). Within Mendarajpur across 72 months (260 vouchers), 2025-03 holds 27.7% (72) and 2026-03 holds 21.2% (55). For 2020-2021, 816 vouchers show 2021-03 at 31.9% (260) and 2020-12 at 10.9% (89).

Cashbook money received totals Rs 66.48 crore across the 20 Gram Panchayats; Andhrua is 10.2% (Rs 6.79 crore) and Bheden 9.2% (Rs 6.08 crore). Most time-unit measures show receipt amounts and voucher counts rising over several measures, except fiscal year shows no clear pattern. Seasonal patterns (PERIOD_12) appear over calendar month for receipts and cash in most population bands, except the 10,000-and-above band. The 2,500-to-5,000 and 5,000-to-10,000 population bands lead in both cash received and receipt vouchers across fiscal years. Among blocks, Bhubaneswar records the highest cashbook money received in 4 of 6 fiscal years, with exceptions in 2024-2025 (no clear pattern) and 2025-2026 (different pattern). These figures describe recorded distributions only; no causal relationships are indicated.

What the officer sees instead:

```
- Within fiscal year 2024-2025, receipt vouchers totals 555 vouchers across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Mendarajpur at 14.1% (78 vouchers), then Biswamathpur at 13.5% (75 vouchers). The remaining 18 together account for 402 vouchers. For size: Mendarajpur holds 8.9% of the 1,443 vouchers behind these totals, against 14.1% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2022-2023, receipt vouchers totals 626 vouchers across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 15.0% (94 vouchers), then Kalimela at 14.9% (93 vouchers). The remaining 18 together account for 439 vouchers. For size: Andhrua holds 12.6% of the 1,362 vouchers behind these totals, against 15.0% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2021-2022, receipt vouchers totals 776 vouchers across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Barimunda at 16.0% (124 vouchers), then Bheden at 13.9% (108 vouchers). The remaining 18 together account for 544 vouchers. For size: Barimunda holds 10.5% of the 1,318 vouchers behind these totals, against 16.0% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, receipt vouchers totals 3,911 vouchers across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 12.7% (498 vouchers), then Itipur at 9.9% (388 vouchers). The remaining 18 together account for 3,025 vouchers. For size: Bheden holds 10.4% of the 8,529 vouchers behind these totals, against 12.7% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, receipt vouchers totals 260 vouchers across 72 calendar months. It is spread across them without one standing out: the largest is 2025-03 at 27.7% (72 vouchers), then 2026-03 at 21.2% (55 vouchers). The remaining 70 together account for 133 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2023-2024, receipt vouchers totals 573 vouchers across 12 calendar months. It is concentrated: 2024-03 accounts for 61.3% of it (351 vouchers). The remaining 11 together account for 222 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2025-2026, receipt vouchers totals 565 vouchers across 16 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 28.7% (162 vouchers), then Bhubaneswar at 17.7% (100 vouchers). The remaining 14 together account for 303 vouchers. For size: Rangeilunda holds 16.7% of the 1,985 vouchers behind these totals, against 28.7% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, cashbook money received totals Rs 66.48 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 10.2% (Rs 6.79 crore), then Bheden at 9.2% (Rs 6.08 crore). The remaining 18 together account for Rs 53.60 crore. For size: Andhrua holds 10.4% of the 8,529 vouchers behind these totals, against 10.2% of cashbook money received -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, receipt vouchers totals 3,911 vouchers across 16 blocks. It is spread across them without one standing out: the largest is Bhubaneswar at 25.9% (1,013 vouchers), then Rangeilunda at 14.1% (550 vouchers). The remaining 14 together account for 2,348 vouchers. For size: Bhubaneswar holds 25.0% of the 8,529 vouchers behind these totals, against 25.9% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Bargarh, receipt vouchers totals 725 vouchers across 4 Gram Panchayats. It is concentrated: Bheden accounts for 68.7% of it (498 vouchers). The remaining 3 together account for 227 vouchers. For size: Bheden holds 57.2% of the 1,546 vouchers behind these totals, against 68.7% of receipt vouchers -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2020-2021, receipt vouchers totals 816 vouchers across 12 calendar months. It is spread across them without one standing out: the largest is 2021-03 at 31.9% (260 vouchers), then 2020-12 at 10.9% (89 vouchers). The remaining 10 together account for 467 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2025-2026, receipt vouchers totals 565 vouchers across 12 calendar months. It is concentrated: 2026-03 accounts for 51.5% of it (291 vouchers). The remaining 11 together account for 274 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most time unit (month, quarter or fiscal year) values (2/3), cashbook money received is increasing over several measures. Exception: fiscal year (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most population size bands (3/4), cashbook money received shows seasonal pattern (PERIOD_12) over calendar month. Exception: 10,000 people and above (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most population size bands (3/4), receipt vouchers shows seasonal pattern (PERIOD_12) over calendar month. Exception: 10,000 people and above (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all fiscal years, 2,500 to 5,000 people and 5,000 to 10,000 people lead in cashbook money received among population size bands
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most time unit (month, quarter or fiscal year) values (2/3), receipt_amount_mean is increasing over several measures. Exception: fiscal year (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (4/6), Bhubaneswar has the highest cashbook money received among blocks. Exception: 2024-2025 (no clear pattern); 2025-2026 (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all fiscal years, 2,500 to 5,000 people and 5,000 to 10,000 people lead in receipt vouchers among population size bands
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-08 - Any pattern in payments?

- used 14 of 14 findings, 352 words, 11 sentences, 32.0 words per sentence, 52 figures, 78% of the handed figures, 1 tries

Payment records across the 20-Gram-Panchayat sample show a consistent seasonal rhythm at monthly and quarterly scales, but that rhythm fades when data are rolled up by fiscal year. Cashbook payouts display a 12-month seasonal pattern across most population bands and social-composition groups and across calendar month; the exception is the 10,000-and-above population band, which follows a different pattern, and SC-majority Gram Panchayats, where the pattern is either absent or different. Payment-voucher counts and mean payment amounts show the same seasonal signal over month and quarter in most time-unit comparisons, again with fiscal year as the clear exception where no pattern holds, and voucher counts also trend upward over several measures outside fiscal-year grouping.

In absolute terms, cashbook money paid out totals Rs 68.58 crore across 72 months and 20 Gram Panchayats, spread broadly: the highest months are 2022-03 at 6.6% (Rs 4.49 crore) and 2026-03 at 5.9% (Rs 4.02 crore), with the remaining 70 months accounting for Rs 60.06 crore. The 8,529 payment vouchers are similarly dispersed, led by 2026-03 at 5.8% (493 vouchers) and 2025-03 at 5.1% (436 vouchers). At Gram-Panchayat level, Andhrua holds 10.0% of cashbook outflows (Rs 6.89 crore) and 10.4% of vouchers (884), with its heaviest months being 2025-07 at 15.2% (134 vouchers) and 2025-03 at 7.0% (62 vouchers). Block Rangeilunda concentrates more sharply in March: 2026-03 carries 19.5% (184 vouchers) and 2025-03 carries 18.6% (176 vouchers) of its 945 vouchers. Mendarajpur also clusters in March, with 2026-03 at 18.5% (Rs 63.42 lakh) and 2025-03 at 14.8% (Rs 50.85 lakh) of its Rs 3.44 crore total. Meanwhile, activity-linked spending totals Rs 24.00 crore across the sample, with 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh).

Taken together, the records do not point to a single disruptive spike; they point to recurring seasonal concentration—especially around March and, in specific localities, July—superimposed on a generally distributed flow. Officials should reconcile why fiscal-year aggregation erases the seasonal signal visible month-to-month, verify March-heavy voucher clusters in Rangeilunda and Mendarajpur, and check whether SC-majority and larger-population Gram Panchayats are recording payments on different calendars or through different channels.

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 233 words, 10 sentences, 23.3 words per sentence, 52 figures, 70% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Administrative approvals in the 20-GP sample cluster sharply under LSDG Theme 8 – Village with Good Governance, with 67 activities: 52 (77.6%) for General, 53 (79.1%) in GP Office Infrastructure, all 67 (100.0%) as Public Works, and 63 (94.0%) tied to Untied grants, while 1,681 rows show no grant recorded. Block spread is uneven—Laxmipur 31.3% (21 activities), Rangeilunda 14.9% (10). By output code, Code 101 dominates in 19/20 GPs except Chikilli; Code 105 holds 558 approvals spread across GPs, led by Sharagada 11.1% (62) and Boipariguda 9.9% (55); Code 110 is minimal at 2 activities split between Boipariguda and Kalimela. District-level, 7/9 districts lead with Code 101 and 105, except Sundargarh and Malkangiri where Code 101 and 104 lead. The Sarpanch is the majority sanctioning authority across all fiscal years and in 6/7 themes, except Theme 1. Activity status is mostly WORK ONGOING in 17/20 GPs, with exceptions in Boipariguda, Chikilli and Laxmipur. Scheme and focus patterns show XV Finance Commission leading in 5/6 years except 2024-2025, Drinking water and Sanitation leading across all years, and Chikilli recording the lowest approvals in 5/6 years except 2023-2024. In Gram Panchayat Profile distance bands, Near accounts for 1,448 (68.9%) of 2,101 approval records versus Far at 653. Social-composition peaks at 2024-2025 occur in 2/3 groups except Mixed. These patterns call for reconciling missing grant records, checking block-level concentration in Theme 8, and verifying GP-level exceptions.

What the officer sees instead:

```
- Within output type Code 110, activities with administrative approval totals 2 activities across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Boipariguda at 50.0% (1 activities), then Kalimela at 50.0% (1 activities). The remaining 18 together account for 0 activities. For size: Boipariguda holds 4.0% of the 3,733 activities behind these totals, against 50.0% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with administrative approval totals 67 activities across 4 who the work is for values. It is concentrated: General accounts for 77.6% of it (52 activities). The remaining 3 together account for 15 activities. For size: General holds 7.0% of the 1,748 activities behind these totals, against 77.6% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most fiscal years (5/6), Chikilli has the lowest activities with administrative approval among Gram Panchayats. Exception: 2023-2024 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with administrative approval totals 67 activities across 2 focus area values. It is concentrated: GP Office Infrastructure accounts for 79.1% of it (53 activities). The one remaining, Poverty allevation programme, accounts for 14 activities. For size: GP Office Infrastructure holds 6.2% of the 1,748 activities behind these totals, against 79.1% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with administrative approval totals 67 activities across 2 activity type values. It is concentrated: Public Works accounts for 100.0% of it (67 activities). The one remaining, Beneficiary Oriented Programmes, accounts for 0 activities. For size: Public Works holds 27.3% of the 1,748 activities behind these totals, against 100.0% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within output type Code 105, activities with administrative approval totals 558 activities across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 11.1% (62 activities), then Boipariguda at 9.9% (55 activities). The remaining 18 together account for 441 activities. For size: Sharagada holds 9.9% of the 1,207 activities behind these totals, against 11.1% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with administrative approval totals 67 activities across 16 blocks. It is spread across them without one standing out: the largest is Laxmipur at 31.3% (21 activities), then Rangeilunda at 14.9% (10 activities). The remaining 14 together account for 36 activities. For size: Laxmipur holds 4.0% of the 1,748 activities behind these totals, against 31.3% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Gram Panchayat Profile - Who Lives There and What They Have, administrative approvals totals 2,101 approval records across 2 distance bands. It is concentrated: Near accounts for 68.9% of it (1,448 approval records). The one remaining, Far, accounts for 653 approval records. For size: Near holds 70.2% of the 12,704 activities behind these totals, against 68.9% of administrative approvals -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all fiscal years, Sarpanch accounts for the majority of activities with administrative approval among sanctioning authority values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with administrative approval totals 67 activities across 3 tied or untied grant values. It is concentrated: Untied accounts for 94.0% of it (63 activities). The remaining 2 together account for 4 activities. 1,681 rows carry no tied or untied grant on file; they are counted here as (not recorded) and account for 0 activities. For size: Untied holds 94.0% of the 67 activities behind these totals, against 94.0% of activities with administrative approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of activities with administrative approval among output type values. Exception: Chikilli (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), Sarpanch has the highest activities with administrative approval among sanctioning authority values. Exception: Theme 1 - Poverty Free and Enhanced Livelihoods Village (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), WORK ONGOING accounts for the majority of activities with administrative approval among activity status values. Exception: Boipariguda (no clear pattern); Chikilli (no clear pattern); Laxmipur (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (7/9), Code 101 and Code 105 lead in activities with administrative approval among output type values. Exception: Sundargarh (Code 101 and Code 104 lead in activities with administrative approval among output type values); Malkangiri (Code 101 and Code 104 lead in activities with administrative approval among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all fiscal years, Drinking water and Sanitation lead in activities with administrative approval among focus area values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), XV Finance Commission accounts for the majority of activities with administrative approval among scheme values. Exception: 2024-2025 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most social composition groups (2/3), average administrative approval records per Gram Panchayat-year forms a peak at 2024-2025 over fiscal year. Exception: Mixed (no clear pattern)
   (ranked 17 of 32 in the current feed)

(as of 2026-09-11)
```

### MEA-10 - What has been found about training?

- used 17 of 17 findings, 282 words, 12 sentences, 23.5 words per sentence, 56 figures, 56% of the handed figures, 1 tries

Training records in the 20-GP sample show 19,519 trainees under Theme 8 – Village with Good Governance, with sharp concentration: 2023-2024 alone holds 11,462 people (58.7%); Bargarh district holds 14,415 (73.9%); Public Works accounts for 11,618 (59.5%) versus 7,901 in Beneficiary Oriented Programmes; and the Poverty alleviation programme focus captures all 19,519 (100%). Scheme values are largely missing—19,512 people (100%) are marked (not recorded) across 1,681 rows —and activity share (39.0%) is smaller than trainee share (58.7%) for the 2023-2024 group.

The wider sample separates costed and costless entries. Costed training totals 23,681 people across 20 GPs, led by Hirlipali (4,714, 19.9%) and Chikilli (4,306, 18.2%), with Theme 3 – Child Friendly Village dominant at 13,658 (57.7%). Costless training is much larger at 1,03,907, led by Bandhpali (27,980, 26.9%) and Bheden (17,155, 16.5%); here Theme 3 (36,919, 35.5%) and Theme 6 – Self-sufficient Infrastructure in Village (34,767, 33.5%) are the main themes, with Health accounting for 19,757 (51.5%) in Theme 6. Theme 4 – Water Sufficient Village records only 1,207 trainees, of which Dadhapatna holds 1,200 (99.4%). Theme 3 also totals 50,577 trainees overall, yet fund component is entirely not recorded (50,577 people, 996 missing rows).

Sanctioning by Gram Panchayat is minimal—152 trainees, all under Technical training and vocational education. Activity status shows Activity Approved as the majority in 17 of 20 GPs, with no clear pattern in Barimunda, Boipariguda, and Laxmipur. Across social groups, Theme 3 is consistently highest; the target group is mainly ALL/General public; and Women and child development is the leading focus area. The gaps in scheme and fund-component fields, together with heavy geographic and thematic clustering, suggest records need reconciliation before conclusions are drawn. As of 2026-09-11.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 174 words, 6 sentences, 29.0 words per sentence, 27 figures, 42% of the handed figures, 1 tries

Under XV Finance Commission, the 19-Gram-Panchayat sample shows substantial planned scale—1,502 activities, planned costs near Rs 19.83 crore, sanctioned amounts near Rs 19.80 crore, and general spending of Rs 19.51 crore—spread across panchayats with Sharagada and Kalimela consistently holding the largest shares. Yet spending measured against plan falls Rs 3.61 crore short across these 19 GPs; the gap is distributed but Sharagada accounts for the biggest share at 18.7% (Rs 67.77 lakh below plan) followed by Dutimendi at 11.0% (Rs 39.63 lakh), with Sharagada’s ratio at 68.4%, while the remaining 17 together account for Rs 2.54 crore below plan. Activity approvals are minimal—only 9 across all 19 GPs—concentrated in Bandhpali (3) and Haldikudar (2), even though Bandhpali represents just 4.1% of the 1,502 activities. At Govindapur, XV FC dominates the local pipeline with 50 of 69 ongoing activities (72.5%). Across fiscal years, XV FC records the lowest spending measured against plan in five of six years, with 2024-2025 as the exception. The analysis is dated 2026-09-11 and reflects the 20-GP sample, not the state.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 349 words, 13 sentences, 26.8 words per sentence, 46 figures, 87% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

In Theme 4 – Water Sufficient Village, drinking water dominates both planning and recorded spending, yet it also carries the bulk of execution shortfalls. Of Rs 8.27 crore in general-component spending, drinking water accounts for Rs 7.92 crore (95.8%), with water conservation at Rs 34.93 lakh, and it makes up 87.7% of the 1,575 activities. Tied-grant planning is almost entirely drinking water at Rs 8.42 crore (99.6% of Rs 8.45 crore), while untied-grant planning is Rs 8.98 crore (77.2% of Rs 11.63 crore). Planned costs total Rs 20.09 crore, with drinking water at Rs 17.40 crore (86.6%); sanctioned amounts are Rs 8.05 crore, with drinking water at Rs 7.70 crore (95.7%).

Against those plans, the spending gap is large and concentrated in drinking water. The theme is Rs 13.11 crore below plan, with drinking water accounting for Rs 10.69 crore (81.5%) and water conservation Rs 2.42 crore; drinking water’s execution ratio is 38.6%. Against sanctions, the gap is Rs 1.39 crore, of which drinking water is Rs 1.31 crore (94.1%), with an 83.0% ratio; water conservation is Rs 8.21 lakh below sanction. Within drinking water alone, Rs 10.69 crore is below plan across all 20 Gram Panchayats; Kalimela is Rs 3.13 crore (29.3%) with 12.0% of the 1,381 activities, and Boipariguda is Rs 1.26 crore (11.8%), with Kalimela’s ratio at 16.3%.

Across social-composition groups, drinking water records the highest voucher-linked spending among focus areas, but drinking water and sanitation together are the lowest in spending measured against plan. In tied-grant planning, 19 of 20 Gram Panchayats show drinking water and sanitation leading; the exception is Bheden, where roads and sanitation lead. Over fiscal years, drinking water and sanitation lead voucher-linked spending in 5 of 6 years, with 2025-2026 as the exception.

So drinking water is receiving the dominant share of planned and sanctioned resources in Theme 4, but the execution gap is also overwhelmingly in drinking water, spread widely with Kalimela and Boipariguda as the largest recorded shortfalls; reconciliation should focus on why sanctioned and planned water funds are not translating into corresponding spending across panchayats. As of 2026-09-11.

What the officer sees instead:

```
- Within LSDG theme Theme 4 - Water Sufficient Village, spending, general component totals Rs 8.27 crore across 2 focus area values. It is concentrated: Drinking water accounts for 95.8% of it (Rs 7.92 crore). The one remaining, Water Conservation, accounts for Rs 34.93 lakh. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 95.8% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 2 focus area values. It is concentrated: Drinking water accounts for 81.5% of it (Rs 10.69 crore below plan). The one remaining, Water Conservation, accounts for Rs 2.42 crore below plan. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 81.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water is 38.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against sanction totals Rs 1.39 crore below sanction across 2 focus area values. It is concentrated: Drinking water accounts for 94.1% of it (Rs 1.31 crore below sanction). The one remaining, Water Conservation, accounts for Rs 8.21 lakh below sanction. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 94.1% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Drinking water is 83.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, tied grant planned totals Rs 8.45 crore across 2 focus area values. It is concentrated: Drinking water accounts for 99.6% of it (Rs 8.42 crore). The one remaining, Water Conservation, accounts for Rs 3.55 lakh. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 99.6% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, untied grant planned totals Rs 11.63 crore across 2 focus area values. It is concentrated: Drinking water accounts for 77.2% of it (Rs 8.98 crore). The one remaining, Water Conservation, accounts for Rs 2.65 crore. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 77.2% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, sanctioned amount totals Rs 8.05 crore across 2 focus area values. It is concentrated: Drinking water accounts for 95.7% of it (Rs 7.70 crore). The one remaining, Water Conservation, accounts for Rs 34.93 lakh. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 95.7% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, planned cost totals Rs 20.09 crore across 2 focus area values. It is concentrated: Drinking water accounts for 86.6% of it (Rs 17.40 crore). The one remaining, Water Conservation, accounts for Rs 2.69 crore. For size: Drinking water holds 87.7% of the 1,575 activities behind these totals, against 86.6% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Drinking water, spending measured against plan totals Rs 10.69 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 29.3% (Rs 3.13 crore below plan), then Boipariguda at 11.8% (Rs 1.26 crore below plan). The remaining 18 together account for Rs 6.30 crore below plan. For size: Kalimela holds 12.0% of the 1,381 activities behind these totals, against 29.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all social composition groups, Drinking water has the highest voucher-linked spending among focus area values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Drinking water and Sanitation lead in tied grant planned among focus area values. Exception: Bheden (Roads and Sanitation lead in tied grant planned among focus area values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Drinking water and Sanitation are lowest in spending measured against plan among focus area values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), Drinking water and Sanitation lead in voucher-linked spending among focus area values. Exception: 2025-2026 (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### T01 - Is spending on track?

- used 13 of 13 findings, 424 words, 8 sentences, 53.0 words per sentence, 68 figures, 63% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Spending measured against plan is below plan across the 20-Gram-Panchayat sample in every major grouping checked. In Rural housing the gap is Rs 2.23 crore, with Boipariguda alone at Rs 2.13 crore (95.7%) and the other 19 Gram Panchayats together at Rs 9.50 lakh; Boipariguda holds 2.0% of the 305 activities. By LSDG theme, Theme 8 (Village with Good Governance) is Rs 2.41 crore below plan across 9 districts, led by Bargarh at Rs 84.50 lakh (35.0%) and Ganjam at Rs 49.35 lakh (20.4%); Theme 6 (Self-sufficient Infrastructure in Village) is Rs 20.13 crore below plan across 16 blocks, led by Sheragada at Rs 3.36 crore (16.7%) and Rangeilunda at Rs 3.11 crore (15.4%), while within this theme (not recorded) scheme values account for Rs 18.51 crore (91.9%) tied to 4,036 rows with no scheme on file; Theme 3 (Child Friendly Village) is Rs 2.67 crore below, with Ganjam at Rs 1.71 crore (63.8%); Theme 5 (Clean and Green Village) is Rs 8.62 crore below, with Ganjam at Rs 3.17 crore (36.8%) and Bargarh at Rs 1.82 crore (21.1%); and Theme 4 (Water Sufficient Village) is Rs 13.11 crore below across 16 blocks, led by Kalimela at Rs 3.34 crore (25.5%) and Rangeilunda at Rs 1.85 crore (14.1%). By activity status, WORK ONGOING totals Rs 4.24 crore below plan, spread with Dutimendi at Rs 56.88 lakh (13.4%) and Mendarajpur at Rs 37.50 lakh (8.9%); Activity Approved totals Rs 41.61 crore below plan, spread with Biswamathpur at Rs 6.74 crore (16.2%) and Kalimela at Rs 5.46 crore (13.1%). By work type, New/Fresh works total Rs 34.36 crore below plan, led by Biswamathpur at Rs 5.43 crore (15.8%) and Kalimela at Rs 3.95 crore (11.5%); Costed works total Rs 51.96 crore below plan, led by Biswamathpur at Rs 7.23 crore (13.9%) and Kalimela at Rs 5.90 crore (11.3%). At district level, Bargarh and Ganjam are the lowest in spending measured against plan in 6 of 7 LSDG themes, except Theme 4 where Ganjam and Malkangiri are lowest. At Gram Panchayat level, Activity Approved shows the lowest spending measured against plan in 18 of 20 Gram Panchayats, with exceptions in Boipariguda and Laxmipur where no clear pattern appears. Overall, the sample shows widespread underspending relative to plan, with sharp local concentrations—Boipariguda in housing, Ganjam in child-friendly and clean-green themes, Bargarh in governance, Sheragada and Rangeilunda in infrastructure, Biswamathpur and Kalimela in approved/new/costed works, and a dominant missing-scheme record in Theme 6—while district and GP patterns point to Bargarh, Ganjam, and Activity Approved status for closer record reconciliation.

What the officer sees instead:

```
- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 9 districts. It is spread across them without one standing out: the largest is Bargarh at 35.0% (Rs 84.50 lakh below plan), then Ganjam at 20.4% (Rs 49.35 lakh below plan). The remaining 7 together account for Rs 1.07 crore below plan. For size: Bargarh holds 20.5% of the 1,748 activities behind these totals, against 35.0% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bargarh is 19.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Sheragada at 16.7% (Rs 3.36 crore below plan), then Rangeilunda at 15.4% (Rs 3.11 crore below plan). The remaining 14 together account for Rs 13.67 crore below plan. For size: Sheragada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sheragada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status WORK ONGOING, spending measured against plan totals Rs 4.24 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Dutimendi at 13.4% (Rs 56.88 lakh below plan), then Mendarajpur at 8.9% (Rs 37.50 lakh below plan). The remaining 18 together account for Rs 3.29 crore below plan. For size: Dutimendi holds 6.3% of the 2,110 activities behind these totals, against 13.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Dutimendi is 46.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 9 districts. It is concentrated: Ganjam accounts for 63.8% of it (Rs 1.71 crore below plan). The remaining 8 together account for Rs 96.92 lakh below plan. For size: Ganjam holds 28.6% of the 1,041 activities behind these totals, against 63.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Ganjam is 9.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 5 - Clean and Green Village , spending measured against plan totals Rs 8.62 crore below plan across 9 districts. It is spread across them without one standing out: the largest is Ganjam at 36.8% (Rs 3.17 crore below plan), then Bargarh at 21.1% (Rs 1.82 crore below plan). The remaining 7 together account for Rs 3.62 crore below plan. For size: Ganjam holds 11.4% of the 2,127 activities behind these totals, against 36.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Ganjam is 28.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status Activity Approved, spending measured against plan totals Rs 41.61 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 16.2% (Rs 6.74 crore below plan), then Kalimela at 13.1% (Rs 5.46 crore below plan). The remaining 18 together account for Rs 29.40 crore below plan. For size: Biswamathpur holds 4.0% of the 10,108 activities behind these totals, against 16.2% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work New/Fresh, spending measured against plan totals Rs 34.36 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 15.8% (Rs 5.43 crore below plan), then Kalimela at 11.5% (Rs 3.95 crore below plan). The remaining 18 together account for Rs 24.98 crore below plan. For size: Biswamathpur holds 4.4% of the 11,047 activities behind these totals, against 15.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 17.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costed, spending measured against plan totals Rs 51.96 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 13.9% (Rs 7.23 crore below plan), then Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 18 together account for Rs 38.84 crore below plan. For size: Biswamathpur holds 4.3% of the 5,630 activities behind these totals, against 13.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 5 scheme values. It is concentrated: (not recorded) accounts for 91.9% of it (Rs 18.51 crore below plan). The remaining 4 together account for Rs 1.62 crore below plan. 4,036 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 18.51 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 16 blocks. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Rangeilunda at 14.1% (Rs 1.85 crore below plan). The remaining 14 together account for Rs 7.92 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most LSDG theme values (6/7), Bargarh and Ganjam are lowest in spending measured against plan among districts. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in spending measured against plan among districts)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (18/20), Activity Approved has the lowest spending measured against plan among activity status values. Exception: Boipariguda (no clear pattern); Laxmipur (no clear pattern)
   (ranked 11 of 32 in the current feed)

(as of 2026-09-11)
```

### T02 - How is Chikilli doing?

- used 4 of 8 findings, 362 words, 15 sentences, 24.1 words per sentence, 45 figures, 28% of the handed figures, 1 tries
- place facts used (32 of 65): A1, A3, A5, A6, A7, A2, A4, F1, F2, H1, H2, E1, E2, E3, E5, E4, B, C, C, CT, C, C, C, C, C, C, G3, G1, H3, H4, I1, I2

Chikilli Gram Panchayat shows a large, under-executed plan with serious record gaps. It lists 640 planned activities—the 9th most in the 20-GP sample, against a median of 602.5—with a planned cost of Rs 5.51 crore (6th highest; median Rs 3.10 crore). Yet actual spending on planned activities is only Rs 1.39 crore (9th highest; median Rs 1.28 crore), leaving a Rs 4.12 crore shortfall and a spending-to-plan ratio of just 25.2% (6th lowest; median 42.0%). More than half the activities—329, or 51.4%—carry no cost at all.

There is no sanction on record, and neither administrative nor technical approvals are on file for any of the 640 activities; 71 activities show an approval cost without an approval record, and 65 activities have no LSDG theme mapped, accounting for Rs 50.00 lakh. Work-status records are weak: only 65 works are marked ongoing (the fewest in the sample; median 95.5), none are marked completed, and 25 are marked abandoned with Rs 46.72 lakh planned, including 13 planned in 2021-2022. Thirty-five works planned in 2022-2023 or earlier remain “ongoing” despite Rs 70.25 lakh of Rs 83.53 lakh already spent (84.1%). There is no photo evidence for any activity.

Spending is spread across years without a single dominant year, but the largest gap is in 2024-2025 (Rs 1.38 crore below plan). Across focus areas, Maintenance of community system, Roads, and others all show gaps; Maintenance alone is Rs 98.63 lakh below plan. By theme, Theme 6 – Self-sufficient Infrastructure in Village dominates both planning (Rs 3.27 crore, 59.5%) and the gap (Rs 2.61 crore below, 63.4%). Several themes—including Health, Land improvement, Women and child development, Poverty alleviation, Agriculture, Water Conservation, and others—have planned costs but zero spending recorded. Only about half of cashbook payments (50.1%) are linked to a planned activity, and the cashbook itself shows Rs 2.77 crore paid out against Rs 2.35 crore received.

Profile data reported by the GP also needs reconciliation: 1,752 household toilets and 1,752 tap connections are listed for 1,653 households, and the population is self-reported as 5,896. Overall, Chikilli requires immediate reconciliation of approvals, sanctions, unmapped activities, abandoned and long-running “ongoing” works, cashbook linkage, and profile consistency—not interpretation of cause.

### T03 - Where is money planned but not spent?

- used 19 of 20 findings, 481 words, 13 sentences, 37.0 words per sentence, 80 figures, 44% of the handed figures, 2 tries

Across the 20-Gram-Panchayat sample, planned spending exceeds actual spending in several recurring patterns, with large gaps often tied to specific locations or categories rather than evenly distributed.

The sharpest concentration is in Rural housing: spending is Rs 2.23 crore below plan, and Boipariguda alone holds 95.7% of that shortfall (Rs 2.13 crore below plan), despite representing only 2.0% of the 305 activities recorded. Within Boipariguda’s own totals, Rural housing is also the largest single contributor at 44.9% (Rs 2.13 crore) of its Rs 4.75 crore overall gap across 22 focus areas.

Uncategorised assets show the largest aggregate gap: Rs 18.60 crore below plan across 20 Gram Panchayats, spread without one dominant Panchayat—Sharagada leads at 18.7% (Rs 3.49 crore) and Boipariguda follows at 16.8% (Rs 3.13 crore). The same category dominates within individual Panchayats: in Bandhpali it is 17.9% (Rs 34.71 lakh) of a Rs 1.94 crore gap; in Barimunda 32.8% (Rs 22.81 lakh) of Rs 69.45 lakh; in Dutimendi 31.5% (Rs 91.35 lakh) of Rs 2.90 crore; in Andhrua 50.1% (Rs 51.17 lakh) of Rs 1.02 crore; in Bheden 37.3% (Rs 2.09 crore) of Rs 5.60 crore.

Theme-level gaps also appear. Within Theme 3 - Child Friendly Village, spending is Rs 2.67 crore below plan across 20 Gram Panchayats, with Biswamathpur at 38.7% (Rs 1.04 crore) and Bheden at 13.1% (Rs 35.09 lakh). By block, Rangeilunda accounts for 50.3% (Rs 1.34 crore); by district, Ganjam accounts for 63.8% (Rs 1.71 crore). Relatedly, within Recreational Facilities, Biswamathpur holds 53.6% (Rs 1.55 crore) of a Rs 2.90 crore gap. Theme 8 - Village with Good Governance shows Rs 2.41 crore below plan, with Buildings concentrated at 68.6% (Rs 1.66 crore), while the Buildings asset category separately records Rs 6.06 crore below plan spread across Panchayats, led by Bheden at 15.1% (Rs 91.44 lakh) and Chikilli at 13.2% (Rs 79.87 lakh). Theme 4 - Water Sufficient Village records Rs 13.11 crore below plan, with Kalimela at 25.5% (Rs 3.34 crore) and Boipariguda at 10.1% (Rs 1.32 crore); Water Sources & Structures alone net Rs 4.34 crore below plan, with Kalimela contributing Rs 1.52 crore (34.7%).

Other notable shortfalls include office internet and computer “Not ready” at Rs 27.80 crore below plan across 10 Gram Panchayats, led by Kalimela (Rs 5.90 crore, 21.2%) and Bheden (Rs 5.60 crore, 20.1%); Roads at Rs 4.74 crore below plan, led by Govindapur (Rs 87.72 lakh, 18.5%) and Chikilli (Rs 74.02 lakh, 15.6%); and WORK ABANDONED status at Rs 5.64 crore below plan, led by Sharagada (Rs 1.19 crore, 21.1%) and Bheden (Rs 87.81 lakh, 15.6%).

In sum, spending measured against plan is below target in every area examined, but the gap is not uniform: it clusters heavily in Boipariguda for Rural housing, in Uncategorised assets across multiple Panchayats, in specific blocks and districts for Theme 3, and in Kalimela and Bheden across water, buildings, and infrastructure readiness records.

### T04 - How is Barpali block doing?

- used 6 of 8 findings, 896 words, 23 sentences, 39.0 words per sentence, 195 figures, 62% of the handed figures, 2 tries
- place facts used (59 of 62): A1, A2, A3, A4, A5, A6, A7, B, B, B, B, B, B, J, J, E1, E2, E3, E5, E4, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, CT, D, D, DS, DS, F1, F2, H1, H2, G1, G3

Barpali block records 1,447 planned activities—the highest among 16 blocks, well above the middle value of 712 —yet 1,067 of them (73.7%) carry no cost. Its planned cost is Rs 5.49 crore, ranked 8th of 16 with a middle value of Rs 4.48 crore, and Rs 2.96 crore is sanctioned for activities with approval on file, ranking 3rd against a middle value of Rs 1.51 crore. Actual spending on planned activities is Rs 2.64 crore, also 3rd highest of 16 with a middle value of Rs 1.40 crore, which equals 48.1% of planned cost—6th of 16, with a middle value of 36.6% —leaving spending Rs 2.85 crore below plan.

The gap is spread across years without one year dominating: 2020-2021 saw 44 activities with Rs 88.73 lakh planned and Rs 55.47 lakh spent (62.5%); 2021-2022 had 41 activities, Rs 96.06 lakh planned, Rs 42.58 lakh spent (44.3%); 2022-2023 had 66 activities, Rs 78.05 lakh planned, Rs 43.16 lakh spent (55.3%); 2023-2024 jumped to 458 activities (344 with no cost), Rs 1.04 crore planned, Rs 41.53 lakh spent (39.9%); 2024-2025 had 469 activities (426 with no cost), Rs 64.07 lakh planned, Rs 43.85 lakh spent (68.4%); and 2025-2026 had 369 activities (297 with no cost), Rs 1.17 crore planned, Rs 37.10 lakh spent (31.6%).

Across the two Gram Panchayats in the data—Bandhpali and Bhatigaon—planned cost totals Rs 5.49 crore, with Bandhpali at Rs 3.34 crore (61.0%) and Bhatigaon at Rs 2.14 crore (39.0%). Spending totals Rs 2.64 crore: Bandhpali Rs 1.40 crore (53.1%) and Bhatigaon Rs 1.24 crore (46.9%). The shortfall of Rs 2.85 crore is concentrated in Bandhpali at Rs 1.94 crore (68.2%), versus Bhatigaon at Rs 90.49 lakh. Activity counts are closer: Bandhpali holds 729 activities and Bhatigaon 718.

Work-status records show 171 ongoing works, the 3rd most of 16 blocks with a middle value of 104; no works are marked completed. There are 40 abandoned works with Rs 79.58 lakh planned, 19 of them from 2022-2023. Among 76 works planned in 2022-2023 or earlier still marked ongoing, Rs 1.30 crore of their Rs 1.41 crore planned cost has been spent (92.0%). Photo evidence exists for 147 activities via 417 uploads, 4th most of 16 with middle value 83.

Theme and sector data show drinking water at 259 activities, Rs 1.72 crore planned, Rs 73.46 lakh spent; sanitation 172 activities, Rs 1.10 crore planned, Rs 45.81 lakh spent; education 39 activities, Rs 52.51 lakh planned, Rs 31.37 lakh spent; maintenance of community systems 102 activities, Rs 48.85 lakh planned, Rs 39.93 lakh spent; GP office infrastructure 12 activities, Rs 38.77 lakh planned, Rs 19.12 lakh spent; roads 16 activities, Rs 38.16 lakh planned, Rs 12.00 lakh spent; women and child development 120 activities, Rs 21.54 lakh planned, Rs 12.44 lakh spent; health 162 activities, Rs 17.97 lakh planned, Rs 10.61 lakh spent; administrative and technical support 20 activities, Rs 17.89 lakh planned, Rs 10.68 lakh spent. Several sectors show planned costs but zero spending: land improvement (73 activities, Rs 9.23 lakh planned); animal husbandry (5 activities, Rs 6.00 lakh planned); social forestry and farm forestry (4 activities, Rs 3.34 lakh planned); welfare of weaker sections (9 activities, Rs 1.73 lakh planned); social welfare (49 activities, Rs 3,000 planned). Others have no planned cost and nothing spent, including agriculture (24 activities), fisheries (1 activity), fuel and fodder (5 activities), non-conventional energy sources (1 activity), poverty alleviation programme (186 activities), public distribution system (4 activities), rural housing (125 activities), and technical training and vocational education (32 activities). By theme, Theme 4 (Water Sufficient Village) has 279 activities, Rs 1.80 crore planned, Rs 79.41 lakh spent; Theme 6 (Self-sufficient Infrastructure in Village) has 448 activities, Rs 1.69 crore planned, Rs 96.22 lakh spent; Theme 5 (Clean and Green Village) 173 activities, Rs 1.10 crore planned, Rs 45.81 lakh spent; Theme 8 (Village with Good Governance) 198 activities, Rs 38.77 lakh planned, Rs 19.12 lakh spent; Theme 3 (Child Friendly Village) 120 activities, Rs 21.54 lakh planned, Rs 12.44 lakh spent; Theme 1 (Poverty Free and Enhanced Livelihoods Village) 56 activities with no planned cost and nothing spent; and 173 unmapped-theme activities with Rs 28.96 lakh planned and Rs 10.68 lakh spent.

Of the planned cost, Rs 1.73 crore is tied grant (31.6%) and Rs 3.75 crore is untied grant (68.4%). Approvals on file come mainly via BDO (111), Sarpanch (50), and Engineer (19). By scheme, XV Finance Commission shows 125 approvals with Rs 2.09 crore sanctioned, and 5th State Finance Commission shows 55 approvals with Rs 87.55 lakh sanctioned. Only 180 of 1,447 activities (12.4%) have an administrative approval on file—3rd most of 16, middle value 104 —while 176 have technical approval on file. One activity has an approval cost recorded with no approval record, and 173 activities have no LSDG theme mapped, carrying Rs 28.96 lakh planned. The cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out; 80.4% of payments are linked to a planned activity, the highest of 16 blocks with a middle value of 46.5%. Six activities are under approval, all in Bandhpali; spending by fiscal year totals Rs 2.64 crore spread across six years with 2020-2021 the largest at Rs 55.47 lakh (21.0%); and theme-level spending totals Rs 2.99 crore in the general component, led by Theme 6 at Rs 99.22 lakh (33.1%) and Theme 4 at Rs 91.57 lakh (30.6%).

### T05 - Which places are behaving differently from the rest?

- used 20 of 20 findings, 287 words, 12 sentences, 23.9 words per sentence, 35 figures, 68% of the handed figures, 1 tries

In the 20-Gram-Panchayat sample, spending measured against plan is unevenly distributed and a few panchayats dominate the shortfalls across every grouping checked. Under Rural housing the gap is Rs 2.23 crore, with Boipariguda alone accounting for Rs 2.13 crore (95.7%) despite holding only 2.0% of the 305 activities; its ratio is 0.0%. Under Code 103 the gap is Rs 2.73 crore, and Boipariguda again holds Rs 2.23 crore (81.8%) with 10.7% of 763 activities and a 0.2% ratio. Among SC-majority panchayats the gap is Rs 5.43 crore, with Dutimendi at Rs 2.90 crore (53.5%) and 35.6% of 1,610 activities. For panchayats far from a bus stop the gap is Rs 14.14 crore, Biswamathpur contributing Rs 7.23 crore (51.1%) with 14.3% of 3,781 activities and a 16.4% ratio. Among ST-majority panchayats the gap is Rs 6.80 crore, Kalimela accounting for Rs 5.90 crore (86.7%) with 59.4% of 1,434 activities and a 23.0% ratio.

Separately, most panchayats show an even spread across fund components, output types, fiscal years, work types and activity statuses, but specific ones break that pattern. Chikilli is uneven across fund components, output types, fiscal years, and both plan- and sanction-based spreads, and is the sole exception in several of those dimensions. Boipariguda is uneven for activity-status spread under both plan and sanction, and shows no clear pattern for lowest-status values; it also shows different lowest-code patterns (Code 101 and Code 103). Laxmipur is uneven for activity-status and type-of-work spreads under both measures. Additional exceptions include Karuabahal, Haldikudar, Itipur, Andhrua, Sharagada, and Kalyansinghpur in code-level and work-type patterns. These concentrations and distribution breaks point to Boipariguda, Chikilli, Laxmipur, Dutimendi, Biswamathpur, and Kalimela as the places behaving differently from the rest in this sample (analysis run 2026-09-11).

### T06 - Which blocks account for the shortfall?

- used 1 of 1 findings, 89 words, 5 sentences, 17.8 words per sentence, 12 figures, 100% of the handed figures, 1 tries

Across the 16-block sample, spending falls Rs 51.96 crore below plan, with no single block dominating the gap. Rangeilunda accounts for the largest share at 17.5% (Rs 9.11 crore below plan), followed by Kalimela at 11.3% (Rs 5.90 crore). The remaining 14 blocks together make up Rs 36.96 crore of the shortfall. Rangeilunda holds 9.2% of the 12,704 activities involved, yet represents 17.5% of the total spending measured against plan. The gap is spread broadly, so reconciliation attention should cover all 16 blocks rather than focusing on one outlier.

### T07 - Where does the gap sit?

- used 15 of 15 findings, 315 words, 10 sentences, 31.5 words per sentence, 55 figures, 38% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20-Gram-Panchayat sample, spending measured against plan is Rs 51.96 crore below plan in costed works alone, spread widely but with repeated hotspots. The gap is not confined to one category: it appears in Uncategorised assets (Rs 18.60 crore), Theme 6 self-sufficient infrastructure (Rs 20.13 crore), Code 101 (Rs 30.97 crore), Code 105 (Rs 15.11 crore), New/Fresh works (Rs 34.36 crore), and Theme 4 water-sufficient village (Rs 13.11 crore). Within these spread patterns, Sharagada, Biswamathpur, Kalimela and Boipariguda carry disproportionate shares—Sharagada holds 18.7% of the Uncategorised gap (Rs 3.49 crore) and 16.7% of Theme 6 (Rs 3.36 crore) despite smaller activity shares; Biswamathpur leads in Code 101 (17.5%, Rs 5.42 crore), New/Fresh (15.8%, Rs 5.43 crore), and the 5,000–10,000 population band (27.5%, Rs 7.23 crore); Kalimela is prominent in Theme 4 (25.5%, Rs 3.34 crore).

Concentration is sharp in specific records. Rural housing shows Rs 2.23 crore below plan, with Boipariguda accounting for 95.7% (Rs 2.13 crore); within Boipariguda itself, rural housing is 44.9% of its local Rs 4.75 crore gap. Theme 8 good governance records Rs 2.41 crore below plan, but 91.3% (Rs 2.20 crore) is tied to 1,681 rows with no scheme recorded, while by asset category Buildings holds 68.6% (Rs 1.66 crore). Similarly, Theme 6’s Rs 20.13 crore gap is 91.9% (Rs 18.51 crore) tied to 4,036 rows lacking a scheme. Distance also matters: Near Gram Panchayats hold 70.2% of activities but 72.8% of the gap (Rs 37.82 crore of Rs 51.96 crore). At district level, Bargarh and Ganjam rank lowest in spending measured against plan across 6 of 7 LSDG themes, with Theme 4 being the exception where Ganjam and Malkangiri are lowest. The pattern points to reconciliation priorities: missing scheme entries in Theme 6 and Theme 8, the rural housing record in Boipariguda, and the repeated large-plan deficits in Sharagada, Biswamathpur and Kalimela across costed, fresh-work and output-type records.

What the officer sees instead:

```
- Within asset category Uncategorised, spending measured against plan totals Rs 18.60 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 18.7% (Rs 3.49 crore below plan), then Boipariguda at 16.8% (Rs 3.13 crore below plan). The remaining 18 together account for Rs 11.98 crore below plan. For size: Sharagada holds 9.5% of the 8,439 activities behind these totals, against 18.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 1.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 16.7% (Rs 3.36 crore below plan), then Biswamathpur at 13.2% (Rs 2.66 crore below plan). The remaining 18 together account for Rs 14.12 crore below plan. For size: Sharagada holds 5.2% of the 4,693 activities behind these totals, against 16.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within output type Code 105, spending measured against plan totals Rs 15.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 27.7% (Rs 4.19 crore below plan), then Kalimela at 11.7% (Rs 1.76 crore below plan). The remaining 18 together account for Rs 9.16 crore below plan. For size: Sharagada holds 9.9% of the 1,207 activities behind these totals, against 27.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 23.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 6 scheme values. It is concentrated: (not recorded) accounts for 91.3% of it (Rs 2.20 crore below plan). The remaining 5 together account for Rs 21.03 lakh below plan. 1,681 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 2.20 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within output type Code 101, spending measured against plan totals Rs 30.97 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 17.5% (Rs 5.42 crore below plan), then Kalimela at 12.7% (Rs 3.94 crore below plan). The remaining 18 together account for Rs 21.61 crore below plan. For size: Biswamathpur holds 5.0% of the 3,618 activities behind these totals, against 17.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 17.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work New/Fresh, spending measured against plan totals Rs 34.36 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 15.8% (Rs 5.43 crore below plan), then Kalimela at 11.5% (Rs 3.95 crore below plan). The remaining 18 together account for Rs 24.98 crore below plan. For size: Biswamathpur holds 4.4% of the 11,047 activities behind these totals, against 15.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 17.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Gram Panchayat Report Card by Year, spending measured against plan totals Rs 51.96 crore below plan across 2 distance bands. It is concentrated: Near accounts for 72.8% of it (Rs 37.82 crore below plan). The one remaining, Far, accounts for Rs 14.14 crore below plan. For size: Near holds 70.2% of the 12,704 activities behind these totals, against 72.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Near is 32.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within population size band 5,000 to 10,000 people, spending measured against plan totals Rs 26.26 crore below plan across 7 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 27.5% (Rs 7.23 crore below plan), then Bheden at 21.3% (Rs 5.60 crore below plan). The remaining 5 together account for Rs 13.44 crore below plan. For size: Biswamathpur holds 11.5% of the 4,695 activities behind these totals, against 27.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending measured against plan totals Rs 4.75 crore below plan across 22 focus area values. It is spread across them without one standing out: the largest is Rural housing at 44.9% (Rs 2.13 crore below plan), then Drinking water at 26.5% (Rs 1.26 crore below plan). The remaining 20 together account for Rs 1.35 crore below plan. For size: Rural housing holds 0.9% of the 647 activities behind these totals, against 44.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rural housing is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costed, spending measured against plan totals Rs 51.96 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 13.9% (Rs 7.23 crore below plan), then Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 18 together account for Rs 38.84 crore below plan. For size: Biswamathpur holds 4.3% of the 5,630 activities behind these totals, against 13.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Boipariguda at 10.1% (Rs 1.32 crore below plan). The remaining 18 together account for Rs 8.45 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 asset category values. It is concentrated: Buildings accounts for 68.6% of it (Rs 1.66 crore below plan). The remaining 4 together account for Rs 75.69 lakh below plan. For size: Buildings holds 7.2% of the 1,748 activities behind these totals, against 68.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 37.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, spending measured against plan totals Rs 20.13 crore below plan across 5 scheme values. It is concentrated: (not recorded) accounts for 91.9% of it (Rs 18.51 crore below plan). The remaining 4 together account for Rs 1.62 crore below plan. 4,036 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 18.51 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most LSDG theme values (6/7), Bargarh and Ganjam are lowest in spending measured against plan among districts. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in spending measured against plan among districts)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### T08 - Break down spending by block

- used 3 of 3 findings, 179 words, 7 sentences, 25.6 words per sentence, 30 figures, 96% of the handed figures, 1 tries

Across the 20-Gram-Panchayat sample, block-level spending totals Rs 25.35 crore spread over 16 blocks, with Bhubaneswar at Rs 3.33 crore (13.1%) and Rangeilunda at Rs 2.73 crore (10.8%); the remaining 14 blocks together account for Rs 19.29 crore. Bhubaneswar also holds 10.4% of the 12,704 activities behind these totals, compared with its 13.1% spending share.

Within Ganjam, spending is Rs 6.00 crore across three blocks: Rangeilunda Rs 2.73 crore (45.5%), Sheragada Rs 1.88 crore (31.3%), and Khallikote Rs 1.39 crore. Rangeilunda accounts for 42.7% of the district’s 2,723 activities, slightly below its 45.5% spending share.

In Bargarh, spending reaches Rs 5.44 crore across three blocks: Barpali Rs 2.64 crore (48.4%), Bheden Rs 1.62 crore (29.7%), and Attabira Rs 1.19 crore. Barpali holds 47.3% of the district’s 3,062 activities, close to but below its 48.4% spending share.

Overall, no single block dominates the full sample, yet within both Ganjam and Bargarh one block carries close to or just under half of district spending with a similarly large, though proportionally smaller, share of activities; these are recorded breakdowns, not mined patterns.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 89 words, 4 sentences, 22.2 words per sentence, 12 figures, 100% of the handed figures, 1 tries

Across the 20-Gram-Panchayat sample, recorded spending totals Rs 25.35 crore spread over 9 districts, with no single district dominating. Ganjam accounts for the largest share at 23.7% (Rs 6.00 crore) and Bargarh follows at 21.5% (Rs 5.44 crore); the remaining 7 districts together make up Rs 13.90 crore. Ganjam also holds 21.4% of the 12,704 activities recorded, compared with its 23.7% of spending, indicating that a district’s spending share broadly tracks its share of activities. This is a breakdown of recorded totals, not an indicator of performance or need.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 337 words, 14 sentences, 24.1 words per sentence, 47 figures, 63% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The shortfall is widespread rather than concentrated in a single Gram Panchayat or district. Across all LSDG theme values, spending measured against plan belongs to every Gram Panchayat with no single one accounting for it. At district level, Bargarh and Ganjam are lowest in spending measured against plan across most themes, with Theme 4 - Water Sufficient Village being the exception, where Ganjam and Malkangiri are lowest.

Within themes and years, patterns differ. Theme 6 - Self-sufficient Infrastructure in Village records Rs 20.13 crore below plan across 20 Gram Panchayats. Here, 4,036 rows carry no sanctioning authority and are counted as (not recorded), accounting for Rs 18.51 crore below plan—91.9% of the Rs 20.15 crore total movement—while 7 other authority values subtract Rs 20.14 crore and 1 adds Rs 96,382. Among the Gram Panchayats in Theme 6, Sharagada accounts for 16.7% (Rs 3.36 crore below plan) and Biswamathpur for 13.2% (Rs 2.66 crore below plan), with the remaining 18 together at Rs 14.12 crore below plan. Sharagada also leads in 2020-2021 with 32.5% (Rs 2.54 crore below plan) of that year’s Rs 7.81 crore shortfall, followed by Biswamathpur at 11.5% (Rs 90.17 lakh).

Other themes show spread with notable peaks. Theme 4 - Water Sufficient Village totals Rs 13.11 crore below plan; Kalimela holds 25.5% (Rs 3.34 crore) and Boipariguda 10.1% (Rs 1.32 crore). In 2025-2026, the total is Rs 11.14 crore below plan, with Bheden at 28.9% (Rs 3.22 crore) and Biswamathpur at 10.0% (Rs 1.11 crore). For Costed activities, the total is Rs 51.96 crore below plan, led by Biswamathpur at 13.9% (Rs 7.23 crore) and Kalimela at 11.3% (Rs 5.90 crore).

One area is sharply concentrated: Rural housing shows Rs 2.23 crore below plan, with Boipariguda accounting for 95.7% (Rs 2.13 crore).

So the driver is mixed: missing sanctioning-authority records dominate Theme 6, specific Gram Panchayats recur across years and themes, and one focus area is almost entirely tied to Boipariguda, with district-level lows in Bargarh and Ganjam across most themes except Theme 4.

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

- used 1 of 1 findings, 66 words, 4 sentences, 16.5 words per sentence, 11 figures, 100% of the handed figures, 1 tries

Tied grant planned totals Rs 10.91 crore across 6 fiscal years and is spread fairly evenly, with no year dominating. The largest share is 2021-2022 at 19.3% (Rs 2.11 crore), only slightly above an even 16.7% split. That year accounts for 11.5% of the 960 activities but 19.3% of the tied grant planned, so its total is larger relative to its activity count. As of 2026-09-11.

### T13 - Tell me about untied grants.

- used 17 of 17 findings, 379 words, 15 sentences, 25.3 words per sentence, 59 figures, 53% of the handed figures, 1 tries

Untied grant planning in the 20-Gram-Panchayat sample totals large, unevenly documented sums. Planned amounts reach Rs 2.73 crore under output Code 103, but Boipariguda alone holds 81.5% (Rs 2.22 crore) while the other 19 Gram Panchayats share Rs 50.42 lakh; in rural housing the concentration is sharper, with Boipariguda accounting for 95.7% (Rs 2.13 crore of Rs 2.23 crore). By contrast, the Basic Grant (untied) component of Rs 8.91 crore is spread across 19 Gram Panchayats, led by Sharagada at 11.4% (Rs 1.02 crore) and Kalimela at 6.8%, and the “Untied” grant-type pool of Rs 16.95 crore is similarly dispersed, with Sharagada at 8.5% and Kalimela at 7.1%. The uncategorised asset category shows Rs 17.92 crore distributed without a single dominant Panchayat—Sharagada 17.8% and Boipariguda 17.2% —while the “Other” tied-or-untied pool of Rs 1.02 crore across eight Panchayats is led by Mendarajpur at 40.5%.

A consistent feature is missing sanctioning-authority records. In 2023-2024, Rs 19.27 crore in untied grants is listed, but 85.5% (Rs 16.48 crore) falls under “(not recorded)” across 4,183 rows; only Biswamathpur (26.2%, Rs 5.05 crore) and Boipariguda (19.9%, Rs 3.84 crore) stand out among the named authorities. The same gap appears in Biswamathpur specifically, where 86.9% (Rs 6.73 crore of Rs 7.75 crore) lacks a recorded authority. For 2025-2026, 79.6% (Rs 8.34 crore of Rs 10.48 crore) is unrecorded, and within LSDG Theme 6—Self-sufficient Infrastructure in Village—62.6% (Rs 18.84 crore of Rs 30.07 crore) is missing authority across 4,036 rows. Even in 2022-2023, where distribution is more even—(not recorded) 41.2%, Sarpanch 31.3%—263 rows still carry no authority. Across all years, Sarpanch is the highest named sanctioning authority for untied grants overall.

Planning patterns are otherwise uniform across Panchayats. Code 101 dominates untied grant planning in 19 of 20 Gram Panchayats, with Boipariguda the sole exception; Code 101 and Code 105 together lead in 19 of 20, except Haldikudar. Theme 6 is the top LSDG theme in 18 of 20 Panchayats, with Boipariguda (Unmapped theme highest) and Kalimela (Theme 4 highest) as exceptions. The beneficiary category “ALL/General public” holds the majority across all social-composition groups. These regularities, combined with the heavy missing-authority concentrations and the sharp Boipariguda/Biswamathpur spikes, suggest records that need reconciliation—particularly for sanction authority, output coding, and Panchayat-level totals—before any spending assessment is finalized.

### T14 - Anything I should be looking at in Ganjam?

- used 7 of 8 findings, 472 words, 22 sentences, 21.5 words per sentence, 77 figures, 68% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (20 of 70): A1, A2, A3, A5, A6, A7, E1, E2, E3, E5, F1, F2, A4, H2, G1, G3, H1, C, C, C

In Ganjam, the scale of planning far outstrips execution and record completeness. The district holds 2,723 planned activities — the 2nd highest among 9 districts, against a median of 1,129 — yet 1,768 of them (64.9%) have no cost attached. Planned cost is Rs 23.85 crore, the highest of 9 districts (median Rs 5.95 crore), but spending is only Rs 6.00 crore, also the highest in absolute terms (median Rs 2.17 crore). That equals 25.2% of plan, the 3rd lowest of 9 (median 35.9%), leaving spending Rs 17.85 crore below plan. The gap is spread across Gram Panchayats: Biswamathpur is Rs 7.23 crore below plan (40.5% of the district gap), Sharagada Rs 4.63 crore (25.9%), with the remaining two together at Rs 6.00 crore. By theme, Theme 6 (Self-sufficient Infrastructure) carries Rs 9.08 crore of that gap (50.9%), with the other six themes together at Rs 8.77 crore.

Execution status is heavily stalled. There are 399 works marked ongoing, the most of 9 districts (median 181); none are marked completed; and 66 are marked abandoned carrying Rs 1.91 crore in planned cost, of which 20 were planned in 2020-2021. Sharagada alone accounts for Rs 1.19 crore (62.1%) of that abandoned-plan value. Among older works, 183 planned in 2022-2023 or earlier remain ongoing with Rs 3.66 crore planned and Rs 3.27 crore already spent (89.2%).

Sanctions and approvals are limited relative to the plan. Only 358 activities have an administrative approval on file; 358 have technical approval. Sanctioned amounts reach Rs 6.30 crore (highest of 9, median Rs 2.33 crore), spread across blocks with Rangeilunda at Rs 3.56 crore (56.5%) and Sheragada at Rs 2.74 crore (43.5%), while Khallikote shows Rs 0. Of spending linked to planned activity — Rs 5.65 crore — Rangeilunda accounts for Rs 2.57 crore (45.5%), Sheragada Rs 1.78 crore (31.4%), and Khallikote Rs 1.30 crore. Overall, spending is Rs 1.68 crore below sanction, with Sharagada contributing Rs 85.77 lakh (51.0%).

Record gaps persist in costs, themes and payments. Activities without a cost total 1,768, spread with Sharagada at 722 (40.8%), Mendarajpur at 421 (23.8%), and the rest 625. Theme mapping is missing for 177 activities (Rs 67.80 lakh). The cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out, but only 35.4% of payments are linked to a planned activity (median 47.0%). Additionally, 76 activities show an approval cost with no approval record on file. Several sectors — water conservation (31 activities, Rs 1.12 crore planned), agriculture (99 activities, Rs 23.00 lakh planned), and others — show zero spending despite being planned. Given these overlaps of missing costs, missing approvals, stalled works, low plan-to-spend ratios and weak payment linkage, attention should focus on reconciling records in Sharagada and Rangeilunda, clearing the backlog of 399 ongoing and 66 abandoned works, and linking cashbook outflows to planned activities.

What the officer sees instead:

```
Ganjam district
- Ganjam district has 2,723 planned activities, the 2nd most of 9 districts. The middle value for these 9 is 1,129.
- 1,768 of them (64.9%) have no cost attached.
- Its planned cost is Rs 23.85 crore, the highest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 6.00 crore on planned activities, the highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 25.2% of the planned cost, the 3rd lowest of 9 districts. The middle value is 35.9%.
- Spending is Rs 17.85 crore below plan.
- 399 works are marked ongoing, the most of 9 districts. The middle value is 181.
- No works are marked completed.
- 66 works are marked abandoned, with Rs 1.91 crore planned on them. 20 of them were planned in 2020-2021.
- 183 works planned in 2022-2023 or earlier are still marked ongoing. Rs 3.27 crore of their Rs 3.66 crore planned cost has been spent (89.2%).
- 358 of the 2,723 activities (13.1%) have an administrative approval on file, the 2nd most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 358 activities have a technical approval on file.
- Rs 6.30 crore has been sanctioned for the activities with an approval on file, the highest of 9 districts. The middle value is Rs 2.33 crore.
- 177 activities have no LSDG theme mapped; their planned cost is Rs 67.80 lakh.
- Its cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out.
- 35.4% of the payments are linked to a planned activity, the 4th lowest of 9 districts. The middle value is 47.0%.
- 76 activities have an approval cost recorded with no approval record.
- Water Conservation: 31 activities and Rs 1.12 crore planned, with nothing spent.
- Agriculture: 99 activities and Rs 23.00 lakh planned, with nothing spent.
- Social forestry and farm forestry: 7 activities and Rs 3.00 lakh planned, with nothing spent.

- Within district Ganjam, spending measured against plan totals Rs 17.85 crore below plan across 4 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 40.5% (Rs 7.23 crore below plan), then Sharagada at 25.9% (Rs 4.63 crore below plan). The remaining 2 together account for Rs 6.00 crore below plan. For size: Biswamathpur holds 19.8% of the 2,723 activities behind these totals, against 40.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 16.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, planned money on abandoned works totals Rs 1.91 crore across 4 Gram Panchayats. It is concentrated: Sharagada accounts for 62.1% of it (Rs 1.19 crore). The remaining 3 together account for Rs 72.47 lakh. For size: Sharagada holds 33.8% of the 2,723 activities behind these totals, against 62.1% of planned money on abandoned works -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, activities planned without a cost totals 1,768 activities across 4 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 40.8% (722 activities), then Mendarajpur at 23.8% (421 activities). The remaining 2 together account for 625 activities. For size: Sharagada holds 33.8% of the 2,723 activities behind these totals, against 40.8% of activities planned without a cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, sanctioned amount totals Rs 6.30 crore across 3 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 56.5% (Rs 3.56 crore), then Sheragada at 43.5% (Rs 2.74 crore). The one remaining, Khallikote, accounts for Rs 0. For size: Rangeilunda holds 42.7% of the 2,723 activities behind these totals, against 56.5% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, spending linked to a planned activity totals Rs 5.65 crore across 3 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 45.5% (Rs 2.57 crore), then Sheragada at 31.4% (Rs 1.78 crore). The one remaining, Khallikote, accounts for Rs 1.30 crore. For size: Rangeilunda holds 52.9% of the 1,786 vouchers behind these totals, against 45.5% of spending linked to a planned activity -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, spending measured against sanction totals Rs 1.68 crore below sanction across 4 Gram Panchayats. It is concentrated: Sharagada accounts for 51.0% of it (Rs 85.77 lakh below sanction). The remaining 3 together account for Rs 82.57 lakh below sanction. For size: Sharagada holds 33.8% of the 2,723 activities behind these totals, against 51.0% of spending measured against sanction -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, spending measured against plan totals Rs 17.85 crore below plan across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 50.9% of it (Rs 9.08 crore below plan). The remaining 6 together account for Rs 8.77 crore below plan. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 38.1% of the 2,723 activities behind these totals, against 50.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Theme 6 - Self-sufficient Infrastructure in Village is 23.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, spending measured against plan totals Rs 17.85 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2023-2024 at 36.1% (Rs 6.44 crore below plan), then 2020-2021 at 25.3% (Rs 4.52 crore below plan). The remaining 4 together account for Rs 6.88 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T15 - What is the position on abandoned works?

- used 20 of 20 findings, 466 words, 13 sentences, 35.8 words per sentence, 88 figures, 64% of the handed figures, 1 tries

Abandoned works in the 20-Gram-Panchayat sample carry substantial planned outlays, with the picture varying by theme, work type, location, and record completeness. Under LSDG Theme 8 – Village with Good Governance, planned money on abandoned works totals Rs 42.00 lakh across 6 fiscal years, heavily concentrated in 2021-2022 at 63.6% (Rs 26.72 lakh), with the remaining five years together at Rs 15.28 lakh; across 9 districts, Bargarh holds 55.0% (Rs 23.11 lakh) and Rayagada 28.3% (Rs 11.89 lakh); and Bargarh records the highest such planned money among districts overall. Within Theme 6 – Self-sufficient Infrastructure in Village, the total is Rs 2.30 crore, with Sharagada at 33.8% (Rs 77.65 lakh) and Kalyansinghpur at 11.2% (Rs 25.81 lakh). Theme 5 – Clean and Green Village shows Rs 1.87 crore, led by Bheden at 17.4% (Rs 32.54 lakh) and Sharagada at 10.8% (Rs 20.12 lakh). Theme 3 – Child Friendly Village records Rs 11.40 lakh across 9 districts, with Bargarh at 59.2% (Rs 6.75 lakh).

By work type, New/Fresh totals Rs 3.07 crore across 20 Gram Panchayats, with Bheden at 23.6% (Rs 72.52 lakh) and Bandhpali at 16.9% (Rs 51.89 lakh); Maintenance totals Rs 2.56 crore, with Sharagada at 43.1% (Rs 1.10 crore); Upgradation totals Rs 38.49 lakh across 17 Gram Panchayats, with Chikilli at 47.1% (Rs 18.14 lakh) and Hirlipali at 40.3% (Rs 15.50 lakh). By focus area, Maintenance of community system totals Rs 87.77 lakh, heavily concentrated in Sharagada at 63.9% (Rs 56.07 lakh); Roads total Rs 51.85 lakh, led by Bheden at 30.5% (Rs 15.82 lakh) and Kalyansinghpur at 21.2% (Rs 11.00 lakh).

Activity-status records show WORK ABANDONED at Rs 5.85 crore across 18 Gram Panchayats, with Sharagada at 20.3% (Rs 1.19 crore) and Bheden at 15.0% (Rs 87.81 lakh); WORK ONGOING also carries Rs 25.45 lakh, led by Kalyansinghpur at 42.5% (Rs 10.81 lakh) and Bandhpali at 37.9% (Rs 9.64 lakh).

Sanctioning-authority records reveal significant gaps and concentration: for Theme 8, (not recorded) accounts for 69.3% (Rs 29.11 lakh) across 1,681 rows with no authority on file; under Sarpanch, Sharagada alone holds 83.4% (Rs 67.09 lakh) of Rs 80.44 lakh across 17 Gram Panchayats.

Broader patterns across the sample show Code 101 dominates abandoned activities in 17 of 20 Gram Panchayats (exceptions: Andhrua, Boipariguda, Laxmipur), in 8 of 9 districts (exception: Koraput), and in 5 of 6 fiscal years (2022-2023 excepted, where Code 105 is highest). By work type, New/Fresh has the highest abandoned activities in 5 of 6 years, with 2022-2023 being the exception where Maintenance is highest. By focus area, Sanitation has the highest abandoned activities in 7 of 9 districts, except in Koraput and Kandhamal. The analysis was run as of 2026-09-11; these concentrations in specific panchayats, districts, years, and missing authority fields warrant targeted reconciliation rather than inference of cause.

### TWO-01 - Compare Kalimela and Bheden

- used 7 of 8 findings, 280 words, 10 sentences, 28.0 words per sentence, 51 figures, 68% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A2, A3, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

Kalimela and Bheden are the two largest blocks in the panchayat bhawan No group and show the same broad pattern: high planning volumes paired with very low execution against plan.

Kalimela records 852 planned activities (5th of 16, median 712) and Bheden 838 (6th); within the group they account for 852 and 838 of 3,721 activities, about 22.9% and 22.5% respectively. Cost attachment is weak in both: 392 activities (46.0%) in Kalimela and 466 (55.6%) in Bheden have no cost. Planned costs are the 2nd and 3rd highest at Rs 7.65 crore and Rs 7.22 crore, against a median of Rs 4.48 crore; together they make up 33.4% and 31.5% of the group’s Rs 22.92 crore plan. Sanctioned amounts stand at Rs 2.08 crore and Rs 1.76 crore, or 23.4% and 19.8% of the group’s Rs 8.88 crore. Actual spending is Rs 1.76 crore and Rs 1.62 crore, representing 24.2% and 20.2% of the group’s general-component spending of Rs 8.53 crore, and 22.9% and 21.1% of total spending of Rs 7.68 crore.

Both blocks convert little of their plans into outlays: spending is 23.0% and 22.4% of planned cost, the 4th and 2nd lowest of 16, well below the 36.6% median. The shortfalls are Rs 5.90 crore and Rs 5.60 crore below plan, together comprising 38.7% and 36.7% of the group’s Rs 15.24 crore gap. Within the group, Kalimela also reports the largest population share at 10,681 people (31.0%) against Bheden’s 9,005 (26.1%).

In short, both blocks dominate planning, sanctions, and unspent balances in the sample, with Bheden showing the larger share of activities lacking costs and the lower spend-to-plan ratio; neither displays execution in line with its plan scale.

What the officer sees instead:

```
This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- 392 of them (46.0%) have no cost attached.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.

Bheden block
- Bheden block has 838 planned activities, the 6th most of 16 blocks. The middle value for these 16 is 712.
- 466 of them (55.6%) have no cost attached.
- Its planned cost is Rs 7.22 crore, the 3rd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 1.76 crore has been sanctioned for the activities with an approval on file, the 7th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.62 crore on planned activities, the 7th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.4% of the planned cost, the 2nd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.60 crore below plan.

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

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 327 words, 15 sentences, 21.8 words per sentence, 46 figures, 78% of the handed figures, 1 tries
- place facts used (14 of 14): A5, A5, A1, A2, A3, A4, A6, A7, A1, A2, A3, A4, A6, A7

Chikilli and Hirlipali both sit near the sample median for spending—Chikilli at Rs 1.39 crore (9th of 20) and Hirlipali at Rs 1.19 crore (7th lowest), with the median at Rs 1.28 crore. Yet their planning and sanction profiles differ sharply.

Chikilli lists 640 planned activities (9th, median 602.5), with 51.4% (329) carrying no cost. Its planned cost is Rs 5.51 crore, the 6th highest, well above the Rs 3.10 crore median, but nothing is sanctioned on record. This aligns with wider patterns: across all fiscal years it records the lowest sanctioned amount, the lowest proposed cost at sanction, and in 5 of 6 years the lowest activities with both technical and administrative approvals (except 2023-2024, with no clear pattern). Consequently, spending equals only 25.2% of plan—6th lowest, versus a 42.0% median—leaving Rs 4.12 crore below plan. Within its themes, general-component spending totals Rs 1.63 crore, led by Theme 6 at 46.9% (Rs 76.32 lakh) and Theme 5 at 19.2% (Rs 31.28 lakh). Notably, Chikilli is the only Gram Panchayat where spending against plan and spending against sanction are not spread evenly across fund components.

Hirlipali plans 777 activities (5th most), but 72.5% (563) have no cost attached—far higher than Chikilli. Its planned cost is Rs 2.46 crore, below the median. Unlike Chikilli, it shows Rs 1.25 crore sanctioned (8th lowest, median Rs 1.37 crore). Spending reaches 48.3% of plan—7th highest—so the gap is Rs 1.27 crore below plan. Theme totals come to Rs 1.30 crore, with Theme 6 at 33.7% (Rs 43.89 lakh) and Theme 4 at 32.0% (Rs 41.67 lakh).

In short: Chikilli carries a high-cost plan with virtually no sanction record and the lowest approval metrics in the sample, producing a wide plan-spend gap and uneven component distribution; Hirlipali has more activities, far more missing cost records, a smaller plan, some sanctioned funds, and spending closer to its plan. Both warrant reconciliation—Chikilli on sanctions and approvals, Hirlipali on missing activity costs and sanction-to-plan alignment.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 357 words, 13 sentences, 27.5 words per sentence, 51 figures, 66% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A4, A5, A5, A6, A6, A7, A7

In the 20-Gram-Panchayat sample, Khordha and Cuttack show similar record gaps but different execution profiles. Khordha lists 1,316 planned activities versus Cuttack’s 1,104; about 41.5% in Khordha and 42.1% in Cuttack carry no attached cost. Planned cost is Rs 5.95 crore in Khordha (mid-rank among nine districts) against Rs 5.35 crore in Cuttack (fourth-lowest). Sanctions with approvals on file reach Rs 4.06 crore in Khordha versus Rs 2.33 crore in Cuttack, and actual spending on planned activities is Rs 3.33 crore versus Rs 2.17 crore.

Relative to plan, Khordha’s spending equals 55.9%—the highest of the nine districts—while Cuttack is at 40.5%. Both remain well below plan: Khordha by Rs 2.63 crore, Cuttack by Rs 3.18 crore. Within Cuttack’s two Gram Panchayats, the Rs 2.17 crore spend splits 57.1% to Dadhapatna (Rs 1.24 crore) and 42.9% to Govindapur (Rs 92.85 lakh); the Rs 3.18 crore plan gap divides 65.3% to Govindapur (Rs 2.07 crore) and 34.7% to Dadhapatna (Rs 1.10 crore), with Govindapur at about 30.9% in ratio terms. Planned cost in Cuttack totals Rs 5.35 crore, led by Govindapur at 56.2% (Rs 3.00 crore); spending linked to planned activities is Rs 2.07 crore, with Dadhapatna at 58.3% (Rs 1.20 crore).

Within Khordha’s three Gram Panchayats, spending of Rs 3.33 crore is spread across Andhrua (44.7%, Rs 1.49 crore), Barimunda (32.3%, Rs 1.08 crore), and Itipur (Rs 76.58 lakh); the Rs 2.63 crore gap below plan is led by Andhrua at 38.9% (Rs 1.02 crore) and Itipur at 34.7% (Rs 90.99 lakh), with Barimunda at Rs 69.45 lakh and Andhrua at about 59.3% in ratio terms. Planned cost of Rs 5.95 crore is led by Andhrua at 42.1% (Rs 2.51 crore), and spending linked to planned activities is Rs 3.26 crore, with Andhrua at 45.5% (Rs 1.49 crore). These internal splits are parts summing to whole-district totals, not mined drivers.

Overall, Khordha records higher sanctions and a stronger spending-to-plan rate despite a sizable gap; Cuttack shows a larger absolute shortfall with spending spread across its Gram Panchayats. Both districts warrant reconciliation of the many activities lacking cost figures and the consistent plan-to-spend differences at the Gram Panchayat level.

### VAG-02 - What should I raise at the next review meeting?

- used 16 of 16 findings, 451 words, 17 sentences, 26.5 words per sentence, 66 figures, 55% of the handed figures, 2 tries

Across the 20-Gram-Panchayat sample, spending measured against plan falls well below plan in multiple LSDG themes and in rural housing, but the sharper concern is record completeness: missing scheme and sanctioning-authority entries dominate the largest gaps.

Theme 6 – Self-sufficient Infrastructure in Village – records the widest gap at Rs 20.13 crore below plan across 8 focus areas and 16 blocks, spread without one block dominating, though Sheragada accounts for 16.7% (Rs 3.36 crore) and Rangeilunda 15.4% (Rs 3.11 crore). Within it, Maintenance of community system holds 35.4% (Rs 7.12 crore). At Gram Panchayat Sharagada, Maintenance of community system alone is 59.3% of a Rs 4.63 crore gap (Rs 2.74 crore) across 22 focus areas. Crucially, 4,036 rows carry no scheme on file; these (not recorded) entries account for 91.9% of the Theme 6 gap (Rs 18.51 crore).

Theme 8 – Village with Good Governance – shows Rs 2.41 crore below plan across 16 blocks, spread mainly across Bheden at 24.8% (Rs 59.78 lakh) and Kalimela at 15.5% (Rs 37.29 lakh). Concentration is sharp by asset category: Buildings accounts for 68.6% (Rs 1.66 crore) across 5 categories, and Public Works for 87.1% (Rs 2.10 crore) across 2 activity types. By sanctioning authority, (not recorded) accounts for 91.3% (Rs 2.20 crore) with 1,681 rows missing that field.

Theme 3 – Child Friendly Village – is Rs 2.67 crore below plan; Rangeilunda block carries 50.3% (Rs 1.34 crore), and at district level Ganjam carries 63.8% (Rs 1.71 crore). Theme 5 – Clean and Green Village – is Rs 8.62 crore below plan, with Rangeilunda at 27.4% (Rs 2.36 crore) and Bheden at 10.9% (Rs 93.73 lakh). Theme 4 – Water Sufficient Village – totals Rs 13.11 crore below plan across 20 Gram Panchayats, led by Kalimela at 25.5% (Rs 3.34 crore) and Boipariguda at 10.1% (Rs 1.32 crore). Rural housing separately shows Rs 2.23 crore below plan, with Boipariguda at 95.7% (Rs 2.13 crore).

Cross-cutting patterns reinforce geographic consistency: Bargarh and Ganjam rank lowest in spending measured against plan across 6 of 7 LSDG themes, with Theme 4 being the exception where Ganjam and Malkangiri are lowest. Drinking water and Sanitation are the lowest across all social composition groups. Planning priorities also cluster: Theme 6 holds the highest untied grant planned in 18 of 20 Gram Panchayats, except Boipariguda and Kalimela.

For the review: prioritize reconciling the missing scheme records (4,036 rows) and missing sanctioning authorities (1,681 rows); verify the large Theme 6 maintenance and rural-housing gaps in Sharagada, Rangeilunda, and Boipariguda; and check whether Bheden, Kalimela, and Ganjam’s consistently low ratios reflect recording delays rather than execution alone. No causal attribution is supported; the pattern points to reconciliation needs, not root cause.

### VAG-03 - Where is the biggest problem?

- used 10 of 10 findings, 268 words, 5 sentences, 53.6 words per sentence, 39 figures, 42% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The largest spending-measured-against-plan shortfalls are in office internet and computer Not ready (Rs 27.80 crore across 10 Gram Panchayats, spread mainly across Kalimela at Rs 5.90 crore and Bheden at Rs 5.60 crore), Theme 6 Self-sufficient Infrastructure (Rs 20.13 crore, spread at GP level with Sharagada at Rs 3.36 crore and Biswamathpur at Rs 2.66 crore, and at block level with Sheragada at Rs 3.36 crore and Rangeilunda at Rs 3.11 crore), Theme 4 Water Sufficient Village (Rs 13.11 crore, led by Kalimela at Rs 3.34 crore and Boipariguda at Rs 1.32 crore), distance to a bus stop Far (Rs 14.14 crore across 6 Gram Panchayats, with Biswamathpur alone at Rs 7.23 crore), and Theme 5 Clean and Green Village (Rs 8.62 crore across 16 blocks, led by Rangeilunda at Rs 2.36 crore). Concentration is sharpest in Rural housing, where Boipariguda holds 95.7% of a Rs 2.23-crore gap (Rs 2.13 crore) despite 2.0% of activities; in Theme 3 Child Friendly Village, Rangeilunda holds 50.3% of a Rs 2.67-crore block-level gap (Rs 1.34 crore); and in bus-stop distance, Biswamathpur holds 51.1%. Abandoned-works planning under Theme 8 totals Rs 42.00 lakh, spread without dominance (Kalyansinghpur Rs 11.89 lakh, Bheden Rs 11.83 lakh). At district level, Bargarh and Ganjam rank lowest in spending measured against plan across 6 of 7 LSDG themes; the exception is Theme 4, where Ganjam and Malkangiri are lowest. No causal link is established; the pattern points to reconciling records in Kalimela, Bheden, Boipariguda, Rangeilunda, Biswamathpur, and in Bargarh and Ganjam districts, with particular scrutiny on the Rs 27.80-crore office-readiness gap and the Rs 20.13-crore infrastructure gap.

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

- used 10 of 10 findings, 409 words, 11 sentences, 37.2 words per sentence, 76 figures, 93% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20-Gram-Panchayat sample, spending linked to planned activity totals Rs 24.00 crore over 72 months and is spread without one dominant month: the largest are 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh), with the remaining 70 months together accounting for Rs 21.95 crore. By quarter, the same Rs 24.00 crore is spread across 24 quarters, led by 2026-Q1 at 8.3% (Rs 1.99 crore) and 2025-Q1 at 8.0% (Rs 1.92 crore), with the other 22 quarters together at Rs 20.08 crore. So at aggregate level flows are relatively steady, not sharply burst-driven, though quarter-start months show slight concentration.

That said, patterns vary by level and year. In Gram Panchayat Andhrua, Rs 1.49 crore across 24 quarters concentrates in 2026-Q1 at 18.8% (Rs 27.88 lakh) and 2025-Q1 at 17.6% (Rs 26.11 lakh), leaving Rs 94.56 lakh across the remaining 22 quarters. Fiscal 2023-2024 shows Rs 3.66 crore spread over 12 months with 2024-02 at 15.3% (Rs 55.84 lakh) and 2024-03 at 10.6% (Rs 38.88 lakh), while 2020-2021 is sharply back-loaded: Rs 42.43 lakh total, with 2021-02 at 50.9% (Rs 21.59 lakh) and 2021-03 at 33.2% (Rs 14.08 lakh), leaving only Rs 6.76 lakh for the other 10 months.

Other measures point to calendar-linked spikes rather than smooth flow: across 6 of 9 measures there are outliers at 2025-03 and 2026-03 by month, except that spending linked to planned activity has its outlier at 2022-01 (above), sanction records at 2022-09 and 2025-08, and sanctioned amount follows a different pattern. By quarter, 8 of 9 measures show an outlier at 2026-Q1 (above), with spending linked to planned activity again different; separately, 5 of 9 measures show an outlier at 2021-Q1 (above), with payment vouchers, spending linked to planned activity, sanction records, and one other showing different patterns. Cashbook payouts also show a seasonal pattern (PERIOD_12) by month and quarter across most measures, though not by fiscal year, and this seasonality holds across three of four population-size bands except 10,000 and above.

Overall, the sample does not show uniform year-end bursts everywhere; aggregate spending is dispersed, but quarter-start months—especially Q1—recur as elevated points across many measures, specific years like 2020-2021 and certain GPs like Andhrua show heavy late-period loading, and cashbook flows carry a 12-period seasonal signal. Officials should check whether Q1 peaks and the 2020-2021 back-loading reflect planning or payment-timing practices rather than underlying need, and reconcile records where outlier months diverge from the spending-linked pattern.

What the officer sees instead:

```
- Within the whole of Monthly Money Flows by Gram Panchayat, spending linked to a planned activity totals Rs 24.00 crore across 72 calendar months. It is spread across them without one standing out: the largest is 2025-03 at 4.4% (Rs 1.05 crore), then 2026-03 at 4.2% (Rs 99.60 lakh). The remaining 70 together account for Rs 21.95 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, spending linked to a planned activity totals Rs 24.00 crore across 24 calendar quarters. It is spread across them without one standing out: the largest is 2026-Q1 at 8.3% (Rs 1.99 crore), then 2025-Q1 at 8.0% (Rs 1.92 crore). The remaining 22 together account for Rs 20.08 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Andhrua, spending linked to a planned activity totals Rs 1.49 crore across 24 calendar quarters. It is spread across them without one standing out: the largest is 2026-Q1 at 18.8% (Rs 27.88 lakh), then 2025-Q1 at 17.6% (Rs 26.11 lakh). The remaining 22 together account for Rs 94.56 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2023-2024, spending linked to a planned activity totals Rs 3.66 crore across 12 calendar months. It is spread across them without one standing out: the largest is 2024-02 at 15.3% (Rs 55.84 lakh), then 2024-03 at 10.6% (Rs 38.88 lakh). The remaining 10 together account for Rs 2.71 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh across 12 calendar months. It is spread across them without one standing out: the largest is 2021-02 at 50.9% (Rs 21.59 lakh), then 2021-03 at 33.2% (Rs 14.08 lakh). The remaining 10 together account for Rs 6.76 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most measures (6/9), several measures has outliers at 2025-03, 2026-03 in calendar month. Exception: spending linked to a planned activity (several measures has an outlier at 2022-01 (above) in calendar month); sanction records (several measures has outliers at 2022-09, 2025-08 in calendar month); sanctioned amount (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most measures (8/9), several measures has an outlier at 2026-Q1 (above) in calendar quarter. Exception: spending linked to a planned activity (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most time unit (month, quarter or fiscal year) values (2/3), cashbook money paid out shows seasonal pattern (PERIOD_12) over several measures. Exception: fiscal year (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most measures (5/9), several measures has an outlier at 2021-Q1 (above) in calendar quarter. Exceptions: payment vouchers (no clear pattern); spending linked to a planned activity (different pattern); sanction records (different pattern) and 1 others
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most population size bands (3/4), cashbook money paid out shows seasonal pattern (PERIOD_12) over calendar month. Exception: 10,000 people and above (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### VAG-06 - Anything worth my attention this quarter?

- used 11 of 11 findings, 340 words, 13 sentences, 26.2 words per sentence, 57 figures, 62% of the handed figures, 1 tries

Plan-to-spending gaps are widespread and heavily concentrated, with serious record-completion issues in governance-related activities. Theme 6 Self-sufficient Infrastructure shows the largest gap at Rs 20.13 crore below plan across 16 blocks, led by Sheragada (Rs 3.36 crore, 16.7%) and Rangeilunda (Rs 3.11 crore, 15.4%). Theme 5 Clean and Green Village is Rs 8.62 crore below plan across 20 Gram Panchayats, with Biswamathpur at Rs 2.15 crore (25.0%). Theme 3 Child Friendly Village is Rs 2.67 crore below plan across 9 districts, but Ganjam alone carries Rs 1.71 crore (63.8%) despite holding only 28.6% of activities. In Rural housing, Boipariguda accounts for Rs 2.13 crore (95.7%) of a Rs 2.23 crore gap across 20 Gram Panchayats with just 2.0% of activities; within Boipariguda itself, the total gap is Rs 4.75 crore, split mainly between Rural housing (Rs 2.13 crore, 44.9%) and Drinking water (Rs 1.26 crore, 26.5%).

Theme 8 Village with Good Governance also records Rs 2.41 crore below plan, with Buildings at Rs 1.66 crore (68.6%) despite only 7.2% of activities. More critically, 1,681 rows lack a sanctioning authority on file—counted as (not recorded)—and these alone account for Rs 2.20 crore (91.3%) of that theme’s gap. This points to reconciliation priorities: verify missing sanction records and reconcile Boipariguda’s housing and water entries, alongside Ganjam’s child-friendly allocations.

Quarterly flows total Rs 24.00 crore across 24 quarters, spread relatively evenly with 2026-Q1 at Rs 1.99 crore (8.3%) and 2025-Q1 at Rs 1.92 crore (8.0%). Most districts (6 of 9) show increasing spending linked to planned activity over calendar quarters, except Bargarh, Koraput, and Cuttack. Most measures (8 of 9) show an outlier at 2026-Q1 (above), though spending linked to a planned activity does not.

At the district comparison level, Bargarh and Ganjam rank lowest in spending measured against plan across 6 of 7 LSDG themes; the exception is Theme 4 Water Sufficient Village, where Ganjam and Malkangiri are the lowest. Attention should focus on reconciling missing governance sanctions, investigating Boipariguda’s disproportionate housing gap, and questioning Ganjam’s repeated under-spending across themes—as of 2026-09-11.
