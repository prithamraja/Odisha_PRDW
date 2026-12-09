# Writer test: gemma

Run 2026-12-09T16:18:07 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | google/gemma-4-31b-it |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 1 |
| Answers lost (plain sentences shown instead) | 2 (2 on 1_ids_known, 1 on 2_numerals_cited) |
| Passed on the first try | 1 |
| Writer calls | 5 |
| Seconds per answer, middle | 13.9 |
| Findings used, of those handed (middle) | 4 of 6 |
| Words per answer, middle | 206 |
| Words per answer, most | 206 |
| Sentences per answer, middle | 10 |
| Words per sentence, middle | 20.6 |
| Sentences over 25 words | 10% |
| Figures per answer, middle | 27 |
| Figures per sentence, middle | 2.7 |
| Sentences with more than 2 figures | 50% |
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

- used 0 of 8 findings, 259 words, 15 sentences, 17.3 words per sentence, 31 figures, 23% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (17 of 61): A1, A3, A7, A5, A6, A2, A4, F1, C, C, C, C, E1, E3, E5, G1, G3

Kalimela block has 852 planned activities, with a planned cost of Rs 7.65 crore. This is the 2nd highest planned cost of 16 blocks. However, spending is Rs 5.90 crore below plan, with a total expenditure of Rs 1.76 crore on planned activities. Spending is 23.0% of the planned cost, which is the 4th lowest of 16 blocks.

There are significant gaps in planning and documentation. 392 activities (46.0%) have no cost attached. Additionally, a large portion of the planned cost (Rs 5.57 crore) and expected beneficiaries (6,665 people) have no fund component recorded on file. While Rs 2.08 crore has been sanctioned for activities with an approval on file, only 168 of the 852 activities (19.7%) have an administrative approval on file.

Spending and planning are heavily concentrated in specific areas. Drinking water is a primary focus, with Rs 3.74 crore planned and Rs 60.98 lakh spent. Other areas show little to no progress; for example, nothing has been spent on planned activities for land improvement (Rs 73.95 lakh planned), poverty alleviation programmes (Rs 37.09 lakh planned), or social welfare (Rs 68,500 planned).

Work execution patterns show a high volume of ongoing or stalled projects. There are 154 works marked ongoing and 22 works marked abandoned, 21 of which were planned in 2024-2025. Furthermore, 55 works planned in 2022-2023 or earlier remain marked as ongoing.

Financial records indicate a disconnect between payments and planning; the cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, but only 33.3% of payments are linked to a planned activity.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is Rs 5.90 crore below plan.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- 392 of them (46.0%) have no cost attached.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Social welfare: 20 activities and Rs 68,500 planned, with nothing spent.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2024-2025 at 39.2% (Rs 3.00 crore), then 2023-2024 at 34.2% (Rs 2.62 crore). The remaining 4 together account for Rs 2.04 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, expected beneficiaries totals 8,820 people across 6 fund component values. It is concentrated: (not recorded) accounts for 75.6% of it (6,665 people). The remaining 5 together account for 2,155 people. 684 rows carry no fund component on file; they are counted here as (not recorded) and account for 6,665 people.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 4 who the work is for values. It is concentrated: ALL/ General public accounts for 67.0% of it (571 activities). The remaining 3 together account for 281 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, sanctioned amount totals Rs 2.08 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 4 - Water Sufficient Village at 37.2% (Rs 77.25 lakh), then Theme 6 - Self-sufficient Infrastructure in Village at 28.9% (Rs 60.08 lakh). The remaining 5 together account for Rs 70.51 lakh. For size: Theme 4 - Water Sufficient Village holds 20.4% of the 852 activities behind these totals, against 37.2% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, untied grant planned totals Rs 6.73 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 48.7% (Rs 3.28 crore), then Land improvement at 11.0% (Rs 73.95 lakh). The remaining 22 together account for Rs 2.71 crore. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 48.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 2 costed or costless values. It is spread across them without one standing out: the largest is Costed at 54.0% (460 activities), then Costless at 46.0% (392 activities).
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, spending, general component totals Rs 2.07 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 34.3% (Rs 70.85 lakh), then Sanitation at 20.0% (Rs 41.40 lakh). The remaining 22 together account for Rs 94.29 lakh. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 34.3% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 6 fund component values. It is concentrated: (not recorded) accounts for 72.7% of it (Rs 5.57 crore). The remaining 5 together account for Rs 2.09 crore. 684 rows carry no fund component on file; they are counted here as (not recorded) and account for Rs 5.57 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T03 - Where is money planned but not spent?

- used 17 of 20 findings, 318 words, 16 sentences, 19.9 words per sentence, 33 figures, 17% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20-Gram Panchayat sample, significant underspending is concentrated in specific asset categories, themes, and locations.

**Key Asset and Theme Patterns**
The largest volume of underspending occurs in "New/Fresh" works, which are Rs 34.36 crore below plan. This is followed by "Uncategorised" assets at Rs 18.60 crore below plan. In terms of LSDG themes, "Theme 4 - Water Sufficient Village" shows the most significant gap, totaling Rs 13.11 crore below plan. 

Other notable gaps include:
* **Buildings:** Spending is Rs 6.06 crore below plan, contributing to 68.6% (Rs 1.66 crore) of the underspending within "Theme 8 - Village with Good Governance".
* **Roads:** Spending is Rs 4.74 crore below plan.
* **Water Sources & Structures:** Spending nets to Rs 4.34 crore below plan.
* **Recreational Facilities:** Spending is Rs 2.90 crore below plan.
* **Child Friendly Village (Theme 3):** Spending is Rs 2.67 crore below plan.

**Gram Panchayat Specifics**
Several Gram Panchayats show high levels of underspending across multiple categories:

* **Boipariguda:** Total spending is Rs 4.75 crore below plan. This includes Rs 2.13 crore below plan in Rural housing, which accounts for 95.7% of the total underspending for Rural housing across all 20 Gram Panchayats.
* **Biswamathpur:** Total spending is Rs 7.23 crore below plan. It accounts for 53.6% (Rs 1.55 crore) of the underspending in Recreational Facilities and 38.7% (Rs 1.04 crore) of the underspending in "Theme 3 - Child Friendly Village".
* **Bheden:** Total spending is Rs 5.60 crore below plan.
* **Kalimela:** This Panchayat is a primary contributor to the gap in "Theme 4 - Water Sufficient Village," accounting for 25.5% (Rs 3.34 crore) of that theme's underspending, and is the largest single contributor to the deficit in Water Sources & Structures at Rs 1.52 crore below plan.

Other notable underspending totals include Dutimendi (Rs 2.90 crore ), Bandhpali (Rs 1.94 crore ), Mendarajpur (Rs 1.88 crore ), and Andhrua (Rs 1.02 crore ).

What the officer sees instead:

```
- Within focus area Rural housing, spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats. It is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan). The remaining 19 together account for Rs 9.50 lakh below plan. For size: Boipariguda holds 2.0% of the 305 activities behind these totals, against 95.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Boipariguda is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, spending measured against plan totals Rs 2.41 crore below plan across 5 asset category values. It is concentrated: Buildings accounts for 68.6% of it (Rs 1.66 crore below plan). The remaining 4 together account for Rs 75.69 lakh below plan. For size: Buildings holds 7.2% of the 1,748 activities behind these totals, against 68.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 37.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, spending measured against plan totals Rs 2.67 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 38.7% (Rs 1.04 crore below plan), then Bheden at 13.1% (Rs 35.09 lakh below plan). The remaining 18 together account for Rs 1.29 crore below plan. For size: Biswamathpur holds 7.3% of the 1,041 activities behind these totals, against 38.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 6.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Uncategorised, spending measured against plan totals Rs 18.60 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 18.7% (Rs 3.49 crore below plan), then Boipariguda at 16.8% (Rs 3.13 crore below plan). The remaining 18 together account for Rs 11.98 crore below plan. For size: Sharagada holds 9.5% of the 8,439 activities behind these totals, against 18.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 1.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Buildings, spending measured against plan totals Rs 6.06 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 15.1% (Rs 91.44 lakh below plan), then Chikilli at 13.2% (Rs 79.87 lakh below plan). The remaining 18 together account for Rs 4.34 crore below plan. For size: Bheden holds 5.8% of the 701 activities behind these totals, against 15.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bheden is 18.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Boipariguda, spending measured against plan totals Rs 4.75 crore below plan across 22 focus area values. It is spread across them without one standing out: the largest is Rural housing at 44.9% (Rs 2.13 crore below plan), then Drinking water at 26.5% (Rs 1.26 crore below plan). The remaining 20 together account for Rs 1.35 crore below plan. For size: Rural housing holds 0.9% of the 647 activities behind these totals, against 44.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Rural housing is 0.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Barimunda, spending measured against plan totals Rs 69.45 lakh below plan across 21 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 32.8% (Rs 22.81 lakh below plan), then Roads, Bridges & Culverts at 12.5% (Rs 8.66 lakh below plan). The remaining 19 together account for Rs 37.98 lakh below plan. For size: Uncategorised holds 52.9% of the 429 activities behind these totals, against 32.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 46.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Bandhpali, spending measured against plan totals Rs 1.94 crore below plan across 21 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 17.9% (Rs 34.71 lakh below plan), then Water Sources & Structures at 16.8% (Rs 32.65 lakh below plan). The remaining 19 together account for Rs 1.27 crore below plan. For size: Uncategorised holds 79.1% of the 729 activities behind these totals, against 17.9% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 11.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Recreational Facilities, spending measured against plan totals Rs 2.90 crore below plan across 20 Gram Panchayats. It is concentrated: Biswamathpur accounts for 53.6% of it (Rs 1.55 crore below plan). The remaining 19 together account for Rs 1.35 crore below plan. For size: Biswamathpur holds 12.2% of the 139 activities behind these totals, against 53.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 7.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within focus area Roads, spending measured against plan totals Rs 4.74 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 18.5% (Rs 87.72 lakh below plan), then Chikilli at 15.6% (Rs 74.02 lakh below plan). The remaining 18 together account for Rs 3.12 crore below plan. For size: Govindapur holds 8.6% of the 339 activities behind these totals, against 18.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Govindapur is 18.2%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Dutimendi, spending measured against plan totals Rs 2.90 crore below plan across 18 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 31.5% (Rs 91.35 lakh below plan), then Water Sources & Structures at 14.1% (Rs 41.00 lakh below plan). The remaining 16 together account for Rs 1.58 crore below plan. For size: Uncategorised holds 53.2% of the 573 activities behind these totals, against 31.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 0.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Andhrua, spending measured against plan totals Rs 1.02 crore below plan across 21 asset category values. It is concentrated: Uncategorised accounts for 50.1% of it (Rs 51.17 lakh below plan). The remaining 20 together account for Rs 50.88 lakh below plan. For size: Uncategorised holds 58.2% of the 493 activities behind these totals, against 50.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 17.0%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Mendarajpur, spending measured against plan totals Rs 1.88 crore below plan across 21 asset category values. It is spread across them without one standing out: the largest is Buildings at 16.5% (Rs 31.04 lakh below plan), then Irrigation Sources at 16.0% (Rs 30.00 lakh below plan). The remaining 19 together account for Rs 1.27 crore below plan. For size: Buildings holds 5.9% of the 623 activities behind these totals, against 16.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Buildings is 54.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Bheden, spending measured against plan totals Rs 5.60 crore below plan across 24 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 37.3% (Rs 2.09 crore below plan), then Buildings at 16.3% (Rs 91.44 lakh below plan). The remaining 22 together account for Rs 2.59 crore below plan. For size: Uncategorised holds 69.9% of the 838 activities behind these totals, against 37.3% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 3.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Biswamathpur, spending measured against plan totals Rs 7.23 crore below plan across 21 asset category values. It is spread across them without one standing out: the largest is Uncategorised at 23.6% (Rs 1.70 crore below plan), then Recreational Facilities at 21.5% (Rs 1.55 crore below plan). The remaining 19 together account for Rs 3.97 crore below plan. For size: Uncategorised holds 62.2% of the 540 activities behind these totals, against 23.6% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Uncategorised is 2.6%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Haldikudar, spending measured against plan totals Rs 90.62 lakh below plan across 21 asset category values. It is spread across them without one standing out: the largest is Water Sources & Structures at 24.1% (Rs 21.81 lakh below plan), then Uncategorised at 12.4% (Rs 11.23 lakh below plan). The remaining 19 together account for Rs 57.58 lakh below plan. For size: Water Sources & Structures holds 3.1% of the 582 activities behind these totals, against 24.1% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Water Sources & Structures is 23.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within asset category Water Sources & Structures, spending measured against plan nets to Rs 4.34 crore below plan across 20 Gram Panchayats. This measure is signed: a positive figure is spending above plan and a negative figure is spending below plan. The parts run in both directions, so this net figure is not a size: 1 of them add Rs 2.32 lakh and 19 subtract Rs 4.36 crore. The largest single contribution is Kalimela at Rs 1.52 crore below plan, which is 34.7% of the Rs 4.39 crore moving in total. For size: Kalimela holds 20.3% of the 449 activities behind these totals, against 34.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.8%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work Unknown, spending measured against plan totals Rs 1.55 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bheden at 19.7% (Rs 30.51 lakh below plan), then Boipariguda at 15.4% (Rs 23.88 lakh below plan). The remaining 18 together account for Rs 1.00 crore below plan. For size: Bheden holds 7.5% of the 346 activities behind these totals, against 19.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Bheden is 18.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, spending measured against plan totals Rs 13.11 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 25.5% (Rs 3.34 crore below plan), then Boipariguda at 10.1% (Rs 1.32 crore below plan). The remaining 18 together account for Rs 8.45 crore below plan. For size: Kalimela holds 11.0% of the 1,575 activities behind these totals, against 25.5% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Kalimela is 16.3%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within type of work New/Fresh, spending measured against plan totals Rs 34.36 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 15.8% (Rs 5.43 crore below plan), then Kalimela at 11.5% (Rs 3.95 crore below plan). The remaining 18 together account for Rs 24.98 crore below plan. For size: Biswamathpur holds 4.4% of the 11,047 activities behind these totals, against 15.8% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Biswamathpur is 17.9%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### TWO-03 - Compare Khordha and Cuttack districts

- used 4 of 6 findings, 206 words, 10 sentences, 20.6 words per sentence, 27 figures, 54% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A2, A5, A6, A7, A1, A3, A2, A5, A6, A7, A4, A4

Khordha district has 1,316 planned activities, with a planned cost of Rs 5.95 crore. Of these activities, 546 (41.5%) have no cost attached. The district has spent Rs 3.33 crore on planned activities, which is 55.9% of the planned cost and Rs 2.63 crore below plan. Across the 3 Gram Panchayats in the sample, spending is distributed among Andhrua (Rs 1.49 crore), Barimunda (Rs 1.08 crore), and Itipur (Rs 76.58 lakh). The shortfall against plan is led by Andhrua at Rs 1.02 crore, followed by Itipur at Rs 90.99 lakh and Barimunda at Rs 69.45 lakh.

Cuttack district has 1,104 planned activities with a planned cost of Rs 5.35 crore. Similar to Khordha, a high proportion of activities (42.1%) have no cost attached. Spending totals Rs 2.17 crore, representing 40.5% of the planned cost and leaving a gap of Rs 3.18 crore below plan. In the 2 Gram Panchayats sampled, spending is divided between Dadhapatna (Rs 1.24 crore) and Govindapur (Rs 92.85 lakh), while the shortfall against plan is highest in Govindapur at Rs 2.07 crore, compared to Rs 1.10 crore in Dadhapatna.

In terms of sanctions, Khordha has Rs 4.06 crore sanctioned for activities with approval on file, while Cuttack has Rs 2.33 crore sanctioned.
