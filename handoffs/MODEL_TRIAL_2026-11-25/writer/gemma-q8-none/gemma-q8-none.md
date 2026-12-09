# Writer test: gemma-q8-none

Run 2026-11-25T12:54:04 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | google/gemma-4-31b-it |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 39 |
| Answers lost (plain sentences shown instead) | 11 (8 on 2_numerals_cited, 9 on 1_ids_known) |
| Passed on the first try | 20 |
| Writer calls | 80 |
| Seconds per answer, middle | 24.4 |
| Findings used, of those handed (middle) | 7 of 8 |
| Words per answer, middle | 308 |
| Words per answer, most | 445 |
| Sentences per answer, middle | 14 |
| Words per sentence, middle | 20.8 |
| Sentences over 25 words | 30% |
| Figures per answer, middle | 40 |
| Figures per sentence, middle | 2.8 |
| Sentences with more than 2 figures | 51% |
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

- used 6 of 8 findings, 275 words, 17 sentences, 16.2 words per sentence, 30 figures, 29% of the handed figures, 1 tries
- place facts used (13 of 61): A3, A5, A6, A7, A1, A2, A4, F1, E2, E1, E3, G1, G3

Biswamathpur Gram Panchayat has a planned cost of Rs 8.65 crore, the highest among the 20 Gram Panchayats in this sample. However, it has spent Rs 1.42 crore on planned activities, which is 16.4% of the planned cost —the lowest percentage in the sample. This leaves spending Rs 7.23 crore below plan.

**Planning and Budgeting Patterns**
There is a significant gap between planning and execution. While 540 activities are planned, 296 of these (54.8%) have no cost attached. Furthermore, 414 records carry no scheme on file, accounting for Rs 6.81 crore of the spending deficit.

The underspending is heavily concentrated in specific areas:
* **By Activity Type:** Public Works accounts for 99.9% (Rs 7.22 crore) of the amount below plan. All voucher-linked spending (Rs 1.42 crore) is attributed to Public Works.
* **By Focus Area:** Sanitation has the largest deficit, with Rs 2.10 crore below plan, followed by Women and Child Development at Rs 1.04 crore below plan.
* **By Timeline:** The 2023-2024 period accounts for 68.6% (Rs 4.96 crore) of the total spending gap.

**Sanctions and Execution**
Rs 1.84 crore has been sanctioned for activities with an approval on file. Spending is Rs 42.13 lakh below these sanctions. Only 126 of the 540 activities (23.3%) have an administrative approval on file.

Regarding work progress, no works are marked as completed. While 118 works are marked ongoing, 14 works have been abandoned, with Rs 20.41 lakh planned for them; seven of these abandoned works were planned in 2020-2021.

**Financial Reconciliation**
The cashbook records Rs 4.15 crore received and Rs 4.39 crore paid out. However, only 32.3% of these payments are linked to a planned activity.

### GEO-07 - What stands out in Boipariguda?

- used 4 of 8 findings, 303 words, 14 sentences, 21.6 words per sentence, 40 figures, 30% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (19 of 58): I4, A1, A2, A3, A5, A6, A7, B, C, C, E1, E2, E3, E5, F1, F2, D, G1, G3

Boipariguda block, which consists of Boipariguda Gram Panchayat, has planned 647 activities, though 248 of these (38.3%) have no cost attached. While the total planned cost is Rs 6.15 crore, the block has spent Rs 1.41 crore on planned activities, which is 22.8% of the plan. This results in spending that is Rs 4.75 crore below plan.

This spending gap is heavily concentrated in the 2023-2024 fiscal year, which accounts for 79.7% (Rs 3.78 crore) of the total spending below plan. In 2023-2024, 259 activities were planned (69 with no cost) with a planned cost of Rs 3.98 crore, but only Rs 19.75 lakh was spent, or 5.0% of the plan.

The lack of spending is most prominent in specific focus areas. Rural housing is Rs 2.13 crore below plan, with nothing spent of the Rs 2.13 crore planned across 6 activities. Drinking water is Rs 1.26 crore below plan, with Rs 39.14 lakh spent against a planned Rs 1.65 crore across 61 activities. Additionally, a significant portion of planning is associated with unmapped LSDG themes, which include 76 activities with a planned cost of Rs 2.43 crore.

Regarding execution and administration, 115 works are currently marked ongoing, but no works are marked completed or abandoned. Of the 64 works planned in 2022-2023 or earlier that remain ongoing, 89.1% (Rs 84.10 lakh of the Rs 94.38 lakh planned cost) has been spent. On file, 115 activities have administrative approval and technical approval, with approvals granted by the Sarpanch (90) and the BDO (25).

Financially, the cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out, and 75.8% of these payments are linked to a planned activity. All general component spending, totaling Rs 1.62 crore, was for Public Works, primarily divided between Maintenance (Rs 75.45 lakh) and New/Fresh works (Rs 56.90 lakh).

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 1 Gram Panchayat in the data.
- Boipariguda block has 647 planned activities, the 8th fewest of 16 blocks. The middle value for these 16 is 712.
- 248 of them (38.3%) have no cost attached.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.41 crore on planned activities, the 8th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.75 crore below plan.
- In 2023-2024: 259 activities (69 with no cost), Rs 3.98 crore planned, Rs 19.75 lakh spent, 5.0% of the plan.
- Rural housing: 6 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 61 activities, Rs 1.65 crore planned, Rs 39.14 lakh spent.
- 115 works are marked ongoing, the 7th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 64 works planned in 2022-2023 or earlier are still marked ongoing. Rs 84.10 lakh of their Rs 94.38 lakh planned cost has been spent (89.1%).
- 115 of the 647 activities (17.8%) have an administrative approval on file, the 7th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 115 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 90, BDO 25.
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

- used 5 of 8 findings, 314 words, 20 sentences, 15.7 words per sentence, 38 figures, 26% of the handed figures, 2 tries
- place facts used (21 of 62): I1, I2, I3, A1, A2, A3, D, A5, A7, A4, E2, E1, E5, E3, F1, F2, D, E4, G1, G3, H2

Haldikudar Gram Panchayat reports a population of 3,207 and 1,464 households. It is classified as ST-majority and located near a bus stop.

**Financial Planning and Spending**
The Gram Panchayat has 582 planned activities, with 356 of them (61.2%) having no cost attached. Its planned cost is Rs 1.66 crore, which is the lowest of 20 Gram Panchayats. Of this planned cost, Rs 1.04 crore is untied grant (62.9%) and Rs 61.52 lakh is tied grant (37.1%). 

Spending on planned activities is Rs 75.12 lakh, which is Rs 90.62 lakh below plan. This gap is spread across focus areas, with Sanitation (Rs 28.32 lakh below plan) and Drinking water (Rs 25.12 lakh below plan) being the largest. By asset category, Water Sources & Structures has the largest gap at Rs 21.81 lakh below plan.

Regarding sanctions, Rs 99.95 lakh has been sanctioned for activities with an approval on file. Spending is Rs 24.83 lakh below sanction, with the largest gaps in Sanitation (Rs 9.19 lakh below sanction) and Drinking water (Rs 7.47 lakh below sanction). 

**Implementation and Records**
No works are marked completed. There are 92 works marked ongoing, including 57 works planned in 2022-2023 or earlier. Additionally, 9 works are marked abandoned, with Rs 9.50 lakh planned on them.

Administrative and technical records show 94 activities have an administrative approval on file and 94 activities have a technical approval on file. Approvals on file were granted by the Sarpanch (65), Gram Panchayat (27), and BDO (2). Photo evidence is available for 53 activities.

The cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out, and 73.7% of payments are linked to a planned activity.

**Data Gaps**
There are significant gaps in activity documentation:
* 488 activities (83.8%) have no fund component on file.
* 488 rows carry no scheme on file for expected beneficiaries.
* 53 activities have no LSDG theme mapped.

### GEO-18 - Is Laxmipur behind on anything?

- used 5 of 6 findings, 281 words, 12 sentences, 23.4 words per sentence, 34 figures, 33% of the handed figures, 1 tries
- place facts used (12 of 62): A1, A3, A6, A7, A2, F1, E2, E1, E5, A4, A5, G3

Laxmipur block has 808 planned activities, with a planned cost of Rs 3.36 crore. While its spending as a percentage of planned cost (52.1%) is the 3rd highest among 16 blocks, the block is still Rs 1.61 crore below its total plan.

**Planning and Execution Gaps**
There are significant gaps in the planning and completion records:
* **Costing and Approvals:** 447 planned activities (55.3%) have no cost attached. Only 166 activities (20.5%) have an administrative approval on file.
* **Work Status:** No works are marked as completed, though 167 are marked as ongoing. This includes 90 works planned in 2022-2023 or earlier that remain ongoing, although 91.0% (Rs 96.18 lakh of Rs 1.06 crore) of their planned cost has been spent.
* **Financial Reconciliation:** While Rs 1.88 crore has been sanctioned and Rs 1.75 crore spent, only 46.1% of cashbook payments are linked to a planned activity.

**Spending Patterns**
The Rs 1.61 crore shortfall against the plan is distributed across several areas:
* **Themes and Sectors:** The largest gaps are in Theme 4 - Water Sufficient Village (Rs 51.55 lakh below plan) and Theme 6 - Self-sufficient Infrastructure in Village (Rs 46.21 lakh below plan). In terms of focus areas, Drinking Water (Rs 48.04 lakh below plan) and Sanitation (Rs 44.29 lakh below plan) show the highest shortfalls.
* **Timeline:** The deficit is most pronounced in the 2025-2026 fiscal year (Rs 65.79 lakh below plan) and 2023-2024 (Rs 61.40 lakh below plan).
* **Sanctioning:** A significant portion of the underspend—Rs 1.45 crore (90.1%)—is associated with activities where no sanctioning authority is recorded on file. When measuring spending specifically against sanctions, Drinking Water accounts for 62.1% (Rs 9.93 lakh) of the shortfall.

### GEO-19 - Mendarajpur - show me what the analysis found.

- used 7 of 8 findings, 368 words, 18 sentences, 20.4 words per sentence, 56 figures, 54% of the handed figures, 1 tries
- place facts used (18 of 61): I1, I2, A1, A2, A3, A5, A7, D, A4, F1, F2, E1, E5, E3, E2, E4, G1, G3

Mendarajpur Gram Panchayat has a population of 3,330 and reports 666 households.

**Planning and Expenditure Patterns**
The Gram Panchayat has 623 planned activities, though 421 of these (67.6%) have no cost attached. Against a planned cost of Rs 3.19 crore, the GP spent Rs 1.32 crore, leaving a gap of Rs 1.88 crore below plan. This underspending is heavily concentrated in activities where the sanctioning authority is not recorded, which accounts for 78.5% (Rs 1.47 crore) of the gap. In terms of output types, Code 101 accounts for 84.0% (Rs 1.58 crore) of the spending measured against plan.

Spending gaps are distributed across several years, with the largest occurring in 2025-2026 (39.7% or Rs 74.56 lakh below plan) and 2023-2024 (33.1% or Rs 62.24 lakh below plan).

**Funding and Focus Areas**
Planned costs consist of Rs 59.89 lakh in tied grants (18.8%) and Rs 2.60 crore in untied grants (81.2%). Tied grants are primarily allocated to Drinking Water (50.5% or Rs 30.27 lakh) and Sanitation (48.2% or Rs 28.87 lakh). Untied grants are largest for Theme 6 - Self-sufficient Infrastructure in Village (39.9% or Rs 1.04 crore) and Theme 4 - Water Sufficient Village (22.5% or Rs 58.37 lakh).

The gap between plan and spending is most notable in Water Conservation (21.7% or Rs 40.75 lakh below plan) and Women and Child Development (16.4% or Rs 30.86 lakh below plan). When measured against sanctions, the largest gaps are in Sanitation (22.4% or Rs 9.04 lakh below sanction) and Drinking Water (21.9% or Rs 8.88 lakh below sanction).

**Execution and Documentation**
While Rs 1.72 crore has been sanctioned for activities with an approval on file, only 139 activities (22.3%) have an administrative approval on file, and 139 have a technical approval on file. 

Regarding project status:
* 131 works are marked ongoing.
* 66 works planned in 2022-2023 or earlier remain marked ongoing, with 83.0% (Rs 88.40 lakh of Rs 1.07 crore) of their planned cost spent.
* 8 works are marked abandoned.
* No works are marked completed.

Photo evidence exists for 107 activities. The cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out, but only 38.3% of payments are linked to a planned activity.

### GEO-20 - Anything notable about Sharagada?

- used 5 of 8 findings, 275 words, 14 sentences, 19.6 words per sentence, 27 figures, 33% of the handed figures, 2 tries
- place facts used (11 of 61): A1, A5, A4, A2, F1, F2, A6, A7, E2, E3, G3

Sharagada Gram Panchayat reports the highest volume of planned activities among the 20-GP sample, with 920 planned activities, and the highest spending on planned activities at Rs 1.88 crore. It also has the highest sanctioned amount for activities with an approval on file at Rs 2.74 crore.

However, there are significant gaps between planning, approval, and execution:

**Planning and Approval Gaps**
A large portion of the planning is not costed or formally approved. 722 of the planned activities (78.5%) have no cost attached. Only 93 of the 920 activities (10.1%) have an administrative approval on file, and 93 activities have a technical approval on file. Additionally, 827 rows carry no scheme on file, accounting for Rs 3.77 crore of the planned cost.

**Spending and Execution Patterns**
While spending is high relative to other GPs, it is low relative to its own plan. Spending is 28.9% of the planned cost, leaving a gap of Rs 4.63 crore below plan. This shortfall is concentrated in 2020-2021, which accounts for 54.9% (Rs 2.54 crore) of the total spending gap.

By sector and theme, the gaps are most prominent in "Theme 6 - Self-sufficient Infrastructure in Village," which accounts for 72.6% (Rs 3.36 crore) of the spending below plan. Within untied grants, Maintenance accounts for 85.0% (Rs 4.25 crore) of the planned amount.

**Work Status and Financial Reconciliation**
No works are marked completed, and 19 works are marked abandoned with Rs 1.19 crore planned. A significant portion of spending is tied to incomplete work; "WORK ONGOING" accounts for 72.7% (Rs 2.07 crore) of the general component of spending. Furthermore, 29.7% of the payments are linked to a planned activity.

### GEO-22 - What has been found in Attabira block?

- used 7 of 8 findings, 271 words, 14 sentences, 19.4 words per sentence, 37 figures, 38% of the handed figures, 1 tries
- place facts used (14 of 63): I4, A1, A2, A3, A4, A5, A7, F1, F2, H2, E2, E1, E5, E3

Attabira block, which consists of one Gram Panchayat in this data (Hirlipali ), has 777 planned activities. However, 563 of these (72.5%) have no cost attached.

**Financial Planning and Spending**
The block's planned cost is Rs 2.46 crore, with Rs 1.25 crore sanctioned and Rs 1.19 crore spent. Spending is Rs 1.27 crore below plan. This deficit is spread across focus areas, with the largest gaps in Drinking Water (Rs 35.94 lakh below plan) and Sanitation (Rs 23.84 lakh below plan). 

Spending linked to planned activities totals Rs 1.06 crore across six fiscal years, with 2023-2024 (Rs 26.50 lakh) and 2022-2023 (Rs 25.73 lakh) being the largest contributors. 

**Record Keeping and Approvals**
There are significant gaps in administrative records:
* 688 activities (88.5%) have no scheme on file.
* 688 activities have no sanctioning authority recorded, accounting for Rs 1.17 crore of the spending deficit.
* Only 89 of the 777 activities (11.5%) have an administrative approval on file, and 89 have a technical approval on file.
* 62 activities with a planned cost of Rs 34.45 lakh have no LSDG theme mapped.

**Work Execution and Abandonment**
No works are marked as completed. While 89 works are marked ongoing, 52 of those were planned in 2022-2023 or earlier; these have spent Rs 63.37 lakh of their Rs 70.00 lakh planned cost.

A total of 29 activities have been abandoned, with 16 of those (55.2%) originating in 2022-2023. Notably, Attabira accounts for 91.2% of the planned money on abandoned works within the "Markets and fairs" focus area (Rs 10.30 lakh) and 100% of abandoned activities in the "Agriculture" focus area (1 activity).

### GEO-24 - Is Lahunipara block an exception to anything?

- used 7 of 7 findings, 216 words, 11 sentences, 19.6 words per sentence, 24 figures, 50% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (11 of 59): A3, A5, A1, A2, A6, G1, G3, E2, E1, E5, E3

Lahunipara block, which consists of Haldikudar Gram Panchayat, has the lowest planned cost of 16 blocks at Rs 1.66 crore and the 2nd lowest spending at Rs 75.12 lakh. Of its 582 planned activities, 356 (61.2%) have no cost attached. Spending is 45.3% of the planned cost. The block's cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out, with 73.7% of payments linked to a planned activity.

Regarding execution, no works are marked completed. While 92 works are marked ongoing, 57 works planned in 2022-2023 or earlier also remain ongoing; these have spent Rs 40.99 lakh of their Rs 56.42 lakh planned cost. Additionally, 9 works are marked abandoned, with Rs 9.50 lakh planned on them.

Lahunipara is an exception to several planning and spending patterns observed across most other blocks. It diverges from the typical trend where Maintenance and New/Fresh lead in planned cost and untied grant planning, and where they are also the lowest in spending measured against plan. Similarly, it deviates from the common pattern where Code 101 and Code 105 lead in planned cost, untied grant planning, and spending for the general component. Furthermore, whereas most blocks show Code 101 and Code 105 as the lowest in spending measured against plan, Lahunipara's lowest are Code 101 and Code 104.

What the officer sees instead:

```
Lahunipara block
- Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 16 blocks. The middle value is Rs 1.40 crore.
- Lahunipara block has 582 planned activities, the 6th fewest of 16 blocks. The middle value for these 16 is 712.
- 356 of them (61.2%) have no cost attached.
- Spending is 45.3% of the planned cost, the 7th highest of 16 blocks. The middle value is 36.6%.
- Its cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out.
- 73.7% of the payments are linked to a planned activity, the 4th highest of 16 blocks. The middle value is 46.5%.
- No works are marked completed.
- 92 works are marked ongoing, the 6th fewest of 16 blocks. The middle value is 104.
- 57 works planned in 2022-2023 or earlier are still marked ongoing. Rs 40.99 lakh of their Rs 56.42 lakh planned cost has been spent (72.7%).
- 9 works are marked abandoned, with Rs 9.50 lakh planned on them. 5 of them were planned in 2020-2021.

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

- used 6 of 8 findings, 327 words, 18 sentences, 18.2 words per sentence, 43 figures, 33% of the handed figures, 2 tries
- place facts used (17 of 60): I4, J, A1, A2, A3, D, A5, A6, F1, E2, E3, E5, G3, CT, CT, C, C

Sheragada block consists of one Gram Panchayat in the current data, Sharagada Gram Panchayat.

**Planning and Spending Patterns**
The block has 920 planned activities, with 722 of them (78.5%) having no cost attached. The planned cost is Rs 6.51 crore, of which Rs 1.50 crore is tied grant (23.1%) and Rs 5.00 crore is untied grant (76.9%). Total spending on planned activities is Rs 1.88 crore, which is 28.9% of the planned cost.

Activity planning is spread across six fiscal years. The highest number of activities were planned in 2023-2024 (433 activities), while the highest planned cost occurred in 2020-2021 (Rs 2.90 crore). Spending is also spread across six years, with the highest spending recorded in 2023-2024 (Rs 44.41 lakh).

**Work Execution and Approvals**
Spending is heavily concentrated in certain areas: 72.0% of spending (Rs 2.05 crore) is attributed to the Gram Panchayat as the sanctioning authority. Of the 93 activities with an administrative approval on file, the Gram Panchayat accounts for 90.3%. Furthermore, the Gram Panchayat is the sanctioning authority for 98.8% (84 activities) of the 85 works marked as ongoing.

There are several execution gaps:
* No works are marked as completed.
* 19 works are marked abandoned, with Rs 1.19 crore planned on them; 6 of these were planned in 2025-2026.
* 36 works planned in 2022-2023 or earlier remain ongoing, though 95.6% (Rs 87.38 lakh) of their Rs 91.43 lakh planned cost has been spent.
* Only 29.7% of payments are linked to a planned activity.

**Thematic Distribution**
Activities are distributed across LSDG themes. The largest share is Theme 8 - Village with Good Governance with 461 activities, though nothing has been spent on this theme. Theme 6 - Self-sufficient Infrastructure in Village has 243 activities with a planned cost of Rs 4.18 crore and Rs 82.17 lakh spent. In contrast, some sectors like Education (15 activities, Rs 15.02 lakh planned) and Agriculture (22 activities, Rs 3.00 lakh planned) have seen nothing spent.

### GEO-29 - How is Khordha district doing overall?

- used 1 of 8 findings, 332 words, 16 sentences, 20.8 words per sentence, 47 figures, 15% of the handed figures, 2 tries
- place facts used (29 of 63): I4, A1, A3, A4, A5, A6, A7, A2, F1, F2, D, H1, H2, G1, G3, D, DS, DS, E1, E2, E3, E5, E4, C, C, C, C, C, C

Khordha district, which includes 1 block and 3 Gram Panchayats in the data, has 1,316 planned activities with a total planned cost of Rs 5.95 crore. Against this, Rs 4.06 crore has been sanctioned and Rs 3.33 crore has been spent. Overall, spending is 55.9% of the planned cost, which is Rs 2.63 crore below plan.

Planning and approval records show that 546 activities (41.5%) have no cost attached. There are administrative approvals on file for 355 activities and technical approvals for 354 activities. These approvals were granted by the Sarpanch (307), Engineer (47), and SARAPNCH (1). However, 48 activities have an approval cost recorded without a corresponding approval record, and 77 activities with a planned cost of Rs 59.20 lakh have no mapped LSDG theme.

Financial records indicate that the district received Rs 13.97 crore and paid out Rs 14.41 crore, though only 23.1% of payments are linked to a planned activity. Of the total planned cost, Rs 2.13 crore (35.9%) is tied grant and Rs 3.82 crore (64.1%) is untied grant. Sanctions include Rs 2.86 crore across 270 approvals from the XV Finance Commission and Rs 1.20 crore across 85 approvals from the 5th State Finance Commission.

Regarding implementation, 353 works are marked as ongoing, while only 1 work is marked completed. Twenty-one works are marked abandoned, with Rs 36.38 lakh planned on them. There is a backlog of 145 works planned in 2022-2023 or earlier that remain ongoing; for these, Rs 1.85 crore of the Rs 2.15 crore planned cost has been spent. Photo evidence is available for 293 activities through 4,154 uploads.

Sectoral spending gaps are most significant in Sanitation, which is Rs 70.08 lakh below plan, and Drinking water, which is Rs 35.86 lakh below plan. Several sectors have had nothing spent despite planned allocations, including Water Conservation (Rs 11.46 lakh), Poverty allevation programme (Rs 9.00 lakh), Animal husbandry (Rs 1.64 lakh), Rural electrification (Rs 12,000), Libraries (Rs 10,500), and Technical training and vocational education (Rs 1,000).

### GEO-30 - What has the analysis found in Koraput?

- used 8 of 8 findings, 252 words, 13 sentences, 19.4 words per sentence, 29 figures, 41% of the handed figures, 2 tries
- place facts used (12 of 63): A1, A3, A2, A7, C, C, D, A4, E2, E3, E1, E5

Koraput district has 1,455 planned activities, with a planned cost of Rs 9.51 crore. However, 695 of these activities have no cost attached, with Laxmipur accounting for 447 and Boipariguda for 248 of these cases.

There is a significant gap between planning and execution, with spending totaling Rs 6.36 crore below plan,. This underspending is heavily concentrated in Boipariguda, which accounts for 74.7% of the gap (Rs 4.75 crore below plan). Chronologically, the 2023-2024 fiscal year is the primary driver of this gap, accounting for 69.2% of the underspending (Rs 4.40 crore below plan). This follows a period where 2023-2024 also saw the highest concentration of planned costs at Rs 4.90 crore.

Sector-wise, Rural Housing shows a total lack of spending against a planned cost of Rs 2.13 crore, contributing 33.5% (Rs 2.13 crore) to the district's total spending gap. On a broader scale, Koraput accounts for 95.7% (Rs 2.13 crore) of the total spending gap for Rural Housing across nine districts. Drinking water also shows a notable gap of Rs 1.74 crore below plan, with Rs 86.97 lakh spent against a planned Rs 2.61 crore.

Regarding funding and approvals, Rs 7.74 crore is planned as untied grants, with Boipariguda holding 67.6% of this amount (Rs 5.23 crore). While Rs 3.50 crore has been sanctioned, spending remains Rs 37.43 lakh below sanction across the two blocks.

Project tracking indicates that no works are marked as completed or abandoned. Instead, 282 works are marked ongoing, including 154 works planned in 2022-2023 or earlier.

### GEO-32 - Sundergarh district - what should I look at?

- used 7 of 8 findings, 312 words, 15 sentences, 20.8 words per sentence, 39 figures, 43% of the handed figures, 1 tries
- place facts used (13 of 64): A1, A3, A2, A5, A7, D, F1, F2, E2, E1, E5, E3, E4

Sundargarh district has 1,129 planned activities, with a total planned cost of Rs 3.88 crore. Of these activities, 623 (55.2%) have no cost attached. The district has spent Rs 1.69 crore on planned activities, which is Rs 2.19 crore below the plan.

**Planning and Budgeting Patterns**
Untied grants total Rs 2.59 crore, with a heavy concentration in "Theme 6 - Self-sufficient Infrastructure in Village," which accounts for 52.9% (Rs 1.37 crore) of these grants despite representing only 20.9% of the activities. When looking at focus areas for untied grants, Roads is the largest at 22.3% (Rs 57.84 lakh), followed by Drinking water at 13.8% (Rs 35.67 lakh).

**Spending and Execution Gaps**
The shortfall of Rs 2.19 crore against the plan is distributed across the two Gram Panchayats, with Karuabahal accounting for 58.6% (Rs 1.28 crore) and Haldikudar accounting for 41.4% (Rs 90.62 lakh). In terms of focus areas, the largest gaps relative to the plan are in Drinking water (Rs 64.45 lakh below plan) and Sanitation (Rs 55.17 lakh below plan). 

Regarding sanctions, spending is Rs 37.66 lakh below the sanctioned amount. This gap is most prominent in Sanitation, which represents 32.6% (Rs 12.29 lakh) of the underspend. 

**Administrative and Record-Keeping Observations**
There is a significant gap in sanctioning documentation: 82.8% (Rs 1.81 crore) of the spending shortfall against the plan is linked to activities where no sanctioning authority is recorded. Currently, 162 activities have administrative approval on file and 162 have technical approval. 

**Work Status and Evidence**
No works are marked as completed. While 160 works are marked as ongoing, 95 of these were planned in 2022-2023 or earlier, with Rs 94.33 lakh of their Rs 1.18 crore planned cost already spent. Additionally, 17 works have been marked as abandoned, totaling Rs 29.26 lakh in planned costs, with 7 of these planned in 2021-2022. Photo evidence is available for 103 activities.

### L01 - What should I know about Kandhamal?

- used 7 of 8 findings, 350 words, 20 sentences, 17.5 words per sentence, 50 figures, 45% of the handed figures, 1 tries
- place facts used (17 of 62): I4, A1, A3, A5, A6, A7, A4, E1, E2, E3, E5, E4, A2, D, F1, G1, G3

Kandhamal district (represented by 1 block and 1 Gram Panchayat in this data) shows low planning and spending levels relative to other districts. It has 573 planned activities, the 2nd fewest of 9 districts. The total planned cost is Rs 3.48 crore, the 2nd lowest of 9 districts.

**Spending and Execution**
Actual spending is the lowest among the 9 districts at Rs 58.17 lakh, representing 16.7% of the planned cost. This is Rs 2.90 crore below plan. Sanctioned amounts for activities with approvals on file (Rs 1.14 crore) are also the lowest of 9 districts. 

Project execution appears slow:
* 132 works are marked ongoing.
* Only 3 works are marked completed out of a sample of 17.
* 17 works are marked abandoned, with 16 of these planned in 2022-2023.
* 42 works planned in 2022-2023 or earlier remain ongoing, with 64.4% (Rs 24.82 lakh) of their Rs 38.51 lakh planned cost spent.
* Photo evidence is available for 75 activities, the lowest of 9 districts.

**Planning and Budgetary Patterns**
There is a significant presence of activities without costs: 241 activities (42.1%) have no cost attached, with a heavy concentration in 2023-2024, which accounts for 167 of these costless activities.

Budgetary allocation is heavily skewed toward untied grants, which make up 80.3% (Rs 2.80 crore) of the planned cost. Of this untied grant, 67.9% (Rs 1.90 crore) is concentrated in Theme 6 - Self-sufficient Infrastructure in Village. Tied grants account for 19.7% (Rs 68.50 lakh), primarily supporting Drinking Water (57.6%) and Sanitation (42.4%).

**Sectoral and Administrative Observations**
Drinking water and the maintenance of community systems are the largest focus areas by planned cost. In terms of ongoing work, Theme 4 - Water Sufficient Village has the highest share at 40.2% (53 activities).

Administrative records show gaps:
* Only 136 activities (23.7%) have an administrative approval on file.
* 76.3% (437 activities) have no scheme recorded on file and no fund component recorded on file.
* The cashbook indicates Rs 1.69 crore received and Rs 1.24 crore paid out, though only 47.0% of payments are linked to a planned activity.

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 298 words, 12 sentences, 24.8 words per sentence, 47 figures, 67% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Analysis of expenditure across the 16 blocks shows that spending is generally distributed without any single block dominating. Total spending across 16 blocks is Rs 25.35 crore, with Bhubaneswar at 13.1% (Rs 3.33 crore) and Rangeilunda at 10.8% (Rs 2.73 crore). Similarly, spending linked to a planned activity totals Rs 24.00 crore across 16 blocks, where Bhubaneswar accounts for 13.6% (Rs 3.26 crore) and Rangeilunda for 10.7% (Rs 2.57 crore).

Specific fiscal years and planning measures show the following distributions:
* **FY 2020-2021:** Spending linked to a planned activity totals Rs 42.43 lakh across 16 blocks, with Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh).
* **FY 2021-2022:** Spending linked to a planned activity totals Rs 4.16 crore across 16 blocks, with Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh).
* **Plan Variance:** Spending measured against plan totals Rs 51.96 crore below plan across 16 blocks, with Rangeilunda at 17.5% (Rs 9.11 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan).

Regarding broader expenditure patterns:
* **Operational Trends:** In 14/16 blocks, "WORK ONGOING" represents the majority of voucher-linked spending among activity status values. Additionally, spending linked to a planned activity is increasing over the calendar quarter in 9/16 blocks.
* **Distribution:** Spending measured against plan is spread evenly across fund component values in 15/16 blocks, and spending measured against sanction is spread evenly across type of work values in 14/16 blocks.
* **Block-level Observations:** Bhubaneswar has the highest cashbook money paid out among blocks across 4/6 fiscal years. Bhubaneswar and Rangeilunda lead in several measures across 5/9 categories, while Bheden has the highest several measures across 6/9 categories. Barpali leads in measures related to sanction records, sanctioned amount, and spending linked to a planned activity.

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

- used 10 of 11 findings, 247 words, 11 sentences, 22.5 words per sentence, 33 figures, 54% of the handed figures, 2 tries

Drinking water and Sanitation lead in tied grant planning in 19/20 Gram Panchayats, with Bheden being the exception. However, in 7/9 districts, Drinking water and Sanitation show the lowest spending measured against sanction. 

Within the "Water Sufficient Village" theme, spending is Rs 1.39 crore below sanction, with "Drinking water supply structure" accounting for 47.8% (Rs 66.60 lakh) of that gap. Specifically for drinking water supply structures, spending is Rs 66.60 lakh below sanction, with the largest deficits in Andhrua (21.2%, Rs 14.10 lakh) and Itipur (9.6%, Rs 6.39 lakh). Additionally, spending for this asset category is Rs 2.26 crore below plan, with the largest gaps in Laxmipur (15.5%, Rs 34.96 lakh) and Bandhpali (10.9%, Rs 24.70 lakh).

There are notable gaps in documentation regarding sanctioning authorities for these works. Of the Rs 2.26 crore below plan for drinking water supply structures, 69.8% (Rs 1.58 crore) is associated with a "(not recorded)" sanctioning authority. Similarly, planned money on abandoned works for this category totals Rs 3.77 lakh, all of which (100.0%) is linked to a "(not recorded)" sanctioning authority. These abandoned works are primarily located in Chikilli (57.2%, Rs 2.15 lakh) and Govindapur (42.8%, Rs 1.61 lakh).

Other financial patterns include the extreme concentration of SC-labelled component spending, which totals Rs 1.79 lakh and is entirely (100.0%) concentrated in Kalyansinghpur. Total voucher-linked spending for drinking water supply structures is Rs 2.42 crore, with the highest amounts in Sharagada (12.9%, Rs 31.18 lakh) and Kalimela (8.6%, Rs 20.83 lakh).

### L04 - what should I know about Cuttack?

- used 4 of 8 findings, 295 words, 16 sentences, 18.4 words per sentence, 45 figures, 44% of the handed figures, 2 tries
- place facts used (17 of 63): A1, A3, A2, A5, A6, A7, D, G3, E2, E1, E5, E3, F1, F2, H1, J, J

Cuttack district has 1,104 planned activities, with a planned cost of Rs 5.35 crore. Of these activities, 465 (42.1%) have no cost attached. Total spending on planned activities is Rs 2.17 crore, which is 40.5% of the planned cost and Rs 3.18 crore below plan. This spending is distributed between Dadhapatna (Rs 1.24 crore, 57.1%) and Govindapur (Rs 92.85 lakh, 42.9%).

**Financial and Planning Patterns**
The district's planned cost is primarily composed of untied grants totaling Rs 3.69 crore (69.1%), with tied grants accounting for Rs 1.65 crore (30.9%). A significant portion of untied grant planning is concentrated in Theme 6 - Self-sufficient Infrastructure in Village, which accounts for 84.3% (Rs 3.11 crore). In terms of focus areas, Roads represent the largest share of untied grant planning at 41.6% (Rs 1.53 crore). 

Regarding actual expenditure, the general component of spending totals Rs 2.38 crore, with the largest shares going to Roads at 24.2% (Rs 57.60 lakh) and Drinking water at 22.7% (Rs 54.22 lakh). Only 23.8% of payments are linked to a planned activity.

**Execution and Record Keeping**
There are significant gaps in project completion and documentation:
* No works are marked completed.
* 181 works are marked ongoing, including 90 works planned in 2022-2023 or earlier.
* 125 works are marked abandoned, 95 of which were planned in 2023-2024.
* Only 181 of the 1,104 activities (16.4%) have an administrative approval on file, and 181 activities have a technical approval on file.
* 3 activities have an approval cost recorded but no approval record.

**Block-level Distribution**
The data covers two blocks:
* Baranga block: 565 activities, Rs 2.34 crore planned, Rs 1.24 crore spent (52.9% of plan).
* Tangi Choudwar block: 539 activities, Rs 3.00 crore planned, Rs 92.85 lakh spent (30.9% of plan).

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 221 words, 9 sentences, 24.6 words per sentence, 33 figures, 66% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Analysis of sanctions across the 20-Gram-Panchayat sample as of 2026-09-11 reveals the following patterns:

**Spending Trends and Distribution**
In most districts (5/9), both the total sanctioned amount and the average sanctioned amount per Gram Panchayat-year are decreasing over the fiscal year. Kandhamal is an exception where both are increasing, while Khordha, Ganjam, and one other district show no clear pattern.

Regarding sanctioning authorities, records for Sarpanches total Rs 16.77 crore across 9 districts, with the largest shares in Khordha at 21.7% (Rs 3.64 crore) and Koraput at 19.0% (Rs 3.19 crore). Sanctions by BDOs are more concentrated across 4 districts, with Bargarh accounting for 68.8% (Rs 3.69 crore) of the Rs 5.36 crore total. Overall, there are 2,040 sanctions across 9 districts, with Bargarh (17.7%, 362 sanctions) and Ganjam (17.5%, 356 sanctions) recording the highest volumes.

**Work and Output Classifications**
Certain output types and work categories appear consistently across the sample:
* **Output Types:** In 7/9 districts, Code 101 has the highest sanctioned amount. Additionally, in 8/9 districts, Code 101 and Code 105 lead in sanctioned amount, with Malkangiri being the exception where Code 101 and Code 104 lead.
* **Work Type:** In 7/9 districts, "New/Fresh" work has the highest sanctioned amount.

Khordha and Ganjam are exceptions to the prevailing patterns for both output type Code 101 and "New/Fresh" work types.

What the officer sees instead:

```
- Within the whole of Monthly Money Flows by Gram Panchayat, sanction records totals 2,040 sanctions across 9 districts. It is spread across them without one standing out: the largest is Bargarh at 17.7% (362 sanctions), then Ganjam at 17.5% (356 sanctions). The remaining 7 together account for 1,322 sanctions. For size: Bargarh holds 18.1% of the 8,529 vouchers behind these totals, against 17.7% of sanction records -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within sanctioning authority Sarpanch, sanctioned amount totals Rs 16.77 crore across 9 districts. It is spread across them without one standing out: the largest is Khordha at 21.7% (Rs 3.64 crore), then Koraput at 19.0% (Rs 3.19 crore). The remaining 7 together account for Rs 9.94 crore. For size: Khordha holds 23.3% of the 1,319 activities behind these totals, against 21.7% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most districts (5/9), sanctioned amount is decreasing over fiscal year. Exceptions: Kandhamal (sanctioned amount is increasing over fiscal year); Khordha (no clear pattern); Ganjam (no clear pattern) and 1 others
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within sanctioning authority BDO, sanctioned amount totals Rs 5.36 crore across 4 districts. It is concentrated: Bargarh accounts for 68.8% of it (Rs 3.69 crore). The remaining 3 together account for Rs 1.68 crore. For size: Bargarh holds 66.0% of the 347 activities behind these totals, against 68.8% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most districts (7/9), Code 101 has the highest sanctioned amount among output type values. Exception: Khordha (different pattern); Ganjam (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (8/9), Code 101 and Code 105 lead in sanctioned amount among output type values. Exception: Malkangiri (Code 101 and Code 104 lead in sanctioned amount among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (7/9), New/Fresh has the highest sanctioned amount among type of work values. Exception: Khordha (different pattern); Ganjam (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (5/9), average sanctioned amount per Gram Panchayat-year is decreasing over fiscal year. Exceptions: Kandhamal (average sanctioned amount per Gram Panchayat-year is increasing over fiscal year); Khordha (no clear pattern); Ganjam (no clear pattern) and 1 others
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### L06 - What should I know about Kalimela?

- used 4 of 8 findings, 296 words, 15 sentences, 19.7 words per sentence, 44 figures, 33% of the handed figures, 2 tries
- place facts used (18 of 61): A1, A3, A7, A5, A6, D, A2, G3, H2, C, C, C, C, E1, E5, E3, F1, F2

Kalimela block has 852 planned activities, with a planned cost of Rs 7.65 crore. This is the 2nd highest planned cost among 16 blocks. However, spending is Rs 5.90 crore below plan, and the total spend of Rs 1.76 crore represents 23.0% of the planned cost, which is the 4th lowest of 16 blocks. Of the planned cost, Rs 6.73 crore is untied grant (87.9%) and Rs 92.28 lakh is tied grant (12.1%).

There are significant gaps in record-keeping and financial mapping:
* 392 planned activities (46.0%) have no cost attached.
* A large portion of records are missing key details: 684 activities (80.3%) have no fund component on file, and Rs 5.57 crore (72.7%) of the planned cost has no scheme on file.
* Only 33.3% of payments are linked to a planned activity, which is the 6th lowest among 16 blocks.
* 49 activities have no LSDG theme mapped, with a planned cost of Rs 34.90 lakh.

Spending and planning are concentrated in specific areas:
* Drinking water is the largest focus area, with Rs 3.74 crore planned (48.8% of planned cost ) and Rs 60.98 lakh spent.
* Public Works accounts for 100.0% (Rs 2.06 crore) of spending for the general component.
* Several sectors have seen no spending despite planning: land improvement (57 activities, Rs 73.95 lakh planned), poverty alleviation programmes (114 activities, Rs 37.09 lakh planned), and the public distribution system (5 activities, Rs 3.00 lakh planned).

Regarding work progress and approvals:
* 154 works are marked ongoing, and 55 works planned in 2022-2023 or earlier remain ongoing.
* 22 works are marked abandoned, 21 of which were planned in 2024-2025.
* Administrative approvals on file are recorded for 168 activities (19.7%). 168 activities also have a technical approval on file.

### L07 - How are untied funds being used?

- used 15 of 15 findings, 343 words, 12 sentences, 28.6 words per sentence, 42 figures, 45% of the handed figures, 1 tries

As of 2026-09-11, the analysis of the 20-Gram-Panchayat sample reveals the following patterns regarding the use of untied funds:

**Planning and Resource Allocation**
Untied grant planning is heavily concentrated in "Theme 6 - Self-sufficient Infrastructure in Village," which has the highest planned amount across 18 of the 20 Gram Panchayats. Within this theme, the vast majority of planned funds (Rs 29.98 crore or 99.7%) are allocated to Public Works, though 62.6% of these funds (Rs 18.84 crore) are not linked to a recorded scheme. 

In contrast, "Theme 8 - Village with Good Governance" has a total untied grant plan of Rs 3.57 crore. This is primarily directed toward Buildings (Rs 2.64 crore or 74.2%), with the focus areas being GP Office Infrastructure at Rs 2.04 crore (57.3%) and Poverty alleviation programmes at Rs 1.52 crore (42.7%).

**Spending and Execution**
For Theme 8, untied grants represent the bulk of both general spending (Rs 1.19 crore or 88.3%) and voucher-linked spending (Rs 1.07 crore or 92.9%). However, untied grants also account for the largest portion of spending that fell below sanction, totaling Rs 13.35 lakh (63.5%).

**Geographic and Categorical Concentrations**
Certain locations and categories show significant concentration of funds:
* **Boipariguda:** This GP accounts for 95.7% (Rs 2.13 crore) of planned untied grants for Rural housing and 66.4% (Rs 2.29 crore) of planned untied grants for Beneficiary Oriented Programmes.
* **Asset Categories:** Within the "Uncategorised" asset category, planned untied grants total Rs 17.92 crore, with Maintenance of community system (Rs 3.77 crore or 21.0%) and Rural housing (Rs 2.23 crore or 12.4%) being the largest focus areas.

**General Trends**
* **Work Type:** "New/Fresh" is the highest planned work type across 6 of 7 LSDG themes. Across 8 of 9 districts, "Maintenance" and "New/Fresh" are the leading work types for untied grant planning.
* **Target Beneficiaries:** Across all social composition groups, the majority of untied grant planning is designated for "ALL/ General public".
* **Output Types:** In 18 of 20 Gram Panchayats, Code 101 and Code 105 are the leading output types for planned untied grants.

### MEA-02 - What does the analysis say about photo evidence?

- used 18 of 20 findings, 376 words, 17 sentences, 22.1 words per sentence, 46 figures, 52% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The analysis of photo evidence across the 20-Gram Panchayat sample reveals the following patterns:

**General Distribution and Volume**
Across all planned work and money, there are 1,675 activities with photo evidence. This total is identical for costed activities. These are distributed across the sample without one Gram Panchayat standing out, though Laxmipur has the most at 9.4% (158 activities), followed by Kalimela at 7.7% (129 activities). 

Within the XV Finance Commission scheme, there are 1,254 activities with photo evidence, with Laxmipur at 8.7% (109 activities) and Kalimela at 8.5% (107 activities). However, geotagged photo uploads for this scheme total 7,090, with a high concentration in Itipur, which accounts for 49.7% (3,527 photo uploads).

**Concentration by Category and Theme**
Photo evidence is highly concentrated in specific categories:
* **LSDG Theme 8 (Village with Good Governance):** There are 59 activities with photo evidence. All 100.0% (59 activities) are categorized as Public Works, and 83.1% (49 activities) are focused on GP Office Infrastructure.
* **Uncategorised Assets:** Only 2 activities have photo evidence, both of which (100.0%) are in Dadhapatna.
* **Agriculture Focus Area:** Only 1 activity has photo evidence, which is in Itipur (100.0%).
* **Beneficiary Oriented Programmes:** Only 2 activities have photo evidence, split between Govindapur (50.0%, 1 activity) and Itipur (50.0%, 1 activity).

**Systemic Trends in Geotagged Uploads**
Several consistent patterns emerge across the sample:
* **Administrative and Financial:** The Sarpanch accounts for the majority of geotagged photo uploads across all fiscal years and is the highest for activities with photo evidence across most LSDG themes (6/7). Tied Grants account for the majority of geotagged photo uploads across all social composition groups.
* **Operational:** In 17 of 20 Gram Panchayats, "WORK ONGOING" is the most common status for geotagged photo uploads. In 19 of 20 Gram Panchayats, "Code 101" accounts for the majority of these uploads.
* **Thematic and Temporal:** The XV Finance Commission accounts for the majority of geotagged photo uploads in 5 of 6 fiscal years. "Drinking water and Sanitation" lead in uploads across most fiscal years (5/6). 
* **Demographic:** For 6 of 7 LSDG themes, the "Mixed" social composition group accounts for the majority of geotagged photo uploads, and population size bands of 2,500 to 5,000 and 5,000 to 10,000 people lead in uploads.

What the officer sees instead:

```
- Within asset category Uncategorised, activities with photo evidence totals 2 activities across 20 Gram Panchayats. It is concentrated: Dadhapatna accounts for 100.0% of it (2 activities). The remaining 19 together account for 0 activities. For size: Dadhapatna holds 3.3% of the 8,439 activities behind these totals, against 100.0% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Agriculture, activities with photo evidence totals 1 activities across 20 Gram Panchayats. It is concentrated: Itipur accounts for 100.0% of it (1 activities). The remaining 19 together account for 0 activities. For size: Itipur holds 3.1% of the 321 activities behind these totals, against 100.0% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with photo evidence totals 59 activities across 2 focus area values. It is concentrated: GP Office Infrastructure accounts for 83.1% of it (49 activities). The one remaining, Poverty allevation programme, accounts for 10 activities. For size: GP Office Infrastructure holds 6.2% of the 1,748 activities behind these totals, against 83.1% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, activities with photo evidence totals 59 activities across 2 activity type values. It is concentrated: Public Works accounts for 100.0% of it (59 activities). The one remaining, Beneficiary Oriented Programmes, accounts for 0 activities. For size: Public Works holds 27.3% of the 1,748 activities behind these totals, against 100.0% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costed, activities with photo evidence totals 1,675 activities across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Laxmipur at 9.4% (158 activities), then Kalimela at 7.7% (129 activities). The remaining 18 together account for 1,388 activities. For size: Laxmipur holds 6.4% of the 5,630 activities behind these totals, against 9.4% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within activity type Beneficiary Oriented Programmes, activities with photo evidence totals 2 activities across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 50.0% (1 activities), then Itipur at 50.0% (1 activities). The remaining 18 together account for 0 activities. For size: Govindapur holds 2.4% of the 3,286 activities behind these totals, against 50.0% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, geotagged photo uploads totals 7,090 photo uploads across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Itipur at 49.7% (3,527 photo uploads), then Kalimela at 6.9% (488 photo uploads). The remaining 17 together account for 3,075 photo uploads. For size: Itipur holds 6.4% of the 1,502 activities behind these totals, against 49.7% of geotagged photo uploads -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Activity Lifecycle - Every Planned Work and Its Money, activities with photo evidence totals 1,675 activities across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Laxmipur at 9.4% (158 activities), then Kalimela at 7.7% (129 activities). The remaining 18 together account for 1,388 activities. For size: Laxmipur holds 6.4% of the 12,704 activities behind these totals, against 9.4% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, activities with photo evidence totals 1,254 activities across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Laxmipur at 8.7% (109 activities), then Kalimela at 8.5% (107 activities). The remaining 17 together account for 1,038 activities. For size: Laxmipur holds 7.3% of the 1,502 activities behind these totals, against 8.7% of activities with photo evidence -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most LSDG theme values (6/7), Mixed accounts for the majority of geotagged photo uploads among social composition groups. Exception: Theme 4 - Water Sufficient Village (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all fiscal years, Sarpanch accounts for the majority of geotagged photo uploads among sanctioning authority values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), 2,500 to 5,000 people and 5,000 to 10,000 people lead in geotagged photo uploads among population size bands. Exception: Theme 1 - Poverty Free and Enhanced Livelihoods Village (10,000 people and above and 2,500 to 5,000 people lead in geotagged photo uploads among population size bands)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of geotagged photo uploads among output type values. Exception: Chikilli (no clear pattern)
   (ranked 24 of 32 in the current feed)

- Across most fiscal years (5/6), XV Finance Commission accounts for the majority of geotagged photo uploads among scheme values. Exception: 2024-2025 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (8/9), Code 101 and Code 105 lead in geotagged photo uploads among output type values. Exception: Kandhamal (Code 101 and Code 106 lead in geotagged photo uploads among output type values)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most Gram Panchayats (17/20), WORK ONGOING accounts for the majority of geotagged photo uploads among activity status values. Exception: Boipariguda (no clear pattern); Chikilli (no clear pattern); Laxmipur (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most fiscal years (5/6), Drinking water and Sanitation lead in geotagged photo uploads among focus area values. Exception: 2025-2026 (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Tied Grant accounts for the majority of geotagged photo uploads among fund component values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most districts (8/9), Maintenance and New/Fresh lead in geotagged photo uploads among type of work values. Exception: Kandhamal (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most LSDG theme values (6/7), Sarpanch has the highest activities with photo evidence among sanctioning authority values. Exception: Theme 1 - Poverty Free and Enhanced Livelihoods Village (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-03 - Anything about technical sanction?

- used 17 of 17 findings, 385 words, 14 sentences, 27.5 words per sentence, 44 figures, 65% of the handed figures, 1 tries

Analysis of technical approvals across the 20-Gram-Panchayat sample as of 2026-09-11 reveals the following patterns:

**Scheme and Authority Trends**
The XV Finance Commission is the primary scheme for activities with technical approval across most fiscal years, with a notable concentration in "Theme 4 - Water Sufficient Village," where it accounts for 83.2% (475 activities). In "Theme 6 - Self-sufficient Infrastructure in Village," approvals are more distributed between the XV Finance Commission at 52.4% (344 activities) and the 5th State Finance Commission at 45.4% (298 activities). For "Theme 8 - Village with Good Governance," the 5th State Finance Commission accounts for 50.7% (34 activities) and the XV Finance Commission for 44.8% (30 activities). Across all fiscal years, the Sarpanch is the majority sanctioning authority for activities with technical approval, accounting for 63.0% (413 activities) within Theme 6.

**Operational and Geographic Patterns**
Drinking Water and Sanitation lead in activities with technical approval among focus areas. Regarding output types, Code 101 accounts for the majority of technical approvals in 19 out of 20 Gram Panchayats. This is reflected at the district level, where Code 101 and Code 105 lead in 7 out of 9 districts, though Sundargarh and Malkangiri districts show a lead for Code 101 and Code 104. For output type Code 110, approvals are very low, totaling only 2 activities across the sample, split between Boipariguda (1 activity) and Kalimela (1 activity).

**Status and Demographic Observations**
In 17 out of 20 Gram Panchayats, the majority of activities with technical approval are listed as "WORK ONGOING". In terms of population size, those with 10,000 people and above and those under 2,500 people have the lowest activities with technical approval across 6 out of 7 LSDG themes.

**Funding and Social Composition**
Tied Grants have the highest activities with technical approval across all social composition groups. Among social composition groups, "Mixed" accounts for the majority of activities with technical approval across all fiscal years, while the "Other" group has the lowest activities with technical approval among tied or untied grant values.

**Exceptions and Temporal Trends**
Chikilli Gram Panchayat has the lowest activities with technical approval across 5 out of 6 fiscal years, with 2023-2024 being the exception. Additionally, while technical approval records peaked in 2024-2025 for most social composition groups, no such pattern was observed for the "Mixed" group.

### MEA-05 - How is the tied grant behaving?

- used 20 of 20 findings, 354 words, 15 sentences, 23.6 words per sentence, 65 figures, 40% of the handed figures, 2 tries

Across 19 Gram Panchayats, the total planned tied grant is Rs 10.91 crore. This was distributed across fiscal years as follows: Rs 3.12 crore in 2020-2021, Rs 3.26 crore in 2021-2022, Rs 3.13 crore in 2022-2023, Rs 2.46 crore in 2023-2024, Rs 2.52 crore in 2024-2025, and Rs 3.18 crore in 2025-2026. Planning totals varied by Gram Panchayat; for instance, Sharagada planned Rs 1.13 crore (10.3%) of the overall total and led planning in 2021-2022 (Rs 34.77 lakh, 10.7%), 2022-2023 (Rs 41.72 lakh, 13.3%), and 2024-2025 (Rs 18.25 lakh, 7.2%). Bheden led planning in 2020-2021 (Rs 30.39 lakh, 9.7%) and 2025-2026 (Rs 79.27 lakh, 25.0%).

The Sarpanch is the primary sanctioning authority, accounting for 56.7% (Rs 6.19 crore) of the Rs 10.91 crore total and representing the majority of planned grants in 5 out of 6 fiscal years, except for 2020-2021. In 2020-2021, the largest portion of tied grant planning had no recorded sanctioning authority (35.7%, Rs 1.11 crore), followed by the Sarpanch (32.1%, Rs 1.00 crore). Similarly, for "Theme 5 - Clean and Green Village," unrecorded sanctions account for 45.6% (Rs 4.02 crore), while the Sarpanch accounts for 28.9% (Rs 2.55 crore). At the local level, the Gram Panchayat accounts for 63.4% (Rs 95.21 lakh) of the Rs 1.50 crore planned tied grants in Sharagada.

In terms of work characteristics, tied grant planning totals Rs 11.58 crore for new/fresh work and Rs 5.49 crore for maintenance. Planning for "Activity Approved" status totals Rs 4.36 crore, and Rs 10.98 crore is planned for "WORK ONGOING". Across all Gram Panchayats, output type Code 101 accounts for the majority of tied grant planned. Both Code 101 and Code 105 lead in tied grant planning in 18 out of 20 Gram Panchayats, with the exceptions of Dadhapatna and Dutimendi. Additionally, tied grants planned for "who the work is for st" total Rs 26.16 lakh, with Kalyansinghpur accounting for 95.8% (Rs 25.07 lakh) of that amount.

Regarding execution, spending measured against plan under the Gram Panchayat sanctioning authority is Rs 52.53 lakh below plan across three grant values. Tied grants represent 55.4% (Rs 29.10 lakh) of this shortfall.

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 308 words, 13 sentences, 23.7 words per sentence, 36 figures, 44% of the handed figures, 1 tries

Analysis of untied grant records as of 2026-09-11 reveals the following patterns:

**Administrative Record Gaps**
There are significant gaps in documentation regarding sanctioning authorities and schemes. For fiscal year 2023-2024, 85.5% (Rs 16.48 crore) of untied grant planned totals have no sanctioning authority on file. Similar gaps exist within LSDG Theme 6 (Self-sufficient Infrastructure in Village), where (not recorded) sanctioning authorities account for 62.6% (Rs 18.84 crore) of planned totals. At the Gram Panchayat level, 86.9% (Rs 6.73 crore) of planned totals in Biswamathpur and 80.7% (Rs 4.37 crore) in Bheden lack a recorded sanctioning authority or scheme, respectively.

**Concentration of Planning and Spending**
Planned untied grants are highly concentrated in specific areas and locations:
* **Geography:** In the Rural housing focus area, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the planned totals across 20 Gram Panchayats.
* **Themes:** Across 18 of 20 Gram Panchayats, Theme 6 (Self-sufficient Infrastructure in Village) has the highest untied grant planned. Within Theme 8 (Village with Good Governance), Untied grants account for 88.3% (Rs 1.19 crore) of general component spending.
* **Other:** For tied or untied grant "Other," totals across 8 Gram Panchayats are Rs 1.02 crore, with Mendarajpur holding the largest share at 40.5% (Rs 41.10 lakh).

**Common Planning Trends**
Several consistent patterns appear across the sample:
* **Output and Work Types:** In 19 of 20 Gram Panchayats, Code 101 accounts for the majority of untied grant planned. In 18 of 20, Code 101 and Code 105 are the leading output types. Additionally, Maintenance and New/Fresh are the leading types of work in 8 of 9 districts.
* **Beneficiaries:** ALL/ General public and General are the leading "who the work is for" values across all social composition groups.
* **Social Composition:** In 5 of 6 fiscal years, "Mixed" accounts for the majority of untied grant planned among social composition groups.

### MEA-07 - What is happening with receipts?

- used 17 of 19 findings, 309 words, 16 sentences, 19.3 words per sentence, 46 figures, 34% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Analysis of receipt records across the 20-Gram-Panchayat sample reveals the following patterns:

**Distribution of Receipts and Vouchers**
Total cashbook money received across the 20 Gram Panchayats is Rs 66.48 crore, with Andhrua receiving the most at Rs 6.79 crore (10.2%) and Bheden following at Rs 6.08 crore (9.2%). Across the sample, a total of 3,911 receipt vouchers were recorded. Bheden recorded the highest number of receipt vouchers at 498 (12.7%), and within Bargarh district, Bheden accounts for 68.7% (498 vouchers) of the 725 total receipt vouchers. At the block level, Bhubaneswar recorded the highest number of receipt vouchers at 1,013 (25.9%).

Across most fiscal years, Bhubaneswar has the highest cashbook money received among blocks, with exceptions in 2024-2025 and 2025-2026. In terms of population size, Gram Panchayats with 2,500 to 5,000 people and 5,000 to 10,000 people lead in both cashbook money received and receipt vouchers across all fiscal years.

**Temporal Patterns and Concentration**
Receipt activity shows significant concentration in the month of March across several periods:
* In fiscal year 2023-2024, March 2024 accounted for 61.3% (351 vouchers) of the 573 total receipt vouchers.
* In fiscal year 2025-2026, March 2026 accounted for 51.5% (291 vouchers) of the 565 total receipt vouchers.
* In fiscal year 2020-2021, March 2021 recorded the highest number of vouchers at 260 (31.9%).

Broadly, cashbook money received and receipt_amount_mean are increasing over several measures for most time unit values, although no clear pattern exists for the fiscal year. Additionally, a seasonal pattern (PERIOD_12) over the calendar month is observed for both cashbook money received and receipt vouchers across most population size bands.

**Annual Voucher Volumes**
Annual receipt voucher totals for the sample include:
* Fiscal year 2021-2022: 776 vouchers.
* Fiscal year 2022-2023: 626 vouchers.
* Fiscal year 2023-2024: 573 vouchers.
* Fiscal year 2024-2025: 555 vouchers.
* Fiscal year 2025-2026: 565 vouchers.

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

- used 9 of 14 findings, 169 words, 9 sentences, 18.8 words per sentence, 18 figures, 24% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Analysis of payment records across the sample reveals a recurring seasonal pattern (PERIOD_12) over calendar months. This seasonality is observed in cashbook money paid out across most population size bands (3/4), with the exception of those with 10,000 people and above. Similar seasonal patterns are present in payment vouchers and mean payment amounts, as well as cashbook money paid out, across most time unit values (2/3), excluding the fiscal year. Additionally, this seasonal pattern in cashbook money paid out and payment vouchers is seen across most social composition groups (2/3), though SC-majority groups are an exception.

Regarding general trends and volumes:
* Payment vouchers are increasing across most time unit values (2/3), except for the fiscal year.
* Total cashbook money paid out across 20 Gram Panchayats is Rs 68.58 crore. The largest shares are held by Andhrua at 10.0% (Rs 6.89 crore) and Sharagada at 9.2% (Rs 6.34 crore).
* Spending linked to planned activities totals Rs 24.00 crore.
* Total payment vouchers across the sample number 8,529.

What the officer sees instead:

```
- Across most population size bands (3/4), cashbook money paid out shows seasonal pattern (PERIOD_12) over calendar month. Exception: 10,000 people and above (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most time unit (month, quarter or fiscal year) values (2/3), payment vouchers shows seasonal pattern (PERIOD_12) over several measures. Exception: fiscal year (no clear pattern)
   (ranked 34 of 32 in the current feed)

- Across most time unit (month, quarter or fiscal year) values (2/3), cashbook money paid out shows seasonal pattern (PERIOD_12) over several measures. Exception: fiscal year (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within the whole of Monthly Money Flows by Gram Panchayat, spending linked to a planned activity totals Rs 24.00 crore across 72 calendar months. It is spread across them without one standing out: the largest is 2025-03 at 4.4% (Rs 1.05 crore), then 2026-03 at 4.2% (Rs 99.60 lakh). The remaining 70 together account for Rs 21.95 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, payment vouchers totals 8,529 vouchers across 72 calendar months. It is spread across them without one standing out: the largest is 2026-03 at 5.8% (493 vouchers), then 2025-03 at 5.1% (436 vouchers). The remaining 70 together account for 7,600 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Andhrua, payment vouchers totals 884 vouchers across 72 calendar months. It is spread across them without one standing out: the largest is 2025-07 at 15.2% (134 vouchers), then 2025-03 at 7.0% (62 vouchers). The remaining 70 together account for 688 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, cashbook money paid out totals Rs 68.58 crore across 72 calendar months. It is spread across them without one standing out: the largest is 2022-03 at 6.6% (Rs 4.49 crore), then 2026-03 at 5.9% (Rs 4.02 crore). The remaining 70 together account for Rs 60.06 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most time unit (month, quarter or fiscal year) values (2/3), payment_amount_mean shows seasonal pattern (PERIOD_12) over several measures. Exception: fiscal year (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most social composition groups (2/3), cashbook money paid out shows seasonal pattern (PERIOD_12) over calendar month. Exception: SC-majority (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across most time unit (month, quarter or fiscal year) values (2/3), payment vouchers is increasing over several measures. Exception: fiscal year (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Within block Rangeilunda, payment vouchers totals 945 vouchers across 72 calendar months. It is spread across them without one standing out: the largest is 2026-03 at 19.5% (184 vouchers), then 2025-03 at 18.6% (176 vouchers). The remaining 70 together account for 585 vouchers.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within the whole of Monthly Money Flows by Gram Panchayat, cashbook money paid out totals Rs 68.58 crore across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 10.0% (Rs 6.89 crore), then Sharagada at 9.2% (Rs 6.34 crore). The remaining 18 together account for Rs 55.35 crore. For size: Andhrua holds 10.4% of the 8,529 vouchers behind these totals, against 10.0% of cashbook money paid out -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, cashbook money paid out totals Rs 3.44 crore across 72 calendar months. It is spread across them without one standing out: the largest is 2026-03 at 18.5% (Rs 63.42 lakh), then 2025-03 at 14.8% (Rs 50.85 lakh). The remaining 70 together account for Rs 2.29 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most social composition groups (2/3), payment vouchers shows seasonal pattern (PERIOD_12) over calendar month. Exception: SC-majority (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 395 words, 16 sentences, 24.7 words per sentence, 54 figures, 68% of the handed figures, 2 tries

Analysis of administrative approvals across the 20-Gram-Panchayat sample reveals the following patterns:

**Administrative and Sanctioning Patterns**
The Sarpanch accounts for the majority of activities with administrative approval among sanctioning authority values across all fiscal years and across most LSDG theme values (6/7), with the exception of Theme 1 - Poverty Free and Enhanced Livelihoods Village. In terms of activity status, WORK ONGOING accounts for the majority of activities with administrative approval in most Gram Panchayats (17/20), though this pattern does not hold for Boipariguda, Chikilli, and Laxmipur.

**Thematic and Categorical Distribution**
Administrative approvals are heavily concentrated in specific areas:
* **LSDG Theme 8 - Village with Good Governance:** There are 67 activities with administrative approval. These are concentrated in Public Works, which accounts for 100.0% (67 activities), and GP Office Infrastructure, which accounts for 79.1% (53 activities). Regarding grants, Untied accounts for 94.0% (63 activities). In terms of "who the work is for," General accounts for 77.6% (52 activities).
* **General Trends:** Drinking water and Sanitation lead in activities with administrative approval among focus area values across all fiscal years. Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of activities with administrative approval among output type values. This is mirrored at the district level, where Code 101 and Code 105 lead in most districts (7/9), except for Sundargarh and Malkangiri, where Code 101 and Code 104 lead.

**Temporal and Geographic Distribution**
* **Fiscal Trends:** For most fiscal years (5/6), the XV Finance Commission accounts for the majority of activities with administrative approval among scheme values. Additionally, for most social composition groups (2/3), average administrative approval records per Gram Panchayat-year peak at 2024-2025.
* **GP and Block Variations:** Chikilli has the lowest activities with administrative approval among Gram Panchayats across most fiscal years (5/6). Regarding Theme 8 - Village with Good Governance, approvals are spread across 16 blocks, with Laxmipur accounting for 31.3% (21 activities) and Rangeilunda for 14.9% (10 activities).
* **Other Distributions:** Across 20 Gram Panchayats, activities with administrative approval for output type Code 105 total 558 activities, with Sharagada (11.1%, 62 activities) and Boipariguda (9.9%, 55 activities) being the largest. For output type Code 110, there are only 2 activities total, split between Boipariguda (50.0%, 1 activities) and Kalimela (50.0%, 1 activities). Finally, regarding distance bands, "Near" accounts for 68.9% (1,448 approval records) of the 2,101 total approval records.

### MEA-10 - What has been found about training?

- used 16 of 17 findings, 308 words, 16 sentences, 19.2 words per sentence, 40 figures, 36% of the handed figures, 1 tries

As of 2026-09-11, the analysis of the 20-Gram-Panchayat sample reveals the following patterns regarding training:

**Training Distribution and Concentrations**
Training efforts are heavily concentrated in specific themes and regions. Theme 3 (Child Friendly Village) has the highest number of trainees across all social composition groups. In terms of cost, costless activities account for 1,03,907 trainees, with Theme 3 and Theme 6 (Self-sufficient Infrastructure in Village) as the largest contributors. For costed activities, which total 23,681 trainees, Theme 3 accounts for 57.7% (13,658 people).

Within Theme 8 (Village with Good Governance), trainees total 19,519 people. This specific theme shows high concentration in:
* **Geography:** Bargarh accounts for 73.9% (14,415 people).
* **Timing:** 58.7% (11,462 people) of trainees were recorded in 2023-2024.
* **Focus Area:** 100.0% (19,519 people) fall under Poverty alleviation programme.
* **Activity Type:** Public Works is the largest at 59.5% (11,618 people), followed by Beneficiary Oriented Programmes at 40.5% (7,901 people).

Other notable concentrations include Dadhapatna, which accounts for 99.4% (1,200 people) of trainees under Theme 4 (Water Sufficient Village), and "Health," which accounts for 51.5% (19,757 people) of trainees under Theme 6. Additionally, for works where the Gram Panchayat is the sanctioning authority, 100.0% (152 people) of trainees are linked to Technical training and vocational education.

**General Demographics and Status**
Across all social composition groups, the majority of trainees are categorized as "ALL/ General public", and "Women and child development" is the focus area with the highest trainees. In 17 out of 20 Gram Panchayats, the majority of trainees are associated with the "Activity Approved" status, with the exceptions of Barimunda, Boipariguda, and Laxmipur.

**Data Recording Gaps**
There are significant gaps in recording schemes and fund components. In Theme 8, 19,512 people (100.0%) are listed under "(not recorded)" for scheme values. Similarly, in Theme 3, 100.0% (50,577 people) of trainees have no fund component on file.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 252 words, 10 sentences, 25.2 words per sentence, 46 figures, 74% of the handed figures, 2 tries

As of 2026-09-11, the implementation of GPDP under the XV Finance Commission across a sample of 19 Gram Panchayats shows the following patterns:

**Spending and Planning**
Across most fiscal years (5/6), the XV Finance Commission has the lowest spending measured against plan among scheme values, with 2024-2025 being the exception. Across the 19 Gram Panchayats, spending measured against plan totals Rs 3.61 crore below plan. This is distributed across the sample, with Sharagada having the largest gap at 18.7% (Rs 67.77 lakh below plan) and Dutimendi at 11.0% (Rs 39.63 lakh below plan). 

The total planned cost is Rs 19.83 crore, with the largest shares in Sharagada at 10.8% (Rs 2.15 crore) and Kalimela at 7.1% (Rs 1.40 crore). The sanctioned amount totals Rs 19.80 crore, with Sharagada at 10.8% (Rs 2.15 crore) and Kalimela at 7.0% (Rs 1.39 crore). Spending for the general component totals Rs 19.51 crore, led by Sharagada at 11.0% (Rs 2.15 crore) and Kalimela at 7.1% (Rs 1.38 crore). Additionally, tied grant planned totals Rs 10.91 crore, with Sharagada at 10.3% (Rs 1.13 crore) and Biswamathpur at 7.6% (Rs 82.71 lakh).

**Activity Status**
A total of 1,502 activities were planned, the largest concentrations being in Kalimela at 8.3% (125 activities) and Laxmipur at 7.3% (109 activities). There are 9 activities under approval, with Bandhpali accounting for 33.3% (3 activities) and Haldikudar for 22.2% (2 activities).

In Govindapur, there are 69 ongoing activities across 3 scheme values, of which the XV Finance Commission accounts for 72.5% (50 activities).

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 246 words, 11 sentences, 22.4 words per sentence, 29 figures, 53% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Under the "Theme 4 - Water Sufficient Village" LSDG theme, Drinking water is the primary driver of planning and expenditure across the 20-Gram-Panchayat sample. It accounts for 86.6% (Rs 17.40 crore) of planned costs, 95.7% (Rs 7.70 crore) of sanctioned amounts, and 95.8% (Rs 7.92 crore) of general component spending. This dominance is also reflected in grant planning, with Drinking water accounting for 99.6% (Rs 8.42 crore) of tied grant planned and 77.2% (Rs 8.98 crore) of untied grant planned. In 19 out of 20 Gram Panchayats, Drinking water and Sanitation lead in tied grant planned, with Bheden being the exception.

Regarding actual expenditure, Drinking water has the highest voucher-linked spending across all social composition groups and, for 5 out of 6 fiscal years, has led in voucher-linked spending alongside Sanitation.

However, there are significant gaps between planning and execution. Within Theme 4, Drinking water accounts for 81.5% (Rs 10.69 crore) of the total spending that fell below plan and 94.1% (Rs 1.31 crore) of the spending that fell below sanction. Across all social composition groups, Drinking water and Sanitation are the lowest in spending measured against plan. 

At the local level, the spending below plan for Drinking water (Rs 10.69 crore) is distributed across the 20 Gram Panchayats. The largest gaps are in Kalimela, which is 29.3% (Rs 3.13 crore) below plan, and Boipariguda, which is 11.8% (Rs 1.26 crore) below plan. The other 18 Gram Panchayats collectively account for Rs 6.30 crore below plan.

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

- used 13 of 13 findings, 309 words, 12 sentences, 25.8 words per sentence, 32 figures, 30% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Spending across the 20-Gram-Panchayat sample is below plan in several key areas, with significant gaps appearing in approved activities, new works, and specific development themes.

**Systemic Spending Gaps**
The most substantial gaps are tied to the status and type of work. Spending for "Activity Approved" is Rs 41.61 crore below plan, a status that represents the lowest spending measured against plan for 18 out of 20 Gram Panchayats. Similarly, "New/Fresh" works are Rs 34.36 crore below plan, and "Costed" activities are Rs 51.96 crore below plan. Across these categories, Biswamathpur and Kalimela frequently appear as the largest contributors to the deficit.

**LSDG Theme Analysis**
Spending deficits vary by theme, with some concentrated in specific districts and others spread across multiple blocks:
* **Concentrated Gaps:** In "Theme 3 - Child Friendly Village," Ganjam accounts for 63.8% of the Rs 2.67 crore deficit. Similarly, in "Rural housing," Boipariguda accounts for 95.7% (Rs 2.13 crore) of the total gap.
* **Distributed Gaps:** Deficits in "Theme 6 - Self-sufficient Infrastructure in Village" (Rs 20.13 crore) and "Theme 4 - Water Sufficient Village" (Rs 13.11 crore) are spread across 16 blocks each. For Theme 6, 91.9% (Rs 18.51 crore) of the gap is associated with records where the scheme is not recorded.
* **District Trends:** Bargarh and Ganjam are the lowest in spending measured against plan across 6 of 7 LSDG themes. This is reflected in "Theme 5 - Clean and Green Village," where Ganjam (Rs 3.17 crore) and Bargarh (Rs 1.82 crore) are the largest contributors to an Rs 8.62 crore gap, and "Theme 8 - Village with Good Governance," where Bargarh (Rs 84.50 lakh) and Ganjam (Rs 49.35 lakh) lead the Rs 2.41 crore deficit.

**Activity Status**
Beyond approved activities, works marked as "WORK ONGOING" are Rs 4.24 crore below plan, with Dutimendi accounting for 13.4% (Rs 56.88 lakh) of that total.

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

- used 3 of 8 findings, 261 words, 14 sentences, 18.6 words per sentence, 24 figures, 22% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (24 of 65): A1, A3, A5, A6, C, C, C, C, C, C, C, C, C, A4, F1, F2, H1, E4, E2, E1, E3, E5, G1, G3

Chikilli Gram Panchayat has 640 planned activities, though 329 of these (51.4%) have no cost attached. Out of a planned cost of Rs 5.51 crore, the GP has spent Rs 1.39 crore, which is 25.2% of the plan and Rs 4.12 crore below the planned cost.

Planned expenditure and subsequent spending gaps are heavily concentrated in Theme 6 - Self-sufficient Infrastructure in Village, which accounts for Rs 3.27 crore (59.5%) of the planned cost and Rs 2.61 crore (63.4%) of the total spending gap. Among specific focus areas, Maintenance of community system shows the largest shortfall, at Rs 98.63 lakh below plan. Several sectors have recorded no spending, including Health, Land improvement, Women and child development, Poverty alleviation programme, Agriculture, Water Conservation, GP Office Infrastructure, Social forestry and farm forestry, and Welfare of the weaker sections.

There is a significant absence of supporting documentation and approvals. Nothing has been sanctioned on record, and no activities have administrative or technical approvals on file. However, 71 activities have an approval cost recorded despite the absence of an approval record. Additionally, no activities have photo evidence.

Regarding project execution, no works are marked as completed. While 65 works are marked ongoing, 25 works have been marked abandoned, with Rs 46.72 lakh planned for them. Further, 35 works planned in 2022-2023 or earlier remain ongoing; for these, Rs 70.25 lakh of the Rs 83.53 lakh planned cost has been spent.

Financially, the cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out. Only 50.1% of these payments are linked to a planned activity.

What the officer sees instead:

```
Chikilli Gram Panchayat
- Chikilli Gram Panchayat has 640 planned activities, the 9th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- Its planned cost is Rs 5.51 crore, the 6th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.39 crore on planned activities, the 9th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 25.2% of the planned cost, the 6th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Health: 80 activities and Rs 31.80 lakh planned, with nothing spent.
- Land improvement: 12 activities and Rs 14.54 lakh planned, with nothing spent.
- Women and child development: 65 activities and Rs 13.51 lakh planned, with nothing spent.
- Poverty allevation programme: 40 activities and Rs 12.02 lakh planned, with nothing spent.
- Agriculture: 29 activities and Rs 10.00 lakh planned, with nothing spent.
- Water Conservation: 7 activities and Rs 10.00 lakh planned, with nothing spent.
- GP Office Infrastructure: 4 activities and Rs 7.60 lakh planned, with nothing spent.
- Social forestry and farm forestry: 2 activities and Rs 3.00 lakh planned, with nothing spent.
- Welfare of the weaker sections: 15 activities and Rs 1.50 lakh planned, with nothing spent.
- Nothing has been sanctioned on record.
- None of the 640 activities has an administrative approval on file.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- No activities have a technical approval on file.
- 71 activities have an approval cost recorded with no approval record.
- No activities have photo evidence.
- No works are marked completed.
- 65 works are marked ongoing, the fewest of 20 Gram Panchayats. The middle value is 95.5.
- 25 works are marked abandoned, with Rs 46.72 lakh planned on them. 13 of them were planned in 2021-2022.
- 35 works planned in 2022-2023 or earlier are still marked ongoing. Rs 70.25 lakh of their Rs 83.53 lakh planned cost has been spent (84.1%).
- Its cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out.
- 50.1% of the payments are linked to a planned activity, the 8th highest of 20 Gram Panchayats. The middle value is 42.2%.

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

- used 14 of 20 findings, 389 words, 13 sentences, 29.9 words per sentence, 36 figures, 19% of the handed figures, 2 tries

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, the following patterns regarding planned but unspent funds have been identified:

**Significant Unspent Balances in Asset Categories and Themes**
Large gaps between planned and actual spending are evident in "Uncategorised" assets, which total Rs 18.60 crore below plan. This is spread across the sample, with Sharagada (Rs 3.49 crore below plan) and Boipariguda (Rs 3.13 crore below plan) as the largest contributors. Additionally, "office internet and computer Not ready" shows a total of Rs 27.80 crore below plan, with Kalimela (Rs 5.90 crore below plan) and Bheden (Rs 5.60 crore below plan) recording the highest amounts. 

Within LSDG themes, "Theme 4 - Water Sufficient Village" has the highest underspend at Rs 13.11 crore below plan, led by Kalimela at Rs 3.34 crore below plan. "Theme 3 - Child Friendly Village" totals Rs 2.67 crore below plan, with a concentration in Ganjam district (Rs 1.71 crore below plan) and Rangeilunda block (Rs 1.34 crore below plan).

**Concentrated Underspending in Specific Locations and Focus Areas**
Certain Gram Panchayats show high concentrations of unspent funds in specific areas:
* **Boipariguda:** This GP accounts for 95.7% (Rs 2.13 crore) of the total underspend in the "Rural housing" focus area. Overall, Boipariguda is Rs 4.75 crore below plan, with "Rural housing" (Rs 2.13 crore below plan) and "Drinking water" (Rs 1.26 crore below plan) being the largest components.
* **Biswamathpur:** This GP accounts for 53.6% (Rs 1.55 crore) of the total underspend for "Recreational Facilities" and represents the largest underspend in "Theme 3 - Child Friendly Village" at Rs 1.04 crore below plan.
* **Kalimela:** This GP is a significant contributor to underspending in "Water Sources & Structures" (Rs 1.52 crore below plan) and "Theme 4 - Water Sufficient Village" (Rs 3.34 crore below plan).

**Infrastructure and Work Status Patterns**
"Buildings" as an asset category totals Rs 6.06 crore below plan. This is a primary driver of underspending in "Theme 8 - Village with Good Governance," where "Buildings" account for 68.6% (Rs 1.66 crore) of that theme's total underspend. 

Regarding work status, "WORK ABANDONED" activities total Rs 5.64 crore below plan, with the largest amounts found in Sharagada (Rs 1.19 crore below plan) and Bheden (Rs 87.81 lakh below plan). Other focus area gaps include "Roads," which totals Rs 4.74 crore below plan.

### T04 - How is Barpali block doing?

- used 2 of 8 findings, 344 words, 19 sentences, 18.1 words per sentence, 49 figures, 29% of the handed figures, 2 tries
- place facts used (26 of 62): A1, A2, A3, A4, A5, A6, A7, CT, CT, C, C, C, C, E1, E2, E3, E5, F1, F2, D, E4, G1, G3, D, DS, DS

Barpali block has 1,447 planned activities, the highest of 16 blocks. However, 1,067 of these (73.7%) have no cost attached. The total planned cost is Rs 5.49 crore, with Rs 2.96 crore sanctioned for activities with an approval on file.

**Spending and Planning Performance**
The block spent Rs 2.64 crore on planned activities, which is 48.1% of the planned cost. Total spending is Rs 2.85 crore below plan. This gap is concentrated in Bandhpali Gram Panchayat, which accounts for 68.2% of the underspend at Rs 1.94 crore below plan. Across fiscal years, the largest underspend occurred in 2025-2026 at 28.2% (Rs 80.35 lakh below plan).

Spending is distributed across sectors, with the highest expenditures in Theme 6 - Self-sufficient Infrastructure in Village (Rs 96.22 lakh spent ) and Theme 4 - Water Sufficient Village (Rs 79.41 lakh spent ). Several sectors have seen no spending despite planned costs, including land improvement (Rs 9.23 lakh planned ), animal husbandry (Rs 6.00 lakh planned ), social forestry and farm forestry (Rs 3.34 lakh planned ), and welfare of the weaker sections (Rs 1.73 lakh planned ).

**Execution and Documentation**
While 171 works are marked ongoing, no works are marked completed. Additionally, 40 works are marked abandoned, with Rs 79.58 lakh planned on them; 19 of these were planned in 2022-2023. There are 76 works planned in 2022-2023 or earlier that remain marked ongoing, with Rs 1.30 crore of their Rs 1.41 crore planned cost spent (92.0%).

Regarding documentation, 180 activities (12.4%) have an administrative approval on file, and 176 have a technical approval on file. Approvals were granted by the BDO (111), Sarpanch (50), and Engineer (19). 147 activities have photo evidence.

**Financials and Grants**
The cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out. 80.4% of payments are linked to a planned activity. Of the planned cost, Rs 1.73 crore is tied grant (31.6%) and Rs 3.75 crore is untied grant (68.4%). Sanctions include Rs 2.09 crore from the XV Finance Commission and Rs 87.55 lakh from the 5th State Finance Commission.

### T05 - Which places are behaving differently from the rest?

- used 19 of 20 findings, 376 words, 14 sentences, 26.9 words per sentence, 24 figures, 32% of the handed figures, 1 tries

As of 2026-09-11, the analysis of 20 sample Gram Panchayats identifies the following patterns regarding spending measured against plan and sanction.

**Concentrated Spending Gaps**
Significant spending gaps relative to plan are concentrated in a few specific locations across different categories:
* **Boipariguda:** Accounts for 95.7% (Rs 2.13 crore) of the total gap in Rural housing and 81.8% (Rs 2.23 crore) of the gap for output type Code 103.
* **Kalimela:** Accounts for 86.7% (Rs 5.90 crore) of the gap within ST-majority social compositions.
* **Biswamathpur:** Accounts for 51.1% (Rs 7.23 crore) of the gap among Gram Panchayats with far distance to a bus stop.
* **Dutimendi:** Accounts for 53.5% (Rs 2.90 crore) of the gap within SC-majority social compositions.

**Atypical Distribution Patterns**
While most Gram Panchayats show a consistent spread of spending, a few exhibit atypical distributions:
* **Chikilli:** This is the only Gram Panchayat where spending measured against sanction is not spread evenly across fund components, focus areas, output types, fiscal years, and type of work. It also shows an uneven spread of spending measured against plan across fund components.
* **Boipariguda:** Displays an uneven spread of spending measured against plan across activity status values and spending measured against sanction across activity status values.
* **Laxmipur:** Shows an uneven spread of spending measured against plan across activity status and type of work, as well as spending measured against sanction across type of work and activity status.

**Deviations in Low-Spending Categories**
Certain locations deviate from the common trend where specific codes or statuses record the lowest spending measured against plan or sanction:
* **Output Types:** While Code 101 generally has the lowest spending measured against plan, Boipariguda records Code 103 as the lowest. Additionally, while Code 101 and Code 105 are typically lowest, exceptions include Boipariguda and Karuabahal (Code 101 and 103) and Haldikudar (Code 101 and 104). Regarding spending against sanction, Kalimela and Kalyansinghpur deviate by having Code 101 and 104 as the lowest.
* **Activity Status:** In most cases, "Activity Approved" is the lowest for spending measured against plan, but this pattern is not seen in Boipariguda or Laxmipur.
* **Type of Work:** Most Gram Panchayats record "Maintenance" and "New/Fresh" as lowest for spending measured against plan, with exceptions in Haldikudar, Itipur, and Karuabahal.

### T06 - Which blocks account for the shortfall?

- used 1 of 1 findings, 71 words, 4 sentences, 17.8 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Across 16 blocks, spending measured against plan totals is Rs 51.96 crore below plan. This shortfall is distributed across the blocks, with Rangeilunda showing the largest gap at 17.5% (Rs 9.11 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 14 blocks together account for Rs 36.96 crore below plan. In terms of scale, Rangeilunda accounts for 9.2% of the 12,704 activities associated with these totals.

### T07 - Where does the gap sit?

- used 15 of 15 findings, 289 words, 15 sentences, 19.3 words per sentence, 41 figures, 27% of the handed figures, 1 tries

Analysis of the 20-Gram-Panchayat sample as of 2026-09-11 reveals the following patterns regarding spending gaps relative to plans:

**Broad Spending Gaps and Distribution**
Total spending measured against plan for costed activities is Rs 51.96 crore below plan across the 20 Gram Panchayats. This gap is heavily concentrated in the "Near" distance band, which accounts for 72.8% (Rs 37.82 crore) of the total shortfall. 

Across the sample, several categories show wide distribution of spending gaps:
* **New/Fresh works:** Rs 34.36 crore below plan.
* **Output type Code 101:** Rs 30.97 crore below plan.
* **Population size band 5,000 to 10,000:** Rs 26.26 crore below plan.
* **Theme 6 (Self-sufficient Infrastructure):** Rs 20.13 crore below plan.
* **Uncategorised assets:** Rs 18.60 crore below plan.
* **Output type Code 105:** Rs 15.11 crore below plan.
* **Theme 4 (Water Sufficient Village):** Rs 13.11 crore below plan.

**Concentrated Shortfalls and Record Issues**
Certain gaps are highly concentrated in specific locations or categories:
* **Rural Housing:** Out of a total gap of Rs 2.23 crore, Boipariguda accounts for 95.7% (Rs 2.13 crore). In Boipariguda specifically, Rural Housing represents 44.9% (Rs 2.13 crore) of its overall spending gap across 22 focus areas.
* **Governance and Infrastructure Documentation:** Within Theme 8 (Good Governance), the gap is Rs 2.41 crore, with "Buildings" accounting for 68.6% (Rs 1.66 crore). In both Theme 6 and Theme 8, the vast majority of the spending gap is associated with records where no scheme is on file: Rs 18.51 crore (91.9%) for Theme 6 and Rs 2.20 crore (91.3%) for Theme 8.

**District-Level Observations**
Across most LSDG themes (6/7), Bargarh and Ganjam have the lowest spending measured against plan. However, for Theme 4 (Water Sufficient Village), Ganjam and Malkangiri are the lowest.

### T08 - Break down spending by block

- used 3 of 3 findings, 148 words, 7 sentences, 21.1 words per sentence, 28 figures, 100% of the handed figures, 2 tries

Across the sample of 16 blocks, total spending is Rs 25.35 crore. The highest spending is recorded in Bhubaneswar at Rs 3.33 crore (13.1%), followed by Rangeilunda at Rs 2.73 crore (10.8%). The remaining 14 blocks account for Rs 19.29 crore.

At the district level, spending is distributed as follows:

* **Ganjam District:** Total spending is Rs 6.00 crore across 3 blocks, with Rangeilunda accounting for Rs 2.73 crore (45.5%), Sheragada for Rs 1.88 crore (31.3%), and Khallikote for Rs 1.39 crore.
* **Bargarh District:** Total spending is Rs 5.44 crore across 3 blocks, with Barpali accounting for Rs 2.64 crore (48.4%), Bheden for Rs 1.62 crore (29.7%), and Attabira for Rs 1.19 crore.

Expenditure totals generally increase in proportion to the volume of work held,,. For example, Bhubaneswar accounts for 10.4% of 12,704 activities, Rangeilunda holds 42.7% of 2,723 activities, and Barpali holds 47.3% of 3,062 activities.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 51 words, 4 sentences, 12.8 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Total spending across 9 districts amounts to Rs 25.35 crore. Ganjam recorded the largest share at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore). The remaining 7 districts collectively account for Rs 13.90 crore. In terms of activity volume, Ganjam holds 21.4% of the 12,704 total activities.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 293 words, 15 sentences, 19.5 words per sentence, 28 figures, 35% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Analysis of the 20-Gram-Panchayat sample indicates that spending shortfalls are distributed across various themes, timeframes, and administrative levels.

**Theme and Sectoral Shortfalls**
Significant shortfalls are noted in two LSDG themes. In Theme 6 - Self-sufficient Infrastructure in Village, spending is Rs 20.13 crore below plan. This shortfall is spread across 20 Gram Panchayats, with Sharagada (Rs 3.36 crore below plan) and Biswamathpur (Rs 2.66 crore below plan) as the largest contributors. Additionally, for Theme 4 - Water Sufficient Village, spending is Rs 13.11 crore below plan, primarily driven by Kalimela at Rs 3.34 crore below plan and Boipariguda at Rs 1.32 crore below plan. In the focus area of Rural housing, the shortfall is highly concentrated, with Boipariguda accounting for 95.7% (Rs 2.13 crore) of the total Rs 2.23 crore below plan.

**Temporal and Record-Based Patterns**
Shortfalls appear across different fiscal years. In 2020-2021, spending was Rs 7.81 crore below plan, with Sharagada contributing Rs 2.54 crore of that amount. In 2025-2026, spending was Rs 11.14 crore below plan, with Bheden contributing Rs 3.22 crore. Across "Costed" records, the total shortfall is Rs 51.96 crore below plan, with the largest amounts coming from Biswamathpur (Rs 7.23 crore) and Kalimela (Rs 5.90 crore).

**Administrative and Geographic Observations**
There is a notable issue with missing data regarding sanctioning authorities. Within Theme 6, 4,036 rows have no sanctioning authority on file; these "not recorded" entries account for Rs 18.51 crore of the below-plan spending. Geographically, Bargarh and Ganjam are the lowest in spending measured against plan across 6/7 LSDG theme values. For Theme 4, Ganjam and Malkangiri are the lowest. While spending measured against plan is spread evenly across Gram Panchayats when looking at all LSDG themes, specific gaps remain concentrated in the areas noted above.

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

- used 1 of 1 findings, 56 words, 3 sentences, 18.7 words per sentence, 10 figures, 88% of the handed figures, 1 tries

As of 2026-09-11, the total tied grant planned across the 20-Gram-Panchayat sample is Rs 10.91 crore, spanning 6 fiscal years. This funding is spread evenly across the period, with the 2021-2022 fiscal year recording the largest share at 19.3% (Rs 2.11 crore). This specific period accounts for 11.5% of the 960 activities associated with these totals.

### T13 - Tell me about untied grants.

- used 16 of 17 findings, 445 words, 16 sentences, 27.8 words per sentence, 61 figures, 53% of the handed figures, 1 tries

As of 2026-09-11, the analysis of untied grant planned totals across the 20-Gram-Panchayat sample reveals the following patterns:

**Data Completeness and Sanctioning Authority**
There is a significant volume of planned untied grants missing sanctioning authority records. This is particularly evident in "Theme 6 - Self-sufficient Infrastructure in Village," where (not recorded) accounts for 62.6% (Rs 18.84 crore) of the Rs 30.07 crore total. In the 2023-2024 fiscal year, (not recorded) accounts for 85.5% (Rs 16.48 crore) of the Rs 19.27 crore total, and in 2025-2026, it accounts for 79.6% (Rs 8.34 crore) of the Rs 10.48 crore total. For the 2022-2023 fiscal year, the distribution is more spread, with (not recorded) at 41.2% (Rs 1.89 crore) and Sarpanch at 31.3% (Rs 1.43 crore) of the Rs 4.59 crore total. At the local level, (not recorded) accounts for 86.9% (Rs 6.73 crore) of the Rs 7.75 crore planned in Gram Panchayat Biswamathpur. Overall, the Sarpanch has the highest untied grant planned among sanctioning authority values across all fiscal years.

**Planning Distribution and Concentrations**
Planned spending varies significantly by category and location:
* **Concentrated Spending:** Boipariguda shows high concentration in specific areas, accounting for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore planned for Rural housing and 81.5% (Rs 2.22 crore) of the Rs 2.73 crore planned under output type Code 103.
* **Distributed Spending:** Planning is more evenly spread across several Panchayats in other categories. For "Uncategorised" assets, the Rs 17.92 crore total is distributed, with Sharagada (17.8% / Rs 3.19 crore) and Boipariguda (17.2% / Rs 3.09 crore) being the largest. Similarly, the "Basic Grant (untied)" total of Rs 8.91 crore is spread across 19 Panchayats, led by Sharagada at 11.4% (Rs 1.02 crore), and the "Untied" grant total of Rs 16.95 crore is led by Sharagada at 8.5% (Rs 1.44 crore). In the 2023-2024 fiscal year, the Rs 19.27 crore total is distributed across 20 Panchayats, with Biswamathpur (26.2% / Rs 5.05 crore) and Boipariguda (19.9% / Rs 3.84 crore) as the largest.

**Thematic and Categorical Trends**
* **LSDG Themes:** Theme 6 - Self-sufficient Infrastructure in Village has the highest untied grant planned in 18 out of 20 Panchayats. Exceptions include Boipariguda, where an Unmapped LSDG theme is highest, and Kalimela, where Theme 4 - Water Sufficient Village is highest.
* **Output Types:** In 19 out of 20 Panchayats, Code 101 accounts for the majority of planned untied grants, with Boipariguda being the exception. Furthermore, Code 101 and Code 105 are the leading output types in 19 out of 20 Panchayats, except for Haldikudar.
* **Beneficiaries:** Across all social composition groups, the majority of untied grant planned is for the ALL/ General public.

### T14 - Anything I should be looking at in Ganjam?

- used 5 of 8 findings, 249 words, 13 sentences, 19.2 words per sentence, 34 figures, 43% of the handed figures, 2 tries
- place facts used (13 of 70): A1, A2, A3, A7, A4, G3, E2, E1, E3, H1, H2, A5, A6

Ganjam district has 2,723 planned activities, which is the 2nd most of 9 districts. However, 1,768 of these have no cost attached, a pattern spread across the sample with Sharagada accounting for 722 activities and Mendarajpur for 421 activities.

There is a significant gap between planning and execution. Ganjam's planned cost is Rs 23.85 crore, but spending is Rs 17.85 crore below plan. This shortfall is most pronounced in Theme 6 - Self-sufficient Infrastructure in Village, which accounts for 50.9% (Rs 9.08 crore) of the deficit. In terms of fiscal years, the largest gaps are in 2023-2024 at 36.1% (Rs 6.44 crore below plan) and 2020-2021 at 25.3% (Rs 4.52 crore below plan).

Financial and administrative records show several inconsistencies:
* **Spending and Sanctions:** While Rs 6.30 crore has been sanctioned, spending is Rs 1.68 crore below sanction, with Sharagada accounting for 51.0% (Rs 85.77 lakh) of this gap. Additionally, only 35.4% of payments are linked to a planned activity.
* **Work Status:** No works are marked completed. Instead, 399 works are marked ongoing, and 66 works are marked abandoned. Planned money on these abandoned works totals Rs 1.91 crore, with Sharagada accounting for 62.1% (Rs 1.19 crore).
* **Documentation:** There are 76 activities with an approval cost recorded but no approval record, and 177 activities have no LSDG theme mapped.

District spending of Rs 6.00 crore is the highest of 9 districts, yet it represents 25.2% of the planned cost, which is the 3rd lowest of 9 districts.

### T15 - What is the position on abandoned works?

- used 18 of 20 findings, 346 words, 16 sentences, 21.6 words per sentence, 43 figures, 30% of the handed figures, 1 tries

Planned money for works with the status "WORK ABANDONED" totals Rs 5.85 crore across 18 Gram Panchayats, with Sharagada (Rs 1.19 crore) and Bheden (Rs 87.81 lakh) recording the highest amounts.

**Gram Panchayat and District Patterns**
Certain Gram Panchayats show high concentrations of abandoned work funds across multiple categories. Sharagada is prominent in maintenance-related abandonment, accounting for Rs 1.10 crore in general maintenance and Rs 56.07 lakh (63.9%) in the maintenance of community systems. Additionally, Sharagada accounts for Rs 67.09 lakh (83.4%) of abandoned works sanctioned by the Sarpanch. Bheden has significant totals in "New/Fresh" works at Rs 72.52 lakh and road works at Rs 15.82 lakh.

At the district level, Bargarh has the highest planned money on abandoned works across all LSDG themes. This includes Rs 23.11 lakh (55.0%) of abandoned works under Theme 8 (Village with Good Governance) and Rs 6.75 lakh (59.2%) under Theme 3 (Child Friendly Village).

**Work Types and Themes**
Abandoned works are most prevalent in "New/Fresh" projects, which had the highest number of abandoned activities in 5 out of 6 fiscal years, with total planned money of Rs 3.07 crore across 20 Gram Panchayats. Maintenance works also show significant totals at Rs 2.56 crore.

Among LSDG themes, the highest totals for planned money on abandoned works are found in Theme 6 - Self-sufficient Infrastructure in Village (Rs 2.30 crore) and Theme 5 - Clean and Green Village (Rs 1.87 crore). In terms of focus areas, Sanitation has the highest number of abandoned activities across 7 of 9 districts.

**Systemic Observations**
A strong pattern exists regarding output types: Code 101 accounts for the majority of planned money on abandoned works in 17 of 20 Gram Panchayats. It also represents the majority of abandoned activities across 8 of 9 districts and 5 of 6 fiscal years.

Regarding Theme 8 (Village with Good Governance), planned money on abandoned works totals Rs 42.00 lakh. Of this, 63.6% (Rs 26.72 lakh) is concentrated in the 2021-2022 fiscal year. Notably, 69.3% (Rs 29.11 lakh) of the abandoned works in Theme 8 have no recorded sanctioning authority.

### TWO-01 - Compare Kalimela and Bheden

- used 6 of 8 findings, 127 words, 8 sentences, 15.9 words per sentence, 18 figures, 23% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A5, A6, A7, A5, A6, A7, A4, A4

Kalimela block has 852 planned activities, and a reported population of 10,681. Bheden block has 838 planned activities, and a reported population of 9,005.

The planned costs for the two blocks are similar, with Kalimela at Rs 7.65 crore, and Bheden at Rs 7.22 crore,. However, a higher proportion of activities in Bheden have no cost attached—466 activities (55.6%) compared to 392 activities (46.0%) in Kalimela.

Both blocks show low spending relative to their planned costs. Kalimela spent Rs 1.76 crore,, representing 23.0% of its planned cost and leaving it Rs 5.90 crore below plan,. Bheden spent Rs 1.62 crore,, which is 22.4% of its planned cost and Rs 5.60 crore below plan,. Sanctioned amounts were Rs 2.08 crore for Kalimela, and Rs 1.76 crore for Bheden,.

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 298 words, 12 sentences, 24.8 words per sentence, 30 figures, 70% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A4, A5, A5, A6, A6, A7, A7

Regarding the comparison between Chikilli and Hirlipali Gram Panchayats:

**Planning and Budgeting**
Hirlipali has a higher volume of planned activities (777 ) compared to Chikilli (640 ), though Hirlipali has a significantly higher proportion of activities with no cost attached (72.5% ) than Chikilli (51.4% ). In terms of budget, Chikilli's planned cost is higher at Rs 5.51 crore, compared to Rs 2.46 crore for Hirlipali.

**Sanctions and Approvals**
There is a notable disparity in sanctions and approvals for Chikilli. While Hirlipali has Rs 1.25 crore sanctioned for activities with an approval on file, Chikilli has nothing sanctioned on record. Furthermore, across all fiscal years, Chikilli has the lowest sanctioned amount and the lowest proposed cost at sanction among the 20 Gram Panchayats. For most fiscal years (5/6), Chikilli also has the lowest number of activities with administrative approval and technical approval, with 2023-2024 being the exception.

**Spending Patterns**
Chikilli spent Rs 1.39 crore on planned activities, while Hirlipali spent Rs 1.19 crore. However, Hirlipali has utilized a larger portion of its plan, with spending at 48.3% of the planned cost, compared to Chikilli's 25.2%. Consequently, Chikilli is Rs 4.12 crore below plan, whereas Hirlipali is Rs 1.27 crore below plan.

Additionally, Chikilli is an outlier in how its spending is distributed; unlike 19 of the 20 Gram Panchayats, Chikilli's spending measured against plan and sanction is not spread evenly across fund component values.

**Thematic Distribution**
In Chikilli, general component spending totals Rs 1.63 crore, with the largest share being Theme 6 - Self-sufficient Infrastructure in Village at 46.9% (Rs 76.32 lakh). In Hirlipali, general component spending totals Rs 1.30 crore, split primarily between Theme 6 - Self-sufficient Infrastructure in Village at 33.7% (Rs 43.89 lakh) and Theme 4 - Water Sufficient Village at 32.0% (Rs 41.67 lakh).

### TWO-03 - Compare Khordha and Cuttack districts

- used 6 of 8 findings, 243 words, 13 sentences, 18.7 words per sentence, 28 figures, 38% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A5, A6, A7, A1, A3, A5, A6, A7, A4, A4, A2, A2

Khordha and Cuttack districts show different levels of budget execution against their plans. Khordha planned 1,316 activities with a planned cost of Rs 5.95 crore, spending Rs 3.33 crore —which is 55.9% of the planned cost. This leaves Khordha Rs 2.63 crore below plan. Cuttack planned 1,104 activities with a planned cost of Rs 5.35 crore, spending Rs 2.17 crore —which is 40.5% of the planned cost. This leaves Cuttack Rs 3.18 crore below plan.

In Khordha, Rs 4.06 crore was sanctioned for activities with an approval on file, and spending linked to a planned activity totaled Rs 3.26 crore. Total spending is distributed across three Gram Panchayats: Andhrua (Rs 1.49 crore), Barimunda (Rs 1.08 crore), and Itipur (Rs 76.58 lakh). The amount below plan is also spread across these three, with Andhrua at Rs 1.02 crore, Itipur at Rs 90.99 lakh, and Barimunda at Rs 69.45 lakh.

In Cuttack, Rs 2.33 crore was sanctioned for activities with an approval on file, and spending linked to a planned activity totaled Rs 2.07 crore. Spending is split between two Gram Panchayats: Dadhapatna (Rs 1.24 crore) and Govindapur (Rs 92.85 lakh). The shortfall below plan is divided between Govindapur (Rs 2.07 crore) and Dadhapatna (Rs 1.10 crore).

Both districts exhibit a similar pattern in activity planning, where a significant portion of activities are recorded without costs. In Khordha, 546 activities (41.5%) have no cost attached, and in Cuttack, 465 activities (42.1%) have no cost attached.

### VAG-02 - What should I raise at the next review meeting?

- used 16 of 16 findings, 395 words, 16 sentences, 24.7 words per sentence, 54 figures, 44% of the handed figures, 2 tries

Based on the analysis of 20 Gram Panchayats as of 2026-09-11, the following patterns regarding spending measured against plan have been identified for the next review meeting:

**Significant Spending Shortfalls by Theme and Location**
Theme 6 (Self-sufficient Infrastructure in Village) shows a total spending shortfall of Rs 20.13 crore,,. This is spread across 16 blocks, with Sheragada at 16.7% (Rs 3.36 crore below plan) and Rangeilunda at 15.4% (Rs 3.11 crore below plan). Within this theme, the focus area "Maintenance of community system" accounts for 35.4% (Rs 7.12 crore below plan). Specifically, in Gram Panchayat Sharagada, "Maintenance of community system" accounts for 59.3% (Rs 2.74 crore below plan) of the total shortfall of Rs 4.63 crore.

Other notable shortfalls include:
* **Theme 4 (Water Sufficient Village):** Rs 13.11 crore below plan across 20 Gram Panchayats, with Kalimela the largest at 25.5% (Rs 3.34 crore below plan).
* **Theme 5 (Clean and Green Village):** Rs 8.62 crore below plan across 16 blocks, with Rangeilunda at 27.4% (Rs 2.36 crore below plan).
* **Theme 3 (Child Friendly Village):** Rs 2.67 crore below plan across 16 blocks. This is concentrated in Ganjam district, which accounts for 63.8% (Rs 1.71 crore below plan), and specifically in Rangeilunda block, which accounts for 50.3% (Rs 1.34 crore below plan).
* **Rural Housing:** Rs 2.23 crore below plan across 20 Gram Panchayats, with Boipariguda accounting for 95.7% (Rs 2.13 crore below plan).

**Governance and Recording Gaps**
Theme 8 (Village with Good Governance) is Rs 2.41 crore below plan,,,. This shortfall is highly concentrated in "Public Works," which accounts for 87.1% (Rs 2.10 crore below plan) and "Buildings," which accounts for 68.6% (Rs 1.66 crore below plan). Notably, 91.3% (Rs 2.20 crore below plan) of the shortfall in Theme 8 is linked to records where the sanctioning authority is "(not recorded)".

Similar recording gaps appear in Theme 6, where 91.9% (Rs 18.51 crore below plan) of the shortfall is associated with rows where the scheme is "(not recorded)".

**General District and Planning Trends**
Bargarh and Ganjam are the lowest in spending measured against plan across 6/7 LSDG theme values, though for Theme 4, Ganjam and Malkangiri are the lowest. Across 18/20 Gram Panchayats, Theme 6 has the highest planned untied grant. Finally, across all social composition groups, Drinking water and Sanitation are the lowest in spending measured against plan among focus area values.

### VAG-03 - Where is the biggest problem?

- used 10 of 10 findings, 324 words, 12 sentences, 27.0 words per sentence, 46 figures, 46% of the handed figures, 2 tries

Based on the analysis of the 20-Gram-Panchayat sample as of 2026-09-11, the most significant spending gaps relative to plan are as follows:

**High-Value Spending Gaps**
The largest overall shortfall is found where office internet and computer are Not ready, with spending measured against plan totaling Rs 27.80 crore below plan across 10 Gram Panchayats. Within this group, Kalimela accounts for 21.2% (Rs 5.90 crore below plan). 

Significant gaps also exist within LSDG themes:
* **Theme 6 (Self-sufficient Infrastructure in Village):** Spending is Rs 20.13 crore below plan across 20 Gram Panchayats, and across 16 blocks. In both views, Sheragada/Sharagada accounts for 16.7% (Rs 3.36 crore below plan),.
* **Theme 4 (Water Sufficient Village):** Spending is Rs 13.11 crore below plan across 20 Gram Panchayats, with Kalimela accounting for 25.5% (Rs 3.34 crore below plan).
* **Theme 5 (Clean and Green Village):** Spending is Rs 8.62 crore below plan across 16 blocks, with Rangeilunda accounting for 27.4% (Rs 2.36 crore below plan).

**Concentrated Localized Shortfalls**
Certain gaps are heavily concentrated in single locations:
* **Rural Housing:** Spending is Rs 2.23 crore below plan across 20 Gram Panchayats, with Boipariguda accounting for 95.7% of this (Rs 2.13 crore below plan).
* **Bus Stop Distance (Far):** Spending is Rs 14.14 crore below plan across 6 Gram Panchayats, with Biswamathpur accounting for 51.1% (Rs 7.23 crore below plan).
* **Theme 3 (Child Friendly Village):** Spending is Rs 2.67 crore below plan across 16 blocks, with Rangeilunda accounting for 50.3% (Rs 1.34 crore below plan).

**Other Observations**
* **Abandoned Works:** Under Theme 8 (Village with Good Governance), planned money on abandoned works totals Rs 42.00 lakh across 20 Gram Panchayats, with the largest amounts in Kalyansinghpur at 28.3% (Rs 11.89 lakh) and Bheden at 28.2% (Rs 11.83 lakh).
* **District Patterns:** Bargarh and Ganjam are the lowest in spending measured against plan across 6/7 LSDG theme values. For Theme 4 (Water Sufficient Village), Ganjam and Malkangiri are the lowest.

### VAG-04 - Is money moving steadily or in year-end bursts?

- used 10 of 10 findings, 241 words, 8 sentences, 30.1 words per sentence, 51 figures, 67% of the handed figures, 2 tries

Based on the analysis of the 20-Gram-Panchayat sample as of 2026-09-11, the patterns of spending and cashbook payments are as follows:

**Overall Spending Trends**
Across the sample, total spending linked to planned activities is Rs 24.00 crore,. On a monthly basis, this spending is spread across 72 calendar months without one standing out, although the largest months are 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh). Quarterly, the largest expenditures occurred in 2026-Q1 at 8.3% (Rs 1.99 crore) and 2025-Q1 at 8.0% (Rs 1.92 crore).

**Fiscal Year and Local Variations**
Certain periods and locations show more concentrated spending:
* **FY 2020-2021:** Out of a total of Rs 42.43 lakh, spending was concentrated in 2021-02 at 50.9% (Rs 21.59 lakh) and 2021-03 at 33.2% (Rs 14.08 lakh).
* **FY 2023-2024:** Out of a total of Rs 3.66 crore, the largest spending occurred in 2024-02 at 15.3% (Rs 55.84 lakh) and 2024-03 at 10.6% (Rs 38.88 lakh).
* **GP Andhrua:** Spending linked to planned activities totaled Rs 1.49 crore, with 2026-Q1 accounting for 18.8% (Rs 27.88 lakh) and 2025-Q1 accounting for 17.6% (Rs 26.11 lakh).

**Payment and Recording Patterns**
Cashbook money paid out shows a seasonal pattern (PERIOD_12) over calendar months across most population size bands, and this seasonal pattern is evident across most time unit values except for the fiscal year. Additionally, several measures show outliers in 2025-03 and 2026-03, as well as in 2026-Q1 and 2021-Q1.

### VAG-06 - Anything worth my attention this quarter?

- used 10 of 11 findings, 343 words, 14 sentences, 24.5 words per sentence, 46 figures, 52% of the handed figures, 2 tries

Based on the analysis of the 20-Gram-Panchayat sample as of 2026-09-11, the following patterns regarding spending against plan totals are noted:

**Concentrated Underspending and Record Gaps**
Certain themes and locations show highly concentrated gaps between planned and actual spending. In "Theme 8 - Village with Good Governance," spending is Rs 2.41 crore, below plan. This is heavily concentrated in "Buildings," which accounts for 68.6% (Rs 1.66 crore) of that gap. Notably, 91.3% (Rs 2.20 crore) of the underspending in this theme is linked to records where the sanctioning authority is (not recorded).

District and Panchayat-level concentrations are also evident. In "Theme 3 - Child Friendly Village," spending is Rs 2.67 crore below plan across 9 districts, with Ganjam accounting for 63.8% (Rs 1.71 crore) of this total. In the "Rural housing" focus area, spending is Rs 2.23 crore below plan across 20 Gram Panchayats, with Boipariguda accounting for 95.7% (Rs 2.13 crore) of that amount. Overall, spending in Gram Panchayat Boipariguda is Rs 4.75 crore below plan across 22 focus area values, with "Rural housing" (Rs 2.13 crore) and "Drinking water" (Rs 1.26 crore) as the largest contributors.

**Broad Underspending across Themes**
Several other themes show underspending spread across multiple units. In "Theme 6 - Self-sufficient Infrastructure in Village," spending is Rs 20.13 crore below plan across 16 blocks, with the largest gaps in Sheragada at 16.7% (Rs 3.36 crore) and Rangeilunda at 15.4% (Rs 3.11 crore). In "Theme 5 - Clean and Green Village," spending is Rs 8.62 crore below plan across 20 Gram Panchayats, with Biswamathpur (Rs 2.15 crore) and Bheden (Rs 93.73 lakh) being the highest.

**District and Temporal Trends**
Bargarh and Ganjam are the lowest in spending measured against plan among districts across 6/7 LSDG theme values. Regarding timing, spending linked to a planned activity is increasing over calendar quarters across 6/9 districts, though Bargarh, Koraput, and Cuttack are exceptions. Total spending linked to a planned activity across 24 calendar quarters is Rs 24.00 crore, with 2026-Q1 (Rs 1.99 crore) and 2025-Q1 (Rs 1.92 crore) as the largest quarters.
