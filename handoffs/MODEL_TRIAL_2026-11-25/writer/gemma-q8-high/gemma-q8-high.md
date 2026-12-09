# Writer test: gemma-q8-high

Run 2026-11-25T12:58:41 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | google/gemma-4-31b-it |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 39 |
| Answers lost (plain sentences shown instead) | 11 (9 on 2_numerals_cited, 10 on 1_ids_known) |
| Passed on the first try | 27 |
| Writer calls | 73 |
| Seconds per answer, middle | 62.0 |
| Findings used, of those handed (middle) | 8 of 8 |
| Words per answer, middle | 278 |
| Words per answer, most | 374 |
| Sentences per answer, middle | 14 |
| Words per sentence, middle | 20.1 |
| Sentences over 25 words | 25% |
| Figures per answer, middle | 36 |
| Figures per sentence, middle | 2.8 |
| Sentences with more than 2 figures | 55% |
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

- used 5 of 8 findings, 205 words, 13 sentences, 15.8 words per sentence, 24 figures, 23% of the handed figures, 2 tries
- place facts used (13 of 61): A1, A3, A4, A5, A6, A7, A2, F1, F2, G3, E1, E2, E3

Biswamathpur Gram Panchayat has planned 540 activities with a planned cost of Rs 8.65 crore. Of this, Rs 1.84 crore has been sanctioned for activities with an approval on file. Actual spending on planned activities is Rs 1.42 crore, which is 16.4% of the planned cost, leaving the Panchayat Rs 7.23 crore below plan.

This spending gap of Rs 7.23 crore below plan is almost entirely concentrated in Public Works, which accounts for Rs 7.22 crore of the shortfall. By focus area, the largest gaps are in Sanitation (Rs 2.10 crore below plan) and Women and child development (Rs 1.04 crore below plan). Looking at the timeline, 2023-2024 accounts for Rs 4.96 crore of the total shortfall. Additionally, spending is Rs 42.13 lakh below sanction.

There are significant recording and documentation gaps. 296 planned activities (54.8%) have no cost attached, and 414 rows carry no scheme on file, accounting for Rs 6.81 crore below plan. Only 126 activities (23.3%) have administrative approval on file, and 126 activities have technical approval on file. Furthermore, 32.3% of payments are linked to a planned activity.

Regarding execution, 118 works are marked ongoing, but no works are marked completed. There are 14 abandoned works with Rs 20.41 lakh planned.

### GEO-07 - What stands out in Boipariguda?

- used 7 of 8 findings, 252 words, 11 sentences, 22.9 words per sentence, 33 figures, 35% of the handed figures, 1 tries
- place facts used (14 of 58): I4, A1, A3, A2, A5, A6, A7, B, C, F1, F2, E2, E1, E5

Boipariguda block (represented by 1 Gram Panchayat) has 647 planned activities with a total planned cost of Rs 6.15 crore, of which 248 activities have no cost attached. Total spending on planned activities is Rs 1.41 crore, which is 22.8% of the planned cost, leaving a deficit of Rs 4.75 crore.

This spending gap is heavily concentrated in the 2023-2024 fiscal year, which accounts for 79.7% (Rs 3.78 crore) of the total amount below plan. In 2023-2024, 259 activities were planned with a cost of Rs 3.98 crore—representing 64.7% of the block's total planned cost —but only Rs 19.75 lakh (5.0%) was spent.

The deficit is most prominent in Rural housing, which is Rs 2.13 crore below plan (with 6 activities planned and nothing spent ), and Drinking water, which is Rs 1.26 crore below plan. Additionally, "Unmapped LSDG themes" carry a significant planned cost of Rs 2.43 crore and the highest number of expected beneficiaries at 1,260 people.

Execution and approval records show:
* 115 activities have administrative approval and 115 have technical approval on file.
* No works are marked completed.
* 115 works are marked ongoing, including 64 works from 2022-2023 or earlier; for these older works, 89.1% (Rs 84.10 lakh of Rs 94.38 lakh) of the planned cost has been spent.

Spending on the general component totals Rs 1.62 crore, 100% of which is attributed to Public Works. Within this category, Maintenance is the largest expenditure at Rs 75.45 lakh, followed by New/Fresh works at Rs 56.90 lakh.

### GEO-12 - What does the analysis say about Haldikudar?

- used 8 of 8 findings, 305 words, 16 sentences, 19.1 words per sentence, 36 figures, 37% of the handed figures, 1 tries
- place facts used (16 of 62): A1, A3, A5, A6, A7, A2, E2, E1, E3, E4, F1, F2, D, H3, H4, I2

Haldikudar Gram Panchayat has 582 planned activities with a planned cost of Rs 1.66 crore. Total spending on planned activities is Rs 75.12 lakh, representing 45.3% of the plan and leaving a deficit of Rs 90.62 lakh. This spending gap is most pronounced in Sanitation (Rs 28.32 lakh below plan) and Drinking water (Rs 25.12 lakh below plan), and is reflected in the asset categories by a gap of Rs 21.81 lakh for Water Sources & Structures. Additionally, spending is Rs 24.83 lakh below sanctions, with the largest gaps again occurring in Sanitation (Rs 9.19 lakh) and Drinking water (Rs 7.47 lakh).

There are significant gaps in record-keeping and documentation. 356 planned activities have no cost attached, and 488 of the 582 activities have no fund component on file. Consequently, Rs 65.78 lakh of the spending gap is linked to activities where the fund component was not recorded. Regarding beneficiaries, 100% of the 10,455 expected beneficiaries are listed as "(not recorded)" in terms of the associated scheme.

Regarding work execution, no works are marked as completed. There are 92 ongoing works and 9 abandoned works with a planned cost of Rs 9.50 lakh. Photo evidence is available for 53 activities. Only 94 activities have an administrative approval on file, and 94 have a technical approval.

Funding is composed of Rs 1.04 crore in untied grants (62.9%) and Rs 61.52 lakh in tied grants (37.1%). Untied grants are primarily directed toward Roads (Rs 24.42 lakh) and Sanitation (Rs 18.17 lakh). In terms of sanctioned amounts by LSDG theme, Theme 6 - Self-sufficient Infrastructure in Village is the highest at Rs 38.88 lakh, followed by Theme 5 - Clean and Green Village at Rs 24.64 lakh.

Finally, the GP's self-reported profile contains discrepancies: it reports 2,500 household toilets and 2,300 tap connections for a reported 1,464 households.

### GEO-18 - Is Laxmipur behind on anything?

- used 6 of 6 findings, 243 words, 11 sentences, 22.1 words per sentence, 27 figures, 38% of the handed figures, 1 tries
- place facts used (10 of 62): A1, A3, A5, A6, A7, F1, E1, E2, G1, G3

Laxmipur block has 808 planned activities, with a planned cost of Rs 3.36 crore. Spending is currently Rs 1.75 crore, which is 52.1% of the planned cost and Rs 1.61 crore below plan.

This spending gap is most significant in the following areas:
* **Sectoral and Thematic:** The largest gaps are in Drinking water (Rs 48.04 lakh below plan) and Sanitation (Rs 44.29 lakh below plan). This corresponds to Theme 4 - Water Sufficient Village (Rs 51.55 lakh below plan) and Theme 6 - Self-sufficient Infrastructure in Village (Rs 46.21 lakh below plan). Regarding specific assets, Drinking water supply structures are Rs 34.96 lakh below plan and Liquid Waste Management is Rs 23.14 lakh below plan. Additionally, Drinking water accounts for 62.1% (Rs 9.93 lakh) of the underspending when measured against sanctions.
* **Temporal:** Underspending is most pronounced in the 2025-2026 fiscal year (Rs 65.79 lakh below plan) and 2023-2024 (Rs 61.40 lakh below plan).

There are also several administrative and documentation patterns:
* **Sanctions and Approvals:** 90.1% of the spending gap (Rs 1.45 crore) is associated with activities where the sanctioning authority is not recorded. Only 166 of the 808 activities have an administrative approval on file. 
* **Execution Status:** While 167 works are marked as ongoing, no works are marked as completed.
* **Financial Records:** The block's cashbook shows Rs 3.85 crore received and Rs 3.80 crore paid out, but only 46.1% of these payments are linked to a planned activity.

### GEO-19 - Mendarajpur - show me what the analysis found.

- used 8 of 8 findings, 370 words, 18 sentences, 20.6 words per sentence, 63 figures, 67% of the handed figures, 1 tries
- place facts used (18 of 61): A1, A2, A3, D, A4, A5, A6, A7, C, C, F1, F2, E1, E2, E5, E3, G1, G3

Mendarajpur Gram Panchayat has 623 planned activities, 421 of which (67.6%) have no cost attached. The total planned cost is Rs 3.19 crore, comprising Rs 59.89 lakh in tied grants (18.8%) and Rs 2.60 crore in untied grants (81.2%). Of this, Rs 1.72 crore has been sanctioned and Rs 1.32 crore has been spent.

Overall spending is 41.2% of the planned cost, which is Rs 1.88 crore below plan. This deficit is heavily concentrated in activities where the sanctioning authority is not recorded, accounting for 78.5% (Rs 1.47 crore) of the gap, and within output type Code 101, which accounts for 84.0% (Rs 1.58 crore). Across fiscal years, the largest portions of this spending gap occur in 2025-2026 (39.7% or Rs 74.56 lakh) and 2023-2024 (33.1% or Rs 62.24 lakh).

At the focus area level, the spending gap relative to plan is most prominent in Water Conservation (21.7% or Rs 40.75 lakh) and Women and child development (16.4% or Rs 30.86 lakh). Specifically, nothing has been spent on Water Conservation or Agriculture. When measured against sanctions, spending is Rs 40.44 lakh below sanction, with the largest gaps in Sanitation (22.4% or Rs 9.04 lakh) and Drinking water (21.9% or Rs 8.88 lakh). 

Tied grants were primarily planned for Drinking water (50.5% or Rs 30.27 lakh) and Sanitation (48.2% or Rs 28.87 lakh). Untied grants were largely allocated to Theme 6 - Self-sufficient Infrastructure in Village (39.9% or Rs 1.04 crore) and Theme 4 - Water Sufficient Village (22.5% or Rs 58.37 lakh).

Regarding execution and documentation, 139 activities (22.3%) have an administrative approval on file, and 139 have a technical approval. While 131 works are marked ongoing, no works are marked completed. This includes 66 works planned in 2022-2023 or earlier that remain ongoing, with Rs 88.40 lakh of their Rs 1.07 crore planned cost spent. Additionally, 8 works are marked abandoned, 7 of which were planned in 2020-2021.

The cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out. However, only 38.3% of payments are linked to a planned activity. Spending linked to planned activities totals Rs 1.23 crore, with the largest shares in 2025-2026 (28.0% or Rs 34.33 lakh) and 2021-2022 (25.2% or Rs 31.00 lakh).

### GEO-20 - Anything notable about Sharagada?

- used 6 of 8 findings, 215 words, 12 sentences, 17.9 words per sentence, 26 figures, 31% of the handed figures, 2 tries
- place facts used (13 of 61): A1, A2, A3, D, C, CT, A4, A5, A7, G3, E2, E1, E3

Sharagada Gram Panchayat has 920 planned activities, the most of the 20 Gram Panchayats, though 722 of them (78.5%) have no cost attached,. 

There are notable gaps in financial recording and planning. Of the Rs 6.51 crore planned cost, Rs 3.77 crore (57.9%) is not recorded under any scheme. Out of Rs 5.00 crore in untied grants, Rs 4.25 crore is concentrated in maintenance. Some sectors show high activity volume but no expenditure: the poverty alleviation programme has 460 activities and Rs 2.02 lakh planned with nothing spent, and Theme 8 - Village with Good Governance has 461 activities and Rs 2.12 lakh planned with nothing spent.

Execution and spending records also show significant disparities. While Rs 2.74 crore has been sanctioned, spending on planned activities is Rs 1.88 crore, which is Rs 4.63 crore below plan,,. This gap is concentrated in the 2020-2021 period (Rs 2.54 crore below plan) and within Theme 6 - Self-sufficient Infrastructure in Village (Rs 3.36 crore below plan). Additionally, 29.7% of payments are linked to a planned activity.

Regarding work progress, no works are marked completed. There are 85 ongoing works, and Rs 2.07 crore of general component spending is linked to work marked as ongoing. Furthermore, 19 works are marked abandoned, with Rs 1.19 crore planned on them.

### GEO-22 - What has been found in Attabira block?

- used 8 of 8 findings, 301 words, 17 sentences, 17.7 words per sentence, 41 figures, 36% of the handed figures, 2 tries
- place facts used (15 of 63): A1, A3, A2, A5, A6, A7, F1, F2, D, G1, G3, E2, E1, E5, E3

Attabira block had 777 planned activities with a total planned cost of Rs 2.46 crore. However, 563 of these activities (72.5%) have no cost attached. The block spent Rs 1.19 crore on planned activities, which is 48.3% of the planned cost and Rs 1.27 crore below plan.

There are significant gaps in project documentation and approvals. Only 89 activities (11.5%) have an administrative approval on file, and 89 have a technical approval on file. Furthermore, 688 activities (88.5%) have no scheme recorded on file. Funding consists of Rs 78.32 lakh in tied grants (31.8%) and Rs 1.68 crore in untied grants (68.2%). While the cashbook shows Rs 1.58 crore received and Rs 1.60 crore paid out, 74.3% of payments are linked to a planned activity.

Spending linked to planned activities totals Rs 1.06 crore across six fiscal years. The total shortfall of Rs 1.27 crore below plan is heavily concentrated among records where the sanctioning authority is not recorded, which account for Rs 1.17 crore of the gap. The largest sector-wise gaps are in Drinking water (Rs 35.94 lakh below plan) and Sanitation (Rs 23.84 lakh below plan). In terms of timing, the largest shortfalls occurred in 2023-2024 (Rs 47.21 lakh below plan) and 2022-2023 (Rs 26.51 lakh below plan).

Regarding execution, no works are marked completed. Currently, 89 works are marked ongoing, including 52 works planned in 2022-2023 or earlier, for which Rs 63.37 lakh of the Rs 70.00 lakh planned cost has been spent. 

There are 29 abandoned activities with Rs 40.19 lakh planned on them, 16 of which were planned in 2022-2023. Within the "Markets and fairs" focus area, Attabira accounts for 91.2% of planned money on abandoned works, totaling Rs 10.30 lakh. Additionally, Attabira accounts for 100% of abandoned activities (1 activity) in the "Agriculture" focus area.

### GEO-24 - Is Lahunipara block an exception to anything?

- used 7 of 7 findings, 201 words, 10 sentences, 20.1 words per sentence, 24 figures, 50% of the handed figures, 2 tries
- place facts used (9 of 59): A3, A5, A1, A2, D, E2, E1, E5, E3

Lahunipara block has the lowest planned cost of 16 blocks at Rs 1.66 crore and spent Rs 75.12 lakh. Out of 582 planned activities, 356 (61.2%) have no cost attached. The planned cost consists of Rs 61.52 lakh in tied grants (37.1%) and Rs 1.04 crore in untied grants (62.9%).

Regarding implementation, no works are marked completed. There are 92 ongoing works, including 57 works planned in 2022-2023 or earlier; for these, Rs 40.99 lakh of the Rs 56.42 lakh planned cost has been spent (72.7%). Additionally, 9 works are marked abandoned, with Rs 9.50 lakh planned on them.

Lahunipara block deviates from patterns seen in most other blocks across several categories. It differs from the general trend where "Maintenance and New/Fresh" works lead in planned cost, lead in untied grant planning, and are the lowest in spending measured against plan. Similarly, it is an exception to the common pattern where "Code 101 and Code 105" lead in planned cost, lead in untied grant planning, and lead in spending for the general component. Finally, while most blocks have Code 101 and Code 105 as the lowest in spending measured against plan, in Lahunipara, Code 101 and Code 104 are the lowest.

### GEO-26 - How do the GPs in Sheragada block look?

- used 1 of 8 findings, 287 words, 15 sentences, 19.1 words per sentence, 40 figures, 32% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (18 of 60): I4, A1, A3, A5, A6, A7, A2, CT, CT, E2, E1, E5, E3, F1, F2, G1, G3, D

Sheragada block, which consists of 1 Gram Panchayat in the data, has 920 planned activities, the 4th most of 16 blocks. While the total planned cost is Rs 6.51 crore, only Rs 1.88 crore has been spent, meaning spending is 28.9% of the planned cost and Rs 4.63 crore below plan.

There is a significant gap between activity planning and financial budgeting. Across the 7 LSDG themes, 722 of the planned activities (78.5%) have no cost attached. The largest share of activities falls under Theme 8 (Village with Good Governance) at 50.1% (461 activities), though nothing was spent on this theme. In contrast, Theme 6 (Self-sufficient Infrastructure in Village) had the highest planned cost of Rs 4.18 crore, with Rs 82.17 lakh spent.

Spending and planning have shifted across fiscal years. The highest planned cost was in 2020-2021 at Rs 2.90 crore (44.5% of total planned cost), while the highest actual spending occurred in 2023-2024 at Rs 44.41 lakh (23.6% of total spending).

Execution records show that no works are marked completed. Currently, 85 works are marked ongoing, including 36 works planned in 2022-2023 or earlier; for these older works, Rs 87.38 lakh of the Rs 91.43 lakh planned cost has been spent (95.6%). Additionally, 19 works are marked abandoned, with Rs 1.19 crore planned on them.

Administrative and financial reconciliation shows further gaps. Only 93 activities have an administrative approval on file and 93 have a technical approval on file. While the cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out, only 29.7% of those payments are linked to a planned activity. Funding for planned costs consists of Rs 1.50 crore in tied grants (23.1%) and Rs 5.00 crore in untied grants (76.9%).

What the officer sees instead:

```
Sheragada block
- Sheragada block has 1 Gram Panchayat in the data.
- Sheragada block has 920 planned activities, the 4th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 6.51 crore, the 4th highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.88 crore on planned activities, the 4th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 28.9% of the planned cost, the 7th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.63 crore below plan.
- 722 of them (78.5%) have no cost attached.
- Theme 8 - Village with Good Governance: 461 activities and Rs 2.12 lakh planned, with nothing spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 243 activities, Rs 4.18 crore planned, Rs 82.17 lakh spent.
- No works are marked completed.
- 85 works are marked ongoing, the 4th fewest of 16 blocks. The middle value is 104.
- 36 works planned in 2022-2023 or earlier are still marked ongoing. Rs 87.38 lakh of their Rs 91.43 lakh planned cost has been spent (95.6%).
- 19 works are marked abandoned, with Rs 1.19 crore planned on them. 6 of them were planned in 2025-2026.
- 93 of the 920 activities (10.1%) have an administrative approval on file, the 5th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 93 activities have a technical approval on file.
- Its cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.
- 29.7% of the payments are linked to a planned activity, the 5th lowest of 16 blocks. The middle value is 46.5%.
- Of the planned cost, Rs 1.50 crore is tied grant (23.1%) and Rs 5.00 crore is untied grant (76.9%).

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

- used 7 of 8 findings, 327 words, 16 sentences, 20.4 words per sentence, 44 figures, 41% of the handed figures, 2 tries
- place facts used (17 of 63): I4, A1, A2, J, A4, A7, G1, G3, H1, H2, E1, E3, E2, F1, F2, D, E4

Khordha district, which consists of 1 block and 3 Gram Panchayats, has 1,316 planned activities, including 546 (41.5%) with no cost attached. For the Bhubaneswar block, these 1,316 activities have a planned cost of Rs 5.95 crore, with Rs 3.33 crore spent, or 55.9% of the plan. Across the district, Rs 4.06 crore has been sanctioned for activities with an approval on file, and total spending is Rs 2.63 crore below plan.

Planned costs, sanctions, and spending are distributed across the three Gram Panchayats without any single one standing out,,. Andhrua holds 493 activities (37.5%), with a planned cost of Rs 2.51 crore, a sanctioned amount of Rs 1.76 crore, and spending of Rs 1.49 crore. It also has the largest spending gap at Rs 1.02 crore below plan. Barimunda has a planned cost of Rs 1.77 crore and spending of Rs 1.08 crore, while Itipur has a planned cost of Rs 1.68 crore and spending of Rs 76.58 lakh.

The district-wide spending gap of Rs 2.63 crore is most pronounced in Sanitation (Rs 70.08 lakh below plan) and Drinking water (Rs 35.86 lakh below plan). Temporally, the largest gaps occurred in 2023-2024 (Rs 61.33 lakh below plan) and 2025-2026 (Rs 58.33 lakh below plan).

There are significant discrepancies between cashbook records and planned activities. While the cashbook shows Rs 13.97 crore received and Rs 14.41 crore paid out, only 23.1% of payments are linked to a planned activity. Furthermore, 48 activities have a recorded approval cost but no approval record, and 77 activities with a planned cost of Rs 59.20 lakh have no LSDG theme mapped.

Regarding project execution, 353 works are marked ongoing, 21 are marked abandoned with Rs 36.38 lakh planned, and only 1 work is marked completed. Of the total activities, 355 have an administrative approval and 354 have a technical approval on file. These approvals were granted by Sarpanch (307), Engineer (47), and SARAPNCH (1). Photo evidence is available for 293 activities.

### GEO-30 - What has the analysis found in Koraput?

- used 7 of 8 findings, 338 words, 18 sentences, 18.8 words per sentence, 43 figures, 37% of the handed figures, 1 tries
- place facts used (20 of 63): A1, A3, A5, A6, A7, A2, B, C, C, E1, E2, E3, E5, E4, F1, F2, D, D, G1, G3

Koraput district has 1,455 planned activities, with a total planned cost of Rs 9.51 crore,. However, spending on these activities is Rs 3.16 crore, which is 33.2% of the planned cost, resulting in a shortfall of Rs 6.36 crore. A significant portion of the planning records contains no cost data, with 695 activities planned without a cost,; of these, 447 are in Laxmipur block and 248 are in Boipariguda block.

The spending shortfall is heavily concentrated by location and time. Boipariguda block accounts for 74.7% (Rs 4.75 crore) of the district's total under-spending, and it also holds 67.6% (Rs 5.23 crore) of the district's planned untied grants. Temporally, the 2023-2024 fiscal year accounts for 69.2% (Rs 4.40 crore) of the district's spending gap. During that specific period, 454 activities were planned (173 with no cost) with Rs 4.90 crore planned and Rs 50.50 lakh spent.

Sectorally, the gap is most pronounced in rural housing and drinking water. Rural housing has 24 activities and Rs 2.13 crore planned, but nothing has been spent. This means Koraput accounts for 95.7% (Rs 2.13 crore) of the total rural housing spending shortfall across nine districts. Drinking water activities total 126 with Rs 2.61 crore planned and Rs 86.97 lakh spent.

Regarding project execution and administration:
* **Work Status:** 282 works are marked ongoing, while no works are marked completed or abandoned. Of the ongoing works, 154 were planned in 2022-2023 or earlier; these have spent Rs 1.80 crore of their Rs 2.00 crore planned cost. 
* **Evidence and Approvals:** Photo evidence is available for 244 activities. There are 281 activities with administrative approvals on file and 281 with technical approvals on file. Of the approvals on file, 256 were granted by the Sarpanch and 25 by the BDO.
* **Financials:** Funding consists of Rs 7.74 crore in untied grants (81.3%) and Rs 1.78 crore in tied grants (18.7%). The district cashbook shows Rs 6.26 crore received and Rs 5.66 crore paid out, with 55.8% of these payments linked to a planned activity.

### GEO-32 - Sundergarh district - what should I look at?

- used 8 of 8 findings, 322 words, 18 sentences, 17.9 words per sentence, 44 figures, 36% of the handed figures, 2 tries
- place facts used (19 of 64): I4, A1, A2, A3, A4, A5, A6, A7, J, J, D, F1, F2, D, E2, E1, E5, E3, E4

Sundargarh district (represented by 2 blocks and 2 Gram Panchayats in this data ) has 1,129 planned activities, though 623 of these have no cost attached. The total planned cost is Rs 3.88 crore, with Rs 2.07 crore sanctioned and Rs 1.69 crore spent. Overall spending is 43.5% of the planned cost, which is Rs 2.19 crore below plan. At the block level, Balisankara has spent Rs 93.75 lakh (42.2% of its plan) and Lahunipara has spent Rs 75.12 lakh (45.3% of its plan).

**Budgeting and Spending Patterns**
Untied grants total Rs 2.59 crore. This is concentrated in Theme 6 (Self-sufficient Infrastructure in Village), which accounts for 52.9% (Rs 1.37 crore) of the untied grant planned. Within focus areas, Roads represents the largest portion of untied grant planned at 22.3% (Rs 57.84 lakh).

The spending gap of Rs 2.19 crore below plan is heavily concentrated among activities where the sanctioning authority is not recorded, which accounts for 82.8% (Rs 1.81 crore) of that gap. Sectorally, the largest gaps below plan are in Drinking water (Rs 64.45 lakh) and Sanitation (Rs 55.17 lakh). Spending is also Rs 37.66 lakh below sanction, with the largest gaps in Sanitation (Rs 12.29 lakh) and Drinking water (Rs 8.79 lakh). Actual voucher-linked spending is highest for Roads (Rs 39.90 lakh) and Drinking water (Rs 39.63 lakh).

**Approvals and Execution**
Documentation for approvals is limited: 162 activities have administrative approval and 162 have technical approval. Of the approvals on file, 123 were granted by the Sarpanch, 37 by the Gram Panchayat, and 2 by the BDO.

Regarding work progress, no works are marked completed. There are 160 ongoing works, including 95 works planned in 2022-2023 or earlier. For these legacy works, Rs 94.33 lakh of the Rs 1.18 crore planned cost has been spent (80.3%). Additionally, 17 works are marked abandoned, with Rs 29.26 lakh planned on them. Photo evidence has been uploaded for 103 activities (603 uploads).

### L01 - What should I know about Kandhamal?

- used 5 of 8 findings, 231 words, 15 sentences, 15.4 words per sentence, 34 figures, 35% of the handed figures, 1 tries
- place facts used (14 of 62): A1, A3, A5, A6, A4, A2, E4, D, E2, E1, E3, E5, G1, G3

Kandhamal district has 573 planned activities with a planned cost of Rs 3.48 crore, the 2nd lowest of 9 districts. The district has the lowest spending of the 9 districts, with Rs 58.17 lakh spent, representing 16.7% of the planned cost. Rs 1.14 crore has been sanctioned for activities with an approval on file.

There are significant gaps in planning and documentation. 241 activities (42.1%) have no cost attached, with 167 of those occurring in 2023-2024. Additionally, 437 activities have no recorded scheme and no recorded fund component. Only 75 activities have photo evidence.

Funding is primarily driven by untied grants of Rs 2.80 crore. This is heavily concentrated in Theme 6 - Self-sufficient Infrastructure in Village, which accounts for 67.9% (Rs 1.90 crore) of these grants. Tied grants total Rs 68.50 lakh and are focused exclusively on Drinking water (Rs 39.48 lakh) and Sanitation (Rs 29.01 lakh).

Work execution is limited. Only 3 works are marked completed, while 132 are marked ongoing. 17 works are marked abandoned, with Rs 24.81 lakh planned on them, 16 of which were planned in 2022-2023. Furthermore, 42 works planned in 2022-2023 or earlier remain ongoing; Rs 24.82 lakh of their Rs 38.51 lakh planned cost has been spent.

According to the cashbook, Rs 1.69 crore was received and Rs 1.24 crore was paid out, with 47.0% of these payments linked to a planned activity.

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 299 words, 15 sentences, 19.9 words per sentence, 42 figures, 63% of the handed figures, 1 tries

Bhubaneswar and Rangeilunda lead in several measures (5/9) among blocks. Bhubaneswar has recorded the highest cashbook money paid out in 4 out of 6 fiscal years. According to Gram Panchayat Report Card data, Bhubaneswar's spending totals Rs 3.33 crore (13.1%) and Rangeilunda's totals Rs 2.73 crore (10.8%) out of a 16-block total of Rs 25.35 crore. Monthly Money Flows show similar proportions, with Bhubaneswar at Rs 3.26 crore (13.6%) and Rangeilunda at Rs 2.57 crore (10.7%) of the Rs 24.00 crore total.

Barpali stands out for having the highest measures among blocks for sanctioned amount, sanction records, and spending linked to a planned activity. In FY 2021-2022, Barpali accounted for Rs 76.26 lakh (18.3%) of the Rs 4.16 crore total spending linked to planned activities. In FY 2020-2021, Barpali recorded Rs 10.91 lakh (25.7%) and Rangeilunda recorded Rs 16.28 lakh (38.4%) of the Rs 42.43 lakh total for planned activities. Additionally, Bheden leads in 6/9 measures among blocks, and Rangeilunda and Tangi Choudwar lead in average payment amounts.

Regarding plan adherence, spending measured against plan across 16 blocks is Rs 51.96 crore below plan. Rangeilunda has the largest gap at Rs 9.11 crore (17.5%) below plan, followed by Kalimela at Rs 5.90 crore (11.3%) below plan.

General spending patterns are consistent across most blocks. "WORK ONGOING" is the majority status for voucher-linked spending in 14/16 blocks, except in Boipariguda and Laxmipur. In 15/16 blocks, spending measured against plan is spread evenly across fund component values, with Khallikote being the only exception. Similarly, spending measured against sanction is spread evenly across types of work in 14/16 blocks, except for Khallikote and Laxmipur. While spending linked to planned activity is increasing over the calendar quarter in 9/16 blocks, this pattern is not seen in Barpali, Bheden, Rangeilunda, and 4 other blocks.

### L03 - What is unusual about water supply works?

- used 11 of 11 findings, 341 words, 14 sentences, 24.4 words per sentence, 30 figures, 45% of the handed figures, 1 tries

There are significant discrepancies between planned spending and actual expenditure for drinking water supply structures, often coinciding with missing administrative records.

**Spending and Planning Gaps**
Across the 20 Gram Panchayats in this sample, spending on drinking water supply structures is Rs 2.26 crore below plan and Rs 66.60 lakh below sanction. This asset category is the largest contributor to the spending-vs-sanction gap within "Theme 4 - Water Sufficient Village," accounting for 47.8% (Rs 66.60 lakh) of the total Rs 1.39 crore deficit. These trends are mirrored at the district level, where Drinking water and Sanitation have the lowest spending measured against sanction among focus area values in 7 of 9 districts.

Despite these spending gaps, Drinking water and Sanitation lead in tied grant planning in 19 of 20 Gram Panchayats, with Bheden being the only exception. Additionally, while Theme 6 generally receives the highest planned untied grants (18/20 GPs), Kalimela has prioritised Theme 4 - Water Sufficient Village for its highest untied grant planning.

**Administrative and Documentation Issues**
A substantial portion of these financial gaps is linked to missing documentation. Specifically, 69.8% (Rs 1.58 crore) of the spending gap against plan for drinking water supply structures is associated with records where the sanctioning authority is not recorded. Furthermore, 100.0% (Rs 3.77 lakh) of the planned money on abandoned drinking water supply structures is linked to records with no sanctioning authority on file.

**Gram Panchayat Level Observations**
Several Gram Panchayats show notable patterns in their water supply records:
* **Abandoned Works:** Total planned money on abandoned works is Rs 3.77 lakh, primarily in Chikilli (Rs 2.15 lakh) and Govindapur (Rs 1.61 lakh).
* **Spending Gaps:** The largest gaps against plan are in Laxmipur (Rs 34.96 lakh) and Bandhpali (Rs 24.70 lakh). The largest gaps against sanction are in Andhrua (Rs 14.10 lakh) and Itipur (Rs 6.39 lakh).
* **Spending Distribution:** Voucher-linked spending totals Rs 2.42 crore, with the highest amounts in Sharagada (Rs 31.18 lakh) and Kalimela (Rs 20.83 lakh). All spending on SC-labelled components (Rs 1.79 lakh) is concentrated in Kalyansinghpur.

### L04 - what should I know about Cuttack?

- used 7 of 8 findings, 346 words, 18 sentences, 19.2 words per sentence, 51 figures, 52% of the handed figures, 1 tries
- place facts used (23 of 63): A1, A3, A2, A4, A5, A6, A7, J, J, D, CT, C, E2, E1, E5, E3, G1, G3, H2, H1, F1, F2, D

Cuttack district has 1,104 planned activities with a planned cost of Rs 5.35 crore. Of these, 465 activities (42.1%) have no cost attached. To date, Rs 2.33 crore has been sanctioned for activities with an approval on file, and Rs 2.17 crore has been spent on planned activities, which is 40.5% of the planned cost. This leaves spending Rs 3.18 crore below plan.

Across the two Gram Panchayats in the data, Govindapur accounts for 71.1% of the reported population (4,269 people), 56.2% of the planned cost (Rs 3.00 crore), and 65.3% of the spending gap (Rs 2.07 crore below plan). Dadhapatna accounts for 43.8% of the planned cost (Rs 2.34 crore) and 34.7% of the spending gap (Rs 1.10 crore below plan). At the block level, Baranga block spent 52.9% of its plan (Rs 1.24 crore), while Tangi Choudwar block spent 30.9% (Rs 92.85 lakh).

Planning is heavily concentrated in specific areas. Untied grants total Rs 3.69 crore, with 84.3% (Rs 3.11 crore) allocated to Theme 6 - Self-sufficient Infrastructure in Village, which covers 481 activities. Roads are a primary focus, accounting for 41.6% (Rs 1.53 crore) of planned untied grants and 24.2% (Rs 57.60 lakh) of general component spending. Sanitation has the highest volume of planned activities at 343, with Rs 23.63 lakh spent against a planned Rs 91.72 lakh.

There are significant discrepancies in execution and record-keeping:
* No works are marked completed. 181 works are marked ongoing, including 90 planned in 2022-2023 or earlier.
* 125 works are marked abandoned (planned cost of Rs 47.92 lakh), 95 of which were planned in 2023-2024.
* While the cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out, only 23.8% of these payments are linked to a planned activity.
* Administrative gaps include 38 activities with no mapped LSDG theme and 3 activities where an approval cost is recorded but no approval record exists.
* Only 181 of the 1,104 activities (16.4%) have an administrative approval on file, and 181 have a technical approval on file. 181 approvals were granted by the Sarpanch.

### L05 - What patterns show up in sanctions across districts?

- used 8 of 8 findings, 209 words, 11 sentences, 19.0 words per sentence, 29 figures, 69% of the handed figures, 1 tries

Across the sample of 9 districts, there were 2,040 total sanctions. This volume is distributed without any single district dominating, though Bargarh recorded the most at 17.7% (362 sanctions), followed by Ganjam at 17.5% (356 sanctions). 

The distribution of funds varies by sanctioning authority. For sanctions issued by Sarpanches, the total amount was Rs 16.77 crore, with the largest portions in Khordha at 21.7% (Rs 3.64 crore) and Koraput at 19.0% (Rs 3.19 crore). In contrast, sanctions issued by BDOs—totaling Rs 5.36 crore across 4 districts—are heavily concentrated in Bargarh, which accounts for 68.8% (Rs 3.69 crore) of that amount.

Regarding trends over the fiscal year, both the overall sanctioned amount and the average sanctioned amount per Gram Panchayat-year are decreasing across most districts (5/9). Kandhamal is an exception where both figures are increasing, while Khordha, Ganjam, and 1 other district show no clear pattern,.

Certain types of work and output codes consistently attract the most funding. New/Fresh work has the highest sanctioned amount in 7/9 districts, with exceptions in Khordha and Ganjam. Similarly, Code 101 has the highest sanctioned amount in 7/9 districts, and Code 101 and Code 105 lead in 8/9 districts. The only exception for the latter is Malkangiri, where Code 101 and Code 104 lead.

### L06 - What should I know about Kalimela?

- used 4 of 8 findings, 293 words, 16 sentences, 18.3 words per sentence, 38 figures, 28% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (16 of 61): A1, J, A3, A7, A5, A6, A2, D, H2, G3, C, C, C, E1, E5, E3

Kalimela block has 852 planned activities, all of which are within Kalimela Gram Panchayat.

**Financial Execution and Planning**
The block has a planned cost of Rs 7.65 crore, the 2nd highest among 16 blocks. However, spending is Rs 5.90 crore below plan, with Rs 1.76 crore spent on planned activities. This represents 23.0% of the planned cost. Of the 852 planned activities, 392 (46.0%) have no cost attached. Funding is primarily driven by untied grants, which make up Rs 6.73 crore (87.9%) of the planned cost, while tied grants account for Rs 92.28 lakh (12.1%).

**Documentation and Record Keeping**
There are significant gaps in the planning records. For 684 activities (80.3%), no fund component is recorded, and no scheme is listed for Rs 5.57 crore (72.7%) of the planned cost. Furthermore, 49 activities with a planned cost of Rs 34.90 lakh have no LSDG theme mapped. Financial reconciliation is also an area for review, as only 33.3% of payments are linked to a planned activity.

**Sectoral Spending Patterns**
Planning is heavily concentrated in drinking water, which accounts for 48.8% of the planned cost at Rs 3.74 crore, though only Rs 60.98 lakh has been spent. Spending in the general component totals Rs 2.07 crore and is almost entirely concentrated in Public Works, which accounts for 100.0% (Rs 2.06 crore) of that spending. In contrast, there has been no spending on planned activities for land improvement (Rs 73.95 lakh planned) or poverty alleviation programmes (Rs 37.09 lakh planned).

**Work Progress and Status**
There are 154 ongoing works. This includes 55 works planned in 2022-2023 or earlier, which have spent Rs 89.63 lakh of their Rs 1.04 crore planned cost (86.0%). Additionally, 22 works have been marked abandoned; 21 of these were planned in 2024-2025.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is Rs 5.90 crore below plan.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- 392 of them (46.0%) have no cost attached.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.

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

- used 15 of 15 findings, 311 words, 14 sentences, 22.2 words per sentence, 40 figures, 48% of the handed figures, 1 tries

Untied funds are primarily directed toward infrastructure and governance, with significant concentrations in specific locations and activity types.

**Infrastructure and General Trends**
For 18 of 20 Gram Panchayats, Theme 6 (Self-sufficient Infrastructure in Village) has the highest untied grant planning, totaling Rs 30.07 crore. This is heavily concentrated in Public Works, which accounts for 99.7% (Rs 29.98 crore) of that total. Notably, 62.6% (Rs 18.84 crore) of these planned funds have no recorded scheme.

Across 8 of 9 districts, Maintenance and New/Fresh work lead in untied grant planning, with New/Fresh being the highest across 6 of 7 LSDG themes. In terms of output types, Code 101 and Code 105 lead in planned untied grants for 18 of 20 GPs. The general public is the primary beneficiary across all social composition groups. Additionally, within uncategorised assets, untied grant planning totals Rs 17.92 crore, led by Maintenance of community systems (21.0% or Rs 3.77 crore) and Rural housing (12.4% or Rs 2.23 crore).

**Village Governance and Spending**
Under Theme 8 (Village with Good Governance), untied grants planned total Rs 3.57 crore. The majority is allocated to Buildings, which accounts for 74.2% (Rs 2.64 crore), specifically for GP Office Infrastructure (57.3% or Rs 2.04 crore) and Poverty alleviation programmes (42.7% or Rs 1.52 crore). 

Untied funds represent the bulk of actual expenditure in this theme, accounting for 88.3% (Rs 1.19 crore) of general component spending and 92.9% (Rs 1.07 crore) of voucher-linked spending. However, untied grants also account for 63.5% (Rs 13.35 lakh) of the total spending that fell below sanction (Rs 21.03 lakh).

**Localized Concentrations**
Boipariguda exhibits high concentrations of untied grant planning in specific areas: it accounts for 95.7% (Rs 2.13 crore) of planned funds for Rural housing and 66.4% (Rs 2.29 crore) for Beneficiary Oriented Programmes. Unlike most other GPs, Boipariguda's highest untied grant planning is under an Unmapped LSDG theme.

### MEA-02 - What does the analysis say about photo evidence?

- used 18 of 20 findings, 366 words, 15 sentences, 24.4 words per sentence, 57 figures, 63% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20 Gram Panchayats in the sample, there are 1,675 activities with photo evidence. These are spread across the GPs, with Laxmipur holding 158 activities (9.4%) and Kalimela holding 129 activities (7.7%).

The XV Finance Commission is a primary source of evidence, accounting for the majority of geotagged photo uploads across most fiscal years (5/6), except for 2024-2025. Within this scheme, 1,254 activities have photo evidence across 19 Gram Panchayats, led by Laxmipur with 109 activities (8.7%) and Kalimela with 107 activities (8.5%). Geotagged photo uploads for this scheme total 7,090 across 19 Gram Panchayats, with Itipur accounting for 3,527 uploads (49.7%) and Kalimela accounting for 488 uploads (6.9%).

Photo evidence is highly concentrated in certain categories. Within Theme 8 (Village with Good Governance), 59 activities have photo evidence, all of which are Public Works and predominantly GP Office Infrastructure, which accounts for 49 activities (83.1%). Conversely, evidence is sparse in other areas: Agriculture has only 1 activity with photo evidence, located in Itipur; Beneficiary Oriented Programmes have only 2 activities, split between Govindapur (1 activity) and Itipur (1 activity); and Uncategorised activities have only 2, both in Dadhapatna.

Several systemic patterns are evident in geotagged photo uploads:
* **Authority and Funding:** The Sarpanch is the majority sanctioning authority for uploads across all fiscal years and across most LSDG themes (6/7), except Theme 1. Tied Grants account for the majority of uploads across all social composition groups.
* **Activity and Work Type:** Most uploads are associated with a status of "WORK ONGOING" across most Gram Panchayats (17/20), except in Boipariguda, Chikilli, and Laxmipur. In most districts (8/9), Maintenance and New/Fresh work lead, except in Kandhamal.
* **Focus and Output:** Drinking water and Sanitation lead in uploads across most fiscal years (5/6), except 2025-2026. Regarding output types, Code 101 is the majority across nearly all Gram Panchayats (19/20), except Chikilli; in most districts (8/9), Code 101 and Code 105 lead, except in Kandhamal where Code 101 and Code 106 lead.
* **Demographics:** Across most LSDG themes (6/7), the "Mixed" social composition group and population size bands of 2,500 to 5,000 and 5,000 to 10,000 people lead in uploads, with exceptions in Theme 4 and Theme 1.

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

- used 17 of 17 findings, 344 words, 14 sentences, 24.6 words per sentence, 47 figures, 63% of the handed figures, 1 tries

Technical approvals for activities are primarily driven by the XV Finance Commission, which accounts for the majority of such activities across most fiscal years (5/6), with the exception of 2024-2025. This scheme is particularly prominent in Theme 4 (Water Sufficient Village), where it accounts for 83.2% (475 activities), and Theme 6 (Self-sufficient Infrastructure in Village), where it is the largest contributor at 52.4% (344 activities). In Theme 8 (Village with Good Governance), approvals are split between the 5TH STATE FINANCE COMMISSION at 50.7% (34 activities) and the XV Finance Commission at 44.8% (30 activities). Across all fiscal years, the Sarpanch is the majority sanctioning authority, accounting for 63.0% (413 activities) of technical approvals within Theme 6.

In terms of focus and output, "Drinking water and Sanitation" leads in technical approvals across all fiscal years. Output type Code 101 is the most frequent, accounting for the majority of approvals in 19/20 Gram Panchayats —with Chikilli being the exception—and leading in 7/9 districts alongside Code 105. In Sundargarh and Malkangiri districts, Code 101 and Code 104 lead instead. Conversely, output type Code 110 shows very low activity, with only 2 activities across 20 Gram Panchayats, split between Boipariguda (1 activity) and Kalimela (1 activity). Regarding status, "WORK ONGOING" is the majority status for approvals in 17/20 Gram Panchayats, though no clear pattern exists for Boipariguda, Chikilli, and Laxmipur.

Demographic and geographic patterns show that "Mixed" social composition accounts for the majority of technical approvals across all fiscal years, while "Other" has the lowest activities among tied or untied grant values. Across all social composition groups, Tied Grants have the highest technical approvals. In 2/3 social composition groups, approvals peaked in 2024-2025, although no clear pattern was found for the "Mixed" group. Population bands "10,000 people and above" and "Under 2,500 people" recorded the lowest technical approvals across 6/7 LSDG themes, with the exception of Theme 1, where the lowest were "5,000 to 10,000 people" and "Under 2,500 people". At the Gram Panchayat level, Chikilli has the lowest technical approvals in 5/6 fiscal years, except for 2023-2024.

### MEA-05 - How is the tied grant behaving?

- used 20 of 20 findings, 341 words, 15 sentences, 22.7 words per sentence, 68 figures, 42% of the handed figures, 1 tries

Across 19 Gram Panchayats, tied grant planned totals are Rs 10.91 crore. This is spread across the sample, though Sharagada holds the largest share at 10.3% (Rs 1.13 crore), followed by Biswamathpur at 7.6% (Rs 82.71 lakh). Planning is divided between New/Fresh works (Rs 11.58 crore) and Maintenance (Rs 5.49 crore). Currently, "WORK ONGOING" status covers Rs 10.98 crore and "Activity Approved" status covers Rs 4.36 crore.

Annual planned totals have varied over the last several years: Rs 3.12 crore in 2020-21, Rs 3.26 crore in 2021-22, Rs 3.13 crore in 2022-23, Rs 2.46 crore in 2023-24, Rs 2.52 crore in 2024-25, and Rs 3.18 crore in 2025-26. Bheden was the largest planner in 2020-21 (9.7%, Rs 30.39 lakh) and 2025-26 (25.0%, Rs 79.27 lakh). Sharagada led planning in 2021-22 (10.7%, Rs 34.77 lakh), 2022-23 (13.3%, Rs 41.72 lakh), and 2024-25 (7.2%, Rs 18.25 lakh), while Govindapur led in 2023-24 (6.9%, Rs 16.94 lakh).

The Sarpanch is the primary sanctioning authority, accounting for 56.7% (Rs 6.19 crore) of the Rs 10.91 crore planned, and was the majority authority in 5 out of 6 fiscal years. However, in 2020-21, the largest share was not recorded (35.7%, Rs 1.11 crore), followed by the Sarpanch at 32.1% (Rs 1.00 crore). Similarly, for "Theme 5 - Clean and Green Village," not recorded accounts for 45.6% (Rs 4.02 crore) and the Sarpanch for 28.9% (Rs 2.55 crore). In contrast, within the Sharagada Gram Panchayat, the Gram Panchayat itself is the dominant authority, accounting for 63.4% (Rs 95.21 lakh) of tied grant planned.

Regarding operational patterns, Code 101 accounts for the majority of tied grant planned across all Gram Panchayats. Code 101 and Code 105 are the leading output types in 18 out of 20 Gram Panchayats, with the exceptions being Dadhapatna and Dutimendi. For works intended for "st," Kalyansinghpur accounts for 95.8% (Rs 25.07 lakh) of the Rs 26.16 lakh total. Finally, within Gram Panchayat sanctioning authority, spending is Rs 52.53 lakh below plan, with tied grants accounting for 55.4% of this shortfall (Rs 29.10 lakh).

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 315 words, 14 sentences, 22.5 words per sentence, 44 figures, 58% of the handed figures, 1 tries

Across the sample, untied grant planning follows several consistent patterns. Theme 6 (Self-sufficient Infrastructure in Village) has the highest planned untied grants in 18/20 Gram Panchayats, with the exceptions of Boipariguda (Unmapped LSDG theme) and Kalimela (Theme 4 - Water Sufficient Village). In terms of output types, Code 101 accounts for the majority of planned untied grants in 19/20 Gram Panchayats, except for Boipariguda. Additionally, Code 101 and Code 105 lead in 18/20 Gram Panchayats, though Boipariguda (Code 101 and Code 103) and Haldikudar show different patterns. Regarding the nature of work, "Maintenance" and "New/Fresh" lead in 8/9 districts, except for Sundargarh. Planning is primarily directed toward "ALL/ General public" and "General" across all social composition groups, while "Mixed" accounts for the majority of planned untied grants in 5/6 fiscal years, excluding 2024-2025.

Some planning is highly concentrated in specific areas or Gram Panchayats. In the Rural housing focus area, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the total Rs 2.23 crore planned across 20 Gram Panchayats. For Theme 8 (Village with Good Governance), untied grants make up 88.3% (Rs 1.19 crore) of the Rs 1.35 crore spending for the general component. Additionally, within the "Other" category, Rs 1.02 crore in untied grant planning is spread across 8 Gram Panchayats, with Mendarajpur holding the largest share at 40.5% (Rs 41.10 lakh).

There are significant gaps in the documentation of sanctions and schemes for planned untied grants. In fiscal year 2023-2024, 85.5% (Rs 16.48 crore) of the Rs 19.27 crore total has no recorded sanctioning authority. Similarly, in Gram Panchayat Biswamathpur, 86.9% (Rs 6.73 crore) of the Rs 7.75 crore planned total lacks a sanctioning authority, and 62.6% (Rs 18.84 crore) of the Rs 30.07 crore planned total for Theme 6 is missing this information. In Gram Panchayat Bheden, 80.7% (Rs 4.37 crore) of the Rs 5.41 crore planned total has no scheme on file.

### MEA-07 - What is happening with receipts?

- used 18 of 19 findings, 257 words, 11 sentences, 23.4 words per sentence, 55 figures, 45% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the sample of 20 Gram Panchayats, there are 3,911 receipt vouchers and total cashbook money received of Rs 66.48 crore. Among Gram Panchayats, Bheden leads with 12.7% (498 vouchers), followed by Itipur at 9.9% (388 vouchers). At the block level, Bhubaneswar accounts for 25.9% (1,013 vouchers) and Rangeilunda accounts for 14.1% (550 vouchers). Within district Bargarh, Bheden is concentrated, accounting for 68.7% (498 vouchers). Regarding money received, Andhrua leads with 10.2% (Rs 6.79 crore) and Bheden with 9.2% (Rs 6.08 crore). Bhubaneswar has the highest cashbook money received among blocks across most fiscal years (4/6), though there is no clear pattern for 2024-2025 and a different pattern for 2025-2026. Across all fiscal years, population size bands of 2,500 to 5,000 people and 5,000 to 10,000 people lead in both cashbook money received and receipt vouchers.

Receipt voucher volumes vary by year: 816 vouchers in 2020-2021, 776 in 2021-2022, 626 in 2022-2023, 573 in 2023-2024, 555 in 2024-2025, and 565 in 2025-2026. There is a pattern of high concentration in the month of March: 2021-03 accounted for 31.9% (260 vouchers) in 2020-2021, 2024-03 accounted for 61.3% (351 vouchers) in 2023-2024, and 2026-03 accounted for 51.5% (291 vouchers) in 2025-2026. Cashbook money received and receipt_amount_mean are increasing across most time unit (month, quarter or fiscal year) values (2/3), though there is no clear pattern for fiscal year. Additionally, across most population size bands (3/4), both receipt vouchers and cashbook money received show a seasonal pattern (PERIOD_12) over calendar month, except for the band of 10,000 people and above.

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

- used 14 of 14 findings, 308 words, 14 sentences, 22.0 words per sentence, 63 figures, 84% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

A consistent seasonal pattern (PERIOD_12) is evident across several payment measures. This annual trend appears in cashbook money paid out across most population size bands (3/4), except for those with 10,000 people and above, and across most social composition groups (2/3), excluding SC-majority groups. Similarly, payment vouchers show this seasonal pattern across most social composition groups (2/3), with an exception for SC-majority groups. For most time units (2/3), including month and quarter but excluding the fiscal year, this seasonal pattern is present for payment vouchers, cashbook money paid out, and the mean payment amount. Additionally, payment vouchers are increasing across most time units (2/3), except for the fiscal year.

Across the 20 Gram Panchayats, total cashbook money paid out is Rs 68.58 crore. This is distributed across 72 calendar months, with the largest monthly totals in 2022-03 at 6.6% (Rs 4.49 crore) and 2026-03 at 5.9% (Rs 4.02 crore). The highest contributions to the total cashbook payments come from Andhrua at 10.0% (Rs 6.89 crore) and Sharagada at 9.2% (Rs 6.34 crore). Andhrua also holds 10.4% of the total 8,529 vouchers.

Total spending linked to planned activities is Rs 24.00 crore over 72 months, with the highest shares in 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh). Total payment vouchers across the sample amount to 8,529, peaking in 2026-03 at 5.8% (493 vouchers) and 2025-03 at 5.1% (436 vouchers).

At the local level, block Rangeilunda recorded 945 vouchers, with peaks in 2026-03 at 19.5% (184 vouchers) and 2025-03 at 18.6% (176 vouchers). In Gram Panchayat Andhrua, there were 884 vouchers, peaking in 2025-07 at 15.2% (134 vouchers) and 2025-03 at 7.0% (62 vouchers). In Gram Panchayat Mendarajpur, cashbook money paid out totaled Rs 3.44 crore, with the largest amounts in 2026-03 at 18.5% (Rs 63.42 lakh) and 2025-03 at 14.8% (Rs 50.85 lakh).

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

- used 17 of 17 findings, 360 words, 15 sentences, 24.0 words per sentence, 55 figures, 68% of the handed figures, 2 tries

Across all fiscal years, the Sarpanch accounts for the majority of activities with administrative approval among sanctioning authority values, and holds the highest number of such activities across most LSDG theme values (6/7), except for Theme 1 - Poverty Free and Enhanced Livelihoods Village. In terms of schemes, the XV Finance Commission accounts for the majority of activities with administrative approval across most fiscal years (5/6), with the exception of 2024-2025.

Drinking water and Sanitation lead in activities with administrative approval among focus area values across all fiscal years. Within Theme 8 - Village with Good Governance, there are 67 activities with administrative approval. These are concentrated in Public Works, which accounts for 100.0% (67 activities), and specifically GP Office Infrastructure, which accounts for 79.1% (53 activities). The majority of these Theme 8 approvals are for General purposes (77.6%, 52 activities) and are funded by Untied grants (94.0%, 63 activities). These activities are spread across 16 blocks, with Laxmipur (31.3%, 21 activities) and Rangeilunda (14.9%, 10 activities) recording the most.

Regarding output types, Code 101 accounts for the majority of activities with administrative approval in nearly all Gram Panchayats (19/20), except for Chikilli. In most districts (7/9), Code 101 and Code 105 lead, though in Sundargarh and Malkangiri, Code 101 and Code 104 lead. For Code 105, there are 558 activities with administrative approval across 20 Gram Panchayats, with the largest shares in Sharagada (11.1%, 62 activities) and Boipariguda (9.9%, 55 activities). In contrast, Code 110 has only 2 activities with administrative approval across 20 Gram Panchayats, shared by Boipariguda (50.0%, 1 activity) and Kalimela (50.0%, 1 activity).

In terms of activity status, WORK ONGOING accounts for the majority of activities with administrative approval across most Gram Panchayats (17/20), excluding Boipariguda, Chikilli, and Laxmipur. In most fiscal years (5/6), Chikilli has the lowest number of activities with administrative approval among Gram Panchayats, except for 2023-2024. Within the Gram Panchayat Profile - Who Lives There and What They Have, 68.9% (1,448 approval records) are categorized as Near. Finally, for 2/3 social composition groups, the average administrative approval records per Gram Panchayat-year peaked at 2024-2025, with the exception of the Mixed group.

### MEA-10 - What has been found about training?

- used 16 of 17 findings, 284 words, 16 sentences, 17.8 words per sentence, 44 figures, 48% of the handed figures, 1 tries

Across all social composition groups, the majority of trainees are recorded as ALL/ General public, and Women and child development is the focus area with the highest number of trainees. In 17 out of 20 Gram Panchayats, the "Activity Approved" status accounts for the majority of trainees, except for Barimunda, Boipariguda, and Laxmipur.

Training is heavily concentrated in specific LSDG themes. Theme 3 (Child Friendly Village) has the highest number of trainees across all social composition groups. It accounts for 35.5% (36,919 people) of trainees in costless activities and 57.7% (13,658 people) of trainees in costed activities. Theme 6 (Self-sufficient Infrastructure in Village) accounts for 33.5% (34,767 people) of costless training, with the Health focus area accounting for 51.5% (19,757 people) of its total. Theme 8 (Village with Good Governance) recorded 19,519 trainees, all of whom (100.0%, 19,519 people) are linked to the Poverty alleviation programme.

Significant geographical and temporal concentrations exist. Under Theme 8, 73.9% (14,415 people) of trainees are in Bargarh district, and 58.7% (11,462 people) were trained during the 2023-2024 fiscal year. For Theme 4 (Water Sufficient Village), Dadhapatna accounts for 99.4% (1,200 people) of the 1,207 total trainees. Additionally, where the sanctioning authority is the Gram Panchayat, 100.0% (152 people) of trainees are in Technical training and vocational education.

Regarding expenditure, costless training totals 1,03,907 people, with the highest numbers in Bandhpali (26.9%, 27,980 people) and Bheden (16.5%, 17,155 people). Costed training totals 23,681 people, with the highest numbers in Hirlipali (19.9%, 4,714 people) and Chikilli (18.2%, 4,306 people).

There are notable gaps in record-keeping. For Theme 8, 100.0% (19,512 people) of trainees have no scheme recorded. For Theme 3, 100.0% (50,577 people) of trainees have no fund component recorded.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 228 words, 10 sentences, 22.8 words per sentence, 33 figures, 56% of the handed figures, 1 tries

As of 2026-09-11, the implementation of the XV Finance Commission (XV FC) scheme across the sample of 19 Gram Panchayats (GPs) shows a planned cost of Rs 19.83 crore and a sanctioned amount of Rs 19.80 crore. Total spending for the general component is Rs 19.51 crore, while tied grant planned totals Rs 10.91 crore. Overall spending is Rs 3.61 crore below plan. Historically, the XV FC has had the lowest spending measured against plan among scheme values in 5 out of 6 fiscal years, with 2024-2025 being the exception.

Workload and spending vary across the sampled GPs. Of the 1,502 planned activities, Kalimela has the highest number at 125 activities (8.3%), followed by Laxmipur with 109 activities (7.3%). Sharagada accounts for the highest financial totals, including a planned cost of Rs 2.15 crore, a sanctioned amount of Rs 2.15 crore, general component spending of Rs 2.15 crore, and tied grant planned spending of Rs 1.13 crore. However, Sharagada also has the largest spending gap, at Rs 67.77 lakh (18.7%) below plan, followed by Dutimendi at Rs 39.63 lakh (11.0%) below plan.

Regarding operational status, only 9 activities across the 19 GPs are currently under approval, with the most in Bandhpali (3 activities / 33.3%) and Haldikudar (2 activities / 22.2%). In GP Govindapur, the XV FC accounts for 72.5% (50 activities) of the 69 total ongoing activities.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 233 words, 10 sentences, 23.3 words per sentence, 27 figures, 53% of the handed figures, 1 tries

Within the "Water Sufficient Village" theme, drinking water dominates financial planning and allocations. It accounts for 86.6% (Rs 17.40 crore) of the planned cost, 95.7% (Rs 7.70 crore) of the sanctioned amount, and 95.8% (Rs 7.92 crore) of general component spending. This concentration extends to grants, with drinking water representing 99.6% (Rs 8.42 crore) of tied grant planned and 77.2% (Rs 8.98 crore) of untied grant planned. This pattern is seen across nearly all Gram Panchayats, where drinking water and sanitation lead in tied grant planned in 19 out of 20 cases, with the exception of Bheden.

Despite these high allocations, there are significant gaps between planning and actual expenditure. Drinking water accounts for 81.5% (Rs 10.69 crore) of the total Rs 13.11 crore spending gap relative to plan, and 94.1% (Rs 1.31 crore) of the total Rs 1.39 crore gap relative to sanctions. Across all social composition groups, drinking water and sanitation are the lowest in spending measured against plan. The spending gap relative to plan for drinking water (Rs 10.69 crore) is distributed across 20 Gram Panchayats, though Kalimela accounts for 29.3% (Rs 3.13 crore) and Boipariguda accounts for 11.8% (Rs 1.26 crore) of that total.

Regarding expenditure records, drinking water has the highest voucher-linked spending across all social composition groups. Along with sanitation, it led in voucher-linked spending in 5 out of 6 fiscal years, with 2025-2026 being the exception.

### T01 - Is spending on track?

- used 13 of 13 findings, 349 words, 16 sentences, 21.8 words per sentence, 40 figures, 38% of the handed figures, 1 tries

As of 2026-09-11, spending analysis across a 20-Gram-Panchayat sample reveals the following patterns regarding spending measured against plan:

**Spending Gaps by Activity Status and Type**
Significant underspending is concentrated in activities that are "Costed" (Rs 51.96 crore below plan), "Activity Approved" (Rs 41.61 crore below plan), and "New/Fresh" works (Rs 34.36 crore below plan). "Activity Approved" represents the lowest spending measured against plan for 18 out of 20 Gram Panchayats, with exceptions in Boipariguda and Laxmipur. Across these three categories, Biswamathpur and Kalimela consistently show high underspending: 
* **Costed:** Biswamathpur (Rs 7.23 crore) and Kalimela (Rs 5.90 crore).
* **Activity Approved:** Biswamathpur (Rs 6.74 crore) and Kalimela (Rs 5.46 crore).
* **New/Fresh:** Biswamathpur (Rs 5.43 crore) and Kalimela (Rs 3.95 crore).

In contrast, "Work Ongoing" shows a smaller gap of Rs 4.24 crore below plan, with the largest amounts in Dutimendi (Rs 56.88 lakh) and Mendarajpur (Rs 37.50 lakh).

**LSDG Theme Performance**
Bargarh and Ganjam districts have the lowest spending measured against plan across six of seven LSDG themes, except for Theme 4 (Water Sufficient Village), where Ganjam and Malkangiri are the lowest.

Key theme-specific gaps include:
* **Theme 6 (Self-sufficient Infrastructure in Village):** Rs 20.13 crore below plan. This is heavily concentrated in records where the scheme is not recorded (Rs 18.51 crore). Among blocks, Sheragada (Rs 3.36 crore) and Rangeilunda (Rs 3.11 crore) show the largest gaps.
* **Theme 4 (Water Sufficient Village):** Rs 13.11 crore below plan, led by Kalimela (Rs 3.34 crore) and Rangeilunda (Rs 1.85 crore).
* **Theme 5 (Clean and Green Village):** Rs 8.62 crore below plan, with Ganjam (Rs 3.17 crore) and Bargarh (Rs 1.82 crore) being the largest.
* **Theme 3 (Child Friendly Village):** Rs 2.67 crore below plan, with Ganjam accounting for Rs 1.71 crore.
* **Theme 8 (Village with Good Governance):** Rs 2.41 crore below plan, led by Bargarh (Rs 84.50 lakh) and Ganjam (Rs 49.35 lakh).

**Rural Housing**
Spending in the Rural housing focus area is Rs 2.23 crore below plan. This gap is almost entirely concentrated in Boipariguda, which accounts for Rs 2.13 crore of the total.

### T02 - How is Chikilli doing?

- used 5 of 8 findings, 314 words, 18 sentences, 17.4 words per sentence, 40 figures, 18% of the handed figures, 2 tries
- place facts used (29 of 65): I1, I2, H3, H4, A1, A3, A5, A6, A7, A2, CT, CT, CT, CT, C, C, C, C, C, A4, F1, F2, E4, E2, E1, E3, E5, G1, G3

Chikilli Gram Panchayat has a reported population of 5,896 and 1,653 households. Its profile reports 1,752 household toilets and 1,752 tap connections for these 1,653 households.

There is a significant gap between planning and execution. The Gram Panchayat planned 640 activities, with a total planned cost of Rs 5.51 crore,, but spending totals Rs 1.39 crore,. This spending represents 25.2% of the planned cost, leaving the Panchayat Rs 4.12 crore below plan,. Of the 640 planned activities, 329 (51.4%) have no cost attached,.

Spending and planning are heavily concentrated in specific areas. Theme 6 - Self-sufficient Infrastructure in Village accounts for Rs 3.27 crore of the planned cost, and Rs 2.61 crore of the total spending deficit. Conversely, zero spending was recorded for Theme 8 - Village with Good Governance, Theme 3 - Child Friendly Village, and Theme 1 - Poverty Free and Enhanced Livelihoods Village. This pattern of zero expenditure also applies to focus areas such as Health (80 activities, Rs 31.80 lakh planned), Women and Child Development (65 activities, Rs 13.51 lakh planned), Land Improvement (12 activities, Rs 14.54 lakh planned), Poverty Alleviation Programme (40 activities, Rs 12.02 lakh planned), and Agriculture (29 activities, Rs 10.00 lakh planned).

Documentation and formal approvals are missing from the records. Nothing has been sanctioned on record, and none of the 640 activities have an administrative approval or a technical approval on file. Additionally, no activities have photo evidence.

Project completion rates are low. No works are marked completed. While 65 works are marked ongoing, 25 works have been abandoned, with Rs 46.72 lakh planned on them. Furthermore, 35 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 70.25 lakh of their Rs 83.53 lakh planned cost spent.

Financial records show the cashbook received Rs 2.35 crore and paid out Rs 2.77 crore, with 50.1% of these payments linked to a planned activity.

### T03 - Where is money planned but not spent?

- used 18 of 20 findings, 393 words, 16 sentences, 24.6 words per sentence, 53 figures, 30% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 2026-09-11, analysis of a 20-Gram-Panchayat sample reveals the following patterns where spending is below plan:

**Administrative and Uncategorised Gaps**
The largest spending gaps are found in administrative and poorly defined categories. Spending for "office internet and computer Not ready" is Rs 27.80 crore below plan, with the largest gaps in Kalimela (Rs 5.90 crore) and Bheden (Rs 5.60 crore). "Uncategorised" assets are also significantly under-spent by Rs 18.60 crore, notably in Sharagada (Rs 3.49 crore) and Boipariguda (Rs 3.13 crore). Several Gram Panchayats show a high concentration of underspending in this "Uncategorised" category, including Andhrua (50.1% or Rs 51.17 lakh), Bheden (37.3% or Rs 2.09 crore), Dutimendi (31.5% or Rs 91.35 lakh), and Barimunda (32.8% or Rs 22.81 lakh).

**LSDG Theme Underspending**
Significant gaps exist across several Localised Sustainable Development Goal (LSDG) themes:
* **Water Sufficient Village (Theme 4):** Spending is Rs 13.11 crore below plan, with Kalimela accounting for 25.5% (Rs 3.34 crore).
* **Child Friendly Village (Theme 3):** Spending is Rs 2.67 crore below plan. This is concentrated in Ganjam district (63.8% or Rs 1.71 crore), Rangeilunda block (50.3% or Rs 1.34 crore), and Biswamathpur GP (38.7% or Rs 1.04 crore).
* **Village with Good Governance (Theme 8):** Spending is Rs 2.41 crore below plan, consisting primarily of Buildings (68.6% or Rs 1.66 crore).

**Asset and Focus Area Specifics**
* **Buildings and Infrastructure:** Spending on Buildings is Rs 6.06 crore below plan, with the largest gaps in Bheden (Rs 91.44 lakh) and Chikilli (Rs 79.87 lakh). Roads are Rs 4.74 crore below plan, with the largest gaps in Govindapur (Rs 87.72 lakh) and Chikilli (Rs 74.02 lakh).
* **Water and Housing:** Water Sources & Structures are net Rs 4.34 crore below plan, with Kalimela as the largest contributor (Rs 1.52 crore below plan). Rural housing is Rs 2.23 crore below plan, almost entirely concentrated in Boipariguda (95.7% or Rs 2.13 crore).
* **Other Assets:** Recreational Facilities are Rs 2.90 crore below plan, with Biswamathpur accounting for 53.6% (Rs 1.55 crore).

**Gram Panchayat and Work Status Highlights**
Boipariguda GP shows a total underspend of Rs 4.75 crore, of which Rural housing accounts for Rs 2.13 crore. Bheden GP is Rs 5.60 crore below plan. Additionally, works marked as "WORK ABANDONED" are Rs 5.64 crore below plan, with the largest gaps in Sharagada (Rs 1.19 crore) and Bheden (Rs 87.81 lakh).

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

- used 5 of 8 findings, 302 words, 17 sentences, 17.8 words per sentence, 51 figures, 46% of the handed figures, 2 tries
- place facts used (18 of 62): A1, A2, A3, A5, A6, A7, E2, E1, E5, E3, E4, A4, D, F1, F2, D, C, C

Barpali block has 1,447 planned activities, the most of 16 blocks, though 1,067 of these (73.7%) have no cost attached. 

Financial execution shows a significant gap between planning and spending. Against a planned cost of Rs 5.49 crore, the block spent Rs 2.64 crore, which is 48.1% of the planned cost. This leaves spending at Rs 2.85 crore below plan. This deficit is concentrated in Bandhpali Gram Panchayat, which accounts for 68.2% (Rs 1.94 crore) of the gap, while Bhatigaon accounts for Rs 90.49 lakh. Over six fiscal years, the largest gaps occurred in 2025-2026 at 28.2% (Rs 80.35 lakh) and 2023-2024 at 22.0% (Rs 62.62 lakh).

Regarding work progress, no works are marked completed. There are 171 ongoing activities, distributed between Bhatigaon (88 activities) and Bandhpali (83 activities). Among these, 76 works planned in 2022-2023 or earlier remain ongoing, with Rs 1.30 crore of their Rs 1.41 crore planned cost spent (92.0%). Additionally, 40 works are marked abandoned with Rs 79.58 lakh planned on them, 19 of which were planned in 2022-2023. Photo evidence has been uploaded for 147 activities (417 uploads).

Administrative records show that Rs 2.96 crore has been sanctioned, with approvals on file from the BDO (111), Sarpanch (50), and Engineer (19). There are 180 administrative approvals and 176 technical approvals on file. Currently, six activities are under approval, all located in Bandhpali. Funding consists of Rs 1.73 crore in tied grants (31.6%) and Rs 3.75 crore in untied grants (68.4%).

Spending is primarily directed toward Theme 6 - Self-sufficient Infrastructure in Village (33.1%, Rs 99.22 lakh) and Theme 4 - Water Sufficient Village (30.6%, Rs 91.57 lakh). Sectoral spending is highest for Drinking Water, with Rs 73.46 lakh spent against Rs 1.72 crore planned, followed by Sanitation, with Rs 45.81 lakh spent against Rs 1.10 crore planned.

### T05 - Which places are behaving differently from the rest?

- used 16 of 20 findings, 358 words, 15 sentences, 23.9 words per sentence, 29 figures, 38% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Several Gram Panchayats show a high concentration of spending gaps relative to their plans. Boipariguda accounts for 95.7% of the under-spending in Rural housing, amounting to Rs 2.13 crore below plan out of a total of Rs 2.23 crore, and 81.8% of the gap in output type Code 103, amounting to Rs 2.23 crore below plan out of Rs 2.73 crore. In ST-majority areas, Kalimela accounts for 86.7% of the gap, with Rs 5.90 crore below plan out of Rs 6.80 crore. For areas far from a bus stop, Biswamathpur accounts for 51.1% of the under-spending, amounting to Rs 7.23 crore below plan out of Rs 14.14 crore. In SC-majority areas, Dutimendi accounts for 53.5% of the under-spending, with Rs 2.90 crore below plan out of Rs 5.43 crore.

Certain Gram Panchayats exhibit spending distributions that differ from the majority of the sample. Chikilli is an exception to the general trend of even spending distribution across fund components, focus areas, output types, and fiscal years. Laxmipur shows uneven spending distributions across type of work and activity status. Boipariguda also shows uneven distribution across activity status for both plan spending and sanction spending.

There are also deviations in which categories record the lowest spending. While most Gram Panchayats record Code 101 as having the lowest spending against plan, Boipariguda records Code 103 as the lowest, and Andhrua, Itipur, and Sharagada record Code 105 as the lowest. Regarding spending against plan across output types, most record Code 101 and Code 105 as lowest, but Boipariguda and Karuabahal record Code 101 and Code 103 as lowest, and Haldikudar records Code 101 and Code 104 as lowest. Similarly, for spending against sanction, most record Code 101 and Code 105 as lowest, while Kalimela and Kalyansinghpur record Code 101 and Code 104 as lowest, and Chikilli shows no clear pattern. 

Additionally, while most record Activity Approved as the lowest for spending against plan, Boipariguda and Laxmipur show no clear pattern, and Itipur shows a different pattern. Finally, most record Maintenance and New/Fresh as lowest for spending against plan, though this is not the case for Haldikudar, Itipur, Karuabahal, and one other Gram Panchayat.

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

- used 1 of 1 findings, 72 words, 4 sentences, 18.0 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Across 16 blocks in the Gram Panchayat Profile - Who Lives There and What They Have, spending is Rs 51.96 crore below plan. This shortfall is distributed across the blocks, with Rangeilunda accounting for the largest portion at 17.5% (Rs 9.11 crore), followed by Kalimela at 11.3% (Rs 5.90 crore). The remaining 14 blocks together account for Rs 36.96 crore below plan. Regarding activity volume, Rangeilunda holds 9.2% of the 12,704 activities.

### T07 - Where does the gap sit?

- used 14 of 15 findings, 298 words, 12 sentences, 24.8 words per sentence, 42 figures, 29% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Spending gaps across the sample are most pronounced in costed activities, which total Rs 51.96 crore below plan, with Rs 37.82 crore of this occurring in the "Near" distance band.

Significant shortfalls are concentrated in specific work types and themes. "New/Fresh" work is Rs 34.36 crore below plan, Output type Code 101 is Rs 30.97 crore below plan, and Uncategorised assets are Rs 18.60 crore below plan. Among LSDG themes, Theme 6 (Self-sufficient Infrastructure) is Rs 20.13 crore below plan, and Theme 4 (Water Sufficient Village) is Rs 13.11 crore below plan. A recurring pattern involves missing scheme data: in Theme 6, Rs 18.51 crore (91.9%) and in Theme 8, Rs 2.20 crore (91.3%) of the spending gap is associated with unrecorded schemes. Within Theme 8, Buildings also account for Rs 1.66 crore (68.6%) of the gap.

Several Gram Panchayats show repeated patterns of spending below plan:
* Biswamathpur accounts for gaps of Rs 7.23 crore in costed activities and the 5,000 to 10,000 population band, Rs 5.43 crore in New/Fresh work, and Rs 5.42 crore in Output type Code 101.
* Kalimela shows gaps of Rs 5.90 crore in costed activities, Rs 3.95 crore in New/Fresh work, Rs 3.94 crore in Output type Code 101, and Rs 3.34 crore in LSDG Theme 4.
* Sharagada records gaps of Rs 4.19 crore in Output type Code 105, Rs 3.49 crore in Uncategorised assets, and Rs 3.36 crore in LSDG Theme 6.
* Boipariguda's spending across focus areas is Rs 4.75 crore below plan, with Rural housing (Rs 2.13 crore ) and Drinking water (Rs 1.26 crore ) as the largest components.

At the district level, Bargarh and Ganjam have the lowest spending measured against plan in 6/7 LSDG themes. In Theme 4, Ganjam and Malkangiri are the lowest.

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

- used 3 of 3 findings, 170 words, 7 sentences, 24.3 words per sentence, 29 figures, 96% of the handed figures, 1 tries

Across the 16 blocks in this sample, total spending is Rs 25.35 crore. The highest expenditure was recorded in Bhubaneswar at Rs 3.33 crore (13.1%), followed by Rangeilunda at Rs 2.73 crore (10.8%), with the remaining 14 blocks accounting for Rs 19.29 crore.

At the district level, spending is distributed as follows:
In Ganjam, total spending across three blocks is Rs 6.00 crore, with Rangeilunda accounting for 45.5% (Rs 2.73 crore), Sheragada for 31.3% (Rs 1.88 crore), and Khallikote for Rs 1.39 crore. In Bargarh, total spending across three blocks is Rs 5.44 crore, with Barpali accounting for 48.4% (Rs 2.64 crore), Bheden for 29.7% (Rs 1.62 crore), and Attabira for Rs 1.19 crore.

In these instances, total spending grew with the volume of work held. For example, Bhubaneswar’s 13.1% of spending corresponds to 10.4% of the 12,704 total activities. Similarly, Rangeilunda’s 45.5% of spending in Ganjam corresponds to 42.7% of the district's 2,723 activities, and Barpali’s 48.4% of spending in Bargarh corresponds to 47.3% of that district's 3,062 activities.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 58 words, 3 sentences, 19.3 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Total spending across the 9 districts is Rs 25.35 crore. This spending is spread across the districts without one standing out: Ganjam accounts for 23.7% (Rs 6.00 crore) and Bargarh accounts for 21.5% (Rs 5.44 crore), while the remaining 7 districts together account for Rs 13.90 crore. In terms of volume, Ganjam holds 21.4% of the 12,704 activities.

### T10 - Who is driving the shortfall?

- used 9 of 9 findings, 239 words, 10 sentences, 23.9 words per sentence, 33 figures, 40% of the handed figures, 2 tries

Spending below plan is most prominent in "Costed" activities, which total Rs 51.96 crore below plan. Among LSDG themes, Theme 6 (Self-sufficient Infrastructure in Village) is Rs 20.13 crore below plan, and Theme 4 (Water Sufficient Village) is Rs 13.11 crore below plan.

Within Theme 6, a significant portion of the shortfall is associated with missing documentation: 4,036 rows carry no sanctioning authority on file, accounting for Rs 18.51 crore below plan, which represents 91.9% of the Rs 20.15 crore moving in total.

While spending measured against plan is generally spread evenly across Gram Panchayats across all LSDG theme values, specific concentrations are present. For Rural housing, Boipariguda accounts for 95.7% of the shortfall, or Rs 2.13 crore below plan, out of a total of Rs 2.23 crore. In "Costed" activities, Biswamathpur (13.9%, Rs 7.23 crore below plan) and Kalimela (11.3%, Rs 5.90 crore below plan) are the largest contributors. Biswamathpur also appears as a notable contributor in Theme 6 at 13.2% (Rs 2.66 crore below plan), in FY 2025-2026 at 10.0% (Rs 1.11 crore below plan), and in FY 2020-2021 at 11.5% (Rs 90.17 lakh below plan).

Spending measured against plan was Rs 7.81 crore below plan in FY 2020-2021 and Rs 11.14 crore below plan in FY 2025-2026.

At the district level, Bargarh and Ganjam are the lowest in spending measured against plan for 6/7 LSDG theme values. For Theme 4, Ganjam and Malkangiri are the lowest.

### T11 - How is tied grant planned split across fiscal years?

- used 1 of 1 findings, 47 words, 3 sentences, 15.7 words per sentence, 7 figures, 88% of the handed figures, 1 tries

Across 6 fiscal years, the total planned Tied Grant is Rs 10.91 crore. The funding is spread evenly across these years, with the largest share occurring in 2021-2022 at 19.3% (Rs 2.11 crore). This particular year accounts for 11.5% of the 960 activities associated with these totals.

### T13 - Tell me about untied grants.

- used 16 of 17 findings, 278 words, 13 sentences, 21.4 words per sentence, 39 figures, 35% of the handed figures, 1 tries

A significant volume of untied grant planning lacks a recorded sanctioning authority. Across the sample, this is evident in FY 2023-2024, where (not recorded) accounts for 85.5% (Rs 16.48 crore), and FY 2025-2026, where it accounts for 79.6% (Rs 8.34 crore). This pattern is also seen in GP Biswamathpur, where 86.9% (Rs 6.73 crore) is (not recorded), and within Theme 6 - Self-sufficient Infrastructure in Village, where 62.6% (Rs 18.84 crore) is (not recorded). In FY 2022-2023, (not recorded) was the largest category at 41.2% (Rs 1.89 crore). Separately, the Sarpanch has the highest untied grant planned across all fiscal years.

Planned untied grants are heavily concentrated in a few Gram Panchayats within specific categories. Boipariguda accounts for 95.7% (Rs 2.13 crore) of planned untied grants for Rural housing and 81.5% (Rs 2.22 crore) within output type Code 103. Sharagada is a primary contributor to uncategorised assets (17.8%, Rs 3.19 crore), Basic Grant (untied) (11.4%, Rs 1.02 crore), and general Untied grants (8.5%, Rs 1.44 crore). In FY 2023-2024, Biswamathpur had the highest planned amount among Gram Panchayats at 26.2% (Rs 5.05 crore).

General patterns in planning show that for 19 out of 20 Gram Panchayats, Code 101 accounts for the majority of untied grant planned, with Boipariguda being the exception. Similarly, Code 101 and Code 105 lead in planned grants for 19 out of 20 Gram Panchayats, except for Haldikudar. Regarding LSDG themes, Theme 6 - Self-sufficient Infrastructure in Village has the highest planned untied grants for 18 out of 20 Gram Panchayats, though Boipariguda (Unmapped LSDG theme) and Kalimela (Theme 4 - Water Sufficient Village) differ. Most planned work is designated for the ALL/ General public.

### T14 - Anything I should be looking at in Ganjam?

- used 6 of 8 findings, 207 words, 12 sentences, 17.2 words per sentence, 27 figures, 36% of the handed figures, 1 tries
- place facts used (11 of 70): A1, A2, A3, A5, A7, A4, G3, E1, E2, E5, E3

Ganjam district has 2,723 planned activities, but 1,768 of these (64.9%) have no cost attached. This lack of costing is most prominent in Sharagada (722 activities) and Mendarajpur (421 activities). The total planned cost is Rs 23.85 crore, while actual spending is Rs 6.00 crore, resulting in a gap of Rs 17.85 crore below plan. This shortfall is heavily concentrated in Theme 6 - Self-sufficient Infrastructure in Village, which is Rs 9.08 crore below plan. By year, the largest gaps occurred in 2023-2024 (Rs 6.44 crore below plan) and 2020-2021 (Rs 4.52 crore below plan).

Regarding financial approvals, Rs 6.30 crore has been sanctioned, with Rs 3.56 crore in Rangeilunda and Rs 2.74 crore in Sheragada, and Rs 0 in Khallikote. Spending remains Rs 1.68 crore below these sanctions, with Sharagada accounting for Rs 85.77 lakh of this difference. Furthermore, only 35.4% of payments are linked to a planned activity.

Project execution shows significant delays and failures. While 399 works are marked ongoing, no works are marked completed. This includes 183 works planned in 2022-2023 or earlier that are still marked ongoing. Additionally, 66 works have been abandoned, representing a planned cost of Rs 1.91 crore, with Rs 1.19 crore of those abandoned works concentrated in Sharagada.

### T15 - What is the position on abandoned works?

- used 19 of 20 findings, 374 words, 15 sentences, 24.9 words per sentence, 63 figures, 44% of the handed figures, 1 tries

Across the sample, "New/Fresh" works saw the highest number of abandoned activities in 5 out of 6 fiscal years, with Maintenance being the exception in 2022-2023. Similarly, Code 101 recorded the highest abandoned activities in 5 out of 6 fiscal years and across 8 out of 9 districts, excluding Koraput. Code 101 also accounts for the majority of planned money on abandoned works in 17 out of 20 Gram Panchayats, except for Andhrua, Boipariguda, and Laxmipur. In terms of focus areas, Sanitation had the highest abandoned activities in 7 out of 9 districts, excluding Koraput and Kandhamal.

Planned money on abandoned works is most significant in "New/Fresh" works at Rs 3.07 crore (11,047 activities), followed by Maintenance works at Rs 2.56 crore (1,207 activities). Within LSDG themes, "Self-sufficient Infrastructure in Village" (Theme 6) totals Rs 2.30 crore (4,693 activities) and "Clean and Green Village" (Theme 5) totals Rs 1.87 crore (2,127 activities). Totals are lower for "Village with Good Governance" (Theme 8) at Rs 42.00 lakh (1,748 activities) and "Child Friendly Village" (Theme 3) at Rs 11.40 lakh.

Specific districts and Gram Panchayats show high concentrations of these totals. Bargarh has the highest planned money on abandoned works across all LSDG themes and accounts for 59.2% (Rs 6.75 lakh) of the total in Theme 3 and 55.0% (Rs 23.11 lakh) in Theme 8. Sharagada holds the largest share of planned money on abandoned works for Maintenance (Rs 1.10 crore / 43.1%), Theme 6 (Rs 77.65 lakh / 33.8%), and "Maintenance of community system" (Rs 56.07 lakh / 63.9%). Bheden has the largest shares in "New/Fresh" works (Rs 72.52 lakh / 23.6%), Theme 5 (Rs 32.54 lakh / 17.4%), and Roads (Rs 15.82 lakh / 30.5%).

Regarding administrative records, planned money for abandoned works under the "WORK ABANDONED" status is Rs 5.85 crore (420 activities), while the "WORK ONGOING" status records Rs 25.45 lakh (2,110 activities). In Theme 8, 69.3% (Rs 29.11 lakh) of planned money on abandoned works has no recorded sanctioning authority. Where the Sarpanch is the sanctioning authority, the total is Rs 80.44 lakh (1,319 activities), with Sharagada accounting for 83.4% (Rs 67.09 lakh). For Theme 8, 63.6% (Rs 26.72 lakh) of the planned money is concentrated in the 2021-2022 fiscal year.

### TWO-01 - Compare Kalimela and Bheden

- used 1 of 8 findings, 133 words, 8 sentences, 16.6 words per sentence, 18 figures, 23% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A4, A5, A6, A7, A3, A4, A5, A6, A7

Kalimela and Bheden blocks show similar patterns of high planning volume coupled with low expenditure. Kalimela has 852 planned activities and a population of 10,681, while Bheden has 838 planned activities and a population of 9,005. In both blocks, a significant number of activities lack attached costs: 392 (46.0%) in Kalimela and 466 (55.6%) in Bheden.

Financial execution in both blocks lags significantly behind planning. Kalimela’s planned cost is Rs 7.65 crore, but only Rs 2.08 crore has been sanctioned and Rs 1.76 crore spent. This spending represents 23.0% of the planned cost, leaving Kalimela Rs 5.90 crore below plan. Similarly, Bheden’s planned cost is Rs 7.22 crore, with Rs 1.76 crore sanctioned and Rs 1.62 crore spent. Bheden’s spending is 22.4% of its planned cost, leaving it Rs 5.60 crore below plan.

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 260 words, 12 sentences, 21.7 words per sentence, 33 figures, 74% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A3, A2, A1, A3, A2, A5, A6, A7, A5, A6, A7, A4, A4

Chikilli Gram Panchayat has 640 planned activities with a planned cost of Rs 5.51 crore, though 329 (51.4%) of these have no cost attached. Hirlipali Gram Panchayat has more planned activities at 777, but a lower planned cost of Rs 2.46 crore, with 563 (72.5%) of its activities having no cost attached.

Execution levels differ between the two. Chikilli spent Rs 1.39 crore, which is 25.2% of its planned cost and Rs 4.12 crore below plan. Hirlipali spent Rs 1.19 crore, representing 48.3% of its planned cost and Rs 1.27 crore below plan.

There are significant differences in formal sanctions and approvals. Hirlipali has Rs 1.25 crore sanctioned for activities with an approval on file. In contrast, Chikilli has nothing sanctioned on record, and across all fiscal years, it has the lowest sanctioned amount and the lowest proposed cost at sanction among Gram Panchayats. Furthermore, in 5/6 fiscal years, Chikilli has the lowest number of activities with administrative approval and technical approval.

Regarding spending distribution, Chikilli's general component totals Rs 1.63 crore, led by Theme 6 - Self-sufficient Infrastructure in Village at 46.9% (Rs 76.32 lakh) and Theme 5 - Clean and Green Village at 19.2% (Rs 31.28 lakh). Hirlipali's general component totals Rs 1.30 crore, led by Theme 6 - Self-sufficient Infrastructure in Village at 33.7% (Rs 43.89 lakh) and Theme 4 - Water Sufficient Village at 32.0% (Rs 41.67 lakh).

Finally, Chikilli exhibits a funding pattern not seen in 19/20 other Gram Panchayats: its spending measured against plan and sanction is not evenly spread across fund component values.

### TWO-03 - Compare Khordha and Cuttack districts

- used 6 of 8 findings, 193 words, 8 sentences, 24.1 words per sentence, 22 figures, 28% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A4, A5, A6, A7, A2, A1, A3, A4, A5, A6, A7, A2

Khordha district has 1,316 planned activities with a planned cost of Rs 5.95 crore, of which Rs 4.06 crore has been sanctioned for activities with an approval on file. Its spending totals Rs 3.33 crore, which is 55.9% of the planned cost and Rs 2.63 crore below plan. In Khordha, 546 activities (41.5%) have no cost attached. These totals are spread across three Gram Panchayats—Andhrua, Barimunda, and Itipur—with Andhrua accounting for the largest share of spending (Rs 1.49 crore ), planned costs (Rs 2.51 crore ), and spending below plan (Rs 1.02 crore ).

Cuttack district has 1,104 planned activities with a planned cost of Rs 5.35 crore, of which Rs 2.33 crore has been sanctioned for activities with an approval on file. Its spending totals Rs 2.17 crore, which is 40.5% of the planned cost and Rs 3.18 crore below plan. In Cuttack, 465 activities (42.1%) have no cost attached. These figures are divided between two Gram Panchayats: Dadhapatna, which has the largest share of spending (Rs 1.24 crore ), and Govindapur, which has the highest planned cost (Rs 3.00 crore ) and the largest amount below plan (Rs 2.07 crore ).

### VAG-02 - What should I raise at the next review meeting?

- used 15 of 16 findings, 361 words, 14 sentences, 25.8 words per sentence, 46 figures, 44% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

For the next review meeting, the following patterns in spending and record-keeping warrant attention:

**High-Value Spending Gaps and Data Missingness**
Significant spending gaps are evident in Theme 6 (Self-sufficient Infrastructure in Village), where spending is Rs 20.13 crore below plan. This theme has the highest untied grant planned across 18 of 20 Gram Panchayats, yet 91.9% of the spending below plan (Rs 18.51 crore) is associated with records where the scheme is not recorded. Within this theme, the gap is spread across blocks, with Sheragada (16.7%, Rs 3.36 crore) and Rangeilunda (15.4%, Rs 3.11 crore) being the highest, and focuses heavily on the Maintenance of community system (35.4%, Rs 7.12 crore). Similarly, in Gram Panchayat Sharagada, Maintenance of community system accounts for 59.3% (Rs 2.74 crore) of a total Rs 4.63 crore spending gap.

In Theme 8 (Village with Good Governance), spending is Rs 2.41 crore below plan. This is highly concentrated in records where the sanctioning authority is not recorded (91.3%, Rs 2.20 crore). The gap is further concentrated in Public Works (87.1%, Rs 2.10 crore) and Buildings (68.6%, Rs 1.66 crore).

**Regional and Theme-Specific Concentrations**
Spending gaps are concentrated in specific districts and blocks across several themes:
* **Rangeilunda Block:** This block accounts for 50.3% (Rs 1.34 crore) of the Rs 2.67 crore spending gap in Theme 3 (Child Friendly Village) and 27.4% (Rs 2.36 crore) of the Rs 8.62 crore gap in Theme 5 (Clean and Green Village).
* **Ganjam District:** Ganjam accounts for 63.8% (Rs 1.71 crore) of the spending gap in Theme 3.
* **Boipariguda:** In the Rural housing focus area, Boipariguda accounts for 95.7% (Rs 2.13 crore) of the Rs 2.23 crore spending gap.
* **Theme 4 (Water Sufficient Village):** Spending is Rs 13.11 crore below plan, with the largest gaps in Kalimela (25.5%, Rs 3.34 crore) and Boipariguda (10.1%, Rs 1.32 crore).

**General Trends**
Across 6 of 7 LSDG themes, Bargarh and Ganjam are the districts lowest in spending measured against plan. The exception is Theme 4, where Ganjam and Malkangiri are the lowest. Additionally, across all social composition groups, Drinking water and Sanitation are the focus areas lowest in spending measured against plan.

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

- used 10 of 10 findings, 371 words, 15 sentences, 24.7 words per sentence, 46 figures, 51% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the sampled Gram Panchayats, the most significant underspending relative to plan occurs in the category of office internet and computer Not ready at Rs 27.80 crore and within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village at Rs 20.13 crore. Other notable gaps include distance to a bus stop Far (Rs 14.14 crore ), LSDG theme Theme 4 - Water Sufficient Village (Rs 13.11 crore ), and LSDG theme Theme 5 - Clean and Green Village (Rs 8.62 crore ). Lower amounts of underspending were recorded for LSDG theme Theme 3 - Child Friendly Village (Rs 2.67 crore ) and Rural housing (Rs 2.23 crore ).

In some categories, underspending is highly concentrated. For Rural housing, Boipariguda accounts for Rs 2.13 crore (95.7%) of the total underspending. In the category of distance to a bus stop Far, Biswamathpur accounts for Rs 7.23 crore (51.1%), while Rangeilunda accounts for Rs 1.34 crore (50.3%) of the underspending in LSDG theme Theme 3 - Child Friendly Village.

Conversely, underspending is more widely spread across other areas. In LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, the largest gaps are in Sharagada at Rs 3.36 crore (16.7%) and either Biswamathpur at Rs 2.66 crore (13.2%) or Rangeilunda at Rs 3.11 crore (15.4%). For office internet and computer Not ready, the largest underspending is in Kalimela at Rs 5.90 crore (21.2%) and Bheden at Rs 5.60 crore (20.1%). In LSDG theme Theme 4 - Water Sufficient Village, the largest gap is in Kalimela at Rs 3.34 crore (25.5%). For LSDG theme Theme 5 - Clean and Green Village, the largest gaps are in Rangeilunda at Rs 2.36 crore (27.4%) and Bheden at Rs 93.73 lakh (10.9%).

Regarding abandoned works, LSDG theme Theme 8 - Village with Good Governance has Rs 42.00 lakh in planned money on abandoned works. This is spread across Gram Panchayats, with the largest amounts in Kalyansinghpur at Rs 11.89 lakh (28.3%) and Bheden at Rs 11.83 lakh (28.2%).

At the district level, Bargarh and Ganjam have the lowest spending measured against plan across 6/7 LSDG theme values. However, for LSDG theme Theme 4 - Water Sufficient Village, the lowest spending measured against plan is found in Ganjam and Malkangiri.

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

- used 10 of 10 findings, 227 words, 12 sentences, 18.9 words per sentence, 58 figures, 74% of the handed figures, 2 tries

Cashbook money paid out displays a seasonal pattern (PERIOD_12) over calendar month across most population size bands (3/4), except for those with 10,000 people and above. This seasonal pattern (PERIOD_12) is also observed across most time unit (month, quarter or fiscal year) values (2/3), though not within the fiscal year.

Spending records show significant concentrations at the end of fiscal years. For fiscal year 2020-2021, the largest spending occurred in 2021-02 at 50.9% (Rs 21.59 lakh) and 2021-03 at 33.2% (Rs 14.08 lakh). In fiscal year 2023-2024, the highest spending was in 2024-02 at 15.3% (Rs 55.84 lakh) and 2024-03 at 10.6% (Rs 38.88 lakh). Across the sample, total spending linked to a planned activity of Rs 24.00 crore peaked in 2025-03 at 4.4% (Rs 1.05 crore) and 2026-03 at 4.2% (Rs 99.60 lakh). These months, 2025-03 and 2026-03, are outliers across most measures (6/9).

Similar patterns are evident in quarterly data. Total spending linked to a planned activity (Rs 24.00 crore) was highest in 2026-Q1 at 8.3% (Rs 1.99 crore) and 2025-Q1 at 8.0% (Rs 1.92 crore). This corresponds with an outlier at 2026-Q1 observed across most measures (8/9). Within Gram Panchayat Andhrua, spending linked to a planned activity (Rs 1.49 crore) peaked in 2026-Q1 at 18.8% (Rs 27.88 lakh) and 2025-Q1 at 17.6% (Rs 26.11 lakh). Additionally, most measures (5/9) show an outlier at 2021-Q1.

### VAG-06 - Anything worth my attention this quarter?

- used 11 of 11 findings, 290 words, 13 sentences, 22.3 words per sentence, 46 figures, 52% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Significant spending gaps relative to plans are evident across several themes and districts. The largest shortfall is in Theme 6 (Self-sufficient Infrastructure), which is Rs 20.13 crore below plan, with the highest gaps in Sheragada (Rs 3.36 crore below plan, 16.7%) and Rangeilunda (Rs 3.11 crore below plan, 15.4%). Theme 5 (Clean and Green Village) is Rs 8.62 crore below plan, with Biswamathpur accounting for 25.0% (Rs 2.15 crore below plan). In Theme 3 (Child Friendly Village), Ganjam accounts for 63.8% (Rs 1.71 crore below plan) of the total Rs 2.67 crore shortfall.

Boipariguda Gram Panchayat shows a total spending gap of Rs 4.75 crore. Within this GP, Rural housing is the largest gap at 44.9% (Rs 2.13 crore below plan). This accounts for 95.7% (Rs 2.13 crore below plan) of the total Rs 2.23 crore shortfall for Rural housing across all 20 Gram Panchayats.

In Theme 8 (Village with Good Governance), spending is Rs 2.41 crore below plan. This is concentrated in Buildings, which accounts for 68.6% (Rs 1.66 crore below plan), and is linked to records where the sanctioning authority is "not recorded" (Rs 2.20 crore below plan, 91.3%).

District-level performance varies; Bargarh and Ganjam have the lowest spending measured against plan across 6/7 LSDG themes, except for Theme 4, where Ganjam and Malkangiri are lowest. While spending linked to planned activity is increasing over calendar quarters in 6/9 districts, Bargarh, Koraput, and Cuttack are exceptions.

Regarding overall financial flows, total spending linked to planned activity is Rs 24.00 crore across 24 calendar quarters, with 2026-Q1 (Rs 1.99 crore, 8.3%) and 2025-Q1 (Rs 1.92 crore, 8.0%) being the largest. 2026-Q1 is also an outlier (above) in 8/9 measures, though this does not include spending linked to planned activity.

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
