# Writer test: inkling-none

Run 2026-11-25T12:11:34 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | thinkingmachines/inkling |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 26 |
| Answers lost (plain sentences shown instead) | 24 (11 on 1_ids_known, 23 on 2_numerals_cited) |
| Passed on the first try | 13 |
| Writer calls | 87 |
| Seconds per answer, middle | 15.3 |
| Findings used, of those handed (middle) | 8.5 of 8.5 |
| Words per answer, middle | 460.5 |
| Words per answer, most | 1222 |
| Sentences per answer, middle | 14.0 |
| Words per sentence, middle | 35.5 |
| Sentences over 25 words | 62% |
| Figures per answer, middle | 77.0 |
| Figures per sentence, middle | 5.6 |
| Sentences with more than 2 figures | 71% |
| Share of the handed figures that appear, middle | 80% |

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

- used 7 of 8 findings, 907 words, 17 sentences, 53.4 words per sentence, 189 figures, 71% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (59 of 61): I1, I2, I3, A1, A2, A3, D, A4, F1, F2, D, A5, A6, A7, B, B, B, B, B, B, CT, CT, CT, CT, CT, CT, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, DS, DS, G1, G3, E1, E2, E3, E5, E4

Biswamathpur Gram Panchayat reports a population of 7,379 and 1,850 households, classed as Mixed and far from a bus stop. Among 20 Gram Panchayats, its 540 planned activities are the 6th fewest, against a middle value of 602.5; 296 of them (54.8%) carry no cost. Its planned cost is Rs 8.65 crore, the highest of the 20 and well above the Rs 3.10 crore middle value, composed of 89.6% untied grant (Rs 7.75 crore) and 10.4% tied grant (Rs 89.99 lakh). Of activities with approvals, Rs 1.84 crore is sanctioned, 4th highest, with the middle at Rs 1.37 crore; approvals on file are 126 for administrative and 126 for technical purposes, with the engineer having 76, the Gram Panchayat 49, and another 12. Actual spending on planned activities is Rs 1.42 crore, 6th highest against a middle of Rs 1.28 crore, which is 16.4% of the planned cost—the lowest of the 20, with the middle at 42.0%—leaving Rs 7.23 crore below plan.

That gap is overwhelmingly tied to 2023-2024, which holds 39.6% of the 540 activities but 68.6% of the Rs 7.23 crore shortfall (Rs 4.96 crore below plan); that same year lists 214 activities, 125 with no cost, Rs 5.16 crore planned, and only Rs 20.69 lakh spent—4.0% of plan. The other years are far closer to plan: 2021-2022 (Rs 38.19 lakh planned, Rs 25.94 lakh spent, 67.9%); 2022-2023 (Rs 33.06 lakh planned, Rs 26.60 lakh spent, 80.5%); 2024-2025 (Rs 29.75 lakh planned, Rs 22.36 lakh spent, 75.1%); 2020-2021 (Rs 1.18 crore planned, Rs 28.07 lakh spent, 23.7%); and 2025-2026 (Rs 1.29 crore planned, Rs 18.12 lakh spent, 14.0%). The Rs 7.23 crore gap is also 99.9% in Public Works (Rs 7.22 crore) versus Rs 93,200 in Beneficiary Oriented Programmes; 414 rows carry no scheme on file and are recorded as (not recorded), accounting for Rs 6.81 crore of the gap. By theme, Theme 6 - Self-sufficient Infrastructure in Village carries 222 activities, Rs 3.31 crore planned, and Rs 65.64 lakh spent; Theme 5 - Clean and Green Village, 65 activities, Rs 2.42 crore planned, Rs 26.79 lakh spent; Theme 4 - Water Sufficient Village, 57 activities, Rs 1.55 crore planned, Rs 32.28 lakh spent; Theme 3 - Child Friendly Village, 76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent; Theme 8 - Village with Good Governance, 50 activities, Rs 20.24 lakh planned, Rs 6.46 lakh spent; and 41 unmapped activities total Rs 5.59 lakh planned and Rs 3.86 lakh spent; Theme 1 - Poverty Free and Enhanced Livelihoods Village shows Rs 100 planned and nothing spent. At the sector level, Sanitation (63 activities, Rs 2.37 crore planned, Rs 26.79 lakh spent); Women and child development (76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent); Drinking water (47 activities, Rs 94.36 lakh planned, Rs 32.28 lakh spent); Social welfare (33 activities, Rs 94.02 lakh planned, Rs 10.13 lakh spent); Roads (17 activities, Rs 73.21 lakh planned, Rs 6.86 lakh spent); Water Conservation (10 activities, Rs 61.00 lakh planned, nothing spent); Health (69 activities, Rs 57.03 lakh planned, Rs 4.20 lakh spent); Land improvement (6 activities, Rs 50.00 lakh planned, nothing spent); Education (44 activities, Rs 41.34 lakh planned, Rs 37.16 lakh spent); Maintenance of community system (39 activities, Rs 15.19 lakh planned, Rs 6.83 lakh spent); Poverty allevation programme (46 activities, Rs 13.55 lakh planned, nothing spent); GP Office Infrastructure (4 activities, Rs 6.68 lakh planned, Rs 6.46 lakh spent); Administrative & Technical Support (9 activities, Rs 5.59 lakh planned, Rs 3.86 lakh spent); Non-conventional energy sources (2 activities, Rs 4.60 lakh planned, nothing spent); Rural electrification (14 activities, Rs 50,000 planned, Rs 46,348 spent); Agriculture (25 activities, Rs 100 planned, nothing spent); and Animal husbandry, Fuel and fodder, Khadi, Public distribution system, Rural housing, Social forestry and farm forestry, Technical training and vocational education, and Welfare of the weaker sections all have no planned cost and nothing spent.

Sanction-linked records show 97 approvals under XV Finance Commission (Rs 1.35 crore sanctioned) and 29 under 5TH STATE FINANCE COMMISSION (Rs 48.86 lakh sanctioned); spending measured against sanction is Rs 42.13 lakh below across 6 years without a single dominant year, with 2020-2021 (26.5%, Rs 11.14 lakh below) and 2025-2026 (24.5%, Rs 10.32 lakh below) the largest shares. Total spending across years is Rs 1.42 crore, spread without one year standing out: 2020-2021 19.8% (Rs 28.07 lakh), 2022-2023 18.8% (Rs 26.60 lakh), and the remaining four together Rs 87.12 lakh. Spending linked to a planned activity is Rs 1.35 crore, led by 2025-2026 (33.6%, Rs 45.20 lakh) and 2022-2023 (25.4%, Rs 34.17 lakh); voucher-linked spending is Rs 1.42 crore entirely in Public Works. The cashbook records Rs 4.15 crore received and Rs 4.39 crore paid out; 32.3% of payments are linked to a planned activity, 7th lowest of the 20 against a 42.2% middle value. Work status shows 118 works marked ongoing, 7th most of 20 with middle 95.5; none are marked completed; 14 are marked abandoned, with Rs 20.41 lakh planned, 7 of them planned in 2020-2021; 46 works planned in 2022-2023 or earlier remain ongoing, with Rs 80.61 lakh of Rs 84.81 lakh planned cost spent (95.1%). Photo evidence covers 90 activities with 223 uploads, the 7th most of 20 against a middle of 79. Overall, the record points to a very high planned-cost base, weak plan-to-spend execution—especially in 2023-2024 and in Public Works—extensive missing scheme and cost data, and substantial uncompleted works.

What the officer sees instead:

```
Biswamathpur Gram Panchayat
- Its profile reports a population of 7,379 (size band: 5,000 to 10,000).
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 1,850 households.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile classes it as Mixed and as far from a bus stop.
   (Reported by the Gram Panchayat itself and not checked.)
- Biswamathpur Gram Panchayat has 540 planned activities, the 6th fewest of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 296 of them (54.8%) have no cost attached.
- Its planned cost is Rs 8.65 crore, the highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Of the planned cost, Rs 89.99 lakh is tied grant (10.4%) and Rs 7.75 crore is untied grant (89.6%).
- Rs 1.84 crore has been sanctioned for the activities with an approval on file, the 4th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- 126 of the 540 activities (23.3%) have an administrative approval on file, the 6th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 126 activities have a technical approval on file.
- Approvals on file, by who approved: Engineer 76, Gram Panchayat 49, 12 1.
- It spent Rs 1.42 crore on planned activities, the 6th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 16.4% of the planned cost, the lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 7.23 crore below plan.
- In 2023-2024: 214 activities (125 with no cost), Rs 5.16 crore planned, Rs 20.69 lakh spent, 4.0% of the plan.
- In 2021-2022: 14 activities, Rs 38.19 lakh planned, Rs 25.94 lakh spent, 67.9% of the plan.
- In 2022-2023: 19 activities, Rs 33.06 lakh planned, Rs 26.60 lakh spent, 80.5% of the plan.
- In 2024-2025: 109 activities (76 with no cost), Rs 29.75 lakh planned, Rs 22.36 lakh spent, 75.1% of the plan.
- In 2020-2021: 36 activities, Rs 1.18 crore planned, Rs 28.07 lakh spent, 23.7% of the plan.
- In 2025-2026: 148 activities (95 with no cost), Rs 1.29 crore planned, Rs 18.12 lakh spent, 14.0% of the plan.
- Theme 6 - Self-sufficient Infrastructure in Village: 222 activities, Rs 3.31 crore planned, Rs 65.64 lakh spent.
- Theme 5 - Clean and Green Village: 65 activities, Rs 2.42 crore planned, Rs 26.79 lakh spent.
- Theme 4 - Water Sufficient Village: 57 activities, Rs 1.55 crore planned, Rs 32.28 lakh spent.
- Theme 3 - Child Friendly Village: 76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent.
- Theme 8 - Village with Good Governance: 50 activities, Rs 20.24 lakh planned, Rs 6.46 lakh spent.
- Unmapped theme: 41 activities, Rs 5.59 lakh planned, Rs 3.86 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 29 activities and Rs 100 planned, with nothing spent.
- Sanitation: 63 activities, Rs 2.37 crore planned, Rs 26.79 lakh spent.
- Women and child development: 76 activities, Rs 1.10 crore planned, Rs 6.77 lakh spent.
- Drinking water: 47 activities, Rs 94.36 lakh planned, Rs 32.28 lakh spent.
- Social welfare: 33 activities, Rs 94.02 lakh planned, Rs 10.13 lakh spent.
- Roads: 17 activities, Rs 73.21 lakh planned, Rs 6.86 lakh spent.
- Water Conservation: 10 activities and Rs 61.00 lakh planned, with nothing spent.
- Health: 69 activities, Rs 57.03 lakh planned, Rs 4.20 lakh spent.
- Land improvement: 6 activities and Rs 50.00 lakh planned, with nothing spent.
- Education: 44 activities, Rs 41.34 lakh planned, Rs 37.16 lakh spent.
- Maintenance of community system: 39 activities, Rs 15.19 lakh planned, Rs 6.83 lakh spent.
- GP Office Infrastructure: 4 activities, Rs 6.68 lakh planned, Rs 6.46 lakh spent.
- Administrative & Technical Support: 9 activities, Rs 5.59 lakh planned, Rs 3.86 lakh spent.
- Non-conventional energy sources: 2 activities and Rs 4.60 lakh planned, with nothing spent.
- Rural electrification: 14 activities, Rs 50,000 planned, Rs 46,348 spent.
- Agriculture: 25 activities and Rs 100 planned, with nothing spent.
- Animal husbandry: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 8 activities, with no planned cost and nothing spent.
- Khadi: 3 activities, with no planned cost and nothing spent.
- Public distribution system: 4 activities, with no planned cost and nothing spent.
- Rural housing: 9 activities, with no planned cost and nothing spent.
- Social forestry and farm forestry: 1 activity, with no planned cost and nothing spent.
- Technical training and vocational education: 4 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 6 activities, with no planned cost and nothing spent.
- XV Finance Commission: 97 approvals, Rs 1.35 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 29 approvals, Rs 48.86 lakh sanctioned.
- Its cashbook shows Rs 4.15 crore received and Rs 4.39 crore paid out.
- 32.3% of the payments are linked to a planned activity, the 7th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- 118 works are marked ongoing, the 7th most of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 14 works are marked abandoned, with Rs 20.41 lakh planned on them. 7 of them were planned in 2020-2021.
- 46 works planned in 2022-2023 or earlier are still marked ongoing. Rs 80.61 lakh of their Rs 84.81 lakh planned cost has been spent (95.1%).
- 90 activities have photo evidence (223 uploads), the 7th most of 20 Gram Panchayats. The middle value is 79.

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

- used 7 of 8 findings, 615 words, 22 sentences, 28.0 words per sentence, 118 figures, 76% of the handed figures, 2 tries
- place facts used (47 of 58): A1, I4, J, A2, A3, A4, A5, G1, A6, A7, C, C, B, B, B, B, B, B, D, H2, CT, CT, CT, CT, CT, CT, CT, C, C, C, C, C, C, C, C, C, F1, F2, D, E1, E2, E3, E4, E5, G3, DS, DS

Boipariguda block records 647 planned activities, the 8th fewest among 16 blocks, with the middle value at 712. Of these, 248 (38.3%) carry no cost. The planned cost is Rs 6.15 crore, ranked 5th highest of 16 blocks (median Rs 4.48 crore); sanctions on file cover Rs 1.62 crore; and spending reaches Rs 1.41 crore, also 8th (median Rs 1.40 crore). That spending equals 22.8% of the planned cost, the 3rd lowest of 16 (median 36.6%), leaving Rs 4.75 crore below plan.

Within Gram Panchayat Boipariguda, total spending measured against plan is Rs 4.75 crore below plan. By focus area, Rural housing is Rs 2.13 crore below plan (44.9% of the gap) with 0.0% of its plan spent, and Drinking water is Rs 1.26 crore below plan (26.5%); the other 20 areas account for Rs 1.35 crore together. By fiscal year, 2023-2024 accounts for 79.7% of this gap (Rs 3.78 crore below plan); that year had 259 activities (69 with no cost), Rs 3.98 crore planned, and only Rs 19.75 lakh spent (5.0%). The other years show much higher execution—2020-2021 at 70.9%, 2021-2022 at 49.7%, 2022-2023 at 69.2%, 2024-2025 at 67.9%, and 2025-2026 at 19.6%—with 2023-2024 holding 40.0% of the activities behind these totals against 79.7% of spending measured against plan. Planned cost is similarly concentrated: 64.7% (Rs 3.98 crore) sits in 2023-2024.

Of the Rs 1.62 crore in spending linked to the general component, Maintenance is Rs 75.45 lakh (46.6%) and New/Fresh is Rs 56.90 lakh (35.1%), with Public Works accounting for 100.0%. Expected beneficiaries total 3,866 people across 7 theme values; Unmapped LSDG theme is 1,260 people (32.6%) and Theme 6 - Self-sufficient Infrastructure in Village is 1,230 (31.8%), with 76 unmapped-theme activities carrying Rs 2.43 crore planned cost but only Rs 9.29 lakh spent. Theme-level spending shows Theme 4 - Water Sufficient Village at Rs 48.34 lakh spent of Rs 1.81 crore planned, Theme 5 - Clean and Green Village at Rs 31.23 lakh of Rs 67.74 lakh, Theme 8 - Village with Good Governance at Rs 9.66 lakh of Rs 18.31 lakh, Theme 3 - Child Friendly Village at Rs 1.00 lakh of Rs 9.47 lakh, and Theme 1 - Poverty Free and Enhanced Livelihoods Village at nothing of Rs 4.17 lakh. In other sectors, Rural housing shows Rs 2.13 crore planned and nothing spent; Agriculture, Poverty allevation programme, Welfare of the weaker sections, Technical training and vocational education, Roads, and Public distribution system also record no spending; Animal husbandry, Fuel and fodder, and Rural electrification have no planned cost and no spending. Spending linked to planned activities by year totals Rs 1.18 crore, spread across years with 2022-2023 at Rs 38.62 lakh (32.6%) and 2021-2022 at Rs 23.70 lakh (20.0%).

Of 647 activities, 115 (17.8%) have administrative approval and 115 have technical approval; approvals come from Sarpanch (90) and BDO (25). No work is marked completed or abandoned, but 115 are ongoing—64 of them planned in 2022-2023 or earlier—holding Rs 94.38 lakh planned with Rs 84.10 lakh spent (89.1%). Photo evidence covers 86 activities (303 uploads). The cashbook records Rs 2.41 crore received and Rs 1.85 crore paid out; 75.8% of payments are linked to a planned activity, the 2nd highest of 16 blocks (median 46.5%). The grant mix is Rs 92.36 lakh tied (15.0%) and Rs 5.23 crore untied (85.0%). Funding-source approvals include 75 under XV Finance Commission (Rs 1.04 crore sanctioned) and 40 under 5th State Finance Commission (Rs 58.29 lakh). Because the data cover a single Gram Panchayat in this block, these patterns reflect that one record rather than a block-wide comparison. These records show where plans, approvals, and spending records diverge; they do not establish causes.

### GEO-12 - What does the analysis say about Haldikudar?

- used 8 of 8 findings, 1109 words, 20 sentences, 55.5 words per sentence, 219 figures, 76% of the handed figures, 2 tries
- place facts used (62 of 62): A1, A2, A3, A4, A5, A6, A7, B, B, B, B, B, B, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, CT, D, D, DS, DS, F1, F2, G1, G3, E1, E2, E3, E5, E4, H2, H3, H4, I1, I2, I3

Haldikudar Gram Panchayat records 582 planned activities, the 10th fewest among the 20 Gram Panchayats, against a middle value of 602.5. Of these, 356 (61.2%) have no cost attached, and the planned cost is Rs 1.66 crore, the lowest of the 20 Gram Panchayats (middle value Rs 3.10 crore). Sanctioned approvals cover Rs 99.95 lakh, the 3rd lowest (middle value Rs 1.37 crore), while actual spending on planned activities is Rs 75.12 lakh, the 2nd lowest (middle value Rs 1.28 crore); spending is 45.3% of planned cost, leaving it Rs 90.62 lakh below plan. By year, 2020-2021 saw 27 activities with Rs 33.38 lakh planned and Rs 10.27 lakh spent (30.8%); 2021-2022 had 28 activities, Rs 35.26 lakh planned and Rs 18.64 lakh spent (52.9%); 2022-2023 had 42 activities, Rs 24.33 lakh planned and Rs 12.07 lakh spent (49.6%); 2023-2024 had 184 activities — including 169 with no cost — Rs 23.64 lakh planned and Rs 15.25 lakh spent (64.5%); 2024-2025 had 107 activities — 56 with no cost — Rs 24.56 lakh planned and Rs 7.54 lakh spent (30.7%); and 2025-2026 had 194 activities — 131 with no cost — Rs 24.56 lakh planned and Rs 11.34 lakh spent (46.2%). Across sectors, sanitation records 76 activities (Rs 43.77 lakh planned, Rs 15.45 lakh spent); drinking water 42 activities (Rs 38.33 lakh planned, Rs 13.22 lakh spent); roads 11 activities (Rs 24.42 lakh planned, Rs 16.89 lakh spent); administrative and technical support 36 activities (Rs 13.76 lakh planned, Rs 6.04 lakh spent); education 12 activities (Rs 7.55 lakh planned, Rs 4.32 lakh spent); social welfare 17 activities (Rs 6.16 lakh planned, Rs 5.44 lakh spent); maintenance of community system 31 activities (Rs 6.13 lakh planned, Rs 58,359 spent); land improvement 6 activities (Rs 6.00 lakh planned, Rs 5.36 lakh spent); GP office infrastructure 5 activities (Rs 5.84 lakh planned, Rs 2.90 lakh spent); women and child development 29 activities (Rs 5.55 lakh planned, Rs 4.61 lakh spent); libraries 2 activities with Rs 3.00 lakh planned and nothing spent; health 24 activities with Rs 2.00 lakh planned and nothing spent; rural electrification 5 activities with Rs 2.00 lakh planned and nothing spent; cultural activities 1 activity with Rs 91,844 planned and nothing spent; technical training and vocational education 9 activities (Rs 30,000 planned, Rs 30,000 spent); water conservation 5 activities with Rs 2 planned and nothing spent; agriculture 13 activities with no planned cost and nothing spent; fuel and fodder 1 activity with no planned cost and nothing spent; non-conventional energy sources 1 activity with no planned cost and nothing spent; poverty allevation programme 241 activities with no planned cost and nothing spent; public distribution system 2 activities with no planned cost and nothing spent; rural housing 6 activities with no planned cost and nothing spent; and welfare of the weaker sections 7 activities with no planned cost and nothing spent. By theme, Theme 6 (Self-sufficient Infrastructure in Village) holds 108 activities (Rs 57.26 lakh planned, Rs 32.59 lakh spent); Theme 5 (Clean and Green Village) 77 activities (Rs 43.77 lakh planned, Rs 15.45 lakh spent); Theme 4 (Water Sufficient Village) 47 activities (Rs 38.33 lakh planned, Rs 13.22 lakh spent); 53 activities are unmapped by theme (Rs 14.68 lakh planned, Rs 6.04 lakh spent); Theme 8 (Village with Good Governance) 246 activities (Rs 5.84 lakh planned, Rs 2.90 lakh spent); Theme 3 (Child Friendly Village) 29 activities (Rs 5.55 lakh planned, Rs 4.61 lakh spent); Theme 1 (Poverty Free and Enhanced Livelihoods Village) 22 activities (Rs 30,000 planned, Rs 30,000 spent). Of planned cost, Rs 61.52 lakh (37.1%) is tied grant and Rs 1.04 crore (62.9%) is untied grant; approvals come mainly through the Sarpanch (65) and Gram Panchayat (27), with BDO approvals at 2; sanctioned amounts are Rs 67.44 lakh under the XV Finance Commission (73 approvals) and Rs 32.51 lakh under the 5th State Finance Commission (21 approvals). Only 94 of the 582 activities (16.2%) have an administrative approval on file — the 8th fewest among the 20, with a middle value of 96 — and 94 have a technical approval on file, though a missing approval record is not evidence that an activity is unapproved. The cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out; 73.7% of payments link to a planned activity, the 5th highest among the 20 (middle value 42.2%). Work status shows 92 works marked ongoing, the 8th fewest (middle value 95.5); none are marked completed; 9 works are marked abandoned, with Rs 9.50 lakh planned on them, of which 5 were planned in 2020-2021; 57 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 40.99 lakh of their Rs 56.42 lakh planned cost already spent (72.7%); and only 53 activities carry photo evidence (424 uploads), the 3rd fewest (middle value 79). A further 53 activities have no LSDG theme mapped, carrying Rs 14.68 lakh in planned cost. Self-reported profile figures list 2,500 household toilets and 2,300 tap connections for 1,464 households, a population of 3,207, ST-majority status, and proximity to a bus stop. Across the sample, untied grant planned is Rs 1.04 crore spread across 23 focus areas, led by Roads at 23.4% (Rs 24.42 lakh) and Sanitation at 17.4% (Rs 18.17 lakh), with the remaining 21 together accounting for Rs 61.63 lakh. Expected beneficiaries total 10,455 people across 3 scheme values, all under (not recorded) — drawn from 488 rows carrying no scheme — with the remaining 2 accounting for 0. The Rs 90.62 lakh spending gap is spread across 23 focus areas, led by Sanitation at 31.2% (Rs 28.32 lakh) and Drinking water at 27.7% (Rs 25.12 lakh), and across 4 fund components where (not recorded) accounts for 72.6% (Rs 65.78 lakh) across 488 rows lacking a fund component. Sanctioned amounts by theme are spread across 7 LSDG theme values, led by Theme 6 at 38.9% (Rs 38.88 lakh) and Theme 5 at 24.7% (Rs 24.64 lakh). The spending gap versus sanction totals Rs 24.83 lakh, led by Sanitation at 37.0% (Rs 9.19 lakh) and Drinking water at 30.1% (Rs 7.47 lakh). Planned activities by fund component are concentrated: 488 of 582 (83.8%) carry no fund component, leaving 94 in the remaining 3. The gap across 21 asset categories is led by Water Sources & Structures at 24.1% (Rs 21.81 lakh) and Uncategorised at 12.4% (Rs 11.23 lakh). These figures together indicate that Haldikudar’s record system shows substantial planning volumes with widespread missing cost, fund-component, approval, and theme records, low photo-documentation, an accumulation of long-running works, and large sectoral spending shortfalls that should be reconciled through direct verification rather than interpreted as causal outcomes.

### GEO-18 - Is Laxmipur behind on anything?

- used 5 of 6 findings, 397 words, 12 sentences, 33.1 words per sentence, 68 figures, 50% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (34 of 62): A1, A3, A5, A6, J, G1, A2, D, A7, CT, CT, CT, C, C, C, B, B, B, B, B, E1, E2, E3, E5, F1, F2, D, G3, H1, H2, C, C, C, E4

Laxmipur block is not uniformly behind: its 808 planned activities rank 7th of 16 blocks, planned cost is Rs 3.36 crore (7th lowest), and spending of Rs 1.75 crore is the 6th highest, reaching 52.1% of plan (3rd highest) against a middle value of 36.6%. The cashbook records Rs 3.85 crore received and Rs 3.80 crore paid out. Yet 447 activities (55.3%) show no cost attached, leaving Rs 2.51 crore of the Rs 3.36 crore as untied grant versus Rs 85.18 lakh tied, and spending sits Rs 1.61 crore below plan. That gap is spread across themes—Theme 4 - Water Sufficient Village accounts for 32.0% (Rs 51.55 lakh) and Theme 6 - Self-sufficient Infrastructure in Village for 28.7% (Rs 46.21 lakh)—while Theme 1 - Poverty Free and Enhanced Livelihoods Village and Water Conservation register nothing spent. By focus area, Drinking water carries 29.9% (Rs 48.04 lakh) and Sanitation 27.5% (Rs 44.29 lakh) of the shortfall. Annual records show sharp recent divergence: 2023-2024 reached only 33.4% (Rs 30.75 lakh spent of Rs 92.14 lakh planned, with 104 activities having no cost), 2025-2026 only 24.0% (Rs 20.75 lakh of Rs 86.55 lakh planned, with 150 activities having no cost), versus 76.9%–80.8% in earlier years; together these two years hold 68.2% of the total gap. Work status is stalled—167 activities are marked ongoing (4th most of 16 blocks) and none are completed or abandoned, including 90 works planned in 2022-2023 or earlier with Rs 96.18 lakh spent of Rs 1.06 crore planned (91.0%). Administrative approvals cover 166 activities (20.5%) and technical approvals 166, yet 642 rows carry no sanctioning authority on file and that missing-authority group holds 90.1% (Rs 1.45 crore) of the plan shortfall; the Sarpanch-authorized portion is Rs 15.98 lakh below sanction. Against sanction, Drinking water alone is 62.1% (Rs 9.93 lakh) of the Rs 15.98 lakh sanction gap. Only 46.1% of cashbook payments are linked to a planned activity (8th lowest of 16). Additional record gaps include 5 activities with an approval cost but no approval record, 73 activities with no LSDG theme mapped (Rs 5.31 lakh), and zero spending in sectors such as Agriculture, Animal husbandry, Fisheries, and several community-asset categories, while 158 activities carry 312 photo uploads. Overall, Laxmipur’s execution appears more constrained by incomplete planning records, stalled work statuses—especially in water and sanitation—and weak payment-to-plan linkage in recent years, rather than by sanctioned funding.

What the officer sees instead:

```
This answer is about Laxmipur block. For the Gram Panchayat, ask about "Laxmipur GP".

Laxmipur block
- Laxmipur block has 808 planned activities, the 7th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 3.36 crore, the 7th lowest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.75 crore on planned activities, the 6th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 52.1% of the planned cost, the 3rd highest of 16 blocks. The middle value is 36.6%.
- Laxmipur Gram Panchayat: 808 activities, Rs 3.36 crore planned, Rs 1.75 crore spent, 52.1% of the plan.
- Its cashbook shows Rs 3.85 crore received and Rs 3.80 crore paid out.
- 447 of them (55.3%) have no cost attached.
- Of the planned cost, Rs 85.18 lakh is tied grant (25.3%) and Rs 2.51 crore is untied grant (74.7%).
- Spending is Rs 1.61 crore below plan.
- Theme 4 - Water Sufficient Village: 74 activities, Rs 99.38 lakh planned, Rs 47.83 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 324 activities, Rs 95.76 lakh planned, Rs 49.55 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 57 activities and Rs 3,000 planned, with nothing spent.
- Water Conservation: 9 activities and Rs 3.51 lakh planned, with nothing spent.
- Drinking water: 65 activities, Rs 95.87 lakh planned, Rs 47.83 lakh spent.
- Sanitation: 112 activities, Rs 89.51 lakh planned, Rs 45.22 lakh spent.
- In 2023-2024: 195 activities (104 with no cost), Rs 92.14 lakh planned, Rs 30.75 lakh spent, 33.4% of the plan.
- In 2025-2026: 238 activities (150 with no cost), Rs 86.55 lakh planned, Rs 20.75 lakh spent, 24.0% of the plan.
- In 2020-2021: 37 activities, Rs 44.24 lakh planned, Rs 34.85 lakh spent, 78.8% of the plan.
- In 2021-2022: 36 activities, Rs 41.95 lakh planned, Rs 33.91 lakh spent, 80.8% of the plan.
- In 2022-2023: 38 activities, Rs 35.67 lakh planned, Rs 27.42 lakh spent, 76.9% of the plan.
- 167 works are marked ongoing, the 4th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 90 works planned in 2022-2023 or earlier are still marked ongoing. Rs 96.18 lakh of their Rs 1.06 crore planned cost has been spent (91.0%).
- 166 of the 808 activities (20.5%) have an administrative approval on file, the 5th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 166 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 166.
- 46.1% of the payments are linked to a planned activity, the 8th lowest of 16 blocks. The middle value is 46.5%.
- 5 activities have an approval cost recorded with no approval record.
- 73 activities have no LSDG theme mapped; their planned cost is Rs 5.31 lakh.
- Agriculture: 24 activities and Rs 1,000 planned, with nothing spent.
- Animal husbandry: 9 activities and Rs 1,869 planned, with nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- 158 activities have photo evidence (312 uploads), the 3rd most of 16 blocks. The middle value is 83.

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

- used 8 of 8 findings, 1231 words, 34 sentences, 36.2 words per sentence, 266 figures, 92% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (23 of 61): A1, A3, A2, A5, A4, G1, G3, E5, E3, D, F1, B, CT, CT, CT, CT, CT, CT, CT, C, C, D, E4

In Mendarajpur Gram Panchayat, 623 activities are planned—the 10th-most among the 20 Gram Panchayats reviewed, near the middle value of 602.5 —with a planned cost of Rs 3.19 crore, also 10th and near the middle value of Rs 3.10 crore. Of these, 421 activities (67.6%) carry no cost. Actual spending on planned activities is Rs 1.32 crore, 10th highest and near the middle value of Rs 1.28 crore; that is Rs 1.88 crore below the plan and 41.2% of planned cost, the 9th lowest among the 20 and near the middle value of 42.0%. Sanctions for approved activities reach Rs 1.72 crore, 7th highest and above the middle value of Rs 1.37 crore. The cashbook records Rs 3.06 crore received and Rs 3.44 crore paid out; only 38.3% of payments are linked to a planned activity, the 10th lowest in the sample, near the middle value of 42.2%. Across the sample, 484 rows carry no sanctioning authority, accounting for Rs 1.47 crore of the Panchayat’s Rs 1.88 crore spending gap.

Completion records are absent from the sample: 131 works are marked ongoing, the 5th-most among the 20 Panchayats (middle value 95.5), with zero works marked completed. Among them, 66 works planned in 2022-2023 or earlier remain ongoing, with Rs 88.40 lakh of their Rs 1.07 crore planned cost already spent—an 83.0% outlay—with no corresponding completed record. Another 8 works are marked abandoned, carrying Rs 5.34 lakh in planned cost, 7 of which were planned in 2020-2021. Approvals on file cover 139 activities for both administrative and technical approval, the 4th-most in the sample (middle value 96). By authority, engineer approvals number 101, sarpanch approvals 32, and 12 approvals come from one other source, with 2 from all remaining sources. This means 484 activities—about three-quarters of the plan—have no approval record shown.

Year-to-year figures in the Panchayat’s records show a sharp collapse after 2022-2023: 2020-2021 shows 52 activities, Rs 74.64 lakh planned, Rs 49.50 lakh spent, 66.3% of plan; 2021-2022 shows 12 activities, Rs 21.14 lakh planned, Rs 18.45 lakh spent, 87.3%. In 2022-2023, 20 activities had Rs 25.98 lakh planned and Rs 20.44 lakh spent, 78.7%. In 2023-2024, 212 activities (178 with no cost) show Rs 75.08 lakh planned but only Rs 12.84 lakh spent, 17.1%; in 2024-2025, 212 activities (168 with no cost) show Rs 34.88 lakh planned and Rs 17.15 lakh spent, 49.2%; and in 2025-2026, 115 activities (75 with no cost) show Rs 87.68 lakh planned and Rs 13.11 lakh spent, 15.0% [p-gp-275075-B-2023-2024, p-gp-275075-B-2024-2025, p-gp-275075-B-2025-2026]. Among linked payments, the largest years are 2025-2026 (Rs 34.33 lakh, 28.0%) and 2021-2022 (Rs 31.00 lakh, 25.2%), with the remaining four years accounting for Rs 57.48 lakh. The sample also records Rs 1.88 crore below plan spread across fiscal years: 2025-2026 at 39.7% (Rs 74.56 lakh) and 2023-2024 at 33.1% (Rs 62.24 lakh), with the remaining four years together at Rs 51.09 lakh; 2025-2026 holds 18.5% of activities but 39.7% of this gap.

Theme-level figures show large unspent allocations. Theme 6 (Self-sufficient Infrastructure in Village) accounts for 263 activities, Rs 1.04 crore planned, and Rs 58.63 lakh spent; Theme 4 (Water Sufficient Village) has 49 activities, Rs 89.39 lakh planned, Rs 27.16 lakh spent; Theme 5 (Clean and Green Village) has 63 activities, Rs 41.76 lakh planned, Rs 20.51 lakh spent; Theme 3 (Child Friendly Village) has 117 activities, Rs 36.86 lakh planned, Rs 6.01 lakh spent; Theme 8 (Village with Good Governance) has 62 activities, Rs 26.71 lakh planned, Rs 12.87 lakh spent; 37 activities fall in an unmapped theme, with Rs 11.11 lakh planned and Rs 6.32 lakh spent; and Theme 1 (Poverty Free and Enhanced Livelihoods Village) has 32 activities and Rs 10.00 lakh planned, with nothing spent. Among sectoral lines, Water Conservation carries Rs 40.75 lakh planned with nothing spent across 8 activities; Agriculture and Land improvement each carry Rs 10.00 lakh planned with nothing spent, across 23 and 7 activities respectively. Drinking water (41 activities, Rs 48.64 lakh planned, Rs 27.16 lakh spent), Sanitation (63 activities, Rs 41.76 lakh planned, Rs 20.51 lakh spent), Women and child development (117 activities, Rs 36.86 lakh planned, Rs 6.01 lakh spent), Social welfare (46 activities, Rs 36.59 lakh planned, Rs 28.15 lakh spent), Education (52 activities, Rs 17.82 lakh planned, Rs 6.54 lakh spent), GP Office Infrastructure (5 activities, Rs 17.42 lakh planned, Rs 12.63 lakh spent), Health (89 activities, Rs 11.37 lakh planned, Rs 6.27 lakh spent), Administrative & Technical Support (9 activities, Rs 11.11 lakh planned, Rs 6.32 lakh spent), Maintenance of community system (47 activities, Rs 10.83 lakh planned, Rs 3.95 lakh spent), Roads (6 activities, Rs 10.00 lakh planned, Rs 7.09 lakh spent), Rural electrification (15 activities, Rs 5.46 lakh planned and spent), and Libraries (1 activity, Rs 1.50 lakh planned, Rs 1.17 lakh spent) show varying execution [p-gp-275075-C-drinking-water, p-gp-275075-C-sanitation, p-gp-275075-C-women-and-child-development, p-gp-275075-C-social-welfare, p-gp-275075-C-education, p-gp-275075-C-gp-office-infrastructure, p-gp-275075-C-health, p-gp-275075-C-administrative-technical-support, p-gp-275075-C-maintenance-of-community-system, p-gp-275075-C-roads, p-gp-275075-C-rural-electrification, p-gp-275075-C-libraries]. Poverty alleviation programme shows Rs 9.29 lakh planned against only Rs 24,756 spent across 57 activities; Fuel and fodder, Khadi, Public distribution system, Rural housing, Social forestry and farm forestry, and Technical training and vocational education each have activities but no planned cost and nothing spent [p-gp-275075-C-fuel-and-fodder, p-gp-275075-C-khadi, p-gp-275075-C-public-distribution-system, p-gp-275075-C-rural-housing, p-gp-275075-C-social-forestry-and-farm-forestr, p-gp-275075-C-technical-training-and-vocationa]. The plan’s grant structure is 18.8% tied grant (Rs 59.89 lakh) and 81.2% untied grant (Rs 2.60 crore). Tied grant planned is dominated by Drinking water (Rs 30.27 lakh, 50.5%) and Sanitation (Rs 28.87 lakh, 48.2%), with the remaining 20 focus areas together accounting for Rs 75,000. Untied grant planned is led by Theme 6 (Rs 1.04 crore, 39.9%) and Theme 4 (Rs 58.37 lakh, 22.5%), with the remaining 5 themes together at Rs 97.56 lakh. By approval source, XV Finance Commission has 94 approvals with Rs 94.28 lakh sanctioned, 5th State Finance Commission has 22 approvals with Rs 38.64 lakh, Code 1518 has 22 approvals with Rs 34.53 lakh, and Code 1526 has 1 approval with Rs 4.49 lakh [p-gp-275075-DS-xv-finance-commission, p-gp-275075-DS-5th-state-finance-commission, p-gp-275075-DS-code-1518, p-gp-275075-DS-code-1526]. Among output codes, Code 101 accounts for Rs 1.58 crore of the Rs 1.88 crore spending gap—84.0%—despite holding only 23.9% of activities, for a 40.0% ratio, with the remaining 6 codes together accounting for Rs 30.03 lakh. Among focus areas, Water Conservation holds 21.7% of the gap (Rs 40.75 lakh) with just 1.3% of activities and a 0.0% spending ratio, followed by Women and child development at 16.4% (Rs 30.86 lakh), with the remaining 20 together at Rs 1.16 crore. For sanction-level gaps, Sanitation leads at 22.4% (Rs 9.04 lakh below sanction, 69.4% spending ratio) and Drinking water at 21.9% (Rs 8.88 lakh), with the remaining 20 focus areas together at Rs 22.52 lakh.

Against plan, 107 activities carry photo evidence (248 uploads), the 4th-most in the sample (middle value 79). The profile reports 3,330 population in the 2,500-to-5,000 band, 666 households, and a Mixed classification far from a bus stop. These are self-reported and not verified. Given that 67.6% of activities lack a cost attachment, 84.0% of the spending gap is tied to one output code, 131 works remain open with none completed, eight older works are abandoned, and 38.3% of cashbook payments are linked to planned activities, the Panchayat’s records call for reconciliation—particularly the absence of completed work records, the Rs 1.88 crore plan-to-spending gap, and the large share of activities without cost or approval files—before drawing conclusions about execution. No causal link is established by these figures.

What the officer sees instead:

```
Mendarajpur Gram Panchayat
- Mendarajpur Gram Panchayat has 623 planned activities, the 10th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 3.19 crore, the 10th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- 421 of them (67.6%) have no cost attached.
- It spent Rs 1.32 crore on planned activities, the 10th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Rs 1.72 crore has been sanctioned for the activities with an approval on file, the 7th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- Its cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out.
- 38.3% of the payments are linked to a planned activity, the 10th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- 66 works planned in 2022-2023 or earlier are still marked ongoing. Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%).
- 8 works are marked abandoned, with Rs 5.34 lakh planned on them. 7 of them were planned in 2020-2021.
- Approvals on file, by who approved: Engineer 101, Sarpanch 32, 12 4, all others 2.
- 139 of the 623 activities (22.3%) have an administrative approval on file, the 4th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- In 2022-2023: 20 activities, Rs 25.98 lakh planned, Rs 20.44 lakh spent, 78.7% of the plan.
- Theme 6 - Self-sufficient Infrastructure in Village: 263 activities, Rs 1.04 crore planned, Rs 58.63 lakh spent.
- Theme 4 - Water Sufficient Village: 49 activities, Rs 89.39 lakh planned, Rs 27.16 lakh spent.
- Theme 5 - Clean and Green Village: 63 activities, Rs 41.76 lakh planned, Rs 20.51 lakh spent.
- Theme 3 - Child Friendly Village: 117 activities, Rs 36.86 lakh planned, Rs 6.01 lakh spent.
- Theme 8 - Village with Good Governance: 62 activities, Rs 26.71 lakh planned, Rs 12.87 lakh spent.
- Unmapped theme: 37 activities, Rs 11.11 lakh planned, Rs 6.32 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 32 activities and Rs 10.00 lakh planned, with nothing spent.
- Water Conservation: 8 activities and Rs 40.75 lakh planned, with nothing spent.
- Poverty allevation programme: 57 activities, Rs 9.29 lakh planned, Rs 24,756 spent.
- Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%).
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

- used 7 of 8 findings, 1161 words, 32 sentences, 36.3 words per sentence, 218 figures, 94% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (61 of 61): A1, A2, A3, A4, A5, A6, A7, B, B, B, B, B, B, CT, E1, E2, E3, E5, E4, D, DS, DS, DS, CT, CT, CT, CT, CT, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, F1, F2, D, H1, H2, G1, G3, I1, I2, I3

Sharagada Gram Panchayat reports 920 planned activities, the most among the 20 Gram Panchayats in the sample, with a middle value of 602.5. Of these, 722 (78.5%) have no cost attached. Planned cost is Rs 6.51 crore, the 4th highest of 20 and well above the middle value of Rs 3.10 crore, and Rs 2.74 crore has been sanctioned for activities with approvals on file, the highest of 20 against a middle value of Rs 1.37 crore. Actual spending on planned activities is Rs 1.88 crore, also the highest of 20 (middle value Rs 1.28 crore), but that equals only 28.9% of the planned cost — the 7th lowest of 20, with a middle value of 42.0% — leaving a gap of Rs 4.63 crore below plan.

That gap is heavily weighted toward earlier years and one theme. By year, 2020-2021 accounts for 54.9% of the Rs 4.63 crore shortfall (Rs 2.54 crore below plan), even though it holds only 3.2% of the 920 activities; 2020-2021 had 29 activities with Rs 2.90 crore planned and Rs 35.79 lakh spent (12.3% of plan). The other years show lower shortfalls: 2021-2022 (30 activities, Rs 97.02 lakh planned, Rs 22.23 lakh spent, 22.9%), 2022-2023 (29 activities, Rs 81.31 lakh planned, Rs 29.36 lakh spent, 36.1%), 2023-2024 (433 activities including 387 with no cost, Rs 58.06 lakh planned, Rs 44.41 lakh spent, 76.5%), 2024-2025 (276 activities including 246 with no cost, Rs 48.26 lakh planned, Rs 34.94 lakh spent, 72.4%), and 2025-2026 (123 activities including 89 with no cost, Rs 76.25 lakh planned, Rs 21.42 lakh spent, 28.1%). By theme, Theme 6 - Self-sufficient Infrastructure in Village carries 72.6% of the gap (Rs 3.36 crore below plan) and stands at 19.6% as a ratio; it holds 26.4% of the 920 activities and had Rs 4.18 crore planned against Rs 82.17 lakh spent across 243 activities. The remaining six themes together account for Rs 1.27 crore of the gap.

Spending by category also clusters in ongoing work. Of Rs 2.84 crore in spending, the general component, 72.7% (Rs 2.07 crore) is in WORK ONGOING, which represents 9.2% of the 920 activities. There are 85 works marked ongoing, the 5th fewest of 20 (middle value 95.5). No works are marked completed. Nineteen works are marked abandoned, with Rs 1.19 crore planned on them, including 6 planned in 2025-2026. Among older works, 36 planned in 2022-2023 or earlier remain ongoing; they have Rs 91.43 lakh planned and Rs 87.38 lakh spent, or 95.6%. Photo evidence exists for 80 activities (195 uploads), the 10th most of 20 (middle value 79); this is spread across themes, with Theme 6 holding 26.4% of activities but 43.8% (35 activities) of photo-covered work, Theme 5 at 32.5% (26 activities), and the remaining five themes together accounting for 19 activities.

Plan design and grant structure show cost attached mainly to maintenance and infrastructure. Of Rs 5.00 crore in untied grant planned, 85.0% (Rs 4.25 crore) is for Maintenance, against 12.9% of activities; the remaining three types together account for Rs 75.02 lakh. By scheme, 57.9% of planned cost (Rs 3.77 crore) is tied to (not recorded) across 827 rows with no scheme on file, 33.0% (Rs 2.15 crore) to XV Finance Commission, and the remaining 2 schemes together Rs 59.28 lakh; approvals include 71 for XV Finance Commission (Rs 2.15 crore sanctioned), 21 for 5TH STATE FINANCE COMMISSION (Rs 54.94 lakh), and 1 for Own Funds (Rs 4.34 lakh). By theme, Theme 6 holds Rs 4.18 crore planned; Theme 5 (Clean and Green Village) Rs 99.16 lakh planned and Rs 55.79 lakh spent across 54 activities; Theme 4 (Water Sufficient Village) Rs 87.12 lakh planned and Rs 39.12 lakh spent across 58 activities; Theme 3 (Child Friendly Village) Rs 27.48 lakh planned and Rs 4.90 lakh spent across 40 activities; Theme 1 (Poverty Free and Enhanced Livelihoods Village) Rs 15.57 lakh planned and Rs 5.29 lakh spent across 30 activities; and Theme 8 (Village with Good Governance) lists 461 activities and Rs 2.12 lakh planned, with nothing spent, plus 34 unmapped-theme activities with Rs 1.10 lakh planned and Rs 86,800 spent. Several sectoral lines show zero or near-zero execution: Education (15 activities, Rs 15.02 lakh planned, nothing spent); Agriculture (22 activities, Rs 3.00 lakh planned, nothing spent); Poverty allevation programme (460 activities, Rs 2.02 lakh planned, nothing spent); Maintenance of community system (89 activities, Rs 3.02 crore planned, Rs 27.89 lakh spent); Drinking water (52 activities, Rs 87.11 lakh planned, Rs 39.12 lakh spent); Roads (17 activities, Rs 42.06 lakh planned, Rs 22.83 lakh spent); Women and child development (40 activities, Rs 27.48 lakh planned, Rs 4.90 lakh spent); Social welfare (26 activities, Rs 26.39 lakh planned, Rs 7.98 lakh spent); Health (72 activities, Rs 10.91 lakh planned, Rs 6.48 lakh spent); Rural electrification (12 activities, Rs 9.09 lakh planned, Rs 5.94 lakh spent); and Land improvement (12 activities, Rs 12.50 lakh planned, Rs 11.06 lakh spent). Administrative and Technical Support shows 3 activities, Rs 1.10 lakh planned, Rs 86,800 spent; GP Office Infrastructure 1 activity and Rs 10,000 planned with nothing spent; Water Conservation 6 activities and Rs 1,000 planned with nothing spent; Animal husbandry 1 activity with no cost and nothing spent; Fuel and fodder 6 activities with no cost and nothing spent; Public distribution system 5 activities with no cost and nothing spent; Rural housing 9 activities with no cost and nothing spent; Small-scale industries 2 activities with no cost and nothing spent; and Welfare of the weaker sections 8 activities with no cost and nothing spent.

Record reconciliation needs attention. Only 93 of 920 activities (10.1%) have an administrative approval on file, the 7th fewest of 20 (middle value 96); the same 93 have technical approvals, with approvals recorded by Gram Panchayat (84) and Sarpanch (9). A record absence is not proof of non-approval. Five activities show an approval cost recorded without an approval record, and 34 activities have no LSDG theme mapped, carrying Rs 1.10 lakh planned. Cashbook records show Rs 5.53 crore received and Rs 6.34 crore paid out. Only 29.7% of payments are linked to a planned activity, the 6th lowest of 20 (middle value 42.2%). Spending linked to planned activities totals Rs 1.78 crore across years, led by 2024-2025 at 28.5% (Rs 50.71 lakh) and 2025-2026 at 27.7% (Rs 49.14 lakh), with the remaining four years together at Rs 77.78 lakh. Of the planned cost, Rs 1.50 crore is tied grant (23.1%) and Rs 5.00 crore untied grant (76.9%). The profile reports a population of 11,767, 2,486 households, and classifies the GP as Mixed and near a bus stop; these are self-reported and unchecked.

In summary, Sharagada combines the largest planned-activity volume in the sample with very high planned and sanctioned values, but spending reaches only about a quarter of the plan, with most of the gap concentrated in Theme 6 and in 2020-2021, while approvals, theme mapping, and payment-to-plan linkages remain sparse across the record.

What the officer sees instead:

```
Sharagada Gram Panchayat
- Sharagada Gram Panchayat has 920 planned activities, the most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 722 of them (78.5%) have no cost attached.
- Its planned cost is Rs 6.51 crore, the 4th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 2.74 crore has been sanctioned for the activities with an approval on file, the highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 1.88 crore on planned activities, the highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 28.9% of the planned cost, the 7th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 4.63 crore below plan.
- In 2020-2021: 29 activities, Rs 2.90 crore planned, Rs 35.79 lakh spent, 12.3% of the plan.
- In 2021-2022: 30 activities, Rs 97.02 lakh planned, Rs 22.23 lakh spent, 22.9% of the plan.
- In 2022-2023: 29 activities, Rs 81.31 lakh planned, Rs 29.36 lakh spent, 36.1% of the plan.
- In 2023-2024: 433 activities (387 with no cost), Rs 58.06 lakh planned, Rs 44.41 lakh spent, 76.5% of the plan.
- In 2024-2025: 276 activities (246 with no cost), Rs 48.26 lakh planned, Rs 34.94 lakh spent, 72.4% of the plan.
- In 2025-2026: 123 activities (89 with no cost), Rs 76.25 lakh planned, Rs 21.42 lakh spent, 28.1% of the plan.
- Theme 6 - Self-sufficient Infrastructure in Village: 243 activities, Rs 4.18 crore planned, Rs 82.17 lakh spent.
- 85 works are marked ongoing, the 5th fewest of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 19 works are marked abandoned, with Rs 1.19 crore planned on them. 6 of them were planned in 2025-2026.
- 36 works planned in 2022-2023 or earlier are still marked ongoing. Rs 87.38 lakh of their Rs 91.43 lakh planned cost has been spent (95.6%).
- 80 activities have photo evidence (195 uploads), the 10th most of 20 Gram Panchayats. The middle value is 79.
- Of the planned cost, Rs 1.50 crore is tied grant (23.1%) and Rs 5.00 crore is untied grant (76.9%).
- XV Finance Commission: 71 approvals, Rs 2.15 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 21 approvals, Rs 54.94 lakh sanctioned.
- Own Funds: 1 approval, Rs 4.34 lakh sanctioned.
- Theme 5 - Clean and Green Village: 54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent.
- Theme 4 - Water Sufficient Village: 58 activities, Rs 87.12 lakh planned, Rs 39.12 lakh spent.
- Theme 3 - Child Friendly Village: 40 activities, Rs 27.48 lakh planned, Rs 4.90 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 30 activities, Rs 15.57 lakh planned, Rs 5.29 lakh spent.
- Theme 8 - Village with Good Governance: 461 activities and Rs 2.12 lakh planned, with nothing spent.
- Unmapped theme: 34 activities, Rs 1.10 lakh planned, Rs 86,800 spent.
- Maintenance of community system: 89 activities, Rs 3.02 crore planned, Rs 27.89 lakh spent.
- Sanitation: 54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent.
- Drinking water: 52 activities, Rs 87.11 lakh planned, Rs 39.12 lakh spent.
- Roads: 17 activities, Rs 42.06 lakh planned, Rs 22.83 lakh spent.
- Women and child development: 40 activities, Rs 27.48 lakh planned, Rs 4.90 lakh spent.
- Social welfare: 26 activities, Rs 26.39 lakh planned, Rs 7.98 lakh spent.
- Education: 15 activities and Rs 15.02 lakh planned, with nothing spent.
- Technical training and vocational education: 8 activities, Rs 12.57 lakh planned, Rs 5.29 lakh spent.
- Land improvement: 12 activities, Rs 12.50 lakh planned, Rs 11.06 lakh spent.
- Health: 72 activities, Rs 10.91 lakh planned, Rs 6.48 lakh spent.
- Rural electrification: 12 activities, Rs 9.09 lakh planned, Rs 5.94 lakh spent.
- Agriculture: 22 activities and Rs 3.00 lakh planned, with nothing spent.
- Poverty allevation programme: 460 activities and Rs 2.02 lakh planned, with nothing spent.
- Administrative & Technical Support: 3 activities, Rs 1.10 lakh planned, Rs 86,800 spent.
- GP Office Infrastructure: 1 activity and Rs 10,000 planned, with nothing spent.
- Water Conservation: 6 activities and Rs 1,000 planned, with nothing spent.
- Animal husbandry: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 6 activities, with no planned cost and nothing spent.
- Public distribution system: 5 activities, with no planned cost and nothing spent.
- Rural housing: 9 activities, with no planned cost and nothing spent.
- Small-scale industries: 2 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 8 activities, with no planned cost and nothing spent.
- 93 of the 920 activities (10.1%) have an administrative approval on file, the 7th fewest of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 93 activities have a technical approval on file.
- Approvals on file, by who approved: Gram Panchayat 84, Sarpanch 9.
- 5 activities have an approval cost recorded with no approval record.
- 34 activities have no LSDG theme mapped; their planned cost is Rs 1.10 lakh.
- Its cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.
- 29.7% of the payments are linked to a planned activity, the 6th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- Its profile reports a population of 11,767 (size band: 10,000 and above).
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 2,486 households.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile classes it as Mixed and as near a bus stop.
   (Reported by the Gram Panchayat itself and not checked.)

- Within Gram Panchayat Sharagada, planned cost totals Rs 6.51 crore across 4 scheme values. It is spread across them without one standing out: the largest is (not recorded) at 57.9% (Rs 3.77 crore), then XV Finance Commission at 33.0% (Rs 2.15 crore). The remaining 2 together account for Rs 59.28 lakh. 827 rows carry no scheme on file; they are counted here as (not recorded) and account for Rs 3.77 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, activities planned totals 920 activities across 2 costed or costless values. It is concentrated: Costless accounts for 78.5% of it (722 activities). The one remaining, Costed, accounts for 198 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, activities with photo evidence totals 80 activities across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 43.8% (35 activities), then Theme 5 - Clean and Green Village  at 32.5% (26 activities). The remaining 5 together account for 19 activities. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 26.4% of the 920 activities behind these totals, against 43.8% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, spending measured against plan totals Rs 4.63 crore below plan across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 72.6% of it (Rs 3.36 crore below plan). The remaining 6 together account for Rs 1.27 crore below plan. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 26.4% of the 920 activities behind these totals, against 72.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Theme 6 - Self-sufficient Infrastructure in Village is 19.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, spending measured against plan totals Rs 4.63 crore below plan across 6 fiscal years. It is concentrated: 2020-2021 accounts for 54.9% of it (Rs 2.54 crore below plan). The remaining 5 together account for Rs 2.09 crore below plan. For size: 2020-2021 holds 3.2% of the 920 activities behind these totals, against 54.9% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, spending linked to a planned activity totals Rs 1.78 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2024-2025 at 28.5% (Rs 50.71 lakh), then 2025-2026 at 27.7% (Rs 49.14 lakh). The remaining 4 together account for Rs 77.78 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, spending, general component totals Rs 2.84 crore across 5 activity status values. It is concentrated: WORK ONGOING accounts for 72.7% of it (Rs 2.07 crore). The remaining 4 together account for Rs 77.66 lakh. For size: WORK ONGOING holds 9.2% of the 920 activities behind these totals, against 72.7% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, untied grant planned totals Rs 5.00 crore across 4 type of work values. It is concentrated: Maintenance accounts for 85.0% of it (Rs 4.25 crore). The remaining 3 together account for Rs 75.02 lakh. For size: Maintenance holds 12.9% of the 920 activities behind these totals, against 85.0% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-22 - What has been found in Attabira block?

- used 8 of 8 findings, 1037 words, 25 sentences, 41.5 words per sentence, 211 figures, 76% of the handed figures, 1 tries
- place facts used (63 of 63): A1, I4, J, A3, A7, A5, A6, A4, A2, B, B, B, B, B, B, D, DS, DS, DS, D, CT, CT, CT, CT, CT, CT, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, E1, E2, E3, E5, E4, F1, F2, H1, H2, G1, G3

Attabira block’s records cover a single Gram Panchayat—Hirlipali—listing 777 planned activities, the 8th highest total among 16 blocks, with a middle value of 712. The planned cost is Rs 2.46 crore, the 4th lowest of the 16 blocks (middle value Rs 4.48 crore), and the gap below plan is Rs 1.27 crore. Actual spending on planned activities is Rs 1.19 crore, the 5th lowest (middle value Rs 1.40 crore), which equals 48.3% of the planned cost—the 5th highest rate among the blocks (middle value 36.6%). Sanctions with an approval on file total Rs 1.25 crore, the 6th lowest (middle value Rs 1.51 crore). The block holds 563 activities (72.5%) with no cost attached.

Yearly figures vary: 2020-2021 had 38 activities, Rs 46.40 lakh planned and Rs 21.85 lakh spent (47.1%); 2021-2022 had 14 activities, Rs 25.75 lakh planned and Rs 25.20 lakh spent (97.9%); 2022-2023 had 37 activities, Rs 42.83 lakh planned and Rs 16.32 lakh spent (38.1%); 2023-2024 had 212 activities (150 with no cost), Rs 64.67 lakh planned and Rs 17.46 lakh spent (27.0%); 2024-2025 had 233 activities (204 with no cost), Rs 31.95 lakh planned and Rs 18.74 lakh spent (58.7%); and 2025-2026 had 243 activities (209 with no cost), Rs 34.53 lakh planned and Rs 19.18 lakh spent (55.6%). Linked spending across the six years totals Rs 1.06 crore; 2023-2024 is the largest share at 24.9% (Rs 26.50 lakh), followed by 2022-2023 at 24.2% (Rs 25.73 lakh). The Rs 1.27 crore shortfall below plan is spread across fiscal years without one dominating: 2023-2024 accounts for 37.1% (Rs 47.21 lakh) and 2022-2023 for 20.8% (Rs 26.51 lakh). By focus area, Drinking water is the largest share at 28.2% (Rs 35.94 lakh), then Sanitation at 18.7% (Rs 23.84 lakh). By sanctioning authority, (not recorded) accounts for 91.8% of the shortfall (Rs 1.17 crore across 688 rows), leaving BDO with Rs 10.48 lakh. By scheme, (not recorded) accounts for 88.5% of activities (688). Of the planned cost, Rs 78.32 lakh is tied grant (31.8%) and Rs 1.68 crore is untied grant (68.2%). Sanction sources include XV Finance Commission (62 approvals, Rs 89.64 lakh sanctioned), 5th State Finance Commission (26 approvals, Rs 34.97 lakh sanctioned), and Own Funds (1 approval, Rs 50,000 sanctioned). Approvals on file list BDO for 89 activities.

Theme and sector breakdowns show Water Sufficient Village (Theme 4) with 91 activities, Rs 76.97 lakh planned and Rs 38.91 lakh spent; Self-sufficient Infrastructure (Theme 6) with 257 activities, Rs 75.87 lakh planned and Rs 39.31 lakh spent; Clean and Green Village (Theme 5) with 143 activities, Rs 41.75 lakh planned and Rs 17.91 lakh spent; unmapped themes with 62 activities, Rs 34.45 lakh planned and Rs 15.14 lakh spent; Child Friendly Village (Theme 3) with 79 activities, Rs 8.03 lakh planned and Rs 6.02 lakh spent; Village with Good Governance (Theme 8) with 122 activities, Rs 6.55 lakh planned and Rs 1.47 lakh spent; and Poverty Free and Enhanced Livelihoods Village (Theme 1) with 23 activities and Rs 2.50 lakh planned, with nothing spent. By sector, Drinking water leads with 83 activities (Rs 73.05 lakh planned, Rs 37.11 lakh spent), followed by Sanitation (143 activities, Rs 41.75 lakh planned, Rs 17.91 lakh spent), Maintenance of community system (96 activities, Rs 19.39 lakh planned, Rs 9.98 lakh spent), Education (27 activities, Rs 16.28 lakh planned, Rs 10.94 lakh spent), Roads (6 activities, Rs 13.16 lakh planned, Rs 12.12 lakh spent), Markets and fairs (8 activities, Rs 12.80 lakh planned, Rs 4.48 lakh spent), Administrative & Technical Support (12 activities, Rs 12.65 lakh planned, Rs 4.68 lakh spent), Health (84 activities, Rs 11.33 lakh planned, Rs 1.50 lakh spent), Women and child development (79 activities, Rs 8.03 lakh planned, Rs 6.02 lakh spent), Land improvement (8 activities, Rs 7.50 lakh planned, Rs 1.50 lakh spent), Cultural activities (2 activities, Rs 6.00 lakh planned, Rs 5.98 lakh spent), Social welfare (26 activities, Rs 5.34 lakh planned, Rs 2.97 lakh spent), Poverty alleviation programme (120 activities, Rs 4.19 lakh planned, Rs 30,000 spent), Water Conservation (8 activities, Rs 3.92 lakh planned, Rs 1.80 lakh spent), Rural electrification (10 activities, Rs 2.88 lakh planned, Rs 30,781 spent), Agriculture (16 activities and Rs 2.50 lakh planned, with nothing spent), GP Office Infrastructure (2 activities, Rs 2.35 lakh planned, Rs 1.17 lakh spent), Family welfare (1 activity and Rs 2.00 lakh planned, with nothing spent), Rural housing (11 activities and Rs 1.00 lakh planned, with nothing spent), and several categories—including Animal husbandry, Fuel and fodder, Khadi, Public distribution system, Technical training and vocational education, and Welfare of the weaker sections—recorded with activities but no planned cost and nothing spent.

Completion and photo evidence are weak: 89 works are marked ongoing (the 5th fewest of 16 blocks, middle value 104), none are marked completed, and 29 are marked abandoned with Rs 40.19 lakh planned on them, 16 of which were planned in 2022-2023. Abandoned activities total 29 across fiscal years, with 2022-2023 accounting for 55.2% (16 activities). Among focus areas, Agriculture shows 1 abandoned activity, all of it in Attabira (100% of the 1 across 16 blocks), and Markets and fairs shows Rs 10.30 lakh of Rs 11.30 lakh in planned money on abandoned works across 7 blocks (91.2%). Meanwhile, 52 works planned in 2022-2023 or earlier remain ongoing despite Rs 63.37 lakh spent out of Rs 70.00 lakh planned (90.5%). Photo evidence covers 76 activities with 166 uploads, the 6th fewest (middle value 83). Approval documentation is sparse: 89 activities have an administrative approval on file (the 4th fewest, middle value 104), 89 have technical approval, and 5 activities have an approval cost recorded with no approval record; an activity with no approval on file is not known to be unapproved—the record may be missing. Additionally, 62 activities have no LSDG theme mapped, with Rs 34.45 lakh in planned cost. Cashbook entries show Rs 1.58 crore received and Rs 1.60 crore paid out, and 74.3% of payments are linked to a planned activity—the 3rd highest among 16 blocks (middle value 46.5%). Together, the patterns point to heavy missing-cost and missing-approval records, stagnant older works with high expenditure, weak photo and completion tracking, and concentrated sectoral gaps—without establishing any causal link among them.

### GEO-24 - Is Lahunipara block an exception to anything?

- used 5 of 7 findings, 685 words, 28 sentences, 24.5 words per sentence, 191 figures, 88% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (12 of 59): A3, A2, A5, D, D, E1, E2, E3, E5, E4, F1, F2

Lahunipara is a clear outlier across the 20-gram-panchayat sample, breaking dominant patterns in eight separate comparisons [1-00389; 1-00353; 1-00355; 1-00394; 1-00405; 1-00418; 1-00425; 1-00355]. The block operates through a single Gram Panchayat, Haldikudar, with 582 activities, the 6th fewest of 16 blocks. Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. Of those activities, 356 (61.2%) carry no cost. Sanctioned approvals cover 94 activities at Rs 99.95 lakh, the 3rd lowest of 16, against a middle value of Rs 1.51 crore. Actual spending on planned activities is Rs 75.12 lakh, the 2nd lowest of 16. That spending equals 45.3% of the plan, the 7th highest of 16 and above the middle value of 36.6%, leaving Rs 90.62 lakh unspent relative to plan. The grant mix is Rs 61.52 lakh tied (37.1%) and Rs 1.04 crore untied (62.9%). Approvals are mostly by Sarpanch (65), Gram Panchayat (27), and BDO (2). The cashbook records Rs 1.28 crore received and Rs 1.02 crore paid out, with 73.7% of payments linked to a planned activity, the 4th highest of 16.

In nearly all blocks (15/16) Code 101 and Code 105 lead in untied grant planned by output type, but Lahunipara is the exception. The same pair leads in planned cost in 15/16 blocks, with Lahunipara again the exception. In 14/16 blocks they are also the lowest in spending measured against plan, yet in Lahunipara Code 101 and Code 104 are lowest. In 14/16 blocks Maintenance and New/Fresh are lowest in spending against plan by type of work; Lahunipara differs. In 14/16 blocks Code 101 and Code 105 lead in spending under the general component; Lahunipara is different. Among work-type values, Maintenance and New/Fresh lead in untied grant planned in 13/16 and in planned cost in 14/16, but Lahunipara is the exception in both.

Yearly records show 27 activities in 2020-2021 (Rs 33.38 lakh planned, Rs 10.27 lakh spent, 30.8%), 28 in 2021-2022 (Rs 35.26 lakh, Rs 18.64 lakh, 52.9%), 42 in 2022-2023 (Rs 24.33 lakh, Rs 12.07 lakh, 49.6%), 184 in 2023-2024 (169 with no cost; Rs 23.64 lakh planned, Rs 15.25 lakh spent, 64.5%), 107 in 2024-2025 (56 with no cost; Rs 24.56 lakh, Rs 7.54 lakh, 30.7%), and 194 in 2025-2026 (131 with no cost; Rs 24.56 lakh, Rs 11.34 lakh, 46.2%) [p-block-3945-B-2020-2021; p-block-3945-B-2021-2022; p-block-3945-B-2022-2023; p-block-3945-B-2023-2024; p-block-3945-B-2024-2025; p-block-3945-B-2025-2026].

Sector-level figures include sanitation (76 activities, Rs 43.77 lakh planned, Rs 15.45 lakh spent), drinking water (42, Rs 38.33 lakh, Rs 13.22 lakh), roads (11, Rs 24.42 lakh, Rs 16.89 lakh), and administrative and technical support (36, Rs 13.76 lakh, Rs 6.04 lakh) [p-block-3945-C-sanitation; p-block-3945-C-drinking-water; p-block-3945-C-roads; p-block-3945-C-administrative-technical-support]. Theme 6 (Self-sufficient Infrastructure) accounts for 108 activities and Rs 57.26 lakh planned, Theme 5 (Clean and Green Village) 77 and Rs 43.77 lakh, Theme 4 (Water Sufficient Village) 47 and Rs 38.33 lakh, with an unmapped theme of 53 activities and Rs 14.68 lakh [p-block-3945-CT-6; p-block-3945-CT-5; p-block-3945-CT-4; p-block-3945-CT-unmapped; p-block-3945-H2]. Several categories show planned costs but no spending: libraries (Rs 3.00 lakh), health (Rs 2.00 lakh), rural electrification (Rs 2.00 lakh), cultural activities (Rs 91,844), water conservation (Rs 2), and 241 poverty alleviation activities with no planned cost [p-block-3945-C-libraries; p-block-3945-C-health; p-block-3945-C-rural-electrification; p-block-3945-C-cultural-activities; p-block-3945-C-water-conservation; p-block-3945-C-poverty-allevation-programme]. By contrast, technical training and vocational education spent its full Rs 30,000, land improvement Rs 5.36 lakh of Rs 6.00 lakh, and social welfare Rs 5.44 lakh of Rs 6.16 lakh [p-block-3945-C-technical-training-and-vocationa; p-block-3945-C-land-improvement; p-block-3945-C-social-welfare].

Work-status records list 92 works as ongoing, the 6th fewest of 16; no works are marked completed; 9 are marked abandoned, carrying Rs 9.50 lakh planned, 5 of them planned in 2020-2021. A total of 57 works planned in 2022-2023 or earlier remain ongoing, with Rs 40.99 lakh spent of Rs 56.42 lakh planned (72.7%). Photo evidence covers 53 activities with 424 uploads, the 3rd fewest of 16. Only 94 of 582 activities have an administrative approval on file. The record does not establish whether absence of approval means the activity is unapproved or that the file is missing. Technical approvals are also on file for 94 activities. The data, current as of 2026-09-11, do not indicate causality for Lahunipara’s divergence.

What the officer sees instead:

```
Lahunipara block
- Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. The middle value is Rs 4.48 crore.
- 356 of them (61.2%) have no cost attached.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 16 blocks. The middle value is Rs 1.40 crore.
- Of the planned cost, Rs 61.52 lakh is tied grant (37.1%) and Rs 1.04 crore is untied grant (62.9%).
- Approvals on file, by who approved: Sarpanch 65, Gram Panchayat 27, BDO 2.
- 92 works are marked ongoing, the 6th fewest of 16 blocks. The middle value is 104.
- No works are marked completed.
- 9 works are marked abandoned, with Rs 9.50 lakh planned on them. 5 of them were planned in 2020-2021.
- 57 works planned in 2022-2023 or earlier are still marked ongoing. Rs 40.99 lakh of their Rs 56.42 lakh planned cost has been spent (72.7%).
- 53 activities have photo evidence (424 uploads), the 3rd fewest of 16 blocks. The middle value is 83.
- 94 of the 582 activities (16.2%) have an administrative approval on file, the 6th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 94 activities have a technical approval on file.

- Across most blocks (13/16), Maintenance and New/Fresh lead in untied grant planned among type of work values. Exception: Khallikote (different pattern); Lahunipara (different pattern); Balisankara (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all blocks (15/16), Code 101 and Code 105 lead in untied grant planned among output type values. Exception: Lahunipara (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (14/16), Code 101 and Code 105 are lowest in spending measured against plan among output type values. Exception: Lahunipara (Code 101 and Code 104 are lowest in spending measured against plan among output type values); Balisankara (Code 101 and Code 103 are lowest in spending measured against plan among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (14/16), Maintenance and New/Fresh are lowest in spending measured against plan among type of work values. Exception: Lahunipara (different pattern); Balisankara (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (14/16), Code 101 and Code 105 lead in spending, general component among output type values. Exception: Kalimela (Code 101 and Code 104 lead in spending, general component among output type values); Lahunipara (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most blocks (14/16), Maintenance and New/Fresh lead in planned cost among type of work values. Exception: Lahunipara (different pattern); Balisankara (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all blocks (15/16), Code 101 and Code 105 lead in planned cost among output type values. Exception: Lahunipara (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### GEO-26 - How do the GPs in Sheragada block look?

- used 7 of 8 findings, 681 words, 18 sentences, 37.8 words per sentence, 136 figures, 77% of the handed figures, 2 tries
- place facts used (59 of 60): A1, A2, A3, J, A5, A6, A7, F1, F2, D, I4, CT, CT, B, B, B, B, B, B, E1, E2, E3, E5, E4, A4, DS, DS, DS, G1, G3, CT, CT, CT, CT, C, H2, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, H1

Sheragada block’s single Gram Panchayat, Sharagada, carries 920 planned activities—the 4th largest among 16 blocks—of which 722 (78.5%) show no cost, leaving a planned cost of Rs 6.51 crore (also 4th of 16; median Rs 4.48 crore). Actual spending is Rs 1.88 crore, 4th highest but only 28.9% of plan—7th lowest of 16, with the median at 36.6%—leaving a gap of Rs 4.63 crore below plan. Administrative approvals cover only 93 activities (10.1%, 5th fewest of 16; median 104) and technical approvals also 93; Gram Panchayat approvals account for 84 of those. The activities are spread across 7 LSDG themes without dominance: Theme 8 - Village with Good Governance is the largest at 50.1% (461 activities), Theme 6 - Self-sufficient Infrastructure in Village is 26.4% (243), and the other 5 themes together hold 216. Fiscal spread is similarly dispersed: 2023-2024 holds 433 activities (47.1%) and 2024-2025 holds 276 (30.0%), with the earlier four years together accounting for 211 activities; planned cost is led by 2020-2021 (Rs 2.90 crore, 44.5%), then 2021-2022 (Rs 97.02 lakh, 14.9%), with the rest totaling Rs 2.64 crore; spending is led by 2023-2024 (Rs 44.41 lakh, 23.6%) and 2020-2021 (Rs 35.79 lakh, 19.0%), with the other years together at Rs 1.08 crore. The execution record shows 85 works marked ongoing (4th fewest; median 104), none marked completed, and 19 marked abandoned with Rs 1.19 crore planned—6 of these abandoned in 2025-2026. Among older works, 36 activities planned in 2022-2023 or earlier remain ongoing, with Rs 87.38 lakh spent out of Rs 91.43 lakh planned (95.6%). Photo uploads cover 80 activities (195 uploads), 8th fewest of 16 (median 83). Spending is concentrated by sanctioning authority: Gram Panchayat holds 84 of 85 ongoing works (98.8%); in spending (general component) Gram Panchayat holds Rs 2.05 crore of Rs 2.84 crore (72.0%), with other authorities plus unrecorded rows making up the rest. The block’s cashbook records Rs 5.53 crore received and Rs 6.34 crore paid out, and only 29.7% of payments are linked to a planned activity (5th lowest of 16; median 46.5%). Sanctioned approvals include Rs 2.74 crore (4th highest; median Rs 1.51 crore), drawn mainly from XV Finance Commission (Rs 2.15 crore, 71 approvals), 5th State Finance Commission (Rs 54.94 lakh, 21 approvals), and Own Funds (Rs 4.34 lakh, 1 approval). Theme-level execution varies: Theme 6 shows Rs 4.18 crore planned and Rs 82.17 lakh spent; Theme 5 Rs 99.16 lakh planned and Rs 55.79 lakh spent; Theme 4 Rs 87.12 lakh planned and Rs 39.12 lakh spent; Theme 3 Rs 27.48 lakh planned and Rs 4.90 lakh spent; Theme 1 Rs 15.57 lakh planned and Rs 5.29 lakh spent. Theme 8 accounts for 461 activities and Rs 2.12 lakh planned with nothing spent; 460 of these sit under Poverty Alleviation Programme with Rs 2.02 lakh planned and nothing spent, and 34 activities have no LSDG theme mapped (Rs 1.10 lakh planned). By sector, Maintenance of Community System has 89 activities (Rs 3.02 crore planned, Rs 27.89 lakh spent); Sanitation 54 (Rs 99.16 lakh, Rs 55.79 lakh); Drinking Water 52 (Rs 87.11 lakh, Rs 39.12 lakh); Roads 17 (Rs 42.06 lakh, Rs 22.83 lakh); Education 15 (Rs 15.02 lakh, nothing spent); Agriculture 22 (Rs 3.00 lakh, nothing spent); and smaller allocations in Health, Rural Electrification, Land Improvement, Technical Training, Social Welfare, Women and Child Development, and Administrative & Technical Support. Several sectors record activities with no planned cost and nothing spent, including Animal Husbandry, Fuel and Fodder, Public Distribution System, Rural Housing, Small-Scale Industries, Welfare of the Weaker Sections, GP Office Infrastructure, and Water Conservation. Record inconsistencies include 5 activities with an approval cost but no approval record on file, and the cashbook-payment linkage gap noted above. In Ganjam district, Sharagada appears with 13 GPDP plans (31.7% of 41) across 2,723 activities (33.8%). Overall, the block combines high planned volumes with weak approval coverage, very low execution against plan, no completed works, a large abandoned portfolio, and significant record gaps—patterns that call for reconciliation of approvals, spending linkage, and execution status rather than attributing them to any single cause.

### GEO-29 - How is Khordha district doing overall?

- used 5 of 8 findings, 774 words, 19 sentences, 40.7 words per sentence, 146 figures, 43% of the handed figures, 2 tries
- place facts used (53 of 63): I4, J, A1, A2, A3, A4, A5, A7, A6, B, B, B, B, B, B, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, D, D, DS, DS, F1, F2, H1, E1, E2, E3, E5, E4, H2, G1, G3

Khordha district — covering Bhubaneswar block and the three Gram Panchayats Andhrua, Itipur and Barimunda in this sample — holds 1,316 planned activities, the 4th most of nine districts, with 546 (41.5%) carrying no cost. The planned cost is Rs 5.95 crore, 5th of nine and at the median; Rs 4.06 crore is sanctioned for activities with an approval on file, 3rd of nine. Actual spending on planned activities is Rs 3.33 crore, also 3rd of nine, leaving Rs 2.63 crore below plan. At 55.9% of planned cost spent, this is the highest rate in the sample, against a median of 35.9%. The gap is spread across the three Gram Panchayats without a single outlier, with Andhrua accounting for 38.9% (Rs 1.02 crore) and Itipur for 34.7% (Rs 90.99 lakh); across fiscal years the largest parts fall in 2023-2024 at Rs 61.33 lakh and 2025-2026 at Rs 58.33 lakh. Among focus areas, Sanitation shows Rs 70.08 lakh below plan and Drinking water Rs 35.86 lakh.

Yearly execution varies: 2020-2021 saw 54 activities with Rs 72.97 lakh spent from Rs 90.97 lakh planned (80.2%); 2021-2022 had 76 activities with Rs 41.39 lakh spent from Rs 98.88 lakh (41.9%); 2022-2023 had 82 activities with Rs 71.07 lakh spent from Rs 1.13 crore (62.8%); 2023-2024 had 556 activities, 214 with no cost, with Rs 60.25 lakh spent from Rs 1.22 crore planned (49.6%); 2024-2025 had 245 activities, 153 with no cost, with Rs 55.50 lakh spent from Rs 80.76 lakh planned (68.7%); and 2025-2026 had 303 activities, 179 with no cost, with Rs 31.48 lakh spent from Rs 89.81 lakh planned (35.1%). By sector, Sanitation (327 activities, Rs 1.27 crore planned, Rs 56.77 lakh spent), Drinking water (100 activities, Rs 1.12 crore planned, Rs 76.04 lakh spent), Roads (81 activities, Rs 1.09 crore planned, Rs 85.43 lakh spent), Maintenance of community system (204 activities, Rs 47.18 lakh planned, Rs 22.72 lakh spent) and Education (88 activities, Rs 43.32 lakh planned, Rs 27.84 lakh spent) dominate spending. Several categories show no spending despite plans: Water conservation (13 activities, Rs 11.46 lakh); Poverty allevation programme (53 activities, Rs 9.00 lakh); Animal husbandry (1 activity, Rs 1.64 lakh); Rural electrification (17 activities, Rs 12,000); Libraries (3 activities, Rs 10,500); Technical training and vocational education (21 activities, Rs 1,000); and Fuel and fodder, Khadi, Non-conventional energy sources, Public distribution system, Rural housing, Small-scale industries, and Welfare of the weaker sections have activities with no planned cost and no spending. Thematic grouping shows Self-sufficient Infrastructure (Theme 6) at 620 activities, Rs 2.44 crore planned, Rs 1.52 crore spent; Clean and Green Village (Theme 5) at 328 activities, Rs 1.27 crore planned, Rs 56.77 lakh spent; Water Sufficient Village (Theme 4) at 113 activities, Rs 1.23 crore planned, Rs 76.04 lakh spent; 77 unmapped activities with Rs 59.20 lakh planned and Rs 33.90 lakh spent; and Village with Good Governance (Theme 8) at 70 activities, Rs 27.23 lakh planned, Rs 8.09 lakh spent. The planned-cost mix is 35.9% tied grant (Rs 2.13 crore) and 64.1% untied grant (Rs 3.82 crore); approvals come mainly from Sarpanch (307) and Engineer (47), plus one SARAPNCH. Under XV Finance Commission there are 270 approvals sanctioning Rs 2.86 crore, and under 5th State Finance Commission 85 approvals sanctioning Rs 1.20 crore. Only 355 of 1,316 activities (27.0%) have an administrative approval on file, 3rd of nine districts, with 354 holding technical approvals; 48 activities show an approval cost with no approval record. Work status shows 353 ongoing (3rd of nine), 1 completed out of 17 in the sample, and 21 abandoned with Rs 36.38 lakh planned, 10 of them from 2022-2023. Among earlier works, 145 planned in 2022-2023 or earlier remain ongoing with Rs 1.85 crore spent of Rs 2.15 crore planned (86.0%). Photo evidence covers 293 activities (4,154 uploads), 2nd of nine districts. Meanwhile 77 activities have no LSDG theme mapped, with Rs 59.20 lakh planned. The cashbook records Rs 13.97 crore received and Rs 14.41 crore paid out, with only 23.1% of payments linked to a planned activity — the lowest of nine districts, against a median of 47.0%; spending linked to a planned activity totals Rs 3.26 crore, spread across years with 2025-2026 at Rs 1.01 crore and 2024-2025 at Rs 87.79 lakh. Taken together, the figures show high relative execution and the district’s largest activity volume in the sample, but they sit alongside widespread missing costs, weak payment-to-plan linkage, substantial unmapped themes and approvals, and a heavy backlog of older works still shown as ongoing — patterns that warrant record reconciliation and closer review rather than being read as evidence of any underlying cause.

### GEO-30 - What has the analysis found in Koraput?

- used 8 of 8 findings, 923 words, 33 sentences, 28.0 words per sentence, 192 figures, 86% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (51 of 63): A1, A2, A3, A4, A5, A6, A7, G1, G3, C, C, C, C, C, C, C, C, J, J, D, B, B, B, B, B, B, CT, CT, CT, CT, CT, CT, CT, H2, F1, F2, D, H1, DS, DS, E1, E2, E3, E5, E4, C, C, C, C, C, I4

Koraput district records 1,455 planned activities, the 3rd highest among nine districts, with a middle value of 1,129. Of these, 695 (47.8%) carry no cost attached. Planned cost is Rs 9.51 crore (3rd of 9, middle Rs 5.95 crore); sanctioned amounts for activities with approval on file reach Rs 3.50 crore (4th of 9, middle Rs 2.33 crore); and spending on planned activities is Rs 3.16 crore (4th of 9, middle Rs 2.17 crore). This equals 33.2% of planned cost (4th lowest of 9, middle 35.9%), leaving spending Rs 6.36 crore below plan. The cashbook records Rs 6.26 crore received and Rs 5.66 crore paid out, with 55.8% of payments linked to a planned activity, the 2nd highest of 9 districts (middle 47.0%).

The deficit is not spread evenly across themes. Rural housing shows 24 activities and Rs 2.13 crore planned, with nothing spent; drinking water shows 126 activities, Rs 2.61 crore planned and Rs 86.97 lakh spent; and sanitation shows 217 activities, Rs 1.54 crore planned and Rs 75.04 lakh spent. Measured against plan, Rural housing accounts for Rs 2.13 crore below plan, or 33.5% of the district’s Rs 6.36 crore shortfall, and Drinking water for Rs 1.74 crore below plan, or 27.4%, with 23 remaining focus areas together contributing Rs 2.48 crore below plan. Among 305 Rural housing activities across 9 districts, Koraput holds 7.9% yet carries Rs 2.13 crore below plan, accounting for 95.7% of the Rs 2.23 crore cross-district gap; the other 8 districts together contribute Rs 9.50 lakh. At 0.0%, Rural housing also records no spending against its plan. Additional sectors with zero spending include agriculture (48 activities, Rs 3.13 lakh planned), welfare of weaker sections (18 activities, Rs 1.45 lakh), technical training and vocational education (50 activities, Rs 1.06 lakh), public distribution system (23 activities, Rs 20,005), and animal husbandry (11 activities, Rs 1,869).

By block, Boipariguda records 647 activities, Rs 6.15 crore planned and Rs 1.41 crore spent (22.8% of plan), while Laxmipur records 808 activities, Rs 3.36 crore planned and Rs 1.75 crore spent (52.1%). Of the district’s Rs 6.36 crore spending gap, Boipariguda accounts for Rs 4.75 crore, or 74.7%, with Laxmipur contributing Rs 1.61 crore. The untied grant planned total of Rs 7.74 crore is similarly weighted, with Boipariguda holding Rs 5.23 crore (67.6%) against Laxmipur’s Rs 2.51 crore. On sanction-to-spending measures, Boipariguda is Rs 21.44 lakh below sanction (57.3%) and Laxmipur Rs 15.98 lakh (42.7%). Cost omissions are heavily in Laxmipur: 447 of 695 activities with no cost (64.3%) lie there, versus 248 in Boipariguda (35.7%).

The year 2023-2024 dominates the record. It holds 454 activities—of which 173 have no cost—Rs 4.90 crore planned, yet only Rs 50.50 lakh spent (10.3%). This year alone holds Rs 4.90 crore, or 51.5%, of the district’s Rs 9.51 crore planned cost. Its Rs 4.40 crore gap represents 69.2% of the district’s Rs 6.36 crore spending deficit. The remaining years are smaller and closer to plan: 2020-2021 (65 activities, Rs 90.07 lakh planned, Rs 67.32 lakh spent, 74.7%); 2021-2022 (81, Rs 96.05 lakh, Rs 60.78 lakh, 63.3%); 2022-2023 (82, Rs 71.44 lakh, Rs 52.17 lakh, 73.0%); 2024-2025 (440 activities with 325 lacking cost, Rs 78.50 lakh planned, Rs 56.69 lakh spent, 72.2%); and 2025-2026 (333 activities with 197 lacking cost, Rs 1.25 crore planned, Rs 28.29 lakh spent, 22.6%).

By theme, Water Sufficient Village holds 150 activities with Rs 2.80 crore planned and Rs 96.17 lakh spent; Self-sufficient Infrastructure in Village holds 531 activities with Rs 1.88 crore planned and Rs 90.58 lakh spent; Clean and Green Village holds 224 activities with Rs 1.61 crore planned and Rs 80.44 lakh spent; Village with Good Governance holds 112 activities with Rs 43.57 lakh planned and Rs 30.30 lakh spent; Child Friendly Village holds 191 activities with Rs 26.34 lakh planned and Rs 5.53 lakh spent; Poverty Free and Enhanced Livelihoods Village holds 98 activities and Rs 4.20 lakh planned, with nothing spent; and 149 activities have no LSDG theme mapped, carrying Rs 2.48 crore planned and only Rs 12.74 lakh spent. By grant source, tied grants account for Rs 1.78 crore (18.7%) and untied grants Rs 7.74 crore (81.3%) of planned costs. Approvals on file cover 281 activities for both administrative (19.3%, 4th of 9, middle 181) and technical approvals; by authority these are 256 by Sarpanch and 25 by BDO, with 5 activities recording an approval cost but no approval record. Funding sources with approvals include XV Finance Commission (184 approvals, Rs 2.24 crore sanctioned) and 5th State Finance Commission (97 approvals, Rs 1.26 crore).

Work-status records require attention. There are 282 works marked ongoing (4th of 9, middle 181), none marked completed, and none marked abandoned. Among these, 154 works planned in 2022-2023 or earlier remain ongoing, with Rs 1.80 crore spent against Rs 2.00 crore planned (90.1%). Photo evidence exists for 244 activities (615 uploads, 4th of 9, middle 166). Several other sectors also record no spending: family welfare (4 activities, Rs 1.20 lakh, fully spent) is the exception at full execution; maintenance of community systems records Rs 15.41 lakh spent against Rs 50.29 lakh planned; health Rs 16.09 lakh against Rs 43.55 lakh; roads Rs 10.33 lakh against Rs 17.27 lakh; and education Rs 10.31 lakh against Rs 20.61 lakh. The district covers 2 blocks and 2 Gram Panchayats in this 20-GP sample. An activity lacking an approval record is not known to be unapproved; the record may be missing. The data is drawn as of 2026-09-11; associations shown are descriptive, not causal.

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
- Its cashbook shows Rs 6.26 crore received and Rs 5.66 crore paid out.
- 55.8% of the payments are linked to a planned activity, the 2nd highest of 9 districts. The middle value is 47.0%.
- Rural housing: 24 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 126 activities, Rs 2.61 crore planned, Rs 86.97 lakh spent.
- Sanitation: 217 activities, Rs 1.54 crore planned, Rs 75.04 lakh spent.
- Agriculture: 48 activities and Rs 3.13 lakh planned, with nothing spent.
- Welfare of the weaker sections: 18 activities and Rs 1.45 lakh planned, with nothing spent.
- Technical training and vocational education: 50 activities and Rs 1.06 lakh planned, with nothing spent.
- Public distribution system: 23 activities and Rs 20,005 planned, with nothing spent.
- Animal husbandry: 11 activities and Rs 1,869 planned, with nothing spent.
- Boipariguda block: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan.
- Laxmipur block: 808 activities, Rs 3.36 crore planned, Rs 1.75 crore spent, 52.1% of the plan.
- Of the planned cost, Rs 1.78 crore is tied grant (18.7%) and Rs 7.74 crore is untied grant (81.3%).
- In 2023-2024: 454 activities (173 with no cost), Rs 4.90 crore planned, Rs 50.50 lakh spent, 10.3% of the plan.
- In 2020-2021: 65 activities, Rs 90.07 lakh planned, Rs 67.32 lakh spent, 74.7% of the plan.
- In 2021-2022: 81 activities, Rs 96.05 lakh planned, Rs 60.78 lakh spent, 63.3% of the plan.
- In 2022-2023: 82 activities, Rs 71.44 lakh planned, Rs 52.17 lakh spent, 73.0% of the plan.
- In 2024-2025: 440 activities (325 with no cost), Rs 78.50 lakh planned, Rs 56.69 lakh spent, 72.2% of the plan.
- In 2025-2026: 333 activities (197 with no cost), Rs 1.25 crore planned, Rs 28.29 lakh spent, 22.6% of the plan.
- Theme 4 - Water Sufficient Village: 150 activities, Rs 2.80 crore planned, Rs 96.17 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 531 activities, Rs 1.88 crore planned, Rs 90.58 lakh spent.
- Theme 5 - Clean and Green Village: 224 activities, Rs 1.61 crore planned, Rs 80.44 lakh spent.
- Theme 8 - Village with Good Governance: 112 activities, Rs 43.57 lakh planned, Rs 30.30 lakh spent.
- Theme 3 - Child Friendly Village: 191 activities, Rs 26.34 lakh planned, Rs 5.53 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 98 activities and Rs 4.20 lakh planned, with nothing spent.
- Unmapped theme: 149 activities, Rs 2.48 crore planned, Rs 12.74 lakh spent.
- 149 activities have no LSDG theme mapped; their planned cost is Rs 2.48 crore.
- 281 of the 1,455 activities (19.3%) have an administrative approval on file, the 4th most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 281 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 256, BDO 25.
- 5 activities have an approval cost recorded with no approval record.
- XV Finance Commission: 184 approvals, Rs 2.24 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 97 approvals, Rs 1.26 crore sanctioned.
- 282 works are marked ongoing, the 4th most of 9 districts. The middle value is 181.
- No works are marked completed.
- No works are marked abandoned.
- 154 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.80 crore of their Rs 2.00 crore planned cost has been spent (90.1%).
- 244 activities have photo evidence (615 uploads), the 4th most of 9 districts. The middle value is 166.
- Family welfare: 4 activities, Rs 1.20 lakh planned, Rs 1.20 lakh spent.
- Maintenance of community system: 81 activities, Rs 50.29 lakh planned, Rs 15.41 lakh spent.
- Health: 224 activities, Rs 43.55 lakh planned, Rs 16.09 lakh spent.
- Roads: 20 activities, Rs 17.27 lakh planned, Rs 10.33 lakh spent.
- Education: 65 activities, Rs 20.61 lakh planned, Rs 10.31 lakh spent.
- Koraput district has 2 blocks and 2 Gram Panchayats in the data.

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

- used 8 of 8 findings, 1222 words, 47 sentences, 26.0 words per sentence, 223 figures, 50% of the handed figures, 2 tries
- place facts used (63 of 64): A1, A2, A3, A4, A5, A6, A7, F1, F2, D, H2, CT, E1, E2, E3, E5, E4, B, B, B, B, B, B, D, CT, CT, CT, CT, CT, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, G1, G3, DS, DS, J, J, C, C, C, C, C, C, C

In Sundargarh district, 1,129 planned activities are on record, the 5th most of 9 districts, with a middle value for the 9 districts of 1,129. 623 of them (55.2%) have no cost attached. The planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts (the middle value is Rs 5.95 crore); Rs 2.07 crore has been sanctioned for activities with an approval on file, also the 3rd lowest (the middle value is Rs 2.33 crore); and spending on planned activities is Rs 1.69 crore, the 3rd lowest (the middle value is Rs 2.17 crore). Spending equals 43.5% of planned cost, the 3rd highest of 9 districts (the middle value is 35.9%), leaving spending Rs 2.19 crore below plan. The gap is split across the two Gram Panchayats in the sample without either dominating: Karuabahal accounts for 58.6% (Rs 1.28 crore below plan) and Haldikudar for 41.4% (Rs 90.62 lakh below plan). Measured against sanction, the district is Rs 37.66 lakh below sanction, with Haldikudar at 65.9% (Rs 24.83 lakh) and Karuabahal at 34.1% (Rs 12.82 lakh).

The records behind these totals are incomplete. Only 162 of 1,129 activities (14.3%) have an administrative approval on file — the 3rd fewest of 9 districts (the middle value is 181) — and 162 also have technical approval. Of the approvals that do exist, 123 were made by Sarpanch, 37 by Gram Panchayat, and 2 by BDO. Consequently, 967 rows carry no sanctioning authority; they are counted as (not recorded) and account for Rs 1.81 crore of the Rs 2.19 crore below-plan gap (82.8%). There are also 99 activities with no LSDG theme mapped, carrying a planned cost of Rs 33.62 lakh. Work-status tracking is weak: 160 works are marked ongoing (the 4th fewest of 9 districts; the middle value is 181), none are marked completed, and 17 are marked abandoned with Rs 29.26 lakh planned, 7 of those planned in 2021-2022. Among the older works, 95 activities planned in 2022-2023 or earlier remain ongoing; Rs 94.33 lakh of their Rs 1.18 crore planned cost has been spent (80.3%). Photo evidence is limited: 103 activities have photo evidence (603 uploads), the 3rd fewest of 9 districts (the middle value is 166).

Year-by-year figures show rising activity counts but persistent cost gaps. In 2020-2021 there were 45 activities with Rs 62.66 lakh planned and Rs 29.84 lakh spent (47.6%); 2021-2022 had 51 activities, Rs 68.24 lakh planned and Rs 34.19 lakh spent (50.1%); and 2022-2023 had 68 activities, Rs 63.45 lakh planned and Rs 30.31 lakh spent (47.8%). In 2023-2024 the count jumped to 363 activities (222 with no cost), with Rs 55.73 lakh planned and Rs 28.39 lakh spent (50.9%). In 2024-2025 there were 245 activities (148 with no cost), Rs 87.63 lakh planned and Rs 28.13 lakh spent (32.1%). In 2025-2026 there are 357 activities (253 with no cost), Rs 50.17 lakh planned and Rs 18.01 lakh spent (35.9%).

Of the planned cost, Rs 1.29 crore is tied grant (33.3%) and Rs 2.59 crore is untied grant (66.7%). Untied-grant spending by LSDG theme is led by Theme 6 - Self-sufficient Infrastructure in Village (Rs 1.37 crore planned, Rs 82.21 lakh spent over 236 activities); Theme 4 - Water Sufficient Village (Rs 1.04 crore planned, Rs 39.63 lakh spent over 98 activities); Theme 5 - Clean and Green Village (Rs 80.40 lakh planned, Rs 25.22 lakh spent over 210 activities); Theme 8 - Village with Good Governance (Rs 15.86 lakh planned, Rs 7.84 lakh spent over 378 activities); Theme 3 - Child Friendly Village (Rs 13.65 lakh planned, Rs 4.61 lakh spent over 57 activities); and Theme 1 - Poverty Free and Enhanced Livelihoods Village (Rs 3.31 lakh planned, Rs 30,000 spent over 51 activities). By focus area, Roads account for Rs 57.84 lakh planned and Rs 39.90 lakh spent (24 activities); Drinking water for Rs 1.04 crore planned and Rs 39.63 lakh spent (88 activities); Sanitation for Rs 80.40 lakh planned and Rs 25.22 lakh spent (207 activities); and Maintenance of community system for Rs 32.28 lakh planned and Rs 17.93 lakh spent (61 activities).

Several sectors show zero spending despite plans. Rural housing has 15 activities and Rs 8.00 lakh planned, with nothing spent. Agriculture has 32 activities and Rs 3.00 lakh planned, with nothing spent. Libraries have 2 activities and Rs 3.00 lakh planned, with nothing spent. Rural electrification has 9 activities and Rs 2.00 lakh planned, with nothing spent. Markets and fairs have 1 activity and Rs 2.00 lakh planned, with nothing spent. Cultural activities have 1 activity and Rs 91,844 planned, with nothing spent. Technical training and vocational education has 19 activities, Rs 30,300 planned and Rs 30,000 spent. Poverty allevation programme has 371 activities and Rs 2,400 planned, with nothing spent. Animal husbandry has 4 activities and Rs 200 planned, with nothing spent. Public distribution system has 8 activities and Rs 200 planned, with nothing spent. Water Conservation has 10 activities and Rs 2 planned, with nothing spent. Fisheries has 2 activities and Rs 1 planned, with nothing spent. Fuel and fodder has 5 activities, with no planned cost and nothing spent. Non-conventional energy sources has 3 activities, with no planned cost and nothing spent. Small-scale industries has 1 activity, with no planned cost and nothing spent. Welfare of the weaker sections has 9 activities, with no planned cost and nothing spent.

Of the Rs 1.69 crore in voucher-linked spending, Roads account for Rs 39.90 lakh (23.6%) and Drinking water for Rs 39.63 lakh (23.5%). The cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid out. Of payments, 66.5% are linked to a planned activity — the highest of 9 districts (the middle value is 47.0%). Sanction sources for approved activities include XV Finance Commission (114 approvals, Rs 1.31 crore sanctioned) and 5TH STATE FINANCE COMMISSION (48 approvals, Rs 75.45 lakh sanctioned).

Within the two-block sample, Balisankara block has 547 activities, Rs 2.22 crore planned, Rs 93.75 lakh spent (42.2% of plan), and Lahunipara block has 582 activities, Rs 1.66 crore planned, Rs 75.12 lakh spent (45.3% of plan). Other sectors with recorded spending include Education (Rs 24.10 lakh planned, Rs 11.65 lakh spent; 29 activities); Administrative & Technical Support (Rs 22.70 lakh planned, Rs 9.06 lakh spent; 53 activities); GP Office Infrastructure (Rs 15.84 lakh planned, Rs 7.84 lakh spent; 7 activities); Women and child development (Rs 13.65 lakh planned, Rs 4.61 lakh spent; 57 activities); Social welfare (Rs 6.16 lakh planned, Rs 5.44 lakh spent; 26 activities); Land improvement (Rs 6.00 lakh planned, Rs 5.36 lakh spent; 33 activities); and Health (Rs 5.58 lakh planned, Rs 1.93 lakh spent; 52 activities).

What to check: reconcile the 623 activities without cost and the 99 unmapped-theme activities (Rs 33.62 lakh); confirm approvals and close the 967 rows lacking sanctioning authority that carry Rs 1.81 crore of the below-plan gap; verify the 160 ongoing and 17 abandoned works; check the 95 older works still open with Rs 94.33 lakh spent out of Rs 1.18 crore planned; and inspect the 103 activities with photo evidence and the zero-spending sectors — especially rural housing, agriculture, libraries, rural electrification, markets and fairs, and cultural activities — alongside the Rs 2.19 crore district-level gap. Note that activities lacking approvals on file are not confirmed unapproved; the record may simply be missing.

### L01 - What should I know about Kandhamal?

- used 4 of 8 findings, 1023 words, 21 sentences, 48.7 words per sentence, 267 figures, 84% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (3 of 62): D, H2, E4

In Kandhamal, the record points to consistently low delivery and thin documentation rather than high-volume execution. The district lists 573 planned activities — the 2nd fewest of 9 districts, against a middle value of 1,129 — with 241 of them carrying no cost attached. Among those, 167 have no cost in 2023-2024 alone, accounting for 69.3% of all costless activities in the sample. Planned cost stands at Rs 3.48 crore (2nd lowest; middle Rs 5.95 crore), sanctioned approvals reach only Rs 1.14 crore (lowest; middle Rs 2.33 crore), and actual spending on planned activities is Rs 58.17 lakh — also the lowest, with a middle value of Rs 2.17 crore. That is 16.7% of the plan, the lowest of the 9 districts against a middle of 35.9%, leaving Rs 2.90 crore unspent against plan.

Year by year, spending as a share of plan runs 25.3% in 2020-2021 (Rs 29.29 lakh planned, Rs 7.41 lakh spent), 33.5% in 2021-2022 (Rs 30.49 lakh / Rs 10.21 lakh), 32.7% in 2022-2023 (Rs 47.13 lakh / Rs 15.42 lakh), 11.3% in 2023-2024 (241 activities, 167 with no cost; Rs 87.75 lakh planned, Rs 9.95 lakh spent), 21.3% in 2024-2025 (123 activities, 32 with no cost; Rs 47.46 lakh planned, Rs 10.09 lakh spent), and 4.8% in 2025-2026 (106 activities, 42 with no cost; Rs 1.06 crore planned, Rs 5.10 lakh spent) [p-district-318-B-2020-2021, p-district-318-B-2021-2022, p-district-318-B-2022-2023, p-district-318-B-2023-2024, p-district-318-B-2024-2025, p-district-318-B-2025-2026]. Sectorally, Drinking water holds 80 activities and Rs 89.50 lakh planned with Rs 18.76 lakh spent; Maintenance of community system 71 activities and Rs 68.83 lakh with Rs 13.70 lakh spent; Roads show 4 activities and Rs 33.50 lakh planned but nothing spent; and Land improvement records Rs 46.25 lakh planned against Rs 98,599 spent [p-district-318-C-drinking-water, p-district-318-C-maintenance-of-community-system, p-district-318-C-roads, p-district-318-C-land-improvement]. Other sectors — Sanitation (111 activities, Rs 32.68 lakh planned, Rs 6.65 lakh spent), Water Conservation (24 / Rs 20.31 lakh / Rs 4.18 lakh), Education (34 / Rs 20.29 lakh / Rs 6.82 lakh), Health (63 / Rs 16.62 lakh / Rs 1.52 lakh), Women and child development (57 / Rs 7.02 lakh / Rs 66,579 spent), Rural electrification (6 / Rs 4.05 lakh / Rs 1.00 lakh), GP Office Infrastructure (5 / Rs 3.14 lakh / Rs 1.89 lakh), Administrative & Technical Support (5 / Rs 2.88 lakh planned with nothing spent), Cultural activities (2 / Rs 1.50 lakh / Rs 48,908 spent), Markets and fairs (3 / Rs 1.32 lakh / Rs 1.30 lakh), Social welfare (22 / Rs 39,242 / Rs 20,369), Poverty allevation programme (25 / Rs 1,500 planned with nothing spent), and multiple sectors (Agriculture 13, Animal husbandry 2, Fisheries 1, Fuel and fodder 3, Non-conventional energy sources 1, Public distribution system 4, Rural housing 5, Technical training and vocational education 8, Welfare of the weaker sections 9) with no planned cost and nothing spent — add further gaps [p-district-318-C-sanitation, p-district-318-C-water-conservation, p-district-318-C-education, p-district-318-C-health, p-district-318-C-women-and-child-development, p-district-318-C-rural-electrification, p-district-318-C-gp-office-infrastructure, p-district-318-C-administrative-technical-support, p-district-318-C-cultural-activities, p-district-318-C-markets-and-fairs, p-district-318-C-social-welfare, p-district-318-C-poverty-allevation-programme, p-district-318-C-agriculture, p-district-318-C-animal-husbandry, p-district-318-C-fisheries, p-district-318-C-fuel-and-fodder, p-district-318-C-non-conventional-energy-sources, p-district-318-C-public-distribution-system, p-district-318-C-rural-housing, p-district-318-C-technical-training-and-vocationa, p-district-318-C-welfare-of-the-weaker-sections]. By theme, Self-sufficient Infrastructure in Village (215 activities, Rs 1.90 crore planned, Rs 24.23 lakh spent) and Water Sufficient Village (104 activities, Rs 1.10 crore planned, Rs 22.94 lakh spent) dominate planned outlay, while Clean and Green Village (112 / Rs 32.68 lakh / Rs 6.65 lakh), Child Friendly Village (57 / Rs 7.02 lakh / Rs 66,579 spent), Good Governance (30 / Rs 3.15 lakh / Rs 1.89 lakh), and Unmapped theme (34 / Rs 5.70 lakh / Rs 1.79 lakh) are smaller; Poverty Free and Enhanced Livelihoods Village (21 activities) shows no planned cost and nothing spent [p-district-318-CT-6, p-district-318-CT-4, p-district-318-CT-5, p-district-318-CT-3, p-district-318-CT-unmapped, p-district-318-CT-8, p-district-318-CT-1]. Funding is 80.3% untied grant (Rs 2.80 crore) and 19.7% tied grant (Rs 68.50 lakh); tied grant is split 57.6% Drinking water (Rs 39.48 lakh) and 42.4% Sanitation (Rs 29.01 lakh). Of approvals on file, 135 are by Sarpanch (with 1 by S); 96 approvals fall under XV Finance Commission (Rs 79.40 lakh sanctioned) and 40 under 5TH STATE FINANCE COMMISSION (Rs 34.83 lakh sanctioned) [p-district-318-DS-xv-finance-commission, p-district-318-DS-5th-state-finance-commission]. The cashbook records Rs 1.69 crore received and Rs 1.24 crore paid out, with 47.0% of payments linked to a planned activity — matching the 9-district middle value. Record reconciliation needs attention: 437 activities carry no scheme on file and 437 carry no fund component on file; 34 activities have no LSDG theme mapped (Rs 5.70 lakh planned); 2 activities show an approval cost with no approval record, and 136 activities have an administrative approval on file — the 2nd fewest of 9 districts (middle 181; an activity without approval on file is not necessarily unapproved, only that the record may be missing) — with 136 also holding technical approval. Work status shows 132 marked ongoing (2nd fewest; middle 181), 3 of the 17 completed works in the whole sample, 17 marked abandoned (Rs 24.81 lakh planned, 16 planned in 2022-2023), and 42 works planned in 2022-2023 or earlier still marked ongoing with Rs 24.82 lakh of Rs 38.51 lakh planned cost spent (64.4%) [p-district-318-E1, p-district-318-E2, p-district-318-E3, p-district-318-E4, p-district-318-E5]. Photo evidence is weakest: 75 activities have uploads (239 total), the fewest of 9 districts against a middle of 166. The sample covers only Khajuripada block — 1 block and 1 Gram Panchayat — containing all 573 activities, Rs 3.48 crore planned, Rs 58.17 lakh spent, at 16.7%. The untied grant of Rs 2.80 crore is spread across 7 LSDG theme values, with Theme 6 holding 67.9% (Rs 1.90 crore) and the remaining 6 together Rs 89.87 lakh. Planned cost of Rs 3.48 crore spans 25 focus areas without one dominant outlier: Drinking water (25.7%, Rs 89.50 lakh) and Maintenance of community system (19.8%, Rs 68.83 lakh) are largest, the rest together Rs 1.90 crore. Spending linked to planned activities totals Rs 51.44 lakh across 6 fiscal years, with 2025-2026 the largest at 30.1% (Rs 15.49 lakh) and 2024-2025 next at 25.9% (Rs 13.34 lakh). Among 132 ongoing activities, Theme 4 accounts for 40.2% (53) and Theme 5 for 28.0% (37). Overall, Kandhamal requires reconciliation of approvals, scheme and theme mapping, cost attribution for 2023-2024, and verification of long-running works still marked ongoing.

What the officer sees instead:

```
Kandhamal district
- Approvals on file, by who approved: Sarpanch 135, S 1.
- 34 activities have no LSDG theme mapped; their planned cost is Rs 5.70 lakh.
- 75 activities have photo evidence (239 uploads), the fewest of 9 districts. The middle value is 166.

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

- used 12 of 12 findings, 593 words, 17 sentences, 34.9 words per sentence, 74 figures, 96% of the handed figures, 1 tries

Across the 20-Gram-Panchayat sample, spending totals differ markedly by record system and year, with Rangeilunda, Barpali and Bhubaneswar repeatedly among the largest blocks, though the gap between spending share and record share varies by dataset. In fiscal year 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh across 16 blocks: Rangeilunda accounts for 38.4% (Rs 16.28 lakh) and Barpali 25.7% (Rs 10.91 lakh), while the remaining 14 blocks together hold Rs 15.24 lakh; Rangeilunda holds 8.7% of the 1,418 vouchers behind these totals, against 38.4% of spending linked to a planned activity. In fiscal year 2021-2022, the same measure totals Rs 4.16 crore, with Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh), the rest combining for Rs 2.93 crore; Barpali holds 4.3% of the 1,318 vouchers, against 18.3% of spending linked to a planned activity. Within the Gram Panchayat Report Card by Year, overall spending totals Rs 25.35 crore: Bhubaneswar is 13.1% (Rs 3.33 crore) and Rangeilunda 10.8% (Rs 2.73 crore), the other 14 together accounting for Rs 19.29 crore; Bhubaneswar holds 10.4% of the 12,704 activities, against 13.1% of spending. Monthly Money Flows by Gram Panchayat show Rs 24.00 crore in total, with Bhubaneswar at 13.6% (Rs 3.26 crore) and Rangeilunda at 10.7% (Rs 2.57 crore) among 8,529 vouchers, where Bhubaneswar holds 25.0% of vouchers against 13.6% of spending linked to a planned activity. In Gram Panchayat Profile records, spending measured against plan shows Rs 51.96 crore below plan across 16 blocks: Rangeilunda is Rs 9.11 crore below plan (17.5%), Kalimela Rs 5.90 crore (11.3%), with the remaining blocks together Rs 36.96 crore below plan; Rangeilunda holds 9.2% of 12,704 activities, against 17.5% of the gap measured against plan.

Block-level patterns are largely consistent but include clear exceptions. Spending linked to a planned activity is increasing over calendar quarter in 9 of 16 blocks, with Barpali, Bheden, Rangeilunda and four others showing different patterns. WORK ONGOING accounts for the majority of voucher-linked spending among activity status values in 14 of 16 blocks, except in Boipariguda and Laxmipur where no clear pattern appears. Spending measured against plan is spread evenly across fund component values in 15 of 16 blocks; only Khallikote is uneven. Similarly, spending measured against sanction is spread evenly across type of work values in 14 of 16 blocks, with uneven distribution only in Khallikote and Laxmipur. On comparative measures, Bheden leads across 6 of 9 measures among blocks, except for spending linked to a planned activity, sanction records and sanctioned amount, where Barpali leads. Bhubaneswar and Rangeilunda together lead in 5 of 9 measures, with Rangeilunda and Tangi Choudwar leading on payment_amount_mean and different patterns on receipt_amount_mean and sanction records. In cashbook records, Bhubaneswar has the highest money paid out in 4 of 6 fiscal years, with 2024-2025 showing no clear pattern and 2025-2026 a different pattern.

For review priorities, officials should reconcile Rangeilunda’s consistently large spending share against its smaller voucher and activity shares across the 2020-2021, 2021-2022 and profile datasets, examine Barpali’s high linked spending and sanction records against its low 4.3% voucher presence, and verify Bhubaneswar’s large voucher base (25.0%) relative to its spending and cashbook outflows. Block-level checks are specifically warranted in Barpali, Bheden and Rangeilunda on quarterly spending patterns, in Boipariguda and Laxmipur on activity-status distributions, in Khallikote on fund-component spread for both plan-linked spending and sanction-linked spending, and in Laxmipur on work-type spread against sanctions. All figures reflect the 20-Gram-Panchayat sample as of 2026-09-11; the patterns observed are associations in the records and do not establish causation.

### L03 - What is unusual about water supply works?

- used 11 of 11 findings, 340 words, 9 sentences, 37.8 words per sentence, 50 figures, 71% of the handed figures, 2 tries

Water supply works show concentrated financial gaps and weak documentation in the 20-Gram-Panchayat sample, analysed as of 2026-09-11. Drinking water supply structure carries Rs 66.60 lakh below sanction—47.8% of Rs 1.39 crore in theme-level spending below sanction for Theme 4 - Water Sufficient Village—along with Rs 53.00 lakh below sanction for Water Sources & Structures, leaving Rs 19.79 lakh below sanction across 11 remaining values with Drinking water supply structure holding 20.5% of 1,575 activities but 47.8% of the gap. Within the category, spending measured against plan reaches Rs 2.26 crore below plan, with Laxmipur at Rs 34.96 lakh (15.5%) and Bandhpali at Rs 24.70 lakh (10.9%), and spending measured against sanction reaches Rs 66.60 lakh below sanction, with Andhrua at Rs 14.10 lakh (21.2%) and Itipur at Rs 6.39 lakh (9.6%). These shortfalls are linked to missing records: 69.8% of the Rs 2.26 crore plan gap—Rs 1.58 crore—falls under (not recorded) sanctioning authority across 104 rows, and the full Rs 3.77 lakh of planned money on abandoned works is tied to that same missing authority. Actual voucher-linked spending totals Rs 2.42 crore, led by Sharagada at Rs 31.18 lakh (12.9%) and Kalimela at Rs 20.83 lakh (8.6%) across 323 activities. SC-labelled spending is isolated: Kalyansinghpur accounts for 100.0%—Rs 1.79 lakh—of the Rs 1.79 lakh total. Abandoned works are confined to Chikilli at Rs 2.15 lakh (57.2%) and Govindapur at Rs 1.61 lakh (42.8%), together making up the Rs 3.77 lakh total. Among districts, Drinking water and Sanitation rank lowest in spending measured against sanction in 7 of 9 districts, except Ganjam and Rayagada; across 19 of 20 Gram Panchayats Drinking water and Sanitation lead tied grant planned, with Bheden the exception; and in 18 of 20, Theme 6 - Self-sufficient Infrastructure in Village leads untied grant planned, except Boipariguda and Kalimela, where Theme 4 - Water Sufficient Village leads. No causal relationships are indicated; the figures show where spending, sanctions, and records diverge, particularly in water supply, and point to incomplete authority documentation and uneven geographic distribution for reconciliation.

### L04 - what should I know about Cuttack?

- used 8 of 8 findings, 940 words, 25 sentences, 37.6 words per sentence, 198 figures, 94% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (54 of 63): A1, A3, A7, A4, I4, J, J, C, C, D, C, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, CT, CT, CT, B, B, B, B, B, B, E1, E2, E3, E5, E4, F1, F2, D, DS, DS, H1, H2, G1, G3, A2

Cuttack is a 20-Gram-Panchayat sample with records from 2 blocks and 2 Gram Panchayats, containing 1,104 planned activities, the 4th fewest among 9 districts, at a median of 1,129. Of these, 465 (42.1%) carry no cost, producing a planned cost of Rs 5.35 crore, the 4th lowest (median Rs 5.95 crore), which is Rs 3.18 crore below spending. Actual spending is Rs 2.17 crore, the 5th highest and matching the median (median Rs 2.17 crore, 5th of 9); this is 40.5% of the planned cost, the 4th highest (median 35.9%). Sanctions on file cover Rs 2.33 crore, also at the median (5th of 9).

The 20-GP sample draws on two blocks and two Gram Panchayats; Dadhapatna holds 51.2% of the 1,104 activities but 57.1% of the Rs 2.17 crore spending, against Govindapur at 48.8% of activities and 42.9% of spending. By planned cost, Govindapur accounts for 56.2% (Rs 3.00 crore) versus Dadhapatna at 43.8% (Rs 2.34 crore). The Rs 3.18 crore gap below plan is spread across both: Govindapur at 65.3% (Rs 2.07 crore) with spending at 30.9% of its plan, and Dadhapatna at 34.7% (Rs 1.10 crore). Reported population totals 6,003, with Govindapur at 71.1% (4,269 people) and Dadhapatna at 1,734 (28.9%).

In the planning portfolio, sanitation dominates with 343 activities (31.1%), followed by maintenance of community system with 162 (14.7%), against 599 across the other 23 focus areas. The untied grant is Rs 3.69 crore, with 30.9% tied (Rs 1.65 crore) and 69.1% untied; roads claim 41.6% of that untied amount (Rs 1.53 crore) despite only 5.9% of activities, while maintenance of community system takes 11.3% (Rs 41.62 lakh), and the remaining 23 focus areas together hold Rs 1.74 crore. By LSDG theme, Theme 6 - Self-sufficient Infrastructure in Village holds 84.3% of untied grant planned (Rs 3.11 crore) across 43.6% of activities, with the remaining six themes together at Rs 58.05 lakh.

Spending patterns diverge widely. Roads spent Rs 55.04 lakh of Rs 1.53 crore planned; drinking water Rs 49.66 lakh of Rs 92.11 lakh; sanitation only Rs 23.63 lakh of Rs 91.72 lakh; health Rs 4.91 lakh of Rs 28.41 lakh; education Rs 3.64 lakh of Rs 16.75 lakh; and social welfare Rs 28.19 lakh of Rs 41.21 lakh. Several categories recorded nothing spent despite allocations: water conservation (6 activities, Rs 1.09 lakh), libraries (2, Rs 1.01 lakh), agriculture (20, Rs 1.00 lakh), social forestry and farm forestry (1, Rs 1.00 lakh), GP Office Infrastructure (11, Rs 24.28 lakh planned but Rs 16.89 lakh spent, not zero, but low), while animal husbandry, fuel and fodder, khadi, public distribution system, rural housing, technical training and vocational education, and welfare of the weaker sections show no planned cost and nothing spent. The general-component spending of Rs 2.38 crore is led by roads at Rs 57.60 lakh (24.2%) and drinking water at Rs 54.22 lakh (22.7%), with the remaining 23 focus areas together at Rs 1.27 crore. Theme-level spending shows Theme 6 at Rs 1.23 crore of Rs 3.11 crore; Theme 4 (Water Sufficient Village) at Rs 49.66 lakh of Rs 93.20 lakh; Theme 5 (Clean and Green Village) at Rs 23.63 lakh of Rs 91.72 lakh; Theme 8 (Village with Good Governance) at Rs 17.01 lakh of Rs 25.41 lakh; and Theme 3 (Child Friendly Village) at only Rs 93,456 of Rs 5.03 lakh. Theme 1 (Poverty Free and Enhanced Livelihoods Village) shows 34 activities and Rs 1.00 lakh planned with nothing spent, while 38 unmapped-theme activities hold Rs 7.02 lakh planned with Rs 2.63 lakh spent.

Year-wise, 2023-2024 dominates with 551 activities (275 with no cost), Rs 1.30 crore planned, and only Rs 33.19 lakh spent (25.5%); 2020-2021 had 56 activities with Rs 1.50 crore planned and Rs 48.66 lakh spent (32.3%); 2021-2022 had 68 activities with Rs 78.40 lakh planned and Rs 38.57 lakh spent (49.2%); 2022-2023 had 43 activities with Rs 58.26 lakh planned and Rs 37.63 lakh spent (64.6%); 2024-2025 had 223 activities (103 with no cost), Rs 62.77 lakh planned and Rs 30.21 lakh spent (48.1%); and 2025-2026 had 163 activities (87 with no cost), Rs 54.51 lakh planned and Rs 28.40 lakh spent (52.1%).

Work-status records show 181 works marked ongoing, the 5th most of 9 districts at the median of 181, with no works marked completed and 125 marked abandoned carrying Rs 47.92 lakh planned, of which 95 were planned in 2023-2024. Among 90 works planned in 2022-2023 or earlier still marked ongoing, Rs 1.24 crore of their Rs 1.34 crore planned cost has been spent (92.1%). Photo evidence exists for 166 activities with 394 uploads, the 5th most (median 166).

Administrative approvals cover 181 activities (16.4%), the 5th most at the median of 181 (median 181 of 9), with technical approvals also at 181, both by Sarpanch (181) and 130 approvals under XV Finance Commission (Rs 1.61 crore sanctioned) plus 51 under 5TH STATE FINANCE COMMISSION (Rs 71.97 lakh sanctioned). Three activities have an approval cost recorded with no approval record, and 38 have no LSDG theme mapped (Rs 7.02 lakh planned).

The cashbook records Rs 8.58 crore received and Rs 9.11 crore paid out; only 23.8% of payments are linked to a planned activity, the 2nd lowest of 9 districts (median 47.0%).

These patterns indicate that in this 20-GP sample, records should be reconciled for the high share of activities lacking cost (42.1%), the absence of completed works, the 125 abandoned works (particularly 95 from 2023-2024), the 90 older works still marked ongoing with 92.1% of cost spent, the 38 unmapped-theme activities, and the low linkage of payments to planned activities, without attributing these conditions to any specific cause.

What the officer sees instead:

```
Cuttack district
- Cuttack district has 1,104 planned activities, the 4th fewest of 9 districts. The middle value for these 9 is 1,129.
- Its planned cost is Rs 5.35 crore, the 4th lowest of 9 districts. The middle value is Rs 5.95 crore.
- Spending is Rs 3.18 crore below plan.
- Rs 2.33 crore has been sanctioned for the activities with an approval on file, the 5th highest of 9 districts. The middle value is Rs 2.33 crore.
- Cuttack district has 2 blocks and 2 Gram Panchayats in the data.
- Tangi Choudwar block: 539 activities, Rs 3.00 crore planned, Rs 92.85 lakh spent, 30.9% of the plan.
- Baranga block: 565 activities, Rs 2.34 crore planned, Rs 1.24 crore spent, 52.9% of the plan.
- Sanitation: 343 activities, Rs 91.72 lakh planned, Rs 23.63 lakh spent.
- Maintenance of community system: 162 activities, Rs 41.62 lakh planned, Rs 14.47 lakh spent.
- Of the planned cost, Rs 1.65 crore is tied grant (30.9%) and Rs 3.69 crore is untied grant (69.1%).
- Roads: 65 activities, Rs 1.53 crore planned, Rs 55.04 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 481 activities, Rs 3.11 crore planned, Rs 1.23 crore spent.
- Drinking water: 103 activities, Rs 92.11 lakh planned, Rs 49.66 lakh spent.
- Health: 108 activities, Rs 28.41 lakh planned, Rs 4.91 lakh spent.
- Education: 37 activities, Rs 16.75 lakh planned, Rs 3.64 lakh spent.
- Social welfare: 51 activities, Rs 41.21 lakh planned, Rs 28.19 lakh spent.
- Water Conservation: 6 activities and Rs 1.09 lakh planned, with nothing spent.
- Libraries: 2 activities and Rs 1.01 lakh planned, with nothing spent.
- Agriculture: 20 activities and Rs 1.00 lakh planned, with nothing spent.
- Social forestry and farm forestry: 1 activity and Rs 1.00 lakh planned, with nothing spent.
- Animal husbandry: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 9 activities, with no planned cost and nothing spent.
- Khadi: 2 activities, with no planned cost and nothing spent.
- Public distribution system: 2 activities, with no planned cost and nothing spent.
- Rural housing: 6 activities, with no planned cost and nothing spent.
- Technical training and vocational education: 14 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 2 activities, with no planned cost and nothing spent.
- Theme 4 - Water Sufficient Village: 109 activities, Rs 93.20 lakh planned, Rs 49.66 lakh spent.
- Theme 5 - Clean and Green Village: 343 activities, Rs 91.72 lakh planned, Rs 23.63 lakh spent.
- Theme 8 - Village with Good Governance: 49 activities, Rs 25.41 lakh planned, Rs 17.01 lakh spent.
- Theme 3 - Child Friendly Village: 50 activities, Rs 5.03 lakh planned, Rs 93,456 spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 34 activities and Rs 1.00 lakh planned, with nothing spent.
- Unmapped theme: 38 activities, Rs 7.02 lakh planned, Rs 2.63 lakh spent.
- In 2023-2024: 551 activities (275 with no cost), Rs 1.30 crore planned, Rs 33.19 lakh spent, 25.5% of the plan.
- In 2020-2021: 56 activities, Rs 1.50 crore planned, Rs 48.66 lakh spent, 32.3% of the plan.
- In 2021-2022: 68 activities, Rs 78.40 lakh planned, Rs 38.57 lakh spent, 49.2% of the plan.
- In 2022-2023: 43 activities, Rs 58.26 lakh planned, Rs 37.63 lakh spent, 64.6% of the plan.
- In 2024-2025: 223 activities (103 with no cost), Rs 62.77 lakh planned, Rs 30.21 lakh spent, 48.1% of the plan.
- In 2025-2026: 163 activities (87 with no cost), Rs 54.51 lakh planned, Rs 28.40 lakh spent, 52.1% of the plan.
- 181 works are marked ongoing, the 5th most of 9 districts. The middle value is 181.
- No works are marked completed.
- 125 works are marked abandoned, with Rs 47.92 lakh planned on them. 95 of them were planned in 2023-2024.
- 90 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.24 crore of their Rs 1.34 crore planned cost has been spent (92.1%).
- 166 activities have photo evidence (394 uploads), the 5th most of 9 districts. The middle value is 166.
- 181 of the 1,104 activities (16.4%) have an administrative approval on file, the 5th most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 181 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 181.
- XV Finance Commission: 130 approvals, Rs 1.61 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 51 approvals, Rs 71.97 lakh sanctioned.
- 3 activities have an approval cost recorded with no approval record.
- 38 activities have no LSDG theme mapped; their planned cost is Rs 7.02 lakh.
- Its cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out.
- 23.8% of the payments are linked to a planned activity, the 2nd lowest of 9 districts. The middle value is 47.0%.
- 465 of them (42.1%) have no cost attached.

- Within district Cuttack, spending totals Rs 2.17 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Dadhapatna at 57.1% (Rs 1.24 crore), then Govindapur at 42.9% (Rs 92.85 lakh). For size: Dadhapatna holds 51.2% of the 1,104 activities behind these totals, against 57.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, planned cost totals Rs 5.35 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 56.2% (Rs 3.00 crore), then Dadhapatna at 43.8% (Rs 2.34 crore). For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 56.2% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, untied grant planned totals Rs 3.69 crore across 25 focus area values. It is spread across them without one standing out: the largest is Roads at 41.6% (Rs 1.53 crore), then Maintenance of community system at 11.3% (Rs 41.62 lakh). The remaining 23 together account for Rs 1.74 crore. For size: Roads holds 5.9% of the 1,104 activities behind these totals, against 41.6% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, spending, general component totals Rs 2.38 crore across 25 focus area values. It is spread across them without one standing out: the largest is Roads at 24.2% (Rs 57.60 lakh), then Drinking water at 22.7% (Rs 54.22 lakh). The remaining 23 together account for Rs 1.27 crore. For size: Roads holds 5.9% of the 1,104 activities behind these totals, against 24.2% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, reported population totals 6,003 people across 2 Gram Panchayats. It is concentrated: Govindapur accounts for 71.1% of it (4,269 people). The one remaining, Dadhapatna, accounts for 1,734 people. For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 71.1% of reported population -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, spending measured against plan totals Rs 3.18 crore below plan across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 65.3% (Rs 2.07 crore below plan), then Dadhapatna at 34.7% (Rs 1.10 crore below plan). For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 65.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Govindapur is 30.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, activities planned totals 1,104 activities across 25 focus area values. It is spread across them without one standing out: the largest is Sanitation at 31.1% (343 activities), then Maintenance of community system at 14.7% (162 activities). The remaining 23 together account for 599 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, untied grant planned totals Rs 3.69 crore across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 84.3% of it (Rs 3.11 crore). The remaining 6 together account for Rs 58.05 lakh. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 43.6% of the 1,104 activities behind these totals, against 84.3% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 353 words, 9 sentences, 39.2 words per sentence, 48 figures, 97% of the handed figures, 1 tries

Sanctions are distributed differently by authority and district across the 20 Gram Panchayats sampled as of 2026-09-11. Under Sarpanch, sanctioned amounts total Rs 16.77 crore across 9 districts and spread without one district standing out: Khordha is the largest at 21.7% (Rs 3.64 crore) and Koraput is second at 19.0% (Rs 3.19 crore), with the remaining 7 districts together accounting for Rs 9.94 crore; Khordha holds 23.3% of the 1,319 activities behind these totals, against 21.7% of sanctioned amount, so a group’s total grows with how much of the work it holds. Under BDO, Rs 5.36 crore is spread over only 4 districts and is heavily concentrated: Bargarh accounts for 68.8% (Rs 3.69 crore), with the remaining 3 together at Rs 1.68 crore, and Bargarh holds 66.0% of the 347 activities. Separately, within Monthly Money Flows by Gram Panchayat, 2,040 sanction records span 9 districts without a single dominant district—Bargarh at 17.7% (362) and Ganjam at 17.5% (356)—while Bargarh holds 18.1% of the 8,529 vouchers behind these totals, against 17.7% of sanction records.

Output-type patterns are consistent in 7 of 9 districts for Code 101 carrying the highest sanctioned amount, and in 8 of 9 districts for Code 101 and Code 105 leading together, except in Malkangiri where Code 101 and Code 104 lead. Work-type patterns are also uniform: in 7 of 9 districts, New/Fresh carries the highest sanctioned amount. By contrast, Khordha and Ganjam are repeated exceptions across these categories, showing different patterns in both sanctioned amount and output-type and work-type classifications, and both districts also show no clear fiscal-year pattern in sanction trends. At the district level, sanctioned amounts are decreasing over fiscal year in 5 of 9 districts, with Kandhamal increasing and Khordha, Ganjam, and 1 other district showing no clear pattern; the same holds for average sanctioned amount per Gram Panchayat-year, which is decreasing in 5 of 9 districts, with Kandhamal increasing and Khordha, Ganjam, and 1 other district unclear. Taken together, BDO sanctions warrant closer reconciliation with Bargarh, while Khordha, Ganjam, Kandhamal, and Malkangiri deviate consistently enough across amounts, output codes, and trends to merit direct record checks.

### L06 - What should I know about Kalimela?

- used 8 of 8 findings, 1045 words, 23 sentences, 45.4 words per sentence, 210 figures, 85% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (58 of 61): A1, A3, A6, A7, J, A2, F1, D, B, B, B, B, B, B, E1, E2, E3, E5, E4, D, DS, DS, DS, A4, CT, CT, CT, CT, CT, CT, H2, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, G1, G3

Kalimela block contains a single Gram Panchayat, Kalimela GP, with 852 planned activities and a planned cost of Rs 7.65 crore — the 5th-largest activity count and 2nd-highest planned outlay among 16 blocks — but actual spending of Rs 1.76 crore reaches only 23.0% of plan, leaving a gap of Rs 5.90 crore and placing the block at the 4th-lowest execution rate. Of the 852 activities, 392 (46.0%) carry no cost on file. The record gap runs deeper: 684 activities (80.3%) list no fund component, 684 activities carry no scheme and account for Rs 5.57 crore (72.7% of planned cost), and 168 activities (19.7%) have approvals on file — 91 approved by the BDO, 72 by the Sarpanch — while an absence in the file does not confirm an activity is unapproved.

Execution has collapsed since a stronger start. In 2020-2021, 20 activities were planned with Rs 44.90 lakh, of which Rs 42.01 lakh (93.6%) was spent; in 2021-2022, 32 activities planned Rs 64.43 lakh and spent Rs 33.21 lakh (51.5%); and in 2022-2023, 28 activities planned Rs 35.77 lakh and spent Rs 28.84 lakh (80.6%). From 2023-2024 onward the pattern reversed sharply: 335 activities (196 with no cost) planned Rs 2.62 crore but spent only Rs 28.94 lakh (11.1%); 2024-2025 had 268 activities (72 with no cost) with Rs 3.00 crore planned and Rs 31.60 lakh spent (10.5%); and 2025-2026 shows 169 activities (124 with no cost) with Rs 58.60 lakh planned and Rs 11.20 lakh spent (19.1%). Among works, 154 are marked ongoing (5th of 16 blocks, middle value 104), 13 are marked completed out of 17 across the entire 20-GP sample, 22 are marked abandoned with Rs 2.72 lakh planned — 21 of those abandoned works planned in 2024-2025 — and 55 works planned in 2022-2023 or earlier remain ongoing, with Rs 89.63 lakh of their Rs 1.04 crore planned cost already spent (86.0%). Photo evidence exists for 129 activities (553 uploads), 5th among 16 blocks against a middle value of 83.

Sanctions reach only part of the plan. Of the planned cost, Rs 92.28 lakh (12.1%) is tied grant and Rs 6.73 crore (87.9%) untied grant, with Rs 2.08 crore sanctioned across approvals on file — broken into 125 XV Finance Commission approvals (Rs 1.39 crore), 41 Fifth State Finance Commission approvals (Rs 66.21 lakh), and 2 Own Funds approvals (Rs 2.74 lakh). By theme, Water Sufficient Village (Theme 4) holds 174 activities with Rs 3.99 crore planned and Rs 65.19 lakh spent; Self-sufficient Infrastructure (Theme 6) holds 310 activities with Rs 2.27 crore planned and Rs 51.51 lakh spent; Clean and Green Village (Theme 5) holds 122 activities with Rs 52.89 lakh planned and Rs 33.62 lakh spent; Good Governance (Theme 8) holds 116 activities with Rs 45.93 lakh planned and Rs 8.64 lakh spent; Child Friendly Village (Theme 3) holds 55 activities with Rs 5.46 lakh planned and Rs 98,869 spent; and Poverty Free and Enhanced Livelihoods Village (Theme 1) holds 26 activities with Rs 15,000 planned and Rs 15,000 spent. Unmapped themes cover 49 activities with Rs 34.90 lakh planned and Rs 15.70 lakh spent. By sector, drinking water dominates with 166 activities, Rs 3.74 crore planned, and Rs 60.98 lakh spent, followed by land improvement (57 activities, Rs 73.95 lakh planned, nothing spent), maintenance of community systems (100 activities, Rs 62.03 lakh planned, Rs 11.54 lakh spent), sanitation (118 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent), roads (27 activities, Rs 52.19 lakh planned, Rs 19.72 lakh spent), poverty alleviation (114 activities, Rs 37.09 lakh planned, nothing spent), education (42 activities, Rs 29.23 lakh planned, Rs 13.21 lakh spent), water conservation (8 activities, Rs 25.15 lakh planned, Rs 4.21 lakh spent), administrative and technical support (13 activities, Rs 19.40 lakh planned, Rs 12.23 lakh spent), and markets and fairs (4 activities, Rs 12.50 lakh planned, Rs 3.47 lakh spent). Several sectors show full execution only where outlays are minimal or nil: GP office infrastructure (2 activities, Rs 8.84 lakh planned, Rs 8.64 lakh spent), health (57 activities, Rs 7.71 lakh planned, Rs 5.60 lakh spent), rural electrification (7 activities, Rs 1.44 lakh planned, Rs 1.43 lakh spent), technical training (14 activities, Rs 15,000 planned, Rs 15,000 spent), and women and child development (55 activities, Rs 5.46 lakh planned, Rs 98,869 spent). Others record zero spending despite planned costs: public distribution system (5 activities, Rs 3.00 lakh) and social welfare (20 activities, Rs 68,500). Agriculture (12 activities), animal husbandry (1 activity), fuel and fodder (5 activities), khadi (1), non-conventional energy (4), rural housing (5), and welfare of weaker sections (15) all have no planned cost and nothing spent. The spending profile is heavily weighted to public works: of Rs 2.07 crore in general-component spending, public works account for Rs 2.06 crore (100.0%) across 82.3% of activities, against Rs 5,000 for beneficiary-oriented programmes. Beneficiary records cover 8,820 people across seven LSDG theme values, led by Theme 1 (3,978 people, 45.1%) and Theme 6 (1,367 people, 15.5%), with the remaining five themes together covering 3,475 people. Asset categories are led by uncategorised (Rs 2.14 crore, 28.0%) and water sources and structures (Rs 1.83 crore, 23.9%), with the remaining 20 categories together accounting for Rs 3.68 crore. Within the spending breakdown by focus area, the largest allocations are drinking water at Rs 70.85 lakh (34.3%) and sanitation at Rs 41.40 lakh (20.0%), with the other 22 focus areas together accounting for Rs 94.29 lakh; within planned cost, drinking water holds Rs 3.74 crore (48.8%) and land improvement Rs 73.95 lakh (9.7%). Tied-grant plans are split mainly between sanitation (Rs 46.59 lakh, 50.5%) and drinking water (Rs 45.69 lakh, 49.5%). Cashbook records show Rs 4.63 crore received against Rs 5.28 crore paid out, and only 33.3% of payments link to a planned activity — the 6th lowest of 16 blocks against a middle value of 46.5%. Overall, the 20-GP sample records show Kalimela with an outsized plan, minimal cost attachment on nearly half its activities, heavy reliance on untied grants, widespread missing scheme and fund tags, and execution that has fallen to roughly 10–20% of plan in the three most recent years, with a large share of older works still technically open and a notable cluster of abandoned works in 2024-2025.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- 392 of them (46.0%) have no cost attached.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 41 approvals, Rs 66.21 lakh sanctioned.
- Own Funds: 2 approvals, Rs 2.74 lakh sanctioned.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- Theme 4 - Water Sufficient Village: 174 activities, Rs 3.99 crore planned, Rs 65.19 lakh spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 310 activities, Rs 2.27 crore planned, Rs 51.51 lakh spent.
- Theme 5 - Clean and Green Village: 122 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Theme 8 - Village with Good Governance: 116 activities, Rs 45.93 lakh planned, Rs 8.64 lakh spent.
- Theme 3 - Child Friendly Village: 55 activities, Rs 5.46 lakh planned, Rs 98,869 spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 26 activities, Rs 15,000 planned, Rs 15,000 spent.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- Unmapped theme: 49 activities, Rs 34.90 lakh planned, Rs 15.70 lakh spent.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Maintenance of community system: 100 activities, Rs 62.03 lakh planned, Rs 11.54 lakh spent.
- Sanitation: 118 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Roads: 27 activities, Rs 52.19 lakh planned, Rs 19.72 lakh spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Education: 42 activities, Rs 29.23 lakh planned, Rs 13.21 lakh spent.
- Water Conservation: 8 activities, Rs 25.15 lakh planned, Rs 4.21 lakh spent.
- Administrative & Technical Support: 13 activities, Rs 19.40 lakh planned, Rs 12.23 lakh spent.
- Markets and fairs: 4 activities, Rs 12.50 lakh planned, Rs 3.47 lakh spent.
- GP Office Infrastructure: 2 activities, Rs 8.84 lakh planned, Rs 8.64 lakh spent.
- Health: 57 activities, Rs 7.71 lakh planned, Rs 5.60 lakh spent.
- Rural electrification: 7 activities, Rs 1.44 lakh planned, Rs 1.43 lakh spent.
- Technical training and vocational education: 14 activities, Rs 15,000 planned, Rs 15,000 spent.
- Women and child development: 55 activities, Rs 5.46 lakh planned, Rs 98,869 spent.
- Public distribution system: 5 activities and Rs 3.00 lakh planned, with nothing spent.
- Social welfare: 20 activities and Rs 68,500 planned, with nothing spent.
- Agriculture: 12 activities, with no planned cost and nothing spent.
- Animal husbandry: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 5 activities, with no planned cost and nothing spent.
- Khadi: 1 activity, with no planned cost and nothing spent.
- Non-conventional energy sources: 4 activities, with no planned cost and nothing spent.
- Rural housing: 5 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 15 activities, with no planned cost and nothing spent.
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

- used 10 of 15 findings, 331 words, 7 sentences, 47.3 words per sentence, 59 figures, 73% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Untied grant use in the 20-Gram-Panchayat sample is heavily concentrated in Theme 6 – Self-sufficient Infrastructure in Village, where planned untied totals reach Rs 30.07 crore; 99.7% of that (Rs 29.98 crore) is in Public Works, and 62.6% (Rs 18.84 crore) carries no scheme recorded against 4,036 rows, with the rest split among four scheme values (Rs 11.24 crore together). In Theme 8 – Village with Good Governance, untied grant planned is Rs 3.57 crore, with 74.2% (Rs 2.64 crore) in Buildings—representing only 7.2% of the 1,748 activities—while GP Office Infrastructure and Poverty allevation programme are the two focus areas (57.3%, or Rs 2.04 crore, and 42.7%, or Rs 1.52 crore). Spending and voucher records in Theme 8 further show untied grant dominance: Rs 1.19 crore is 88.3% of general-component spending (Rs 1.35 crore), Rs 1.07 crore is 92.9% of voucher-linked spending (Rs 1.15 crore), and spending is Rs 21.03 lakh below sanction, with Untied at Rs 13.35 lakh (63.5%) of that shortfall and 94.0% of the 67 activities, at a ratio of 88.9%; 1,681 rows in these spending records carry no tied or untied grant on file and account for Rs 0.

Geographic and beneficiary concentration is pronounced: in Rural housing, Boipariguda holds 95.7% of Rs 2.23 crore (Rs 2.13 crore) across 20 Gram Panchayats, with only 2.0% of the 305 activities; in Beneficiary Oriented Programmes, Boipariguda holds 66.4% of Rs 3.44 crore (Rs 2.29 crore) with 4.5% of 3,286 activities, leaving Rs 1.16 crore across the remaining 19. In Uncategorised assets, Rs 17.92 crore across 30 focus area values lists Maintenance of community system at Rs 3.77 crore (21.0%) and Rural housing at Rs 2.23 crore (12.4%), with the remaining 28 together at Rs 11.92 crore and Maintenance holding 11.2% of 8,439 activities. Across all social composition groups, ALL/ General public accounts for the majority of untied grant planned. Reconciliation should therefore focus on Theme 6 scheme gaps, Boipariguda’s outsized share, and Theme 8’s untied spending relative to sanctions.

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

- used 20 of 20 findings, 576 words, 10 sentences, 57.6 words per sentence, 110 figures, 98% of the handed figures, 2 tries

In the 20-Gram-Panchayat sample, photo evidence is overwhelmingly tied to costed and Public Works activities, with very little presence elsewhere. Within Costed records there are 1,675 activities with photo evidence spread across all 20 Gram Panchayats; Laxmipur is the largest at 9.4% (158 activities), followed by Kalimela at 7.7% (129 activities), with the remaining 18 together accounting for 1,388 activities, and Laxmipur holds 6.4% of the 5,630 activities behind these totals against 9.4% of those with photo evidence. The same overall spread holds across every planned work and its money: 1,675 activities with photo evidence, Laxmipur at 9.4% (158), Kalimela at 7.7% (129), the remaining 18 together accounting for 1,388, Laxmipur holding 6.4% of 12,704 activities against 9.4% of photo-evidence activities. Under Theme 8 - Village with Good Governance, 59 activities carry photo evidence, all within Public Works (59, 100.0%) against 0 in Beneficiary Oriented Programmes, with GP Office Infrastructure contributing 49 (83.1%) and Poverty alleviation programme 10; GP Office Infrastructure holds 6.2% of 1,748 activities behind these totals against 83.1% of photo-evidence activities. By scheme, XV Finance Commission records 1,254 activities with photo evidence spread across 19 Gram Panchayats — Laxmipur 8.7% (109), Kalimela 8.5% (107), remaining 17 together 1,038; Laxmipur holds 7.3% of 1,502 activities behind these totals against 8.7% of photo-evidence activities. Under the same scheme, geotagged photo uploads total 7,090 across 19 Gram Panchayats, led by Itipur at 49.7% (3,527) and Kalimela at 6.9% (488), the remaining 17 together 3,075; Itipur holds 6.4% of 1,502 activities behind these totals against 49.7% of uploads. Other recorded categories show minimal or singular presence: Uncategorised assets show 2 activities, all in Dadhapatna (100.0%), which holds 3.3% of 8,439 activities behind these totals against 100.0% of photo-evidence activities; Agriculture shows 1 activity in Itipur (100.0%), holding 3.1% of 321 activities behind these totals; and Beneficiary Oriented Programmes show 2 activities split evenly between Govindapur and Itipur (50.0% each), with Govindapur holding 2.4% of 3,286 activities behind these totals against 50.0% of photo-evidence activities. Across dimensions, photo uploads align with specific local patterns: Code 101 is the majority across 19 of 20 Gram Panchayats except Chikilli; WORK ONGOING is the majority across 17 of 20 except Boipariguda, Chikilli, and Laxmipur; Drinking water and Sanitation leads in 5 of 6 fiscal years except 2025-2026; Sarpanch is the majority sanctioning authority across all fiscal years and across 6 of 7 LSDG themes except Theme 1; Mixed social-composition groups lead in 6 of 7 themes except Theme 4; population bands 2,500 to 5,000 and 5,000 to 10,000 lead in 6 of 7 themes except Theme 1, where 10,000 and above and 2,500 to 5,000 lead; XV Finance Commission is the majority scheme in 5 of 6 fiscal years except 2024-2025; District-level outputs are led by Code 101 and Code 105 in 8 of 9 districts except Kandhamal (Code 101 and Code 106); Maintenance and New/Fresh work types lead in 8 of 9 districts except Kandhamal; and Tied Grant is the majority fund component across all social composition groups. At review, reconcile the extreme geographic and scheme-level concentrations — particularly Itipur’s 49.7% of 7,090 geotagged uploads and Dadhapatna’s sole 2 of 2 in Uncategorised assets — against local work volumes, verify the absence of photo records in Beneficiary Oriented Programmes, and check the three Gram Panchayats and theme- and district-level exceptions where the usual patterns do not hold. These figures describe sample distributions as of 2026-09-11; they do not establish cause.

### MEA-03 - Anything about technical sanction?

- used 16 of 17 findings, 455 words, 17 sentences, 26.8 words per sentence, 83 figures, 98% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Technical-sanction records in the sample cluster in Theme 6 and Theme 4. In Theme 6, 656 activities carry approval across 5 scheme values: XV Finance Commission holds 52.4% (344 activities) and 5TH STATE FINANCE COMMISSION holds 45.4% (298 activities), with 14 activities spread across the remaining 3 schemes; 4,036 rows carry no scheme on file. In Theme 4, 571 activities carry approval across 5 scheme values, with XV Finance Commission accounting for 83.2% (475 activities), the remaining 4 schemes together accounting for 96 activities, and 1,002 rows with no scheme on file. Theme 8 shows 67 activities spread across 6 scheme values — 5TH STATE FINANCE COMMISSION at 50.7% (34 activities) and XV Finance Commission at 44.8% (30 activities) — with 1,681 rows carrying no scheme on file.

Within Theme 6, 413 activities (63.0% of 657) list Sarpanch as the sanctioning authority among 12 values; the remaining 11 values together account for 243 activities, and 4,036 rows carry no sanctioning authority on file. This aligns with the all-year pattern in which Sarpanch holds the majority of technically approved activities. Outside these themes, approval is sparse: Code 110 records 2 activities across 20 Gram Panchayats, split equally between Boipariguda and Kalimela, with 18 Gram Panchayats accounting for 0 activities; 3,733 activities sit behind the totals, with Boipariguda holding 4.0% of them against 50.0% of the approvals.

Across fiscal years, Drinking water and Sanitation lead among focus areas; XV Finance Commission is the majority scheme in 5/6 years, except 2024-2025; and Mixed is the leading social-composition group across all years. For 2/3 social-composition groups, approval peaks at 2024-2025, except Mixed. Tied Grant records the highest approvals across all groups. Most Gram Panchayats (19/20) are led by Code 101 for approvals, except Chikilli; 17/20 show WORK ONGOING as the leading status, except Boipariguda, Chikilli, and Laxmipur. Population-size patterns vary by theme: across 6/7 LSDG themes, 10,000 people and above and Under 2,500 people are lowest, except Theme 1 — Poverty Free and Enhanced Livelihoods Village, where 5,000 to 10,000 people and Under 2,500 people are lowest. Among social-composition groups, Other is lowest for tied or untied grant values. District-level output patterns show Code 101 and Code 105 leading in 7/9 districts, except Sundargarh and Malkangiri, where Code 101 and Code 104 lead.

At the Gram Panchayat level, Chikilli shows the lowest approvals in 5/6 fiscal years, except 2023-2024.

For reconciliation checks: 4,036 rows in Theme 6 lack scheme values; 4,036 lack sanctioning authority; 1,002 Theme 4 rows lack scheme values; and 1,681 Theme 8 rows lack scheme values. The overlap of scheme-level absence in Theme 6 and authority-level absence in the same theme warrants a direct record-to-approval cross-check, particularly where Sarpanch approvals (63.0%) coincide with missing scheme detail.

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

- used 20 of 20 findings, 579 words, 17 sentences, 34.1 words per sentence, 101 figures, 64% of the handed figures, 1 tries

The tied grant in this 20-Gram-Panchayat sample totals Rs 10.91 crore across 19 Gram Panchayats, spread without one dominant panchayat overall: Sharagada is the largest at 10.3% (Rs 1.13 crore), followed by Biswamathpur at 7.6% (Rs 82.71 lakh), with the remaining 17 accounting for Rs 8.96 crore. By sanctioning authority, however, the pool is heavily concentrated: Sarpanch accounts for 56.7% (Rs 6.19 crore) across 7 values, holding 61.0% of the 960 underlying activities. At the Gram Panchayat level, Sharagada also illustrates this split authority: Gram Panchayat holds 63.4% of its Rs 1.50 crore local tied grant (Rs 95.21 lakh) and 90.3% of its 93 activities, but 827 rows carry no sanctioning authority filed, accounting for Rs 37.70 lakh marked as (not recorded).

Year by year, tied grant planned moves between roughly Rs 2.46 crore and Rs 3.26 crore, with leadership changing: Bheden led in 2020-2021 at 9.7% (Rs 30.39 lakh) across 20 Gram Panchayats and in 2025-2026 at 25.0% (Rs 79.27 lakh) across 20; Sharagada led in 2021-2022 at 10.7% (Rs 34.77 lakh) across 20, in 2022-2023 at 13.3% (Rs 41.72 lakh) across 20, and in 2024-2025 at 7.2% (Rs 18.25 lakh) across 20; Govindapur led in 2023-2024 at 6.9% (Rs 16.94 lakh) across 20. Sanctioning authority patterns vary sharply by year: in 2020-2021, (not recorded) led at 35.7% (Rs 1.11 crore) and Sarpanch followed at 32.1% (Rs 1.00 crore) across 8 values, with 209 rows missing authority, the one year among five where Sarpanch was not the majority; in every other year shown, Sarpanch holds the majority of tied grant planned.

Spending discipline is weak under Gram Panchayat sanctioning. Across 3 tied or untied grant values, spending is Rs 52.53 lakh below plan; Tied grant accounts for Rs 29.10 lakh (55.4%) of that gap versus Rs 22.69 lakh (43.2%) for Untied, with one remaining Other value at Rs 72,855. As a ratio, Tied reaches 78.2%.

By activity status and work type, approved works total Rs 4.36 crore across 20 Gram Panchayats, with Bheden at 19.5% (Rs 84.86 lakh) and 6.8% of 10,108 activities; ongoing works total Rs 10.98 crore, with Sharagada at 8.7% (Rs 95.21 lakh) and 4.0% of 2,110 activities. New or fresh work dominates the pool at Rs 11.58 crore, led by Bheden at 13.3% (Rs 1.54 crore) and Kalimela at 7.3% (Rs 85.05 lakh). Maintenance holds Rs 5.49 crore, led by Sharagada at 22.7% (Rs 1.24 crore) and Andhrua at 10.5% (Rs 57.86 lakh).

Thematic records also show authority gaps. Under Theme 5 - Clean and Green Village, tied grant planned is Rs 8.82 crore across 8 sanctioning authority values, with (not recorded) leading at 45.6% (Rs 4.02 crore) and Sarpanch at 28.9% (Rs 2.55 crore); 1,507 rows lack authority. Among beneficiary categories, the entry “st” totals Rs 26.16 lakh across 5 Gram Panchayats, with Kalyansinghpur holding 95.8% (Rs 25.07 lakh) but only 22.9% of 218 activities.

Output type patterns are largely uniform: Code 101 carries the majority of tied grant planned across all Gram Panchayats, and together with Code 105 it leads in 18 of 20 Gram Panchayats, with different patterns seen in Dadhapatna and Dutimendi.

Overall, the tied grant is broadly distributed across panchayats but repeatedly concentrates in particular names—Sharagada, Bheden, Kalyansinghpur—while sanctioning authority is either dominated by Sarpanch or left blank in large blocks, and Gram Panchayat-sanctioned tied grants consistently fall below plan. These patterns warrant closer reconciliation of authority filing, beneficiary classification, and spending tracking rather than interpretation as causal effects.

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 632 words, 16 sentences, 39.5 words per sentence, 78 figures, 93% of the handed figures, 1 tries

Untied grant planning is heavily concentrated in a few Gram Panchayats, and in every such case the dominant share is paired with large volumes of missing classification records, pointing to a reconciliation need rather than a clear geographic or thematic pattern. In Gram Panchayat Bheden, untied grant planned totals Rs 5.41 crore across 3 scheme values, with (not recorded) accounting for 80.7% (Rs 4.37 crore) and 742 rows carrying no scheme on file. In Gram Panchayat Biswamathpur, untied grant planned totals Rs 7.75 crore across 4 sanctioning authority values, with (not recorded) at 86.9% (Rs 6.73 crore) and 414 rows lacking a sanctioning authority. In fiscal year 2023-2024, untied grant planned totals Rs 19.27 crore across 5 sanctioning authority values, with (not recorded) at 85.5% (Rs 16.48 crore) and 4,183 rows missing that field. Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across 12 sanctioning authority values, with (not recorded) accounting for 62.6% (Rs 18.84 crore) across 4,036 rows. In the tied or untied grant Other category, untied grant planned totals Rs 1.02 crore across 8 Gram Panchayats spread without one dominant location — Mendarajpur is the largest at 40.5% (Rs 41.10 lakh), followed by Sharagada at 17.3% (Rs 17.56 lakh), with the remaining 6 together at Rs 42.93 lakh — and Mendarajpur holds 45.3% of the 53 activities behind these totals against 40.5% of the untied grant planned. These gaps sit alongside recurring patterns in the 20-Gram-Panchayat sample: Code 101 dominates untied grant planned by output type in 19/20 Gram Panchayats, with Boipariguda as the exception; Code 101 and Code 105 lead in 18/20 Gram Panchayats, with Boipariguda (Code 101 and Code 103) and Haldikudar as exceptions; Theme 6 leads in 18/20, except Boipariguda where Unmapped LSDG theme is highest and Kalimela where Theme 4 - Water Sufficient Village is highest.

Boipariguda is the consistent outlier across these patterns and also holds a sharply disproportionate share of rural housing untied grant. Within Rural housing, untied grant planned totals Rs 2.23 crore across 20 Gram Panchayats, with Boipariguda accounting for 95.7% (Rs 2.13 crore) while the remaining 19 together account for Rs 9.50 lakh; Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of untied grant planned. This is associated with its different output-type and LSDG-theme patterns noted above. Theme-level spending also shows untied grant dominance in good governance: within LSDG theme Theme 8 - Village with Good Governance, spending, general component totals Rs 1.35 crore across 3 tied or untied grant values, with Untied at 88.3% (Rs 1.19 crore) and the remaining 2 together at Rs 15.81 lakh, alongside 1,681 rows with no tied or untied grant on file that account for Rs 0, and Untied holding 94.0% of the 67 activities behind these totals against 88.3% of spending.

Beyond these concentrations, the sample shows stable cross-cutting patterns that apply across nearly all Gram Panchayats. In 5/6 fiscal years, Mixed accounts for the majority of untied grant planned among social composition groups, except in 2024-2025. Across all social composition groups, ALL/ General public and General lead in untied grant planned among who the work is for values. Across 8/9 districts, Maintenance and New/Fresh lead in untied grant planned among type of work values, except Sundargarh.

As of 2026-09-11, the sample points to targeted checks rather than system-wide conclusions: reconcile missing scheme, sanctioning authority, tied or untied grant, and LSDG theme records in Bheden, Biswamathpur, and the 2023-2024 fiscal year; verify whether Boipariguda’s rural housing total, its different output-type and theme classifications, and its minimal share of activities align with on-file documentation; and confirm the standard patterns — Code 101, Theme 6, Mixed social composition, and Maintenance/New-Fresh works — where they are expected, given the noted district- and year-level exceptions.

### MEA-07 - What is happening with receipts?

- used 19 of 19 findings, 430 words, 14 sentences, 30.7 words per sentence, 106 figures, 82% of the handed figures, 2 tries

Across the 20 Gram Panchayats, receipt vouchers in Monthly Money Flows reach 3,911, spread across 16 blocks with Bhubaneswar at 25.9% (1,013 vouchers) and Rangeilunda at 14.1% (550 vouchers); the remaining 14 account for 2,348 vouchers. At district level, Bargarh shows sharp concentration: Bheden holds 68.7% (498 vouchers) out of 725 across 4 Gram Panchayats, while the other 3 share 227 vouchers. Cashbook money received across all Gram Panchayats totals Rs 66.48 crore, led by Andhrua at 10.2% (Rs 6.79 crore) and Bheden at 9.2% (Rs 6.08 crore), with the remaining 18 Gram Panchayats accounting for Rs 53.60 crore.

Year-level receipt voucher counts vary: 2021-2022 records 776 across 20 Gram Panchayats, with Barimunda at 16.0% (124 vouchers) and Bheden at 13.9% (108 vouchers); 2022-2023 records 626, led by Andhrua at 15.0% (94 vouchers) and Kalimela at 14.9% (93 vouchers); 2023-2024 records 573 across 12 months, with 2024-03 alone carrying 61.3% (351 vouchers); 2024-2025 records 555, topped by Mendarajpur at 14.1% (78 vouchers) and Biswamathpur at 13.5% (75 vouchers). Month-level clustering is pronounced inside individual Gram Panchayats: in Mendarajpur, 260 vouchers across 72 calendar months concentrate in 2025-03 at 27.7% (72 vouchers) and 2026-03 at 21.2% (55 vouchers). In 2020-2021, 816 vouchers spread across 12 months with 2021-03 at 31.9% (260 vouchers). For 2025-2026, 565 vouchers span 16 blocks with Rangeilunda at 28.7% (162 vouchers) and Bhubaneswar at 17.7% (100 vouchers), and within the 12-month view 2026-03 holds 51.5% (291 vouchers).

In the 20-Gram-Panchayat sample, receipt volumes align more closely with overall activity share—Mendarajpur holds 8.9% of the 1,443 total vouchers against 14.1% of receipt vouchers; Andhrua holds 12.6% of 1,362 total vouchers against 15.0% of receipts; Barimunda holds 10.5% of 1,318 total vouchers against 16.0% of receipts; Bheden holds 10.4% of 8,529 total vouchers against 12.7% of receipts across the full monthly flow; Rangeilunda holds 16.7% of 1,985 total vouchers against 28.7% of receipts; and in Bargarh, Bheden holds 57.2% of 1,546 total vouchers against 68.7% of receipts. Cashbook received and receipt vouchers both increase over time across most monthly and quarterly measures, with no clear fiscal-year pattern. Seasonal patterns appear across most population bands, except the 10,000-and-above group. Mid-sized Gram Panchayats (2,500–5,000 and 5,000–10,000 people) lead in both cashbook received and receipt vouchers across all fiscal years. Bhubaneswar records the highest cashbook received in most fiscal years, with different patterns in 2024-2025 and 2025-2026. Review priorities should reconcile March-end receipt surges in 2024-03, 2025-03, 2026-03, 2020-12, and 2021-03; verify Bheden’s disproportionate share in Bargarh; and check Rangeilunda’s 2025-2026 receipts against its underlying voucher share. Data current as of 2026-09-11.

### MEA-08 - Any pattern in payments?

- used 14 of 14 findings, 446 words, 12 sentences, 37.2 words per sentence, 76 figures, 87% of the handed figures, 2 tries

Payments across the 20 Gram Panchayats show repeated 12-month seasonality that is present in monthly and quarterly records but not in fiscal-year aggregates, with notable divergences in some social-composition and population bands. For cashbook disbursements, seasonal patterns appear across 3 out of 4 population bands over calendar month, with a different pattern in the 10,000-people-and-above band; across 2 out of 3 social-composition groups, with SC-majority groups following a different pattern; and across 2 out of 3 time-unit values (month, quarter or fiscal year) over calendar month, with fiscal year showing no clear pattern. Mean payment amounts also carry the 12-month signal in 2 out of 3 of these time-unit values, with fiscal year again an exception. Payment vouchers show the same seasonal structure in 2 out of 3 social-composition groups over calendar month, except for SC-majority groups; in 2 out of 3 time-unit values over calendar month, except fiscal year; and are also described as increasing across 2 out of 3 of these time-unit values, except fiscal year.

Against these rhythms, the 72-calendar-month record for the full sample records Rs 68.58 crore in cashbook money paid out across 8,529 vouchers, with March months prominent—2022-03 at 6.6% (Rs 4.49 crore) and 2026-03 at 5.9% (Rs 4.02 crore)—without one month dominating the total. Activity-linked spending in the monthly flow totals Rs 24.00 crore across the same 72 months, with 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh). Across the 20 Gram Panchayats, Andhrua is the largest in cashbook payouts at 10.0% (Rs 6.89 crore) and Sharagada next at 9.2% (Rs 6.34 crore), together accounting for less than half the Rs 68.58 crore, with the remaining 18 holding Rs 55.35 crore; Andhrua accounts for 10.4% of vouchers versus 10.0% of cashbook payouts, tracking its share of recorded work.

At the block and panchayat level, the seasonal peaks are sharper. In Rangeilunda block, 2026-03 holds 19.5% (184 vouchers) and 2025-03 holds 18.6% (176 vouchers) of the 945-voucher, 72-month total, with the remaining 70 months accounting for 585 vouchers. In Gram Panchayat Andhrua, 884 vouchers spread across 72 months with 2025-07 at 15.2% (134 vouchers) and 2025-03 at 7.0% (62 vouchers), the remaining 70 months holding 688. In Gram Panchayat Mendarajpur, cashbook payouts total Rs 3.44 crore, with 2026-03 at 18.5% (Rs 63.42 lakh) and 2025-03 at 14.8% (Rs 50.85 lakh), the remaining 70 months accounting for Rs 2.29 crore.

Taken together, the data record a 12-month seasonal rhythm in payments that weakens or shifts at fiscal-year aggregation and in 10,000-plus population bands and SC-majority groups, while individual panchayats and blocks show pronounced March and July concentrations that merit reconciliation against the more dispersed sample-level totals.

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 517 words, 12 sentences, 43.1 words per sentence, 84 figures, 95% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Yes — administrative approvals appear across the sample, but they cluster in a single theme and are sparse or absent elsewhere. Within Theme 8 – Village with Good Governance, the sample records 67 activities with administrative approval across 4 “who the work is for” values, concentrated at 77.6% (52 activities) for General, with 15 activities spread across the remaining 3; across 2 focus area values, GP Office Infrastructure holds 79.1% (53 activities) versus 14 for Poverty alleviation programme; across 2 activity type values, Public Works accounts for 100.0% (67 activities), with Beneficiary Oriented Programmes at 0; tied or untied grant values show Untied at 94.0% (63 activities), the other two combined at 4, and 1,681 rows carrying no tied or untied grant on file listed as (not recorded) with 0 activities; across 16 blocks the spread is broad, with Laxmipur at 31.3% (21 activities) and Rangeilunda at 14.9% (10 activities), the remaining 14 blocks together at 36.

Outside Theme 8, approvals are minimal or record-level only. Output type Code 110 shows just 2 activities across 20 Gram Panchayats, split evenly between Boipariguda at 50.0% (1 activities) and Kalimela at 50.0% (1 activities), with 0 among the remaining 18; those two panchayats are part of a pool behind 3,733 activities where Boipariguda holds 4.0%, yet holds 50.0% of this code’s approvals. By contrast, Code 105 carries 558 activities across 20 Gram Panchayats, led by Sharagada at 11.1% (62 activities) and Boipariguda at 9.9% (55 activities), with 441 across the remaining 18; Sharagada holds 9.9% of the 1,207 activities behind these totals, against its 11.1% share of approvals. At Gram Panchayat level, Chikilli records the lowest approvals in 5 of 6 fiscal years, with 2023-2024 showing no clear pattern; it is also the exception among 19 of 20 Gram Panchayats where Code 101 is the majority output type for approvals. Approval-status patterns also show exceptions: Work Ongoing is the majority in 17 of 20 Gram Panchayats, with Boipariguda, Chikilli, and Laxmipur as outliers.

On sanctioning authority, Sarpanch dominates across all fiscal years; holds the highest approvals in 6 of 7 LSDG theme values, except Theme 1 – Poverty Free and Enhanced Livelihoods Village; and is the majority across nearly all Gram Panchayats except Chikilli. By district, 7 of 9 show Code 101 and Code 105 as the leading output types; Sundargarh and Malkangiri instead lead with Code 101 and Code 104. Policy-area patterns include Drinking water and Sanitation leading across all fiscal years; XV Finance Commission leading in 5 of 6 fiscal years except 2024-2025; and average approval records per Gram Panchayat-year peaking at 2024-2025 for 2 of 3 social composition groups, with Mixed showing no clear pattern. A broader profile record shows 2,101 administrative approvals across 2 distance bands, with Near at 68.9% (1,448 records) and Far at 653, against 70.2% of 12,704 activities being Near. Overall, administrative approvals are not evenly distributed: they concentrate heavily in Theme 8’s GP Office Infrastructure and Public Works activities, sit under Untied grants and Sarpanch authority, and are largely absent or minimal under Code 110 and in panchayats such as Chikilli.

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

- used 17 of 17 findings, 327 words, 14 sentences, 23.4 words per sentence, 56 figures, 62% of the handed figures, 1 tries

Training records across the 20-Gram-Panchayat sample cluster under a few themes and geographies, but large record gaps make direct comparison difficult. Within costed activities, 23,681 trainees appear across 20 Gram Panchayats, led by Hirlipali at 19.9% (4,714 people) and Chikilli at 18.2% (4,306), with Theme 3 - Child Friendly Village holding 57.7% (13,658). Costless activities are far larger at 1,03,907 trainees, spread across Bandhpali (26.9%, 27,980 people) and Bheden (16.5%, 17,155 people), with Theme 3 and Theme 6 - Self-sufficient Infrastructure in Village at 35.5% (36,919) and 33.5% (34,767) respectively. Theme 6 shows internal concentration in Health at 51.5% (19,757 people out of 38,347). By theme, Theme 3 carries 50,577 trainees, but 996 rows carry no fund component on file, leaving the entire total recorded as (not recorded); Theme 4 - Water Sufficient Village records 1,207 trainees, with Dadhapatna accounting for 99.4% (1,200). Under Theme 8 - Village with Good Governance, 19,519 trainees are reported across 6 fiscal years, with 2023-2024 holding 58.7% (11,462 people) against 39.0% of the 1,748 activities. District-level, Bargarh accounts for 73.9% (14,415 people) despite holding 20.5% of activities. Activity type divides between Public Works (59.5%, 11,618 people) and Beneficiary Oriented Programmes (40.5%, 7,901). Focus area is entirely Poverty alleviation programme (100%, 19,519 people). However, scheme values are missing for 1,681 rows (19,512 people recorded as (not recorded)), leaving only 7 people with a scheme assigned. Where the sanctioning authority is Gram Panchayat, all 152 trainees fall under Technical training and vocational education. Activity status shows Activity Approved dominates in 17 of 20 Gram Panchayats, except Barimunda, Boipariguda, and Laxmipur. Across all social composition groups, Theme 3 is highest by theme, Women and child development by focus area, and ALL/ General public by intended beneficiary. Officials should reconcile the missing scheme and fund-component fields before comparing districts or years, check whether Bargarh and Dadhapatna figures reflect actual delivery or reporting consolidation, and verify that costed and costless categories align consistently with theme-level totals.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 424 words, 14 sentences, 30.3 words per sentence, 73 figures, 100% of the handed figures, 2 tries

Across 19 Gram Panchayats under XV Finance Commission, the data point to planning and approval records that are largely in place but spending that lags behind plan and is spread unevenly across panchayats. Planned activities total 1,502, with Kalimela at 125 activities (8.3%) and Laxmipur at 109 activities (7.3%), and the remaining 17 together accounting for 1,268 activities. Only 9 activities sit under approval, with Bandhpali accounting for 3 (33.3%) and Haldikudar for 2 (22.2%), while 4 are spread across the remaining 17; Bandhpali holds 4.1% of the 1,502 activities behind these totals against 33.3% of activities under approval.

Spending, general component totals Rs 19.51 crore, with Sharagada at Rs 2.15 crore (11.0%) and Kalimela at Rs 1.38 crore (7.1%), and Rs 15.98 crore across the remaining 17. Planned cost is Rs 19.83 crore, led by Sharagada at Rs 2.15 crore (10.8%) and Kalimela at Rs 1.40 crore (7.1%), with Rs 16.28 crore in the rest. Sanctioned amounts are close to planned cost at Rs 19.80 crore, with Sharagada at Rs 2.15 crore (10.8%) and Kalimela at Rs 1.39 crore (7.0%), leaving Rs 16.26 crore among the remaining 17. Tied grant planned is Rs 10.91 crore, with Sharagada at Rs 1.13 crore (10.3%) and Biswamathpur at Rs 82.71 lakh (7.6%), and Rs 8.96 crore elsewhere. Despite this spread of sanctioned and planned figures, spending measured against plan is Rs 3.61 crore below plan across the 19 panchayats. Sharagada shows the largest gap at Rs 67.77 lakh (18.7% of the shortfall) and also holds 4.7% of the 1,502 activities behind these totals against 18.7% of spending measured against plan, with a ratio of 68.4%; Dutimendi is next at Rs 39.63 lakh (11.0%). The remaining 17 together account for Rs 2.54 crore below plan. Sharagada also holds 4.7% of the activities behind these totals against 11.0% of spending, general component, 10.8% of planned cost, and 10.8% of sanctioned amount, and 4.7% of activities against 10.3% of tied grant planned.

In Gram Panchayat Govindapur, 69 activities are ongoing across 3 scheme values, with XV Finance Commission accounting for 50 (72.5%) and 19 in the remaining 2; 470 rows carry no scheme on file and are counted as (not recorded) with 0 activities. Separately, across 5 of 6 fiscal years, XV Finance Commission records the lowest spending measured against plan among scheme values, except in 2024-2025. The records do not establish why spending runs below plan or why Sharagada’s share of the gap exceeds its share of activities; they flag where reconciliation and local review should be directed.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 438 words, 17 sentences, 25.8 words per sentence, 56 figures, 98% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Within Theme 4 – Water Sufficient Village, drinking water receives the dominant share across every financial layer reviewed in the 20-Gram-Panchayat sample. Its share of planned cost is 86.6% (Rs 17.40 crore of Rs 20.09 crore), of tied grant planned 99.6% (Rs 8.42 crore of Rs 8.45 crore), and of untied grant planned 77.2% (Rs 8.98 crore of Rs 11.63 crore). Sanctioned amounts are similarly concentrated: drinking water holds 95.7% (Rs 7.70 crore of Rs 8.05 crore). Actual spending in the general component reaches Rs 7.92 crore, or 95.8% of Rs 8.27 crore, spread over 87.7% of the 1,575 activities. Water Conservation is consistently the residual, with Rs 34.93 lakh in spending, Rs 34.93 lakh sanctioned, Rs 3.55 lakh in tied-grant plans, Rs 2.65 crore in untied-grant plans, and Rs 2.69 crore in planned cost.

The shortfall picture is larger and similarly skewed. Spending measured against plan is Rs 13.11 crore below plan, with drinking water accounting for Rs 10.69 crore (81.5%) of that gap; water conservation makes up Rs 2.42 crore. Measured against sanction, the gap is Rs 1.39 crore below sanction, of which drinking water is Rs 1.31 crore (94.1%) and water conservation Rs 8.21 lakh. In drinking water specifically, the Rs 10.69 crore below-plan amount is spread across all 20 Gram Panchayats without one dominant outlier: Kalimela is the largest at 29.3% (Rs 3.13 crore below plan) despite holding only 12.0% of the 1,381 activities, followed by Boipariguda at 11.8% (Rs 1.26 crore below plan), with the remaining 18 Gram Panchayats together accounting for Rs 6.30 crore below plan. As ratios, Kalimela is 16.3% and drinking water 38.6%. Drinking water also registers 83.0% as a ratio against sanction.

Broader cross-checks reinforce the pattern but also show it is part of a wider planning-spending tension, not an isolated water-sector failure. Drinking water carries the highest voucher-linked spending across all social-composition groups, yet in nearly all Gram Panchayats (19/20) drinking water and sanitation together lead tied-grant planning; Bheden is the exception, where Roads and Sanitation lead. At the same time, drinking water and sanitation are jointly the lowest in spending measured against plan across all social-composition groups. Over fiscal years, drinking water and sanitation lead voucher-linked spending in 5 of 6 years, with 2025-2026 showing a different pattern. Together these records indicate that drinking water dominates Theme 4 funds and commitments, but the Rs 10.69 crore plan shortfall spread across Gram Panchayats—including Kalimela at Rs 3.13 crore and Boipariguda at Rs 1.26 crore—calls for reconciliation of plan-to-sanction-to-spending records rather than being read as a sector-specific cause. As of 2026-09-11, no causal interpretation is supported by these records.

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

- used 13 of 13 findings, 682 words, 15 sentences, 45.5 words per sentence, 121 figures, 97% of the handed figures, 2 tries

As of 2026-09-11, spending across the 20-Gram-Panchayat sample is consistently below plan, but the gaps are not uniform; they cluster by theme, district, block and record status, and record completeness should be reconciled before drawing firm conclusions.

In Rural housing, the gap is Rs 2.23 crore below plan across 20 Gram Panchayats, yet 95.7% of it (Rs 2.13 crore below plan) sits in Boipariguda alone, which holds only 2.0% of the 305 activities behind these totals; its ratio is 0.0%. Among LSDG themes, Theme 6 - Self-sufficient Infrastructure in Village is the largest deficit at Rs 20.13 crore below plan across 16 blocks, with Sheragada at 16.7% (Rs 3.36 crore below plan) and Rangeilunda at 15.4% (Rs 3.11 crore below plan), the remaining 14 together accounting for Rs 13.67 crore below plan; Sheragada holds 5.2% of the 4,693 activities against 16.7% of the gap, with a 19.6% ratio. Theme 5 - Clean and Green Village shows Rs 8.62 crore below plan across 9 districts, led by Ganjam at 36.8% (Rs 3.17 crore below plan) and Bargarh at 21.1% (Rs 1.82 crore below plan), the remaining 7 together Rs 3.62 crore below plan; Ganjam holds 11.4% of the 2,127 activities, with a 28.7% ratio. Theme 4 - Water Sufficient Village is Rs 13.11 crore below plan across 16 blocks, spread with Kalimela at 25.5% (Rs 3.34 crore below plan) and Rangeilunda at 14.1% (Rs 1.85 crore below plan), the remaining 14 together Rs 7.92 crore below plan; Kalimela holds 11.0% of the 1,575 activities, with a 16.3% ratio. Theme 3 - Child Friendly Village is Rs 2.67 crore below plan across 9 districts, with Ganjam accounting for 63.8% (Rs 1.71 crore below plan) against 28.6% of the 1,041 activities, and a 9.4% ratio. Theme 8 - Village with Good Governance is Rs 2.41 crore below plan across 9 districts, spread with Bargarh at 35.0% (Rs 84.50 lakh below plan) and Ganjam at 20.4% (Rs 49.35 lakh below plan), the remaining 7 together Rs 1.07 crore below plan; Bargarh holds 20.5% of the 1,748 activities, with a 19.7% ratio. Across 6 of 7 theme values, Bargarh and Ganjam are lowest in spending measured against plan among districts, except in Theme 4 - Water Sufficient Village where Ganjam and Malkangiri are lowest.

At the Gram Panchayat level, Activity Approved totals Rs 41.61 crore below plan across 20 Gram Panchayats, spread with Biswamathpur at 16.2% (Rs 6.74 crore below plan) and Kalimela at 13.1% (Rs 5.46 crore below plan), the remaining 18 together Rs 29.40 crore below plan; Biswamathpur holds 4.0% of the 10,108 activities, with a 0.0% ratio. New/Fresh work is Rs 34.36 crore below plan, spread with Biswamathpur at 15.8% (Rs 5.43 crore below plan) and Kalimela at 11.5% (Rs 3.95 crore below plan), the remaining 18 together Rs 24.98 crore below plan; Biswamathpur holds 4.4% of the 11,047 activities, with a 17.9% ratio. Costed works are Rs 51.96 crore below plan, spread with Biswamathpur at 13.9% (Rs 7.23 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan), the remaining 18 together Rs 38.84 crore below plan; Biswamathpur holds 4.3% of the 5,630 activities, with a 16.4% ratio. Within WORK ONGOING, the gap is Rs 4.24 crore below plan across 20 Gram Panchayats, spread with Dutimendi at 13.4% (Rs 56.88 lakh below plan) and Mendarajpur at 8.9% (Rs 37.50 lakh below plan), the remaining 18 together Rs 3.29 crore below plan; Dutimendi holds 6.3% of the 2,110 activities, with a 46.8% ratio. Across 18 of 20 Gram Panchayats, Activity Approved is the lowest status value; exceptions are Boipariguda and Laxmipur, where no clear pattern appears.

A critical data-integrity issue accompanies Theme 6: of its Rs 20.13 crore below-plan total across 5 scheme values, (not recorded) accounts for 91.9% (Rs 18.51 crore below plan), tied to 4,036 rows with no scheme on file, while the remaining four schemes together account for Rs 1.62 crore below plan. The pattern therefore points to both genuine execution lags—spread across blocks and districts—and substantial missing scheme classification that needs reconciliation before spending can be fully assessed.

### T02 - How is Chikilli doing?

- used 8 of 8 findings, 1063 words, 25 sentences, 42.5 words per sentence, 189 figures, 94% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (64 of 65): A1, A3, A2, A4, A5, A6, A7, D, B, B, B, B, B, B, CT, CT, CT, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, E1, E2, E3, E4, E5, F1, F2, H1, H2, G1, G3, I1, I2, I3, H3, H4

As of 2026-09-11, Chikilli Gram Panchayat records 640 planned activities, ranking 9th among the 20 Gram Panchayats against a median of 602.5, with a planned cost of Rs 5.51 crore, the 6th highest (median Rs 3.10 crore). Of these, 329 activities — 51.4% — carry no cost, and nothing has been sanctioned on record. Actual spending on planned activities is Rs 1.39 crore, the 9th highest (median Rs 1.28 crore), which equals 25.2% of the planned cost — the 6th lowest in the sample, with the median at 42.0% — leaving spending Rs 4.12 crore below plan. The plan includes Rs 1.06 crore in tied grant and Rs 4.45 crore in untied grant.

Year-on-year, 2020-2021 shows 26 activities with Rs 1.06 crore planned and Rs 23.45 lakh spent (22.0%); 2021-2022 shows 28 activities, Rs 74.07 lakh planned and Rs 31.82 lakh spent (43.0%); 2022-2023 shows 18 activities, Rs 32.62 lakh planned and Rs 24.85 lakh spent (76.2%); 2023-2024 shows 231 activities (119 with no cost), Rs 95.64 lakh planned and Rs 22.66 lakh spent (23.7%); 2024-2025 shows 185 activities (99 with no cost), Rs 1.64 crore planned and Rs 26.63 lakh spent (16.2%); and 2025-2026 shows 152 activities (111 with no cost), Rs 77.39 lakh planned and Rs 9.31 lakh spent (12.0%). Across these years, total spending of Rs 1.39 crore is spread without a dominant year: 2021-2022 is 22.9% (Rs 31.82 lakh), 2024-2025 is 19.2% (Rs 26.63 lakh), and the remaining four years together account for Rs 80.27 lakh. The Rs 4.12 crore gap below plan is also spread across years without one dominating: 2024-2025 is 33.5% (Rs 1.38 crore below plan), 2020-2021 is 20.2% (Rs 83.01 lakh below plan), and the remaining four years together account for Rs 1.91 crore below plan. Spending linked to planned activities totals Rs 1.30 crore across the years, spread similarly: 2024-2025 is 33.7% (Rs 43.95 lakh) and 2025-2026 is 22.7% (Rs 29.60 lakh), with the remaining four years together at Rs 56.83 lakh.

By theme, Theme 6 - Self-sufficient Infrastructure in Village holds 59.5% of planned cost (Rs 3.27 crore) and Theme 4 - Water Sufficient Village, Theme 5 - Clean and Green Village, and unmapped themes account for further portions. The Rs 4.12 crore gap is concentrated in Theme 6 at 63.4% (Rs 2.61 crore below plan), with the remaining six themes together accounting for Rs 1.51 crore below plan; Theme 6 holds 48.4% of the 640 activities behind these totals. By focus area, Maintenance of community system shows 111 activities with Rs 1.27 crore planned and Rs 28.28 lakh spent; Roads 13 activities, Rs 96.53 lakh planned and Rs 22.51 lakh spent; Sanitation 60 activities, Rs 62.74 lakh planned and Rs 24.98 lakh spent; Drinking water 46 activities, Rs 57.25 lakh planned and Rs 26.44 lakh spent; Markets and fairs 9 activities, Rs 40.63 lakh planned and Rs 18.25 lakh spent; and Education 39 activities, Rs 34.97 lakh planned and Rs 5.20 lakh spent. Several sectors record no spending despite planned costs: Health (80 activities, Rs 31.80 lakh), Land improvement (12 activities, Rs 14.54 lakh), Women and child development (65 activities, Rs 13.51 lakh), Poverty allevation programme (40 activities, Rs 12.02 lakh), Agriculture (29 activities, Rs 10.00 lakh), Water Conservation (7 activities, Rs 10.00 lakh), GP Office Infrastructure (4 activities, Rs 7.60 lakh), Social forestry and farm forestry (2 activities, Rs 3.00 lakh), Welfare of the weaker sections (15 activities, Rs 1.50 lakh), Libraries (2 activities, Rs 70,000), Animal husbandry (1 activity, Rs 39,000), while Fisheries, Fuel and fodder, Khadi, Non-conventional energy sources, Public distribution system, Rural housing, Small-scale industries, and Technical training and vocational education have activities but no planned cost. The Rs 4.12 crore gap across 28 focus areas is spread, with Maintenance of community system at 23.9% (Rs 98.63 lakh below plan) and Roads at 18.0% (Rs 74.02 lakh below plan), together accounting for 41.9%, while the remaining 26 account for Rs 2.39 crore below plan; Maintenance of community system holds 17.3% of the 640 activities behind these totals, against 23.9% of the gap, with its ratio at 22.3%.

Theme 8 - Village with Good Governance has 44 activities and Rs 19.62 lakh planned but nothing spent; Theme 3 - Child Friendly Village has 65 activities and Rs 13.51 lakh planned but nothing spent; Theme 1 - Poverty Free and Enhanced Livelihoods Village has 42 activities and Rs 10.00 lakh planned but nothing spent.

Of 640 activities, 329 are costless and 311 are costed. Work-status records show 65 works marked ongoing, the fewest of the 20 Gram Panchayats (median 95.5); no works are marked completed; and 25 works are marked abandoned with Rs 46.72 lakh planned, of which 13 were planned in 2021-2022. No activities have photo evidence. For works planned in 2022-2023 or earlier that remain ongoing — 35 in total — Rs 70.25 lakh of their Rs 83.53 lakh planned cost has been spent, or 84.1%.

Administrative and technical approvals are entirely absent: none of the 640 activities has an administrative approval on file — an absence that indicates a missing record rather than a confirmed lack of approval — and no activities have technical approval. Seventy-one activities have an approval cost recorded despite no approval record, and 65 activities have no LSDG theme mapped, carrying Rs 50.00 lakh in planned cost. The cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out; 50.1% of payments are linked to a planned activity, the 8th highest of the 20 (median 42.2%). In the general component, spending totals Rs 1.63 crore, with WORK ONGOING accounting for 93.1% (Rs 1.52 crore); WORK ONGOING holds 10.2% of the 640 activities behind these totals.

The Gram Panchayat’s own profile reports a population of 5,896 (band 5,000 to 10,000), 1,653 households, classifies itself as Mixed and near a bus stop, reports 1,752 household toilets and 1,752 tap connections for 1,653 households — figures not independently verified.

The record points to high planning volume with weak execution linkage: more than half the activities lack costs, sanctions are absent, approvals and photo evidence are missing, spending reaches roughly a quarter of plan with large theme-level and sector-level gaps, abandoned works cluster in earlier years, and cashbook outflows exceed receipts with only about half of payments tied to planned activities. These are record-level patterns in the 20-Gram-Panchayat sample and do not by themselves establish cause.

What the officer sees instead:

```
Chikilli Gram Panchayat
- Chikilli Gram Panchayat has 640 planned activities, the 9th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 5.51 crore, the 6th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- 329 of them (51.4%) have no cost attached.
- Nothing has been sanctioned on record.
- It spent Rs 1.39 crore on planned activities, the 9th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 25.2% of the planned cost, the 6th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 4.12 crore below plan.
- Of the planned cost, Rs 1.06 crore is tied grant (19.2%) and Rs 4.45 crore is untied grant (80.8%).
- In 2020-2021: 26 activities, Rs 1.06 crore planned, Rs 23.45 lakh spent, 22.0% of the plan.
- In 2021-2022: 28 activities, Rs 74.07 lakh planned, Rs 31.82 lakh spent, 43.0% of the plan.
- In 2022-2023: 18 activities, Rs 32.62 lakh planned, Rs 24.85 lakh spent, 76.2% of the plan.
- In 2023-2024: 231 activities (119 with no cost), Rs 95.64 lakh planned, Rs 22.66 lakh spent, 23.7% of the plan.
- In 2024-2025: 185 activities (99 with no cost), Rs 1.64 crore planned, Rs 26.63 lakh spent, 16.2% of the plan.
- In 2025-2026: 152 activities (111 with no cost), Rs 77.39 lakh planned, Rs 9.31 lakh spent, 12.0% of the plan.
- Theme 6 - Self-sufficient Infrastructure in Village: 310 activities, Rs 3.27 crore planned, Rs 66.22 lakh spent.
- Theme 4 - Water Sufficient Village: 53 activities, Rs 67.25 lakh planned, Rs 26.44 lakh spent.
- Theme 5 - Clean and Green Village: 61 activities, Rs 62.74 lakh planned, Rs 24.98 lakh spent.
- Unmapped theme: 65 activities, Rs 50.00 lakh planned, Rs 21.08 lakh spent.
- Maintenance of community system: 111 activities, Rs 1.27 crore planned, Rs 28.28 lakh spent.
- Roads: 13 activities, Rs 96.53 lakh planned, Rs 22.51 lakh spent.
- Sanitation: 60 activities, Rs 62.74 lakh planned, Rs 24.98 lakh spent.
- Drinking water: 46 activities, Rs 57.25 lakh planned, Rs 26.44 lakh spent.
- Markets and fairs: 9 activities, Rs 40.63 lakh planned, Rs 18.25 lakh spent.
- Education: 39 activities, Rs 34.97 lakh planned, Rs 5.20 lakh spent.
- Health: 80 activities and Rs 31.80 lakh planned, with nothing spent.
- Land improvement: 12 activities and Rs 14.54 lakh planned, with nothing spent.
- Women and child development: 65 activities and Rs 13.51 lakh planned, with nothing spent.
- Poverty allevation programme: 40 activities and Rs 12.02 lakh planned, with nothing spent.
- Social welfare: 36 activities, Rs 11.38 lakh planned, Rs 6.82 lakh spent.
- Rural electrification: 17 activities, Rs 10.62 lakh planned, Rs 3.41 lakh spent.
- Agriculture: 29 activities and Rs 10.00 lakh planned, with nothing spent.
- Water Conservation: 7 activities and Rs 10.00 lakh planned, with nothing spent.
- GP Office Infrastructure: 4 activities and Rs 7.60 lakh planned, with nothing spent.
- Social forestry and farm forestry: 2 activities and Rs 3.00 lakh planned, with nothing spent.
- Welfare of the weaker sections: 15 activities and Rs 1.50 lakh planned, with nothing spent.
- Libraries: 2 activities and Rs 70,000 planned, with nothing spent.
- Animal husbandry: 1 activity and Rs 39,000 planned, with nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 7 activities, with no planned cost and nothing spent.
- Khadi: 3 activities, with no planned cost and nothing spent.
- Non-conventional energy sources: 1 activity, with no planned cost and nothing spent.
- Public distribution system: 5 activities, with no planned cost and nothing spent.
- Rural housing: 12 activities, with no planned cost and nothing spent.
- Small-scale industries: 2 activities, with no planned cost and nothing spent.
- Technical training and vocational education: 13 activities, with no planned cost and nothing spent.
- Theme 8 - Village with Good Governance: 44 activities and Rs 19.62 lakh planned, with nothing spent.
- Theme 3 - Child Friendly Village: 65 activities and Rs 13.51 lakh planned, with nothing spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 42 activities and Rs 10.00 lakh planned, with nothing spent.
- 65 works are marked ongoing, the fewest of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 25 works are marked abandoned, with Rs 46.72 lakh planned on them. 13 of them were planned in 2021-2022.
- No activities have photo evidence.
- 35 works planned in 2022-2023 or earlier are still marked ongoing. Rs 70.25 lakh of their Rs 83.53 lakh planned cost has been spent (84.1%).
- None of the 640 activities has an administrative approval on file.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- No activities have a technical approval on file.
- 71 activities have an approval cost recorded with no approval record.
- 65 activities have no LSDG theme mapped; their planned cost is Rs 50.00 lakh.
- Its cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out.
- 50.1% of the payments are linked to a planned activity, the 8th highest of 20 Gram Panchayats. The middle value is 42.2%.
- Its profile reports a population of 5,896 (size band: 5,000 to 10,000).
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 1,653 households.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile classes it as Mixed and as near a bus stop.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 1,752 household toilets for 1,653 households.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 1,752 tap connections for 1,653 households.
   (Reported by the Gram Panchayat itself and not checked.)

- Within Gram Panchayat Chikilli, spending measured against plan totals Rs 4.12 crore below plan across 28 focus area values. It is spread across them without one standing out: the largest is Maintenance of community system at 23.9% (Rs 98.63 lakh below plan), then Roads at 18.0% (Rs 74.02 lakh below plan). The remaining 26 together account for Rs 2.39 crore below plan. For size: Maintenance of community system holds 17.3% of the 640 activities behind these totals, against 23.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Maintenance of community system is 22.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, spending totals Rs 1.39 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2021-2022 at 22.9% (Rs 31.82 lakh), then 2024-2025 at 19.2% (Rs 26.63 lakh). The remaining 4 together account for Rs 80.27 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, planned cost totals Rs 5.51 crore across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 59.5% of it (Rs 3.27 crore). The remaining 6 together account for Rs 2.23 crore. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 48.4% of the 640 activities behind these totals, against 59.5% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, spending measured against plan totals Rs 4.12 crore below plan across 7 LSDG theme values. It is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 63.4% of it (Rs 2.61 crore below plan). The remaining 6 together account for Rs 1.51 crore below plan. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 48.4% of the 640 activities behind these totals, against 63.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Theme 6 - Self-sufficient Infrastructure in Village is 20.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, spending measured against plan totals Rs 4.12 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2024-2025 at 33.5% (Rs 1.38 crore below plan), then 2020-2021 at 20.2% (Rs 83.01 lakh below plan). The remaining 4 together account for Rs 1.91 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, spending, general component totals Rs 1.63 crore across 3 activity status values. It is concentrated: WORK ONGOING accounts for 93.1% of it (Rs 1.52 crore). The remaining 2 together account for Rs 11.19 lakh. For size: WORK ONGOING holds 10.2% of the 640 activities behind these totals, against 93.1% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, spending linked to a planned activity totals Rs 1.30 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2024-2025 at 33.7% (Rs 43.95 lakh), then 2025-2026 at 22.7% (Rs 29.60 lakh). The remaining 4 together account for Rs 56.83 lakh.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Chikilli, activities planned totals 640 activities across 2 costed or costless values. It is spread across them without one standing out: the largest is Costless at 51.4% (329 activities), then Costed at 48.6% (311 activities).
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T03 - Where is money planned but not spent?

- used 20 of 20 findings, 550 words, 15 sentences, 36.7 words per sentence, 112 figures, 61% of the handed figures, 1 tries

Across the 20-Gram-Panchayat sample (as of 2026-09-11), planned spending exceeds actual spending in every area reviewed, with no finding indicating cause. The largest gap sits in Uncategorised assets, at Rs 18.60 crore below plan spread across all 20 Gram Panchayats; Sharagada (Rs 3.49 crore, 18.7%) and Boipariguda (Rs 3.13 crore, 16.8%) are the largest single shares, together with the remaining 18 Panchayats accounting for Rs 11.98 crore. Uncategorised also dominates at Panchayat level: Bandhpali shows Rs 1.94 crore overall with Uncategorised at Rs 34.71 lakh (17.9%) against 79.1% of its 729 activities; Barimunda records Rs 69.45 lakh with Uncategorised at Rs 22.81 lakh (32.8%) across 52.9% of activities; Dutimendi is Rs 2.90 crore below plan with Uncategorised at Rs 91.35 lakh (31.5%); Andhrua is concentrated in Uncategorised at Rs 51.17 lakh (50.1%) of Rs 1.02 crore; Bheden reaches Rs 5.60 crore with Uncategorised at Rs 2.09 crore (37.3%) across 69.9% of 838 activities; and Boipariguda’s Rs 4.75 crore total includes Uncategorised among 22 focus areas, with Rural housing at Rs 2.13 crore (44.9%) and Drinking water at Rs 1.26 crore (26.5%).

Several gaps cluster in specific Panchayats across themes. Boipariguda carries Rural housing at Rs 2.13 crore below plan — 95.7% of that theme’s Rs 2.23 crore shortfall — despite holding only 2.0% of the 305 activities, and the same Panchayat records Rs 1.32 crore (10.1%) of Theme 4 Water Sufficient Village’s Rs 13.11 crore gap, behind Kalimela at Rs 3.34 crore (25.5%). Biswamathpur accounts for Rs 1.04 crore (38.7%) of Child Friendly Village’s Rs 2.67 crore shortfall across 20 Panchayats and holds 7.3% of 1,041 activities, with Bheden at Rs 35.09 lakh (13.1%); at the block level Rangeilunda holds 50.3% (Rs 1.34 crore) across 16 blocks; across 9 districts Ganjam holds 63.8% (Rs 1.71 crore) against 28.6% of activities. Biswamathpur also dominates Recreational Facilities at Rs 1.55 crore (53.6%) of Rs 2.90 crore across 20 Panchayats, with 12.2% of 139 activities. Bheden appears in Buildings (Rs 91.44 lakh, 15.1% of Rs 6.06 crore across 20 Panchayats) and in office internet and computer “Not ready” at Rs 5.60 crore (20.1%) of Rs 27.80 crore across 10 Panchayats, behind Kalimela at Rs 5.90 crore (21.2%). Kalimela also leads Water Sources & Structures with Rs 1.52 crore below plan (34.7% of Rs 4.39 crore in movement, against 20.3% of 449 activities) within a net Rs 4.34 crore gap where 1 Panchayat is Rs 2.32 lakh above and 19 are below.

Theme-level concentrations appear in governance and roads. Theme 8 Good Governance shows Rs 2.41 crore below plan across 5 asset categories, with Buildings at Rs 1.66 crore (68.6%) of 1,748 activities (7.2%). Roads total Rs 4.74 crore across 20 Panchayats, led by Govindapur at Rs 87.72 lakh (18.5%) and Chikilli at Rs 74.02 lakh (15.6%). Abandoned works total Rs 5.64 crore across 18 Panchayats, with Sharagada at Rs 1.19 crore (21.1%) and Bheden at Rs 87.81 lakh (15.6%). Other Panchayat-level buildings and irrigation gaps include Mendarajpur at Rs 1.88 crore with Buildings at Rs 31.04 lakh (16.5%) and Irrigation Sources at Rs 30.00 lakh (16.0%). Overall, the sample points to reconciliation priorities in Uncategorised records, Boipariguda’s Rural housing and Drinking water lines, Kalimela and Bheden’s office-readiness and water-structure entries, Rangeilunda and Ganjam’s Child Friendly Village records, and abandoned-work statuses, without assigning cause.

### T04 - How is Barpali block doing?

- used 7 of 8 findings, 822 words, 21 sentences, 39.1 words per sentence, 178 figures, 77% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (62 of 62): A1, A2, A3, A4, A5, A6, A7, G1, G3, F1, F2, H1, E1, E2, E3, E5, E4, D, D, CT, DS, DS, B, B, B, B, B, B, I4, J, J, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, CT, CT, CT, H2, CT, CT

Barpali block carries the heaviest planning load of the 16 blocks, with 1,447 planned activities — far above the middle value of 712 — yet 1,067 of them (73.7%) have no cost attached. Planned cost stands at Rs 5.49 crore (8th of 16, middle value Rs 4.48 crore), with Rs 2.96 crore sanctioned for activities with approvals on file and Rs 2.64 crore actually spent — both 3rd among the 16. Overall spending is 48.1% of planned cost (6th highest, middle value 36.6%), leaving spending Rs 2.85 crore below plan. The cashbook records Rs 3.59 crore received and Rs 3.28 crore paid out, with 80.4% of payments linked to a planned activity, the highest of 16 blocks. Of 180 activities with an administrative approval on file (3rd of 16, middle 104), approvals come mainly from BDO (111), Sarpanch (50) and Engineer (19); 176 have technical approvals, one activity carries an approval cost with no approval record, and an activity with no approval on file is not known to be unapproved — the record may simply be missing.

The block’s execution record is uneven. No works are marked completed, 171 are marked ongoing (3rd most of 16, middle 104), 40 are marked abandoned carrying Rs 79.58 lakh in planned cost with 19 of those planned in 2022-2023, and 76 works planned in 2022-2023 or earlier remain ongoing despite Rs 1.30 crore spent of Rs 1.41 crore planned (92.0%). Photo evidence covers 147 activities across 417 uploads (4th of 16, middle 83). The planned-cost shortfall is spread across years: 2025-2026 (Rs 80.35 lakh), 2023-2024 (Rs 62.62 lakh), and others totaling Rs 1.42 crore together, with spending itself spread across fiscal years without one dominating — 2020-2021 is largest at Rs 55.47 lakh (21.0%). Year-by-year ratios range from 31.6% in 2025-2026 to 68.4% in 2024-2025, with 2020-2021 at 62.5%, 2022-2023 at 55.3% and 2021-2022 at 44.3%.

Within the two Gram Panchayats in the data — Bandhpali and Bhatigaon — the split is uneven. Bandhpali holds 61.0% of the Rs 5.49 crore planned cost (Rs 3.34 crore) against Bhatigaon’s 39.0% (Rs 2.14 crore) but only 50.4% of activities. Its spending is Rs 1.40 crore (53.1%) against Bhatigaon’s Rs 1.24 crore (46.9%), so its share of spending exceeds its share of activities. Bandhpali’s execution gap is wider: Rs 1.94 crore below plan (68.2% of the block’s total Rs 2.85 crore gap) versus Bhatigaon’s Rs 90.49 lakh, giving Bandhpali 41.9% and Bhatigaon 57.7%. Bandhpali also holds all 6 activities under approval and 83 of the 171 ongoing works, while Bhatigaon holds 88; Bandhpali’s spending is spread across themes, with Theme 6 at Rs 99.22 lakh (33.1%) and Theme 4 at Rs 91.57 lakh (30.6%), totaling Rs 2.99 crore across seven theme values.

By sector, drinking water dominates at 259 activities (Rs 1.72 crore planned, Rs 73.46 lakh spent), followed by sanitation (172 activities, Rs 1.10 crore planned, Rs 45.81 lakh spent), education (39, Rs 52.51 lakh / Rs 31.37 lakh), maintenance of community system (102, Rs 48.85 lakh / Rs 39.93 lakh) and GP Office Infrastructure (12, Rs 38.77 lakh / Rs 19.12 lakh). Roads (16 activities, Rs 38.16 lakh / Rs 12.00 lakh), women and child development (120, Rs 21.54 lakh / Rs 12.44 lakh), health (162, Rs 17.97 lakh / Rs 10.61 lakh), administrative and technical support (20, Rs 17.89 lakh / Rs 10.68 lakh), land improvement (73 activities, Rs 9.23 lakh planned, nothing spent), water conservation (20, Rs 8.23 lakh / Rs 5.96 lakh), animal husbandry (5, Rs 6.00 lakh, nothing spent), social forestry (4, Rs 3.34 lakh, nothing spent) and rural electrification (7, Rs 2.30 lakh / Rs 2.30 lakh) show lower or zero execution. Several sectors have no cost or spending: welfare of weaker sections (9, Rs 1.73 lakh), social welfare (49, Rs 3,000), agriculture (24), fisheries (1), fuel and fodder (5), non-conventional energy (1), poverty alleviation (186), public distribution system (4), rural housing (125) and technical training (32). By theme, Water Sufficient Village (279 activities, Rs 1.80 crore / Rs 79.41 lakh), Self-sufficient Infrastructure (448, Rs 1.69 crore / Rs 96.22 lakh) and Clean and Green Village (173, Rs 1.10 crore / Rs 45.81 lakh) lead; 173 activities (Rs 28.96 lakh planned, Rs 10.68 lakh spent) carry no LSDG theme, while Theme 1 (56 activities) and Theme 8 (198, Rs 38.77 lakh / Rs 19.12 lakh) are present, and Theme 3 (Child Friendly Village, 120, Rs 21.54 lakh / Rs 12.44 lakh) is recorded.

Funding is largely untied: Rs 1.73 crore tied grant (31.6%) against Rs 3.75 crore untied (68.4%). Taken together, Barpali presents high planning volume — especially in 2023-2024 (458 activities, 344 without cost) and 2024-2025 (469, 426 without cost) — alongside stalled execution: no completed works, 171 ongoing, 40 abandoned, a Rs 2.85 crore execution gap, and large sectors with planned costs but zero spending, all spread across Bandhpali and Bhatigaon without either Gram Panchayat fully closing the gap.

What the officer sees instead:

```
Barpali block
- Barpali block has 1,447 planned activities, the most of 16 blocks. The middle value for these 16 is 712.
- 1,067 of them (73.7%) have no cost attached.
- Its planned cost is Rs 5.49 crore, the 8th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.96 crore has been sanctioned for the activities with an approval on file, the 3rd highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 2.64 crore on planned activities, the 3rd highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 48.1% of the planned cost, the 6th highest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 2.85 crore below plan.
- Its cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out.
- 80.4% of the payments are linked to a planned activity, the highest of 16 blocks. The middle value is 46.5%.
- 180 of the 1,447 activities (12.4%) have an administrative approval on file, the 3rd most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 176 activities have a technical approval on file.
- 1 activity has an approval cost recorded with no approval record.
- 171 works are marked ongoing, the 3rd most of 16 blocks. The middle value is 104.
- No works are marked completed.
- 40 works are marked abandoned, with Rs 79.58 lakh planned on them. 19 of them were planned in 2022-2023.
- 76 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.30 crore of their Rs 1.41 crore planned cost has been spent (92.0%).
- 147 activities have photo evidence (417 uploads), the 4th most of 16 blocks. The middle value is 83.
- Of the planned cost, Rs 1.73 crore is tied grant (31.6%) and Rs 3.75 crore is untied grant (68.4%).
- Approvals on file, by who approved: BDO 111, Sarpanch 50, Engineer 19.
- Theme 4 - Water Sufficient Village: 279 activities, Rs 1.80 crore planned, Rs 79.41 lakh spent.
- XV Finance Commission: 125 approvals, Rs 2.09 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 55 approvals, Rs 87.55 lakh sanctioned.
- In 2020-2021: 44 activities, Rs 88.73 lakh planned, Rs 55.47 lakh spent, 62.5% of the plan.
- In 2021-2022: 41 activities, Rs 96.06 lakh planned, Rs 42.58 lakh spent, 44.3% of the plan.
- In 2022-2023: 66 activities, Rs 78.05 lakh planned, Rs 43.16 lakh spent, 55.3% of the plan.
- In 2023-2024: 458 activities (344 with no cost), Rs 1.04 crore planned, Rs 41.53 lakh spent, 39.9% of the plan.
- In 2024-2025: 469 activities (426 with no cost), Rs 64.07 lakh planned, Rs 43.85 lakh spent, 68.4% of the plan.
- In 2025-2026: 369 activities (297 with no cost), Rs 1.17 crore planned, Rs 37.10 lakh spent, 31.6% of the plan.
- Barpali block has 2 Gram Panchayats in the data.
- Bandhpali Gram Panchayat: 729 activities, Rs 3.34 crore planned, Rs 1.40 crore spent, 41.9% of the plan.
- Bhatigaon Gram Panchayat: 718 activities, Rs 2.14 crore planned, Rs 1.24 crore spent, 57.7% of the plan.
- Theme 6 - Self-sufficient Infrastructure in Village: 448 activities, Rs 1.69 crore planned, Rs 96.22 lakh spent.
- Drinking water: 259 activities, Rs 1.72 crore planned, Rs 73.46 lakh spent.
- Sanitation: 172 activities, Rs 1.10 crore planned, Rs 45.81 lakh spent.
- Education: 39 activities, Rs 52.51 lakh planned, Rs 31.37 lakh spent.
- Maintenance of community system: 102 activities, Rs 48.85 lakh planned, Rs 39.93 lakh spent.
- GP Office Infrastructure: 12 activities, Rs 38.77 lakh planned, Rs 19.12 lakh spent.
- Roads: 16 activities, Rs 38.16 lakh planned, Rs 12.00 lakh spent.
- Women and child development: 120 activities, Rs 21.54 lakh planned, Rs 12.44 lakh spent.
- Health: 162 activities, Rs 17.97 lakh planned, Rs 10.61 lakh spent.
- Administrative & Technical Support: 20 activities, Rs 17.89 lakh planned, Rs 10.68 lakh spent.
- Land improvement: 73 activities and Rs 9.23 lakh planned, with nothing spent.
- Water Conservation: 20 activities, Rs 8.23 lakh planned, Rs 5.96 lakh spent.
- Animal husbandry: 5 activities and Rs 6.00 lakh planned, with nothing spent.
- Social forestry and farm forestry: 4 activities and Rs 3.34 lakh planned, with nothing spent.
- Rural electrification: 7 activities, Rs 2.30 lakh planned, Rs 2.30 lakh spent.
- Welfare of the weaker sections: 9 activities and Rs 1.73 lakh planned, with nothing spent.
- Social welfare: 49 activities and Rs 3,000 planned, with nothing spent.
- Agriculture: 24 activities, with no planned cost and nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 5 activities, with no planned cost and nothing spent.
- Non-conventional energy sources: 1 activity, with no planned cost and nothing spent.
- Poverty allevation programme: 186 activities, with no planned cost and nothing spent.
- Public distribution system: 4 activities, with no planned cost and nothing spent.
- Rural housing: 125 activities, with no planned cost and nothing spent.
- Technical training and vocational education: 32 activities, with no planned cost and nothing spent.
- Theme 5 - Clean and Green Village: 173 activities, Rs 1.10 crore planned, Rs 45.81 lakh spent.
- Unmapped theme: 173 activities, Rs 28.96 lakh planned, Rs 10.68 lakh spent.
- Theme 8 - Village with Good Governance: 198 activities, Rs 38.77 lakh planned, Rs 19.12 lakh spent.
- 173 activities have no LSDG theme mapped; their planned cost is Rs 28.96 lakh.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 56 activities, with no planned cost and nothing spent.
- Theme 3 - Child Friendly Village: 120 activities, Rs 21.54 lakh planned, Rs 12.44 lakh spent.

- Within block Barpali, spending totals Rs 2.64 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Bandhpali at 53.1% (Rs 1.40 crore), then Bhatigaon at 46.9% (Rs 1.24 crore). For size: Bandhpali holds 50.4% of the 1,447 activities behind these totals, against 53.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, planned cost totals Rs 5.49 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Bandhpali at 61.0% (Rs 3.34 crore), then Bhatigaon at 39.0% (Rs 2.14 crore). For size: Bandhpali holds 50.4% of the 1,447 activities behind these totals, against 61.0% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, spending measured against plan totals Rs 2.85 crore below plan across 2 Gram Panchayats. It is concentrated: Bandhpali accounts for 68.2% of it (Rs 1.94 crore below plan). The one remaining, Bhatigaon, accounts for Rs 90.49 lakh below plan. For size: Bandhpali holds 50.4% of the 1,447 activities behind these totals, against 68.2% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bandhpali is 41.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, activities ongoing totals 171 activities across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Bhatigaon at 51.5% (88 activities), then Bandhpali at 48.5% (83 activities). For size: Bhatigaon holds 49.6% of the 1,447 activities behind these totals, against 51.5% of activities ongoing -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, spending measured against plan totals Rs 2.85 crore below plan across 6 fiscal years. It is spread across them without one standing out: the largest is 2025-2026 at 28.2% (Rs 80.35 lakh below plan), then 2023-2024 at 22.0% (Rs 62.62 lakh below plan). The remaining 4 together account for Rs 1.42 crore below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, activities under approval totals 6 activities across 2 Gram Panchayats. It is concentrated: Bandhpali accounts for 100.0% of it (6 activities). The one remaining, Bhatigaon, accounts for 0 activities. For size: Bandhpali holds 50.4% of the 1,447 activities behind these totals, against 100.0% of activities under approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, spending totals Rs 2.64 crore across 6 fiscal years. It is spread evenly across them -- no single fiscal year accounts for it. The largest, 2020-2021, holds 21.0% (Rs 55.47 lakh), against an even share of 16.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within block Barpali, spending, general component totals Rs 2.99 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 33.1% (Rs 99.22 lakh), then Theme 4 - Water Sufficient Village at 30.6% (Rs 91.57 lakh). The remaining 5 together account for Rs 1.09 crore. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 31.0% of the 1,447 activities behind these totals, against 33.1% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T05 - Which places are behaving differently from the rest?

- used 20 of 20 findings, 642 words, 17 sentences, 37.8 words per sentence, 100 figures, 92% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across 20 Gram Panchayats, spending measured against plan is generally spread evenly across categories, with consistent low-spending patterns in output codes and work types; however, five Gram Panchayats—Boipariguda, Chikilli, Laxmipur, Dutimendi, Biswamathpur, Kalimela, and several others—repeatedly depart from these norms, and the largest spending-plan gaps are sharply concentrated in specific villages and social-composition groups.

Within Rural housing, total spending measured against plan is Rs 2.23 crore below plan, with Boipariguda accounting for 95.7% (Rs 2.13 crore below plan) despite holding only 2.0% of 305 activities, while the remaining 19 Gram Panchayats together account for Rs 9.50 lakh. Within output type Code 103, the gap is Rs 2.73 crore below plan, with Boipariguda holding 81.8% (Rs 2.23 crore below plan) against 10.7% of 763 activities and a ratio of 0.2%, leaving Rs 49.81 lakh spread across the other 19. Among the 3 SC-majority Gram Panchayats (1,610 activities), the gap is Rs 5.43 crore below plan, with Dutimendi at 53.5% (Rs 2.90 crore) versus 35.6% of activities. Among 6 Gram Panchayats far from a bus stop (3,781 activities), the gap is Rs 14.14 crore below plan, with Biswamathpur holding 51.1% (Rs 7.23 crore) against 14.3% of activities at a ratio of 16.4%. Among 2 ST-majority Gram Panchayats (1,434 activities), the gap is Rs 6.80 crore below plan, with Kalimela accounting for 86.7% (Rs 5.90 crore) against 59.4% of activities at a ratio of 23.0%, while Haldikudar accounts for Rs 90.62 lakh.

Against this, 19 of 20 Gram Panchayats spread spending measured against plan evenly across fund-component values, with Chikilli alone uneven; 19 of 20 spread it evenly across focus areas, except Chikilli; 18 of 20 spread it evenly across activity-status values, except Boipariguda and Laxmipur; 19 spread it evenly across type-of-work values, except Laxmipur; and 19 spread spending measured against sanction evenly across fiscal years, except Chikilli. Similarly, 19 of 20 spread spending measured against sanction evenly across output-type values except Chikilli; 19 of 20 spread it evenly across fund-component values except Chikilli; 18 of 20 spread it evenly across type-of-work values except Chikilli and Laxmipur; and 17 of 20 spread it evenly across activity-status values except Boipariguda, Chikilli, and Laxmipur.

For specific low values, across 17 of 20 Gram Panchayats Code 101 and Code 105 are lowest in spending measured against plan among output-type values, with exceptions in Boipariguda (Code 101 and Code 103), Karuabahal (Code 101 and Code 103), and Haldikudar (Code 101 and Code 104). Separately, across 19 of 20 Code 101 is the lowest, except Boipariguda where Code 103 is lowest; across 17 of 20 Code 101 is lowest, with Andhrua, Itipur, and Sharagada showing Code 105 instead. For spending measured against sanction, 17 of 20 show Code 101 and Code 105 as lowest, except Kalimela and Kalyansinghpur (Code 101 and Code 104) and Chikilli (no clear pattern). For work types, 16 of 20 show Maintenance and New/Fresh as lowest, with different patterns in Haldikudar, Itipur, Karuabahal, and one other. For activity status, 17 of 20 show Activity Approved as lowest, except Boipariguda and Laxmipur (no clear pattern) and Itipur (different pattern).

Taken together, the 20-Gram-Panchayat sample shows that Boipariguda, Chikilli, and Laxmipur are the places behaving differently: Boipariguda carries extreme, disproportionate below-plan totals in both Rural housing and Code 103 and departs from even-spread patterns across activity status and output-type lows; Chikilli is the consistent outlier in uneven distribution across fund component, focus area, fiscal year, output type, type of work, and activity status for both plan and sanction metrics [1-01728, 1-01723, 1-01742, 1-01733, 1-01711, 1-01771, 1-01753]; and Laxmipur also shows uneven spread in activity status and type of work and lacks clear patterns in output-type and activity-status lows. Meanwhile, Dutimendi, Biswamathpur, and Kalimela stand out within particular social-composition and distance groups for large, concentrated gaps. No causal interpretation is supported by these records. (Analysis current as of 2026-09-11.)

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

- used 1 of 1 findings, 141 words, 4 sentences, 35.2 words per sentence, 14 figures, 100% of the handed figures, 1 tries

As of the 2026-09-11 review, the 20-Gram-Panchayat sample shows Gram Panchayat Profile — Who Lives There and What They Have — running Rs 51.96 crore below plan across 16 blocks, with no single block dominating the gap. Rangeilunda carries the largest share at 17.5% (Rs 9.11 crore below plan) but holds only 9.2% of the 12,704 activities behind these totals; Kalimela is next at 11.3% (Rs 5.90 crore below plan); and the remaining 14 blocks together account for Rs 36.96 crore below plan. The shortfall is therefore widespread rather than concentrated in one block, and Rangeilunda’s share of the gap exceeds its share of recorded activities. The underlying block-level records should be reconciled with sanctioned and paid amounts across all 16 blocks, with closer examination of Rangeilunda’s spending-plan alignment relative to its activity load and Kalimela’s position in the same reconciliation.

### T07 - Where does the gap sit?

- used 15 of 15 findings, 441 words, 13 sentences, 33.9 words per sentence, 68 figures, 49% of the handed figures, 2 tries

The gap is not isolated to one panchayat or one programme; it repeats across categories, themes, and geographies. Across the 20 Gram Panchayats sampled, spending measured against plan totals Rs 51.96 crore below plan within Costed works alone, and Rs 34.36 crore within New/Fresh works, with Rs 30.97 crore within Code 101 output, Rs 15.11 crore within Code 105, and Rs 18.60 crore within the Uncategorised asset category. Within Theme 6 - Self-sufficient Infrastructure in Village, the gap is Rs 20.13 crore, within Theme 4 - Water Sufficient Village it is Rs 13.11 crore, within Theme 8 - Village with Good Governance Rs 2.41 crore, and within Rural housing Rs 2.23 crore.

Where the gap lands depends on whether one looks at spread or record completeness. By amount, several large panchayats dominate: Biswamathpur is the largest in Costed works at Rs 7.23 crore below plan (13.9%), in New/Fresh works at Rs 5.43 crore (15.8%), in Code 101 at Rs 5.42 crore (17.5%), and in the 5,000 to 10,000 people band at Rs 7.23 crore (27.5%); Kalimela is largest in Theme 4 at Rs 3.34 crore (25.5%) and in Code 105 at Rs 1.76 crore (11.7%); Sharagada is largest in Uncategorised at Rs 3.49 crore (18.7%), in Theme 6 at Rs 3.36 crore (16.7%), and in Code 105 at Rs 4.19 crore (27.7%). By distance band, Near panchayats hold Rs 37.82 crore below plan (72.8%) against Rs 14.14 crore for Far. District-level patterns in the LSDG theme comparisons show Bargarh and Ganjam as lowest in spending measured against plan across 6 of 7 theme values, except in Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest.

However, sharp concentration in a few records signals reconciliation issues rather than purely geographic spread. Rural housing is 95.7% in Boipariguda (Rs 2.13 crore below plan) despite that panchayat holding only 2.0% of the 305 activities; within Boipariguda, Rural housing is 44.9% of Rs 4.75 crore below plan across 22 focus areas, with Drinking water at 26.5% (Rs 1.26 crore). Theme 8 has Rs 2.20 crore (91.3%) tied to (not recorded) scheme values across 1,681 rows with no scheme on file, and within its asset categories Buildings alone is Rs 1.66 crore (68.6%) of Rs 2.41 crore. Theme 6 shows 91.9% (Rs 18.51 crore) in (not recorded) scheme values across 4,036 rows lacking a scheme entry. These patterns sit alongside the broader, distributed gaps in Costed and New/Fresh outputs, indicating missing scheme and asset-class records are present in the data and should be reconciled where spending is shown as below plan. As of 2026-09-11, the sample does not establish causality for these differences.

### T08 - Break down spending by block

- used 3 of 3 findings, 288 words, 9 sentences, 32.0 words per sentence, 42 figures, 96% of the handed figures, 1 tries

In this 20 Gram Panchayat sample (analysis run 2026-09-11), spending by block is spread across 16 blocks totaling Rs 25.35 crore, with no single block dominant: Bhubaneswar is the largest at 13.1% (Rs 3.33 crore) and Rangeilunda is second at 10.8% (Rs 2.73 crore), while the remaining 14 blocks together account for Rs 19.29 crore. Bhubaneswar holds 10.4% of the 12,704 activities behind these totals, against 13.1% of spending — a group's total grows with how much of the work it holds.

Within district Ganjam, the Rs 6.00 crore across three blocks is similarly spread without one standing out: Rangeilunda accounts for 45.5% (Rs 2.73 crore), Sheragada for 31.3% (Rs 1.88 crore), and Khallikote for Rs 1.39 crore, with 2,723 activities recorded. Rangeilunda holds 42.7% of these activities against 45.5% of spending — a group's total grows with how much of the work it holds.

Within district Bargarh, the Rs 5.44 crore across three blocks is spread without one standing out: Barpali accounts for 48.4% (Rs 2.64 crore), Bheden for 29.7% (Rs 1.62 crore), and Attabira for Rs 1.19 crore, with 3,062 activities recorded. Barpali holds 47.3% of these activities against 48.4% of spending — a group's total grows with how much of the work it holds. These are recorded totals, not mined patterns — the parts add up to the whole.

At the district-block level, Rangeilunda (Ganjam; Rs 2.73 crore, 42.7% of 2,723 activities) and Barpali (Bargarh; Rs 2.64 crore, 47.3% of 3,062 activities) record comparable spending shares and activity loads, while in the broader 16-block view Rangeilunda represents 10.8% of the Rs 25.35 crore spread across 12,704 activities. Overall, spending and activity volumes align within each grouping, with larger work shares corresponding to larger spending shares.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 129 words, 4 sentences, 32.2 words per sentence, 10 figures, 80% of the handed figures, 1 tries

Across the 20-Gram-Panchayat sample, Gram Panchayat Report Card by Year records Rs 25.35 crore in spending spread across nine districts without any single district dominating the total. Ganjam is the largest at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore), and together the remaining seven districts account for Rs 13.90 crore. Activity counts align with these shares: Ganjam holds 21.4% of the 12,704 activities behind the totals, close to its 23.7% spending share, indicating that spending scales with work volume rather than diverging from it. For the Department of Panchayati Raj & Drinking Water, this even spread means no district commands disproportionate resources in this sample; district-level review should account for the Ganjam–Bargarh share versus the others without attributing the split to any particular driver.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 475 words, 11 sentences, 43.2 words per sentence, 87 figures, 98% of the handed figures, 1 tries

On “who is driving the shortfall”: in the sample, authority-level records for Theme 6 (Self-sufficient Infrastructure in Village) point to missing attribution rather than named bodies, with 4,036 rows carrying no sanctioning authority and counted as “(not recorded).” These unattributed rows account for Rs 18.51 crore of the Rs 20.13 crore net below plan—91.9% of the Rs 20.15 crore moving in total—with the single “(not recorded)” contribution at Rs 18.51 crore below plan. Among the 12 recorded authority values, one adds Rs 96,382 while seven subtract Rs 20.14 crore. At Gram Panchayat level, Theme 6’s Rs 20.13 crore below plan is spread across all 20: Sharagada is largest at 16.7% (Rs 3.36 crore), then Biswamathpur at 13.2% (Rs 2.66 crore), with the remaining 18 at Rs 14.12 crore together; Sharagada holds 5.2% of the 4,693 activities but 16.7% of the spending-plan measure, a ratio of 19.6%. Theme 4 (Water Sufficient Village) shows a spread Rs 13.11 crore below plan across the 20: Kalimela 25.5% (Rs 3.34 crore), Boipariguda 10.1% (Rs 1.32 crore), the rest Rs 8.45 crore together; Kalimela holds 11.0% of 1,575 activities versus 25.5% of the shortfall, a 16.3% ratio. By fiscal year, 2020-2021 is spread at Rs 7.81 crore below plan—Sharagada 32.5% (Rs 2.54 crore), Biswamathpur 11.5% (Rs 90.17 lakh), others Rs 4.37 crore—Sharagada 5.1% of 571 activities versus 32.5% of the gap, a 12.3% ratio; 2025-2026 is spread at Rs 11.14 crore below plan—Bheden 28.9% (Rs 3.22 crore), Biswamathpur 10.0% (Rs 1.11 crore), others Rs 6.81 crore—Bheden 8.2% of 2,914 activities versus 28.9% of the gap, a 1.2% ratio. By focus area, Rural housing is concentrated: Boipariguda holds 95.7% of Rs 2.23 crore below plan (Rs 2.13 crore), the other 19 together Rs 9.50 lakh, with Boipariguda at 2.0% of 305 activities versus 95.7% of the gap and a 0.0% ratio. By cost status, Costed records total Rs 51.96 crore below plan spread across all 20: Biswamathpur 13.9% (Rs 7.23 crore), Kalimela 11.3% (Rs 5.90 crore), the rest Rs 38.84 crore; Biswamathpur is 4.3% of 5,630 activities versus 13.9% of the gap, a 16.4% ratio. Across all themes, the spending-plan measure belongs evenly to all Gram Panchayats with no single panchayat accounting for it. District-level, Bargarh and Ganjam are lowest in spending measured against plan across 6 of 7 themes; Theme 4 is the exception, where Ganjam and Malkangiri are lowest. Taken together, the sample shows no single Gram Panchayat, year, theme, district, or authority value drives every gap; the heaviest single concentration is the unattributed “(not recorded)” block in Theme 6, while other shortfalls are broadly distributed with localized peaks—Boipariguda in Rural housing, Sharagada in 2020-2021, Bheden in 2025-2026, Kalimela in Theme 4. As of 2026-09-11, this points to reconciliation priorities—Theme 6 authority records, Rural housing in Boipariguda, and district-level checks in Bargarh and Ganjam—rather than a single causal driver.

### T11 - How is tied grant planned split across fiscal years?

- used 1 of 1 findings, 86 words, 3 sentences, 28.7 words per sentence, 9 figures, 88% of the handed figures, 1 tries

Within the 20-Gram-Panchayat sample, the Tied Grant’s Rs 10.91 crore is spread across six fiscal years without any one year monopolising the total. The largest share falls in 2021-2022 at 19.3% (Rs 2.11 crore), only modestly above an even 16.7%, while that same year carries 11.5% of the 960 activities behind these figures, against 19.3% of the planned value. The distribution is therefore broadly flat across years, and the year with the greatest share of planned value is associated with a smaller share of recorded activities.

### T13 - Tell me about untied grants.

- used 17 of 17 findings, 494 words, 11 sentences, 44.9 words per sentence, 93 figures, 74% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20 Gram Panchayats in the sample, untied grant planned totals Rs 2.73 crore under output type Code 103, heavily concentrated in Boipariguda at Rs 2.22 crore (81.5%) across 763 activities; Rs 1.02 crore under tied or untied grant Other spread across 8 Gram Panchayats, led by Mendarajpur at Rs 41.10 lakh (40.5%) across 53 activities; Rs 17.92 crore under asset category Uncategorised spread across 20 Gram Panchayats, led by Sharagada at Rs 3.19 crore (17.8%) and Boipariguda at Rs 3.09 crore (17.2%) across 8,439 activities; Rs 8.91 crore in fund component Basic Grant (untied) spread across 19 Gram Panchayats, led by Sharagada at Rs 1.02 crore (11.4%) and Kalimela at Rs 60.54 lakh (6.8%) across 542 activities; and Rs 16.95 crore under tied or untied grant Untied spread across 19 Gram Panchayats, led by Sharagada at Rs 1.44 crore (8.5%) and Kalimela at Rs 1.21 crore (7.1%) across 1,088 activities.

Fiscal-year records show Rs 19.27 crore in 2023-2024, with (not recorded) accounting for Rs 16.48 crore (85.5%) among 4,183 rows carrying no sanctioning authority; Rs 10.48 crore in 2025-2026, with (not recorded) at Rs 8.34 crore (79.6%) among 2,634 rows; and Rs 4.59 crore in 2022-2023 spread across 7 sanctioning authority values, led by (not recorded) at Rs 1.89 crore (41.2%) among 263 rows and Sarpanch at Rs 1.43 crore (31.3%). Within Gram Panchayat Biswamathpur, untied grant planned totals Rs 7.75 crore across 4 sanctioning authority values, with (not recorded) at Rs 6.73 crore (86.9%) among 414 rows. Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, the total is Rs 30.07 crore across 12 sanctioning authority values, with (not recorded) at Rs 18.84 crore (62.6%) among 4,036 rows. In 2023-2024 across 20 Gram Panchayats, Biswamathpur is at Rs 5.05 crore (26.2%) and Boipariguda at Rs 3.84 crore (19.9%) among 4,607 activities.

Under focus area Rural housing, Rs 2.23 crore is recorded across 20 Gram Panchayats, with Boipariguda accounting for Rs 2.13 crore (95.7%) among 305 activities. Among sanctioning authority values, Sarpanch holds the highest untied grant planned across all fiscal years; Code 101 accounts for the majority in 19 of 20 Gram Panchayats, except Boipariguda and Code 101 together with Code 105 lead in 18 of 20 Gram Panchayats, except Haldikudar. Among LSDG theme values, Theme 6 - Self-sufficient Infrastructure in Village is highest in 18 of 20 Gram Panchayats, with Boipariguda (Unmapped LSDG theme) and Kalimela (Theme 4 - Water Sufficient Village) as exceptions. Among social composition groups, ALL/ General public accounts for the majority of untied grant planned among who the work is for values.

The pattern to check is large blank sanctioning-authority fields—4,183 rows in 2023-2024, 2,634 in 2025-2026, 4,036 under Theme 6, and 414 in Biswamathpur—alongside extreme gram-panchayat and focus-area concentrations in Boipariguda (Code 103, Rural housing) and Biswamathpur (2023-2024). Several entries also sit in Uncategorised assets and Unmapped LSDG themes, which points to reconciliation of both authority records and classification entries rather than confirmed misallocation.

What the officer sees instead:

```
- Within output type Code 103, untied grant planned totals Rs 2.73 crore across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 81.5% of it (Rs 2.22 crore). The remaining 19 together account for Rs 50.42 lakh. For size: Boipariguda holds 10.7% of the 763 activities behind these totals, against 81.5% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within tied or untied grant Other, untied grant planned totals Rs 1.02 crore across 8 Gram Panchayats. It is spread across them without one standing out: the largest is Mendarajpur at 40.5% (Rs 41.10 lakh), then Sharagada at 17.3% (Rs 17.56 lakh). The remaining 6 together account for Rs 42.93 lakh. For size: Mendarajpur holds 45.3% of the 53 activities behind these totals, against 40.5% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Uncategorised, untied grant planned totals Rs 17.92 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 17.8% (Rs 3.19 crore), then Boipariguda at 17.2% (Rs 3.09 crore). The remaining 18 together account for Rs 11.64 crore. For size: Sharagada holds 9.5% of the 8,439 activities behind these totals, against 17.8% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2023-2024, untied grant planned totals Rs 19.27 crore across 5 sanctioning authority values. It is concentrated: (not recorded) accounts for 85.5% of it (Rs 16.48 crore). The remaining 4 together account for Rs 2.79 crore. 4,183 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 16.48 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, untied grant planned totals Rs 7.75 crore across 4 sanctioning authority values. It is concentrated: (not recorded) accounts for 86.9% of it (Rs 6.73 crore). The remaining 3 together account for Rs 1.01 crore. 414 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 6.73 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across 12 sanctioning authority values. It is concentrated: (not recorded) accounts for 62.6% of it (Rs 18.84 crore). The remaining 11 together account for Rs 11.24 crore. 4,036 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 18.84 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2022-2023, untied grant planned totals Rs 4.59 crore across 7 sanctioning authority values. It is spread across them without one standing out: the largest is (not recorded) at 41.2% (Rs 1.89 crore), then Sarpanch at 31.3% (Rs 1.43 crore). The remaining 5 together account for Rs 1.26 crore. 263 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 1.89 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2025-2026, untied grant planned totals Rs 10.48 crore across 5 sanctioning authority values. It is concentrated: (not recorded) accounts for 79.6% of it (Rs 8.34 crore). The remaining 4 together account for Rs 2.13 crore. 2,634 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 8.34 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fund component Basic Grant (untied), untied grant planned totals Rs 8.91 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 11.4% (Rs 1.02 crore), then Kalimela at 6.8% (Rs 60.54 lakh). The remaining 17 together account for Rs 7.29 crore. For size: Sharagada holds 5.5% of the 542 activities behind these totals, against 11.4% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within tied or untied grant Untied, untied grant planned totals Rs 16.95 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 8.5% (Rs 1.44 crore), then Kalimela at 7.1% (Rs 1.21 crore). The remaining 17 together account for Rs 14.30 crore. For size: Sharagada holds 4.1% of the 1,088 activities behind these totals, against 8.5% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2023-2024, untied grant planned totals Rs 19.27 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 26.2% (Rs 5.05 crore), then Boipariguda at 19.9% (Rs 3.84 crore). The remaining 18 together account for Rs 10.38 crore. For size: Biswamathpur holds 4.6% of the 4,607 activities behind these totals, against 26.2% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Rural housing, untied grant planned totals Rs 2.23 crore across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore). The remaining 19 together account for Rs 9.50 lakh. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all fiscal years, Sarpanch has the highest untied grant planned among sanctioning authority values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of untied grant planned among output type values. Exception: Boipariguda (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Code 101 and Code 105 lead in untied grant planned among output type values. Exception: Haldikudar (different pattern)
   (ranked 7 of 32 in the current feed)

- Across nearly all Gram Panchayats (18/20), Theme 6 - Self-sufficient Infrastructure in Village has the highest untied grant planned among LSDG theme values. Exception: Boipariguda (Unmapped LSDG theme has the highest untied grant planned among LSDG theme values); Kalimela (Theme 4 - Water Sufficient Village has the highest untied grant planned among LSDG theme values)
   (ranked 20 of 32 in the current feed)

- Across all social composition groups, ALL/ General public accounts for the majority of untied grant planned among who the work is for values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### T14 - Anything I should be looking at in Ganjam?

- used 8 of 8 findings, 1284 words, 31 sentences, 41.4 words per sentence, 242 figures, 100% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (51 of 70): A1, A2, A3, A4, A5, B, B, B, B, B, B, I4, C, C, C, C, C, C, CT, CT, CT, CT, CT, D, C, C, C, C, C, C, CT, E1, E2, E3, E5, J, J, J, F1, F2, H1, D, DS, DS, DS, DS, DS, H2, G1, G3, E4

In Ganjam, the planning record is large but execution and documentation gaps are widespread. The district shows 2,723 planned activities, second among 9 districts and well above the middle value of 1,129. Of these, 1,768 (64.9%) have no cost attached. Its planned cost is Rs 23.85 crore, the highest of 9 districts against a middle value of Rs 5.95 crore; Rs 6.30 crore has been sanctioned for activities with an approval on file, also the highest with a middle value of Rs 2.33 crore; and spending on planned activities is Rs 6.00 crore, the highest with a middle value of Rs 2.17 crore. Yet spending is 25.2% of the planned cost, the 3rd lowest of 9 districts with a middle value of 35.9%, and Rs 17.85 crore below plan.

The gap is not uniform. By year, 2023-2024 recorded the largest shortfall, with Rs 7.45 crore planned, 1,090 activities (809 with no cost), and Rs 1.01 crore spent (13.5%); 2020-2021 had Rs 5.89 crore planned and Rs 1.37 crore spent (23.2%); 2024-2025 had Rs 2.77 crore planned and Rs 1.01 crore spent (36.4%); 2025-2026 had Rs 3.70 crore planned and Rs 61.96 lakh spent (16.7%); 2021-2022 had Rs 2.30 crore planned and Rs 98.44 lakh spent (42.7%); and 2022-2023 had Rs 1.73 crore planned and Rs 1.01 crore spent (58.5%). Among the 4 Gram Panchayats in the data, spending measured against plan totals Rs 17.85 crore below plan, spread across them without one standing out: the largest share is Biswamathpur at 40.5% (Rs 7.23 crore below plan), then Sharagada at 25.9% (Rs 4.63 crore below plan), with the remaining 2 together accounting for Rs 6.00 crore below plan; Biswamathpur holds 19.8% of the 2,723 activities behind these totals, against 40.5% of spending measured against plan, and as a ratio it is 16.4%. Among 3 blocks, sanctioned amount totals Rs 6.30 crore, spread across Rangeilunda at 56.5% (Rs 3.56 crore) and Sheragada at 43.5% (Rs 2.74 crore), with Khallikote at Rs 0; Rangeilunda holds 42.7% of the 2,723 activities behind these totals, against 56.5% of sanctioned amount. Spending linked to a planned activity totals Rs 5.65 crore across the 3 blocks: Rangeilunda at 45.5% (Rs 2.57 crore), Sheragada at 31.4% (Rs 1.78 crore), Khallikote at Rs 1.30 crore; Rangeilunda holds 52.9% of the 1,786 vouchers behind these totals, against 45.5% of spending linked to a planned activity. By theme, spending measured against plan totals Rs 17.85 crore below plan across 7 LSDG theme values, concentrated in Theme 6 - Self-sufficient Infrastructure in Village at 50.9% (Rs 9.08 crore below plan), with the remaining 6 together accounting for Rs 8.77 crore below plan; Theme 6 holds 38.1% of the 2,723 activities behind these totals, against 50.9% of spending measured against plan, and as a ratio it is 23.1%; other themes include maintenance of community system (Rs 4.55 crore planned, Rs 66.95 lakh spent), sanitation (Rs 4.41 crore planned, Rs 1.28 crore spent), drinking water (Rs 2.87 crore planned, Rs 1.25 crore spent), roads (Rs 2.22 crore planned, Rs 59.29 lakh spent), women and child development (Rs 1.88 crore planned, Rs 17.67 lakh spent), social welfare (Rs 1.68 crore planned, Rs 53.07 lakh spent), Theme 5 - Clean and Green Village (Rs 4.45 crore planned, Rs 1.28 crore spent), Theme 4 - Water Sufficient Village (Rs 3.99 crore planned, Rs 1.25 crore spent), Theme 3 - Child Friendly Village (Rs 1.88 crore planned, Rs 17.67 lakh spent), Theme 8 - Village with Good Governance (Rs 68.69 lakh planned, Rs 19.34 lakh spent), and Theme 1 - Poverty Free and Enhanced Livelihoods Village (Rs 35.57 lakh planned, Rs 5.29 lakh spent). The plan mix is 17.0% tied grant (Rs 4.06 crore) and 83.0% untied grant (Rs 19.79 crore). Several sectors show no spending despite planned costs: water conservation (31 activities and Rs 1.12 crore planned); agriculture (99 activities and Rs 23.00 lakh planned); non-conventional energy sources (3 activities and Rs 4.60 lakh planned); social forestry and farm forestry (7 activities and Rs 3.00 lakh planned); welfare of the weaker sections (29 activities and Rs 1.50 lakh planned); animal husbandry (3 activities and Rs 39,000 planned); and others with no planned cost and nothing spent, including fisheries, fuel and fodder, khadi, public distribution system, rural housing, and small-scale industries [p-district-313-C-fisheries; p-district-313-C-fuel-and-fodder; p-district-313-C-khadi; p-district-313-C-public-distribution-system; p-district-313-C-rural-housing; p-district-313-C-small-scale-industries]. Unmapped themes cover 177 activities with Rs 67.80 lakh planned and Rs 32.13 lakh spent.

Work-status tracking is weak. 399 works are marked ongoing, the most of 9 districts with a middle value of 181; no works are marked completed; and 66 works are marked abandoned, with Rs 1.91 crore planned on them, of which 20 were planned in 2020-2021. Among Gram Panchayats, planned money on abandoned works totals Rs 1.91 crore, concentrated in Sharagada at 62.1% (Rs 1.19 crore), with the remaining 3 together accounting for Rs 72.47 lakh; Sharagada holds 33.8% of the 2,723 activities behind these totals, against 62.1% of planned money on abandoned works. Meanwhile, 183 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 3.66 crore planned and Rs 3.27 crore spent on them (89.2%). At block level, Rangeilunda (1,163 activities, Rs 11.84 crore planned, Rs 2.73 crore spent, 23.1%), Khallikote (640 activities, Rs 5.51 crore planned, Rs 1.39 crore spent, 25.2%), and Sheragada (920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent, 28.9%) all show substantial plan-spend gaps. Spending measured against sanction totals Rs 1.68 crore below sanction across 4 Gram Panchayats, concentrated in Sharagada at 51.0% (Rs 85.77 lakh below sanction), with the remaining 3 together accounting for Rs 82.57 lakh below sanction; Sharagada holds 33.8% of the 2,723 activities behind these totals, against 51.0% of spending measured against sanction. Within 4 Gram Panchayats, activities planned without a cost total 1,768, spread with Sharagada at 40.8% (722 activities) and Mendarajpur at 23.8% (421 activities), the remaining 2 together accounting for 625; Sharagada holds 33.8% of the 2,723 activities behind these totals, against 40.8% of activities planned without a cost.

Administrative approvals are incomplete. Of 2,723 activities, 358 (13.1%) have an administrative approval on file, the 2nd most of 9 districts with a middle value of 181; an activity with no approval on file is not known to be unapproved, the record may simply be missing. Technical approvals match the same 358 activities, and 76 activities have an approval cost recorded with no approval record. Approvals on file are mostly by Engineer (177), then Gram Panchayat (133), Sarpanch (41), with all others at 7. Sanction sources include XV Finance Commission (262 approvals, Rs 4.44 crore sanctioned), 5TH STATE FINANCE COMMISSION (72 approvals, Rs 1.42 crore sanctioned), Code 1518 (22 approvals, Rs 34.53 lakh sanctioned), Code 1526 (1 approval, Rs 4.49 lakh sanctioned), and Own Funds (1 approval, Rs 4.34 lakh sanctioned). 177 activities have no LSDG theme mapped, with a planned cost of Rs 67.80 lakh. The cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out, and 35.4% of payments are linked to a planned activity, the 4th lowest of 9 districts with a middle value of 47.0%. Photo evidence exists for 277 activities (666 uploads), the 3rd most of 9 districts with a middle value of 166. Across 6 fiscal years, spending measured against plan totals Rs 17.85 crore below plan, spread with 2023-2024 at 36.1% (Rs 6.44 crore below plan) and 2020-2021 at 25.3% (Rs 4.52 crore below plan), the remaining 4 together accounting for Rs 6.88 crore.

Officials should reconcile the large volume of missing costs, unmapped themes, missing approvals, and stagnant work statuses, particularly the 183 older ongoing works and 66 abandoned works, and verify cashbook-payment links given that only 35.4% of payments are tied to planned activities.

What the officer sees instead:

```
Ganjam district
- Ganjam district has 2,723 planned activities, the 2nd most of 9 districts. The middle value for these 9 is 1,129.
- 1,768 of them (64.9%) have no cost attached.
- Its planned cost is Rs 23.85 crore, the highest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 6.30 crore has been sanctioned for the activities with an approval on file, the highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 6.00 crore on planned activities, the highest of 9 districts. The middle value is Rs 2.17 crore.
- In 2023-2024: 1,090 activities (809 with no cost), Rs 7.45 crore planned, Rs 1.01 crore spent, 13.5% of the plan.
- In 2020-2021: 143 activities, Rs 5.89 crore planned, Rs 1.37 crore spent, 23.2% of the plan.
- In 2024-2025: 782 activities (589 with no cost), Rs 2.77 crore planned, Rs 1.01 crore spent, 36.4% of the plan.
- In 2025-2026: 538 activities (370 with no cost), Rs 3.70 crore planned, Rs 61.96 lakh spent, 16.7% of the plan.
- In 2021-2022: 84 activities, Rs 2.30 crore planned, Rs 98.44 lakh spent, 42.7% of the plan.
- In 2022-2023: 86 activities, Rs 1.73 crore planned, Rs 1.01 crore spent, 58.5% of the plan.
- Ganjam district has 3 blocks and 4 Gram Panchayats in the data.
- Maintenance of community system: 286 activities, Rs 4.55 crore planned, Rs 66.95 lakh spent.
- Sanitation: 240 activities, Rs 4.41 crore planned, Rs 1.28 crore spent.
- Drinking water: 186 activities, Rs 2.87 crore planned, Rs 1.25 crore spent.
- Roads: 53 activities, Rs 2.22 crore planned, Rs 59.29 lakh spent.
- Women and child development: 298 activities, Rs 1.88 crore planned, Rs 17.67 lakh spent.
- Social welfare: 141 activities, Rs 1.68 crore planned, Rs 53.07 lakh spent.
- Theme 5 - Clean and Green Village: 243 activities, Rs 4.45 crore planned, Rs 1.28 crore spent.
- Theme 4 - Water Sufficient Village: 217 activities, Rs 3.99 crore planned, Rs 1.25 crore spent.
- Theme 3 - Child Friendly Village: 298 activities, Rs 1.88 crore planned, Rs 17.67 lakh spent.
- Theme 8 - Village with Good Governance: 617 activities, Rs 68.69 lakh planned, Rs 19.34 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 133 activities, Rs 35.57 lakh planned, Rs 5.29 lakh spent.
- Of the planned cost, Rs 4.06 crore is tied grant (17.0%) and Rs 19.79 crore is untied grant (83.0%).
- Water Conservation: 31 activities and Rs 1.12 crore planned, with nothing spent.
- Agriculture: 99 activities and Rs 23.00 lakh planned, with nothing spent.
- Non-conventional energy sources: 3 activities and Rs 4.60 lakh planned, with nothing spent.
- Social forestry and farm forestry: 7 activities and Rs 3.00 lakh planned, with nothing spent.
- Welfare of the weaker sections: 29 activities and Rs 1.50 lakh planned, with nothing spent.
- Animal husbandry: 3 activities and Rs 39,000 planned, with nothing spent.
- Unmapped theme: 177 activities, Rs 67.80 lakh planned, Rs 32.13 lakh spent.
- 399 works are marked ongoing, the most of 9 districts. The middle value is 181.
- No works are marked completed.
- 66 works are marked abandoned, with Rs 1.91 crore planned on them. 20 of them were planned in 2020-2021.
- 183 works planned in 2022-2023 or earlier are still marked ongoing. Rs 3.27 crore of their Rs 3.66 crore planned cost has been spent (89.2%).
- Rangeilunda block: 1,163 activities, Rs 11.84 crore planned, Rs 2.73 crore spent, 23.1% of the plan.
- Khallikote block: 640 activities, Rs 5.51 crore planned, Rs 1.39 crore spent, 25.2% of the plan.
- Sheragada block: 920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent, 28.9% of the plan.
- 358 of the 2,723 activities (13.1%) have an administrative approval on file, the 2nd most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 358 activities have a technical approval on file.
- 76 activities have an approval cost recorded with no approval record.
- Approvals on file, by who approved: Engineer 177, Gram Panchayat 133, Sarpanch 41, all others 7.
- XV Finance Commission: 262 approvals, Rs 4.44 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 72 approvals, Rs 1.42 crore sanctioned.
- Code 1518: 22 approvals, Rs 34.53 lakh sanctioned.
- Code 1526: 1 approval, Rs 4.49 lakh sanctioned.
- Own Funds: 1 approval, Rs 4.34 lakh sanctioned.
- 177 activities have no LSDG theme mapped; their planned cost is Rs 67.80 lakh.
- Its cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out.
- 35.4% of the payments are linked to a planned activity, the 4th lowest of 9 districts. The middle value is 47.0%.
- 277 activities have photo evidence (666 uploads), the 3rd most of 9 districts. The middle value is 166.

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

- used 20 of 20 findings, 328 words, 9 sentences, 36.4 words per sentence, 43 figures, 31% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Within the 20-Gram-Panchayat sample, abandoned-work exposure sits at Rs 5.85 crore in planned money, spread across 18 Gram Panchayats; by activity status, WORK ONGOING records Rs 25.45 lakh. Sharagada dominates New/Fresh works at Rs 72.52 lakh and Maintenance works at Rs 1.10 crore, holding 23.6% and 43.1% of those totals respectively, with Bandhpali at Rs 51.89 lakh in New/Fresh and Kalyansinghpur at Rs 28.39 lakh in Maintenance; Bheden carries Bheden at Rs 32.54 lakh in Clean and Green Village and Roads at Rs 15.82 lakh; Kalyansinghpur carries Work Ongoing at Rs 10.81 lakh. Upgradation is led by Chikilli at Rs 18.14 lakh and Hirlipali at Rs 15.50 lakh. Maintenance of community system is heavily concentrated in Sharagada at Rs 56.07 lakh, and Sharagada also holds Rs 67.09 lakh in Sarpanch-sanctioned abandoned works. District-level patterns place Bargarh at Rs 23.11 lakh within Village with Good Governance and Bargarh at Rs 6.75 lakh within Child Friendly Village. Within governance, the fiscal-year split is extreme: 2021-2022 holds Rs 26.72 lakh of Rs 42.00 lakh, and 1,681 rows carry no sanctioning authority, accounting for Rs 29.11 lakh in that theme marked (not recorded). Across themes, Self-sufficient Infrastructure reaches Rs 2.30 crore led by Sharagada at Rs 77.65 lakh, while Good Governance totals Rs 42.00 lakh across 9 districts and Child Friendly Village totals Rs 11.40 lakh across 9 districts. The sample also notes Bargarh has the highest planned money on abandoned works among districts; Code 101 is dominant across Gram Panchayats and districts except Andhrua, Boipariguda, Laxmipur, and Koraput; Sanitation is highest across 7/9 districts except Koraput and Kandhamal; New/Fresh is highest activities abandoned across 5/6 fiscal years except 2022-2023, where Maintenance is highest; and Code 101 is highest across 5/6 fiscal years except 2022-2023, where Code 105 is highest. Reconcile Sharagada’s Sarpanch-sanctioned, community-system, and Maintenance records with block and district authorities; check Bheden’s Roads and Clean records; verify Bargarh’s governance entries; and address 1,681 (not recorded) sanctioning-authority rows in Theme 8.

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

- used 8 of 8 findings, 233 words, 8 sentences, 29.1 words per sentence, 45 figures, 74% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A4, A4, A5, A5, A6, A7, A6, A7

Kalimela and Bheden are the two largest entries among six Gram Panchayats with panchayat bhawan No, together accounting for 22.9% (852 activities) and 22.5% (838 activities) of the 3,721 planned activities. Kalimela reports a population of 10,681 (31.0%) and Bheden 9,005 (26.1%), out of 34,462 across the six. In planning, Kalimela lists 460 activities with a cost (26.2%) and Bheden 372 (21.1%), within 1,759 such activities overall. Their planned costs are Rs 7.65 crore (33.4%) and Rs 7.22 crore (31.5%) of Rs 22.92 crore; 392 Kalimela activities (46.0%) and 466 Bheden activities (55.6%) carry no cost. Sanctioned amounts for activities with approvals on file stand at Rs 2.08 crore (23.4%) for Kalimela and Rs 1.76 crore (19.8%) for Bheden, within Rs 8.88 crore; the general spending component is Rs 2.07 crore (24.2%) and Rs 1.72 crore (20.2%) of Rs 8.53 crore. Actual spending reaches Rs 1.76 crore (22.9%) in Kalimela and Rs 1.62 crore (21.1%) in Bheden, within Rs 7.68 crore. Both blocks rank near the bottom in execution against plan: Kalimela spends 23.0% and Bheden 22.4%, versus a middle value of 36.6%, leaving them Rs 5.90 crore and Rs 5.60 crore below plan, within a total shortfall of Rs 15.24 crore across the six. The records show large, closely matched planning volumes in both blocks, with extensive activities lacking cost and spending running well behind sanctioned and planned figures, without showing causality.

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 323 words, 9 sentences, 35.9 words per sentence, 55 figures, 91% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A2, A3, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

Compared with Hirlipali, Chikilli shows a larger planning footprint paired with absent sanctions and a wider execution gap, while Hirlipali carries more uncosted activities but recorded approvals and closer spending alignment. Chikilli lists 640 planned activities, 9th among 20 Gram Panchayats with a median of 602.5, and 329 (51.4%) carry no cost; its planned cost is Rs 5.51 crore, 6th highest against a median of Rs 3.10 crore. Nothing has been sanctioned on record, spending reaches Rs 1.39 crore on planned activities, 9th highest near the Rs 1.28 crore median, which is 25.2% of plan—6th lowest versus a 42.0% median—leaving Rs 4.12 crore below plan. Hirlipali lists 777 activities, 5th most, with 563 (72.5%) lacking cost; its plan is Rs 2.46 crore, 7th lowest. Rs 1.25 crore is sanctioned for activities with approvals on file, 8th lowest near the Rs 1.37 crore median, spending is Rs 1.19 crore, 7th lowest, at 48.3% of plan—7th highest and near median—Rs 1.27 crore below plan. In Chikilli, administrative and technical approvals rank lowest across 5 of 6 fiscal years, with 2023-2024 excepted (no clear pattern). Both Gram Panchayats spread spending, general component across seven LSDG themes: Chikilli records Rs 1.63 crore, led by Theme 6 - Self-sufficient Infrastructure in Village at 46.9% (Rs 76.32 lakh) and Theme 5 - Clean and Green Village at 19.2% (Rs 31.28 lakh), with Theme 6 holding 48.4% of activities versus 46.9% of spending; Hirlipali records Rs 1.30 crore, led by Theme 6 at 33.7% (Rs 43.89 lakh) and Theme 4 - Water Sufficient Village at 32.0% (Rs 41.67 lakh), with Theme 6 holding 33.1% of activities versus 33.7% of spending. Among 19 of 20 Gram Panchayats, spending measured against plan and sanction is spread evenly across fund component values with no single component accounting for it; Chikilli is the uneven exception in both measures. The observed differences in scale, cost attachment, sanction presence, and spending-to-plan ratios do not establish causes.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 415 words, 12 sentences, 34.6 words per sentence, 44 figures, 45% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (12 of 14): A3, A2, A4, A5, A6, A7, A3, A2, A4, A5, A6, A7

In the 20-Gram-Panchayat sample, Khordha and Cuttack districts show comparable planning footprints but diverging execution and record-completion patterns that are not explained as cause-and-effect by the available data. Khordha carries 1,316 planned activities with a planned cost of Rs 5.95 crore; of these, 546 (41.5%) have no cost attached. Cuttack shows 1,104 planned activities with a planned cost of Rs 5.35 crore, and 465 (42.1%) have no cost attached. Sanctioned approvals sit at Rs 4.06 crore in Khordha versus Rs 2.33 crore in Cuttack; spending is Rs 3.33 crore versus Rs 2.17 crore respectively. Spending represents 55.9% of planned cost in Khordha versus 40.5% in Cuttack, with shortfalls of Rs 2.63 crore and Rs 3.18 crore.

Within Khordha’s three Gram Panchayats—Andhrua, Barimunda, and Itipur—expenditure is spread rather than concentrated in one panchayat. Planned cost totals Rs 5.95 crore, with Andhrua at Rs 2.51 crore and Barimunda at Rs 1.77 crore; the spending gap below plan is Rs 2.63 crore, with Andhrua accounting for Rs 1.02 crore and Itipur Rs 90.99 lakh; total spending is Rs 3.33 crore led by Andhrua at Rs 1.49 crore and Barimunda at Rs 1.08 crore; and spending linked to a planned activity is Rs 3.26 crore led by Andhrua at Rs 1.49 crore.

Within Cuttack’s two Gram Panchayats—Dadhapatna and Govindapur—the same spread pattern holds, but the share of missing-cost records is closely matched with Khordha’s. Planned cost is Rs 5.35 crore, divided Rs 3.00 crore to Govindapur and Rs 2.34 crore to Dadhapatna; the gap below plan is Rs 3.18 crore, with Govindapur at Rs 2.07 crore and Dadhapatna at Rs 1.10 crore; total spending is Rs 2.17 crore split as Rs 1.24 crore in Dadhapatna and Rs 92.85 lakh in Govindapur; and plan-linked spending is Rs 2.07 crore split Rs 1.20 crore in Dadhapatna and Rs 86.26 lakh in Govindapur. The sample-level proportion of activities without cost—roughly 41.5% in Khordha and 42.1% in Cuttack—together with the presence of this gap within both districts, suggests the issue is widespread across the sample rather than isolated to either district.

These figures point to reconciliation priorities: verify cost-attached completeness across both districts, reconcile the Rs 2.63 crore and Rs 3.18 crore plan-to-spend gaps at the panchayat level, and check whether the concentration of plan-linked spending in particular panchayats—such as Andhrua in Khordha and Dadhapatna in Cuttack—corresponds correctly to the underlying voucher and work records. No causal inference about drivers should be drawn; the patterns indicate where records and approvals warrant closer review.

What the officer sees instead:

```
Khordha district
- Its planned cost is Rs 5.95 crore, the 5th highest of 9 districts. The middle value is Rs 5.95 crore.
- 546 of them (41.5%) have no cost attached.
- Rs 4.06 crore has been sanctioned for the activities with an approval on file, the 3rd highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 3.33 crore on planned activities, the 3rd highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 55.9% of the planned cost, the highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.63 crore below plan.

Cuttack district
- Its planned cost is Rs 5.35 crore, the 4th lowest of 9 districts. The middle value is Rs 5.95 crore.
- 465 of them (42.1%) have no cost attached.
- Rs 2.33 crore has been sanctioned for the activities with an approval on file, the 5th highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 2.17 crore on planned activities, the 5th highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 40.5% of the planned cost, the 4th highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 3.18 crore below plan.

- Within district Cuttack, spending totals Rs 2.17 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Dadhapatna at 57.1% (Rs 1.24 crore), then Govindapur at 42.9% (Rs 92.85 lakh). For size: Dadhapatna holds 51.2% of the 1,104 activities behind these totals, against 57.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, spending measured against plan totals Rs 3.18 crore below plan across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 65.3% (Rs 2.07 crore below plan), then Dadhapatna at 34.7% (Rs 1.10 crore below plan). For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 65.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Govindapur is 30.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, spending linked to a planned activity totals Rs 2.07 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Dadhapatna at 58.3% (Rs 1.20 crore), then Govindapur at 41.7% (Rs 86.26 lakh). For size: Dadhapatna holds 42.5% of the 831 vouchers behind these totals, against 58.3% of spending linked to a planned activity -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, planned cost totals Rs 5.35 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 56.2% (Rs 3.00 crore), then Dadhapatna at 43.8% (Rs 2.34 crore). For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 56.2% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending measured against plan totals Rs 2.63 crore below plan across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 38.9% (Rs 1.02 crore below plan), then Itipur at 34.7% (Rs 90.99 lakh below plan). The one remaining, Barimunda, accounts for Rs 69.45 lakh below plan. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 38.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Andhrua is 59.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending totals Rs 3.33 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 44.7% (Rs 1.49 crore), then Barimunda at 32.3% (Rs 1.08 crore). The one remaining, Itipur, accounts for Rs 76.58 lakh. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 44.7% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, planned cost totals Rs 5.95 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 42.1% (Rs 2.51 crore), then Barimunda at 29.7% (Rs 1.77 crore). The one remaining, Itipur, accounts for Rs 1.68 crore. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 42.1% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending linked to a planned activity totals Rs 3.26 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 45.5% (Rs 1.49 crore), then Barimunda at 31.4% (Rs 1.02 crore). The one remaining, Itipur, accounts for Rs 75.26 lakh. For size: Andhrua holds 41.4% of the 2,135 vouchers behind these totals, against 45.5% of spending linked to a planned activity -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### VAG-02 - What should I raise at the next review meeting?

- used 16 of 16 findings, 435 words, 17 sentences, 25.6 words per sentence, 73 figures, 59% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Spending measured against plan in this 20-Gram-Panchayat sample is consistently below plan, with record-keeping gaps and sharp geographic and thematic concentrations.

Theme-level shortfalls are large and uneven. Theme 6 - Self-sufficient Infrastructure in Village shows Rs 20.13 crore below plan across 8 focus area values; Maintenance of community system carries Rs 7.12 crore below plan (35.4%) and Roads Rs 4.74 crore below plan (23.5%). Theme 8 - Village with Good Governance totals Rs 2.41 crore below plan across 5 asset category values; it spreads across blocks without one dominant—Bheden shows Rs 59.78 lakh below plan (24.8%) and Kalimela Rs 37.29 lakh below plan (15.5%)—while Buildings carries Rs 1.66 crore below plan (68.6%). Theme 3 - Child Friendly Village shows Rs 2.67 crore below plan across 9 districts; within that sample, Rangeilunda accounts for Rs 1.34 crore below plan (50.3%) with 18.5% of the 1,041 activities. Theme 5 - Clean and Green Village is Rs 8.62 crore below plan across 16 blocks, with Rangeilunda at Rs 2.36 crore below plan (27.4%) and Bheden at Rs 93.73 lakh below plan (10.9%). Theme 4 - Water Sufficient Village is Rs 13.11 crore below plan across 20 Gram Panchayats; Kalimela is Rs 3.34 crore below plan (25.5%) and Boipariguda Rs 1.32 crore below plan (10.1%).

Within Rural housing, Boipariguda holds 95.7% of the Rs 2.23 crore below plan across 20 Gram Panchayats, with 2.0% of the 305 activities. Within Gram Panchayat Sharagada—4.63 crore below plan across 22 focus area values—Maintenance of community system is Rs 2.74 crore below plan (59.3%) with 9.7% of the 920 activities.

Record-keeping gaps are extensive. Within Theme 6, 4,036 rows carry no scheme on file—counted as (not recorded)—representing Rs 18.51 crore below plan (91.9%). Within Theme 8, 1,681 rows carry no sanctioning authority, counting as (not recorded) and representing Rs 2.20 crore below plan (91.3%). Activity types within Theme 8 further show Public Works at Rs 2.10 crore below plan (87.1%) against Beneficiary Oriented Programmes at Rs 31.04 lakh below plan; Public Works holds 27.3% of the 1,748 activities. Across social groups, Drinking water and Sanitation record the lowest spending measured against plan among focus area values. District patterns place Bargarh and Ganjam lowest across 6/7 LSDG themes, with Theme 4 excepting Ganjam and Malkangiri. Planning patterns in 18/20 Gram Panchayats assign the highest untied grant to Theme 6, excepting Boipariguda (Unmapped LSDG theme) and Kalimela (Theme 4).

For the review: reconcile Sharagada’s maintenance-community systems and Rural housing at Boipariguda; verify Theme 8 sanctions and schemes, especially 1,681 unsanctioned and 4,036 missing-scheme rows; and check Block-level splits in Rangeilunda, Bheden, Kalimela, Sheragada and Sheragada.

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

- used 10 of 10 findings, 296 words, 5 sentences, 59.2 words per sentence, 60 figures, 62% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The largest spending-plan gaps sit in three places: Theme 6 – Self-sufficient Infrastructure in Village at Rs 20.13 crore across 20 Gram Panchayats, spread among Sharagada (16.7%, Rs 3.36 crore), Biswamathpur (13.2%, Rs 2.66 crore) and 18 others; the same theme at block level across 16 blocks with Sheragada at 16.7% (Rs 3.36 crore) and Rangeilunda at 15.4% (Rs 3.11 crore); and office internet/computer “Not ready” at Rs 27.80 crore across 10 Gram Panchayats, with Kalimela at 21.2% (Rs 5.90 crore) and Bheden at 20.1% (Rs 5.60 crore). Rangeilunda also carries Theme 3 – Child Friendly Village at Rs 2.67 crore across 16 blocks (50.3%, Rs 1.34 crore) and Theme 5 – Clean and Green Village at Rs 8.62 crore across 16 blocks (27.4%, Rs 2.36 crore), with Bheden also in Theme 5 (10.9%, Rs 93.73 lakh) and Theme 8 – Village with Good Governance (28.2%, Rs 11.83 lakh of Rs 42.00 lakh planned on abandoned works) alongside Kalyansinghpur (28.3%, Rs 11.89 lakh). Concentration elsewhere includes Rural Housing at Rs 2.23 crore, where Boipariguda holds 95.7% (Rs 2.13 crore) despite 2.0% of 305 activities; Theme 4 – Water Sufficient Village at Rs 13.11 crore with Kalimela at 25.5% (Rs 3.34 crore) and Boipariguda at 10.1% (Rs 1.32 crore); and distance to bus stop “Far” at Rs 14.14 crore, with Biswamathpur at 51.1% (Rs 7.23 crore). At district level, Bargarh and Ganjam are lowest in spending measured against plan across 6 of 7 LSDG themes, except Theme 4 where Ganjam and Malkangiri are lowest. Given these patterns in the 20-Gram-Panchayat sample (run 2026-09-11), direct reconciliation to Boipariguda’s rural housing records, Kalimela and Bheden’s infrastructure and IT records, Rangeilunda’s block-level Theme 3 and Theme 5 files, and Bargarh/Ganjam district returns; do not treat these figures as causal explanations.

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

- used 10 of 10 findings, 449 words, 13 sentences, 34.5 words per sentence, 83 figures, 97% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Within this 20-Gram-Panchayat sample, spending linked to a planned activity reaches Rs 24.00 crore across 72 calendar months, spread without a single dominant month; the largest is 2025-03 at 4.4% (Rs 1.05 crore), followed by 2026-03 at 4.2% (Rs 99.60 lakh), with the remaining 70 months together accounting for Rs 21.95 crore. Over 24 calendar quarters, the same spending totals Rs 24.00 crore with no outstanding quarter; 2026-Q1 is largest at 8.3% (Rs 1.99 crore) and 2025-Q1 is second at 8.0% (Rs 1.92 crore), leaving Rs 20.08 crore across the remaining 22 quarters. At Gram Panchayat Andhrua, the quarterly pattern is sharper: Rs 1.49 crore over 24 quarters, with 2026-Q1 at 18.8% (Rs 27.88 lakh) and 2025-Q1 at 17.6% (Rs 26.11 lakh), and Rs 94.56 lakh across the other 22 quarters. So the overall flow is steady, but Andhrua concentrates far more in those first quarters.

Year-level records reinforce that not all years behave alike. In fiscal year 2023-2024, spending linked to a planned activity is Rs 3.66 crore across 12 months, with 2024-02 at 15.3% (Rs 55.84 lakh) and 2024-03 at 10.6% (Rs 38.88 lakh), and Rs 2.71 crore in the other 10 months. Fiscal year 2020-2021 is very different: Rs 42.43 lakh across 12 months, with 2021-02 at 50.9% (Rs 21.59 lakh) and 2021-03 at 33.2% (Rs 14.08 lakh), leaving only Rs 6.76 lakh for the remaining 10 months. These figures are spread across months without one standing out in the respective years, yet 2020-2021 clearly clusters toward the year-end.

Broader measures confirm both recent quarter-end spikes and recurring seasonality. Several measures show outliers at 2025-03 and 2026-03 in calendar month (6/9), except that spending linked to a planned activity has an outlier at 2022-01 (above); at 2026-Q1 in calendar quarter (8/9), except spending linked to a planned activity (different pattern); and at 2021-Q1 in calendar quarter (5/9), with several measures including spending linked to a planned activity, sanction records, and payment vouchers showing different patterns. Cashbook money paid out carries a seasonal pattern (PERIOD_12) across calendar month in 3/4 population size bands — except 10,000 people and above (different pattern) — and across 2/3 time-unit values (month, quarter, or fiscal year), with fiscal year being the exception (no clear pattern). Taken together, the sample points to a generally even flow with notable quarter-end and year-end concentrations at specific panchayats and years, alongside a 12-month seasonality in cashbook payouts that is not uniform across fiscal years or larger populations; these are observable patterns in the records, not evidence of cause. As of 2026-09-11, officials should check whether 2020-2021-style year-end clustering, 2026-Q1 quarter spikes, and cashbook seasonal peaks recur in current books rather than assuming steady monthly movement.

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

- used 11 of 11 findings, 449 words, 18 sentences, 24.9 words per sentence, 67 figures, 66% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 2026-09-11, the quarter’s records point to four linked concerns for attention.

Spending measured against plan is running well below plan in concentrated pockets across themes and geographies. Theme 6 - Self-sufficient Infrastructure in Village records Rs 20.13 crore below plan across 16 blocks, led by Sheragada at Rs 3.36 crore and Rangeilunda at Rs 3.11 crore, together with Rs 13.67 crore in the remaining 14 blocks. Theme 5 - Clean and Green Village is Rs 8.62 crore below plan across 20 Gram Panchayats, with Biswamathpur at Rs 2.15 crore and Bheden at Rs 93.73 lakh. Theme 3 - Child Friendly Village is Rs 2.67 crore below plan across 9 districts, and Ganjam alone accounts for Rs 1.71 crore — 63.8% of the theme total — against 28.6% of its 1,041 activities. Theme 8 - Village with Good Governance is Rs 2.41 crore below plan across 5 asset category values, 68.6% of it in Buildings (Rs 1.66 crore) despite that category holding only 7.2% of 1,748 activities.

Sanctioning authority and asset-category records are heavily incomplete in that same theme. Of Rs 2.41 crore below plan in Theme 8, Rs 2.20 crore (91.3%) sits against (not recorded), with 1,681 rows carrying no sanctioning authority on file. The remaining 4 recorded authority values together account for Rs 21.03 lakh. Meanwhile Buildings — only 7.2% of activities — carries 68.6% of the gap. In Rural housing, Boipariguda holds 95.7% of the Rs 2.23 crore gap (Rs 2.13 crore) on just 2.0% of 305 activities. Within Boipariguda itself, the spread is Rs 4.75 crore below plan across 22 focus areas, with Rural housing at Rs 2.13 crore and Drinking water at Rs 1.26 crore.

District-level patterns are consistent enough to flag reconciliation needs, not to establish cause. Bargarh and Ganjam are the lowest districts in spending measured against plan across 6 of 7 theme values, except Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest. Spending linked to a planned activity is rising across calendar quarter in 6 of 9 districts — Bargarh, Koraput, and Cuttack differ — and the 24-quarter record totals Rs 24.00 crore, led by 2026-Q1 at Rs 1.99 crore and 2025-Q1 at Rs 1.92 crore, with Rs 20.08 crore in the remaining 22 quarters. Several measures also show an outlier at 2026-Q1 (above) in 8 of 9 measures; spending linked to a planned activity is the exception.

Recommendations for this quarter: reconcile the 1,681 Theme 8 rows missing sanctioning authority; verify Boipariguda’s Rural housing and Drinking water records; and check why Bargarh, Ganjam, and Cuttack diverge from the quarter-over-quarter increase seen elsewhere. These patterns warrant follow-up and record reconciliation; the data do not establish cause.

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
