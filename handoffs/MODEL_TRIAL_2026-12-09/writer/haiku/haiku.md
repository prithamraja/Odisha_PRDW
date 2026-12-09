# Writer test: haiku

Run 2026-12-09T16:18:40 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | anthropic/claude-haiku-5.5 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 1 |
| Answers lost (plain sentences shown instead) | 2 (2 on 2_numerals_cited) |
| Passed on the first try | 0 |
| Writer calls | 6 |
| Seconds per answer, middle | 42.4 |
| Findings used, of those handed (middle) | 8 of 8 |
| Words per answer, middle | 408 |
| Words per answer, most | 408 |
| Sentences per answer, middle | 24 |
| Words per sentence, middle | 17.0 |
| Sentences over 25 words | 12% |
| Figures per answer, middle | 63 |
| Figures per sentence, middle | 2.6 |
| Sentences with more than 2 figures | 50% |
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

### L06 - What should I know about Kalimela?

- used 5 of 8 findings, 566 words, 40 sentences, 14.2 words per sentence, 82 figures, 33% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (32 of 61): A1, A3, I4, J, A7, A4, B, B, B, B, B, B, A2, F1, F2, D, DS, DS, DS, D, G1, G3, E1, E5, E2, E3, E4, C, C, C, C, H2

Kalimela is one of the larger blocks in the sample. It has 852 planned activities, the 5th most of 16 blocks, and the block's planned cost of Rs 7.65 crore is the 2nd highest. It has one Gram Panchayat in the data, and that Gram Panchayat's figures match the block's. The main question for review is how little of the plan has been spent. The block spent Rs 1.76 crore, which is 23.0% of the plan, and Rs 5.90 crore is below plan. Rs 2.08 crore has been sanctioned for activities with an approval on file.

Spending has moved unevenly across years. In 2021-2022, 51.5% of the plan was spent, and in 2022-2023 the figure was 80.6%. In 2023-2024 only 11.1% was spent, and in 2024-2025 it was 10.5%. The 2025-2026 figure is 19.1%. The 2020-2021 figure was 93.6%. The later years carry much of the planned value. In 2023-2024 there were 335 activities, 196 of them with no cost.

Many records lack the information needed to check them. 392 of the 852 activities, or 46.0%, have no cost attached. Only 168 activities, or 19.7%, have an administrative approval on file, and the same 168 have a technical approval on file. An activity with no approval on file is not known to be unapproved, because the record may simply be missing. Approvals on file were given by the BDO (91), the Sarpanch (72), an Engineer (3), and others (2). Sanctions came from the XV Finance Commission (125 approvals, Rs 1.39 crore), the 5th State Finance Commission (41 approvals, Rs 66.21 lakh), and own funds (2 approvals, Rs 2.74 lakh). Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%). The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out. Only 33.3% of payments are linked to a planned activity, the 6th lowest of 16 blocks.

Work status also needs checking. 154 works are marked ongoing, the 5th most of 16 blocks. Of these, 55 works planned in 2022-2023 or earlier are still marked ongoing, and Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent, or 86.0%. Only 13 works are marked completed, out of 17 in the whole sample. 22 works are marked abandoned, with Rs 2.72 lakh planned on them, and 21 of these were planned in 2024-2025. Photo evidence covers 129 activities, with 553 uploads.

Spending is concentrated in a few areas. Drinking water has 166 activities, Rs 3.74 crore planned, and Rs 60.98 lakh spent. Drinking water holds 48.8% of planned cost. Several categories show planned amounts with nothing spent, including Land improvement (Rs 73.95 lakh planned), Poverty alleviation programme (Rs 37.09 lakh planned), and Social welfare (Rs 68,500 planned). Under the LSDG themes, 49 activities with a planned cost of Rs 34.90 lakh have no theme mapped. Public Works accounts for 100.0% of general-component spending.

Many planning records also lack classification. 684 rows carry no fund component and are counted as "not recorded," which is 80.3% of activities. 684 rows carry no scheme on file, and these account for Rs 5.57 crore, or 72.7% of planned cost. Uncategorised asset entries account for 57.5% of activities. Any review of Kalimela should begin with these gaps. Missing cost, approval, scheme, and theme fields limit what the records can show, so the figures above describe the recorded entries only.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Kalimela block has 1 Gram Panchayat in the data.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Spending is Rs 5.90 crore below plan.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- In 2021-2022: 32 activities, Rs 64.43 lakh planned, Rs 33.21 lakh spent, 51.5% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- 392 of them (46.0%) have no cost attached.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 41 approvals, Rs 66.21 lakh sanctioned.
- Own Funds: 2 approvals, Rs 2.74 lakh sanctioned.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Social welfare: 20 activities and Rs 68,500 planned, with nothing spent.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.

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

### T03 - Where is money planned but not spent?

- used 18 of 20 findings, 597 words, 34 sentences, 17.6 words per sentence, 66 figures, 34% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20-Gram-Panchayat sample, spending falls furthest below plan in a few recurring places and categories. These findings show where spending is below plan. They do not show why.

The largest pool is the uncategorised asset category, at Rs 18.60 crore below plan across the 20 Gram Panchayats. Sharagada (Rs 3.49 crore) and Boipariguda (Rs 3.13 crore) contribute the most to it. Uncategorised entries also lead the shortfall within several individual Gram Panchayats, including Bheden (Rs 2.09 crore, 37.3%), Andhrua (50.1% of Rs 1.02 crore), Dutimendi (Rs 91.35 lakh) and Barimunda (32.8%). Because this category is not tied to a specific function, these entries are harder to interpret and are worth reconciling against the underlying records.

Some Gram Panchayats recur across several findings. Bheden is below plan by Rs 5.60 crore across 24 asset category values. It also appears in the office internet and computer entries, where it accounts for 20.1% (Rs 5.60 crore), in buildings, with Rs 91.44 lakh below plan, and in work recorded as abandoned, with Rs 87.81 lakh. Kalimela appears in the internet and computer entries at Rs 5.90 crore, in the Water Sufficient Village theme at Rs 3.34 crore, and in water sources and structures at Rs 1.52 crore. Boipariguda is below plan by Rs 4.75 crore across 22 focus area values. Sharagada appears in both the uncategorised category (Rs 3.49 crore) and abandoned work (Rs 1.19 crore).

Some shortfalls are concentrated in specific schemes:

- **Rural housing:** Rs 2.23 crore below plan, of which Boipariguda accounts for 95.7% (Rs 2.13 crore). Boipariguda's own record shows the same Rs 2.13 crore for rural housing.
- **Child Friendly Village (LSDG Theme 3):** Rs 2.67 crore below plan. This shortfall is spread across Gram Panchayats, with Biswamathpur the largest at 38.7% (Rs 1.04 crore). Viewed by block, Rangeilunda accounts for 50.3% (Rs 1.34 crore). Viewed by district, Ganjam accounts for 63.8% (Rs 1.71 crore). These are the same Rs 2.67 crore seen at three levels of aggregation, so the figures should not be added together.
- **Recreational facilities:** Biswamathpur accounts for 53.6% (Rs 1.55 crore) of a Rs 2.90 crore shortfall.
- **Buildings:** Rs 6.06 crore below plan across the 20 Gram Panchayats. Within Theme 8, Village with Good Governance, buildings account for 68.6% (Rs 1.66 crore) of a Rs 2.41 crore shortfall.
- **Water:** The Water Sufficient Village theme is Rs 13.11 crore below plan, the largest theme figure in these findings. Kalimela (25.5%, Rs 3.34 crore) and Boipariguda (10.1%, Rs 1.32 crore) lead it. Water sources and structures nets to Rs 4.34 crore below plan, but this net figure hides offsetting entries: one Gram Panchayat adds Rs 2.32 lakh, while the rest subtract Rs 4.36 crore. Drinking water in Boipariguda is Rs 1.26 crore below plan.
- **Roads:** Rs 4.74 crore below plan, led by Govindapur (Rs 87.72 lakh) and Chikilli (Rs 74.02 lakh).

Two recorded statuses also stand out. Work marked as abandoned is Rs 5.64 crore below plan across 18 Gram Panchayats, led by Sharagada (21.1%, Rs 1.19 crore) and Bheden (15.6%, Rs 87.81 lakh). Entries recorded as "Not ready" for office internet and computers total Rs 27.80 crore below plan across 10 Gram Panchayats, the largest total of any grouping in these findings.

These findings describe the sample only; the percentages do not describe the state. A shortfall against plan may reflect timing, recording or other factors, and the findings cannot establish which. The priority should be to reconcile the uncategorised entries, the abandoned and "Not ready" records, and the recurring Gram Panchayats of Bheden, Kalimela, Boipariguda and Sharagada.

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

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 408 words, 24 sentences, 17.0 words per sentence, 63 figures, 60% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A5, A4, A5, A6, A7, A6, A7

Khordha is the larger district on most planning and spending measures. It has 1,316 planned activities, the 4th most of 9 districts, against 1,104 in Cuttack, the 4th fewest. The share of activities with no cost attached is similar: 546 (41.5%) in Khordha and 465 (42.1%) in Cuttack.

Planned cost is Rs 5.95 crore in Khordha, 5th highest of 9, and Rs 5.35 crore in Cuttack, 4th lowest. The gap widens at the sanction and spending stages. Khordha has Rs 4.06 crore sanctioned for activities with an approval on file, 3rd highest, and has spent Rs 3.33 crore, 3rd highest. Cuttack has Rs 2.33 crore sanctioned, 5th highest, and has spent Rs 2.17 crore, 5th highest.

The districts differ most on spending against plan. Khordha's spending is 55.9% of planned cost, the highest of the 9 districts, against a middle value of 35.9%. It is Rs 2.63 crore below plan. Cuttack's spending is 40.5% of planned cost, 4th highest. Its gap is larger in rupees, Rs 3.18 crore below plan, even though its planned cost is smaller.

Gram Panchayat breakdowns within the sample show how these totals are distributed, though they cover only two Gram Panchayats in Cuttack and three in Khordha. In Cuttack, spending of Rs 2.17 crore is concentrated in Dadhapatna at 57.1% (Rs 1.24 crore), with Govindapur at 42.9% (Rs 92.85 lakh). The pattern reverses for the shortfall against plan. Govindapur accounts for 65.3% (Rs 2.07 crore) of the Rs 3.18 crore below plan, and Dadhapatna for 34.7% (Rs 1.10 crore). Govindapur also holds 56.2% (Rs 3.00 crore) of the Rs 5.35 crore planned cost. Dadhapatna holds 51.2% of the 1,104 activities against 57.1% of spending, and 58.3% of the Rs 2.07 crore spending linked to planned activities, across 831 vouchers.

In Khordha, Andhrua leads on every measure. It accounts for 44.7% (Rs 1.49 crore) of the Rs 3.33 crore spent, 42.1% (Rs 2.51 crore) of the Rs 5.95 crore planned cost, and 38.9% (Rs 1.02 crore) of the Rs 2.63 crore below plan. Barimunda and Itipur hold the remainder. Andhrua holds 37.5% of the 1,316 activities and 41.4% of the 2,135 vouchers, with 45.5% of spending linked to planned activities.

These figures describe a 20-Gram-Panchayat sample, not either district as a whole. The points worth checking at review are the shortfall in Govindapur, the concentration of spending in Dadhapatna and Andhrua, and the consistency between activity counts, sanctions and recorded spending in both districts.
