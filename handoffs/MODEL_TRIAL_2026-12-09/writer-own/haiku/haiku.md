# Writer test: haiku

Run 2026-12-09T16:18:35 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | anthropic/claude-haiku-5.5 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 1 |
| Answers lost (plain sentences shown instead) | 2 (2 on 1_ids_known, 2 on 2_numerals_cited) |
| Passed on the first try | 1 |
| Writer calls | 5 |
| Seconds per answer, middle | 35.8 |
| Findings used, of those handed (middle) | 11 of 11 |
| Words per answer, middle | 493 |
| Words per answer, most | 493 |
| Sentences per answer, middle | 25 |
| Words per sentence, middle | 19.7 |
| Sentences over 25 words | 32% |
| Figures per answer, middle | 45 |
| Figures per sentence, middle | 1.8 |
| Sentences with more than 2 figures | 44% |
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

### L06 - What should I know about Kalimela?

- used 4 of 8 findings, 440 words, 30 sentences, 14.7 words per sentence, 64 figures, 38% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (26 of 61): A1, A3, A5, A6, A7, B, B, B, B, E1, E2, E5, E3, F1, F2, D, DS, D, C, C, C, A2, H2, G1, G3, E4

Kalimela's recorded plan is large, but little of it has been spent. The block has 852 planned activities with a planned cost of Rs 7.65 crore, yet only Rs 1.76 crore has been spent, or 23.0% of the plan. That leaves Rs 5.90 crore below plan. Kalimela has one Gram Panchayat in the data, so the block and Gram Panchayat figures are the same.

The spending pattern changes sharply over time. Spending was 93.6% of plan in 2020-2021 and 80.6% in 2022-2023. From 2023-2024 the plan grows and the spending rate falls: 335 activities were planned for 2023-2024, 196 of them with no cost, and only 11.1% of the plan was spent. In 2024-2025 the figure was 10.5% of a Rs 3.00 crore plan. Those two years account for 39.2% and 34.2% of the planned cost respectively. In 2025-2026, 124 of 169 activities have no cost, and 19.1% of the plan is spent.

Many works are open. 154 works are marked ongoing and 13 are marked completed. Of the 55 works planned in 2022-2023 or earlier that are still ongoing, Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent, or 86.0%. A further 22 works are marked abandoned, with Rs 2.72 lakh planned on them; 21 of these were planned in 2024-2025.

Approval and sanction records are incomplete. Only 168 of the 852 activities (19.7%) have an administrative approval on file, and 168 have a technical approval on file. An activity with no approval on file is not known to be unapproved; the record may simply be missing. Among the approvals on file, 91 were given by the BDO and 72 by the Sarpanch. Sanctions total Rs 2.08 crore, most of it from the XV Finance Commission (125 approvals, Rs 1.39 crore).

Most of the plan is untied funding. Of the planned cost, Rs 6.73 crore (87.9%) is untied grant. Drinking water holds 19.5% of the activities but 48.7% of untied grant planned. Drinking water has Rs 3.74 crore planned and Rs 60.98 lakh spent. Several categories show plans with nothing spent, including land improvement (Rs 73.95 lakh planned) and poverty alleviation (Rs 37.09 lakh planned).

Several records need reconciling before any conclusions are drawn. 392 of the 852 activities (46.0%) have no cost attached. Of the 852 activities, 684 carry no scheme on file, and 490 are uncategorised by asset. 49 activities have no LSDG theme mapped, with Rs 34.90 lakh planned. The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, and only 33.3% of payments are linked to a planned activity. Photo evidence exists for 129 activities, with 553 uploads.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- In 2020-2021: 20 activities, Rs 44.90 lakh planned, Rs 42.01 lakh spent, 93.6% of the plan.
- In 2022-2023: 28 activities, Rs 35.77 lakh planned, Rs 28.84 lakh spent, 80.6% of the plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 13 works are marked completed, out of 17 in the whole sample.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- 392 of them (46.0%) have no cost attached.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.

- Within Gram Panchayat Kalimela, sanctioned amount totals Rs 2.08 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2020-2021 at 21.4% (Rs 44.58 lakh), then 2021-2022 at 18.5% (Rs 38.40 lakh). The remaining 4 together account for Rs 1.25 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, spending totals Rs 1.76 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2020-2021 at 23.9% (Rs 42.01 lakh), then 2021-2022 at 18.9% (Rs 33.21 lakh). The remaining 4 together account for Rs 1.01 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 6 fiscal years. It is spread across them without one standing out: the largest is 2024-2025 at 39.2% (Rs 3.00 crore), then 2023-2024 at 34.2% (Rs 2.62 crore). The remaining 4 together account for Rs 2.04 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, untied grant planned totals Rs 6.73 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 48.7% (Rs 3.28 crore), then Land improvement at 11.0% (Rs 73.95 lakh). The remaining 22 together account for Rs 2.71 crore. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 48.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 4 scheme values. It is concentrated: (not recorded) accounts for 80.3% of it (684 activities). The remaining 3 together account for 168 activities. 684 rows carry no scheme on file; they are counted here as (not recorded) and account for 684 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 2 activity type values. It is concentrated: Public Works accounts for 82.3% of it (701 activities). The one remaining, Beneficiary Oriented Programmes, accounts for 151 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities completed totals 13 activities across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 53.8% (7 activities), then Theme 5 - Clean and Green Village  at 30.8% (4 activities). The remaining 5 together account for 2 activities. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 36.4% of the 852 activities behind these totals, against 53.8% of activities completed -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 22 asset category values. It is concentrated: Uncategorised accounts for 57.5% of it (490 activities). The remaining 21 together account for 362 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T03 - Where is money planned but not spent?

- used 11 of 11 findings, 493 words, 25 sentences, 19.7 words per sentence, 45 figures, 42% of the handed figures, 1 tries

In this 20-Gram-Panchayat sample, spending falls below plan by Rs 2.23 crore in rural housing, and nearly all of it sits in one panchayat: Boipariguda accounts for 95.7%, or Rs 2.13 crore. Boipariguda's shortfalls extend beyond housing. Across its 22 focus area values, spending is Rs 4.75 crore below plan, with drinking water second at Rs 1.26 crore. It also shows Rs 3.13 crore below plan under uncategorised works and Rs 1.32 crore under the Water Sufficient Village theme. Its housing and water records may be worth reconciling together.

Kalimela appears in more of these findings than any other panchayat. It holds the largest share of the Rs 27.80 crore below plan in office internet and computer works across 10 Gram Panchayats, at Rs 5.90 crore. It is also the largest contributor to the Water Sufficient Village theme, Rs 3.34 crore or 25.5% of that theme's Rs 13.11 crore shortfall. In water sources and structures, it is Rs 1.52 crore below plan, which is 34.7% of the Rs 4.39 crore moving in that category, and it is Rs 3.95 crore below plan in new or fresh works.

Uncategorised works are another recurring thread. Across the 20 panchayats, spending on works recorded as uncategorised is Rs 18.60 crore below plan, spread widely, with Sharagada the largest at Rs 3.49 crore and Boipariguda next at Rs 3.13 crore. In Biswamathpur, the uncategorised group accounts for Rs 1.70 crore of a Rs 7.23 crore shortfall. Since so much money sits in uncategorised entries, the classification of these works may merit a check against plan records.

Abandoned works show a similar concentration. Works marked as abandoned carry Rs 5.64 crore below plan across 18 panchayats, led by Sharagada at Rs 1.19 crore (21.1%) and Bheden at Rs 87.81 lakh (15.6%). Bheden also shows Rs 91.44 lakh below plan in buildings and Rs 5.60 crore in office internet and computer works, while Chikilli shows Rs 79.87 lakh below plan in buildings. Sharagada additionally shows Rs 3.36 crore below plan under the Self-sufficient Infrastructure theme, 16.7% of that theme's Rs 20.13 crore.

Biswamathpur's pattern is concentrated in new or fresh works, where it accounts for Rs 5.43 crore (15.8%) of the Rs 34.36 crore below plan across the sample. It also shows Rs 2.66 crore below plan under the Self-sufficient Infrastructure theme.

Finally, the water sources and structures figure should be read with care. Its net shortfall of Rs 4.34 crore is a signed balance: one panchayat adds Rs 2.32 lakh above plan, while 19 subtract Rs 4.36 crore. The net therefore hides movement in both directions.

Taken together, the priority records to reconcile are the rural housing and drinking water accounts in Boipariguda, the office equipment, water and new-works accounts in Kalimela, the uncategorised and abandoned work entries in Sharagada and Bheden, and the new-works accounts in Biswamathpur. These findings describe where planned spending is not matched by recorded spending in this sample. They do not indicate why.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 508 words, 30 sentences, 16.9 words per sentence, 70 figures, 98% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (8 of 14): A1, A2, A4, A5, A1, A2, A4, A5

**Khordha and Cuttack: planning, sanctions and spending**

Khordha has the larger planned programme. It has 1,316 planned activities, the 4th most of 9 districts, against 1,104 in Cuttack, the 4th fewest. Its planned cost is Rs 5.95 crore, against Rs 5.35 crore in Cuttack. The share of activities with no cost attached is similar in both: 546 (41.5%) in Khordha and 465 (42.1%) in Cuttack.

Khordha also shows higher sanction and spending figures. Rs 4.06 crore has been sanctioned for activities with an approval on file, the 3rd highest of 9 districts, while Cuttack's Rs 2.33 crore ranks 5th highest. Khordha spent Rs 3.33 crore on planned activities, against Rs 2.17 crore in Cuttack. Spending is 55.9% of planned cost in Khordha, the highest of 9 districts, and 40.5% in Cuttack, the 4th highest. The middle value across the 9 districts is 35.9%. Against plan, Khordha's spending is Rs 2.63 crore below, while Cuttack's is Rs 3.18 crore below. Cuttack's gap to plan is therefore larger in rupee terms, despite its smaller planned cost.

Within each district, the recorded totals cover only a few Gram Panchayats: two in Cuttack and three in Khordha. In Cuttack, spending of Rs 2.17 crore is split between Dadhapatna at 57.1% (Rs 1.24 crore) and Govindapur at 42.9% (Rs 92.85 lakh). In Khordha, Andhrua is the largest at 44.7% (Rs 1.49 crore), followed by Barimunda at 32.3% (Rs 1.08 crore) and Itipur at Rs 76.58 lakh. The shortfalls against plan are split differently. In Cuttack, Govindapur accounts for 65.3% of the Rs 3.18 crore below plan (Rs 2.07 crore), and Dadhapatna for 34.7% (Rs 1.10 crore). In Khordha, Andhrua accounts for 38.9% of the Rs 2.63 crore below plan (Rs 1.02 crore), Itipur for 34.7% (Rs 90.99 lakh), and Barimunda for Rs 69.45 lakh. Against sanction, Cuttack's spending is Rs 18.73 lakh below, with Dadhapatna at 63.0% of that gap (Rs 11.79 lakh) and Govindapur at 37.0% (Rs 6.94 lakh). As a ratio, Dadhapatna's spending is 91.1% of its sanction.

The planned cost splits show the same groups as the largest shares. In Cuttack, Govindapur holds 56.2% of planned cost (Rs 3.00 crore) and Dadhapatna 43.8% (Rs 2.34 crore). In Khordha, Andhrua holds 42.1% (Rs 2.51 crore), Barimunda 29.7% (Rs 1.77 crore) and Itipur Rs 1.68 crore. The findings note that a group's total grows with how much of the work it holds. Andhrua holds 37.5% of Khordha's activities, and Govindapur holds 48.8% of Cuttack's activities, while Dadhapatna holds 51.2%. Govindapur's 65.3% share of Cuttack's shortfall is therefore well above its 48.8% share of activities.

Across the wider sample, spending linked to planned activities is rising over calendar quarters in 6 of 9 districts. Bargarh, Koraput and Cuttack follow a different pattern.

These figures describe a 20-Gram-Panchayat sample, not the state. The Cuttack breakdowns rest on two Gram Panchayats and the Khordha breakdowns on three, so they are the strongest candidates for reconciling against the underlying records. Cuttack's Govindapur shortfall against plan and Khordha's Andhrua figures would be the first records to check.

What the officer sees instead:

```
Khordha district
- Khordha district has 1,316 planned activities, the 4th most of 9 districts. The middle value for these 9 is 1,129.
- 546 of them (41.5%) have no cost attached.
- Rs 4.06 crore has been sanctioned for the activities with an approval on file, the 3rd highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 3.33 crore on planned activities, the 3rd highest of 9 districts. The middle value is Rs 2.17 crore.

Cuttack district
- Cuttack district has 1,104 planned activities, the 4th fewest of 9 districts. The middle value for these 9 is 1,129.
- 465 of them (42.1%) have no cost attached.
- Rs 2.33 crore has been sanctioned for the activities with an approval on file, the 5th highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 2.17 crore on planned activities, the 5th highest of 9 districts. The middle value is Rs 2.17 crore.

- Within district Cuttack, spending totals Rs 2.17 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Dadhapatna at 57.1% (Rs 1.24 crore), then Govindapur at 42.9% (Rs 92.85 lakh). For size: Dadhapatna holds 51.2% of the 1,104 activities behind these totals, against 57.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, spending measured against plan totals Rs 3.18 crore below plan across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 65.3% (Rs 2.07 crore below plan), then Dadhapatna at 34.7% (Rs 1.10 crore below plan). For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 65.3% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending measured against plan totals Rs 2.63 crore below plan across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 38.9% (Rs 1.02 crore below plan), then Itipur at 34.7% (Rs 90.99 lakh below plan). The one remaining, Barimunda, accounts for Rs 69.45 lakh below plan. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 38.9% of spending measured against plan -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, planned cost totals Rs 5.35 crore across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Govindapur at 56.2% (Rs 3.00 crore), then Dadhapatna at 43.8% (Rs 2.34 crore). For size: Govindapur holds 48.8% of the 1,104 activities behind these totals, against 56.2% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, spending totals Rs 3.33 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 44.7% (Rs 1.49 crore), then Barimunda at 32.3% (Rs 1.08 crore). The one remaining, Itipur, accounts for Rs 76.58 lakh. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 44.7% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Khordha, planned cost totals Rs 5.95 crore across 3 Gram Panchayats. It is spread across them without one standing out: the largest is Andhrua at 42.1% (Rs 2.51 crore), then Barimunda at 29.7% (Rs 1.77 crore). The one remaining, Itipur, accounts for Rs 1.68 crore. For size: Andhrua holds 37.5% of the 1,316 activities behind these totals, against 42.1% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Cuttack, spending measured against sanction totals Rs 18.73 lakh below sanction across 2 Gram Panchayats. It is spread across them without one standing out: the largest is Dadhapatna at 63.0% (Rs 11.79 lakh below sanction), then Govindapur at 37.0% (Rs 6.94 lakh below sanction). For size: Dadhapatna holds 51.2% of the 1,104 activities behind these totals, against 63.0% of spending measured against sanction -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Dadhapatna is 91.1%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most districts (6/9), spending linked to a planned activity is increasing over calendar quarter. Exception: Bargarh (different pattern); Koraput (different pattern); Cuttack (different pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```
