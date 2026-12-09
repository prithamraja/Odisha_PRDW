# Writer test: glm-low

Run 2026-11-25T11:32:35 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | z-ai/glm-5.3 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 32 |
| Answers lost (plain sentences shown instead) | 18 (18 on 2_numerals_cited, 2 on 1_ids_known) |
| Passed on the first try | 17 |
| Writer calls | 83 |
| Seconds per answer, middle | 13.5 |
| Findings used, of those handed (middle) | 9.0 of 9.5 |
| Words per answer, middle | 505.5 |
| Words per answer, most | 723 |
| Sentences per answer, middle | 15.5 |
| Words per sentence, middle | 29.9 |
| Sentences over 25 words | 62% |
| Figures per answer, middle | 59.5 |
| Figures per sentence, middle | 3.3 |
| Sentences with more than 2 figures | 56% |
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

- used 7 of 8 findings, 425 words, 13 sentences, 32.7 words per sentence, 40 figures, 36% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (15 of 61): A3, A5, A6, A7, B, B, B, B, G1, G3, C, C, C, A4, A2

Biswamathpur's spending picture is dominated by a single number: it has spent Rs 1.42 crore against a planned cost of Rs 8.65 crore — the largest plan among the 20 Gram Panchayats in the sample, but the lowest rate of spending at 16.4%, against a middle value of 42.0%. That leaves it Rs 7.23 crore below plan. The gap is not spread evenly: 2023-2024 alone accounts for 68.6% of it, at Rs 4.96 crore below plan. That year had 214 activities, of which 125 carry no cost, with Rs 5.16 crore planned and only Rs 20.69 lakh spent — 4.0% of the plan. That single large, largely unexecuted year of planning, rather than weak delivery year after year, is the main reason the overall rate looks so low. The other years show spending much closer to their plans: 80.5% in 2022-2023, 75.1% in 2024-2025 and 67.9% in 2021-2022. Recorded spending itself is spread across the six fiscal years without one standing out — the largest is 2020-2021 at Rs 28.07 lakh — but only 32.3% of the payments in its cashbook are linked to a planned activity, the 7th lowest of 20, so much of the money flowing out (Rs 4.39 crore paid against Rs 4.15 crore received) cannot be matched to the plan records at all.

Two record-keeping gaps compound the picture. First, most of the shortfall sits on activities with no scheme on file: 414 rows carry no scheme, together accounting for Rs 6.81 crore of the Rs 7.23 crore below plan. Second, nearly all voucher-linked spending — 100.0% — falls under Public Works, which also accounts for Rs 7.22 crore of the gap against plan. Among focus areas, Sanitation holds the largest shortfall at Rs 2.10 crore below plan (11.3% of its plan spent), followed by Women and child development at Rs 1.04 crore below plan; notably, Water Conservation, Land improvement and Poverty alleviation programme activities have planned costs but nothing spent at all.

Against sanction rather than plan, the picture is tighter: Rs 1.84 crore has been sanctioned for activities with an approval on file, and spending is Rs 42.13 lakh below sanction, spread across the six years with no single one dominant. Together with the fact that 296 of its 540 activities have no cost attached, this suggests the gap is driven by the size and costing of the plan itself — particularly the 2023-2024 batch — rather than by spending falling short of what was formally approved, though the records available cannot establish why any of this is so.

What the officer sees instead:

```
Biswamathpur Gram Panchayat
- Its planned cost is Rs 8.65 crore, the highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.42 crore on planned activities, the 6th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 16.4% of the planned cost, the lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 7.23 crore below plan.
- In 2023-2024: 214 activities (125 with no cost), Rs 5.16 crore planned, Rs 20.69 lakh spent, 4.0% of the plan.
- In 2022-2023: 19 activities, Rs 33.06 lakh planned, Rs 26.60 lakh spent, 80.5% of the plan.
- In 2024-2025: 109 activities (76 with no cost), Rs 29.75 lakh planned, Rs 22.36 lakh spent, 75.1% of the plan.
- In 2021-2022: 14 activities, Rs 38.19 lakh planned, Rs 25.94 lakh spent, 67.9% of the plan.
- Its cashbook shows Rs 4.15 crore received and Rs 4.39 crore paid out.
- 32.3% of the payments are linked to a planned activity, the 7th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- Water Conservation: 10 activities and Rs 61.00 lakh planned, with nothing spent.
- Land improvement: 6 activities and Rs 50.00 lakh planned, with nothing spent.
- Poverty allevation programme: 46 activities and Rs 13.55 lakh planned, with nothing spent.
- Rs 1.84 crore has been sanctioned for the activities with an approval on file, the 4th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- 296 of them (54.8%) have no cost attached.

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

- used 7 of 8 findings, 750 words, 25 sentences, 30.0 words per sentence, 104 figures, 52% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (32 of 58): I4, J, A3, A5, A6, A7, B, B, B, B, B, C, C, C, C, C, C, C, C, C, C, A2, H2, F1, F2, D, E1, E2, E3, E5, G1, G3

**What stands out in Boipariguda**

Boipariguda's record in this sample is dominated by one Gram Panchayat — the block has just one GP in the data, and its figures match the block's: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan. Four patterns are worth an official's attention.

**A large plan with unusually low execution.** The block planned Rs 6.15 crore — the 5th highest of 16 blocks, well above the Rs 4.48 crore middle value — but spent Rs 1.41 crore, the 8th highest of 16. That works out to 22.8% of the plan, the 3rd lowest of 16 blocks against a middle value of 36.6%, leaving spending Rs 4.75 crore below plan. The pattern is a wide gap between what was planned and what was executed, not a small plan.

**The gap sits almost entirely in 2023-2024.** That single year accounts for Rs 3.78 crore of the Rs 4.75 crore shortfall — 79.7% of it — while holding 64.7% of the planned cost (Rs 3.98 crore). Within 2023-2024, only Rs 19.75 lakh was spent against the Rs 3.98 crore plan, 5.0% of the plan. Other years look very different: 2020-2021 spent 70.9% of its Rs 45.83 lakh plan, 2022-2023 spent 69.2% of Rs 35.77 lakh, and 2024-2025 spent 67.9% of Rs 42.92 lakh. 2025-2026 sits lower so far, at 19.6% of its Rs 38.40 lakh plan. The 2023-2024 plan is the obvious place to ask what happened: which activities were planned, and why execution did not follow.

**Rural housing drives the gap among focus areas.** Of the Rs 4.75 crore below plan, Rural housing alone accounts for Rs 2.13 crore (44.9%), followed by Drinking water at Rs 1.26 crore (26.5%); the remaining 20 focus areas together account for Rs 1.35 crore. The rural housing figure reflects 6 activities with Rs 2.13 crore planned and nothing spent. Several other focus areas also show nothing spent despite having planned activities and costs: Poverty alleviation programme (35 activities, Rs 5.97 lakh), Agriculture (24 activities, Rs 3.12 lakh), Welfare of the weaker sections (10 activities, Rs 1.45 lakh), Technical training and vocational education (17 activities, Rs 1.04 lakh), Roads (3 activities, Rs 57,000), and Public distribution system (8 activities, Rs 20,005). Fuel and fodder (31 activities), rural electrification (5 activities) and animal husbandry (2 activities) similarly show nothing spent, with no planned cost attached.

**Plan records are incomplete in ways that complicate oversight.** 248 of the 647 activities (38.3%) have no cost attached, and the problem is concentrated in recent years: 69 of the 259 activities in 2023-2024, 132 of the 176 activities in 2024-2025, and 47 of the 95 activities in 2025-2026 have no cost. Separately, 76 activities have no LSDG theme mapped, and their planned cost of Rs 2.43 crore is 39.5% of the total; the same unmapped group also holds the largest share of expected beneficiaries, 1,260 of the 3,866 recorded (32.6%). Finally, only 115 of the 647 activities (17.8%) have an administrative approval on file, with 115 technical approvals recorded as well; approvals on file show the Sarpanch approving 90 and the BDO 25. Note that an activity with no approval on file is not known to be unapproved — the record may simply be missing.

**Works status needs reconciling.** 115 works are marked ongoing, with none marked completed and none abandoned. Among these, 64 works planned in 2022-2023 or earlier are still marked ongoing, and Rs 84.10 lakh of their Rs 94.38 lakh planned cost (89.1%) has already been spent. Works that are largely spent but never closed are worth checking at the next review — whether the status records are simply not being updated.

**On the money side, the cashbook is largely consistent with the plan records.** The cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out, and 75.8% of payments are linked to a planned activity — the 2nd highest of 16 blocks against a middle value of 46.5%. All spending is against Public Works, with nothing under Beneficiary Oriented Programmes; by type of work, Maintenance accounts for the largest share at Rs 75.45 lakh (46.6%), followed by New/Fresh at Rs 56.90 lakh (35.1%).

In short: Boipariguda planned ambitiously, and the shortfall is concentrated in one year's plan (2023-2024) and one focus area (rural housing), alongside missing costs, missing theme mappings, and works that stay "ongoing" even where spending is nearly complete. Those are the records to request and the questions to raise at the next review.

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 1 Gram Panchayat in the data.
- Boipariguda Gram Panchayat: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.41 crore on planned activities, the 8th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.75 crore below plan.
- In 2023-2024: 259 activities (69 with no cost), Rs 3.98 crore planned, Rs 19.75 lakh spent, 5.0% of the plan.
- In 2020-2021: 28 activities, Rs 45.83 lakh planned, Rs 32.47 lakh spent, 70.9% of the plan.
- In 2022-2023: 44 activities, Rs 35.77 lakh planned, Rs 24.75 lakh spent, 69.2% of the plan.
- In 2024-2025: 176 activities (132 with no cost), Rs 42.92 lakh planned, Rs 29.17 lakh spent, 67.9% of the plan.
- In 2025-2026: 95 activities (47 with no cost), Rs 38.40 lakh planned, Rs 7.53 lakh spent, 19.6% of the plan.
- Rural housing: 6 activities and Rs 2.13 crore planned, with nothing spent.
- Poverty allevation programme: 35 activities and Rs 5.97 lakh planned, with nothing spent.
- Agriculture: 24 activities and Rs 3.12 lakh planned, with nothing spent.
- Welfare of the weaker sections: 10 activities and Rs 1.45 lakh planned, with nothing spent.
- Technical training and vocational education: 17 activities and Rs 1.04 lakh planned, with nothing spent.
- Roads: 3 activities and Rs 57,000 planned, with nothing spent.
- Public distribution system: 8 activities and Rs 20,005 planned, with nothing spent.
- Fuel and fodder: 31 activities, with no planned cost and nothing spent.
- Rural electrification: 5 activities, with no planned cost and nothing spent.
- Animal husbandry: 2 activities, with no planned cost and nothing spent.
- 248 of them (38.3%) have no cost attached.
- 76 activities have no LSDG theme mapped; their planned cost is Rs 2.43 crore.
- 115 of the 647 activities (17.8%) have an administrative approval on file, the 7th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 115 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 90, BDO 25.
- 115 works are marked ongoing, the 7th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 64 works planned in 2022-2023 or earlier are still marked ongoing. Rs 84.10 lakh of their Rs 94.38 lakh planned cost has been spent (89.1%).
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

- used 5 of 8 findings, 740 words, 26 sentences, 28.5 words per sentence, 94 figures, 33% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (32 of 62): A1, A3, A4, A5, A6, A7, A2, C, C, C, C, B, B, B, H2, F1, F2, C, C, C, C, C, E1, E2, E5, E3, E4, G1, G3, H3, H4, I2

**Haldikudar Gram Panchayat: what the records show**

Haldikudar is one of the smaller planners and spenders in this 20-Gram-Panchayat sample. It has 582 planned activities, slightly below the sample's middle value of 602.5, with a planned cost of Rs 1.66 crore — the lowest of the 20, against a middle value of Rs 3.10 crore. Sanctions stand at Rs 99.95 lakh, the 3rd lowest (middle value Rs 1.37 crore), and spending at Rs 75.12 lakh, the 2nd lowest (middle value Rs 1.28 crore). Relative to its own plan, however, it is not an outlier: spending is 45.3% of planned cost, the 9th highest of 20, close to the middle value of 42.0%. In absolute terms it is Rs 90.62 lakh below plan.

**Pattern 1: Much of the plan carries no cost and no spending.** Of the 582 activities, 356 (61.2%) have no cost attached. This is largely concentrated in the Poverty Alleviation Programme, which accounts for 241 activities with no planned cost and nothing spent, along with smaller no-cost, no-spend groups such as Agriculture (13 activities), Rural housing (6), and Welfare of the weaker sections (7). The no-cost share has also grown over time: in 2023-2024, 169 of 184 activities had no cost, and in 2025-2026, 131 of 194, compared with 56 of 107 in 2024-2025. Whether these activities are intended to be costed later, or are recorded without costs as a matter of practice, is worth clarifying with the Gram Panchayat.

**Pattern 2: Basic record fields are frequently missing.** 488 of the 582 activities carry no fund component on file and no scheme on file, with the 488 unschemed rows accounting for all 10,455 recorded expected beneficiaries. The missing fund component also accounts for Rs 65.78 lakh of the Rs 90.62 lakh gap below plan. In addition, 53 activities have no LSDG theme mapped, with a planned cost of Rs 14.68 lakh, and only 94 of 582 activities (16.2%) have an administrative approval on file — though an activity without an approval on record is not necessarily unapproved; the record may simply be missing. The same 94 activities have a technical approval on file. These gaps make it harder to reconcile plans, approvals and payments from the records alone.

**Pattern 3: Spending falls short mainly in sanitation and drinking water.** Measured against plan, the largest shortfalls are Sanitation at Rs 28.32 lakh below plan and Drinking water at Rs 25.12 lakh below plan, with the remaining focus areas together accounting for Rs 37.18 lakh. Measured against sanction, the same two lead: Sanitation at Rs 9.19 lakh below sanction and Drinking water at Rs 7.47 lakh below sanction. By focus area totals, Sanitation has 76 activities with Rs 43.77 lakh planned and Rs 15.45 lakh spent, and Drinking water has 42 activities with Rs 38.33 lakh planned and Rs 13.22 lakh spent. Several smaller sectors show nothing spent at all despite planned costs, including Health (24 activities, Rs 2.00 lakh planned), Libraries (2 activities, Rs 3.00 lakh), and Rural electrification (5 activities, Rs 2.00 lakh).

**Pattern 4: Old works stay open, and nothing is marked completed.** 92 works are marked ongoing — close to the sample's middle value of 95.5 — and no works are marked completed. 57 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 40.99 lakh of their Rs 56.42 lakh planned cost spent (72.7%). Nine works are marked abandoned, with Rs 9.50 lakh planned on them; five of these were planned in 2020-2021. Together this suggests work status records deserve review. Photo evidence is also thin: 53 activities have photo evidence (424 uploads), the 3rd fewest of 20 against a middle value of 79.

**Pattern 5: Cashbook and profile figures may need verification.** The cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out; 73.7% of payments are linked to a planned activity, the 5th highest of 20 against a middle value of 42.2%. The Gram Panchayat's own profile — reported by the GP and not checked — shows 2,500 household toilets and 2,300 tap connections against 1,464 households, figures that exceed the household count and would be worth confirming at the next review.

**Suggested points for the next review:** confirm which of the 241 no-cost poverty-alleviation activities are meant to be costed; reconcile the missing fund-component and scheme fields on 488 activities; review the status of the 57 pre-2023-2024 works still ongoing; and ask why nothing is recorded as completed.

What the officer sees instead:

```
Haldikudar Gram Panchayat
- Haldikudar Gram Panchayat has 582 planned activities, the 10th fewest of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 1.66 crore, the lowest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 99.95 lakh has been sanctioned for the activities with an approval on file, the 3rd lowest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 45.3% of the planned cost, the 9th highest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 90.62 lakh below plan.
- 356 of them (61.2%) have no cost attached.
- Poverty allevation programme: 241 activities, with no planned cost and nothing spent.
- Agriculture: 13 activities, with no planned cost and nothing spent.
- Rural housing: 6 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 7 activities, with no planned cost and nothing spent.
- In 2023-2024: 184 activities (169 with no cost), Rs 23.64 lakh planned, Rs 15.25 lakh spent, 64.5% of the plan.
- In 2025-2026: 194 activities (131 with no cost), Rs 24.56 lakh planned, Rs 11.34 lakh spent, 46.2% of the plan.
- In 2024-2025: 107 activities (56 with no cost), Rs 24.56 lakh planned, Rs 7.54 lakh spent, 30.7% of the plan.
- 53 activities have no LSDG theme mapped; their planned cost is Rs 14.68 lakh.
- 94 of the 582 activities (16.2%) have an administrative approval on file, the 8th fewest of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 94 activities have a technical approval on file.
- Sanitation: 76 activities, Rs 43.77 lakh planned, Rs 15.45 lakh spent.
- Drinking water: 42 activities, Rs 38.33 lakh planned, Rs 13.22 lakh spent.
- Health: 24 activities and Rs 2.00 lakh planned, with nothing spent.
- Libraries: 2 activities and Rs 3.00 lakh planned, with nothing spent.
- Rural electrification: 5 activities and Rs 2.00 lakh planned, with nothing spent.
- 92 works are marked ongoing, the 8th fewest of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 57 works planned in 2022-2023 or earlier are still marked ongoing. Rs 40.99 lakh of their Rs 56.42 lakh planned cost has been spent (72.7%).
- 9 works are marked abandoned, with Rs 9.50 lakh planned on them. 5 of them were planned in 2020-2021.
- 53 activities have photo evidence (424 uploads), the 3rd fewest of 20 Gram Panchayats. The middle value is 79.
- Its cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out.
- 73.7% of the payments are linked to a planned activity, the 5th highest of 20 Gram Panchayats. The middle value is 42.2%.
- Its profile reports 2,500 household toilets for 1,464 households.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 2,300 tap connections for 1,464 households.
   (Reported by the Gram Panchayat itself and not checked.)
- Its profile reports 1,464 households.
   (Reported by the Gram Panchayat itself and not checked.)

- Within Gram Panchayat Haldikudar, untied grant planned totals Rs 1.04 crore across 23 focus area values. It is spread across them without one standing out: the largest is Roads at 23.4% (Rs 24.42 lakh), then Sanitation at 17.4% (Rs 18.17 lakh). The remaining 21 together account for Rs 61.63 lakh. For size: Roads holds 1.9% of the 582 activities behind these totals, against 23.4% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, expected beneficiaries totals 10,455 people across 3 scheme values. It is concentrated: (not recorded) accounts for 100.0% of it (10,455 people). The remaining 2 together account for 0 people. 488 rows carry no scheme on file; they are counted here as (not recorded) and account for 10,455 people.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, spending measured against plan totals Rs 90.62 lakh below plan across 23 focus area values. It is spread across them without one standing out: the largest is Sanitation at 31.2% (Rs 28.32 lakh below plan), then Drinking water at 27.7% (Rs 25.12 lakh below plan). The remaining 21 together account for Rs 37.18 lakh below plan. For size: Sanitation holds 13.1% of the 582 activities behind these totals, against 31.2% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sanitation is 35.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, sanctioned amount totals Rs 99.95 lakh across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 38.9% (Rs 38.88 lakh), then Theme 5 - Clean and Green Village  at 24.7% (Rs 24.64 lakh). The remaining 5 together account for Rs 36.42 lakh. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 18.6% of the 582 activities behind these totals, against 38.9% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, spending measured against plan totals Rs 90.62 lakh below plan across 4 fund component values. It is concentrated: (not recorded) accounts for 72.6% of it (Rs 65.78 lakh below plan). The remaining 3 together account for Rs 24.83 lakh below plan. 488 rows carry no fund component on file; they are counted here as (not recorded) and account for Rs 65.78 lakh below plan.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, activities planned totals 582 activities across 4 fund component values. It is concentrated: (not recorded) accounts for 83.8% of it (488 activities). The remaining 3 together account for 94 activities. 488 rows carry no fund component on file; they are counted here as (not recorded) and account for 488 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, spending measured against plan totals Rs 90.62 lakh below plan across 21 asset category values. It is spread across them without one standing out: the largest is Water Sources & Structures at 24.1% (Rs 21.81 lakh below plan), then Uncategorised at 12.4% (Rs 11.23 lakh below plan). The remaining 19 together account for Rs 57.58 lakh below plan. For size: Water Sources & Structures holds 3.1% of the 582 activities behind these totals, against 24.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Water Sources & Structures is 23.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, spending measured against sanction totals Rs 24.83 lakh below sanction across 23 focus area values. It is spread across them without one standing out: the largest is Sanitation at 37.0% (Rs 9.19 lakh below sanction), then Drinking water at 30.1% (Rs 7.47 lakh below sanction). The remaining 21 together account for Rs 8.17 lakh below sanction. For size: Sanitation holds 13.1% of the 582 activities behind these totals, against 37.0% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sanitation is 62.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### GEO-18 - Is Laxmipur behind on anything?

- used 5 of 6 findings, 494 words, 17 sentences, 29.1 words per sentence, 57 figures, 42% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (23 of 62): A1, A5, A6, A7, B, B, B, B, B, B, A2, C, C, C, C, C, C, C, C, F1, E5, E2, A4

**Is Laxmipur behind? Broadly, no — it is a mid-to-upper block on volume and spending, but with a widening plan-versus-spend gap in recent years and weak approval records that are worth checking.**

Laxmipur is not behind on scale. It has 808 planned activities, the 7th most of 16 blocks, and it spent Rs 1.75 crore on planned activities, the 6th highest — 52.1% of its planned cost, the 3rd highest share among blocks. However, spending remains Rs 1.61 crore below plan.

**The recent years drive the shortfall.** From 2020-2021 through 2022-2023 the block spent 78.8%, 80.8% and 76.9% of its plan respectively. Since then the picture has changed: 2023-2024 saw 33.4% of the plan spent and 2025-2026 just 24.0%. These two years together carry most of the below-plan amount — Rs 65.79 lakh in 2025-2026 and Rs 61.40 lakh in 2023-2024, against Rs 33.74 lakh across the remaining four years. Note that these recent years also carry most of the costless activities: 104 in 2023-2024, 193 in 2024-2025 and 150 in 2025-2026, and 447 of the block's 808 activities have no cost attached overall. The low spend-to-plan ratios may partly reflect plans recorded without costs rather than work not done, and this deserves a look at the next review.

**Within the shortfall, no single sector stands out.** The Rs 1.61 crore below plan is spread across focus areas: drinking water Rs 48.04 lakh and sanitation Rs 44.29 lakh, with the remaining 23 areas together at Rs 68.60 lakh; by theme, Water Sufficient Village Rs 51.55 lakh and Self-sufficient Infrastructure Rs 46.21 lakh, with the rest at Rs 63.17 lakh. A handful of small focus areas have spent nothing at all against their plans, including water conservation (Rs 3.51 lakh planned), technical training and vocational education (Rs 2,000 planned), animal husbandry (Rs 1,869 planned) and agriculture (Rs 1,000 planned), and several sectors have activities with no planned cost and nothing spent.

**Where the block does fall behind is on records and closures.** Only 166 of the 808 activities (20.5%) have an administrative approval on file, though a missing record is not proof of missing approval. Six hundred and forty-two rows carry no sanctioning authority on file, and they account for Rs 1.45 crore of the below-plan amount, with Sarpanch-sanctioned activities accounting for the remaining Rs 15.98 lakh. Meanwhile, 90 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 96.18 lakh of their Rs 1.06 crore planned cost already spent (91.0%), and no works in the block are marked completed at all. These are older, near-fully-spent works sitting in "ongoing" — a closure-status reconciliation is the most useful follow-up.

For context, against sanctions rather than plans the gap is small: Rs 15.98 lakh below sanction overall, of which drinking water alone is Rs 9.93 lakh, against Rs 1.88 crore sanctioned. In short: question the 2023-2024 and 2025-2026 plan records, reconcile missing approval and sanctioning-authority entries, and press for closure of the long-running works.

What the officer sees instead:

```
This answer is about Laxmipur block. For the Gram Panchayat, ask about "Laxmipur GP".

Laxmipur block
- Laxmipur block has 808 planned activities, the 7th most of 16 blocks. The middle value for these 16 is 712.
- It spent Rs 1.75 crore on planned activities, the 6th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 52.1% of the planned cost, the 3rd highest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 1.61 crore below plan.
- In 2020-2021: 37 activities, Rs 44.24 lakh planned, Rs 34.85 lakh spent, 78.8% of the plan.
- In 2021-2022: 36 activities, Rs 41.95 lakh planned, Rs 33.91 lakh spent, 80.8% of the plan.
- In 2022-2023: 38 activities, Rs 35.67 lakh planned, Rs 27.42 lakh spent, 76.9% of the plan.
- In 2023-2024: 195 activities (104 with no cost), Rs 92.14 lakh planned, Rs 30.75 lakh spent, 33.4% of the plan.
- In 2025-2026: 238 activities (150 with no cost), Rs 86.55 lakh planned, Rs 20.75 lakh spent, 24.0% of the plan.
- In 2024-2025: 264 activities (193 with no cost), Rs 35.58 lakh planned, Rs 27.52 lakh spent, 77.4% of the plan.
- 447 of them (55.3%) have no cost attached.
- Water Conservation: 9 activities and Rs 3.51 lakh planned, with nothing spent.
- Technical training and vocational education: 33 activities and Rs 2,000 planned, with nothing spent.
- Animal husbandry: 9 activities and Rs 1,869 planned, with nothing spent.
- Agriculture: 24 activities and Rs 1,000 planned, with nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 7 activities, with no planned cost and nothing spent.
- Public distribution system: 15 activities, with no planned cost and nothing spent.
- Rural housing: 18 activities, with no planned cost and nothing spent.
- 166 of the 808 activities (20.5%) have an administrative approval on file, the 5th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 90 works planned in 2022-2023 or earlier are still marked ongoing. Rs 96.18 lakh of their Rs 1.06 crore planned cost has been spent (91.0%).
- No works are marked completed.
- Rs 1.88 crore has been sanctioned for the activities with an approval on file, the 6th highest of 16 blocks. The middle value is Rs 1.51 crore.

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

- used 7 of 8 findings, 775 words, 26 sentences, 29.8 words per sentence, 112 figures, 62% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (33 of 61): A1, A3, A5, A2, F1, F2, E2, E1, E5, E3, E4, A6, A7, B, B, B, B, B, B, C, C, C, C, C, C, C, D, A4, DS, DS, DS, G1, G3

Mendarajpur Gram Panchayat plans and spends close to the sample's middle, but the details behind its totals suggest several points worth a follow-up conversation.

**Scale is unremarkable, but records are thin.** With 623 planned activities, Mendarajpur ranks 10th of the 20 Gram Panchayats, just above the middle value of 602.5. Its planned cost of Rs 3.19 crore is similarly mid-table, as is its spending of Rs 1.32 crore against a middle value of Rs 1.28 crore. What stands out is record completeness: 421 of its activities (67.6%) have no cost attached, and 484 rows carry no sanctioning authority on file. Only 139 of the 623 activities (22.3%) have an administrative approval on file — though the sample median is 96, so this is above the norm, and a missing record does not mean a missing approval. The same 139 activities carry a technical approval.

**Work is not closing out.** No works are marked completed, while 131 are marked ongoing — the 5th highest count in the sample against a middle value of 95.5. Within those ongoing works, 66 were planned in 2022-2023 or earlier, and Rs 88.40 lakh of their Rs 1.07 crore planned cost has already been spent (83.0%). Eight works are marked abandoned, with Rs 5.34 lakh planned on them; 7 of these were planned in 2020-2021. On the evidence side, the GP is active: 107 activities have photo evidence with 248 uploads, the 4th most in the sample against a middle value of 79.

**The gap between plan and spend is recent.** Overall, spending is 41.2% of planned cost, just below the middle value of 42.0%, leaving Rs 1.88 crore below plan. Year by year, execution was strong through 2020-2023 — 66.3% of plan in 2020-2021 (Rs 49.50 lakh spent of Rs 74.64 lakh planned), 87.3% in 2021-2022, and 78.7% in 2022-2023 — but dropped sharply from 2023-2024 onward: 17.1% of plan in 2023-2024, 49.2% in 2024-2025, and 15.0% in 2025-2026 (Rs 13.11 lakh spent of Rs 87.68 lakh planned). These recent years also carry the largest shares of the plan-spend gap: 2025-2026 accounts for 39.7% of it (Rs 74.56 lakh) and 2023-2024 for 33.1% (Rs 62.24 lakh), though 2025-2026 holds only 18.5% of the 623 activities behind these totals. By output type, Code 101 alone accounts for 84.0% of the Rs 1.88 crore gap (Rs 1.58 crore), while holding 23.9% of the 623 activities. Where a sanctioning authority is not recorded, that segment accounts for 78.5% of the gap (Rs 1.47 crore).

**A few focus areas account for most of the shortfall.** The largest single plan-versus-spend gap is Water Conservation: Rs 40.75 lakh planned with nothing spent, which is 21.7% of the total gap despite only 1.3% of the activities. Women and child development follows at 16.4% of the gap (Rs 30.86 lakh), with Rs 36.86 lakh planned against Rs 6.01 lakh spent across 117 activities. Agriculture (Rs 10.00 lakh planned) and land improvement (Rs 10.00 lakh planned) also show nothing spent, and poverty alleviation shows Rs 9.29 lakh planned against Rs 24,756 spent. By contrast, social welfare has executed well — Rs 28.15 lakh spent of Rs 36.59 lakh planned — and rural electrification spent its full Rs 5.46 lakh plan. Measured against sanction rather than plan, the shortfall is much smaller (Rs 40.44 lakh), led by sanitation at Rs 9.04 lakh below sanction and drinking water at Rs 8.88 lakh below sanction.

**Grant structure and cashbook.** Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%). The tied grant is concentrated on drinking water (Rs 30.27 lakh) and sanitation (Rs 28.87 lakh), leaving only Rs 75,000 across the other 20 focus areas. Sanctions total Rs 1.72 crore — the 7th highest of 20 — led by the XV Finance Commission with Rs 94.28 lakh, the 5th State Finance Commission with Rs 38.64 lakh, and Code 1518 with Rs 34.53 lakh. The cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out, but only 38.3% of payments are linked to a planned activity, the 10th lowest in the sample against a middle value of 42.2%. Payments that are linked to a plan total Rs 1.23 crore, spread across years without one standing out: 2025-2026 at Rs 34.33 lakh and 2021-2022 at Rs 31.00 lakh lead.

In short, the pattern to probe at the next review is not overall size but closure and reconciliation: a large number of ongoing works with heavy past spending, a recent drop in execution against plan concentrated in a handful of focus areas, and a large share of records missing sanctioning authority or activity linkage.

What the officer sees instead:

```
Mendarajpur Gram Panchayat
- Mendarajpur Gram Panchayat has 623 planned activities, the 10th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 3.19 crore, the 10th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.32 crore on planned activities, the 10th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- 421 of them (67.6%) have no cost attached.
- 139 of the 623 activities (22.3%) have an administrative approval on file, the 4th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 139 activities have a technical approval on file.
- No works are marked completed.
- 131 works are marked ongoing, the 5th most of 20 Gram Panchayats. The middle value is 95.5.
- 66 works planned in 2022-2023 or earlier are still marked ongoing. Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%).
- 8 works are marked abandoned, with Rs 5.34 lakh planned on them. 7 of them were planned in 2020-2021.
- 107 activities have photo evidence (248 uploads), the 4th most of 20 Gram Panchayats. The middle value is 79.
- Spending is 41.2% of the planned cost, the 9th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 1.88 crore below plan.
- In 2020-2021: 52 activities, Rs 74.64 lakh planned, Rs 49.50 lakh spent, 66.3% of the plan.
- In 2021-2022: 12 activities, Rs 21.14 lakh planned, Rs 18.45 lakh spent, 87.3% of the plan.
- In 2022-2023: 20 activities, Rs 25.98 lakh planned, Rs 20.44 lakh spent, 78.7% of the plan.
- In 2023-2024: 212 activities (178 with no cost), Rs 75.08 lakh planned, Rs 12.84 lakh spent, 17.1% of the plan.
- In 2024-2025: 212 activities (168 with no cost), Rs 34.88 lakh planned, Rs 17.15 lakh spent, 49.2% of the plan.
- In 2025-2026: 115 activities (75 with no cost), Rs 87.68 lakh planned, Rs 13.11 lakh spent, 15.0% of the plan.
- Water Conservation: 8 activities and Rs 40.75 lakh planned, with nothing spent.
- Women and child development: 117 activities, Rs 36.86 lakh planned, Rs 6.01 lakh spent.
- Agriculture: 23 activities and Rs 10.00 lakh planned, with nothing spent.
- Land improvement: 7 activities and Rs 10.00 lakh planned, with nothing spent.
- Poverty allevation programme: 57 activities, Rs 9.29 lakh planned, Rs 24,756 spent.
- Social welfare: 46 activities, Rs 36.59 lakh planned, Rs 28.15 lakh spent.
- Rural electrification: 15 activities, Rs 5.46 lakh planned, Rs 5.46 lakh spent.
- Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%).
- Rs 1.72 crore has been sanctioned for the activities with an approval on file, the 7th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- XV Finance Commission: 94 approvals, Rs 94.28 lakh sanctioned.
- 5TH STATE FINANCE COMMISSION: 22 approvals, Rs 38.64 lakh sanctioned.
- Code 1518: 22 approvals, Rs 34.53 lakh sanctioned.
- Its cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out.
- 38.3% of the payments are linked to a planned activity, the 10th lowest of 20 Gram Panchayats. The middle value is 42.2%.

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

- used 5 of 8 findings, 595 words, 21 sentences, 28.3 words per sentence, 80 figures, 60% of the handed figures, 2 tries
- place facts used (26 of 61): A1, A2, F1, F2, B, B, H1, H2, A3, A4, A5, A6, A7, G1, G3, B, E1, E2, E3, E5, CT, C, C, C, E4, D

Sharagada is the largest planner in the sample and the biggest spender, but its records raise several points worth checking at the next review.

**Scale with thin documentation.** Sharagada has 920 planned activities — the most of the 20 Gram Panchayats, against a middle value of 602.5 — yet 722 of them (78.5%) carry no cost attached. Only 93 activities (10.1%) have an administrative approval on file, the 7th fewest in the sample (middle value 96), and 93 have a technical approval; the records may simply be missing rather than approvals absent. This documentation pattern concentrates in recent years: of 433 activities planned in 2023-2024, 387 have no cost, and of 276 in 2024-2025, 246 have no cost. In addition, 5 activities have an approval cost recorded with no approval record, and 34 activities have no LSDG theme mapped.

**High spending, weak link to plan.** Planned cost is Rs 6.51 crore (4th highest), sanction Rs 2.74 crore (the highest), and spending Rs 1.88 crore (the highest), but spending is only 28.9% of plan — the 7th lowest, against a middle value of 42.0% — leaving Rs 4.63 crore below plan. The cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out, yet only 29.7% of payments are linked to a planned activity — the 6th lowest (middle value 42.2%) — suggesting a reconciliation exercise between the cashbook, plan and payment records would be worthwhile. The plan-vs-spend gap is driven largely by 2020-2021, which accounts for 54.9% of the shortfall (Rs 2.54 crore below plan) on only 3.2% of activities. Theme 6 (Self-sufficient Infrastructure) alone accounts for 72.6% of the shortfall, Rs 3.36 crore below plan, spending 19.6% of its plan.

**Works status needs verification.** No works are marked completed, 85 are ongoing (5th fewest; middle 95.5), and 19 are marked abandoned with Rs 1.19 crore planned on them, 6 of those abandoned works planned in 2025-2026. Of the ongoing works planned in 2022-2023 or earlier, 36 remain open even though Rs 87.38 lakh of their Rs 91.43 lakh planned cost (95.6%) has been spent. Consistent with this, 72.7% of general-component spending (Rs 2.07 crore) sits on works marked "work ongoing".

**Plan composition worth questioning.** The untied grant of Rs 5.00 crore is heavily concentrated: Maintenance accounts for 85.0% (Rs 4.25 crore) against 12.9% of activities. Scheme is unrecorded for 827 rows, counted as "not recorded" at Rs 3.77 crore (57.9% of planned cost), with XV Finance Commission at Rs 2.15 crore (33.0%). Theme 8 (Good Governance) lists 461 activities with only Rs 2.12 lakh planned and nothing spent; the poverty alleviation programme similarly lists 460 activities, Rs 2.02 lakh planned, nothing spent. Education (Rs 15.02 lakh) and agriculture (Rs 3.00 lakh) also show nothing spent. These look like bulk entries of small or costless activities inflating the count rather than substantive works — worth verifying with the GP.

**Positives.** Photo evidence is near the middle (80 activities, 195 uploads; median 79), and approvals that exist are almost all from the Gram Panchayat body (84) rather than the Sarpanch alone (9). Recent fiscal years also show better plan execution: 76.5% of plan in 2023-2024 and 72.4% in 2024-2025, against 12.3% in 2020-2021.

In short: Sharagada plans and spends the most in the sample, but the records show large numbers of costless activities, low plan-linked payments, a heavy maintenance bias in untied funds, and works stuck "ongoing" despite near-total spending. The most useful next steps would be a records reconciliation for approvals and scheme tagging, and a field check on the long-ongoing and abandoned works.

### GEO-22 - What has been found in Attabira block?

- used 8 of 8 findings, 590 words, 19 sentences, 31.1 words per sentence, 69 figures, 57% of the handed figures, 2 tries
- place facts used (14 of 63): A2, A1, F1, F2, A7, E2, E3, E5, A3, A5, A6, E4, I4, J

**What has been found in Attabira block**

Attabira's records raise two main concerns: a large documentation gap around approvals and sanctioning authorities, and a cluster of abandoned and stalled works that may merit physical verification.

**Documentation gaps are the dominant pattern.** Of Attabira's planned activities, 563 (72.5%) have no cost attached, out of 777 planned activities in total. Only 89 of the 777 activities (11.5%) have an administrative approval on file, the 4th fewest among 16 blocks, where the middle value is 104 — though an activity with no approval on file is not known to be unapproved; the record may simply be missing. The same count of 89 appears for technical approvals on file. Similarly, 688 of the 777 activities carry no scheme on file, and 688 rows also carry no sanctioning authority on file. Within the Rs 1.27 crore that Attabira is below plan overall, the portion where no sanctioning authority is recorded accounts for Rs 1.17 crore below plan, with BDO accounting for the remaining Rs 10.48 lakh below plan. Taken together, these gaps suggest that attention at the next review should focus on reconciling Attabira's approval, scheme and sanctioning-authority records rather than assuming the work itself is unapproved.

**Abandoned and long-stalled works are a second pattern.** No works in Attabira are marked completed, while 29 works are marked abandoned with Rs 40.19 lakh planned on them, 16 of which were planned in 2022-2023. Within the block, abandoned activities are concentrated in that year: 2022-2023 accounts for 55.2% of them (16 activities). In addition, 52 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 63.37 lakh of their Rs 70.00 lakh planned cost already spent (90.5%). Some of the abandoned planned money stands out across the sample: within Markets and fairs, Attabira accounts for Rs 10.30 lakh of the Rs 11.30 lakh of planned money on abandoned works across 7 blocks. Attabira also accounts for the sole abandoned activity in Agriculture across the 16 blocks in the sample.

**Plan and spending context.** Attabira's planned cost is Rs 2.46 crore, the 4th lowest of 16 blocks against a middle value of Rs 4.48 crore, and it spent Rs 1.19 crore, the 5th lowest against a middle value of Rs 1.40 crore. Spending is 48.3% of planned cost, the 5th highest of 16 blocks where the middle value is 36.6%. The shortfall against plan is spread across years and focus areas rather than concentrated in one: the largest year is 2023-2024 at 37.1% (Rs 47.21 lakh below plan), then 2022-2023 at 20.8% (Rs 26.51 lakh below plan); by focus area, the largest is Drinking water at 28.2% (Rs 35.94 lakh below plan), then Sanitation at 18.7% (Rs 23.84 lakh below plan). Spending linked to planned activities totals Rs 1.06 crore over six fiscal years, again without one year standing out — the largest is 2023-2024 at 24.9% (Rs 26.50 lakh). Photo evidence is comparatively thin: 76 activities have photo evidence (166 uploads), the 6th fewest of 16 blocks against a middle value of 83.

**Suggested areas to check at the next review:** reconcile the missing scheme, sanctioning-authority and approval records; verify the status of the 29 abandoned works and the 52 older works still marked ongoing, particularly those planned in 2022-2023; and confirm why no works are marked completed despite substantial spending. Note that all figures describe the 20-Gram-Panchayat sample, and Attabira block has 1 Gram Panchayat in the data — Hirlipali Gram Panchayat, which accounts for all 777 activities and the Rs 2.46 crore planned.

### GEO-24 - Is Lahunipara block an exception to anything?

- used 7 of 7 findings, 357 words, 15 sentences, 23.8 words per sentence, 25 figures, 50% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (4 of 59): J, A3, A2, A6

**Is Lahunipara block an exception? Yes — it stands out on several common patterns.**

Lahunipara is a consistent outlier in how its untied grant is planned and spent relative to other blocks. In most blocks, Code 101 and Code 105 lead in untied grant planned among output type values, but Lahunipara shows a different pattern. The same is true for planned cost: Code 101 and Code 105 lead in most blocks, while Lahunipara breaks the pattern. Similarly, Maintenance and New/Fresh lead in untied grant planned and in planned cost across most blocks, and Lahunipara is an exception on both counts. Khallikote and Balisankara also deviate from this pattern, so Lahunipara is one of three blocks doing so.

The block is also unusual in its spending patterns. In most blocks, Code 101 and Code 105 are lowest in spending measured against plan among output type values; in Lahunipara, it is Code 101 and Code 104 instead. For type of work, Maintenance and New/Fresh are lowest in spending against plan in most blocks, but Lahunipara shows a different pattern. On spending under the general component, most blocks are led by Code 101 and Code 105, while Lahunipara (and Kalimela) deviate.

**Context worth noting.** Lahunipara's data covers a single Gram Panchayat, Haldikudar, with 582 activities, Rs 1.66 crore planned, and Rs 75.12 lakh spent, or 45.3% of the plan. Its planned cost is the lowest of 16 blocks, against a middle value of Rs 4.48 crore, and 61.2% of its planned activities — 356 of 582 — carry no cost.

**Suggested attention.** The block's spending-to-plan ratio (45.3%) is actually the 7th highest of 16 blocks, above the middle value of 36.6%, so its deviation from peer patterns lies in *what* it plans and spends on — the composition of output types and work types — rather than in how much of its plan it executes. A review of how output type and type of work are recorded for Lahunipara's activities, and whether its coding practice differs from peer blocks, would be a reasonable next step.

These figures describe the 20-Gram-Panchayat sample and the 16 blocks within it, not the state.

What the officer sees instead:

```
Lahunipara block
- Haldikudar Gram Panchayat: 582 activities, Rs 1.66 crore planned, Rs 75.12 lakh spent, 45.3% of the plan.
- Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. The middle value is Rs 4.48 crore.
- 356 of them (61.2%) have no cost attached.
- Spending is 45.3% of the planned cost, the 7th highest of 16 blocks. The middle value is 36.6%.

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

- used 2 of 8 findings, 718 words, 22 sentences, 32.6 words per sentence, 111 figures, 37% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (41 of 60): I4, J, A1, A3, A4, A5, A6, A7, A2, B, B, B, B, B, B, C, CT, CT, C, C, CT, C, CT, C, C, C, F1, F2, D, DS, DS, DS, G1, G3, H1, H2, E4, E1, E2, E3, E5

Sheragada is a single-GP picture in this sample: all block-level figures come from Sharagada Gram Panchayat, which accounts for 920 activities, Rs 6.51 crore planned and Rs 1.88 crore spent — 28.9% of plan. On sheer volume the block sits above the middle of Ganjam's 16 blocks: 4th most activities (920 against a middle value of 712), 4th highest planned cost (Rs 6.51 crore against Rs 4.48 crore), 4th highest sanctioned amount (Rs 2.74 crore against Rs 1.51 crore) and 4th highest spending (Rs 1.88 crore against Rs 1.40 crore). But spending is only 28.9% of the planned cost — the 7th lowest among the 16 blocks, against a middle value of 36.6% — leaving the block Rs 4.63 crore below plan. A significant part of the plan is not costed at all: 722 of the 920 activities (78.5%) carry no cost.

**A planning profile that has shifted from few big works to many small ones.** In 2020-2021 the block planned 29 activities worth Rs 2.90 crore but spent only 12.3% of that (Rs 35.79 lakh). Since 2023-2024 the pattern is the reverse: a large number of activities with very small costs attached. In 2023-2024 there were 433 activities (387 without a cost) with Rs 58.06 lakh planned and Rs 44.41 lakh spent, 76.5%; in 2024-2025, 276 activities (246 without a cost) with Rs 48.26 lakh planned and Rs 34.94 lakh spent, 72.4%. The recent years show high execution against their stated small plans, while the earlier large-cost plans went largely unspent — the source of the low overall spending ratio. The current year, 2025-2026, has 123 activities (89 without a cost), Rs 76.25 lakh planned and Rs 21.42 lakh spent, 28.1%.

**This pattern is mirrored in the activity mix.** The dominant activity group by count is poverty alleviation — 460 activities — but with only Rs 2.02 lakh planned and nothing spent; mapped to themes, the same picture appears as Theme 8 – Village with Good Governance: 461 activities with Rs 2.12 lakh planned and nothing spent. Theme 6 – Self-sufficient Infrastructure holds 243 activities with Rs 4.18 crore planned but only Rs 82.17 lakh spent, and within sectors, maintenance of community system accounts for 89 activities with Rs 3.02 crore planned and only Rs 27.89 lakh spent. By contrast, the smaller-count sectors are being executed: sanitation shows Rs 99.16 lakh planned and Rs 55.79 lakh spent, drinking water Rs 87.11 lakh planned and Rs 39.12 lakh spent, and land improvement Rs 12.50 lakh planned with Rs 11.06 lakh spent. Two sectors show no spending despite a stated cost: education (15 activities, Rs 15.02 lakh planned) and agriculture (22 activities, Rs 3.00 lakh planned).

**Records and linkage gaps deserve a reconciliation review.** Only 93 of the 920 activities (10.1%) have an administrative approval on file — the 5th fewest of 16 blocks, against a middle value of 104 — and the same 93 carry a technical approval. 827 rows carry no sanctioning authority on file; where it is recorded, the Gram Panchayat approved 84 works and the Sarpanch 9. Sanctions on file total Rs 2.15 crore under the XV Finance Commission (71 approvals) and Rs 54.94 lakh under the 5th State Finance Commission (21 approvals), with only one own-funds approval of Rs 4.34 lakh. The cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out, yet only 29.7% of payments are linked to a planned activity — the 5th lowest of 16 blocks, against a middle value of 46.5%. Five activities have an approval cost recorded with no approval record, and 34 activities have no LSDG theme mapped (Rs 1.10 lakh planned). Photo evidence is thin: 80 activities with 195 uploads, the 8th fewest of 16 blocks against a middle value of 83.

**Work status needs attention at the next review.** No works are marked completed, while 85 are marked ongoing (the 4th fewest of 16 blocks). Nineteen works are marked abandoned, with Rs 1.19 crore planned on them, and 6 of these were planned in 2025-2026. Separately, 36 works planned in 2022-2023 or earlier are still marked ongoing, and Rs 87.38 lakh of their Rs 91.43 lakh planned cost — 95.6% — has already been spent: works that are nearly fully paid for but not recorded as complete are worth verifying on the ground.

What the officer sees instead:

```
Sheragada block
- Sheragada block has 1 Gram Panchayat in the data.
- Sharagada Gram Panchayat: 920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent, 28.9% of the plan.
- Sheragada block has 920 planned activities, the 4th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 6.51 crore, the 4th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.74 crore has been sanctioned for the activities with an approval on file, the 4th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.88 crore on planned activities, the 4th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 28.9% of the planned cost, the 7th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.63 crore below plan.
- 722 of them (78.5%) have no cost attached.
- In 2020-2021: 29 activities, Rs 2.90 crore planned, Rs 35.79 lakh spent, 12.3% of the plan.
- In 2023-2024: 433 activities (387 with no cost), Rs 58.06 lakh planned, Rs 44.41 lakh spent, 76.5% of the plan.
- In 2024-2025: 276 activities (246 with no cost), Rs 48.26 lakh planned, Rs 34.94 lakh spent, 72.4% of the plan.
- In 2021-2022: 30 activities, Rs 97.02 lakh planned, Rs 22.23 lakh spent, 22.9% of the plan.
- In 2022-2023: 29 activities, Rs 81.31 lakh planned, Rs 29.36 lakh spent, 36.1% of the plan.
- In 2025-2026: 123 activities (89 with no cost), Rs 76.25 lakh planned, Rs 21.42 lakh spent, 28.1% of the plan.
- Poverty allevation programme: 460 activities and Rs 2.02 lakh planned, with nothing spent.
- Theme 8 - Village with Good Governance: 461 activities and Rs 2.12 lakh planned, with nothing spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 243 activities, Rs 4.18 crore planned, Rs 82.17 lakh spent.
- Maintenance of community system: 89 activities, Rs 3.02 crore planned, Rs 27.89 lakh spent.
- Sanitation: 54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent.
- Theme 5 - Clean and Green Village: 54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent.
- Drinking water: 52 activities, Rs 87.11 lakh planned, Rs 39.12 lakh spent.
- Theme 4 - Water Sufficient Village: 58 activities, Rs 87.12 lakh planned, Rs 39.12 lakh spent.
- Land improvement: 12 activities, Rs 12.50 lakh planned, Rs 11.06 lakh spent.
- Education: 15 activities and Rs 15.02 lakh planned, with nothing spent.
- Agriculture: 22 activities and Rs 3.00 lakh planned, with nothing spent.
- 93 of the 920 activities (10.1%) have an administrative approval on file, the 5th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 93 activities have a technical approval on file.
- Approvals on file, by who approved: Gram Panchayat 84, Sarpanch 9.
- XV Finance Commission: 71 approvals, Rs 2.15 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 21 approvals, Rs 54.94 lakh sanctioned.
- Own Funds: 1 approval, Rs 4.34 lakh sanctioned.
- Its cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.
- 29.7% of the payments are linked to a planned activity, the 5th lowest of 16 blocks. The middle value is 46.5%.
- 5 activities have an approval cost recorded with no approval record.
- 34 activities have no LSDG theme mapped; their planned cost is Rs 1.10 lakh.
- 80 activities have photo evidence (195 uploads), the 8th fewest of 16 blocks. The middle value is 83.
- 85 works are marked ongoing, the 4th fewest of 16 blocks. The middle value is 104.
- No works are marked completed.
- 19 works are marked abandoned, with Rs 1.19 crore planned on them. 6 of them were planned in 2025-2026.
- 36 works planned in 2022-2023 or earlier are still marked ongoing. Rs 87.38 lakh of their Rs 91.43 lakh planned cost has been spent (95.6%).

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

- used 8 of 8 findings, 897 words, 33 sentences, 27.2 words per sentence, 98 figures, 46% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (31 of 63): I4, J, A1, A3, A4, A5, A6, A7, C, C, C, C, C, A2, B, B, B, G3, G1, F1, H1, E1, E2, E5, E3, E4, F2, DS, DS, D, H2

**Khordha district: overall picture**

Khordha's records come from a single block and 3 Gram Panchayats, so the district's position in the sample rests on a narrow base. Bhubaneswar block accounts for all of it: 1,316 activities, Rs 5.95 crore planned and Rs 3.33 crore spent.

On plan size and delivery, Khordha sits at or above the middle of the nine districts in this sample. It has the 4th most planned activities, 1,316 against a middle value of 1,129, and its planned cost of Rs 5.95 crore is the 5th highest, equal to the middle value. Sanctions of Rs 4.06 crore are the 3rd highest against a middle value of Rs 2.33 crore, and spending of Rs 3.33 crore is also the 3rd highest against a middle value of Rs 2.17 crore. Most notably, spending is 55.9% of the planned cost, the highest of the nine districts, against a middle value of 35.9%; the district is Rs 2.63 crore below plan overall.

That shortfall is spread rather than concentrated. Across the three Gram Panchayats it divides without any one standing out: Andhrua accounts for Rs 1.02 crore below plan, Itipur Rs 90.99 lakh, and Barimunda Rs 69.45 lakh. The same is true of spending itself — Andhrua Rs 1.49 crore, Barimunda Rs 1.08 crore, Itipur Rs 76.58 lakh — and of planned cost and sanctioned amounts. The activities behind these totals are also spread evenly across the Gram Panchayats, with Andhrua, the largest, holding 37.5% of activities against an even share of 33.3%. So the gap between plan and spending is a district-wide pattern, not a problem localised in one Gram Panchayat.

Year-wise, the shortfall is likewise spread across the six fiscal years, with 2023-2024 (Rs 61.33 lakh below plan) and 2025-2026 (Rs 58.33 lakh below plan) the largest slices. Linked spending is concentrated in the two most recent years: 2025-2026 at Rs 1.01 crore and 2024-2025 at Rs 87.79 lakh, with the remaining four years together Rs 1.38 crore.

By focus area, Sanitation shows the largest gap at Rs 70.08 lakh below plan, followed by Drinking water at Rs 35.86 lakh below plan. Sanitation also carries a large share of the activity itself — 327 activities with Rs 1.27 crore planned and Rs 56.77 lakh spent — and Drinking water shows 100 activities with Rs 1.12 crore planned and Rs 76.04 lakh spent. Several smaller focus areas have recorded no spending at all against their plans, including Water Conservation (13 activities, Rs 11.46 lakh planned), Poverty alleviation (53 activities, Rs 9.00 lakh), and Health, where 165 activities with Rs 14.92 lakh planned have seen only Rs 3.01 lakh spent.

**Records worth reconciling.** Two aspects of the paperwork deserve attention at your next review. First, 546 of the 1,316 activities (41.5%) have no cost attached, and the share of activities with no cost is especially visible in recent years — 2023-2024 saw 214 of its 556 activities without cost, 2024-2025 saw 153 of 245, and 2025-2026 saw 179 of 303. Second, only 23.1% of cashbook payments are linked to a planned activity, the lowest of the nine districts against a middle value of 47.0%, even though the cashbook itself shows Rs 13.97 crore received and Rs 14.41 crore paid out. Together these suggest the planning and payment records are not well connected to each other, and confirming which activities are genuinely missing costings or approvals — rather than simply missing records — would be a useful line of questioning. Note that an activity with no approval on file is not known to be unapproved; the record may simply be missing. There are also 48 activities with an approval cost recorded but no approval record.

**Works in progress.** Khordha has 353 works marked ongoing, the 3rd most of the nine districts against a middle value of 181, and only 1 work marked completed, out of 17 in the whole sample. Of the ongoing works, those planned in 2022-2023 or earlier number 145, and Rs 1.85 crore of their Rs 2.15 crore planned cost (86.0%) has already been spent. In addition, 21 works are marked abandoned, with Rs 36.38 lakh planned on them, 10 of them planned in 2022-2023. The large stock of long-running works with most of their money already spent is worth checking for completion status and closure records. On the positive side, 293 activities have photo evidence, with 4,154 uploads — the 2nd most of the nine districts.

On approvals, 355 of the 1,316 activities (27.0%) have an administrative approval on file, the 3rd most of nine districts, and 354 have a technical approval on file. Sanctions are dominated by XV Finance Commission funds (270 approvals, Rs 2.86 crore sanctioned), with the 5th State Finance Commission adding 85 approvals and Rs 1.20 crore. Of the planned cost, Rs 2.13 crore is tied grant and Rs 3.82 crore untied. Finally, 77 activities have no LSDG theme mapped, with Rs 59.20 lakh of planned cost.

**In short:** Khordha is delivering a higher share of its plan than any other district in the sample, but its records show gaps — missing costs on a large share of activities, weak linkage between payments and plans, a large stock of long-running works, and a small abandoned-works caseload. Reconciling approvals, costs and payment linkage in the three Gram Panchayats, and reviewing the status of long-running works, are the two most useful next steps.

What the officer sees instead:

```
Khordha district
- Khordha district has 1 block and 3 Gram Panchayats in the data.
- Bhubaneswar block: 1,316 activities, Rs 5.95 crore planned, Rs 3.33 crore spent, 55.9% of the plan.
- Khordha district has 1,316 planned activities, the 4th most of 9 districts. The middle value for these 9 is 1,129.
- Its planned cost is Rs 5.95 crore, the 5th highest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 4.06 crore has been sanctioned for the activities with an approval on file, the 3rd highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 3.33 crore on planned activities, the 3rd highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 55.9% of the planned cost, the highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.63 crore below plan.
- Sanitation: 327 activities, Rs 1.27 crore planned, Rs 56.77 lakh spent.
- Drinking water: 100 activities, Rs 1.12 crore planned, Rs 76.04 lakh spent.
- Water Conservation: 13 activities and Rs 11.46 lakh planned, with nothing spent.
- Poverty allevation programme: 53 activities and Rs 9.00 lakh planned, with nothing spent.
- Health: 165 activities, Rs 14.92 lakh planned, Rs 3.01 lakh spent.
- 546 of them (41.5%) have no cost attached.
- In 2023-2024: 556 activities (214 with no cost), Rs 1.22 crore planned, Rs 60.25 lakh spent, 49.6% of the plan.
- In 2024-2025: 245 activities (153 with no cost), Rs 80.76 lakh planned, Rs 55.50 lakh spent, 68.7% of the plan.
- In 2025-2026: 303 activities (179 with no cost), Rs 89.81 lakh planned, Rs 31.48 lakh spent, 35.1% of the plan.
- 23.1% of the payments are linked to a planned activity, the lowest of 9 districts. The middle value is 47.0%.
- Its cashbook shows Rs 13.97 crore received and Rs 14.41 crore paid out.
- 355 of the 1,316 activities (27.0%) have an administrative approval on file, the 3rd most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 48 activities have an approval cost recorded with no approval record.
- 353 works are marked ongoing, the 3rd most of 9 districts. The middle value is 181.
- 1 work is marked completed, out of 17 in the whole sample.
- 145 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.85 crore of their Rs 2.15 crore planned cost has been spent (86.0%).
- 21 works are marked abandoned, with Rs 36.38 lakh planned on them. 10 of them were planned in 2022-2023.
- 293 activities have photo evidence (4,154 uploads), the 2nd most of 9 districts. The middle value is 166.
- 354 activities have a technical approval on file.
- XV Finance Commission: 270 approvals, Rs 2.86 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 85 approvals, Rs 1.20 crore sanctioned.
- Of the planned cost, Rs 2.13 crore is tied grant (35.9%) and Rs 3.82 crore is untied grant (64.1%).
- 77 activities have no LSDG theme mapped; their planned cost is Rs 59.20 lakh.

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

- used 8 of 8 findings, 670 words, 27 sentences, 24.8 words per sentence, 92 figures, 65% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (28 of 63): A1, A3, A5, A7, J, J, D, B, B, B, B, B, B, C, C, A2, H2, H1, E1, E2, E3, E5, E4, F1, F2, A4, G1, G3

**What the analysis found in Koraput**

Koraput's headline position is mid-ranked: it has 1,455 planned activities, the 3rd most of 9 districts, with a planned cost of Rs 9.51 crore, also the 3rd highest. But the picture below that total raises questions on three fronts: where the plan has stalled, where planning records are incomplete, and which block carries most of the gap.

**A spending gap concentrated in one year and one block.** The district has spent Rs 3.16 crore against plan, leaving spending Rs 6.36 crore below plan. That shortfall is not evenly distributed. By year, 2023-2024 accounts for 69.2% of it (Rs 4.40 crore below plan), with the remaining 5 fiscal years together accounting for Rs 1.96 crore. By block, Boipariguda accounts for 74.7% of the shortfall (Rs 4.75 crore below plan), against Laxmipur's Rs 1.61 crore. Consistent with this, Boipariguda has spent 22.8% of its Rs 6.15 crore plan while Laxmipur has spent 52.1% of its Rs 3.36 crore plan. Spending against sanction shows a smaller, more balanced gap of Rs 37.43 lakh below sanction overall — Boipariguda Rs 21.44 lakh, Laxmipur Rs 15.98 lakh. Boipariguda also holds Rs 5.23 crore of the district's Rs 7.74 crore untied-grant plan, against Laxmipur's Rs 2.51 crore.

The 2023-2024 concentration reflects a planning surge in that year: it holds 51.5% of the district's planned cost (Rs 4.90 crore of Rs 9.51 crore) and 454 activities, but only Rs 50.50 lakh was spent — 10.3% of the plan. Other years performed far better: 2020-2021 spent 74.7% of plan, 2021-2022 63.3%, 2022-2023 73.0% and 2024-2025 72.2%. The current year, 2025-2026, sits at 22.6% of plan so far (Rs 28.29 lakh spent of Rs 1.25 crore planned).

**Rural housing stands out as a district-level anomaly.** Rural housing has 24 activities and Rs 2.13 crore planned with nothing spent, and Koraput alone accounts for 95.7% of the sample-wide rural housing shortfall of Rs 2.23 crore. Within the district, rural housing is the largest single component of the gap at 33.5% (Rs 2.13 crore below plan), followed by drinking water at 27.4% (Rs 1.74 crore below plan); the remaining focus areas together account for Rs 2.48 crore below plan. Drinking water is the largest sector by plan, with 126 activities and Rs 2.61 crore planned against Rs 86.97 lakh spent.

**Cost records are often missing, especially in Laxmipur.** 695 of the 1,455 activities (47.8%) have no cost attached. This is spread across both blocks — Laxmipur with 447 activities and Boipariguda with 248. The pattern is strongest in the recent surge years: 173 activities in 2023-2024 and 325 in 2024-2025 carry no cost. Separately, 149 activities have no LSDG theme mapped, with a planned cost of Rs 2.48 crore, and 5 activities have an approval cost recorded with no approval record.

**Works are stuck in "ongoing," and some are long-running.** 282 works are marked ongoing, the 4th most of 9 districts, while none are marked completed and none abandoned. Works planned in 2022-2023 or earlier that are still marked ongoing number 154, and Rs 1.80 crore of their Rs 2.00 crore planned cost has been spent — 90.1%. Given that nothing is marked complete despite this level of outlay, work-status records would be worth reconciling at the next review. On the record-evidence side, 244 activities have photo evidence (615 uploads), the 4th most of 9 districts.

For context, approvals on file cover 281 of the 1,455 activities (19.3%), with 281 technical approvals as well; note that a missing approval record does not mean the activity was unapproved. Sanctions total Rs 3.50 crore. The cashbook shows Rs 6.26 crore received and Rs 5.66 crore paid out, with 55.8% of payments linked to a planned activity — the 2nd highest of 9 districts.

**Suggested focus:** Boipariguda block, the 2023-2024 plan year, and rural housing — the three places where the district's gap against plan is concentrated — plus the missing-cost records, which make it difficult to judge whether the 2023-2024 plan was realistic in the first place.

What the officer sees instead:

```
Koraput district
- Koraput district has 1,455 planned activities, the 3rd most of 9 districts. The middle value for these 9 is 1,129.
- Its planned cost is Rs 9.51 crore, the 3rd highest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 3.16 crore on planned activities, the 4th highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is Rs 6.36 crore below plan.
- Boipariguda block: 647 activities, Rs 6.15 crore planned, Rs 1.41 crore spent, 22.8% of the plan.
- Laxmipur block: 808 activities, Rs 3.36 crore planned, Rs 1.75 crore spent, 52.1% of the plan.
- Of the planned cost, Rs 1.78 crore is tied grant (18.7%) and Rs 7.74 crore is untied grant (81.3%).
- In 2023-2024: 454 activities (173 with no cost), Rs 4.90 crore planned, Rs 50.50 lakh spent, 10.3% of the plan.
- In 2020-2021: 65 activities, Rs 90.07 lakh planned, Rs 67.32 lakh spent, 74.7% of the plan.
- In 2021-2022: 81 activities, Rs 96.05 lakh planned, Rs 60.78 lakh spent, 63.3% of the plan.
- In 2022-2023: 82 activities, Rs 71.44 lakh planned, Rs 52.17 lakh spent, 73.0% of the plan.
- In 2024-2025: 440 activities (325 with no cost), Rs 78.50 lakh planned, Rs 56.69 lakh spent, 72.2% of the plan.
- In 2025-2026: 333 activities (197 with no cost), Rs 1.25 crore planned, Rs 28.29 lakh spent, 22.6% of the plan.
- Rural housing: 24 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 126 activities, Rs 2.61 crore planned, Rs 86.97 lakh spent.
- 695 of them (47.8%) have no cost attached.
- 149 activities have no LSDG theme mapped; their planned cost is Rs 2.48 crore.
- 5 activities have an approval cost recorded with no approval record.
- 282 works are marked ongoing, the 4th most of 9 districts. The middle value is 181.
- No works are marked completed.
- No works are marked abandoned.
- 154 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.80 crore of their Rs 2.00 crore planned cost has been spent (90.1%).
- 244 activities have photo evidence (615 uploads), the 4th most of 9 districts. The middle value is 166.
- 281 of the 1,455 activities (19.3%) have an administrative approval on file, the 4th most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 281 activities have a technical approval on file.
- Rs 3.50 crore has been sanctioned for the activities with an approval on file, the 4th highest of 9 districts. The middle value is Rs 2.33 crore.
- Its cashbook shows Rs 6.26 crore received and Rs 5.66 crore paid out.
- 55.8% of the payments are linked to a planned activity, the 2nd highest of 9 districts. The middle value is 47.0%.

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

- used 6 of 8 findings, 672 words, 25 sentences, 26.9 words per sentence, 80 figures, 39% of the handed figures, 2 tries
- place facts used (26 of 64): A1, A2, F1, F2, A3, A4, A5, A6, A7, C, C, C, C, E1, E2, E5, E3, E4, D, DS, DS, D, G1, G3, J, J

**Sundargarh district — what to look at**

**Overall scale and plan quality.** Sundargarh has 1,129 planned activities, the 5th most of 9 districts, equal to the middle value for these districts. A large share of these carry no cost estimate: 623 activities have no cost attached. Only 162 of the activities have an administrative approval on file — the 3rd fewest of 9 districts, against a middle value of 181 — though a missing record does not mean an activity is unapproved; 162 also have a technical approval on file. Many records also lack a sanctioning authority: 967 rows carry none.

**Spending against plan.** Planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts, against a middle value of Rs 5.95 crore. Sanctioned cost is Rs 2.07 crore, the 3rd lowest, against a middle value of Rs 2.33 crore, and spending is Rs 1.69 crore, the 3rd lowest, against a middle value of Rs 2.17 crore. As a share of plan, spending is 43.5% — the 3rd highest of 9 districts, above the middle value of 35.9% — yet Rs 2.19 crore remains below plan. Both of the district's Gram Panchayats are below plan: Karuabahal by Rs 1.28 crore and Haldikudar by Rs 90.62 lakh. The shortfall also concentrates where sanctioning authority is not recorded: of the Rs 2.19 crore below plan, Rs 1.81 crore sits on rows with no sanctioning authority on file. Against sanction, the district is Rs 37.66 lakh short, led by Sanitation at Rs 12.29 lakh and Drinking water at Rs 8.79 lakh below sanction.

**Where the gap is largest.** Drinking water and sanitation dominate the plan shortfall: of the Rs 2.19 crore below plan across focus areas, Drinking water accounts for Rs 64.45 lakh and Sanitation Rs 55.17 lakh. Drinking water has 88 activities with Rs 1.04 crore planned and Rs 39.63 lakh spent; Sanitation has 207 activities with Rs 80.40 lakh planned and Rs 25.22 lakh spent. Several focus areas show nothing spent at all, including rural housing (15 activities, Rs 8.00 lakh planned) and agriculture (32 activities, Rs 3.00 lakh planned).

**Work status and documentation.** The district's records show a work-status problem worth probing at review: 160 works are marked ongoing and no works are marked completed. Of these, 95 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 94.33 lakh of their Rs 1.18 crore planned cost already spent. In addition, 17 works are marked abandoned, with Rs 29.26 lakh planned on them; 7 of them were planned in 2021-2022. Photo evidence covers 103 activities (603 uploads), the 3rd fewest of 9 districts against a middle value of 166.

**Funds and approvals.** Of the planned cost, Rs 1.29 crore is tied grant and Rs 2.59 crore untied. The untied grant is concentrated in Theme 6 — Self-sufficient Infrastructure in Village, which holds Rs 1.37 crore of it; by focus area, the largest shares of untied grant are Roads at Rs 57.84 lakh and Drinking water at Rs 35.67 lakh. Sanctions come mainly from the XV Finance Commission (114 approvals, Rs 1.31 crore) and the 5th State Finance Commission (48 approvals, Rs 75.45 lakh). Approvals on file are mostly by Sarpanch (123) and Gram Panchayat (37), with only 2 by BDO.

**Cashbook and blocks.** The cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid out; 66.5% of payments are linked to a planned activity, the highest of 9 districts against a middle value of 47.0%. Both blocks show similar execution rates: Balisankara at 42.2% of plan and Lahunipara at 45.3%.

**Where to direct attention.** The pattern across these figures is one of incomplete records rather than obviously poor execution: a high share of activities without cost estimates or approvals, a large gap sitting on rows with no sanctioning authority recorded, no works marked completed, and thin photo evidence. A useful starting point would be reconciling approvals and sanctions for drinking water and sanitation activities, and confirming the true status of the works still marked ongoing from earlier years.

### L01 - What should I know about Kandhamal?

- used 8 of 8 findings, 1002 words, 29 sentences, 34.6 words per sentence, 151 figures, 86% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (47 of 62): A1, I4, J, A3, A5, A6, A7, A4, F1, F2, A2, H1, B, B, B, B, B, B, G1, G3, D, CT, C, C, C, C, C, C, C, C, C, C, C, C, C, C, C, E1, E2, E3, E5, E4, CT, CT, DS, DS, D

**Kandhamal: what the records show**

Kandhamal is one of the smaller districts in this sample on every planning measure. It has 573 planned activities, the 2nd fewest of 9 districts against a middle value of 1,129, spread over a single block and a single Gram Panchayat in the data — Khajuripada block, which accounts for all 573 activities, Rs 3.48 crore planned and Rs 58.17 lakh spent. Planned cost is Rs 3.48 crore, the 2nd lowest of 9 districts (middle value Rs 5.95 crore); spending of Rs 58.17 lakh is the lowest of the 9 (middle value Rs 2.17 crore), and at 16.7% of plan it is again the lowest of the 9 (middle value 35.9%). Spending sits Rs 2.90 crore below plan. Approval records are similarly thin: Rs 1.14 crore has been sanctioned for activities with an approval on file, the lowest of 9 districts (middle value Rs 2.33 crore), and 136 of the 573 activities (23.7%) have an administrative approval on file, the 2nd fewest of 9 districts against a middle value of 181; the same 136 activities have a technical approval on file. Missing approval records do not necessarily mean unapproved activities.

**A pattern of incomplete records.** Two gaps stand out. First, 241 of the 573 activities (42.1%) have no cost attached; 167 of these costless activities fall in 2023-2024, which accounts for 69.3% of the 241. Second, 437 of the 573 activities carry no scheme on file and no fund component on file — 76.3% of the district's planned activities in both breakdowns. In addition, 2 activities have an approval cost recorded with no approval record. These are record-keeping gaps worth reconciling before any conclusion is drawn about the activities themselves.

**Spending has been slow and is slowing.** Across the six fiscal years in the data, spending linked to a planned activity totals Rs 51.44 lakh, with no single year dominating: 2025-2026 is the largest at 30.1% (Rs 15.49 lakh), followed by 2024-2025 at 25.9% (Rs 13.34 lakh), with the remaining four years together accounting for Rs 22.61 lakh. But the year-by-year plan-versus-spend picture shows a persistent shortfall: 2020-2021 saw Rs 7.41 lakh spent against Rs 29.29 lakh planned (25.3%); 2021-2022 Rs 10.21 lakh against Rs 30.49 lakh (33.5%); 2022-2023 Rs 15.42 lakh against Rs 47.13 lakh (32.7%); 2023-2024 Rs 9.95 lakh against Rs 87.75 lakh (11.3%), a year with 241 activities of which 167 had no cost; 2024-2025 Rs 10.09 lakh against Rs 47.46 lakh (21.3%), with 32 activities lacking a cost; and 2025-2026 Rs 5.10 lakh against Rs 1.06 crore planned (4.8%), with 42 activities lacking a cost. The cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out, and 47.0% of payments are linked to a planned activity, equal to the middle value across the 9 districts.

**Where the plan is concentrated.** Of the Rs 3.48 crore planned, Rs 2.80 crore is untied grant (80.3%) and Rs 68.50 lakh tied grant (19.7%). Untied grant is concentrated in Theme 6 - Self-sufficient Infrastructure in Village, which accounts for 67.9% of it (Rs 1.90 crore), with the remaining six themes together accounting for Rs 89.87 lakh — Theme 6 covers 215 activities, Rs 1.90 crore planned and Rs 24.23 lakh spent. By focus area, drinking water dominates planned cost at 25.7% (Rs 89.50 lakh), followed by maintenance of community system at 19.8% (Rs 68.83 lakh); the tied grant is likewise concentrated in drinking water at 57.6% (Rs 39.48 lakh) and sanitation at 42.4% (Rs 29.01 lakh). Actual spending against these areas is small: drinking water has seen Rs 18.76 lakh spent on 80 activities and maintenance of community system Rs 13.70 lakh on 71 activities. Some areas show little or no spend at all: land improvement has Rs 46.25 lakh planned but Rs 98,599 spent; roads have 4 activities and Rs 33.50 lakh planned with nothing spent; administrative & technical support has 5 activities and Rs 2.88 lakh planned with nothing spent; and the poverty alleviation programme shows 25 activities and Rs 1,500 planned with nothing spent. Several areas — agriculture, animal husbandry, fisheries, fuel and fodder, non-conventional energy sources, public distribution system, rural housing, technical training and vocational education, and welfare of the weaker sections — have activities recorded with no planned cost and nothing spent.

**Works and evidence.** 132 works are marked ongoing, the 2nd fewest of 9 districts (middle value 181), and only 3 are marked completed — out of 17 completed works in the whole sample. 17 works are marked abandoned, with Rs 24.81 lakh planned on them; separately, 42 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 24.82 lakh of their Rs 38.51 lakh planned cost spent (64.4%). Photo evidence is also the thinnest in the sample: 75 activities have photo evidence with 239 uploads, the fewest of 9 districts against a middle value of 166. Among works marked ongoing, the largest theme concentration is Theme 4 - Water Sufficient Village at 40.2% (53 activities), followed by Theme 5 - Clean and Green Village at 28.0% (37 activities). Theme 4 overall shows 104 activities, Rs 1.10 crore planned and Rs 22.94 lakh spent; Theme 5 shows 112 activities, Rs 32.68 lakh planned and Rs 6.65 lakh spent. Sanctioned amounts come from two schemes: XV Finance Commission with 96 approvals and Rs 79.40 lakh sanctioned, and the 5th State Finance Commission with 40 approvals and Rs 34.83 lakh sanctioned. Approvals on file were given by the Sarpanch in 135 cases and by "S" in 1.

**Where to direct attention.** The recurring themes across these records are: a high share of activities with no cost, no scheme and no fund component recorded; spending well below plan in every year; abandoned works and works from 2022-2023 or earlier still marked ongoing; and the least photo evidence in the sample. None of this establishes why these gaps exist — but the records for this Gram Panchayat in Khajuripada block are the natural starting point for reconciliation at your next review.

What the officer sees instead:

```
Kandhamal district
- Kandhamal district has 573 planned activities, the 2nd fewest of 9 districts. The middle value for these 9 is 1,129.
- Kandhamal district has 1 block and 1 Gram Panchayat in the data.
- Khajuripada block: 573 activities, Rs 3.48 crore planned, Rs 58.17 lakh spent, 16.7% of the plan.
- Its planned cost is Rs 3.48 crore, the 2nd lowest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 58.17 lakh on planned activities, the lowest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 16.7% of the planned cost, the lowest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.90 crore below plan.
- Rs 1.14 crore has been sanctioned for the activities with an approval on file, the lowest of 9 districts. The middle value is Rs 2.33 crore.
- 136 of the 573 activities (23.7%) have an administrative approval on file, the 2nd fewest of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 136 activities have a technical approval on file.
- 241 of them (42.1%) have no cost attached.
- 2 activities have an approval cost recorded with no approval record.
- In 2020-2021: 25 activities, Rs 29.29 lakh planned, Rs 7.41 lakh spent, 25.3% of the plan.
- In 2021-2022: 34 activities, Rs 30.49 lakh planned, Rs 10.21 lakh spent, 33.5% of the plan.
- In 2022-2023: 44 activities, Rs 47.13 lakh planned, Rs 15.42 lakh spent, 32.7% of the plan.
- In 2023-2024: 241 activities (167 with no cost), Rs 87.75 lakh planned, Rs 9.95 lakh spent, 11.3% of the plan.
- In 2024-2025: 123 activities (32 with no cost), Rs 47.46 lakh planned, Rs 10.09 lakh spent, 21.3% of the plan.
- In 2025-2026: 106 activities (42 with no cost), Rs 1.06 crore planned, Rs 5.10 lakh spent, 4.8% of the plan.
- Its cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out.
- 47.0% of the payments are linked to a planned activity, the 5th highest of 9 districts. The middle value is 47.0%.
- Of the planned cost, Rs 68.50 lakh is tied grant (19.7%) and Rs 2.80 crore is untied grant (80.3%).
- Theme 6 - Self-sufficient Infrastructure in Village: 215 activities, Rs 1.90 crore planned, Rs 24.23 lakh spent.
- Drinking water: 80 activities, Rs 89.50 lakh planned, Rs 18.76 lakh spent.
- Maintenance of community system: 71 activities, Rs 68.83 lakh planned, Rs 13.70 lakh spent.
- Land improvement: 15 activities, Rs 46.25 lakh planned, Rs 98,599 spent.
- Roads: 4 activities and Rs 33.50 lakh planned, with nothing spent.
- Administrative & Technical Support: 5 activities and Rs 2.88 lakh planned, with nothing spent.
- Poverty allevation programme: 25 activities and Rs 1,500 planned, with nothing spent.
- Agriculture: 13 activities, with no planned cost and nothing spent.
- Animal husbandry: 2 activities, with no planned cost and nothing spent.
- Fisheries: 1 activity, with no planned cost and nothing spent.
- Fuel and fodder: 3 activities, with no planned cost and nothing spent.
- Non-conventional energy sources: 1 activity, with no planned cost and nothing spent.
- Public distribution system: 4 activities, with no planned cost and nothing spent.
- Rural housing: 5 activities, with no planned cost and nothing spent.
- Technical training and vocational education: 8 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 9 activities, with no planned cost and nothing spent.
- 132 works are marked ongoing, the 2nd fewest of 9 districts. The middle value is 181.
- 3 works are marked completed, out of 17 in the whole sample.
- 17 works are marked abandoned, with Rs 24.81 lakh planned on them. 16 of them were planned in 2022-2023.
- 42 works planned in 2022-2023 or earlier are still marked ongoing. Rs 24.82 lakh of their Rs 38.51 lakh planned cost has been spent (64.4%).
- 75 activities have photo evidence (239 uploads), the fewest of 9 districts. The middle value is 166.
- Theme 4 - Water Sufficient Village: 104 activities, Rs 1.10 crore planned, Rs 22.94 lakh spent.
- Theme 5 - Clean and Green Village: 112 activities, Rs 32.68 lakh planned, Rs 6.65 lakh spent.
- XV Finance Commission: 96 approvals, Rs 79.40 lakh sanctioned.
- 5TH STATE FINANCE COMMISSION: 40 approvals, Rs 34.83 lakh sanctioned.
- Approvals on file, by who approved: Sarpanch 135, S 1.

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

- used 12 of 12 findings, 464 words, 15 sentences, 30.9 words per sentence, 43 figures, 67% of the handed figures, 2 tries

**Where blocks stand out on expenditure**

Across the records reviewed, no single block dominates spending — the totals are spread widely, and the blocks with the largest shares are broadly the ones holding the largest share of the underlying work. Two blocks, however, recur near the top of nearly every measure: Rangeilunda and Bhubaneswar, with Barpali also prominent on some measures.

Looking at overall totals, spending across the Gram Panchayat Report Card amounts to Rs 25.35 crore spread over 16 blocks, with Bhubaneswar the largest at 13.1% (Rs 3.33 crore) and Rangeilunda next at 10.8% (Rs 2.73 crore). A similar picture emerges in Monthly Money Flows, where spending linked to a planned activity totals Rs 24.00 crore, led again by Bhubaneswar at 13.6% (Rs 3.26 crore) and Rangeilunda at 10.7% (Rs 2.57 crore). Bhubaneswar also leads on several measures of activity overall (5 of 9), together with Rangeilunda, and has the highest cashbook money paid out in most fiscal years (4 of 6).

Rangeilunda stands out in two specific ways worth noting. First, in fiscal year 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh across 16 blocks, of which Rangeilunda accounts for 38.4% (Rs 16.28 lakh) while holding only 8.7% of the 1,418 vouchers behind these totals — its share of spending is far larger than its share of vouchers. Second, spending measured against plan totals Rs 51.96 crore below plan, with Rangeilunda the largest gap at 17.5% (Rs 9.11 crore below plan), against 9.2% of the 12,704 activities. Rangeilunda, along with Barpali and Bheden, is also among the blocks where spending linked to a planned activity does not follow the general pattern of increasing over calendar quarter (which holds in most blocks, 9/16).

Barpali's position varies by measure. It leads on sanction records and sanctioned amount, and in fiscal year 2021-2022 it holds the largest share of spending linked to a planned activity — 18.3% (Rs 76.26 lakh) of the Rs 4.16 crore total — on only 4.3% of the 1,318 vouchers. Bheden, by contrast, leads on most other measures (6 of 9), with the exceptions noted above being the ones Barpali tops.

Beyond these named blocks, the broad patterns are consistent everywhere: in most blocks (14/16), spending linked to vouchers goes mainly to activities marked WORK ONGOING, with Boipariguda and Laxmipur the exceptions. Spending measured against plan is spread evenly across fund components in nearly all blocks (15/16), with Khallikote the only exception; and spending measured against sanction is spread evenly across types of work in most blocks (14/16), with Khallikote and Laxmipur uneven. Khallikote and Laxmipur may therefore be worth a closer look for how their spending is distributed, while Rangeilunda, Bhubaneswar, Barpali and Bheden are the blocks whose expenditure levels most merit attention at the next review.

### L03 - What is unusual about water supply works?

- used 11 of 11 findings, 499 words, 14 sentences, 35.6 words per sentence, 45 figures, 68% of the handed figures, 1 tries

**What is unusual about water supply works**

Across the 20-Gram-Panchayat sample, drinking water supply structures stand out for the size of the gap between what was planned or sanctioned and what has actually been spent. Within the Theme 4 "Water Sufficient Village" theme, spending measured against sanction falls Rs 1.39 crore short of sanctions across 13 asset categories, and Drinking water supply structure alone accounts for the largest share of that shortfall — Rs 66.60 lakh, or 47.8% of the gap — despite holding only 20.5% of the 1,575 activities behind these totals. The same asset category shows spending Rs 2.26 crore below plan, spread across the 20 Gram Panchayats with Laxmipur the largest contributor (Rs 34.96 lakh, 15.5%), followed by Bandhpali (Rs 24.70 lakh, 10.9%). Viewed against sanction, the shortfall is Rs 66.60 lakh, again spread across the Panchayats, with Andhrua the largest at Rs 14.10 lakh (21.2%) and Itipur next at Rs 6.39 lakh (9.6%).

Planning priorities appear consistent with this emphasis on water: across nearly all Gram Panchayats (19/20), Drinking water and Sanitation lead in tied grant planned among focus area values, the exception being Bheden, where Roads and Sanitation lead. Yet spending has not kept pace. In most districts (7/9), Drinking water and Sanitation are lowest in spending measured against sanction among focus area values, with exceptions in Ganjam (Maintenance of community system and Sanitation lowest) and Rayagada (GP Office Infrastructure and Sanitation lowest). Kalimela is also notable as one of only two Panchayats where Theme 4 – Water Sufficient Village, rather than Theme 6 – Self-sufficient Infrastructure, has the highest untied grant planned (the other exception being Boipariguda, where an unmapped LSDG theme leads).

A record-keeping concern compounds this: 104 rows in this asset category carry no sanctioning authority on file, and these rows account for the entire Rs 3.77 lakh of planned money on abandoned works as well as Rs 1.58 crore — 69.8% — of the Rs 2.26 crore spending below plan. Planned money on abandoned works itself totals Rs 3.77 lakh, concentrated in just two Panchayats: Chikilli (Rs 2.15 lakh, 57.2%) and Govindapur (Rs 1.61 lakh, 42.8%), with the remaining 18 accounting for nothing.

For context, actual voucher-linked spending in this asset category totals Rs 2.42 crore, spread across the Panchayats without one standing out; Sharagada is the largest at Rs 31.18 lakh (12.9%) and Kalimela next at Rs 20.83 lakh (8.6%). One further oddity: SC-labelled component spending in this asset category totals only Rs 1.79 lakh, and all of it sits in a single Panchayat, Kalyansinghpur, which holds just 6.5% of the 323 activities behind these totals.

In short, water supply works combine high planning priority with large spending shortfalls, a substantial block of records missing sanctioning authority, and a small amount of abandoned-work money concentrated in two Panchayats. These are recorded patterns, not evidence of causes; where records are missing (particularly the 104 rows without sanctioning authority ), reconciliation with blocks and districts would be a reasonable next step.

### L04 - what should I know about Cuttack?

- used 6 of 8 findings, 723 words, 30 sentences, 24.1 words per sentence, 94 figures, 44% of the handed figures, 1 tries
- place facts used (33 of 63): I4, A1, A3, A4, A5, A6, A7, A2, B, B, B, B, B, B, E3, E5, E2, E1, D, C, C, C, C, H2, J, J, F1, F2, D, H1, G1, G3, E4

**Cuttack district — what the records show (as of 2026-09-11)**

Cuttack appears in this sample with 2 blocks and 2 Gram Panchayats — Tangi Choudwar and Baranga blocks, Govindapur and Dadhapatna GPs — so the patterns below describe a small footprint, not the whole district.

**Overall scale and spending.** The district has 1,104 planned activities with a planned cost of Rs 5.35 crore — both among the lower half of the 9 districts in the sample. It has sanctioned Rs 2.33 crore and spent Rs 2.17 crore, both mid-table among the districts. Spending is 40.5% of plan — the 4th highest ratio in the sample — leaving Rs 3.18 crore below plan.

**Missing cost estimates.** 465 activities (42.1%) have no cost attached. This is not spread evenly across years: it is concentrated in 2023-2024 (275 of 551 activities) and 2024-2025 (103 of 223), with 87 of 163 in 2025-2026 also uncosted. Earlier years show much fuller costing — none of the 2020-2021, 2021-2022 or 2022-2023 activities are noted as lacking costs. Records for the recent years may warrant reconciliation.

**Spending against plan over time.** 2023-2024 stands out as the weakest year: 551 activities with only Rs 33.19 lakh spent against a Rs 1.30 crore plan (25.5%). The earlier years each spent a higher share of plan — 32.3% in 2020-2021, 49.2% in 2021-2022, and 64.6% in 2022-2023 — and 2024-2025 and 2025-2026 sit at 48.1% and 52.1%.

**Abandoned and lingering works.** 125 works are marked abandoned, with Rs 47.92 lakh planned on them, and 95 of those were planned in 2023-2024. Separately, 90 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 1.24 crore of their Rs 1.34 crore planned cost already spent (92.1%). No works are marked completed at all, while 181 are marked ongoing. Together this suggests the status labels on older works — abandoned versus ongoing versus completed — deserve a review at the block level.

**Where the money goes.** Planned cost splits as Rs 3.69 crore untied (69.1%) and Rs 1.65 crore tied (30.9%). Under untied grant, spending is concentrated on Theme 6 — Self-sufficient Infrastructure (Rs 3.11 crore of Rs 3.69 crore planned, 84.3%), and within untied planning, Roads takes the largest share (Rs 1.53 crore, 41.6%). By activity count, Sanitation dominates (343 activities, 31.1%), followed by Maintenance of community system (162); sanitation also has the largest gap between plan and spend in the sector list (Rs 91.72 lakh planned, Rs 23.63 lakh spent). Several small sectors have no spending at all against small plans — water conservation, libraries and agriculture each show nothing spent — and 38 activities carry no LSDG theme mapping, with Rs 7.02 lakh planned.

**The two Gram Panchayats.** The planned cost is larger in Govindapur (Rs 3.00 crore, 56.2% of the district total), while Dadhapatna accounts for the larger share of spending (Rs 1.24 crore, 57.1%). Govindapur also carries the larger share of the below-plan amount (Rs 2.07 crore, 65.3%; 30.9% as a ratio). By block: Baranga (covering Govindapur) has spent 52.9% of its Rs 2.34 crore plan, while Tangi Choudwar has spent 30.9% of its Rs 3.00 crore plan.

**Approvals and accounting.** 181 of the 1,104 activities (16.4%) have an administrative approval on file — the district median — and the same number have a technical approval, all attributed to the Sarpanch. A missing approval does not necessarily mean an unapproved activity; the record may simply be absent. Three activities show an approval cost with no approval record.

**Cashbook linkage.** The cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out — more paid than received — but only 23.8% of payments are linked to a planned activity, the 2nd lowest of the 9 districts (middle value 47.0%). The Rs 2.17 crore of tracked spending is well below the Rs 9.11 crore of cashbook payments. This is the district's most consequential record-keeping gap: either much spending is not being linked to plans in the system, or the two records need reconciliation. This is worth raising at the next review.

Photo evidence is moderate — 166 activities with 394 uploads, at the district median.

**Where to direct attention:** reconcile the cashbook against planned activities; verify the status of the 125 abandoned and 90 long-running works; and complete costing for the large share of recent-year activities that lack it.

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 396 words, 12 sentences, 33.0 words per sentence, 40 figures, 84% of the handed figures, 1 tries

# Patterns in Sanctions Across Districts (20-GP sample, as of 2026-09-11)

**Sanctions are broadly spread across districts, with no single district dominating.** The sample records 2,040 sanctions across 9 districts, with the largest shares — Bargarh at 17.7% (362 sanctions) and Ganjam at 17.5% (356 sanctions) — close together, and the remaining 7 districts together accounting for 1,322 sanctions. A similar picture holds for sanctions issued by Sarpanchs: Rs 16.77 crore is spread across 9 districts, led by Khordha at 21.7% (Rs 3.64 crore) and Koraput at 19.0% (Rs 3.19 crore), with the other 7 districts together accounting for Rs 9.94 crore. In each case, a district's share of value roughly tracks its share of underlying activity.

**One notable exception is BDO-issued sanctions, which are heavily concentrated.** Of Rs 5.36 crore sanctioned by BDOs across 4 districts, Bargarh alone accounts for 68.8% (Rs 3.69 crore), with the remaining 3 districts together at Rs 1.68 crore. Bargarh's share of sanctioned value again broadly matches its 66.0% share of the 347 activities behind these totals.

**Sanctioned amounts are declining over the fiscal year in most districts, with the same few exceptions recurring.** Sanctioned amount is decreasing over the fiscal year in 5 of 9 districts; the same is true for average sanctioned amount per Gram Panchayat-year. In both views, Kandhamal runs against the trend with amounts increasing, while Khordha and Ganjam show no clear pattern (along with one other district in the per-GP view). Kandhamal, Khordha and Ganjam may therefore be the districts worth a closer look at their sanctioning timelines.

**What is being sanctioned is largely consistent across districts.** In most districts (7/9), Code 101 has the highest sanctioned amount among output types, and in 8 of 9 districts Code 101 and Code 105 together lead in sanctioned amount — the sole exception is Malkangiri, where Code 101 and Code 104 lead. Similarly, "New/Fresh" works carry the highest sanctioned amount among type-of-work values in most districts (7/9), with Khordha and Ganjam again showing different patterns. Notably, Khordha and Ganjam deviate from the common pattern on both output type and type of work, adding to the reasons to review their records.

In short: sanctions are distributed without concentration overall, but BDO-level sanctions are concentrated in Bargarh; sanctioned amounts broadly decline through the fiscal year except in Kandhamal; and Khordha and Ganjam repeatedly appear as outliers across several dimensions.

### L06 - What should I know about Kalimela?

- used 8 of 8 findings, 272 words, 10 sentences, 27.2 words per sentence, 33 figures, 57% of the handed figures, 2 tries
- place facts used (0 of 61): none

Kalimela Gram Panchayat shows a planning profile with very large ambitions relative to recorded spending, along with several record-keeping gaps worth attention.

The GP has planned heavily toward water: drinking water accounts for the largest share of both planned cost (48.8%, Rs 3.74 crore) and recorded spending (34.3%, Rs 70.85 lakh), well above its 19.5% share of the 852 activities behind these totals. Land improvement is the next largest planned focus area at 9.7% (Rs 73.95 lakh). Tied grant planning is confined almost entirely to two areas — Sanitation at 50.5% (Rs 46.59 lakh) and Drinking water at 49.5% (Rs 45.69 lakh), with the remaining 22 focus areas together accounting for Rs 0. Nearly all recorded spending is on Public Works (100.0%, Rs 2.06 crore), with Beneficiary Oriented Programmes accounting for only Rs 5,000.

Two record-quality patterns stand out. First, a large majority of activities lack fund-component and scheme information: 684 of 852 activities carry no fund component on file, and 684 rows carry no scheme on file, accounting for Rs 5.57 crore of the Rs 7.65 crore planned cost (72.7%). Second, asset categorisation is incomplete: Uncategorised is the largest asset category at 28.0% of planned cost (Rs 2.14 crore), against 57.5% of activities.

On expected beneficiaries, Theme 1 (Poverty Free and Enhanced Livelihoods Village) accounts for 45.1% (3,978 people) despite holding only 3.1% of activities, followed by Theme 6 (Self-sufficient Infrastructure in Village) at 15.5% (1,367 people).

For follow-up, the priorities would be reconciling the missing scheme and fund-component records, which cover most of the planned cost, and verifying why asset categorisation is missing for such a large share of activities.

### L07 - How are untied funds being used?

- used 15 of 15 findings, 584 words, 19 sentences, 30.7 words per sentence, 57 figures, 63% of the handed figures, 1 tries

# Untied Funds: How the Sample Gram Panchayats Are Using Them

Across the 20-Gram-Panchayat sample, untied funds are overwhelmingly directed at public works and physical infrastructure, with the money concentrated in a few large activities rather than spread thinly across many small ones. In Theme 6 (Self-sufficient Infrastructure in Village) — the theme with the highest untied grant planned in most GPs — untied funds total Rs 30.07 crore, and Public Works accounts for 99.7% of that (Rs 29.98 crore), while holding only 80.8% of the 4,693 activities behind these totals. The same pattern of concentration appears elsewhere: in Theme 8 (Village with Good Governance), the Buildings asset category takes 74.2% of Rs 3.57 crore in untied grant planned (Rs 2.64 crore) on just 7.2% of the 1,748 activities, and within that theme, GP Office Infrastructure holds 57.3% of untied grant planned on only 6.2% of activities. In short, untied funds in this sample are going into a small number of large infrastructure and office-related works, not into many small beneficiary programmes — Beneficiary Oriented Programmes in Theme 6 account for only Rs 9.00 lakh of Rs 30.07 crore.

Within this broad picture, the ways the funds are applied are fairly consistent: across most districts (8/9), untied grant planned is led by Maintenance and New/Fresh types of work, and across nearly all Gram Panchayats (18/20), Codes 101 and 105 lead among output types. Across all LSDG themes except Theme 1, New/Fresh works carry the highest untied grant planned, and spending is directed at the general public across all social composition groups. One recurring use worth noting is maintenance: within the Uncategorised asset category, "Maintenance of community system" is the largest focus area at 21.0% of Rs 17.92 crore (Rs 3.77 crore).

Two GPs stand out as exceptions to the common pattern. Boipariguda dominates untied spending in particular niches: it accounts for 95.7% of untied grant planned under the Rural housing focus area (Rs 2.13 crore of Rs 2.23 crore, on just 2.0% of 305 activities), and 66.4% of untied grant planned under Beneficiary Oriented Programmes (Rs 2.29 crore of Rs 3.44 crore, on 4.5% of 3,286 activities). It is also the exception to the usual theme ranking, with an unmapped LSDG theme holding the highest untied grant planned, and to the usual output-type pattern (Codes 101 and 103 lead instead). Kalimela is the other theme exception, with Theme 4 (Water Sufficient Village) leading, and Haldikudar shows a different output-type pattern altogether.

On the spending side under Theme 8, untied funds account for the bulk of recorded expenditure: 88.3% of Rs 1.35 crore in general-component spending and 92.9% of Rs 1.15 crore in voucher-linked spending. Spending under Theme 8 is, however, Rs 21.03 lakh below sanction overall, of which Rs 13.35 lakh relates to untied funds — a gap worth reconciling at the next review.

A records-quality caveat runs through these figures. In Theme 6, 62.6% of the Rs 30.07 crore in untied grant planned (Rs 18.84 crore) has no scheme recorded on file, spread across 4,036 rows. In Theme 8, 1,681 rows carry no tied or untied grant marking and are counted as zero. A sizeable share of untied funds is therefore planned and spent without the scheme or grant-type detail that would allow fuller tracking — a natural starting point for reconciliation before any conclusions are drawn at the block or district level.

*Note: these figures describe the 20-GP sample only, not the state. The data identifies patterns and concentrations, not their causes.*

### MEA-02 - What does the analysis say about photo evidence?

- used 20 of 20 findings, 542 words, 19 sentences, 28.5 words per sentence, 62 figures, 68% of the handed figures, 1 tries

**Photo evidence: what the records show**

Across the 20 sampled Gram Panchayats, activities with photo evidence total 1,675, and these are spread fairly evenly rather than concentrated in a few GPs — the largest is Laxmipur at 9.4% (158 activities), followed by Kalimela at 7.7% (129 activities), with the remaining 18 accounting for 1,388 activities. The same pattern holds when only costed activities are considered. Within the XV Finance Commission scheme specifically, 1,254 activities carry photo evidence across 19 GPs, again with Laxmipur (8.7%, 109 activities) and Kalimela (8.5%, 107 activities) marginally ahead. In most GPs (17/20), photo evidence is most often attached to activities with a WORK ONGOING status, with Boipariguda, Chikilli and Laxmipur showing no clear pattern.

Two GPs stand out in a different sense: certain categories of photo evidence are entirely concentrated in single panchayats. Dadhapatna holds 100% of the two uncategorised activities with photo evidence, and Itipur holds 100% of the one agriculture activity with photo evidence. Photo evidence on beneficiary-oriented programme activities is similarly thin overall — just two activities across the sample, split equally between Govindapur and Itipur. By contrast, within Theme 8 (Village with Good Governance), 59 activities carry photo evidence, and all of them are Public Works rather than Beneficiary Oriented Programmes; most (83.1%, or 49 activities) sit under GP Office Infrastructure, against 10 under Poverty Alleviation Programme.

Turning to geotagged photo uploads under the XV Finance Commission, 7,090 uploads are spread across 19 GPs — but here one GP dominates: Itipur accounts for 49.7% (3,527 uploads), far above Kalimela's 6.9% (488 uploads), despite Itipur holding only 6.4% of the scheme's activities. This is a notable outlier worth verifying at the next review.

The geotagged uploads also show consistent patterns across the sample. The Sarpanch is the sanctioning authority associated with the majority of uploads across all fiscal years, and Sarpanch-sanctioned activities show the highest photo evidence across most LSDG themes (6/7), with no clear pattern only under Theme 1 - Poverty Free and Enhanced Livelihoods Village. Code 101 accounts for the majority of uploads by output type in nearly all GPs (19/20), with Chikilli the exception, and Code 101 leads in most districts (8/9), with Kandhamal showing Code 101 and Code 106 instead. By fund component, Tied Grants account for the majority of uploads across all social composition groups, and the XV Finance Commission accounts for the majority across most fiscal years (5/6), with 2024-2025 showing no clear pattern. Drinking Water and Sanitation lead among focus areas in most fiscal years (5/6), except 2025-2026. Mid-sized GPs (2,500–5,000 and 5,000–10,000 people) lead in uploads across most LSDG themes (6/7), with Theme 1 showing 10,000-and-above and 2,500–5,000 instead, and Mixed social composition groups account for the majority in most themes (6/7), with Theme 4 - Water Sufficient Village differing. By type of work, Maintenance and New/Fresh lead in most districts (8/9), with Kandhamal differing.

**Where attention may be warranted:** Itipur's outsized share of XV Finance Commission geotagged uploads, the near-absence of photo evidence on beneficiary-oriented and agriculture activities, and Kandhamal's departures from the usual output-type and work-type patterns are the most visible anomalies in this sample. Note that these findings describe recorded patterns only; the data does not support conclusions about why these patterns exist.

### MEA-03 - Anything about technical sanction?

- used 17 of 17 findings, 675 words, 21 sentences, 32.1 words per sentence, 68 figures, 86% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

**Technical sanctions: what the sample shows**

Technical approval activity in this 20-Gram-Panchayat sample is heavily concentrated in a few schemes and authorities. XV Finance Commission is the dominant scheme for activities with technical approval across most fiscal years (5/6), with 2024-2025 as the exception where no clear pattern holds. The scheme's share is particularly pronounced in Theme 4 (Water Sufficient Village), where it accounts for 83.2% of the 571 activities with technical approval (475 activities), with the remaining 4 schemes together accounting for 96 activities. In Theme 6 (Self-sufficient Infrastructure in Village), the spread is more even: XV Finance Commission holds 52.4% (344 activities) and 5th State Finance Commission 45.4% (298 activities), with the remaining 3 schemes together accounting for 14 activities. In Theme 8 (Village with Good Governance), 5th State Finance Commission leads slightly at 50.7% (34 activities), followed by XV Finance Commission at 44.8% (30 activities).

On who sanctions: the Sarpanch accounts for 63.0% of activities with technical approval in Theme 6 (413 activities), with the remaining 11 sanctioning authorities together accounting for 243 activities. More broadly, Sarpanch accounts for the majority of technically approved activities among sanctioning authorities across all fiscal years. This is worth noting at review: a single office is the sanctioning authority for most technically approved works in the sample, so the quality and consistency of technical scrutiny may vary with that office's capacity — though the data itself cannot speak to why this concentration exists.

On content of sanctioned works: Drinking water and Sanitation leads in technically approved activities among focus areas across all fiscal years, consistent with the Theme 4 concentration under XV Finance Commission noted above. Across output types, Code 101 accounts for the majority of technically approved activities in nearly all Gram Panchayats (19/20), with Chikilli the exception; at district level, Code 101 and Code 105 lead in most districts (7/9), with Sundargarh and Malkangiri instead showing Code 101 and Code 104 leading. Two GPs — Boipariguda and Kalimela — account for all 2 activities with technical approval under output type Code 110 in the sample, the remaining 18 GPs together accounting for 0. Funding-wise, Tied Grant carries the highest technically approved activity count among fund components across all social composition groups, and Mixed is the majority social composition group for technically approved activities across all fiscal years, with technical approval records peaking in 2024-2025 for most social composition groups (2/3), Mixed being the exception.

Two data-quality flags deserve attention. First, scheme and sanctioning-authority fields are frequently blank: in Theme 6, 4,036 rows carry no scheme on file and the same number carry no sanctioning authority; in Theme 4, 1,002 rows carry no scheme on file; in Theme 8, 1,681 rows carry no scheme on file. These blank rows account for 0 activities in each breakdown, meaning the concentration figures above describe only records where the field is populated — reconciling these missing entries should be a priority before drawing firm conclusions. Second, work status: WORK ONGOING accounts for the majority of technically approved activities in most GPs (17/20), with Boipariguda, Chikilli and Laxmipur showing no clear pattern.

Finally, on distribution across GPs and population: Chikilli has the lowest count of technically approved activities among Gram Panchayats across most fiscal years (5/6), with 2023-2024 showing no clear pattern — the same GP that is the exception to the Code 101 pattern and the WORK ONGOING pattern. Across most LSDG themes (6/7), the largest (10,000 people and above) and smallest (under 2,500 people) population bands have the lowest counts of technically approved activities; Theme 1 is the exception, where the 5,000 to 10,000 and under 2,500 bands are lowest. Across all social composition groups, the Other group has the lowest counts among tied or untied grant values.

**Suggested attention points:** verify the Sarpanch-sanctioned works' technical scrutiny process; reconcile the large volumes of blank scheme and sanctioning-authority records, particularly in Theme 6; and examine Chikilli's unusually low technical-approval activity as a possible record-keeping gap. As with all findings in this sample, these are patterns, not causal conclusions.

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

- used 20 of 20 findings, 792 words, 24 sentences, 33.0 words per sentence, 100 figures, 58% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

**How the tied grant is behaving (sample of 20 Gram Panchayats)**

**Scale and stability.** Tied grant planning is a steady, ongoing activity across the sample. Annual planned totals are broadly comparable across the six fiscal years: Rs 3.12 crore in 2020-2021, Rs 3.13 crore in 2022-2023, Rs 3.26 crore in 2021-2022, Rs 2.46 crore in 2023-2024, Rs 2.52 crore in 2024-2025, and Rs 3.18 crore in 2025-2026. Taken together across the whole period, tied grant planned totals Rs 10.91 crore across 19 Gram Panchayats. The money is spread across Gram Panchayats in every year, with no single Gram Panchayat dominating in most years — the leading Gram Panchayat holds 6.9% in 2023-2024 and 7.2% in 2024-2025.

**Recurring concentration in a few Gram Panchayats.** Two patterns cut across years. First, Sharagada appears repeatedly at or near the top: it leads in 2021-2022 at 10.7% (Rs 34.77 lakh), in 2022-2023 at 13.3% (Rs 41.72 lakh), and in 2024-2025 at 7.2% (Rs 18.25 lakh), and it is the largest overall at 10.3% (Rs 1.13 crore) of tied grant planned. Sharagada also accounts for 22.7% (Rs 1.24 crore) of tied grant planned under Maintenance works and 8.7% (Rs 95.21 lakh) of works still ongoing. Notably, Sharagada's share of money consistently exceeds its share of activities — for example, 4.8% of activities against 13.3% of planned funds in 2022-2023, and 4.3% of the 960 activities against 10.3% of tied grant planned overall — meaning its plans involve larger-value works, not simply more works. Second, Bheden shows a similar money-versus-activity gap: 9.7% of funds against 8.4% of the 571 activities in 2020-2021, 25.0% of funds (Rs 79.27 lakh) against 8.2% of the 2,914 activities in 2025-2026, and 13.3% of funds (Rs 1.54 crore) against 6.4% of activities under New/Fresh works. Bheden also holds 19.5% (Rs 84.86 lakh) of approved-activity funds against 6.8% of approved activities. Where a Gram Panchayat's spending share far outstrips its activity count, it may be worth confirming the values recorded against its works.

**Sanctioning authority.** Sarpanch is the dominant sanctioning authority, accounting for 56.7% (Rs 6.19 crore) of tied grant planned, against 61.0% of the 960 activities behind these totals, and it accounts for the majority of tied grant planned in most fiscal years (5 of 6), with 2020-2021 as the exception. In that year, (not recorded) is the largest category at 35.7% (Rs 1.11 crore), with 209 rows carrying no sanctioning authority on file. Missing sanctioning authority is not confined to that year: under LSDG Theme 5 (Clean and Green Village), (not recorded) is the largest category at 45.6% (Rs 4.02 crore), with 1,507 rows lacking the field, and in Sharagada specifically, 827 rows carry no sanctioning authority on file, accounting for Rs 37.70 lakh. In Sharagada the Gram Panchayat itself sanctions 63.4% of tied grant planned (Rs 95.21 lakh) while holding 90.3% of the 93 activities. A targeted clean-up of the sanctioning-authority field — particularly in Theme 5 works and in Sharagada — would improve the quality of these records.

**Spending against plan.** Where the Gram Panchayat is the sanctioning authority, recorded spending is below plan by Rs 52.53 lakh across tied, untied and other components: Tied accounts for Rs 29.10 lakh below plan (78.2% as a ratio) and Untied for Rs 22.69 lakh below plan, with Other at Rs 72,855. The tied share of this underspend is broadly in line with tied's share of activities (55.4% of the gap against 52.4% of the 170 activities).

**Work composition.** The tied grant funds both new works and maintenance: New/Fresh works account for Rs 11.58 crore and Maintenance works for Rs 5.49 crore of tied grant planned. Among approved activities, tied grant planned totals Rs 4.36 crore, and for ongoing works it totals Rs 10.98 crore. By output type, Code 101 accounts for the majority of tied grant planned across all Gram Panchayats, and Code 101 and Code 105 together lead in nearly all Gram Panchayats (18 of 20), with Dadhapatna and Dutimendi showing different patterns. One small concentration stands out: where the work is tagged as being for the ST category, Kalyansinghpur accounts for 95.8% (Rs 25.07 lakh) of the Rs 26.16 lakh planned, against 22.9% of the 218 activities — the remaining four Gram Panchayats together plan only Rs 1.09 lakh under this tag, so the ST tagging appears largely specific to one Gram Panchayat in this sample.

**In short:** the tied grant is planned at a broadly stable annual volume, spread across Gram Panchayats rather than concentrated in one, with Sharagada and Bheden repeatedly planning higher-value works than their activity counts suggest. The main record-quality issue is missing sanctioning-authority entries, and the main spending signal is a tied-grant underspend of Rs 29.10 lakh where the Gram Panchayat is the sanctioning authority.

What the officer sees instead:

```
- Within fund component Tied Grant, tied grant planned totals Rs 10.91 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 10.3% (Rs 1.13 crore), then Biswamathpur at 7.6% (Rs 82.71 lakh). The remaining 17 together account for Rs 8.96 crore. For size: Sharagada holds 4.3% of the 960 activities behind these totals, against 10.3% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2020-2021, tied grant planned totals Rs 3.12 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 9.7% (Rs 30.39 lakh), then Bandhpali at 7.8% (Rs 24.47 lakh). The remaining 18 together account for Rs 2.57 crore. For size: Bheden holds 8.4% of the 571 activities behind these totals, against 9.7% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2022-2023, tied grant planned totals Rs 3.13 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 13.3% (Rs 41.72 lakh), then Andhrua at 7.0% (Rs 22.01 lakh). The remaining 18 together account for Rs 2.49 crore. For size: Sharagada holds 4.8% of the 609 activities behind these totals, against 13.3% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2021-2022, tied grant planned totals Rs 3.26 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 10.7% (Rs 34.77 lakh), then Bandhpali at 8.3% (Rs 26.91 lakh). The remaining 18 together account for Rs 2.65 crore. For size: Sharagada holds 5.2% of the 580 activities behind these totals, against 10.7% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2023-2024, tied grant planned totals Rs 2.46 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 6.9% (Rs 16.94 lakh), then Sharagada at 6.8% (Rs 16.63 lakh). The remaining 18 together account for Rs 2.12 crore. For size: Govindapur holds 6.8% of the 4,607 activities behind these totals, against 6.9% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status Activity Approved, tied grant planned totals Rs 4.36 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 19.5% (Rs 84.86 lakh), then Boipariguda at 7.2% (Rs 31.51 lakh). The remaining 18 together account for Rs 3.19 crore. For size: Bheden holds 6.8% of the 10,108 activities behind these totals, against 19.5% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work New/Fresh, tied grant planned totals Rs 11.58 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 13.3% (Rs 1.54 crore), then Kalimela at 7.3% (Rs 85.05 lakh). The remaining 18 together account for Rs 9.19 crore. For size: Bheden holds 6.4% of the 11,047 activities behind these totals, against 13.3% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2025-2026, tied grant planned totals Rs 3.18 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 25.0% (Rs 79.27 lakh), then Chikilli at 6.0% (Rs 19.00 lakh). The remaining 18 together account for Rs 2.19 crore. For size: Bheden holds 8.2% of the 2,914 activities behind these totals, against 25.0% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2024-2025, tied grant planned totals Rs 2.52 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 7.2% (Rs 18.25 lakh), then Boipariguda at 6.6% (Rs 16.51 lakh). The remaining 18 together account for Rs 2.17 crore. For size: Sharagada holds 8.1% of the 3,423 activities behind these totals, against 7.2% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fund component Tied Grant, tied grant planned totals Rs 10.91 crore across 7 sanctioning authority values. It is concentrated: Sarpanch accounts for 56.7% of it (Rs 6.19 crore). The remaining 6 together account for Rs 4.73 crore. For size: Sarpanch holds 61.0% of the 960 activities behind these totals, against 56.7% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within sanctioning authority Gram Panchayat, spending measured against plan totals Rs 52.53 lakh below plan across 3 tied or untied grant values. It is spread across them without one standing out: the largest is Tied at 55.4% (Rs 29.10 lakh below plan), then Untied at 43.2% (Rs 22.69 lakh below plan). The one remaining, Other, accounts for Rs 72,855 below plan. For size: Tied holds 52.4% of the 170 activities behind these totals, against 55.4% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Tied is 78.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work Maintenance, tied grant planned totals Rs 5.49 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 22.7% (Rs 1.24 crore), then Andhrua at 10.5% (Rs 57.86 lakh). The remaining 18 together account for Rs 3.67 crore. For size: Sharagada holds 9.9% of the 1,207 activities behind these totals, against 22.7% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Sharagada, tied grant planned totals Rs 1.50 crore across 3 sanctioning authority values. It is concentrated: Gram Panchayat accounts for 63.4% of it (Rs 95.21 lakh). The remaining 2 together account for Rs 55.08 lakh. 827 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 37.70 lakh. For size: Gram Panchayat holds 90.3% of the 93 activities behind these totals, against 63.4% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status WORK ONGOING, tied grant planned totals Rs 10.98 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 8.7% (Rs 95.21 lakh), then Kalimela at 6.8% (Rs 74.46 lakh). The remaining 18 together account for Rs 9.28 crore. For size: Sharagada holds 4.0% of the 2,110 activities behind these totals, against 8.7% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within fiscal year 2020-2021, tied grant planned totals Rs 3.12 crore across 8 sanctioning authority values. It is spread across them without one standing out: the largest is (not recorded) at 35.7% (Rs 1.11 crore), then Sarpanch at 32.1% (Rs 1.00 crore). The remaining 6 together account for Rs 1.00 crore. 209 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 1.11 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 5 - Clean and Green Village , tied grant planned totals Rs 8.82 crore across 8 sanctioning authority values. It is spread across them without one standing out: the largest is (not recorded) at 45.6% (Rs 4.02 crore), then Sarpanch at 28.9% (Rs 2.55 crore). The remaining 6 together account for Rs 2.25 crore. 1,507 rows carry no sanctioning authority on file; they are counted here as (not recorded) and account for Rs 4.02 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within who the work is for st, tied grant planned totals Rs 26.16 lakh across 5 Gram Panchayats. It is concentrated: Kalyansinghpur accounts for 95.8% of it (Rs 25.07 lakh). The remaining 4 together account for Rs 1.09 lakh. For size: Kalyansinghpur holds 22.9% of the 218 activities behind these totals, against 95.8% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across nearly all Gram Panchayats (18/20), Code 101 and Code 105 lead in tied grant planned among output type values. Exception: Dadhapatna (different pattern); Dutimendi (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all Gram Panchayats, Code 101 accounts for the majority of tied grant planned among output type values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), Sarpanch accounts for the majority of tied grant planned among sanctioning authority values. Exception: 2020-2021 (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 492 words, 16 sentences, 30.8 words per sentence, 56 figures, 76% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

**Untied grant: where the sample's attention-worthy patterns lie**

**1. Sanctioning authority is frequently missing from untied grant records.** In fiscal year 2023-2024, Rs 16.48 crore of the Rs 19.27 crore in untied grant planned — 85.5% — carries no sanctioning authority on file, spread across 4,183 rows. The same gap appears within Biswamathpur Gram Panchayat, where 86.9% of the Rs 7.75 crore in untied grant planned (Rs 6.73 crore) sits in 414 rows with no sanctioning authority recorded, and within Theme 6 – Self-sufficient Infrastructure in Village, where 62.6% of the Rs 30.07 crore planned (Rs 18.84 crore) has no sanctioning authority on file across 4,036 rows. Bheden Gram Panchayat shows a parallel gap in a different field: 80.7% of its Rs 5.41 crore in untied grant planned (Rs 4.37 crore) falls under no recorded scheme, across 742 rows. This is a recurring documentation weakness, not a set of isolated cases — the same Gram Panchayats and themes recur across these breakdowns, and records reconciliation should focus there.

**2. Spending under untied grant is concentrated in a few locations.** Boipariguda alone accounts for 95.7% of untied grant planned under the Rural housing focus area — Rs 2.13 crore of Rs 2.23 crore — while holding only 2.0% of the 305 activities behind those totals. Within the "Other" tied or untied grant category, untied grant planned totals Rs 1.02 crore across 8 Gram Panchayats, with Mendarajpur taking the largest share at 40.5% (Rs 41.10 lakh) and Sharagada 17.3% (Rs 17.56 lakh). In Theme 8 – Village with Good Governance, the Untied category accounts for 88.3% of spending under the general component (Rs 1.19 crore of Rs 1.35 crore), and Untied holds 94.0% of the 67 activities behind that spending.

**3. Planning choices are broadly consistent across Gram Panchayats, with a handful of exceptions worth a look.** Code 101 accounts for the majority of untied grant planned among output types in nearly all Gram Panchayats (19/20), with Boipariguda the exception; Code 101 and Code 105 together lead in 18/20, with Boipariguda and Haldikudar showing different patterns. Theme 6 – Self-sufficient Infrastructure in Village has the highest untied grant planned in 18/20 Gram Panchayats; Boipariguda's highest is Unmapped LSDG theme, and Kalimela's is Theme 4 – Water Sufficient Village. The social composition of planned works is Mixed in most fiscal years (5/6), with a different pattern in one year. Across all social composition groups, ALL/General public and General lead in untied grant planned among the intended beneficiaries of the work, and across most districts (8/9), Maintenance and New/Fresh lead among type of work values, with Sundargarh showing a different pattern. Boipariguda appears repeatedly as an exception across these patterns, which — combined with its heavy concentration under Rural housing noted above — makes it the single Gram Panchayat most worth checking at the next review.

These figures describe the 20-Gram-Panchayat sample analysed on 2026-09-11; the patterns indicate where to direct attention, not conclusions about causes.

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

- used 19 of 19 findings, 685 words, 23 sentences, 29.8 words per sentence, 124 figures, 88% of the handed figures, 2 tries

# Receipt Activity: What the Data Shows

Across the 20-Gram-Panchayat sample, receipt vouchers total 3,911 over the period covered by the monthly money-flow records. No single Gram Panchayat dominates: Bheden leads with 12.7% (498 vouchers), followed by Itipur at 9.9% (388 vouchers), with the remaining 18 accounting for 3,025 vouchers. The same is true of cashbook money received, which totals Rs 66.48 crore across the 20 Gram Panchayats, led by Andhrua at 10.2% (Rs 6.79 crore) and Bheden at 9.2% (Rs 6.08 crore), with the remaining 18 together accounting for Rs 53.60 crore. Voucher counts broadly track each Gram Panchayat's share of overall work: Bheden holds 10.4% of the 8,529 vouchers behind these totals against 12.7% of receipt vouchers, and Andhrua holds 10.4% against 10.2% of cashbook money received.

Viewed by block, Bhubaneswar accounts for the largest share of receipt vouchers at 25.9% (1,013 vouchers), followed by Rangeilunda at 14.1% (550 vouchers). Bhubaneswar's share of vouchers (25.9%) is close to its share of the underlying work (25.0% of the 8,529 vouchers). In fiscal year 2025-2026, receipt vouchers total 565 across 16 blocks, with Rangeilunda at 28.7% (162 vouchers) and Bhubaneswar at 17.7% (100 vouchers); Rangeilunda holds 16.7% of the 1,985 vouchers behind these totals, against 28.7% of receipt vouchers. Across most fiscal years (4/6), Bhubaneswar has the highest cashbook money received among blocks, with exceptions in 2024-2025 (no clear pattern) and 2025-2026 (different pattern).

Two structural features stand out in the data. First, receipts are strongly seasonal. In fiscal year 2025-2026, 51.5% of the year's 565 receipt vouchers (291 vouchers) fall in 2026-03, with the remaining 11 months together accounting for 274. The same concentration appears in fiscal year 2023-2024, where 2024-03 accounts for 61.3% of the 573 vouchers (351 vouchers), leaving 222 across the other 11 months. Fiscal year 2020-2021 shows a similar though less extreme picture, with 2021-03 the largest month at 31.9% (260 vouchers) and 2020-12 next at 10.9% (89 vouchers). This aligns with the seasonal (12-month) pattern in both cashbook money received and receipt vouchers over calendar month across most population size bands (3/4 in each case), with the exception of Gram Panchayats of 10,000 people and above, which show a different pattern. At the individual level, Mendarajpur's 260 vouchers across 72 calendar months are likewise spread without a single dominant month, led by 2025-03 at 27.7% (72 vouchers) and 2026-03 at 21.2% (55 vouchers). Second, both cashbook money received and the mean receipt amount are increasing over several measures across most time-unit values (2/3 in each case), with fiscal year being the exception showing no clear pattern.

Annual volumes move within a fairly narrow band: 816 receipt vouchers in fiscal year 2020-2021, 776 in 2021-2022 (largest Gram Panchayat: Barimunda at 16.0%, 124 vouchers; then Bheden at 13.9%, 108 vouchers), 626 in 2022-2023 (Andhrua at 15.0%, 94 vouchers; Kalimela at 14.9%, 93 vouchers), 573 in 2023-2024, 555 in 2024-2025 (Mendarajpur at 14.1%, 78 vouchers; Biswamathpur at 13.5%, 75 vouchers), and 565 in 2025-2026. In each year the distribution across Gram Panchayats is even, without one standing out. Volumes also broadly reflect workload: Mendarajpur holds 8.9% of the 1,443 vouchers behind the 2024-2025 totals against 14.1% of receipt vouchers, and Barimunda holds 10.5% of the 1,318 vouchers behind the 2021-2022 totals against 16.0% of receipt vouchers.

Population size matters for levels: across all fiscal years, the 2,500 to 5,000 people and 5,000 to 10,000 people bands lead in both cashbook money received and receipt vouchers.

One concentration worth noting for reconciliation: within district Bargarh, receipt vouchers total 725 across 4 Gram Panchayats, of which Bheden alone accounts for 68.7% (498 vouchers), with the remaining 3 together at 227; Bheden holds 57.2% of the 1,546 vouchers behind these totals, against 68.7% of receipt vouchers.

**What this suggests for attention:** receipts in this sample are heavily bunched into the closing month of fiscal years, particularly 2024-03 and 2026-03. The data cannot say why this bunching occurs, but it is a pattern officials may wish to examine when reviewing year-end records, alongside the Bargarh concentration around Bheden and the block-level concentration in Bhubaneswar and Rangeilunda.

### MEA-08 - Any pattern in payments?

- used 14 of 14 findings, 508 words, 16 sentences, 31.8 words per sentence, 68 figures, 84% of the handed figures, 2 tries

**Payments: a clear seasonal rhythm, concentrated in March, but not everywhere**

The most consistent pattern in the sample is seasonality: payments follow a twelve-month cycle that repeats across most cuts of the data. Cashbook money paid out shows a seasonal pattern (PERIOD_12) over calendar month across most population size bands (3/4), with the exception of Gram Panchayats of 10,000 people and above, which show a different pattern. The same seasonality appears across most social composition groups (2/3), with SC-majority Gram Panchayats showing no clear pattern in cashbook money paid out and a different pattern in payment vouchers. Payment vouchers likewise show a seasonal pattern (PERIOD_12) across most time unit values (2/3), with fiscal year as the exception, where no clear pattern emerges; cashbook money paid out behaves the same way, as does payment_amount_mean.

The seasonal peak sits in March. Spending linked to a planned activity totals Rs 24.00 crore across 72 calendar months, with the largest month being 2025-03 at 4.4% (Rs 1.05 crore), followed by 2026-03 at 4.2% (Rs 99.60 lakh). Payment vouchers follow the same shape at scale: 8,529 vouchers across 72 months, peaking at 2026-03 with 5.8% (493 vouchers) and 2025-03 with 5.1% (436 vouchers). Total cashbook money paid out across the sample is Rs 68.58 crore over 72 months, with the largest month 2022-03 at 6.6% (Rs 4.49 crore) and 2026-03 at 5.9% (Rs 4.02 crore). This March concentration is also visible at local level: in block Rangeilunda, payment vouchers total 945 across 72 months, with 2026-03 the largest at 19.5% (184 vouchers) and 2025-03 next at 18.6% (176 vouchers), and in Gram Panchayat Mendarajpur, cashbook money paid out totals Rs 3.44 crore with 2026-03 the largest at 18.5% (Rs 63.42 lakh) and 2025-03 next at 14.8% (Rs 50.85 lakh).

Alongside the seasonal rhythm, payment voucher volumes are increasing over time across most time unit values (2/3), again with fiscal year the exception showing no clear pattern.

Not every Gram Panchayat fits the March mould, and the outliers may be worth a look at the next review. In Gram Panchayat Andhrua, the 884 payment vouchers spread across 72 months peak instead at 2025-07 with 15.2% (134 vouchers), with 2025-03 second at 7.0% (62 vouchers). Andhrua is also the sample's largest spender: Rs 68.58 crore of cashbook money paid out is spread across 20 Gram Panchayats, with Andhrua the largest at 10.0% (Rs 6.89 crore), followed by Sharagada at 9.2% (Rs 6.34 crore). Andhrua holds 10.4% of the 8,529 vouchers behind these totals against 10.0% of cashbook money paid out, and a group's total grows with how much of the work it holds.

In short: payments in this sample move in an annual cycle peaking around March at every level from the sample down to individual Gram Panchayats and one block, with growing voucher volumes — but the cycle is weaker or absent in fiscal-year view, in SC-majority Gram Panchayats, in the largest Gram Panchayats, and in Andhrua's voucher timing. These figures describe the 20-Gram-Panchayat sample only and cannot tell us why these patterns occur.

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 395 words, 15 sentences, 26.3 words per sentence, 50 figures, 60% of the handed figures, 2 tries

On administrative approval, the sample shows a few consistent patterns worth noting.

**Who approves:** Across all fiscal years, the Sarpanch is the sanctioning authority behind the majority of activities with administrative approval. This holds across most LSDG themes (6 of 7), with the exception of Theme 1 - Poverty Free and Enhanced Livelihoods Village, where no clear pattern appears.

**Where approvals sit:** Across most districts (7 of 9), output type Code 101 and Code 105 lead in activities with administrative approval; Code 101 also accounts for the majority of such activities in nearly all Gram Panchayats (19 of 20), except Chikilli. In Sundargarh and Malkangiri, Code 101 pairs with Code 104 instead. By focus area, Drinking water and Sanitation lead in activities with administrative approval across all fiscal years, and the XV Finance Commission accounts for the majority of approved activities in most fiscal years (5 of 6), except 2024-2025.

**Status and concentration:** In most Gram Panchayats (17 of 20), WORK ONGOING is the dominant status among approved activities; Boipariguda, Chikilli and Laxmipur show no clear pattern here. Within Theme 8 - Village with Good Governance, the 67 approved activities are tightly clustered: 100.0% fall under Public Works, 79.1% under the GP Office Infrastructure focus area, 77.6% under the General "who the work is for" category, and 94.0% under the Untied grant. These approvals sit within a much larger base of 1,748 activities behind those totals. Laxmipur block alone holds 31.3% of the Theme 8 approved activities (21 of 67).

**Smaller and mixed pictures:** Chikilli records the lowest number of approved activities among Gram Panchayats in most fiscal years (5 of 6), with 2023-2024 the exception. Output type Code 110 shows only 2 approved activities across the 20 sample Gram Panchayats, split between Boipariguda and Kalimela at 1 each; Code 105 shows 558, spread without one Gram Panchayat standing out — Sharagada leads with 11.1% (62) and Boipariguda 9.9% (55). Approvals overall total 2,101 records across two distance bands, with the Near band accounting for 68.9% (1,448 records). Finally, average administrative approval records per Gram Panchayat-year peak at 2024-2025 in most social composition groups (2 of 3), with the Mixed group showing no clear pattern.

These are patterns in the 20-Gram-Panchayat sample as of 2026-09-11, offered as pointers for where to ask questions or reconcile records — the data does not establish causes behind them.

### MEA-10 - What has been found about training?

- used 16 of 17 findings, 460 words, 18 sentences, 25.6 words per sentence, 45 figures, 46% of the handed figures, 1 tries

# What the Training Data Shows — Summary for Review

Across the 20-Gram-Panchayat sample, the picture on training activity is one of heavy concentration — in particular places, years, and programme categories — rather than broad, even coverage.

## Where trainees are recorded

Under Theme 8 (Village with Good Governance), 19,519 people have been trained across 6 fiscal years, but 2023-2024 alone accounts for 58.7% (11,462 people). Geographically, this theme's training is dominated by a single district: Bargarh accounts for 73.9% of all trainees (14,415 people), against only 20.5% of the 1,748 activities. Within Theme 4 (Water Sufficient Village), the concentration is sharper still — Dadhapatna accounts for 99.4% of its 1,207 trainees.

Costed training (23,681 people) is led by Theme 3 (Child Friendly Village) with 57.7% of trainees, while costless training (1,03,907 people) is spread more evenly across themes, with Theme 3 (35.5%) and Theme 6 (33.5%) the largest. Within Theme 6, Health is the leading focus area with 51.5% of its 38,347 trainees. At the Gram Panchayat level, costless trainees are spread across GPs without one dominating — Bandhpali (26.9%) and Bheden (16.5%) are the largest; costed trainees are similarly spread, led by Hirlipali (19.9%) and Chikilli (18.2%).

## Patterns that hold consistently

Some findings hold uniformly across the sample and may indicate classification practice rather than local variation. Theme 3 (Child Friendly Village) has the highest trainee count across all social composition groups, as do ALL/General public under "who the work is for" and Women and child development among focus areas. In most GPs (17 of 20), Activity Approved accounts for the majority of trainees by activity status, with Barimunda, Boipariguda, and Laxmipur showing no clear pattern.

## Recording gaps worth noting

Two data-quality issues stand out. First, in Theme 8, 1,681 rows carry no scheme on file — the 19,512 trainees in these unrecorded rows represent essentially the entire total (only 7 people are attributed to any of the five recorded schemes). Second, within Theme 3, all 50,577 trainees sit in 996 rows with no fund component recorded. Similarly, under Gram Panchayat sanctioning authority, all 152 trainees fall under "Technical training and vocational education," with the remaining 13 focus areas recording 0 people; Theme 8's trainees likewise fall almost entirely under the "Poverty allevation programme" focus area.

## Suggested points of attention

- **Reconcile the heavy single-year and single-district concentration** in Theme 8 training, and the near-total concentration of Theme 4 trainees in Dadhapatna.
- **Check the missing scheme and fund-component fields** in the affected records — these gaps make it difficult to attribute training to specific programmes.
- **Note the naming inconsistency** ("Poverty allevation programme") in focus-area labelling.

These are associations in the recorded data; the sample cannot support conclusions about why these concentrations exist.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 648 words, 21 sentences, 30.9 words per sentence, 76 figures, 100% of the handed figures, 2 tries

XV Finance Commission implementation in this 20-Gram-Panchayat sample shows a broad and even pattern of underspending against plan, rather than problems concentrated in a few GPs. Spending measured against plan falls Rs 3.61 crore below plan in total, and this gap is spread across the Gram Panchayats without one standing out. The largest gap is at Sharagada, at 18.7% (Rs 67.77 lakh below plan), followed by Dutimendi at 11.0% (Rs 39.63 lakh below plan); the remaining 17 GPs together account for Rs 2.54 crore below plan. Sharagada's share of the gap is disproportionate to its workload: it holds 4.7% of the 1,502 activities behind these totals, against 18.7% of the spending gap, and as a ratio its gap is 68.4%. This makes Sharagada the clearest single case for record reconciliation and review, though the aggregate shortfall extends well beyond it.

The underspending is not confined to a single year. Across most fiscal years (5/6), XV Finance Commission has the lowest spending measured against plan among scheme values, with 2024-2025 as the exception where no clear pattern appears. Officials may therefore want to treat this as a persistent feature of the scheme in this sample rather than a one-off deviation.

Activity planning is also spread evenly rather than concentrated: 1,502 activities are planned in total, with Kalimela the largest at 8.3% (125 activities), then Laxmipur at 7.3% (109 activities), and the remaining 17 GPs together accounting for 1,268 activities. Very few activities remain in the approval stage — only 9 in total, with Bandhpali at 33.3% (3 activities) and Haldikudar at 22.2% (2 activities), the remaining 17 GPs accounting for 4 activities. Bandhpali holds 4.1% of the 1,502 activities behind these totals, against 33.3% of activities under approval, which may point to a small local approval bottleneck worth a check, though the absolute numbers are small.

Financial flows through the pipeline are largely aligned, and no GP stands out. Planned cost totals Rs 19.83 crore, with Sharagada at 10.8% (Rs 2.15 crore) and Kalimela at 7.1% (Rs 1.40 crore), the remaining 17 GPs together accounting for Rs 16.28 crore. Sanctioned amount is nearly identical at Rs 19.80 crore, with Sharagada at 10.8% (Rs 2.15 crore) and Kalimela at 7.0% (Rs 1.39 crore), the remaining 17 GPs together accounting for Rs 16.26 crore. Actual spending on the general component totals Rs 19.51 crore, with Sharagada at 11.0% (Rs 2.15 crore) and Kalimela at 7.1% (Rs 1.38 crore), the remaining 17 GPs together accounting for Rs 15.98 crore. Sharagada holds 4.7% of the 1,502 activities behind these totals, against 10.8% of planned cost, 10.8% of sanctioned amount, and 11.0% of general-component spending — its share of money flows is larger than its share of activities, which is consistent with its outsized spending gap and warrants a closer look at what its activities cost. Tied-grant planning totals Rs 10.91 crore, with Sharagada at 10.3% (Rs 1.13 crore) and Biswamathpur at 7.6% (Rs 82.71 lakh), the remaining 17 GPs together accounting for Rs 8.96 crore; Sharagada holds 4.7% of the 1,502 activities behind these totals, against 10.3% of tied grant planned.

One GP-level detail: in Govindapur, ongoing activities total 69 across 3 scheme values, and XV Finance Commission accounts for 72.5% of them (50 activities), with the remaining 2 schemes together accounting for 19 activities; 470 rows carry no scheme on file and account for 0 activities. This recording gap — rows with no scheme on file — may be worth checking when reviewing GP-level records.

Overall, the picture is one of a scheme implemented broadly and evenly across the sample, with approvals essentially complete and sanctions tracking plans closely, but with a persistent, widely spread shortfall in spending against plan, most visible at Sharagada. The data does not indicate why spending falls below plan, so follow-up should focus on reconciling records and querying the GPs concerned rather than assuming any particular cause.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 519 words, 19 sentences, 27.3 words per sentence, 42 figures, 83% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

**Drinking water and the money: what the sample shows**

On the question of whether drinking water is getting its share of the money, the sample of 20 Gram Panchayats points in a consistent direction: drinking water dominates planning and spending under Theme 4 – Water Sufficient Village, but actual expenditure is falling well short of what was planned.

Drinking water accounts for the overwhelming share of resources at every stage. Of Rs 20.09 crore in planned cost, drinking water makes up 86.6% (Rs 17.40 crore), with Water Conservation at Rs 2.69 crore. Of tied grant planned totals of Rs 8.45 crore, drinking water takes 99.6% (Rs 8.42 crore), and of untied grant planned totals of Rs 11.63 crore it takes 77.2% (Rs 8.98 crore), with Water Conservation at Rs 2.65 crore. Sanctioned amounts follow the same pattern: of Rs 8.05 crore, drinking water accounts for 95.7% (Rs 7.70 crore), and of spending (general component) of Rs 8.27 crore, it accounts for 95.8% (Rs 7.92 crore). These figures cover 1,575 activities, of which drinking water holds 87.7%.

The gap emerges when spending is measured against plan. Theme 4 spending is Rs 13.11 crore below plan in total, with drinking water accounting for Rs 10.69 crore of that shortfall — 81.5% of the amount, but only 38.6% as a ratio. Against sanctions, the shortfall is smaller: Rs 1.39 crore in total, of which drinking water accounts for Rs 1.31 crore, or 94.1% of the amount and 83.0% as a ratio. The pattern is confirmed more broadly: across all social composition groups, Drinking water and Sanitation record the lowest spending measured against plan among focus areas, even though Drinking water has the highest voucher-linked spending among focus areas and Drinking water and Sanitation lead in tied grant planned in 19 of 20 Gram Panchayats (the exception is Bheden, where Roads and Sanitation lead).

The spending shortfall against plan is spread rather than concentrated in one place. Within drinking water, Kalimela accounts for the largest share at 29.3% (Rs 3.13 crore below plan), followed by Boipariguda at 11.8% (Rs 1.26 crore), with the remaining Gram Panchayats together accounting for Rs 6.30 crore below plan. As a ratio rather than an amount, Kalimela is 16.3%.

A further signal: Drinking water and Sanitation lead in voucher-linked spending among focus areas in 5 of 6 fiscal years, with 2025-2026 showing a different pattern.

**What this suggests for attention.** Drinking water is clearly prioritised in planning, sanctioning and voucher-linked spending, but recorded expenditure lags planned amounts substantially. The shortfall relative to sanctions is much smaller than the shortfall relative to plans, so the point to probe at reviews is whether plans are realistic or whether execution is slipping between planning and payment. The spread of the below-plan amount across most Gram Panchayats suggests this is a pattern to examine across the block rather than in a single location, though Kalimela and Boipariguda merit the earliest reconciliation of plan, sanction and payment records. Note that this is a 20-Gram-Panchayat sample; percentages describe the sample, not the state. The data cannot support causal claims about why the gaps exist.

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

- used 13 of 13 findings, 539 words, 15 sentences, 35.9 words per sentence, 62 figures, 54% of the handed figures, 2 tries

Across the 20-Gram-Panchayat sample, spending is running below plan in every cut examined, and the shortfall is spread rather than concentrated in most cases.

The largest single gap is in costed activities: Rs 51.96 crore below plan across the 20 Gram Panchayats, with no one Gram Panchayat standing out — the largest is Biswamathpur at 13.9% (Rs 7.23 crore below plan), followed by Kalimela at 11.3% (Rs 5.90 crore below plan), and the remaining 18 together account for Rs 38.84 crore below plan. The same two Gram Panchayats appear repeatedly: Biswamathpur and Kalimela are also the largest contributors to the shortfall in approved activities (Rs 41.61 crore below plan, with Biswamathpur at 16.2% and Kalimela at 13.1%) and in New/Fresh works (Rs 34.36 crore below plan, with Biswamathpur at 15.8% and Kalimela at 11.5%). These figures describe work that is approved but not yet fully spent against plan, and nearly every Gram Panchayat (18 of 20) shows Activity Approved as the status with the lowest spending measured against plan, with Boipariguda and Laxmipur as the exceptions where no clear pattern holds. Ongoing works add a further Rs 4.24 crore below plan, again spread across Gram Panchayats — Dutimendi is largest at 13.4% (Rs 56.88 lakh below plan), then Mendarajpur at 8.9% (Rs 37.50 lakh below plan).

By LSDG theme, the largest shortfall is in Theme 6 - Self-sufficient Infrastructure in Village at Rs 20.13 crore below plan across 16 blocks, with Sheragada largest at 16.7% (Rs 3.36 crore below plan) and Rangeilunda next at 15.4% (Rs 3.11 crore below plan). A striking feature of this theme is that 91.9% of its shortfall (Rs 18.51 crore) sits under activities with no scheme recorded on file — 4,036 rows carry no scheme. Theme 4 - Water Sufficient Village shows Rs 13.11 crore below plan, with Kalimela largest at 25.5% (Rs 3.34 crore below plan). Theme 5 - Clean and Green Village shows Rs 8.62 crore below plan, with Ganjam largest at 36.8% (Rs 3.17 crore below plan). Theme 3 - Child Friendly Village shows Rs 2.67 crore below plan, concentrated: Ganjam accounts for 63.8% of it (Rs 1.71 crore below plan). Theme 8 - Village with Good Governance shows Rs 2.41 crore below plan, with Bargarh largest at 35.0% (Rs 84.50 lakh below plan) and Ganjam next at 20.4% (Rs 49.35 lakh below plan). At district level, Bargarh and Ganjam are lowest in spending measured against plan for most themes (6 of 7), with the exception of Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest.

One concentration stands out in rural housing: Rs 2.23 crore below plan across the 20 Gram Panchayats, with Boipariguda accounting for 95.7% of it (Rs 2.13 crore below plan), while the remaining 19 together account for Rs 9.50 lakh below plan.

For follow-up, the records most worth questioning are: Boipariguda's housing plans and payments; the missing scheme entries behind Theme 6's shortfall, which should be reconciled before the gap can be interpreted; Ganjam's Theme 3 and Theme 5 plans; and the status of approved-but-underspent activities, particularly in Biswamathpur and Kalimela. None of these figures establish why spending lags plan; they identify where records and execution status merit checking at the next review.

### T02 - How is Chikilli doing?

- used 6 of 8 findings, 691 words, 23 sentences, 30.0 words per sentence, 84 figures, 33% of the handed figures, 2 tries
- place facts used (35 of 65): A1, A3, A5, A6, A7, A4, F1, F2, H1, B, B, B, B, B, A2, E1, E2, E3, E5, E4, C, C, C, C, C, C, C, C, H2, G1, G3, I1, I2, H3, H4

# Chikilli Gram Panchayat: Where It Stands

**Planning scale is large, but delivery is well short of it.** Chikilli has 640 planned activities — the 9th most of 20 Gram Panchayats, above the middle value of 602.5 — with a planned cost of Rs 5.51 crore, the 6th highest against a middle value of Rs 3.10 crore. Actual spending is Rs 1.39 crore, the 9th highest against a middle of Rs 1.28 crore, which works out to 25.2% of plan — the 6th lowest, against a middle of 42.0%. The gap between plan and spending is Rs 4.12 crore. Nothing has been sanctioned on record, and no activity has an administrative or technical approval on file — though a missing record is not the same as an unapproved activity. Notably, 71 activities have an approval cost recorded with no approval record behind it, which suggests the approval paperwork exists somewhere but is not reflected in the system.

**The plan has grown while execution has slowed.** The earlier years show a different picture: in 2022-2023, spending reached 76.2% of that year's plan, and in 2021-2022, 43.0%. From 2023-2024 onward, planning volume jumped — 231 activities that year (119 with no cost), then 185 (99 with no cost) and 152 (111 with no cost) — while spending against plan fell to 23.7%, 16.2% and 12.0% respectively in those three years. Overall, 329 of the 640 activities — 51.4% — carry no cost at all, so a large part of the recent plan is uncosted as well as unexecuted. The gap is spread across years without one dominating; the largest single-year shortfall is 2024-2025 at Rs 1.38 crore below plan.

**Work status is the weakest link.** Only 65 works are marked ongoing — the fewest of 20 Gram Panchayats, against a middle of 95.5 — and no works are marked completed. Of the spending recorded under the general component, 93.1% (Rs 1.52 crore) sits on ongoing works. Twenty-five works are marked abandoned, with Rs 46.72 lakh planned on them, 13 of them planned in 2021-2022. Separately, 35 works planned in 2022-2023 or earlier are still marked ongoing, with 84.1% of their planned cost (Rs 70.25 lakh of Rs 83.53 lakh) already spent — these old works are consuming most of their budget without closure. No activities have photo evidence on record.

**Where the money has and hasn't gone.** The unspent plan is spread across focus areas rather than concentrated in one: the largest shortfalls are Maintenance of community system (Rs 98.63 lakh below plan) and Roads (Rs 74.02 lakh below plan). Several sectors have substantial plans with nothing spent at all: Health (80 activities, Rs 31.80 lakh), Women and child development (65 activities, Rs 13.51 lakh), Poverty alleviation programme (40 activities, Rs 12.02 lakh), Agriculture (29 activities, Rs 10.00 lakh), and Land improvement (12 activities, Rs 14.54 lakh). By contrast, Sanitation (Rs 24.98 lakh spent of Rs 62.74 lakh planned), Drinking water (Rs 26.44 lakh of Rs 57.25 lakh) and Maintenance of community system (Rs 28.28 lakh of Rs 1.27 crore) show some delivery.

**Theme concentration and records to reconcile.** Nearly six-tenths of planned cost — Rs 3.27 crore, 59.5% — sits under Theme 6, Self-sufficient Infrastructure in Village, which also accounts for 63.4% (Rs 2.61 crore) of the total shortfall against plan. Sixty-five activities with Rs 50.00 lakh of planned cost have no LSDG theme mapped. The cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out, and 50.1% of payments are linked to a planned activity — the 8th highest of 20, above the middle of 42.2%. The GP's self-reported profile (population 5,896; 1,653 households) also reports 1,752 household toilets and 1,752 tap connections against those 1,653 households — figures that are unverified and worth checking at the next review.

**What this suggests for attention:** reconcile the cashbook against payments and plan records, close out or formally resolve the 35 old ongoing works and 25 abandoned works, and ask why the plan tripled in recent years while approvals, sanctions and completion records stayed absent. The data shows these gaps exist; the reasons will need to come from the GP itself.

### T03 - Where is money planned but not spent?

- used 19 of 20 findings, 641 words, 21 sentences, 30.5 words per sentence, 86 figures, 49% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

**Where money is planned but not spent — sample of 20 Gram Panchayats, analysed 2026-09-11**

Two patterns stand out in this sample. First, some of the largest planning-to-spending gaps are heavily concentrated in a few locations and categories. Second, a large share of unspent plan value sits in works recorded as "Uncategorised" or as "work abandoned," which points to records in need of reconciliation.

**Concentration in a few GPs.** Boipariguda alone accounts for a large slice of the rural housing gap: total spending against plan in that focus area is Rs 2.23 crore below plan across the 20 GPs, and Boipariguda contributes 95.7% of it (Rs 2.13 crore), while the remaining 19 GPs together account for Rs 9.50 lakh. Within Boipariguda itself, the overall gap is Rs 4.75 crore below plan, of which Rural housing contributes 44.9% (Rs 2.13 crore) and Drinking water 26.5% (Rs 1.26 crore). Boipariguda also appears in the water theme: Theme 4 - Water Sufficient Village shows Rs 13.11 crore below plan, with Kalimela the largest at 25.5% (Rs 3.34 crore) and Boipariguda next at 10.1% (Rs 1.32 crore). Kalimela also leads the water asset category, where Water Sources & Structures nets to Rs 4.34 crore below plan, with Kalimela's Rs 1.52 crore below plan the largest single contribution, 34.7% of the Rs 4.39 crore moving in total. Kalimela and Bheden also top the gap where office internet and computer status is "Not ready" — Rs 27.80 crore below plan, with Kalimela at 21.2% (Rs 5.90 crore) and Bheden at 20.1% (Rs 5.60 crore).

**Concentration by theme and asset category.** Theme 3 - Child Friendly Village shows Rs 2.67 crore below plan, concentrated by block and district: Rangeilunda block accounts for 50.3% (Rs 1.34 crore) and Ganjam district for 63.8% (Rs 1.71 crore); among GPs, Biswamathpur is largest at 38.7% (Rs 1.04 crore) followed by Bheden at 13.1% (Rs 35.09 lakh). Biswamathpur also dominates the Recreational Facilities category, accounting for 53.6% of its Rs 2.90 crore gap (Rs 1.55 crore). Within Theme 8 - Village with Good Governance, Rs 2.41 crore below plan is concentrated in Buildings, which holds 68.6% of it (Rs 1.66 crore). The Buildings category across GPs shows Rs 6.06 crore below plan, with Bheden largest at 15.1% (Rs 91.44 lakh) and Chikilli next at 13.2% (Rs 79.87 lakh). Roads show Rs 4.74 crore below plan, led by Govindapur at 18.5% (Rs 87.72 lakh) and Chikilli at 15.6% (Rs 74.02 lakh).

**Uncategorised spending.** The single largest asset-category gap is "Uncategorised," at Rs 18.60 crore below plan, with Sharagada largest at 18.7% (Rs 3.49 crore) and Boipariguda next at 16.8% (Rs 3.13 crore). The same category dominates within several individual GPs: it accounts for 50.1% of Andhrua's Rs 1.02 crore gap (Rs 51.17 lakh); 32.8% of Barimunda's Rs 69.45 lakh gap (Rs 22.81 lakh); 31.5% of Dutimendi's Rs 2.90 crore gap (Rs 91.35 lakh); and 37.3% of Bheden's Rs 5.60 crore gap (Rs 2.09 crore). In Bandhpali, where the total gap is Rs 1.94 crore, Uncategorised is the largest at 17.9% (Rs 34.71 lakh). In Mendarajpur, whose gap is Rs 1.88 crore, the largest categories are Buildings at 16.5% (Rs 31.04 lakh) and Irrigation Sources at 16.0% (Rs 30.00 lakh).

**Abandoned works.** Activity status "WORK ABANDONED" shows Rs 5.64 crore below plan, with Sharagada largest at 21.1% (Rs 1.19 crore) and Bheden next at 15.6% (Rs 87.81 lakh). Sharagada thus appears twice — both as the largest Uncategorised gap and as the largest abandoned-work gap — worth confirming at the next review.

In short: unspent plan value in this sample clusters in a handful of GPs (Boipariguda, Kalimela, Biswamathpur, Bheden, Sharagada), in housing and water, in Child Friendly Village planning in Ganjam district and Rangeilunda block, and disproportionately in "Uncategorised" records and abandoned works. These are the places to ask questions and reconcile records first.

What the officer sees instead:

```
- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 38.7% (Rs 1.04 crore below plan), then Bheden at 13.1% (Rs 35.09 lakh below plan). The remaining 18 together account for Rs 1.29 crore below plan. For size: Biswamathpur holds 7.3% of the 1,041 activities behind these totals, against 38.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 6.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 asset category values. It is concentrated: Buildings accounts for 68.6% of it (Rs 1.66 crore below plan). The remaining 4 together account for Rs 75.69 lakh below plan. For size: Buildings holds 7.2% of the 1,748 activities behind these totals, against 68.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 37.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Uncategorised, spending measured against plan totals Rs 18.60 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 18.7% (Rs 3.49 crore below plan), then Boipariguda at 16.8% (Rs 3.13 crore below plan). The remaining 18 together account for Rs 11.98 crore below plan. For size: Sharagada holds 9.5% of the 8,439 activities behind these totals, against 18.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 1.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 16 blocks. It is concentrated: Rangeilunda accounts for 50.3% of it (Rs 1.34 crore below plan). The remaining 15 together account for Rs 1.33 crore below plan. For size: Rangeilunda holds 18.5% of the 1,041 activities behind these totals, against 50.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rangeilunda is 8.7%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Buildings, spending measured against plan totals Rs 6.06 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 15.1% (Rs 91.44 lakh below plan), then Chikilli at 13.2% (Rs 79.87 lakh below plan). The remaining 18 together account for Rs 4.34 crore below plan. For size: Bheden holds 5.8% of the 701 activities behind these totals, against 15.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bheden is 18.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Bandhpali, spending measured against plan totals Rs 1.94 crore below plan across 21 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 17.9% (Rs 34.71 lakh below plan), then Water Sources & Structures at 16.8% (Rs 32.65 lakh below plan). The remaining 19 together account for Rs 1.27 crore below plan. For size: Uncategorised holds 79.1% of the 729 activities behind these totals, against 17.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 11.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Barimunda, spending measured against plan totals Rs 69.45 lakh below plan across 21 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 32.8% (Rs 22.81 lakh below plan), then Roads, Bridges & Culverts at 12.5% (Rs 8.66 lakh below plan). The remaining 19 together account for Rs 37.98 lakh below plan. For size: Uncategorised holds 52.9% of the 429 activities behind these totals, against 32.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 46.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending measured against plan totals Rs 4.75 crore below plan across 22 focus area values. It is spread across them without one standing out: the largest is Rural housing at 44.9% (Rs 2.13 crore below plan), then Drinking water at 26.5% (Rs 1.26 crore below plan). The remaining 20 together account for Rs 1.35 crore below plan. For size: Rural housing holds 0.9% of the 647 activities behind these totals, against 44.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rural housing is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Dutimendi, spending measured against plan totals Rs 2.90 crore below plan across 18 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 31.5% (Rs 91.35 lakh below plan), then Water Sources & Structures at 14.1% (Rs 41.00 lakh below plan). The remaining 16 together account for Rs 1.58 crore below plan. For size: Uncategorised holds 53.2% of the 573 activities behind these totals, against 31.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 0.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Recreational Facilities, spending measured against plan totals Rs 2.90 crore below plan across 20 Gram Panchayats. It is concentrated: Biswamathpur accounts for 53.6% of it (Rs 1.55 crore below plan). The remaining 19 together account for Rs 1.35 crore below plan. For size: Biswamathpur holds 12.2% of the 139 activities behind these totals, against 53.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 7.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within office internet and computer Not ready, spending measured against plan totals Rs 27.80 crore below plan across 10 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 21.2% (Rs 5.90 crore below plan), then Bheden at 20.1% (Rs 5.60 crore below plan). The remaining 8 together account for Rs 16.30 crore below plan. For size: Kalimela holds 13.3% of the 6,392 activities behind these totals, against 21.2% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 23.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Roads, spending measured against plan totals Rs 4.74 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 18.5% (Rs 87.72 lakh below plan), then Chikilli at 15.6% (Rs 74.02 lakh below plan). The remaining 18 together account for Rs 3.12 crore below plan. For size: Govindapur holds 8.6% of the 339 activities behind these totals, against 18.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Govindapur is 18.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 9 districts. It is concentrated: Ganjam accounts for 63.8% of it (Rs 1.71 crore below plan). The remaining 8 together account for Rs 96.92 lakh below plan. For size: Ganjam holds 28.6% of the 1,041 activities behind these totals, against 63.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Ganjam is 9.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Andhrua, spending measured against plan totals Rs 1.02 crore below plan across 21 asset category values. It is concentrated: Uncategorised accounts for 50.1% of it (Rs 51.17 lakh below plan). The remaining 20 together account for Rs 50.88 lakh below plan. For size: Uncategorised holds 58.2% of the 493 activities behind these totals, against 50.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 17.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending measured against plan totals Rs 1.88 crore below plan across 21 asset category values. It is spread across them without one standing out: the largest is Buildings at 16.5% (Rs 31.04 lakh below plan), then Irrigation Sources at 16.0% (Rs 30.00 lakh below plan). The remaining 19 together account for Rs 1.27 crore below plan. For size: Buildings holds 5.9% of the 623 activities behind these totals, against 16.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 54.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Boipariguda at 10.1% (Rs 1.32 crore below plan). The remaining 18 together account for Rs 8.45 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Bheden, spending measured against plan totals Rs 5.60 crore below plan across 24 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 37.3% (Rs 2.09 crore below plan), then Buildings at 16.3% (Rs 91.44 lakh below plan). The remaining 22 together account for Rs 2.59 crore below plan. For size: Uncategorised holds 69.9% of the 838 activities behind these totals, against 37.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 3.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Water Sources & Structures, spending measured against plan nets to Rs 4.34 crore below plan across 20 Gram Panchayats. This measure is signed: a positive figure is spending above plan and a negative figure is spending below plan. The parts run in both directions, so this net figure is not a size: 1 of them add Rs 2.32 lakh and 19 subtract Rs 4.36 crore. The largest single contribution is Kalimela at Rs 1.52 crore below plan, which is 34.7% of the Rs 4.39 crore moving in total. For size: Kalimela holds 20.3% of the 449 activities behind these totals, against 34.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity status WORK ABANDONED, spending measured against plan totals Rs 5.64 crore below plan across 18 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 21.1% (Rs 1.19 crore below plan), then Bheden at 15.6% (Rs 87.81 lakh below plan). The remaining 16 together account for Rs 3.57 crore below plan. For size: Sharagada holds 4.5% of the 420 activities behind these totals, against 21.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T04 - How is Barpali block doing?

- used 5 of 8 findings, 636 words, 26 sentences, 24.5 words per sentence, 77 figures, 42% of the handed figures, 1 tries
- place facts used (26 of 62): A1, A2, A3, A4, A5, A6, A7, E1, E2, E5, E3, F1, F2, D, DS, DS, G1, G3, E4, C, C, C, C, C, C, H2

# Barpali Block: Assessment

Barpali is one of the more active blocks in the sample, but its records raise questions about plan quality and completion tracking.

**Scale and spending position.** The block has 1,447 planned activities — the most of 16 blocks, well above the middle value of 712. However, 1,067 of these (73.7%) have no cost attached. Its planned cost of Rs 5.49 crore ranks 8th of 16 blocks, while sanctions (Rs 2.96 crore, 3rd highest) and spending (Rs 2.64 crore, 3rd highest) are both near the top of the range. Spending is 48.1% of plan, above the median of 36.6%, leaving Rs 2.85 crore below plan.

The gap is not concentrated in one place or period. Bandhpali accounts for 68.2% of the shortfall (Rs 1.94 crore below plan), reflecting its larger share of planned cost, while Bhatigaon is Rs 90.49 lakh below plan. Across fiscal years, the shortfall is spread without any single year dominating: 2025-2026 holds Rs 80.35 lakh below plan and 2023-2024 Rs 62.62 lakh, with the remaining four years together accounting for Rs 1.42 crore.

**Works status is the main concern.** 171 works are marked ongoing — the 3rd most of 16 blocks — and not a single work is marked completed. Of the ongoing works, 76 were planned in 2022-2023 or earlier and have already absorbed Rs 1.30 crore of their Rs 1.41 crore planned cost (92.0%) without being closed out. A further 40 works are marked abandoned, with Rs 79.58 lakh planned on them, 19 of them planned in 2022-2023. These are consistent with records that may not be updated rather than a true picture on the ground, but they are worth reconciling at the next review. The ongoing works are split evenly between the two Gram Panchayats — Bhatigaon 88, Bandhpali 83.

**Approvals and documentation.** Only 180 of 1,447 activities (12.4%) have an administrative approval on file — though this is still the 3rd most of 16 blocks, and a missing record does not mean an activity is unapproved. 176 activities have a technical approval. Approvals that do exist come from the BDO (111), Sarpanch (50) and Engineer (19), with Rs 2.09 crore sanctioned under the XV Finance Commission and Rs 87.55 lakh under the 5th State Finance Commission.

**Financial records.** The cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out. Notably, 80.4% of payments are linked to a planned activity — the highest of 16 blocks, against a median of 46.5% — suggesting relatively good linkage between spending and the plan. Photo evidence is also strong: 147 activities have photo evidence (417 uploads), the 4th most of 16 blocks.

**Where the money goes.** Drinking water (Rs 1.72 crore planned, Rs 73.46 lakh spent) and sanitation (Rs 1.10 crore planned, Rs 45.81 lakh spent) dominate by value. By theme, spending is spread without any one theme standing out: Theme 6 (Self-sufficient Infrastructure) leads at Rs 99.22 lakh, followed by Theme 4 (Water Sufficient Village) at Rs 91.57 lakh. Several sectors have activities but no spending at all — including land improvement (73 activities, Rs 9.23 lakh planned) and a set of sectors such as poverty alleviation (186 activities), rural housing (125) and agriculture (24) where no cost has been recorded. 173 activities also have no LSDG theme mapped, with Rs 28.96 lakh of planned cost.

**Summary for attention.** Barpali plans and spends heavily but leaves most of its plan unspent (Rs 2.85 crore). The most actionable items are (a) the absence of any completed works despite 92.0% spend on 76 long-running works, (b) the large share of activities with no cost attached, and (c) the abandoned works carrying Rs 79.58 lakh of planned cost. Records reconciliation at the block level, particularly on work completion status, should be the first step before drawing conclusions about performance.

### T05 - Which places are behaving differently from the rest?

- used 20 of 20 findings, 611 words, 21 sentences, 29.1 words per sentence, 35 figures, 49% of the handed figures, 1 tries

## Which places stand apart from the rest

Across the 20 Gram Panchayats in this sample, three Gram Panchayats repeatedly behave differently from the others on several dimensions: **Boipariguda, Chikilli, and Laxmipur**. A handful of others differ on one or two specific measures. The data shows where behaviour deviates; it cannot tell us why.

**Boipariguda carries an outsized share of under-spending against plan.** In rural housing, total spending below plan across the 20 Gram Panchayats is Rs 2.23 crore, and Boipariguda alone accounts for 95.7% of it (Rs 2.13 crore), despite holding only 2.0% of the activities behind those totals. The same picture appears under output type Code 103: Rs 2.73 crore below plan in total, of which Boipariguda accounts for 81.8% (Rs 2.23 crore) on 10.7% of the activities. Boipariguda also departs from the common pattern in which activity status "Activity Approved" shows the lowest spending against plan, and it is the one Gram Panchayat where Code 103 — rather than Code 101 — has the lowest spending against plan among output types. Its spending against plan is not evenly spread across activity statuses, and its spending against sanction is likewise uneven across activity statuses. Notably, while its under-spending amounts are large, measured as a ratio Boipariguda is 0.0% in rural housing and 0.2% in Code 103 — the amounts are large partly because its totals are large.

**Chikilli is the most frequent exception on how spending is distributed.** In nearly every Gram Panchayat, spending against sanction is spread evenly across fund components, focus areas, output types, and fiscal years — Chikilli is the exception on all four, showing uneven spreads. It also shows no clear pattern on which output types are lowest in spending against sanction, and its spending against plan is unevenly spread across fund components. These findings concern how its spending is spread, not how much it spends.

**Laxmipur is the third repeat exception.** Its spending is unevenly spread across activity status values for both plan and sanction measures, and across type of work values for both plan and sanction measures. It also shows no clear pattern on which activity status has the lowest spending against plan.

**Other Gram Panchayats differ on single measures.** On which output types have the lowest spending against plan, the usual pairing of Code 101 and Code 105 is replaced in Haldikudar (Code 101 and Code 104) and in Boipariguda and Karuabahal (Code 101 and Code 103). Andhrua, Itipur, and Sharagada differ from the Code 101 pattern, with Code 105 lowest instead. On spending against sanction, Kalimela and Kalyansinghpur deviate with Code 101 and Code 104 lowest. On type of work, Haldikudar, Itipur, Karuabahal and one other show different patterns from the usual Maintenance/New-Fresh lows.

**A note on concentration.** Several large under-spending totals sit with a single Gram Panchayat within a category: within SC-majority Gram Panchayats, Dutimendi accounts for Rs 2.90 crore of the Rs 5.43 crore below plan, holding 35.6% of activities; within ST-majority Gram Panchayats, Kalimela accounts for Rs 5.90 crore of Rs 6.80 crore below plan; and within Gram Panchayats far from a bus stop, Biswamathpur accounts for Rs 7.23 crore of Rs 14.14 crore below plan on 14.3% of activities. These are breakdowns of recorded totals, and concentration partly reflects the size of each Gram Panchayat's totals; they are not evidence of any cause.

**Where to direct attention.** Boipariguda, Chikilli, and Laxmipur are the places worth reviewing first — Boipariguda for the scale of its under-spending against plan relative to its activity share, and Chikilli and Laxmipur for records that spread differently across categories than anywhere else in the sample. Percentages describe this 20-Gram-Panchayat sample, not the state.

### T06 - Which blocks account for the shortfall?

- used 1 of 1 findings, 203 words, 6 sentences, 33.8 words per sentence, 12 figures, 100% of the handed figures, 1 tries

Across the Gram Panchayat Profile — "Who Lives There and What They Have" segment, total spending measured against plan falls short of the planned figure by Rs 51.96 crore, and this shortfall is spread across 16 blocks rather than concentrated in any one of them. The largest single gap is in Rangeilunda, which accounts for 17.5% of the shortfall (Rs 9.11 crore below plan), followed by Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 14 blocks together account for Rs 36.96 crore below plan.

One point of context when weighing these figures: Rangeilunda holds 9.2% of the 12,704 activities behind these totals, against its 17.5% share of the spending shortfall. In other words, no single block is an obvious outlier on its own, but Rangeilunda's share of the gap is larger than its share of the underlying work, which may make it a reasonable starting point for a records check — while keeping in mind that a group's total naturally grows with how much of the work it holds.

Practically, this means attention cannot be narrowed to one or two blocks: the shortfall is a broad, sample-wide pattern, and any reconciliation exercise would need to cover most of the 16 blocks.

### T07 - Where does the gap sit?

- used 13 of 15 findings, 544 words, 20 sentences, 27.2 words per sentence, 69 figures, 52% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

**Where the gap sits**

Taken together, the findings point to two underlying patterns: a broad, sample-wide shortfall in spending against plan that is spread across most Gram Panchayats, and two places — Boipariguda's rural housing and records with no scheme recorded — where the gap is sharply concentrated.

The overall costed gap across the 20 sample Gram Panchayats is Rs 51.96 crore below plan, and it is spread widely rather than driven by one panchayat: Biswamathpur is the largest at 13.9% (Rs 7.23 crore), then Kalimela at 11.3% (Rs 5.90 crore), with the remaining 18 together at Rs 38.84 crore. This breadth repeats across several lenses. Under new or fresh works, the gap is Rs 34.36 crore, again spread out — Biswamathpur at 15.8% (Rs 5.43 crore), Kalimela at 11.5% (Rs 3.95 crore). Under uncategorised assets it is Rs 18.60 crore, with Sharagada at 18.7% (Rs 3.49 crore) and Boipariguda at 16.8% (Rs 3.13 crore), and under Theme 6 (self-sufficient infrastructure) it is Rs 20.13 crore, with Sharagada at 16.7% (Rs 3.36 crore) and Biswamathpur at 13.2% (Rs 2.66 crore). Within the 5,000–10,000 population band the picture is similar: Rs 26.26 crore below plan, led by Biswamathpur at 27.5% (Rs 7.23 crore) and Bheden at 21.3% (Rs 5.60 crore). The practical reading is that attention should not focus on a single outlier panchayat, though Biswamathpur, Kalimela and Sharagada recur across these breakdowns.

The first concentrated exception is rural housing in Boipariguda: Rs 2.23 crore below plan across the sample, of which Boipariguda alone accounts for 95.7% (Rs 2.13 crore), from just 2.0% of the 305 activities behind these totals. Within Boipariguda itself, rural housing is the largest share of its Rs 4.75 crore gap at 44.9% (Rs 2.13 crore), followed by drinking water at 26.5% (Rs 1.26 crore). This is a record worth reconciling directly.

The second concentration is missing scheme information. Within Theme 8 (good governance), Rs 2.41 crore below plan sits across scheme values, of which 91.3% (Rs 2.20 crore) is "not recorded"; 1,681 rows carry no scheme on file. The same theme shows Buildings as the largest asset category at 68.6% (Rs 1.66 crore). Similarly, within Theme 6, 91.9% of the Rs 20.13 crore gap (Rs 18.51 crore) falls under schemes "not recorded", with 4,036 rows carrying no scheme on file. How records are filed — or left unfiled — appears alongside the spending gap itself.

Two further figures may help target district-level review. On water (Theme 4), the gap is Rs 13.11 crore, spread across panchayats with Kalimela largest at 25.5% (Rs 3.34 crore). And across most LSDG themes (6 of 7), Bargarh and Ganjam are the lowest districts in spending measured against plan, with the exception of Theme 4, where Ganjam and Malkangiri are lowest.

Finally, by distance band, Rs 51.96 crore of the shortfall splits into Rs 37.82 crore in "Near" panchayats and Rs 14.14 crore in "Far" ones; Near holds 70.2% of the 12,704 activities and accounts for 72.8% of the gap, so proximity to the block headquarters does not by itself separate the better performers from the rest.

All figures describe the 20-panchayat sample as of 11 September 2026, not the state as a whole, and the data shows where gaps sit, not why they arise.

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

- used 3 of 3 findings, 200 words, 7 sentences, 28.6 words per sentence, 29 figures, 100% of the handed figures, 1 tries

Across the sample, recorded spending totals Rs 25.35 crore, spread across 16 blocks, with no single block dominating. Bhubaneswar is the largest at 13.1% (Rs 3.33 crore), followed by Rangeelunda at 10.8% (Rs 2.73 crore), with the remaining 14 blocks together accounting for Rs 19.29 crore. In each case, a block's share of spending tracks its share of activity: Bhubaneswar holds 10.4% of the 12,704 activities behind these totals against 13.1% of spending. This pattern — spending broadly proportional to volume of work — holds within districts as well. In Ganjam, where spending totals Rs 6.00 crore across 3 blocks, Rangeelunda leads with 45.5% (Rs 2.73 crore) against 42.7% of the district's 2,723 activities, followed by Sheragada at 31.3% (Rs 1.88 crore) and Khallikote at Rs 1.39 crore. In Bargarh, spending totals Rs 5.44 crore across 3 blocks: Barpali accounts for 48.4% (Rs 2.64 crore) against 47.3% of the district's 3,062 activities, with Bheden at 29.7% (Rs 1.62 crore) and Attabira at Rs 1.19 crore. In short, the block-level distribution of spending reflects the distribution of activities rather than any block standing out on spending per se — there are no anomalies here that warrant targeted follow-up on spending concentration.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 106 words, 4 sentences, 26.5 words per sentence, 11 figures, 100% of the handed figures, 1 tries

Total recorded spending across the Gram Panchayat Report Card sample is Rs 25.35 crore, distributed over 9 districts. No single district dominates the split: Ganjam is the largest at Rs 6.00 crore (23.7%), followed closely by Bargarh at Rs 5.44 crore (21.5%), with the remaining 7 districts together accounting for Rs 13.90 crore. Ganjam's share of spending (23.7%) is broadly in line with its share of the 12,704 activities underlying these totals (21.4%), which is consistent with a district's total tracking how much of the activity it holds. In short, the sample's spending is spread relatively evenly across districts rather than concentrated in one or two.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 491 words, 14 sentences, 35.1 words per sentence, 45 figures, 50% of the handed figures, 1 tries

**Who is driving the shortfall? (as of 2026-09-11)**

The short answer from this 20-Gram-Panchayat sample: no single Gram Panchayat is driving it — the shortfall is broadly distributed, with a few pockets worth checking and one clear record-keeping gap.

**The shortfall is shared, not concentrated.** Across LSDG themes, fiscal years, and costed activities, spending measured against plan falls below plan in ways that are spread evenly across the Gram Panchayats rather than driven by one or two of them. The two largest theme-level shortfalls illustrate this: Theme 6 (Self-sufficient Infrastructure in Village) is Rs 20.13 crore below plan across 20 Gram Panchayats, with the largest, Sharagada, at Rs 3.36 crore (16.7%) and Biswamathpur at Rs 2.66 crore (13.2%), while the remaining 18 together account for Rs 14.12 crore. Theme 4 (Water Sufficient Village) shows the same shape: Rs 13.11 crore below plan, with Kalimela the largest at Rs 3.34 crore (25.5%) and Boipariguda next at Rs 1.32 crore (10.1%), the rest together Rs 8.45 crore. The pattern repeats for costed activities overall (Rs 51.96 crore below plan, Biswamathpur at 13.9% and Kalimela at 11.3%) and in both fiscal years examined — 2020-21 (Rs 7.81 crore below plan, Sharagada at 32.5%) and 2025-26 (Rs 11.14 crore below plan, Bheden at 28.9%).

**A few Gram Panchayats merit a closer look.** While no single Gram Panchayat dominates overall, Sharagada and Biswamathpur appear repeatedly among the largest contributors, and Kalimela does so within Theme 4. Note that a large absolute shortfall can reflect a large volume of activity — Sharagada's 16.7% share of the Theme 6 shortfall comes against 5.2% of that theme's activities, and Biswamathpur's 13.9% share of the costed shortfall comes against 4.3% of activities — so these warrant review of individual works and plans rather than a presumption of local failure. At the district level, Bargarh and Ganjam are lowest in spending measured against plan in 6 of 7 LSDG themes, with Theme 4 the exception, where Ganjam and Malkangiri are lowest; these two districts may be a reasonable starting point for review questions.

**Two concentrated exceptions.** Rural housing is the one clear concentration: Rs 2.23 crore below plan, of which Boipariguda alone accounts for 95.7% (Rs 2.13 crore) — a single Gram Panchayat worth questioning directly. And within Theme 6, the single largest contributor to the Rs 20.13 crore shortfall is not a Gram Panchayat but missing paperwork: Rs 18.51 crore of it sits under "sanctioning authority not recorded," carried by 4,036 rows with no sanctioning authority on file.

**What this suggests for your attention.** The broad-based shortfall points to something systemic across many Gram Panchayats rather than a few outliers — worth probing at review meetings across the sample. The immediate, actionable items are the sanctioning-authority records gap in Theme 6 and Boipariguda's rural housing shortfall, both of which can be checked against source records now. None of this indicates why the shortfalls exist; the data here cannot establish causes.

### T11 - How is tied grant planned split across fiscal years?

- used 1 of 1 findings, 165 words, 8 sentences, 20.6 words per sentence, 11 figures, 100% of the handed figures, 1 tries

**Tied grant planning: how the money is spread across fiscal years**

Tied grant planning in the sample totals Rs 10.91 crore spread across 6 fiscal years. The distribution is close to even — no single year dominates. The largest year, 2021-2022, accounts for 19.3% (Rs 2.11 crore), only modestly above an even share of 16.7%.

One point worth noting for interpretation: 2021-2022 holds 11.5% of the 960 activities behind these totals, against 19.3% of the tied grant planned, which is consistent with larger-value activities being concentrated in that year rather than a larger number of works. The data cannot tell us why this is so; it simply reflects how the recorded planned amounts and activities line up.

**In short:** tied grant planning does not cluster heavily in any one fiscal year in this 20-Gram-Panchayat sample. If planning concentration were expected — for instance, ahead of a particular spending cycle — this pattern does not show it. These figures describe the sample only, not the state.

### T13 - Tell me about untied grants.

- used 17 of 17 findings, 479 words, 13 sentences, 36.8 words per sentence, 65 figures, 58% of the handed figures, 1 tries

# Untied Grants — Sample of 20 Gram Panchayats

**Where the money sits.** Planned untied grant spending is spread widely across the sample, with no single Gram Panchayat dominating overall, but concentration appears in specific slices. Within asset category Uncategorised, untied grant planned totals Rs 17.92 crore across all 20 GPs, led by Sharagada (17.8%, Rs 3.19 crore) and Boipariguda (17.2%, Rs 3.09 crore). Under the fund component Basic Grant (untied), Rs 8.91 crore is spread across 19 GPs, with Sharagada largest at 11.4%, and under tied-or-untied grant Untied, Rs 16.95 crore is similarly spread, again led by Sharagada at 8.5% and Kalimela at 7.1%. In fiscal year 2023-2024, Biswamathpur stands out with 26.2% of the year's Rs 19.27 crore despite holding only 4.6% of that year's 4,607 activities — a notable mismatch between number of works and money planned.

**Two GPs merit a closer look.** Boipariguda shows unusual concentration in two areas: it accounts for 81.5% of untied grant planned under output type Code 103 (Rs 2.22 crore of Rs 2.73 crore, while holding only 10.7% of the underlying activities), and 95.7% of untied grant planned for rural housing (Rs 2.13 crore of Rs 2.23 crore, with just 2.0% of the 305 activities). Boipariguda is also an exception to the general pattern in two respects: Code 101 leads untied grant planned in 19 of 20 GPs, and Code 101 and Code 105 together lead in 19 of 20 GPs (exception: Haldikudar), but Boipariguda differs. It also departs from the Theme 6 dominance seen in 18 of 20 GPs, with an unmapped LSDG theme leading instead (Kalimela is the other exception, led by Theme 4 - Water Sufficient Village). Elsewhere, untied grant planned under "Other" totals Rs 1.02 crore across 8 GPs, with Mendarajpur at 40.5%.

**Records worth reconciling: sanctioning authority is largely missing.** Across every fiscal year cut, a large share of untied grant planned carries no sanctioning authority on file: 85.5% of 2023-2024's Rs 19.27 crore (Rs 16.48 crore across 4,183 rows), 79.6% of 2025-2026's Rs 10.48 crore (Rs 8.34 crore across 2,634 rows), and 41.2% of 2022-2023's Rs 4.59 crore (Rs 1.89 crore, with Sarpanch the largest recorded value at 31.3%). The same gap appears within Theme 6 - Self-sufficient Infrastructure in Village, where 62.6% of Rs 30.07 crore is unrecorded (Rs 18.84 crore across 4,036 rows), and in Biswamathpur, where 86.9% of the GP's Rs 7.75 crore lacks a sanctioning authority (414 rows). Where an authority is recorded, Sarpanch has the highest untied grant planned across all fiscal years.

**Suggested attention:** reconcile the missing sanctioning authority records — they account for the bulk of planned untied funds in most years — and ask Biswamathpur and Boipariguda about the concentration patterns noted above. Untied grant planned is recorded mainly against ALL/General public across social composition groups, so beneficiary-targeting data offers little further differentiation in this sample.

### T14 - Anything I should be looking at in Ganjam?

- used 7 of 8 findings, 503 words, 21 sentences, 24.0 words per sentence, 65 figures, 41% of the handed figures, 1 tries
- place facts used (26 of 70): A1, A3, A4, A5, A6, A7, A2, B, B, B, J, G3, G1, H1, F1, F2, E1, E2, E5, E3, CT, C, C, H2, CT, E4

**Ganjam: what stands out**

Ganjam is the district's planning heavyweight in this sample — 2,723 planned activities, second-most of 9 districts, and the highest planned cost at Rs 23.85 crore against a median of Rs 5.95 crore. It also leads on sanctions (Rs 6.30 crore) and spending (Rs 6.00 crore). So the headline concern is not size but conversion: spending runs at 25.2% of plan, the 3rd lowest of 9 districts against a median of 35.9%, leaving Rs 17.85 crore below plan. Within the district, the shortfall is spread across the four Gram Panchayats, though Biswamathpur alone accounts for Rs 7.23 crore of it.

**Weak records underlie the low conversion.** 1,768 activities (64.9%) have no cost attached at all, and this too is spread across the GPs — Sharagada has 722 cost-less activities, Mendarajpur 421. The yearly figures show the pattern intensified recently: 2023-2024 jumped to 1,090 activities of which 809 carry no cost, and only 13.5% of that year's Rs 7.45 crore plan was spent; 2024-2025 and 2025-2026 are similar (589 and 370 cost-less activities respectively). The plan-versus-spend gap is likewise spread across years, largest in 2023-2024 (Rs 6.44 crore below plan) and 2020-2021 (Rs 4.52 crore). Worth reconciling at the next review: whether these are genuinely unbudgeted entries or missing records.

**Sanctions and linkage are unevenly distributed.** All Rs 6.30 crore sanctioned sits in two blocks — Rangeilunda (Rs 3.56 crore) and Sheragada (Rs 2.74 crore) — while Khallikote shows Rs 0 sanctioned. Khallikote nevertheless shows spending against plan (Rs 1.39 crore), and only 35.4% of cashbook payments link to a planned activity, the 4th lowest of 9 districts. Separately, 76 activities have an approval cost recorded with no approval record, and missing approvals may be a documentation issue rather than actual unapproval — only 358 of 2,723 activities have an administrative approval on file.

**Work status needs attention.** 399 works are marked ongoing (most of 9 districts) and none marked completed. 183 works planned in 2022-2023 or earlier are still ongoing, with 89.2% of their Rs 3.66 crore planned cost already spent. Another 66 works are marked abandoned, carrying Rs 1.91 crore of planned cost, and this is concentrated: Sharagada GP accounts for Rs 1.19 crore (62.1%) of it. Sharagada also shows Rs 85.77 lakh of spending below sanction, just over half the district total.

**By theme**, the shortfall is concentrated in Theme 6 (Self-sufficient Infrastructure), which accounts for Rs 9.08 crore of the Rs 17.85 crore below plan. Theme 6 plans Rs 11.81 crore against Rs 2.73 crore spent. Other themes show small or zero outlays: water conservation has nothing spent against Rs 1.12 crore planned, and agriculture nothing against Rs 23.00 lakh. 177 activities have no LSDG theme mapped, with Rs 67.80 lakh of planned cost.

On the positive side, 277 activities carry photo evidence (666 uploads), the 3rd most of 9 districts.

**Where to direct attention:** the missing-cost entries and unlinked payments (a reconciliation exercise), Khallikote's absent sanction records, and the ongoing/abandoned works in Sharagada and Biswamathpur.

### T15 - What is the position on abandoned works?

- used 20 of 20 findings, 560 words, 18 sentences, 31.1 words per sentence, 74 figures, 56% of the handed figures, 2 tries

**Position on abandoned works (sample of 20 Gram Panchayats, as of 2026-09-11)**

Planned money recorded against abandoned works is substantial, and it clusters in a handful of Gram Panchayats rather than being evenly spread. Sharagada, Bheden, Kalyansinghpur and Bandhpali appear repeatedly at or near the top across every cut of the data. Under "work ongoing" activity status, abandoned-work planning money totals Rs 25.45 lakh, of which Kalyansinghpur accounts for 42.5% (Rs 10.81 lakh) and Bandhpali 37.9% (Rs 9.64 lakh). Under "work abandoned" status, the total is Rs 5.85 crore, led by Sharagada at 20.3% (Rs 1.19 crore) and Bheden at 15.0% (Rs 87.81 lakh). Sharagada also dominates maintenance-type abandoned works with 43.1% (Rs 1.10 crore) of a Rs 2.56 crore total, and within the maintenance-of-community-systems focus area it accounts for 63.9% (Rs 56.07 lakh) of Rs 87.77 lakh. Where the sanctioning authority is the Sarpanch, Sharagada holds 83.4% (Rs 67.09 lakh) of a Rs 80.44 lakh total, despite holding only 0.7% of the 1,319 activities behind those figures. Sharagada likewise leads within Theme 6 – Self-sufficient Infrastructure, at 33.8% (Rs 77.65 lakh) of Rs 2.30 crore. Bheden leads abandoned works under New/Fresh type of work with 23.6% (Rs 72.52 lakh) of Rs 3.07 crore, under Theme 5 – Clean and Green Village with 17.4% (Rs 32.54 lakh) of Rs 1.87 crore, and under the Roads focus area with 30.5% (Rs 15.82 lakh) of Rs 51.85 lakh, where Kalyansinghpur is second at 21.2% (Rs 11.00 lakh). These four Gram Panchayats, all in Bargarh and Rayagada districts, are where record reconciliation and site verification would most usefully begin.

At the district level, Bargarh has the highest planned money on abandoned works across LSDG themes, and it is the leading district under Theme 8 – Village with Good Governance with 55.0% (Rs 23.11 lakh) of a Rs 42.00 lakh total, ahead of Rayagada at 28.3% (Rs 11.89 lakh). Bargarh also accounts for 59.2% (Rs 6.75 lakh) of the Rs 11.40 lakh under Theme 3 – Child Friendly Village. Note that a large part of the Theme 8 money — Rs 29.11 lakh of the Rs 42.00 lakh — sits under records with no sanctioning authority recorded, across 1,681 rows; this is a record-quality gap worth closing before conclusions are drawn from those figures.

Two further patterns are worth carrying into reviews. First, the abandoned-work money under Theme 8 is heavily concentrated in a single year: 2021-2022 alone accounts for 63.6% (Rs 26.72 lakh) of the Rs 42.00 lakh across six fiscal years. Second, by type of work, New/Fresh works have the most abandoned activities in five of six fiscal years, and under Upgradation the Rs 38.49 lakh total is concentrated in just two Gram Panchayats — Chikilli at 47.1% (Rs 18.14 lakh) and Hirlipali at 40.3% (Rs 15.50 lakh), with the other 15 together holding only Rs 4.85 lakh. Most districts (7 of 9) show Sanitation as the focus area with the most activities abandoned, and in most Gram Panchayats (17 of 20) and most districts (8 of 9), output Code 101 accounts for the majority of abandoned works and activities, as it does in five of six fiscal years.

None of these findings establish why works were abandoned; they only show where abandoned-work planning money and abandoned activities are concentrated in this 20-Gram-Panchayat sample. The figures describe the sample, not the state.

### TWO-01 - Compare Kalimela and Bheden

- used 5 of 8 findings, 500 words, 18 sentences, 27.8 words per sentence, 58 figures, 70% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (2 of 14): A1, A1

**Comparing Kalimela and Bheden**

Kalimela and Bheden are the two largest planners among the six Gram Panchayats in this group, and they look strikingly similar on almost every measure. Kalimela planned 852 activities, Bheden 838 — together they hold the 5th and 6th largest activity counts of the 16 blocks, both above the middle value of 712. Kalimela's share of the group's 3,721 activities is 22.9% and Bheden's is 22.5%.

Their plans are also the costliest in the group: Kalimela's planned cost is Rs 7.65 crore (33.4% of the group's Rs 22.92 crore) and Bheden's is Rs 7.22 crore (31.5%). Notably, both carry a larger share of planned cost than of activities — Kalimela holds 33.4% of the group's planned cost against 22.9% of its activities, and Bheden 31.5% against 22.5% — meaning their plans skew towards higher-cost works rather than simply more works.

Despite the similar scale of planning, execution is low in both blocks, and this is the clearest shared pattern. Kalimela sanctioned Rs 2.08 crore and spent Rs 1.76 crore; Bheden sanctioned Rs 1.76 crore and spent Rs 1.62 crore [p-block-3843-A4, p-block-3843-A5, p-block-3678-A4, p-block-3678-A5]. Within the group, Kalimela accounts for 23.4% of the Rs 8.88 crore sanctioned and Bheden 19.8%; on spending, Kalimela holds 24.2% of the group's Rs 8.53 crore general-component spend (Rs 2.07 crore) and Bheden 20.2% (Rs 1.72 crore). So while both blocks dominate the group's planning, their shares of sanctions and spending are broadly proportionate to their activity counts rather than to their outsized planned costs.

The result is that both fall far short of plan, and by similar margins. Kalimela's spending is 23.0% of planned cost — the 4th lowest of 16 blocks, well below the middle value of 36.6% — and Bheden's is 22.4%, the 2nd lowest. In rupee terms, Kalimela is Rs 5.90 crore below plan (38.7% of the group's total shortfall of Rs 15.24 crore) and Bheden Rs 5.60 crore below (36.7%). Together the two account for the large majority of the group's gap against plan.

A second shared pattern is incomplete costing at the planning stage. A substantial share of activities in both blocks has no cost attached — the gap between total activities and activities planned with a cost is visible in both: of the group's 1,759 costed activities, Kalimela contributes 460 (26.2%) and Bheden 372 (21.1%), well below their shares of total activities. This missing costing, combined with large planned-cost figures and low sanctions, suggests both blocks' plans were drawn up at larger scale than what has moved into approval and payment — though the data cannot tell us why.

**For the official:** the two blocks are near-twins — large, costly plans, low sanctions relative to plan, and the lowest spending-to-plan ratios among their peers. Records to check at the next review: why so many activities lack a cost attached, and why sanctioned amounts (Rs 2.08 crore and Rs 1.76 crore) remain far below planned cost (Rs 7.65 crore and Rs 7.22 crore) in both blocks.

What the officer sees instead:

```
This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.

Bheden block
- Bheden block has 838 planned activities, the 6th most of 16 blocks. The middle value for these 16 is 712.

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

- used 8 of 8 findings, 619 words, 22 sentences, 28.1 words per sentence, 58 figures, 91% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A2, A3, A5, A4, A6, A7, A1, A2, A3, A5, A4, A6, A7

**Chikilli vs. Hirlipali: comparison summary (data as of 2026-09-11)**

Both Gram Panchayats show a common pattern: they plan far more work than they can fund, with most planned activities carrying no cost, and spending well below plan. But the two differ in where the gaps sit.

**Planning without costing.** Chikilli has 640 planned activities, the 9th most of 20 Gram Panchayats, against a middle value of 602.5, while Hirlipali has 777 planned activities, the 5th most, against the same middle value. Yet large shares of these plans have no cost attached: 329 activities (51.4%) at Chikilli and 563 activities (72.5%) at Hirlipali. Hirlipali's planning is thus more extensive but far less costed.

**Different planning scale, similar spending.** Chikilli's planned cost is Rs 5.51 crore, the 6th highest among the 20, against a middle value of Rs 3.10 crore, while Hirlipali's planned cost is Rs 2.46 crore, the 7th lowest, against the same middle value. Actual spending on planned activities, however, is closer: Chikilli spent Rs 1.39 crore, the 9th highest against a middle value of Rs 1.28 crore, and Hirlipali spent Rs 1.19 crore, the 7th lowest against the same middle value.

**Approval records: a clear gap at Chikilli.** Nothing has been sanctioned on record at Chikilli, and the findings confirm this runs deep: across all fiscal years, Chikilli has the lowest sanctioned amount among Gram Panchayats, the lowest proposed cost at sanction, and in most fiscal years (5/6) the lowest number of activities with technical approval and the lowest number with administrative approval, with 2023-2024 the only year without a clear pattern in both cases. Hirlipali, by contrast, has Rs 1.25 crore sanctioned for activities with an approval on file, the 8th lowest against a middle value of Rs 1.37 crore — modest, but on record.

**Spending against plan.** Chikilli's spending is 25.2% of planned cost, the 6th lowest against a middle value of 42.0%, leaving it Rs 4.12 crore below plan. Hirlipali's spending is 48.3% of planned cost, the 7th highest against the same middle value, leaving it Rs 1.27 crore below plan. So while both underspend against plan, Hirlipali converts a larger share of its (smaller) plan into spending.

**Where the money goes.** Both Panchayats spread their spending, general component across all seven LSDG themes, with Theme 6 (Self-sufficient Infrastructure in Village) the largest in each. Chikilli's total is Rs 1.63 crore, with Theme 6 at 46.9% (Rs 76.32 lakh) and Theme 5 (Clean and Green Village) at 19.2% (Rs 31.28 lakh); the remaining five themes together account for Rs 55.28 lakh. Hirlipali's total is Rs 1.30 crore, with Theme 6 at 33.7% (Rs 43.89 lakh) and Theme 4 (Water Sufficient Village) at 32.0% (Rs 41.67 lakh); the remaining five themes together account for Rs 44.56 lakh. In both cases a theme's share of spending tracks its share of activities.

One structural flag specific to Chikilli: while spending measured against plan and against sanction is spread evenly across fund component values in nearly all Gram Panchayats (19/20), Chikilli is the one where this spending is not evenly spread across fund components — a point about how the total is distributed, not how much is spent.

**Where to direct attention.** Hirlipali's main reconciliation question is its large uncosted plan (563 of 777 activities) and its below-median sanction record. Chikilli's is more fundamental: it records no sanctions at all, the lowest approvals and proposed costs across years, yet it has spent Rs 1.39 crore on planned activities. A verification of how Chikilli's spending was approved and recorded — and why its fund-component spread differs from every other Panchayat — would be the natural next step at review. These are patterns in the records, not conclusions about their cause.

What the officer sees instead:

```
Chikilli Gram Panchayat
- Chikilli Gram Panchayat has 640 planned activities, the 9th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 329 of them (51.4%) have no cost attached.
- Its planned cost is Rs 5.51 crore, the 6th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.39 crore on planned activities, the 9th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Nothing has been sanctioned on record.
- Spending is 25.2% of the planned cost, the 6th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 4.12 crore below plan.

Hirlipali Gram Panchayat
- Hirlipali Gram Panchayat has 777 planned activities, the 5th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 563 of them (72.5%) have no cost attached.
- Its planned cost is Rs 2.46 crore, the 7th lowest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.19 crore on planned activities, the 7th lowest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Rs 1.25 crore has been sanctioned for the activities with an approval on file, the 8th lowest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- Spending is 48.3% of the planned cost, the 7th highest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 1.27 crore below plan.

- Within Gram Panchayat Chikilli, spending, general component totals Rs 1.63 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 46.9% (Rs 76.32 lakh), then Theme 5 - Clean and Green Village  at 19.2% (Rs 31.28 lakh). The remaining 5 together account for Rs 55.28 lakh. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 48.4% of the 640 activities behind these totals, against 46.9% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across all fiscal years, Chikilli has the lowest sanctioned amount among Gram Panchayats
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within Gram Panchayat Hirlipali, spending, general component totals Rs 1.30 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 33.7% (Rs 43.89 lakh), then Theme 4 - Water Sufficient Village at 32.0% (Rs 41.67 lakh). The remaining 5 together account for Rs 44.56 lakh. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 33.1% of the 777 activities behind these totals, against 33.7% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most fiscal years (5/6), Chikilli has the lowest activities with technical approval among Gram Panchayats. Exception: 2023-2024 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all fiscal years, Chikilli has the lowest proposed cost at sanction among Gram Panchayats
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against plan is spread evenly across fund component values -- it belongs to all of them and no single fund component accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), Chikilli has the lowest activities with administrative approval among Gram Panchayats. Exception: 2023-2024 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), spending measured against sanction is spread evenly across fund component values -- it belongs to all of them and no single fund component accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### TWO-03 - Compare Khordha and Cuttack districts

- used 5 of 8 findings, 387 words, 13 sentences, 29.8 words per sentence, 49 figures, 58% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A4, A4, A5, A5, A6, A6, A7, A7

Khordha and Cuttack are running at similar planning scales, but Khordha is converting more of its plan into spending.

**Planning volume and cost.** Khordha has 1,316 planned activities, the 4th most of 9 districts, while Cuttack has 1,104, the 4th fewest. Planned cost is Rs 5.95 crore in Khordha — the 5th highest and equal to the nine-district middle value — against Rs 5.35 crore in Cuttack, the 4th lowest. A similar share of activities in each district carries no cost attached: 546 of them (41.5%) in Khordha and 465 (42.1%) in Cuttack.

**Sanctions and spending.** Khordha has Rs 4.06 crore sanctioned, the 3rd highest of 9 districts, against Rs 2.33 crore in Cuttack, which sits exactly at the middle value. Khordha has spent Rs 3.33 crore (3rd highest), while Cuttack has spent Rs 2.17 crore, equal to the middle value. The sharper difference is in how much of the plan each has realised: Khordha's spending is 55.9% of planned cost, the highest of the 9 districts, well above the middle value of 35.9%, while Cuttack's is 40.5%, the 4th highest. Both districts remain below plan overall: Khordha's spending is Rs 2.63 crore below plan, and Cuttack's is Rs 3.18 crore below plan.

**Within districts, no Gram Panchayat stands out.** In Khordha, spending is spread across three Gram Panchayats, with Andhrua the largest at 44.7% (Rs 1.49 crore), then Barimunda at 32.3% (Rs 1.08 crore), and Itipur at Rs 76.58 lakh; the below-plan gap is similarly spread, with Andhrua at 38.9% (Rs 1.02 crore below plan), Itipur at 34.7% (Rs 90.99 lakh below plan), and Barimunda at Rs 69.45 lakh below plan. In Cuttack, Dadhapatna accounts for 57.1% of spending (Rs 1.24 crore) and Govindapur 42.9% (Rs 92.85 lakh), while the below-plan gap splits the other way: Govindapur at 65.3% (Rs 2.07 crore below plan) and Dadhapatna at 34.7% (Rs 1.10 crore below plan). Govindapur holds 56.2% of Cuttack's planned cost (Rs 3.00 crore) against Dadhapatna's 43.8% (Rs 2.34 crore).

**Overall picture.** Neither district shows concentration in a single Gram Panchayat — totals track the share of work each holds in both districts. The pattern worth attention is Khordha's higher conversion of plan into spending, and in Cuttack, the fact that Govindapur carries most of the below-plan gap despite holding just under half of the district's activities.

### VAG-02 - What should I raise at the next review meeting?

- used 9 of 16 findings, 457 words, 15 sentences, 30.5 words per sentence, 32 figures, 29% of the handed figures, 2 tries

**What to raise at the review: gaps between plan and spending, and where they sit**

The largest single gap in the sample is in Theme 6 – Self-sufficient Infrastructure in Village, where spending measured against plan is Rs 20.13 crore below plan. Within that theme, the shortfall is spread across focus areas rather than concentrated in one, with Maintenance of community system the largest at Rs 7.12 crore (35.4%) and Roads next at Rs 4.74 crore (23.5%). The same focus area stands out at Gram Panchayat level: in Sharagada, spending measured against plan is Rs 4.63 crore below plan across focus areas, of which Maintenance of community system accounts for Rs 2.74 crore (59.3%). This is worth a direct question at review: ask Sharagada and blocks with heavy maintenance portfolios to reconcile their maintenance plans against actual spending.

Theme 8 – Village with Good Governance shows a smaller but structurally consistent gap of Rs 2.41 crore below plan. It is spread across blocks — the largest is Bheden at Rs 59.78 lakh (24.8%), then Kalimela at Rs 37.29 lakh (15.5%) — but it is concentrated by type of work: Public Works accounts for Rs 2.10 crore (87.1%) of the gap, and the Buildings asset category alone accounts for Rs 1.66 crore (68.6%). The picture is of governance-theme building works planned but not matching spending, so the review discussion should focus on building projects in this theme.

Theme 4 – Water Sufficient Village shows a gap of Rs 13.11 crore below plan across the sampled Gram Panchayats, spread without a single dominant contributor; Kalimela is the largest at Rs 3.34 crore (25.5%), then Boipariguda at Rs 1.32 crore (10.1%). This connects to two cross-cutting patterns. First, Drinking water and Sanitation are the lowest focus areas in spending measured against plan across all social composition groups — a consistent under-spend in the water and sanitation space worth raising as a statewide review question. Second, Bargarh and Ganjam are the lowest districts in spending measured against plan across most LSDG theme values (6/7), with the sole exception of Theme 4, where Ganjam and Malkangiri are lowest. Bargarh and Ganjam are therefore the two districts to question first on plan-versus-spending gaps.

Finally, a planning-side observation: Theme 6 has the highest untied grant planned among LSDG themes in nearly all Gram Panchayats (18/20), with exceptions at Boipariguda and Kalimela. Since Theme 6 also carries the largest measured shortfall, the review should ask whether infrastructure plans backed by untied grants are being executed as planned, or whether the plans themselves need revision.

Note that these are gaps between planned and recorded spending, not evidence of why they arose; the next step is reconciliation of records at the blocks and Gram Panchayats named above.

### VAG-03 - Where is the biggest problem?

- used 10 of 10 findings, 540 words, 13 sentences, 41.5 words per sentence, 50 figures, 49% of the handed figures, 1 tries

**Where the biggest problems sit: a summary for review**

The clearest single issue in this sample is **under-spending against plan**, and it shows up across almost every development theme, at both Gram Panchayat and block level.

**Spending below plan is widespread and unevenly distributed.** Within the 20 sampled Gram Panchayats, spending measured against plan is Rs 13.11 crore below plan for Theme 4 (Water Sufficient Village), Rs 8.62 crore below plan across 16 blocks for Theme 5 (Clean and Green Village), and Rs 2.67 crore below plan across 16 blocks for Theme 3 (Child Friendly Village). The largest gap is in Theme 6 (Self-sufficient Infrastructure in Village): Rs 20.13 crore below plan, spread across many units with no single outlier — the largest are Sharagada/Sheragada at Rs 3.36 crore and Biswamathpur at Rs 2.66 crore at the Gram Panchayat level, and Sharagada/Sheragada at Rs 3.36 crore followed by Rangeilunda at Rs 3.11 crore at the block level. Rural housing shows a smaller overall gap of Rs 2.23 crore below plan, but it is highly concentrated: Boipariguda alone accounts for Rs 2.13 crore of it, despite holding only 2.0% of the activities behind these totals.

**A small set of locations recurs across themes.** Biswamathpur appears both as the second-largest Theme 6 gap (Rs 2.66 crore) and as the dominant contributor — 51.1%, or Rs 7.23 crore — to a Rs 14.14 crore below-plan gap among Gram Panchayats classified as far from a bus stop. Rangeilunda is the largest contributor to the Theme 3 gap (Rs 1.34 crore, 50.3% of it, on 18.5% of activities) and the largest contributor to the Theme 5 gap (Rs 2.36 crore, 27.4%, on 6.0% of activities). Kalimela is the largest contributor to the Theme 4 gap (Rs 3.34 crore, 25.5%, on 11.0% of activities) and the largest contributor to a Rs 27.80 crore below-plan gap among Gram Panchayats where office internet and computers are reported as not ready (Rs 5.90 crore, 21.2%). That same internet-and-computer gap is the largest single shortfall in the sample; Bheden is its second-largest contributor at Rs 5.60 crore and also the second-largest contributor to the Theme 5 gap.

**At the district level, Bargarh and Ganjam are the lowest in spending measured against plan across most LSDG themes (6 of 7), with Theme 4 as the exception, where Ganjam and Malkangiri are lowest**.

**Abandoned works are a separate, more evenly spread pattern.** Within Theme 8 (Village with Good Governance), planned money on abandoned works totals Rs 42.00 lakh, with no single Gram Panchayat standing out — the largest are Kalyansinghpur (Rs 11.89 lakh) and Bheden (Rs 11.83 lakh), together followed by Rs 18.28 lakh across the remaining 18.

**What this suggests for attention.** The recurring locations — Boipariguda, Biswamathpur, Rangeilunda, Kalimela, Bheden and Sharagada/Sheragada — are worth a targeted review of their plans, sanctions and payment records, particularly where their share of the gap far exceeds their share of activities. The district-level pattern around Bargarh and Ganjam points to where that questioning should begin. These figures describe the 20-Gram-Panchayat sample only and, on their own, do not establish why spending is below plan — the gaps may reflect planning, execution, or recording issues that only reconciliation of the underlying records can distinguish.

### VAG-04 - Is money moving steadily or in year-end bursts?

- used 10 of 10 findings, 483 words, 15 sentences, 32.2 words per sentence, 65 figures, 86% of the handed figures, 1 tries

**Is money moving steadily or in year-end bursts?**

The short answer from this 20-Gram-Panchayat sample is: at the aggregate level, spending is spread fairly evenly, but individual fiscal years show a clear tilt towards the closing months, and March quarters repeatedly stand out as outliers.

Across the full sample, spending linked to planned activities totals Rs 24.00 crore spread over 72 calendar months, with no single month dominating — the largest is 2025-03 at 4.4% (Rs 1.05 crore), followed by 2026-03 at 4.2% (Rs 99.60 lakh), and the remaining 70 months together accounting for Rs 21.95 crore. The same holds at quarterly granularity: over 24 quarters, the largest is 2026-Q1 at 8.3% (Rs 1.99 crore), followed by 2025-Q1 at 8.0% (Rs 1.92 crore), with the remaining 22 quarters together accounting for Rs 20.08 crore. So the sample as a whole does not show an extreme year-end concentration — but the two largest months and quarters are consistently the January–March period.

That pattern is sharper when the data is sliced by fiscal year. In fiscal year 2020-2021, of the Rs 42.43 lakh spent across 12 months, the two largest months — 2021-02 at 50.9% (Rs 21.59 lakh) and 2021-03 at 33.2% (Rs 14.08 lakh) — together dwarf the remaining 10 months, which account for just Rs 6.76 lakh. In fiscal year 2023-2024, the largest months are again 2024-02 at 15.3% (Rs 55.84 lakh) and 2024-03 at 10.6% (Rs 38.88 lakh), with the remaining 10 months together at Rs 2.71 crore. Individual Gram Panchayats show the same shape: in Andhrua, the largest quarters are 2026-Q1 at 18.8% (Rs 27.88 lakh) and 2025-Q1 at 17.6% (Rs 26.11 lakh), out of a Rs 1.49 crore total.

The outlier analysis reinforces this. Across most measures (6 of 9), outliers occur at 2025-03 and 2026-03 in calendar months, and across most measures (8 of 9), 2026-Q1 is an outlier on the high side at quarterly level. A smaller set of measures (5 of 9) also shows high-side outliers at 2021-Q1. Notably, spending linked to planned activities is an exception in several of these cross-measure outlier findings — its concentration shows up in the year-level breakdowns above rather than in the pooled outlier tests.

Alongside the year-end tilt, cashbook money paid out shows a 12-month seasonal pattern across most time units and across most population size bands, except in Gram Panchayats with 10,000 people and above, which show a different pattern.

**What this means for attention:** the data cannot tell us why money clusters in February–March, and these findings do not establish any cause. But the recurrence of late-year spikes within individual fiscal years and GP-level records, against a smoother aggregate picture, suggests officials may wish to review whether works and payments at the year-end in specific Gram Panchayats and fiscal years are backed by commensurate planning and physical evidence, and to reconcile those months' records at the next review.

### VAG-06 - Anything worth my attention this quarter?

- used 11 of 11 findings, 616 words, 21 sentences, 29.3 words per sentence, 74 figures, 80% of the handed figures, 2 tries

**What deserves attention this quarter**

The clearest pattern in the sample is spending falling short of plan. Within Theme 3 (Child Friendly Village), spending measured against plan is Rs 2.67 crore below plan across 9 districts, and it is concentrated: Ganjam alone accounts for 63.8% of that (Rs 1.71 crore below plan), while the remaining 8 districts together account for Rs 96.92 lakh below plan. Theme 8 (Village with Good Governance) shows Rs 2.41 crore below plan across 5 asset categories, of which Buildings accounts for 68.6% (Rs 1.66 crore below plan) despite holding only 7.2% of the 1,748 activities behind these totals.

Most of the Theme 8 shortfall carries no sanctioning authority on file: (not recorded) accounts for 91.3% of it (Rs 2.20 crore below plan), with 1,681 rows carrying no sanctioning authority; the remaining 4 recorded values together account for Rs 21.03 lakh below plan. This record-keeping gap is worth reconciling before drawing conclusions about the underlying spending.

A single Gram Panchayat stands out. Boipariguda accounts for 95.7% of the Rural housing shortfall (Rs 2.13 crore of the Rs 2.23 crore below plan across 20 Gram Panchayats, the remaining 19 together at Rs 9.50 lakh) while holding only 2.0% of the 305 activities behind those totals. Within Boipariguda itself, the below-plan amount of Rs 4.75 crore spans 22 focus areas, led by Rural housing at 44.9% (Rs 2.13 crore) and Drinking water at 26.5% (Rs 1.26 crore), with the remaining 20 together at Rs 1.35 crore. Boipariguda is the obvious first stop for a records check.

The pattern is broader than one Panchayat, but more diffuse elsewhere. In Theme 5 (Clean and Green Village), Rs 8.62 crore below plan is spread across 20 Gram Panchayats, the largest being Biswamathpur at 25.0% (Rs 2.15 crore) and Bheden at 10.9% (Rs 93.73 lakh), with the remaining 18 together at Rs 5.53 crore. In Theme 6 (Self-sufficient Infrastructure in Village), Rs 20.13 crore below plan is spread across 16 blocks, led by Sheragada at 16.7% (Rs 3.36 crore) and Rangeilunda at 15.4% (Rs 3.11 crore), with the remaining 14 together at Rs 13.67 crore. These are large totals, but no single unit dominates, so they may be better handled through routine plan-versus-spend reviews than individual escalations.

Two districts recur at the bottom of plan-versus-spend comparisons. Across most LSDG theme values, Bargarh and Ganjam are lowest in spending measured against plan among districts (with the exception of Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest). Ganjam's appearance here is consistent with its concentration of the Theme 3 shortfall, though the data cannot say why either district sits low.

On money flows, spending linked to a planned activity totals Rs 24.00 crore across 24 calendar quarters, spread without a single quarter standing out — the largest is 2026-Q1 at 8.3% (Rs 1.99 crore), then 2025-Q1 at 8.0% (Rs 1.92 crore), with the remaining 22 quarters together at Rs 20.08 crore. At the same time, across most districts spending linked to a planned activity is increasing over calendar quarter, with Bargarh, Koraput and Cuttack showing different patterns; and across several measures, 2026-Q1 stands out as an outlier quarter, though spending linked to a planned activity is the exception. The 2026-Q1 spike in some measures alongside an overall rise in linked spending suggests the recent quarter's records are still settling and may need verification before being treated as a trend.

**Suggested focus:** reconcile the missing sanctioning-authority records in Theme 8, examine Boipariguda's rural housing and drinking water entries, and ask Ganjam and Bargarh about their plan-versus-spend position across themes. Note that all figures describe the 20-Gram-Panchayat sample, not the state, and none of these observations establish cause.
