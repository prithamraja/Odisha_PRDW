# Writer test: gemma

Run 2026-11-25T11:04:42 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | google/gemma-4-31b-it |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 40 |
| Answers lost (plain sentences shown instead) | 10 (10 on 1_ids_known, 7 on 2_numerals_cited) |
| Passed on the first try | 26 |
| Writer calls | 74 |
| Seconds per answer, middle | 6.4 |
| Findings used, of those handed (middle) | 8.5 of 8.5 |
| Words per answer, middle | 301.5 |
| Words per answer, most | 397 |
| Sentences per answer, middle | 13.5 |
| Words per sentence, middle | 21.6 |
| Sentences over 25 words | 29% |
| Figures per answer, middle | 34.0 |
| Figures per sentence, middle | 2.5 |
| Sentences with more than 2 figures | 49% |
| Share of the handed figures that appear, middle | 40% |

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

- used 6 of 8 findings, 245 words, 12 sentences, 20.4 words per sentence, 29 figures, 31% of the handed figures, 2 tries
- place facts used (12 of 61): A1, A3, A7, A6, A5, A4, A2, F1, F2, E1, E2, E3

Biswamathpur Gram Panchayat has 540 planned activities, with a planned cost of Rs 8.65 crore, the highest among the 20 Gram Panchayats. However, spending is Rs 7.23 crore below plan, and spending is 16.4% of the planned cost, which is the lowest of the 20 Gram Panchayats.

This gap between planning and spending is heavily concentrated in specific areas:
* **By Activity and Scheme:** Public Works accounts for 99.9% (Rs 7.22 crore) of the spending below plan. Furthermore, 94.2% (Rs 6.81 crore) of the spending below plan is associated with records where the scheme is not recorded.
* **By Timeline:** The 2023-2024 period accounts for 68.6% (Rs 4.96 crore) of the total spending measured against plan.
* **By Focus Area:** The shortfall is spread across 24 focus areas, with Sanitation showing the largest gap at 29.1% (Rs 2.10 crore below plan).

Regarding overall expenditure, the Gram Panchayat spent Rs 1.42 crore on planned activities, with 100.0% (Rs 1.42 crore) of voucher-linked spending attributed to Public Works. While Rs 1.84 crore has been sanctioned for activities with an approval on file, spending measured against sanction is Rs 42.13 lakh below sanction.

Operational records show that 296 activities (54.8%) have no cost attached. Only 126 activities (23.3%) have an administrative approval on file, and 126 activities have a technical approval on file. Currently, 118 works are marked ongoing, but no works are marked completed. Additionally, 14 works are marked abandoned, with Rs 20.41 lakh planned on them.

### GEO-07 - What stands out in Boipariguda?

- used 3 of 8 findings, 261 words, 13 sentences, 20.1 words per sentence, 35 figures, 28% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (16 of 58): A1, A3, A7, A5, A6, C, C, CT, A2, F1, F2, E2, E1, E5, A4, G1

Boipariguda block has 647 planned activities, with a planned cost of Rs 6.15 crore, which is the 5th highest of 16 blocks. However, spending is Rs 4.75 crore below plan, and the total spending of Rs 1.41 crore represents 22.8% of the planned cost, the 3rd lowest of 16 blocks.

This spending gap is heavily concentrated in the 2023-2024 fiscal year, which accounts for 79.7% of the total amount below plan (Rs 3.78 crore below plan). This follows a period where 2023-2024 also held 64.7% of the block's total planned cost (Rs 3.98 crore).

Significant gaps exist across specific focus areas and themes:
* **Rural Housing:** This area is Rs 2.13 crore below plan, with 6 activities and Rs 2.13 crore planned but nothing spent.
* **Drinking Water:** This area is Rs 1.26 crore below plan, with 61 activities and Rs 1.65 crore planned against Rs 39.14 lakh spent.
* **Unmapped Themes:** Activities with no LSDG theme mapped have a planned cost of Rs 2.43 crore, but only Rs 9.29 lakh has been spent.

Regarding work execution and approvals, 248 planned activities (38.3%) have no cost attached. While 115 activities have an administrative approval on file and 115 have a technical approval on file, no works are marked as completed. There are 115 works marked as ongoing, including 64 works planned in 2022-2023 or earlier.

Financials show that Rs 1.62 crore has been sanctioned. All of the general component spending (Rs 1.62 crore) is attributed to Public Works. The cashbook records Rs 2.41 crore received and Rs 1.85 crore paid out.

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 647 planned activities, the 8th fewest of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is Rs 4.75 crore below plan.
- It spent Rs 1.41 crore on planned activities, the 8th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- Rural housing: 6 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 61 activities, Rs 1.65 crore planned, Rs 39.14 lakh spent.
- Unmapped theme: 76 activities, Rs 2.43 crore planned, Rs 9.29 lakh spent.
- 248 of them (38.3%) have no cost attached.
- 115 of the 647 activities (17.8%) have an administrative approval on file, the 7th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 115 activities have a technical approval on file.
- No works are marked completed.
- 115 works are marked ongoing, the 7th most of 16 blocks. The middle value is 104.
- 64 works planned in 2022-2023 or earlier are still marked ongoing. Rs 84.10 lakh of their Rs 94.38 lakh planned cost has been spent (89.1%).
- Rs 1.62 crore has been sanctioned for the activities with an approval on file, the 8th highest of 16 blocks. The middle value is Rs 1.51 crore.
- Its cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out.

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

- used 6 of 8 findings, 348 words, 22 sentences, 15.8 words per sentence, 44 figures, 37% of the handed figures, 1 tries
- place facts used (20 of 62): I1, I2, H3, H4, A1, A2, A3, D, A4, A5, A7, E2, E1, E5, E3, F1, F2, D, E4, H2

Haldikudar Gram Panchayat reports a population of 3,207 and 1,464 households. Notably, its profile reports 2,500 household toilets and 2,300 tap connections for these 1,464 households.

**Planning and Financial Execution**
The Gram Panchayat has 582 planned activities, but 356 of these have no cost attached. Its planned cost is Rs 1.66 crore, the lowest among the 20 Gram Panchayats sampled. Of this, Rs 1.04 crore is untied grant and Rs 61.52 lakh is tied grant.

Financial execution is low:
* **Sanctions:** Rs 99.95 lakh has been sanctioned. This is distributed across LSDG themes, with Theme 6 (Self-sufficient Infrastructure) accounting for the largest share at Rs 38.88 lakh.
* **Spending:** Total spending on planned activities is Rs 75.12 lakh, which is Rs 90.62 lakh below the planned cost. This underspend is most significant in Sanitation (Rs 28.32 lakh below plan) and Drinking Water (Rs 25.12 lakh below plan).
* **Sanction vs. Spend:** Spending is also Rs 24.83 lakh below the sanctioned amount. The largest gaps between sanction and spend are in Sanitation (Rs 9.19 lakh) and Drinking Water (Rs 7.47 lakh).

**Work Progress and Documentation**
There is a significant backlog in project completion:
* **Status:** No works are marked as completed. Currently, 92 works are ongoing, including 57 works from 2022-2023 or earlier.
* **Abandoned Works:** 9 works are marked abandoned, with a planned value of Rs 9.50 lakh; 5 of these were planned in 2020-2021.
* **Approvals:** Only 94 of the 582 activities (16.2%) have an administrative approval on file, and 94 have a technical approval. Approvals were granted by the Sarpanch (65), Gram Panchayat (27), and BDO (2).
* **Evidence:** Only 53 activities have photo evidence.

**Data Gaps and Recording Patterns**
There are substantial omissions in the records:
* **Fund Components:** 488 activities (83.8%) have no fund component on file. Consequently, 72.6% of the underspend (Rs 65.78 lakh) is associated with "(not recorded)" fund components.
* **Beneficiaries:** 100% of the expected beneficiaries (10,455 people) are listed under "(not recorded)" schemes.
* **Themes:** 53 activities with a planned cost of Rs 14.68 lakh have no LSDG theme mapped.

### GEO-18 - Is Laxmipur behind on anything?

- used 6 of 6 findings, 299 words, 14 sentences, 21.4 words per sentence, 34 figures, 38% of the handed figures, 1 tries
- place facts used (10 of 62): A1, A3, A5, A7, A2, F1, E2, E1, E5, H1

Laxmipur block has 808 planned activities, with a planned cost of Rs 3.36 crore. While its spending of Rs 1.75 crore is the 6th highest of 16 blocks, it remains Rs 1.61 crore below the planned amount.

The following patterns are evident in the records:

**Planning and Execution Gaps**
A significant portion of the planning is underspecified, with 447 activities (55.3%) having no cost attached. Furthermore, only 166 of the 808 activities (20.5%) have an administrative approval on file. Execution is stalled, as no works are marked completed, and 167 works are currently marked ongoing. This includes 90 works from 2022-2023 or earlier that remain ongoing, although 91.0% (Rs 96.18 lakh of Rs 1.06 crore) of their planned cost has been spent.

**Budgetary Underspend**
The gap between planning and spending (Rs 1.61 crore) is distributed across several areas:
* **By Theme and Focus:** The largest shortfalls are in Theme 4 - Water Sufficient Village (Rs 51.55 lakh below plan) and Drinking water (Rs 48.04 lakh below plan). Sanitation also shows a significant gap at Rs 44.29 lakh below plan.
* **By Year:** The most significant deficits are in 2025-2026 (Rs 65.79 lakh below plan) and 2023-2024 (Rs 61.40 lakh below plan).
* **By Asset:** Drinking water supply structures (Rs 34.96 lakh) and Liquid Waste Management (Rs 23.14 lakh) are the largest contributors to the underspend.

**Sanction and Approval Issues**
There is a notable lack of documentation regarding sanctioning authorities. Of the Rs 1.61 crore total underspend against the plan, 90.1% (Rs 1.45 crore) is linked to activities where no sanctioning authority was recorded. Additionally, 5 activities have an approval cost recorded but no corresponding approval record on file. When measuring spending against sanctions, Drinking water is the primary outlier, accounting for 62.1% (Rs 9.93 lakh) of the total shortfall.

### GEO-19 - Mendarajpur - show me what the analysis found.

- used 5 of 8 findings, 312 words, 17 sentences, 18.4 words per sentence, 40 figures, 33% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (13 of 61): A1, A3, A2, A5, C, D, A4, E1, E2, E5, E3, G1, G3

Mendarajpur Gram Panchayat has 623 planned activities, with a planned cost of Rs 3.19 crore. However, 421 of these activities (67.6%) have no cost attached. The total expenditure on planned activities is Rs 1.32 crore, leaving a gap of Rs 1.88 crore below plan. This shortfall is heavily concentrated in records where the sanctioning authority is not recorded, which account for 78.5% (Rs 1.47 crore) of the gap.

Spending patterns show significant variance across themes and years. The largest spending gaps against plan are found in 2025-2026 (39.7% or Rs 74.56 lakh) and 2023-2024 (33.1% or Rs 62.24 lakh). In terms of focus areas, Water Conservation has the highest gap against plan at 21.7% (Rs 40.75 lakh), and indeed has nothing spent against a plan of Rs 40.75 lakh. Agriculture (Rs 10.00 lakh planned) and Land improvement (Rs 10.00 lakh planned) also show nothing spent.

Regarding funding and approvals:
* **Grants:** Untied grants account for Rs 2.60 crore (81.2%) of the planned cost, with the largest share in Theme 6 - Self-sufficient Infrastructure in Village at Rs 1.04 crore. Tied grants total Rs 59.89 lakh (18.8%), primarily allocated to Drinking water (Rs 30.27 lakh) and Sanitation (Rs 28.87 lakh).
* **Sanctions:** Rs 1.72 crore has been sanctioned for activities with an approval on file. However, spending remains below sanction in several areas, notably Sanitation (Rs 9.04 lakh below sanction) and Drinking water (Rs 8.88 lakh below sanction).
* **Execution:** 131 works are marked ongoing, while no works are marked completed. Specifically, 66 works planned in 2022-2023 or earlier remain ongoing, with Rs 88.40 lakh of their Rs 1.07 crore planned cost spent (83.0%). Eight works are marked abandoned, seven of which were planned in 2020-2021.

Financial reconciliation shows the cashbook reports Rs 3.06 crore received and Rs 3.44 crore paid out. Only 38.3% of these payments are linked to a planned activity.

What the officer sees instead:

```
Mendarajpur Gram Panchayat
- Mendarajpur Gram Panchayat has 623 planned activities, the 10th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 3.19 crore, the 10th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- 421 of them (67.6%) have no cost attached.
- It spent Rs 1.32 crore on planned activities, the 10th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Water Conservation: 8 activities and Rs 40.75 lakh planned, with nothing spent.
- Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%).
- Rs 1.72 crore has been sanctioned for the activities with an approval on file, the 7th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- 131 works are marked ongoing, the 5th most of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 66 works planned in 2022-2023 or earlier are still marked ongoing. Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%).
- 8 works are marked abandoned, with Rs 5.34 lakh planned on them. 7 of them were planned in 2020-2021.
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

- used 4 of 8 findings, 250 words, 13 sentences, 19.2 words per sentence, 27 figures, 31% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 61): A1, A3, A7, A4, A5, A6, G3, D, E1, E2, E3, F1, F2, G1

Sharagada Gram Panchayat has the highest number of planned activities among the 20 Gram Panchayats in this sample, with 920. However, 722 of these (78.5%) have no cost attached.

**Financial Execution and Planning**
The planned cost is Rs 6.51 crore, and spending is Rs 4.63 crore below plan. This gap is heavily concentrated in "Theme 6 - Self-sufficient Infrastructure in Village," which accounts for Rs 3.36 crore of the total underspend. Chronologically, the 2020-2021 period accounts for 54.9% of the total underspend, or Rs 2.54 crore.

While Sharagada has the highest sanctioned amount for activities with an approval on file (Rs 2.74 crore) and the highest spending on planned activities (Rs 1.88 crore), its overall spending is only 28.9% of the planned cost. Notably, only 29.7% of payments are linked to a planned activity.

**Work Status and Resource Allocation**
Regarding funding sources, the planned cost consists of Rs 5.00 crore in untied grants, with "Maintenance" accounting for 85.0% (Rs 4.25 crore) of that amount.

The project pipeline shows the following:
* **Ongoing and Completed Works:** 85 works are marked ongoing, but no works are marked completed. A significant portion of spending—Rs 2.07 crore (72.7%)—is concentrated in works marked as "WORK ONGOING".
* **Abandoned Works:** 19 works are marked abandoned, with a planned cost of Rs 1.19 crore.
* **Approvals:** 93 activities have an administrative approval on file and 93 have a technical approval on file. 

The Gram Panchayat's cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.

What the officer sees instead:

```
Sharagada Gram Panchayat
- Sharagada Gram Panchayat has 920 planned activities, the most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 6.51 crore, the 4th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Spending is Rs 4.63 crore below plan.
- Rs 2.74 crore has been sanctioned for the activities with an approval on file, the highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 1.88 crore on planned activities, the highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 28.9% of the planned cost, the 7th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- 29.7% of the payments are linked to a planned activity, the 6th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- Of the planned cost, Rs 1.50 crore is tied grant (23.1%) and Rs 5.00 crore is untied grant (76.9%).
- 85 works are marked ongoing, the 5th fewest of 20 Gram Panchayats. The middle value is 95.5.
- No works are marked completed.
- 19 works are marked abandoned, with Rs 1.19 crore planned on them. 6 of them were planned in 2025-2026.
- 93 of the 920 activities (10.1%) have an administrative approval on file, the 7th fewest of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 93 activities have a technical approval on file.
- Its cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.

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

- used 8 of 8 findings, 282 words, 15 sentences, 18.8 words per sentence, 31 figures, 36% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (12 of 63): A1, A3, A2, A7, A5, F1, F2, A4, E1, E2, E5, E3

Attabira block, which contains Hirlipali Gram Panchayat, has 777 planned activities with a planned cost of Rs 2.46 crore. Of these, 563 activities have no cost attached, and 688 activities have no scheme on file. 

Financial execution shows a gap of Rs 1.27 crore below plan. This shortfall is primarily associated with records where the sanctioning authority is not recorded, accounting for Rs 1.17 crore of the gap. When broken down by focus area, Drinking water has the largest shortfall at Rs 35.94 lakh below plan, followed by Sanitation at Rs 23.84 lakh below plan. Across fiscal years, the largest shortfall was in 2023-2024 at Rs 47.21 lakh below plan.

The block has spent Rs 1.19 crore on planned activities, with spending linked to planned activities totaling Rs 1.06 crore across six fiscal years. The highest linked spending occurred in 2023-2024 (Rs 26.50 lakh) and 2022-2023 (Rs 25.73 lakh).

Regarding work status and approvals:
* **Approvals:** 89 activities have an administrative approval on file and 89 have a technical approval on file. Rs 1.25 crore has been sanctioned for activities with an approval on file.
* **Ongoing and Completed Works:** 89 works are marked ongoing, and no works are marked completed. Notably, 52 works planned in 2022-2023 or earlier remain ongoing, with Rs 63.37 lakh of their Rs 70.00 lakh planned cost spent.
* **Abandoned Works:** There are 29 abandoned activities, with 16 of them planned in 2022-2023. This fiscal year accounts for 55.2% of abandoned activities in the block. Specifically, Attabira accounts for 100.0% of abandoned activities within the Agriculture focus area and 91.2% of planned money on abandoned works in the Markets and fairs focus area, totaling Rs 10.30 lakh.

What the officer sees instead:

```
Attabira block
- Attabira block has 777 planned activities, the 8th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 2.46 crore, the 4th lowest of 16 blocks. The middle value is Rs 4.48 crore.
- 563 of them (72.5%) have no cost attached.
- Spending is Rs 1.27 crore below plan.
- It spent Rs 1.19 crore on planned activities, the 5th lowest of 16 blocks. The middle value is Rs 1.40 crore.
- 89 of the 777 activities (11.5%) have an administrative approval on file, the 4th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 89 activities have a technical approval on file.
- Rs 1.25 crore has been sanctioned for the activities with an approval on file, the 6th lowest of 16 blocks. The middle value is Rs 1.51 crore.
- 89 works are marked ongoing, the 5th fewest of 16 blocks. The middle value is 104.
- No works are marked completed.
- 52 works planned in 2022-2023 or earlier are still marked ongoing. Rs 63.37 lakh of their Rs 70.00 lakh planned cost has been spent (90.5%).
- 29 works are marked abandoned, with Rs 40.19 lakh planned on them. 16 of them were planned in 2022-2023.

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

- used 7 of 7 findings, 138 words, 7 sentences, 19.7 words per sentence, 6 figures, 38% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 59): A1, A2, A3, A4, A5, A6, A7

Lahunipara block exhibits several exceptions compared to the patterns observed across other blocks regarding how funds are planned and spent.

The block deviates from the general trend seen in nearly all other blocks regarding output type values. While most blocks see Code 101 and Code 105 leading in planned cost, untied grant planning, and spending on general components, Lahunipara follows a different pattern. Additionally, while Code 101 and Code 105 typically have the lowest spending measured against plan in most blocks, in Lahunipara, the lowest spending is seen in Code 101 and Code 104.

Similarly, Lahunipara is an exception regarding "type of work" values. In most blocks, "Maintenance" and "New/Fresh" lead in both planned cost and untied grant planning, and they typically have the lowest spending measured against plan. Lahunipara does not follow any of these three patterns.

What the officer sees instead:

```
Lahunipara block
- Lahunipara block has 582 planned activities, the 6th fewest of 16 blocks. The middle value for these 16 is 712.
- 356 of them (61.2%) have no cost attached.
- Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 99.95 lakh has been sanctioned for the activities with an approval on file, the 3rd lowest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 45.3% of the planned cost, the 7th highest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 90.62 lakh below plan.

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

- used 0 of 8 findings, 270 words, 16 sentences, 16.9 words per sentence, 37 figures, 22% of the handed figures, 2 tries
- place facts used (22 of 60): A1, A3, A2, A5, A6, A7, F1, F2, A4, G3, H1, E2, E1, E5, E3, E4, CT, CT, C, D, DS, D

Sheragada block has 920 planned activities, with a planned cost of Rs 6.51 crore, the 4th highest of 16 blocks. However, 722 of these activities (78.5%) have no cost attached. Total spending on planned activities is Rs 1.88 crore, which is 28.9% of the planned cost. This spending is Rs 4.63 crore below plan.

The financial and administrative records show several gaps:
* **Approvals and Execution:** Only 93 of the 920 activities (10.1%) have an administrative approval on file, and 93 activities have a technical approval on file. While Rs 2.74 crore has been sanctioned for activities with an approval on file, only 29.7% of the payments in the cashbook are linked to a planned activity. Additionally, 5 activities have an approval cost recorded but no approval record.
* **Work Status:** No works are marked completed. There are 85 works marked ongoing, including 36 works planned in 2022-2023 or earlier. 19 works are marked abandoned, with Rs 1.19 crore planned on them.
* **Documentation:** 80 activities have photo evidence via 195 uploads.

Planning is heavily concentrated in "Theme 8 - Village with Good Governance" with 461 activities and "Theme 6 - Self-sufficient Infrastructure in Village" with 243 activities. Notably, the 460 activities under the Poverty Allevation Programme and the 461 activities under Theme 8 have had nothing spent.

Funding is primarily driven by untied grants (Rs 5.00 crore or 76.9%) compared to tied grants (Rs 1.50 crore or 23.1%). Sanctions are dominated by the XV Finance Commission, with 71 approvals totaling Rs 2.15 crore. The Gram Panchayat is the primary sanctioning authority, accounting for 84 of the approvals on file.

### GEO-29 - How is Khordha district doing overall?

- used 0 of 8 findings, 318 words, 14 sentences, 22.7 words per sentence, 45 figures, 13% of the handed figures, 2 tries
- place facts used (25 of 63): I4, A3, A5, A6, A7, A1, A2, A4, F1, E1, E5, E2, E3, G1, G3, H1, H2, CT, CT, CT, C, C, C, C, C

Khordha district, representing one block and three Gram Panchayats in this data, has a planned cost of Rs 5.95 crore, which is the 5th highest of 9 districts. The district has spent Rs 3.33 crore on planned activities, meaning spending is 55.9% of the planned cost —the highest percentage among 9 districts. However, this leaves spending at Rs 2.63 crore below plan.

**Planning and Execution**
The district has 1,316 planned activities, the 4th most of 9 districts, but 546 of these (41.5%) have no cost attached. While Rs 4.06 crore has been sanctioned for activities with approval on file, only 355 activities (27.0%) have an administrative approval on file. 

Work progress shows a high number of ongoing projects: 353 works are marked ongoing, and 145 works planned in 2022-2023 or earlier remain ongoing. In contrast, only 1 work is marked completed, and 21 works are marked abandoned, with Rs 36.38 lakh planned for them.

**Financial and Theme Patterns**
There is a significant gap between overall payments and planned activities. The cashbook shows Rs 13.97 crore received and Rs 14.41 crore paid out, yet only 23.1% of payments are linked to a planned activity, the lowest among 9 districts. Additionally, 48 activities have an approval cost recorded without a corresponding approval record, and 77 activities have no LSDG theme mapped, representing a planned cost of Rs 59.20 lakh.

Spending varies by theme:
* **Self-sufficient Infrastructure in Village (Theme 6):** 620 activities, Rs 2.44 crore planned, Rs 1.52 crore spent.
* **Water Sufficient Village (Theme 4):** 113 activities, Rs 1.23 crore planned, Rs 76.04 lakh spent.
* **Clean and Green Village (Theme 5):** 328 activities, Rs 1.27 crore planned, Rs 56.77 lakh spent.
* **Zero Spending:** No funds were spent on Water Conservation (Rs 11.46 lakh planned), Poverty Allevation Programme (Rs 9.00 lakh planned), Animal Husbandry (Rs 1.64 lakh planned), Rural Electrification (Rs 12,000 planned), and Libraries (Rs 10,500 planned).

### GEO-30 - What has the analysis found in Koraput?

- used 7 of 8 findings, 348 words, 17 sentences, 20.5 words per sentence, 46 figures, 47% of the handed figures, 2 tries
- place facts used (19 of 63): A1, A3, A2, A7, A6, C, J, J, F1, F2, D, E1, E2, E3, E5, E4, D, DS, DS

Koraput district has 1,455 planned activities, with a planned cost of Rs 9.51 crore. Of these, 695 activities have no cost attached, with 447 of those in Laxmipur block and 248 in Boipariguda block. Spending is Rs 6.36 crore below plan, with Boipariguda accounting for 74.7% of this gap (Rs 4.75 crore).

**Financial and Planning Patterns**
There is a significant gap between planning and execution, particularly in the 2023-2024 period, which accounts for 51.5% of the district's planned cost (Rs 4.90 crore) and 69.2% of the total spending gap (Rs 4.40 crore below plan). Overall, spending is 33.2% of the planned cost.

Concentrations in under-spending are evident in specific sectors and locations:
* **Rural Housing:** This sector is 0.0% in terms of the spending-to-plan ratio and accounts for 95.7% of the spending gap for rural housing across nine districts (Rs 2.13 crore below plan). Total planned cost for rural housing was Rs 2.13 crore, with nothing spent.
* **Drinking Water:** This is the second largest contributor to the district's spending gap at Rs 1.74 crore below plan.
* **Block Variation:** Boipariguda has a planned cost of Rs 6.15 crore and spent Rs 1.41 crore (22.8% of the plan), while Laxmipur planned Rs 3.36 crore and spent Rs 1.75 crore (52.1% of the plan).

**Approvals and Execution**
Of the 1,455 activities, 281 have an administrative approval on file and 281 have a technical approval on file. Approvals on file were issued by the Sarpanch (256) and BDO (25).

Regarding work status:
* 282 works are marked ongoing, but no works are marked completed or abandoned.
* 154 works from 2022-2023 or earlier remain marked ongoing; these have spent Rs 1.80 crore of their Rs 2.00 crore planned cost (90.1%).
* 244 activities have photo evidence.

**Funding Sources**
The planned cost consists of Rs 7.74 crore in untied grants (81.3%) and Rs 1.78 crore in tied grants (18.7%). Boipariguda accounts for 67.6% of the planned untied grants (Rs 5.23 crore). Sanctions include Rs 2.24 crore from the XV Finance Commission and Rs 1.26 crore from the 5th State Finance Commission.

### GEO-32 - Sundergarh district - what should I look at?

- used 8 of 8 findings, 333 words, 16 sentences, 20.8 words per sentence, 40 figures, 38% of the handed figures, 1 tries
- place facts used (14 of 64): A1, A2, A3, D, A5, A7, A4, E2, E1, E5, E3, F1, F2, E4

In Sundargarh district, there are 1,129 planned activities, though 623 of these (55.2%) have no cost attached. The planned cost is Rs 3.88 crore, of which Rs 2.59 crore is untied grant (66.7%) and Rs 1.29 crore is tied grant (33.3%). 

**Spending and Sanctions**
Total spending on planned activities is Rs 1.69 crore, which is Rs 2.19 crore below the plan. This shortfall is largely seen in Karuabahal (Rs 1.28 crore below plan) and Haldikudar (Rs 90.62 lakh below plan). In terms of focus areas, the largest gaps between spending and plan are in Drinking water (Rs 64.45 lakh below plan) and Sanitation (Rs 55.17 lakh below plan).

Regarding sanctions, Rs 2.07 crore has been sanctioned for activities with an approval on file. Spending is Rs 37.66 lakh below these sanctions, with the largest gaps occurring in Sanitation (Rs 12.29 lakh below sanction) and Drinking water (Rs 8.79 lakh below sanction).

**Planning and Resource Allocation**
Untied grants are heavily concentrated in "Theme 6 - Self-sufficient Infrastructure in Village," which accounts for 52.9% (Rs 1.37 crore) of the total untied grant planned. When looking at specific focus areas for untied grants, Roads is the largest at 22.3% (Rs 57.84 lakh), followed by Drinking water at 13.8% (Rs 35.67 lakh). 

Actual voucher-linked spending is most prominent in Roads (Rs 39.90 lakh) and Drinking water (Rs 39.63 lakh).

**Project Execution and Documentation**
Current execution records show that no works are marked as completed. While 160 works are marked ongoing, 95 works planned in 2022-2023 or earlier remain ongoing, with 80.3% (Rs 94.33 lakh of Rs 1.18 crore) of their planned cost already spent. Additionally, 17 works have been marked as abandoned, with a planned cost of Rs 29.26 lakh.

Documentation gaps are significant:
* Only 162 activities (14.3%) have an administrative approval on file, and 162 have technical approval.
* Rs 1.81 crore of the spending gap below plan is associated with records where no sanctioning authority is recorded.
* Only 103 activities have photo evidence.

### L01 - What should I know about Kandhamal?

- used 5 of 8 findings, 347 words, 18 sentences, 19.3 words per sentence, 53 figures, 47% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (16 of 62): I4, A1, A3, A5, A6, A2, D, F1, F2, E1, E5, E3, E2, E4, G1, G3

Kandhamal district (represented by one block and one Gram Panchayat in this data ) shows low levels of planning and execution compared to other districts. It has 573 planned activities, the 2nd fewest of 9 districts. The planned cost is Rs 3.48 crore, the 2nd lowest of 9 districts. Spending on these activities is Rs 58.17 lakh, which is the lowest of 9 districts and represents 16.7% of the planned cost, also the lowest of 9 districts.

**Planning and Budgeting Patterns**
There are significant gaps in financial documentation. 241 activities (42.1%) have no cost attached, with 167 of these costless activities occurring in 2023-2024. Additionally, 437 activities (76.3%) have no scheme recorded on file and 437 activities (76.3%) have no fund component recorded.

Budgetary concentration is high:
* **Untied Grants:** Rs 2.80 crore is planned via untied grants, with Theme 6 (Self-sufficient Infrastructure in Village) accounting for 67.9% of this total (Rs 1.90 crore).
* **Tied Grants:** Tied grant planning totals Rs 68.50 lakh, with Drinking water accounting for 57.6% (Rs 39.48 lakh) and Sanitation for 42.4% (Rs 29.01 lakh).
* **Focus Areas:** The largest planned costs are for Drinking water (Rs 89.50 lakh) and Maintenance of community system (Rs 68.83 lakh).

**Execution and Implementation**
Administrative and technical approvals are limited, with only 136 activities (23.7%) having an administrative approval on file, the 2nd fewest of 9 districts. 136 activities also have a technical approval on file.

Project progress is slow:
* 132 works are marked ongoing, the 2nd fewest of 9 districts.
* 42 works planned in 2022-2023 or earlier remain ongoing, with Rs 24.82 lakh of their Rs 38.51 lakh planned cost spent (64.4%).
* 17 works are marked abandoned, with Rs 24.81 lakh planned on them; 16 of these were planned in 2022-2023.
* Only 3 works are marked completed out of 17 in the sample.

Documentation is the lowest among districts, with only 75 activities having photo evidence (239 uploads). Cashbook records show Rs 1.69 crore received and Rs 1.24 crore paid out, while 47.0% of payments are linked to a planned activity.

What the officer sees instead:

```
Kandhamal district
- Kandhamal district has 1 block and 1 Gram Panchayat in the data.
- Kandhamal district has 573 planned activities, the 2nd fewest of 9 districts. The middle value for these 9 is 1,129.
- Its planned cost is Rs 3.48 crore, the 2nd lowest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 58.17 lakh on planned activities, the lowest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 16.7% of the planned cost, the lowest of 9 districts. The middle value is 35.9%.
- 241 of them (42.1%) have no cost attached.
- Of the planned cost, Rs 68.50 lakh is tied grant (19.7%) and Rs 2.80 crore is untied grant (80.3%).
- 136 of the 573 activities (23.7%) have an administrative approval on file, the 2nd fewest of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 136 activities have a technical approval on file.
- 132 works are marked ongoing, the 2nd fewest of 9 districts. The middle value is 181.
- 42 works planned in 2022-2023 or earlier are still marked ongoing. Rs 24.82 lakh of their Rs 38.51 lakh planned cost has been spent (64.4%).
- 17 works are marked abandoned, with Rs 24.81 lakh planned on them. 16 of them were planned in 2022-2023.
- 3 works are marked completed, out of 17 in the whole sample.
- 75 activities have photo evidence (239 uploads), the fewest of 9 districts. The middle value is 166.
- Its cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out.
- 47.0% of the payments are linked to a planned activity, the 5th highest of 9 districts. The middle value is 47.0%.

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

- used 11 of 12 findings, 270 words, 11 sentences, 24.5 words per sentence, 44 figures, 67% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, expenditure patterns across the 16 blocks are generally distributed without any single block dominating total spending.

Across several datasets, spending is spread across 16 blocks:
* **Total Spending:** In the Gram Panchayat Report Card by Year, spending totals Rs 25.35 crore, with Bhubaneswar at 13.1% (Rs 3.33 crore) and Rangeilunda at 10.8% (Rs 2.73 crore). In Monthly Money Flows, spending linked to a planned activity totals Rs 24.00 crore, with Bhubaneswar at 13.6% (Rs 3.26 crore) and Rangeilunda at 10.7% (Rs 2.57 crore).
* **Fiscal Year Trends:** For 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh, led by Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh). For 2021-2022, this spending totals Rs 4.16 crore, led by Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh).
* **Plan Variances:** Spending measured against plan is Rs 51.96 crore below plan, with Rangeilunda at 17.5% (Rs 9.11 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan).

Bhubaneswar and Rangeilunda lead in several measures across 5/9 categories. Specifically, Bhubaneswar has the highest cashbook money paid out across 4/6 fiscal years.

Regarding operational patterns, spending linked to a planned activity is increasing over the calendar quarter in 9/16 blocks, though Barpali, Bheden, and Rangeilunda are exceptions. In 14/16 blocks, "WORK ONGOING" accounts for the majority of voucher-linked spending. Additionally, spending measured against plan is spread evenly across fund component values in 15/16 blocks, and spending measured against sanction is spread evenly across type of work values in 14/16 blocks.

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

- used 10 of 11 findings, 289 words, 13 sentences, 22.2 words per sentence, 23 figures, 36% of the handed figures, 1 tries

Analysis of water supply works across the 20-Gram-Panchayat sample reveals the following patterns:

**Budgetary and Spending Gaps**
There are significant gaps between planning, sanctions, and actual spending for "Drinking water supply structure" assets. Spending for this category is Rs 2.26 crore below plan and Rs 66.60 lakh below sanction. This category represents 47.8% (Rs 66.60 lakh) of the total underspending against sanctions within the "Theme 4 - Water Sufficient Village" LSDG theme. 

At the local level, Laxmipur has the largest gap against plan at Rs 34.96 lakh, while Andhrua has the largest gap against sanction at Rs 14.10 lakh. Across most districts (7/9), "Drinking water and Sanitation" are the lowest in spending measured against sanction among focus area values.

**Documentation and Administrative Issues**
There are notable omissions in record-keeping regarding sanctioning authorities. For "Drinking water supply structure" assets, 69.8% (Rs 1.58 crore) of the spending measured against plan is associated with records where the sanctioning authority is not recorded. Additionally, 100% (Rs 3.77 lakh) of planned money on abandoned works in this category is linked to records where the sanctioning authority is not recorded.

**Specific Asset and Funding Observations**
* **Abandoned Works:** Planned money on abandoned "Drinking water supply structure" works totals Rs 3.77 lakh. This is concentrated in Chikilli (Rs 2.15 lakh) and Govindapur (Rs 1.61 lakh).
* **SC Components:** Spending for SC-labelled components within "Drinking water supply structure" totals Rs 1.79 lakh, all of which is concentrated in Kalyansinghpur.
* **Vouchers:** Voucher-linked spending for this asset category totals Rs 2.42 crore, with the largest amounts in Sharagada (Rs 31.18 lakh) and Kalimela (Rs 20.83 lakh).
* **Planning Focus:** In 19 out of 20 Gram Panchayats, "Drinking water and Sanitation" lead in tied grant planning among focus areas.

### L04 - what should I know about Cuttack?

- used 7 of 8 findings, 349 words, 15 sentences, 23.3 words per sentence, 49 figures, 44% of the handed figures, 1 tries
- place facts used (19 of 63): A1, A3, A2, A5, A6, A7, D, A4, F1, F2, G1, G3, CT, C, C, E2, E1, E5, E3

Cuttack district has 1,104 planned activities, with a total planned cost of Rs 5.35 crore. However, 465 of these activities (42.1%) have no cost attached.

**Financial and Execution Overview**
The district spent Rs 2.17 crore on planned activities, which is 40.5% of the planned cost and Rs 3.18 crore below plan. Of the planned cost, Rs 3.69 crore is from untied grants (69.1%) and Rs 1.65 crore is from tied grants (30.9%). While Rs 2.33 crore has been sanctioned for activities with approval on file, only 181 of the 1,104 activities (16.4%) have an administrative approval on file, and 181 have a technical approval on file.

Notably, there is a significant gap between cashbook records and planned activities: the cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out, but only 23.8% of these payments are linked to a planned activity.

**Activity and Theme Patterns**
Planning is heavily concentrated in specific areas:
* **Themes:** Theme 6 (Self-sufficient Infrastructure in Village) accounts for 84.3% of untied grant planning (Rs 3.11 crore) and represents 481 activities with Rs 1.23 crore spent.
* **Focus Areas:** Sanitation has the highest volume of activities (343 activities), while Roads account for the highest share of untied grant planning at 41.6% (Rs 1.53 crore).
* **Spending:** Spending is highest for Roads (Rs 55.04 lakh spent ) and Drinking Water (Rs 49.66 lakh spent ).

**Work Status and Timeline**
No works are marked as completed. Currently:
* 181 works are marked ongoing.
* 90 works planned in 2022-2023 or earlier remain ongoing, with 92.1% (Rs 1.24 crore of Rs 1.34 crore) of their cost spent.
* 125 works are marked abandoned, with Rs 47.92 lakh planned; 95 of these were planned in 2023-2024.

**Local Distribution**
The data covers two Gram Panchayats:
* **Govindapur:** Holds 71.1% of the reported population (4,269 people) and accounts for 56.2% of the planned cost (Rs 3.00 crore), but also represents 65.3% of the spending deficit (Rs 2.07 crore below plan).
* **Dadhapatna:** Accounts for 43.8% of the planned cost (Rs 2.34 crore) and 42.9% of total spending (Rs 1.24 crore).

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 218 words, 9 sentences, 24.2 words per sentence, 31 figures, 59% of the handed figures, 1 tries

Analysis of sanction records across the 20-Gram-Panchayat sample as of 2026-09-11 reveals the following patterns:

**Sanctioning Authority and Distribution**
Sanction records are distributed across 9 districts, with Bargarh (362 sanctions, 17.7%) and Ganjam (356 sanctions, 17.5%) recording the highest volumes. When the Sarpanch is the sanctioning authority, the total sanctioned amount is Rs 16.77 crore, with the highest amounts in Khordha (Rs 3.64 crore, 21.7%) and Koraput (Rs 3.19 crore, 19.0%). However, when the BDO is the sanctioning authority, the total sanctioned amount of Rs 5.36 crore is highly concentrated, with Bargarh accounting for 68.8% (Rs 3.69 crore).

**Work Type and Output Patterns**
Across most districts, "New/Fresh" is the most frequent type of work by sanctioned amount (7/9 districts), with Khordha and Ganjam being exceptions. Regarding output types, Code 101 typically has the highest sanctioned amount in 7/9 districts, with exceptions in Khordha and Ganjam. In 8/9 districts, Code 101 and Code 105 lead in sanctioned amount, though in Malkangiri, Code 101 and Code 104 lead instead.

**Fiscal Year Trends**
In 5/9 districts, the sanctioned amount is decreasing over the fiscal year. Similarly, the average sanctioned amount per Gram Panchayat-year is decreasing over the fiscal year in 5/9 districts. For both patterns, Kandhamal is an exception where figures are increasing, while Khordha and Ganjam show no clear pattern,.

### L06 - What should I know about Kalimela?

- used 5 of 8 findings, 337 words, 17 sentences, 19.8 words per sentence, 48 figures, 43% of the handed figures, 2 tries
- place facts used (20 of 61): A1, A3, A2, A5, A6, A7, A4, F1, F2, G3, C, C, CT, CT, E1, E5, E3, E4, D, D

Kalimela block has 852 planned activities, with a planned cost of Rs 7.65 crore. Of these, 392 activities (46.0%) have no cost attached. Spending is Rs 1.76 crore, which is 23.0% of the planned cost and Rs 5.90 crore below plan. While Rs 2.08 crore has been sanctioned for activities with an approval on file, only 168 activities (19.7%) have an administrative approval on file and 168 activities have a technical approval on file.

Financial and administrative records show significant gaps in documentation. Approximately 72.7% of the planned cost (Rs 5.57 crore) is linked to records where the scheme is not recorded, and 80.3% of activities (684 activities) have no fund component on file. Furthermore, 33.3% of payments are linked to a planned activity.

Execution patterns across sectors and themes vary:
* **Spending by Focus Area:** Spending is most concentrated in Drinking water at Rs 70.85 lakh (34.3%) and Sanitation at Rs 41.40 lakh (20.0%). Other areas show significant gaps; for example, Land improvement has Rs 73.95 lakh planned with nothing spent, and Poverty allevation programme has Rs 37.09 lakh planned with nothing spent.
* **Theme-based Progress:** Theme 4 (Water Sufficient Village) has Rs 3.99 crore planned and Rs 65.19 lakh spent, while Theme 6 (Self-sufficient Infrastructure in Village) has Rs 2.27 crore planned and Rs 51.51 lakh spent.
* **Asset Categories:** The largest planned costs are for Uncategorised assets at Rs 2.14 crore (28.0%) and Water Sources & Structures at Rs 1.83 crore (23.9%).
* **Activity Types:** Spending is almost entirely concentrated in Public Works at Rs 2.06 crore (100.0%).

Regarding work status and timelines, 154 works are marked ongoing, including 55 works planned in 2022-2023 or earlier. There are 22 abandoned works with a planned cost of Rs 2.72 lakh, 21 of which were planned in 2024-2025. 129 activities have photo evidence.

Funding is primarily driven by untied grants at Rs 6.73 crore (87.9%), with tied grants accounting for Rs 92.28 lakh (12.1%). Approvals on file were granted by the BDO (91) and Sarpanch (72).

### L07 - How are untied funds being used?

- used 14 of 15 findings, 340 words, 16 sentences, 21.2 words per sentence, 45 figures, 47% of the handed figures, 2 tries

Analysis of untied fund usage across the 20-Gram-Panchayat sample reveals the following patterns:

**Planning and Allocation Patterns**
Planning is heavily concentrated in Theme 6 - Self-sufficient Infrastructure in Village, which has the highest untied grant planned among LSDG theme values for 18/20 Gram Panchayats. Within Theme 6, untied grant planned totals Rs 30.07 crore, with Public Works accounting for 99.7% (Rs 29.98 crore). A significant portion of this planning lacks scheme details: (not recorded) accounts for 62.6% (Rs 18.84 crore) of the untied grant planned in Theme 6.

In Theme 8 - Village with Good Governance, untied grant planned totals Rs 3.57 crore. This is concentrated in Buildings, which accounts for 74.2% (Rs 2.64 crore). The focus areas for Theme 8 are GP Office Infrastructure at 57.3% (Rs 2.04 crore) and Poverty allevation programme at 42.7% (Rs 1.52 crore).

Across most LSDG theme values (6/7), New/Fresh has the highest untied grant planned among type of work values. Additionally, Maintenance and New/Fresh lead in untied grant planned among type of work values across 8/9 districts. For most Gram Panchayats (18/20), Code 101 and Code 105 are the leading output type values for untied grant planned.

**Geographic and Demographic Concentration**
Certain allocations are highly concentrated in specific locations. In the Rural housing focus area, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore untied grant planned. Similarly, within Beneficiary Oriented Programmes, Boipariguda accounts for 66.4% (Rs 2.29 crore) of the Rs 3.44 crore untied grant planned.

Regarding beneficiaries, ALL/ General public accounts for the majority of untied grant planned across all social composition groups.

**Spending and Execution in Theme 8**
In Theme 8 - Village with Good Governance, untied funds dominate spending:
* Untied grants account for 88.3% (Rs 1.19 crore) of the Rs 1.35 crore total spending, general component.
* Untied grants account for 92.9% (Rs 1.07 crore) of the Rs 1.15 crore total voucher-linked spending.
* Regarding spending measured against sanction, Untied grants account for 63.5% (Rs 13.35 lakh) of the Rs 21.03 lakh total below sanction.

### MEA-02 - What does the analysis say about photo evidence?

- used 18 of 20 findings, 329 words, 17 sentences, 19.4 words per sentence, 35 figures, 37% of the handed figures, 1 tries

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, the patterns regarding photo evidence are as follows:

**General Distribution and Trends**
Across the sample, 1,675 activities have photo evidence. These are spread across the Gram Panchayats, with Laxmipur holding the highest share at 9.4% (158 activities) and Kalimela at 7.7% (129 activities). All these activities with photo evidence are categorized as "Costed".

System-wide, the following patterns are most frequent among geotagged photo uploads:
* **Authority and Funding:** The Sarpanch is the majority sanctioning authority across all fiscal years and holds the highest number of activities with photo evidence across 6 of 7 LSDG themes. Tied Grants account for the majority of uploads across all social composition groups.
* **Scheme and Focus:** The XV Finance Commission is the lead scheme for uploads in 5 of 6 fiscal years. In this scheme, 1,254 activities have photo evidence, with 7,090 total photo uploads. Drinking Water and Sanitation is the leading focus area for uploads in 5 of 6 fiscal years.
* **Work Status and Type:** "WORK ONGOING" is the majority activity status for uploads in 17 of 20 Gram Panchayats. "Code 101" is the dominant output type across 19 of 20 Gram Panchayats and leads in 8 of 9 districts, often alongside "Code 105". In 8 of 9 districts, "Maintenance" and "New/Fresh" are the leading types of work.

**Concentration in Specific Categories**
Photo evidence is highly concentrated in certain narrow categories:
* **LSDG Theme 8 (Good Governance):** There are 59 activities with photo evidence. These are exclusively "Public Works", with 83.1% (49 activities) specifically related to "GP Office Infrastructure".
* **Limited Categories:** Photo evidence is rare in other areas. For example, only 2 activities in the "Uncategorised" asset category have photo evidence, both of which are in Dadhapatna. Similarly, in the "Agriculture" focus area, only 1 activity has photo evidence, located in Itipur. Beneficiary Oriented Programmes show very low evidence, with only 2 activities across Govindapur (1) and Itipur (1).

### MEA-03 - Anything about technical sanction?

- used 15 of 17 findings, 362 words, 15 sentences, 24.1 words per sentence, 37 figures, 53% of the handed figures, 1 tries

Analysis of technical sanctions across the 20-Gram-Panchayat sample as of 2026-09-11 reveals the following patterns:

**Authority and Funding Sources**
Across all fiscal years, the Sarpanch is the primary sanctioning authority for activities with technical approval. Specifically, within the "Self-sufficient Infrastructure in Village" theme (Theme 6), the Sarpanch accounts for 63.0% of technical approvals (413 activities). 

Regarding funding, the XV Finance Commission accounts for the majority of activities with technical approval across most fiscal years, with the exception of 2024-2025. This concentration is particularly high in the "Water Sufficient Village" theme (Theme 4), where the XV Finance Commission accounts for 83.2% of technical approvals (475 activities). In contrast, technical approvals in the "Self-sufficient Infrastructure in Village" theme (Theme 6) are more distributed between the XV Finance Commission (52.4% or 344 activities) and the 5th State Finance Commission (45.4% or 298 activities). Across all social composition groups, Tied Grants have the highest activities with technical approval.

**Work Characteristics and Distribution**
Technical approvals are most prevalent in the "Drinking water and Sanitation" focus area across all fiscal years. In terms of activity status, "WORK ONGOING" accounts for the majority of technical approvals in 17 out of 20 Gram Panchayats, though this does not hold for Boipariguda, Chikilli, or Laxmipur.

Regarding output types, Code 101 is the dominant category for technical approvals in 19 out of 20 Gram Panchayats (excluding Chikilli). This is mirrored at the district level, where Code 101 and Code 105 lead in 7 out of 9 districts, while Sundargarh and Malkangiri see leadership from Code 101 and Code 104.

**Demographic and Geographic Observations**
* **Gram Panchayats:** Chikilli has the lowest number of activities with technical approval across 5 of 6 fiscal years, except for 2023-2024.
* **Population Size:** Across 6 of 7 LSDG themes, population bands of "10,000 people and above" and "Under 2,500 people" have the lowest activities with technical approval. 
* **Social Composition:** "Mixed" social composition groups account for the majority of technical approvals across all fiscal years. For most social composition groups (2 of 3), these records peaked in 2024-2025. However, the "Other" social composition group has the lowest activities with technical approval among tied or untied grant values.

### MEA-05 - How is the tied grant behaving?

- used 19 of 20 findings, 283 words, 10 sentences, 28.3 words per sentence, 42 figures, 29% of the handed figures, 2 tries

Across the sample, Tied Grant planned totals are Rs 10.91 crore across 19 Gram Panchayats. The majority of this planned amount is concentrated under the Sarpanch as the sanctioning authority, accounting for 56.7% (Rs 6.19 crore), a pattern seen across most fiscal years (5/6).

Planned totals for Tied Grants across fiscal years are as follows:
* 2020-2021: Rs 3.12 crore 
* 2021-2022: Rs 3.26 crore 
* 2022-2023: Rs 3.13 crore 
* 2023-2024: Rs 2.46 crore 
* 2024-2025: Rs 2.52 crore 
* 2025-2026: Rs 3.18 crore 

Regarding work types and status, Tied Grant planned totals are Rs 11.58 crore for New/Fresh works, Rs 5.49 crore for Maintenance, and Rs 10.98 crore for activities where work is ongoing. Additionally, Rs 4.36 crore is planned for activities with a status of Activity Approved, and Rs 8.82 crore is allocated under LSDG theme Theme 5 - Clean and Green Village. Code 101 accounts for the majority of tied grant planned among output type values, and together with Code 105, it leads in planned totals across 18/20 Gram Panchayats.

At the Gram Panchayat level, Sharagada has planned totals of Rs 1.13 crore, while Bheden's planned totals reach Rs 79.27 lakh in the 2025-2026 fiscal year and Rs 1.54 crore for New/Fresh work. In Sharagada, the Gram Panchayat sanctioning authority accounts for 63.4% (Rs 95.21 lakh) of the Rs 1.50 crore planned. For work specifically designated for "st", Kalyansinghpur accounts for 95.8% (Rs 25.07 lakh) of the Rs 26.16 lakh planned.

Regarding spending performance, within the Gram Panchayat sanctioning authority, spending measured against plan is Rs 52.53 lakh below plan across 3 tied or untied grant values. Of this, Tied grants account for 55.4% (Rs 29.10 lakh below plan).

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 324 words, 12 sentences, 27.0 words per sentence, 34 figures, 44% of the handed figures, 1 tries

Analysis of untied grant planning and spending for the 20-Gram-Panchayat sample as of 2026-09-11 reveals the following patterns:

**Data Gaps in Administrative Records**
There are significant gaps in the recording of sanctioning authorities and schemes. For the 2023-2024 fiscal year, 85.5% of untied grant planned totals (Rs 16.48 crore) have no sanctioning authority on file. This pattern is also evident within "Theme 6 - Self-sufficient Infrastructure in Village," where (not recorded) accounts for 62.6% of planned totals (Rs 18.84 crore), and within Gram Panchayat Biswamathpur, where (not recorded) accounts for 86.9% (Rs 6.73 crore). Additionally, in Gram Panchayat Bheden, 80.7% of planned totals (Rs 4.37 crore) lack a recorded scheme.

**Concentration of Planning and Expenditure**
Untied grant planning is highly concentrated in specific areas:
* **Geography:** In the Rural housing focus area, Boipariguda accounts for 95.7% of the planned totals (Rs 2.13 crore).
* **LSDG Themes:** "Theme 8 - Village with Good Governance" spending (general component) is concentrated in Untied grants, which account for 88.3% (Rs 1.19 crore). 
* **Other Categories:** Within tied or untied grant Other, planned totals of Rs 1.02 crore are spread across 8 Gram Panchayats, with Mendarajpur accounting for 40.5% (Rs 41.10 lakh).

**General Planning Trends**
Consistent patterns emerge across the sample regarding the nature of works:
* **Output and Themes:** In 19 of 20 Gram Panchayats, Code 101 accounts for the majority of untied grant planned among output type values. In 18 of 20 Gram Panchayats, Code 101 and Code 105 are the leading output types, and "Theme 6 - Self-sufficient Infrastructure in Village" is the leading LSDG theme.
* **Beneficiaries and Work Type:** Across all social composition groups, "ALL/ General public" and "General" lead in terms of who the work is for. In 8 of 9 districts, "Maintenance" and "New/Fresh" are the leading types of work.
* **Social Composition:** In 5 of 6 fiscal years, "Mixed" accounts for the majority of untied grant planned among social composition groups.

### MEA-07 - What is happening with receipts?

- used 13 of 19 findings, 249 words, 12 sentences, 20.8 words per sentence, 48 figures, 41% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Regarding the analysis of receipts across the 20-Gram-Panchayat sample, the findings indicate the following patterns:

**Distribution and Volume of Receipts**
Overall, there were 3,911 receipt vouchers, with a total cashbook money received of Rs 66.48 crore. At the block level, Bhubaneswar recorded the highest number of receipt vouchers at 25.9% (1,013 vouchers) and has the highest cashbook money received among blocks across most fiscal years (4/6). Within the Bargarh district, receipt vouchers are concentrated in Bheden, which accounts for 68.7% (498 vouchers).

Annual receipt voucher totals across the sample Gram Panchayats were 816 in FY 2020-2021, 776 in FY 2021-2022, 626 in FY 2022-2023, 573 in FY 2023-2024, 555 in FY 2024-2025, and 565 in FY 2025-2026.

**Temporal and Seasonal Patterns**
A significant concentration of receipt activity often occurs in March. Specifically:
* In FY 2020-2021, 31.9% (260 vouchers) occurred in 2021-03.
* In FY 2023-2024, 61.3% (351 vouchers) were recorded in 2024-03.
* In FY 2025-2026, 51.5% (291 vouchers) were recorded in 2026-03.
* In Gram Panchayat Mendarajpur, 27.7% (72 vouchers) occurred in 2025-03 and 21.2% (55 vouchers) in 2026-03.

Additionally, receipt vouchers and cashbook money received show a seasonal pattern (PERIOD_12) over calendar months across most population size bands (3/4).

**General Trends and Demographics**
Cashbook money received and the mean receipt amount are increasing across most time unit values (2/3). Across all fiscal years, the population size bands of "2,500 to 5,000 people" and "5,000 to 10,000 people" lead in both cashbook money received and receipt vouchers.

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

- used 14 of 14 findings, 379 words, 16 sentences, 23.7 words per sentence, 67 figures, 87% of the handed figures, 2 tries

Analysis of payment records as of 2026-09-11 reveals the following patterns:

**Seasonal Trends in Payments**
There is a consistent seasonal pattern (PERIOD_12) over the calendar month across multiple measures, including payment vouchers, cashbook money paid out, and the mean payment amount. This pattern is observed across most time unit values (2/3), with the exception of the fiscal year, which shows no clear pattern,,. 

This seasonality is also evident across different demographics and scales:
* It appears across most population size bands (3/4), except for those with 10,000 people and above, which show a different pattern.
* It is present across most social composition groups (2/3) for both cashbook money paid out and payment vouchers. Exceptions include SC-majority groups, which show no clear pattern for cashbook money and a different pattern for vouchers.

**Payment Volumes and Distribution**
Total cashbook money paid out across the 20 Gram Panchayats is Rs 68.58 crore,. The largest shares of this total are held by Andhrua at 10.0% (Rs 6.89 crore) and Sharagada at 9.2% (Rs 6.34 crore), while the remaining 18 account for Rs 55.35 crore. Andhrua also holds 10.4% of the total 8,529 vouchers.

Regarding specific totals and trends:
* Payment vouchers are increasing over several measures across most time unit values (2/3), except for the fiscal year.
* Spending linked to planned activities totals Rs 24.00 crore across 72 calendar months. The highest monthly totals are 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh).
* Payment vouchers total 8,529 across 72 calendar months, with the highest counts in 2026-03 at 5.8% (493 vouchers) and 2025-03 at 5.1% (436 vouchers).
* Cashbook money paid out totals Rs 68.58 crore across 72 calendar months, with the largest amounts in 2022-03 at 6.6% (Rs 4.49 crore) and 2026-03 at 5.9% (Rs 4.02 crore).

Local-level examples include:
* In block Rangeilunda, payment vouchers total 945, with peaks in 2026-03 at 19.5% (184 vouchers) and 2025-03 at 18.6% (176 vouchers).
* In Gram Panchayat Mendarajpur, cashbook money paid out totals Rs 3.44 crore, with peaks in 2026-03 at 18.5% (Rs 63.42 lakh) and 2025-03 at 14.8% (Rs 50.85 lakh).
* In Gram Panchayat Andhrua, payment vouchers total 884, with peaks in 2025-07 at 15.2% (134 vouchers) and 2025-03 at 7.0% (62 vouchers).

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 388 words, 17 sentences, 22.8 words per sentence, 55 figures, 67% of the handed figures, 2 tries

Regarding administrative approvals, the following patterns have been identified from the sample:

**General Administrative Trends**
The Sarpanch is the majority sanctioning authority for activities with administrative approval across all fiscal years and across most LSDG theme values (6/7), with the exception of Theme 1 - Poverty Free and Enhanced Livelihoods Village. In terms of schemes, the XV Finance Commission accounts for the majority of activities with administrative approval in most fiscal years (5/6), except for 2024-2025. Across most Gram Panchayats (17/20), the majority of these activities are listed as "WORK ONGOING", though Boipariguda, Chikilli, and Laxmipur are exceptions. 

**Output and Focus Area Patterns**
Code 101 accounts for the majority of activities with administrative approval among output type values in nearly all Gram Panchayats (19/20), except for Chikilli. Consequently, in most districts (7/9), Code 101 and Code 105 lead in these activities, while in Sundargarh and Malkangiri, Code 101 and Code 104 lead. Specifically, for output type Code 105, there are 558 activities with administrative approval across 20 Gram Panchayats, with Sharagada (11.1%, 62 activities) and Boipariguda (9.9%, 55 activities) having the highest shares. Conversely, output type Code 110 has only 2 activities with administrative approval across 20 Gram Panchayats, split between Boipariguda (50.0%, 1 activity) and Kalimela (50.0%, 1 activity). In terms of focus areas, Drinking water and Sanitation lead in activities with administrative approval across all fiscal years.

**LSDG Theme 8 (Village with Good Governance)**
Within Theme 8, there are 67 activities with administrative approval. These are highly concentrated in the following areas:
* **Activity Type:** Public Works accounts for 100.0% (67 activities).
* **Focus Area:** GP Office Infrastructure accounts for 79.1% (53 activities).
* **Recipient:** General accounts for 77.6% (52 activities).
* **Funding:** Untied grants account for 94.0% (63 activities).

Among the 16 blocks involved in Theme 8, Laxmipur has the highest share of these activities at 31.3% (21 activities).

**Additional Observations**
In the Gram Panchayat Profile - Who Lives There and What They Have, there are 2,101 approval records, with "Near" accounting for 68.9% (1,448 records). Regarding specific Gram Panchayat performance, Chikilli has the lowest activities with administrative approval across most fiscal years (5/6), except for 2023-2024. Finally, for most social composition groups (2/3), the average administrative approval records per Gram Panchayat-year peaked in 2024-2025, though no clear pattern was found for the "Mixed" group.

### MEA-10 - What has been found about training?

- used 14 of 17 findings, 343 words, 15 sentences, 22.9 words per sentence, 42 figures, 39% of the handed figures, 1 tries

Regarding training records in the 20-Gram-Panchayat sample, the following patterns have been identified:

**LSDG Theme and Focus Area Distribution**
Theme 3 - Child Friendly Village has the highest number of trainees across all social composition groups. Within this theme, 50,577 people were trained, but 100.0% of these (50,577 people) are listed under "(not recorded)" for the fund component. Similarly, in Theme 8 - Village with Good Governance, 100.0% of the 19,519 trainees (19,512 people) are listed under "(not recorded)" for the scheme. 

In Theme 8, training is heavily concentrated in Poverty alleviation programme, which accounts for 100.0% of the 19,519 trainees. For Theme 6 - Self-sufficient Infrastructure in Village, 51.5% of the 38,347 trainees (19,757 people) are concentrated in the Health focus area. Across all social composition groups, the focus area of Women and child development has the highest number of trainees. Additionally, for records where the Gram Panchayat is the sanctioning authority, 100.0% of the 152 trainees are concentrated in Technical training and vocational education.

**Geographic and Temporal Concentrations**
Within Theme 8, training is highly concentrated in Bargarh district, which accounts for 73.9% of trainees (14,415 people). In Theme 4 - Water Sufficient Village, 99.4% of the 1,207 trainees (1,200 people) are concentrated in Dadhapatna. 

Temporal data for Theme 8 shows that 58.7% of trainees (11,462 people) were recorded in 2023-2024, while the remaining five fiscal years combined account for 8,057 people.

**Spending and Activity Patterns**
Trainee numbers vary significantly between costed and costless activities. For costed activities, Theme 3 - Child Friendly Village accounts for 57.7% of the 23,681 trainees (13,658 people). For costless activities, trainees are more spread across themes, with Theme 3 - Child Friendly Village at 35.5% (36,919 people) and Theme 6 - Self-sufficient Infrastructure in Village at 33.5% (34,767 people).

In terms of activity status, "Activity Approved" accounts for the majority of trainees in 17 out of 20 Gram Panchayats, with exceptions noted in Boipariguda, Barimunda, and Laxmipur. Regarding participant demographics, the "ALL/ General public" category accounts for the majority of trainees across all social composition groups.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 208 words, 9 sentences, 23.1 words per sentence, 26 figures, 44% of the handed figures, 1 tries

Analysis of XV Finance Commission (XV FC) implementation across 19 Gram Panchayats as of 2026-09-11 shows the following patterns:

**Planning and Budgetary Status**
Across the sample, 1,502 activities have been planned, with a total planned cost of Rs 19.83 crore. Of this, the tied grant planned amount is Rs 10.91 crore and the general component spending totals Rs 19.51 crore. The total sanctioned amount across these Gram Panchayats is Rs 19.80 crore. 

**Spending and Implementation Gaps**
Spending measured against the plan is Rs 3.61 crore below the plan across the 19 Gram Panchayats. In most fiscal years (5 out of 6), the XV Finance Commission has the lowest spending measured against plan among scheme values, with the exception of 2024-2025.

At the local level, spending gaps are distributed across the sample, though Sharagada is Rs 67.77 lakh below plan (18.7% of the sample gap), followed by Dutimendi at Rs 39.63 lakh below plan (11.0%).

**Activity Progress and Approvals**
A small number of activities (9 in total) are currently under approval. Bandhpali accounts for 3 activities (33.3%) and Haldikudar accounts for 2 activities (22.2%). 

Regarding ongoing work, in Gram Panchayat Govindapur, XV Finance Commission accounts for 50 activities (72.5%) of the 69 total ongoing activities across 3 scheme values.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 252 words, 12 sentences, 21.0 words per sentence, 26 figures, 51% of the handed figures, 1 tries

Under the LSDG theme "Water Sufficient Village," drinking water is the primary driver of both planning and spending. It accounts for 86.6% of planned costs (Rs 17.40 crore), 95.7% of the sanctioned amount (Rs 7.70 crore), and 95.8% of general component spending (Rs 7.92 crore). This dominance is further reflected in its share of activities, where it holds 87.7% of the 1,575 activities.

In terms of grant planning, drinking water and sanitation lead in tied grant planning across 19 of 20 Gram Panchayats, with Bheden being the exception. Specifically, drinking water accounts for 99.6% of tied grant planned totals (Rs 8.42 crore) and 77.2% of untied grant planned totals (Rs 8.98 crore).

Regarding actual expenditures, drinking water has the highest voucher-linked spending across all social composition groups and has led in voucher-linked spending for 5 of the last 6 fiscal years.

However, there are significant gaps between planning and execution. Drinking water accounts for the vast majority of the underspend relative to plan and sanction:
* It represents 81.5% of the total spending below plan (Rs 10.69 crore).
* It represents 94.1% of the spending below sanction (Rs 1.31 crore).
* Across all social composition groups, drinking water and sanitation are the lowest in spending measured against plan.

Within the drinking water focus area specifically, the spending gap of Rs 10.69 crore below plan is distributed across 20 Gram Panchayats. Kalimela shows the largest gap at 29.3% (Rs 3.13 crore below plan), followed by Boipariguda at 11.8% (Rs 1.26 crore below plan).

### T01 - Is spending on track?

- used 13 of 13 findings, 305 words, 13 sentences, 23.5 words per sentence, 27 figures, 28% of the handed figures, 1 tries

Spending is currently below plan across several key areas and themes, with significant underspending noted in the following patterns:

**Major Infrastructure and Theme-Based Shortfalls**
The most substantial spending gaps are found in "Self-sufficient Infrastructure in Village" (Theme 6), which is Rs 20.13 crore below plan. A significant portion of this—Rs 18.51 crore (91.9%)—is associated with records where the scheme is not recorded. Other notable gaps include "Water Sufficient Village" (Theme 4) at Rs 13.11 crore below plan, "Clean and Green Village" (Theme 5) at Rs 8.62 crore below plan, and "Child Friendly Village" (Theme 3) at Rs 2.67 crore below plan.

**Administrative and Activity-Level Trends**
Underspending is most prominent among activities with the status "Activity Approved," which are Rs 41.61 crore below plan. This is the lowest spending category measured against plan for 18 out of 20 Gram Panchayats, with the exception of Laxmipur and Boipariguda. Other significant gaps include "Costed" works (Rs 51.96 crore below plan ) and "New/Fresh" works (Rs 34.36 crore below plan ). "Work Ongoing" activities are Rs 4.24 crore below plan.

**Geographic and Focus Area Concentrations**
* **Districts:** Bargarh and Ganjam have the lowest spending measured against plan across six of the seven LSDG themes. Ganjam accounts for 63.8% (Rs 1.71 crore) of the shortfall in "Child Friendly Village" and 36.8% (Rs 3.17 crore) in "Clean and Green Village". Bargarh accounts for 35.0% (Rs 84.50 lakh) of the shortfall in "Village with Good Governance" (Theme 8), which is Rs 2.41 crore below plan overall. In "Water Sufficient Village," Ganjam and Malkangiri are the lowest in spending measured against plan.
* **Gram Panchayats:** Biswamathpur and Kalimela show recurring shortfalls across "Activity Approved", "New/Fresh", and "Costed" work categories. In the "Rural housing" focus area, spending is Rs 2.23 crore below plan, with Boipariguda accounting for 95.7% (Rs 2.13 crore) of that amount.

### T02 - How is Chikilli doing?

- used 3 of 8 findings, 224 words, 12 sentences, 18.7 words per sentence, 29 figures, 24% of the handed figures, 2 tries
- place facts used (16 of 65): A1, A2, A3, A5, A7, A6, A4, F1, F2, E4, E2, E1, E5, E3, G1, G3

Chikilli Gram Panchayat has 640 planned activities, with 329 of them (51.4%) having no cost attached. While its planned cost of Rs 5.51 crore is the 6th highest of 20 Gram Panchayats, it has spent Rs 1.39 crore on planned activities. This leaves spending at Rs 4.12 crore below plan, which is the 6th lowest spending rate (25.2%) among the 20 Gram Panchayats.

There are significant gaps in documentation and approvals. Nothing has been sanctioned on record, and none of the 640 activities have administrative or technical approval on file. Additionally, no activities have photo evidence.

Spending is heavily concentrated in specific areas:
* **Themes:** "Theme 6 - Self-sufficient Infrastructure in Village" accounts for 59.5% (Rs 3.27 crore) of the planned cost and 63.4% (Rs 2.61 crore) of the spending gap.
* **Status:** 93.1% (Rs 1.52 crore) of the general component spending is attributed to works marked as "ONGOING".

Regarding work progress, no works are marked completed. There are 65 ongoing works, including 35 works planned in 2022-2023 or earlier that remain ongoing, with Rs 70.25 lakh of their Rs 83.53 lakh planned cost spent. Conversely, 25 works are marked abandoned, involving a planned cost of Rs 46.72 lakh.

Financial records show a cashbook with Rs 2.35 crore received and Rs 2.77 crore paid out, with 50.1% of payments linked to a planned activity.

### T03 - Where is money planned but not spent?

- used 18 of 20 findings, 322 words, 11 sentences, 29.3 words per sentence, 31 figures, 18% of the handed figures, 1 tries

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, the following patterns of underspending relative to plan have been identified:

**Significant Localized Underspending**
Certain Gram Panchayats and administrative areas show high concentrations of unplanned spending. Boipariguda is a primary point of attention, with spending below plan totaling Rs 4.75 crore across 22 focus areas; specifically, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the total underspending in the Rural housing focus area. In the Child Friendly Village theme, underspending is concentrated in the Ganjam district (63.8% or Rs 1.71 crore ) and the Rangeilunda block (50.3% or Rs 1.34 crore ).

**Asset and Category Patterns**
Underspending is prominent across several categories:
* **Uncategorised Assets:** This category shows a total of Rs 18.60 crore below plan. High underspending in this category is noted in Gram Panchayats Bheden (Rs 2.09 crore ), Dutimendi (Rs 91.35 lakh ), and Andhrua (Rs 51.17 lakh ).
* **Infrastructure & Facilities:** Buildings show spending Rs 6.06 crore below plan, and Recreational Facilities are Rs 2.90 crore below plan, with Biswamathpur accounting for 53.6% (Rs 1.55 crore) of that amount.
* **Water and Roads:** The Water Sufficient Village theme is Rs 13.11 crore below plan, and Water Sources & Structures are Rs 4.34 crore below plan. Roads focus area spending is Rs 4.74 crore below plan.

**Specific Administrative and Status Alerts**
* **Systemic Issues:** Under the "office internet and computer Not ready" status, spending is Rs 27.80 crore below plan, with Kalimela (Rs 5.90 crore) and Bheden (Rs 5.60 crore) as the largest contributors.
* **Abandoned Works:** In cases where activity status is marked as "WORK ABANDONED," spending is Rs 5.64 crore below plan, with Sharagada (Rs 1.19 crore) and Bheden (Rs 87.81 lakh) showing the highest figures.
* **General GP Underspending:** Other notable Gram Panchayats with spending below plan include Bandhpali (Rs 1.94 crore ), Mendarajpur (Rs 1.88 crore ), and Barimunda (Rs 69.45 lakh ).

### T04 - How is Barpali block doing?

- used 6 of 8 findings, 241 words, 14 sentences, 17.2 words per sentence, 32 figures, 44% of the handed figures, 2 tries
- place facts used (11 of 62): A1, A2, A3, A4, A5, A7, E1, E2, E3, G1, G3

Barpali block has 1,447 planned activities, which is the highest among 16 blocks. However, 1,067 of these (73.7%) have no cost attached. The planned cost is Rs 5.49 crore, with Rs 2.96 crore sanctioned for activities that have an approval on file. Actual spending on planned activities is Rs 2.64 crore, leaving the block Rs 2.85 crore below plan.

Spending is distributed across two Gram Panchayats: Bandhpali has spent Rs 1.40 crore and Bhatigaon has spent Rs 1.24 crore. Bandhpali accounts for 68.2% (Rs 1.94 crore) of the total amount that remains below plan.

The spending is spread across six fiscal years, with the highest spending occurring in 2020-2021 at Rs 55.47 lakh. The shortfall against the plan is also spread across these years, with the largest gaps in 2025-2026 (Rs 80.35 lakh below plan) and 2023-2024 (Rs 62.62 lakh below plan).

In terms of thematic spending, the largest components are Theme 6 - Self-sufficient Infrastructure in Village at Rs 99.22 lakh and Theme 4 - Water Sufficient Village at Rs 91.57 lakh.

Regarding work status, 171 works are marked ongoing, distributed between Bhatigaon (88 activities) and Bandhpali (83 activities). No works are marked completed. Additionally, 40 works are marked abandoned with a planned cost of Rs 79.58 lakh, 19 of which were planned in 2022-2023.

The block's cashbook records Rs 3.59 crore received and Rs 3.28 crore paid out. Notably, 80.4% of these payments are linked to a planned activity.

### T05 - Which places are behaving differently from the rest?

- used 18 of 20 findings, 347 words, 15 sentences, 23.1 words per sentence, 17 figures, 30% of the handed figures, 1 tries

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, the following patterns have been identified regarding spending measured against plans and sanctions.

**Concentrated Spending Shortfalls**
Significant spending shortfalls (measured against plan) are heavily concentrated in a few specific Gram Panchayats across different categories:
* **Boipariguda:** Accounts for 95.7% (Rs 2.13 crore) of the total shortfall in Rural housing and 81.8% (Rs 2.23 crore) of the shortfall within output type Code 103.
* **Kalimela:** Accounts for 86.7% (Rs 5.90 crore) of the shortfall in ST-majority areas.
* **Biswamathpur:** Accounts for 51.1% (Rs 7.23 crore) of the shortfall in areas far from bus stops.
* **Dutimendi:** Accounts for 53.5% (Rs 2.90 crore) of the shortfall in SC-majority areas.

**Anomalies in Expenditure Distribution**
While most Gram Panchayats show an even distribution of spending across various administrative categories, a few exhibit irregular patterns:
* **Chikilli:** This is the only Gram Panchayat where spending measured against sanction is not spread evenly across fiscal years, fund component values, output type values, or focus area values.
* **Boipariguda and Laxmipur:** These show an uneven spread of spending measured against plan across activity status values.
* **Laxmipur:** Spending measured against plan is not spread evenly across type of work values.
* **Chikilli and Laxmipur:** Spending measured against sanction is not spread evenly across type of work values.
* **Boipariguda, Chikilli, and Laxmipur:** Spending measured against sanction is not spread evenly across activity status values.

**Deviations in Work and Output Types**
Certain locations deviate from the general spending trends observed across the sample:
* **Output Type Code 101:** This usually has the lowest spending measured against plan or sanction. However, Andhrua, Itipur, and Sharagada show Code 105 as the lowest for spending against plan. Boipariguda is an exception where Code 103 is the lowest.
* **Work Type:** While most Gram Panchayats have the lowest spending measured against plan in "Maintenance" and "New/Fresh" works, Haldikudar, Itipur, and Karuabahal show different patterns.
* **Activity Status:** "Activity Approved" typically has the lowest spending measured against plan, but this pattern is not found in Boipariguda, Laxmipur, or Itipur.

### T06 - Which blocks account for the shortfall?

- used 1 of 1 findings, 68 words, 4 sentences, 17.0 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Across 16 blocks, spending measured against plan totals Rs 51.96 crore below plan. This shortfall is distributed across the blocks, with Rangeilunda having the largest deficit at 17.5% (Rs 9.11 crore below plan), followed by Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 14 blocks together account for Rs 36.96 crore below plan. For context, Rangeilunda holds 9.2% of the 12,704 activities associated with these totals.

### T07 - Where does the gap sit?

- used 15 of 15 findings, 324 words, 16 sentences, 20.2 words per sentence, 36 figures, 24% of the handed figures, 2 tries

The spending gap across the 20-Gram-Panchayat sample is characterized by several broad patterns of underspending and specific areas of concentration.

**Broad Trends in Underspending**
Significant gaps exist across general classifications. Spending is Rs 51.96 crore below plan for costed items and across "Near" and "Far" distance bands. Specific activity types also show substantial gaps: "New/Fresh" work is Rs 34.36 crore below plan, and output types Code 101 (Rs 30.97 crore) and Code 105 (Rs 15.11 crore) are similarly under-spent.

In terms of demographics and geography, the population size band of 5,000 to 10,000 people shows a gap of Rs 26.26 crore. At the district level, Bargarh and Ganjam have the lowest spending measured against plan across six of seven LSDG themes, with Ganjam and Malkangiri being the lowest for Theme 4 - Water Sufficient Village.

**Thematic and Category Gaps**
Underspending is prominent in specific LSDG themes and asset categories:
* **Infrastructure and Governance:** Theme 6 - Self-sufficient Infrastructure in Village is Rs 20.13 crore below plan. Theme 8 - Village with Good Governance is Rs 2.41 crore below plan. 
* **Water:** Theme 4 - Water Sufficient Village is Rs 13.11 crore below plan.
* **General:** The "Uncategorised" asset category is Rs 18.60 crore below plan.

**Concentrations and Record Gaps**
Certain gaps are highly concentrated in specific locations or record types:
* **Location-Specific:** In Rural housing, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore total gap. Within Boipariguda itself, Rural housing represents 44.9% (Rs 2.13 crore) of its Rs 4.75 crore total gap.
* **Record-Specific:** A significant portion of the gap is linked to missing data. For Theme 6, "not recorded" schemes account for 91.9% (Rs 18.51 crore) of the Rs 20.13 crore gap. Similarly, for Theme 8, "not recorded" schemes account for 91.3% (Rs 2.20 crore) of the Rs 2.41 crore gap.
* **Asset-Specific:** Within Theme 8, "Buildings" account for 68.6% (Rs 1.66 crore) of the Rs 2.41 crore gap.

### T08 - Break down spending by block

- used 3 of 3 findings, 176 words, 8 sentences, 22.0 words per sentence, 29 figures, 96% of the handed figures, 1 tries

Across the 16 blocks in this sample, total spending amounts to Rs 25.35 crore. This expenditure is distributed across the blocks without any single block standing out: Bhubaneswar accounts for the largest share at 13.1% (Rs 3.33 crore), followed by Rangeilunda at 10.8% (Rs 2.73 crore). The remaining 14 blocks collectively account for Rs 19.29 crore.

At the district level, spending in Ganjam totals Rs 6.00 crore across three blocks, with Rangeilunda accounting for 45.5% (Rs 2.73 crore), Sheragada for 31.3% (Rs 1.88 crore), and Khallikote accounting for Rs 1.39 crore. In Bargarh, spending totals Rs 5.44 crore across three blocks, with Barpali accounting for 48.4% (Rs 2.64 crore), Bheden for 29.7% (Rs 1.62 crore), and Attabira accounting for Rs 1.19 crore.

Across these areas, total spending generally grows in proportion to the volume of activities. For example, in Bhubaneswar, 10.4% of the 12,704 activities correspond to 13.1% of spending. Similarly, in Rangeilunda, 42.7% of the 2,723 activities correspond to 45.5% of spending, and in Barpali, 47.3% of the 3,062 activities correspond to 48.4% of spending.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 66 words, 4 sentences, 16.5 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Across the 9 districts in this sample, total spending is Rs 25.35 crore. Expenditure is distributed across the districts without any single one standing out: Ganjam has the largest share at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore). The remaining 7 districts collectively account for Rs 13.90 crore. In terms of activity volume, Ganjam holds 21.4% of the 12,704 total activities.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 284 words, 13 sentences, 21.8 words per sentence, 29 figures, 37% of the handed figures, 1 tries

Analysis as of 2026-09-11 regarding the drivers of spending shortfalls across the 20-Gram-Panchayat sample:

**Key Themes and Focus Areas**
Significant spending shortfalls are observed in two Localised Sustainable Development Goal (LSDG) themes. In Theme 6 (Self-sufficient Infrastructure in Village), spending is Rs 20.13 crore below plan, with the largest individual shortfalls in Sharagada (Rs 3.36 crore) and Biswamathpur (Rs 2.66 crore). In Theme 4 (Water Sufficient Village), spending is Rs 13.11 crore below plan, primarily driven by Kalimela (Rs 3.34 crore) and Boipariguda (Rs 1.32 crore). Additionally, the Rural Housing focus area shows a total shortfall of Rs 2.23 crore, which is heavily concentrated in Boipariguda, accounting for 95.7% (Rs 2.13 crore) of that total.

**Temporal and Administrative Patterns**
Spending shortfalls vary by fiscal year. In 2020-2021, the total shortfall was Rs 7.81 crore, with Sharagada accounting for Rs 2.54 crore. For 2025-2026, the shortfall is Rs 11.14 crore, with Bheden recording the largest gap at Rs 3.22 crore. Across all "Costed" activities, the total shortfall is Rs 51.96 crore, with Biswamathpur (Rs 7.23 crore) and Kalimela (Rs 5.90 crore) as the largest contributors.

**Systemic and Regional Observations**
A significant data gap exists within Theme 6: Rs 18.51 crore of the shortfall is attributed to records where the sanctioning authority is "(not recorded)". This accounts for 91.9% of the total movement in that category. 

At the district level, Bargarh and Ganjam are the lowest in spending measured against plan across 6 out of 7 LSDG themes. The exception is Theme 4, where Ganjam and Malkangiri are the lowest. Broadly, across all LSDG themes, the spending measured against plan is spread across Gram Panchayats without any single Gram Panchayat accounting for the entirety of it.

### T11 - How is tied grant planned split across fiscal years?

- used 1 of 1 findings, 64 words, 4 sentences, 16.0 words per sentence, 9 figures, 75% of the handed figures, 1 tries

As of 2026-09-11, the planning for Tied Grants across the 20-Gram-Panchayat sample shows a relatively even distribution of funds across six fiscal years. Total planned funds amount to Rs 10.91 crore. The largest share is allocated to the 2021-2022 fiscal year, which accounts for 19.3% (Rs 2.11 crore) of the total. This period also includes 11.5% of the 960 activities associated with these totals.

### T13 - Tell me about untied grants.

- used 15 of 17 findings, 382 words, 13 sentences, 29.4 words per sentence, 50 figures, 45% of the handed figures, 1 tries

Based on an analysis of a 20-Gram-Panchayat sample as of 2026-09-11, the following patterns regarding untied grants have been identified:

**Planning and Allocation Trends**
Untied grant planning is heavily concentrated in specific areas and themes. For the LSDG theme "Theme 6 - Self-sufficient Infrastructure in Village," planned totals reach Rs 30.07 crore, and this theme has the highest planned untied grants in 18 out of 20 Gram Panchayats. Exceptions include Boipariguda, where an Unmapped LSDG theme is highest, and Kalimela, where "Theme 4 - Water Sufficient Village" is highest. 

In terms of output types, Code 101 accounts for the majority of planned untied grants in 19 of 20 Gram Panchayats, with Code 101 and Code 105 being the leading values in 19 of 20 Gram Panchayats. Across all social composition groups, the majority of planned untied grants are for the general public.

**Distribution and Concentration**
Allocation varies significantly by category:
* **High Concentration:** In "Rural housing," Boipariguda accounts for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore planned total. Within output type Code 103, Boipariguda accounts for 81.5% (Rs 2.22 crore) of the Rs 2.73 crore total.
* **Broad Distribution:** In contrast, planned totals for "Uncategorised" assets (Rs 17.92 crore ), "Basic Grant (untied)" (Rs 8.91 crore ), and "tied or untied grant Untied" (Rs 16.95 crore ) are spread across Gram Panchayats without a single dominant entity.

**Administrative and Sanctioning Records**
There is a significant volume of records missing sanctioning authority data:
* For the 2023-2024 fiscal year, 85.5% (Rs 16.48 crore) of the Rs 19.27 crore planned total is marked as "(not recorded)" across 4,183 rows.
* For the 2025-2026 fiscal year, 79.6% (Rs 8.34 crore) of the Rs 10.48 crore planned total is "(not recorded)" across 2,634 rows.
* Within "Theme 6 - Self-sufficient Infrastructure in Village," 62.6% (Rs 18.84 crore) of the Rs 30.07 crore total is "(not recorded)" across 4,036 rows.
* In Gram Panchayat Biswamathpur, 86.9% (Rs 6.73 crore) of the Rs 7.75 crore planned total is "(not recorded)" across 414 rows.

While the Sarpanch has the highest planned untied grants across all fiscal years, records for 2022-2023 show a more distributed sanctioning authority, with "(not recorded)" at 41.2% (Rs 1.89 crore) and Sarpanch at 31.3% (Rs 1.43 crore) of the Rs 4.59 crore total.

### T14 - Anything I should be looking at in Ganjam?

- used 5 of 8 findings, 240 words, 13 sentences, 18.5 words per sentence, 33 figures, 29% of the handed figures, 2 tries
- place facts used (15 of 70): A1, A3, A7, A6, A2, F1, H1, H2, A4, E1, E5, E2, E3, G1, G3

Ganjam district has 2,723 planned activities, with a planned cost of Rs 23.85 crore. However, spending is Rs 17.85 crore below plan, the 3rd lowest of 9 districts. This shortfall is most pronounced in "Theme 6 - Self-sufficient Infrastructure in Village," which accounts for 50.9% (Rs 9.08 crore) of the total gap. Across the 4 Gram Panchayats in the sample, Biswamathpur has the largest gap at Rs 7.23 crore below plan.

There are significant gaps in documentation and cost estimation:
* 1,768 activities have no cost attached,.
* Only 358 activities (13.1%) have an administrative approval on file.
* 76 activities have an approval cost recorded but no approval record.
* 177 activities have no LSDG theme mapped, with a planned cost of Rs 67.80 lakh.

Regarding execution and spending:
* While Rs 6.30 crore has been sanctioned, spending is Rs 1.68 crore below sanction, with Sharagada accounting for 51.0% (Rs 85.77 lakh) of this difference.
* 399 works are marked ongoing, and 183 works from 2022-2023 or earlier remain ongoing, with 89.2% (Rs 3.27 crore of Rs 3.66 crore) of their cost spent.
* No works are marked completed.
* 66 works are marked abandoned with Rs 1.91 crore planned, concentrated heavily in Sharagada, which accounts for 62.1% (Rs 1.19 crore) of this amount.

Financially, the cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out, but only 35.4% of payments are linked to a planned activity.

### T15 - What is the position on abandoned works?

- used 20 of 20 findings, 397 words, 16 sentences, 24.8 words per sentence, 47 figures, 33% of the handed figures, 1 tries

Analysis of abandoned works across the 20-Gram-Panchayat sample reveals the following patterns:

**High-Value Abandoned Works by Location and Authority**
A significant volume of planned money on abandoned works is concentrated in specific Gram Panchayats and districts.
* **Sharagada** shows high concentrations across several categories: it accounts for Rs 1.19 crore (20.3%) of all "WORK ABANDONED" status totals, Rs 1.10 crore (43.1%) of "Maintenance" type works, Rs 56.07 lakh (63.9%) of "Maintenance of community system" focus areas, and Rs 67.09 lakh (83.4%) of works where the Sarpanch is the sanctioning authority. It also holds the largest share of abandoned works under Theme 6 (Rs 77.65 lakh).
* **Bheden** holds the highest planned money on abandoned works for "New/Fresh" works at Rs 72.52 lakh and "Roads" focus areas at Rs 15.82 lakh.
* At the district level, **Bargarh** has the highest planned money on abandoned works across all LSDG themes. This includes 55.0% (Rs 23.11 lakh) of abandoned works under Theme 8 and 59.2% (Rs 6.75 lakh) under Theme 3.

**Patterns in Work Types and Themes**
Abandoned works are most prevalent in "New/Fresh" projects and specific focus areas.
* **Work Types:** "New/Fresh" works represent the highest volume of abandoned activities across 5 of the 6 fiscal years, with a total planned amount of Rs 3.07 crore. In contrast, "Upgradation" works account for Rs 38.49 lakh, with Chikilli (Rs 18.14 lakh) and Hirlipali (Rs 15.50 lakh) holding the largest shares.
* **Themes and Focus Areas:** "Sanitation" has the highest number of abandoned activities in 7 of 9 districts. Theme 6 (Self-sufficient Infrastructure) totals Rs 2.30 crore and Theme 5 (Clean and Green Village) totals Rs 1.87 crore in planned money on abandoned works. Theme 8 (Village with Good Governance) totals Rs 42.00 lakh, with 63.6% (Rs 26.72 lakh) concentrated in the 2021-2022 fiscal year.

**Administrative and Systemic Observations**
* **Coding:** Across 17 of 20 Gram Panchayats, "Code 101" accounts for the majority of planned money on abandoned works. This code also shows the highest number of abandoned activities in 8 of 9 districts and in 5 of 6 fiscal years.
* **Sanctioning:** Within Theme 8, 69.3% (Rs 29.11 lakh) of planned money on abandoned works is associated with records where the sanctioning authority is "not recorded".
* **Status Discrepancies:** There is planned money on abandoned works totaling Rs 25.45 lakh for activities currently listed with a status of "WORK ONGOING".

### TWO-01 - Compare Kalimela and Bheden

- used 0 of 8 findings, 185 words, 9 sentences, 20.6 words per sentence, 24 figures, 21% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A1, A3, A2, A2, A4, A5, A4, A5, A6, A7, A6, A7

Kalimela and Bheden blocks show similar patterns of high planning volumes paired with low spending execution.

**Planning and Scale**
Kalimela has 852 planned activities, the 5th most of 16 blocks, with a planned cost of Rs 7.65 crore, which is the 2nd highest among 16 blocks. Bheden has 838 planned activities, the 6th most of 16 blocks, and a planned cost of Rs 7.22 crore, the 3rd highest of 16 blocks. 

A significant portion of these plans lack cost specifications: 392 activities (46.0%) in Kalimela and 466 activities (55.6%) in Bheden have no cost attached.

**Sanctions and Expenditure**
Both blocks have sanctioned amounts and actual spending that are low relative to their plans. In Kalimela, Rs 2.08 crore has been sanctioned and Rs 1.76 crore has been spent. In Bheden, Rs 1.76 crore has been sanctioned and Rs 1.62 crore has been spent.

Consequently, both blocks show spending significantly below their planned costs:
* Kalimela's spending is 23.0% of the planned cost, which is Rs 5.90 crore below plan.
* Bheden's spending is 22.4% of the planned cost, which is Rs 5.60 crore below plan.

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 304 words, 13 sentences, 23.4 words per sentence, 29 figures, 70% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A4, A5, A5, A6, A7, A6, A7

Comparing Chikilli and Hirlipali Gram Panchayats reveals different patterns in their planning and financial execution.

**Planning and Sanctions**
Hirlipali has a higher volume of planned activities (777 ) than Chikilli (640 ), though a larger proportion of Hirlipali's activities have no cost attached (72.5% ) compared to Chikilli (51.4% ). Despite fewer activities, Chikilli's planned cost is significantly higher at Rs 5.51 crore, whereas Hirlipali's is Rs 2.46 crore.

A critical divergence appears in sanctions. Hirlipali has Rs 1.25 crore sanctioned for activities with an approval on file. In contrast, Chikilli has nothing sanctioned on record and has the lowest sanctioned amount among Gram Panchayats across all fiscal years. Furthermore, Chikilli has the lowest proposed cost at sanction across all fiscal years, and for most fiscal years (5/6), it has the lowest number of activities with both administrative approval and technical approval (with no clear pattern for 2023-2024).

**Spending and Execution**
Chikilli's spending on planned activities is Rs 1.39 crore, which is higher than Hirlipali's Rs 1.19 crore. However, Chikilli's spending is only 25.2% of its planned cost, leaving a gap of Rs 4.12 crore. Hirlipali has spent 48.3% of its planned cost, with a gap of Rs 1.27 crore.

Regarding spending distribution by LSDG themes:
* In Chikilli, general component spending totals Rs 1.63 crore, with the largest share in Theme 6 - Self-sufficient Infrastructure in Village (46.9% or Rs 76.32 lakh ).
* In Hirlipali, general component spending totals Rs 1.30 crore, led by Theme 6 - Self-sufficient Infrastructure in Village (33.7% or Rs 43.89 lakh ) and Theme 4 - Water Sufficient Village (32.0% or Rs 41.67 lakh ).

Additionally, Chikilli is an exception among nearly all Gram Panchayats (19/20) in how its spending is distributed; spending measured against both plan and sanction is not evenly spread across fund component values.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 292 words, 15 sentences, 19.5 words per sentence, 41 figures, 53% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A2, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

Comparing the available data for Khordha and Cuttack districts:

**Khordha District**
Khordha has 1,316 planned activities, with a planned cost of Rs 5.95 crore. Of these activities, 546 (41.5%) have no cost attached. The district has seen Rs 4.06 crore sanctioned for activities with an approval on file and has spent Rs 3.33 crore on planned activities, representing 55.9% of the planned cost. This leaves spending at Rs 2.63 crore below plan.

Across three Gram Panchayats in Khordha, spending is distributed as follows: Andhrua is the largest at Rs 1.49 crore (44.7%), followed by Barimunda at Rs 1.08 crore (32.3%), and Itipur at Rs 76.58 lakh. Planned costs are similarly distributed, with Andhrua at Rs 2.51 crore (42.1%), Barimunda at Rs 1.77 crore (29.7%), and Itipur at Rs 1.68 crore. The spending shortfall of Rs 2.63 crore is split between Andhrua (Rs 1.02 crore), Itipur (Rs 90.99 lakh), and Barimunda (Rs 69.45 lakh). Spending linked to a planned activity totals Rs 3.26 crore.

**Cuttack District**
Cuttack has 1,104 planned activities, with 465 (42.1%) lacking an attached cost. The planned cost is Rs 5.35 crore, with Rs 2.33 crore sanctioned for activities with an approval on file. Spending on planned activities totals Rs 2.17 crore, which is 40.5% of the planned cost, leaving the district Rs 3.18 crore below plan.

In Cuttack, data for two Gram Panchayats shows spending totaling Rs 2.17 crore, split between Dadhapatna (Rs 1.24 crore) and Govindapur (Rs 92.85 lakh). Planned costs total Rs 5.35 crore, with Govindapur at Rs 3.00 crore and Dadhapatna at Rs 2.34 crore. The spending shortfall of Rs 3.18 crore is primarily attributed to Govindapur (Rs 2.07 crore) and Dadhapatna (Rs 1.10 crore). Spending linked specifically to a planned activity totals Rs 2.07 crore.

### VAG-02 - What should I raise at the next review meeting?

- used 15 of 16 findings, 401 words, 15 sentences, 26.7 words per sentence, 46 figures, 42% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

For the next review meeting, the following patterns in spending measured against plan should be addressed:

**Significant Under-spending in Infrastructure and Governance**
There is substantial under-spending in Theme 6 - Self-sufficient Infrastructure in Village, where spending is Rs 20.13 crore below plan. This is spread across blocks, with Sheragada at 16.7% (Rs 3.36 crore below plan) and Rangeilunda at 15.4% (Rs 3.11 crore below plan). Within this theme, focus areas such as Maintenance of community system (Rs 7.12 crore below plan) and Roads (Rs 4.74 crore below plan) are the most affected. In Gram Panchayat Sharagada specifically, Maintenance of community system accounts for 59.3% (Rs 2.74 crore) of the Rs 4.63 crore total under-spending.

Additionally, Theme 8 - Village with Good Governance is Rs 2.41 crore below plan. This under-spending is concentrated in Public Works, which accounts for 87.1% (Rs 2.10 crore), and specifically within the Buildings asset category, which accounts for 68.6% (Rs 1.66 crore).

**District and Block Level Concentrations**
Certain districts and blocks show significant deviations across multiple themes:
* **Rangeilunda:** This block accounts for 50.3% (Rs 1.34 crore) of the Rs 2.67 crore under-spending in Theme 3 - Child Friendly Village and 27.4% (Rs 2.36 crore) of the Rs 8.62 crore under-spending in Theme 5 - Clean and Green Village.
* **Ganjam:** This district accounts for 63.8% (Rs 1.71 crore) of the under-spending in Theme 3 - Child Friendly Village. 
* **Boipariguda:** In the Rural housing focus area, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the total Rs 2.23 crore under-spending.
* **General Trends:** Bargarh and Ganjam are the lowest in spending measured against plan across 6/7 LSDG themes.

**Data Integrity and Recording Issues**
There are critical gaps in record-keeping that hinder oversight:
* In Theme 6 - Self-sufficient Infrastructure in Village, 91.9% (Rs 18.51 crore) of the under-spending is associated with records where no scheme is recorded.
* In Theme 8 - Village with Good Governance, 91.3% (Rs 2.20 crore) of the under-spending is associated with records where no sanctioning authority is recorded.

**Other Notable Findings**
* Theme 4 - Water Sufficient Village is Rs 13.11 crore below plan, with Kalimela accounting for 25.5% (Rs 3.34 crore) of that amount.
* Drinking water and Sanitation are the lowest in spending measured against plan across all social composition groups.
* Theme 6 - Self-sufficient Infrastructure in Village has the highest planned untied grant across 18/20 Gram Panchayats.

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

- used 10 of 10 findings, 294 words, 14 sentences, 21.0 words per sentence, 33 figures, 38% of the handed figures, 1 tries

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, the most significant spending gaps are concentrated in infrastructure and administrative readiness, with notable patterns of both localized and widespread underspending.

**Significant Underspending in Infrastructure and Administration**
The largest financial gaps are found in administrative readiness and infrastructure. Spending for "office internet and computer Not ready" is Rs 27.80 crore below plan across 10 Gram Panchayats. Similarly, within the LSDG theme "Theme 6 - Self-sufficient Infrastructure in Village," spending is Rs 20.13 crore below plan across 16 blocks and 20 Gram Panchayats,.

**Concentrated vs. Distributed Gaps**
Certain gaps are heavily concentrated in single locations:
* **Boipariguda:** Accounts for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore total underspending in Rural housing.
* **Biswamathpur:** Accounts for 51.1% (Rs 7.23 crore) of the Rs 14.14 crore underspending in areas with "distance to a bus stop Far".
* **Rangeilunda:** Accounts for 50.3% (Rs 1.34 crore) of the Rs 2.67 crore underspending in "Theme 3 - Child Friendly Village".

Other gaps are more broadly distributed. Underspending in "Theme 4 - Water Sufficient Village" totals Rs 13.11 crore, with Kalimela being the largest contributor at 25.5% (Rs 3.34 crore). "Theme 5 - Clean and Green Village" shows a total gap of Rs 8.62 crore, with Rangeilunda contributing 27.4% (Rs 2.36 crore). Additionally, planned money for abandoned works in "Theme 8 - Village with Good Governance" totals Rs 42.00 lakh, spread across 20 Gram Panchayats, with Kalyansinghpur (Rs 11.89 lakh) and Bheden (Rs 11.83 lakh) as the largest.

**District-Level Trends**
Bargarh and Ganjam are the districts with the lowest spending measured against plan across six of the seven LSDG themes. An exception is found in "Theme 4 - Water Sufficient Village," where Ganjam and Malkangiri are the lowest.

### VAG-04 - Is money moving steadily or in year-end bursts?

- used 10 of 10 findings, 285 words, 10 sentences, 28.5 words per sentence, 60 figures, 78% of the handed figures, 2 tries

Analysis of money flow across the 20-Gram-Panchayat sample as of 2026-09-11 shows the following patterns:

**Overall Spending Trends**
Across the sample, spending linked to a planned activity totals Rs 24.00 crore. On a monthly basis, this is spread across 72 calendar months without one standing out, though the largest are 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh). On a quarterly basis, the spending is spread across 24 calendar quarters, with the largest being 2026-Q1 at 8.3% (Rs 1.99 crore) and 2025-Q1 at 8.0% (Rs 1.92 crore).

**Specific Period and Local Variations**
Spending patterns vary when looking at specific years or Panchayats:
* In fiscal year 2020-2021, spending linked to a planned activity totaled Rs 42.43 lakh, with 2021-02 accounting for 50.9% (Rs 21.59 lakh) and 2021-03 accounting for 33.2% (Rs 14.08 lakh).
* In fiscal year 2023-2024, spending linked to a planned activity totaled Rs 3.66 crore, with 2024-02 at 15.3% (Rs 55.84 lakh) and 2024-03 at 10.6% (Rs 38.88 lakh).
* In Gram Panchayat Andhrua, spending linked to a planned activity totaled Rs 1.49 crore across 24 calendar quarters, with 2026-Q1 at 18.8% (Rs 27.88 lakh) and 2025-Q1 at 17.6% (Rs 26.11 lakh).

**Systemic Patterns and Outliers**
Cashbook money paid out shows a seasonal pattern (PERIOD_12) over calendar months across most population size bands (3/4), except for those with 10,000 people and above. This seasonal pattern is also present across most time unit values (2/3), though not in the fiscal year unit. 

Additionally, outliers have been identified in several measures at 2025-03 and 2026-03 in calendar months, and at 2026-Q1 in calendar quarters across most measures (8/9). Outliers also appear in several measures at 2021-Q1 in calendar quarters.

### VAG-06 - Anything worth my attention this quarter?

- used 10 of 11 findings, 315 words, 12 sentences, 26.2 words per sentence, 45 figures, 55% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Spending gaps relative to plans show significant concentrations in specific locations and categories:

**Regional and Local Concentrations**
* **Boipariguda:** This Gram Panchayat shows a total spending gap of Rs 4.75 crore below plan across 22 focus areas. The most significant gap is in Rural housing, which accounts for 44.9% (Rs 2.13 crore) of that total. In the broader Rural housing focus area across 20 Gram Panchayats, Boipariguda alone accounts for 95.7% (Rs 2.13 crore) of the total gap of Rs 2.23 crore.
* **Ganjam:** Within Theme 3 (Child Friendly Village), Ganjam accounts for 63.8% (Rs 1.71 crore) of the total gap of Rs 2.67 crore across 9 districts.
* **General Trends:** Bargarh and Ganjam are the lowest in spending measured against plan across most LSDG theme values (6/7), with the exception of Theme 4, where Ganjam and Malkangiri are the lowest.

**Thematic and Administrative Gaps**
* **Theme 8 (Village with Good Governance):** Total spending is Rs 2.41 crore below plan. This is heavily concentrated in the "Buildings" asset category, which accounts for 68.6% (Rs 1.66 crore). Administratively, 91.3% (Rs 2.20 crore) of this gap is linked to records where the sanctioning authority is (not recorded), covering 1,681 rows.
* **Other Themes:** In Theme 5 (Clean and Green Village), spending is Rs 8.62 crore below plan across 20 Gram Panchayats, with Biswamathpur showing the largest gap at 25.0% (Rs 2.15 crore). In Theme 6 (Self-sufficient Infrastructure in Village), spending is Rs 20.13 crore below plan across 16 blocks, with Sheragada (16.7%, Rs 3.36 crore) and Rangeilunda (15.4%, Rs 3.11 crore) recording the highest gaps.

**Quarterly Trends**
Spending linked to planned activities totals Rs 24.00 crore across 24 quarters, distributed relatively evenly, with 2026-Q1 (Rs 1.99 crore) and 2025-Q1 (Rs 1.92 crore) being the largest. Across 6 of 9 districts, this spending is increasing over calendar quarters, though Bargarh, Koraput, and Cuttack are exceptions to this pattern.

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
