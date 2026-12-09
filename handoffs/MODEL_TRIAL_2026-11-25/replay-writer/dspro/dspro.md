# Writer test: dspro

Run 2026-11-25T11:15:45 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4-pro-0813 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 5 |
| Answers lost (plain sentences shown instead) | 45 (32 on empty reply, 4 on 2_numerals_cited, 9 on writer call failed) |
| Passed on the first try | 4 |
| Writer calls | 74 |
| Seconds per answer, middle | 0.0 |
| Findings used, of those handed (middle) | 1 of 1 |
| Words per answer, middle | 109 |
| Words per answer, most | 531 |
| Sentences per answer, middle | 5 |
| Words per sentence, middle | 24.2 |
| Sentences over 25 words | 44% |
| Figures per answer, middle | 13 |
| Figures per sentence, middle | 3.2 |
| Sentences with more than 2 figures | 64% |
| Share of the handed figures that appear, middle | 100% |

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 61): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 58): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 647 planned activities, the 8th fewest of 16 blocks. The middle value for these 16 is 712.
- 248 of them (38.3%) have no cost attached.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 1.62 crore has been sanctioned for the activities with an approval on file, the 8th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.41 crore on planned activities, the 8th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.75 crore below plan.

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 62): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Haldikudar Gram Panchayat
- Haldikudar Gram Panchayat has 582 planned activities, the 10th fewest of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 356 of them (61.2%) have no cost attached.
- Its planned cost is Rs 1.66 crore, the lowest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 99.95 lakh has been sanctioned for the activities with an approval on file, the 3rd lowest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 45.3% of the planned cost, the 9th highest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 90.62 lakh below plan.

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

- used - of 6 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 62): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 61): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Mendarajpur Gram Panchayat
- Mendarajpur Gram Panchayat has 623 planned activities, the 10th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 421 of them (67.6%) have no cost attached.
- Its planned cost is Rs 3.19 crore, the 10th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 1.72 crore has been sanctioned for the activities with an approval on file, the 7th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 1.32 crore on planned activities, the 10th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 41.2% of the planned cost, the 9th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 1.88 crore below plan.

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 61): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 63): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used 7 of 7 findings, 309 words, 13 sentences, 23.8 words per sentence, 45 figures, 88% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (11 of 59): A1, A3, A4, A5, A6, A7, A2, I4, J, E2, E3

Yes, Lahunipara is an exception, but mainly in the composition of its activity types rather than in overall scale. Lahunipara has 582 planned activities, the 6th fewest of 16 blocks (middle value 712), and a planned cost of Rs 1.66 crore, the lowest of the 16 blocks (middle value Rs 4.48 crore). Sanctions on file are Rs 99.95 lakh, the 3rd lowest (middle value Rs 1.51 crore), and spending is Rs 75.12 lakh, the 2nd lowest (middle value Rs 1.40 crore). Spending is 45.3% of planned cost, the 7th highest of 16 blocks, compared with a middle value of 36.6%; spending remains Rs 90.62 lakh below plan. The block also has a large share of no-cost activities: 356 of 582, or 61.2%. The data covers one Gram Panchayat, Haldikudar, which accounts for these totals.

Its clearest divergence is in the usual planning and spending patterns across blocks. In 13 of 16 blocks, Maintenance and New/Fresh lead untied grant planned among type-of-work categories; Lahunipara is different. In 15 of 16 blocks, Code 101 and Code 105 lead untied grant planned among output-type categories; Lahunipara is also different. The same two output codes lead planned cost in 15 of 16 blocks, and Maintenance and New/Fresh lead planned cost in 14 of 16 blocks; Lahunipara is the exception in both. For general-component spending, Code 101 and Code 105 lead in 14 of 16 blocks, but Lahunipara does not follow that pattern. In spending measured against plan, 14 of 16 blocks show Code 101 and Code 105 as the lowest; Lahunipara instead shows Code 101 and Code 104 as the lowest, and it also differs from the usual Maintenance and New/Fresh pattern for low spending against plan.

Separately, the block’s execution record has no works marked completed and 9 works marked abandoned with Rs 9.50 lakh planned, 5 of them planned in 2020-2021.

What the officer sees instead:

```
Lahunipara block
- Lahunipara block has 582 planned activities, the 6th fewest of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 99.95 lakh has been sanctioned for the activities with an approval on file, the 3rd lowest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 45.3% of the planned cost, the 7th highest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 90.62 lakh below plan.
- 356 of them (61.2%) have no cost attached.
- Lahunipara block has 1 Gram Panchayat in the data.
- Haldikudar Gram Panchayat: 582 activities, Rs 1.66 crore planned, Rs 75.12 lakh spent, 45.3% of the plan.
- No works are marked completed.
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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 60): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 63): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 63): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 64): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Sundargarh district
- Sundargarh district has 1,129 planned activities, the 5th most of 9 districts. The middle value for these 9 is 1,129.
- 623 of them (55.2%) have no cost attached.
- Its planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 2.07 crore has been sanctioned for the activities with an approval on file, the 3rd lowest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 1.69 crore on planned activities, the 3rd lowest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 43.5% of the planned cost, the 3rd highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.19 crore below plan.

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 62): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 12 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used 11 of 11 findings, 531 words, 18 sentences, 29.5 words per sentence, 73 figures, 89% of the handed figures, 2 tries

As of 2026-09-11, water supply works show a recurring pattern of spending shortfalls and record gaps concentrated in drinking water supply structures. Within the asset category Drinking water supply structure, spending measured against plan is Rs 2.26 crore below plan across 20 Gram Panchayats. The largest shares are in Laxmipur at 15.5% (Rs 34.96 lakh below plan) and Bandhpali at 10.9% (Rs 24.70 lakh below plan); the remaining 18 Gram Panchayats together account for Rs 1.66 crore below plan. Spending measured against sanction in the same category is Rs 66.60 lakh below sanction across 20 Gram Panchayats. Andhrua accounts for 21.2% (Rs 14.10 lakh below sanction) and Itipur for 9.6% (Rs 6.39 lakh below sanction), with the remaining 18 Gram Panchayats at Rs 46.11 lakh below sanction. This sanction shortfall is also the largest part of the Theme 4 - Water Sufficient Village picture: spending measured against sanction under that theme totals Rs 1.39 crore below sanction across 13 asset category values, with Drinking water supply structure at 47.8% (Rs 66.60 lakh below sanction) and Water Sources & Structures at 38.0% (Rs 53.00 lakh below sanction); the remaining 11 asset categories account for Rs 19.79 lakh below sanction. As ratios, Drinking water supply structure is 78.2%, Andhrua is 42.1%, and Laxmipur is 36.0%.

Record gaps are visible in the same asset category. Planned money on abandoned works totals Rs 3.77 lakh across 20 Gram Panchayats, concentrated in Chikilli at 57.2% (Rs 2.15 lakh) and Govindapur at 42.8% (Rs 1.61 lakh); the remaining 18 Gram Panchayats together account for Rs 0. Chikilli holds 3.1% of the 323 activities behind these totals but 57.2% of planned money on abandoned works. The same Rs 3.77 lakh is recorded entirely under “(not recorded)” sanctioning authority, with 104 rows carrying no sanctioning authority on file. The plan shortfall shows a similar record gap: the Rs 2.26 crore below plan for Drinking water supply structure, when viewed by sanctioning authority, is 69.8% (Rs 1.58 crore below plan) under “(not recorded)”; the remaining 4 sanctioning authority values account for Rs 68.29 lakh below plan.

Spending with an SC-labelled component in Drinking water supply structure totals Rs 1.79 lakh across 20 Gram Panchayats, and it is entirely in Kalyansinghpur (100.0%, Rs 1.79 lakh); the remaining 19 Gram Panchayats account for Rs 0. Kalyansinghpur holds 6.5% of the 323 activities behind these totals but 100.0% of this spending.

Voucher-linked spending in Drinking water supply structure totals Rs 2.42 crore across 20 Gram Panchayats, with the largest shares in Sharagada at 12.9% (Rs 31.18 lakh) and Kalimela at 8.6% (Rs 20.83 lakh); the remaining 18 Gram Panchayats account for Rs 1.90 crore. Planning records show Drinking water and Sanitation lead tied grant planned in 19/20 Gram Panchayats, with Bheden as the exception where Roads and Sanitation lead. Untied grant planning is led by Theme 6 - Self-sufficient Infrastructure in Village in 18/20 Gram Panchayats; exceptions are Boipariguda (Unmapped LSDG theme) and Kalimela (Theme 4 - Water Sufficient Village). At district level, Drinking water and Sanitation are lowest in spending measured against sanction in 7/9 districts; exceptions are Ganjam (Maintenance of community system and Sanitation) and Rayagada (GP Office Infrastructure and Sanitation).

### L04 - what should I know about Cuttack?

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 63): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Cuttack district
- Cuttack district has 1,104 planned activities, the 4th fewest of 9 districts. The middle value for these 9 is 1,129.
- 465 of them (42.1%) have no cost attached.
- Its planned cost is Rs 5.35 crore, the 4th lowest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 2.33 crore has been sanctioned for the activities with an approval on file, the 5th highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 2.17 crore on planned activities, the 5th highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 40.5% of the planned cost, the 4th highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 3.18 crore below plan.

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

- used 8 of 8 findings, 316 words, 16 sentences, 19.8 words per sentence, 43 figures, 94% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Sanction records total 2,040 across 9 districts, and the distribution is broad rather than dominated by one district. The largest share is Bargarh at 17.7% (362 sanctions), followed by Ganjam at 17.5% (356 sanctions); the remaining seven districts together account for 1,322 sanctions. Bargarh holds 18.1% of the 8,529 vouchers behind these totals, against 17.7% of sanction records. For sanctioning authority Sarpanch, sanctioned amount totals Rs 16.77 crore across 9 districts. The largest share is Khordha at 21.7% (Rs 3.64 crore), followed by Koraput at 19.0% (Rs 3.19 crore); the remaining seven districts together account for Rs 9.94 crore. Khordha holds 23.3% of the 1,319 activities behind these totals, against 21.7% of sanctioned amount. 

For sanctioning authority BDO, the picture is different. Sanctioned amount totals Rs 5.36 crore across 4 districts, and Bargarh accounts for 68.8% of it (Rs 3.69 crore). The remaining three districts together account for Rs 1.68 crore. Bargarh holds 66.0% of the 347 activities behind these BDO totals, against 68.8% of sanctioned amount. 

Across most districts (5/9), sanctioned amount is decreasing over the fiscal year. The exceptions are Kandhamal, where sanctioned amount is increasing over the fiscal year; Khordha and Ganjam, where there is no clear pattern; and one other district. The average sanctioned amount per Gram Panchayat-year shows a similar pattern: most districts (5/9) are decreasing over the fiscal year, while Kandhamal is increasing, Khordha and Ganjam show no clear pattern, and one other district is an exception. 

On sanction composition, Code 101 has the highest sanctioned amount among output type values in most districts (7/9); Khordha and Ganjam are the exceptions. Code 101 and Code 105 lead in sanctioned amount among output type values in most districts (8/9); Malkangiri is the exception, where Code 101 and Code 104 lead. New/Fresh has the highest sanctioned amount among type of work values in most districts (7/9); Khordha and Ganjam are the exceptions.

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 61): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- 392 of them (46.0%) have no cost attached.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.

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

- used 15 of 15 findings, 565 words, 22 sentences, 25.7 words per sentence, 71 figures, 71% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 2026-09-11, in the 20-Gram Panchayat sample, untied grant use is concentrated in a small number of themes, work types, and locations, and some recording gaps limit how fully the picture can be read.

First, most untied planned funds sit under Theme 6 – Self-sufficient Infrastructure in Village. Its untied planned total is Rs 30.07 crore, and within that Public Works accounts for 99.7% (Rs 29.98 crore) while Beneficiary Oriented Programmes account for Rs 9.00 lakh. However, 62.6% of Theme 6 untied planned funds (Rs 18.84 crore) have no scheme recorded; 4,036 rows carry no scheme on file. Theme 8 – Village with Good Governance is smaller at Rs 3.57 crore untied planned, but it is also concentrated: Buildings account for 74.2% (Rs 2.64 crore) of that amount despite holding 7.2% of the 1,748 activities, and GP Office Infrastructure accounts for 57.3% (Rs 2.04 crore) of the focus-area split. Theme 8 spending is overwhelmingly untied: untied grant is 88.3% of general component spending (Rs 1.19 crore of Rs 1.35 crore) and 92.9% of voucher-linked spending (Rs 1.07 crore of Rs 1.15 crore). Spending measured against sanction in Theme 8 is Rs 21.03 lakh below sanction; the untied portion is Rs 13.35 lakh below sanction and its ratio is 88.9%.

Second, Boipariguda stands out geographically. In rural housing, untied planned funds total Rs 2.23 crore, and Boipariguda accounts for 95.7% (Rs 2.13 crore) while the remaining 19 Gram Panchayats together account for Rs 9.50 lakh; Boipariguda holds 2.0% of the 305 activities behind that total. In Beneficiary Oriented Programmes, untied planned funds total Rs 3.44 crore, and Boipariguda accounts for 66.4% (Rs 2.29 crore). Boipariguda also differs from the common theme and output-type patterns: it is one of two Gram Panchayats where Theme 6 is not the highest untied planned LSDG theme, with Unmapped LSDG theme highest instead, and its leading output types are Code 101 and Code 103 rather than Code 101 and Code 105. Kalimela is the other theme exception, with Theme 4 – Water Sufficient Village highest; Haldikudar also has a different output-type pattern.

Third, recording gaps and uncategorised entries affect the reading of untied use. In Theme 6, the Rs 18.84 crore without a scheme recorded is the largest single scheme-value block. In Theme 8 spending records, 1,681 rows carry no tied or untied grant on file and are counted as not recorded with Rs 0. Separately, Rs 17.92 crore of untied planned funds sit under the asset category Uncategorised; the largest focus areas there are Maintenance of community system at 21.0% (Rs 3.77 crore) and Rural housing at 12.4% (Rs 2.23 crore), with the remaining 28 focus areas together accounting for Rs 11.92 crore.

Finally, some common patterns hold across most of the sample. In 18 of 20 Gram Panchayats, Code 101 and Code 105 lead in untied planned among output types; Boipariguda and Haldikudar are exceptions. In 18 of 20 Gram Panchayats, Theme 6 has the highest untied planned among LSDG themes; Boipariguda and Kalimela are exceptions. Across 8 of 9 districts, Maintenance and New/Fresh lead in untied planned among type of work; Sundargarh is the exception. Across 6 of 7 LSDG themes, New/Fresh has the highest untied planned among type of work; Theme 1 has no clear pattern. Across all social composition groups, ALL/General public accounts for the majority of untied planned among who the work is for.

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

- used - of 20 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 17 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 20 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 13 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 19 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 14 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 17 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used 17 of 17 findings, 455 words, 22 sentences, 20.7 words per sentence, 72 figures, 79% of the handed figures, 1 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

The training records reviewed as of 2026-09-11 show pronounced concentration rather than an even spread. A small number of themes, locations, and categories account for much of the recorded trainee count, and some of the largest counts sit in rows where the scheme or fund component is not on file.

A geographical concentration stands out. Under LSDG Theme 8 - Village with Good Governance, Bargarh accounts for 14,415 of 19,519 trainees (73.9%), while holding 20.5% of the 1,748 activities behind the totals. Under Theme 4 - Water Sufficient Village, Dadhapatna accounts for 1,200 of 1,207 trainees (99.4%) while holding 4.6% of the 1,575 activities. In costed entries, the largest trainee counts are Hirlipali at 4,714 (19.9%) and Chikilli at 4,306 (18.2%), with 14,661 among the remaining 18 Gram Panchayats; Hirlipali holds 3.8% of the 5,630 activities. In costless entries, Bandhpali records 27,980 trainees (26.9%) and Bheden 17,155 (16.5%), with 58,772 among the remaining 18 Gram Panchayats; Bandhpali holds 7.6% of the 7,074 activities.

Child Friendly Village is the most recurrent theme. It has the highest trainees among LSDG theme values across all social composition groups. In costed records it accounts for 13,658 of 23,681 trainees (57.7%) while holding 3.7% of the 5,630 activities. In costless records it accounts for 36,919 of 1,03,907 trainees (35.5%) while holding 11.7% of the 7,074 activities. Within this theme, fund component values are not recorded for all 50,577 trainees in the breakdown; 996 rows carry no fund component on file.

Theme 8 - Village with Good Governance shows further concentration. The year 2023-2024 accounts for 11,462 of 19,519 trainees (58.7%) while holding 39.0% of the 1,748 activities. Public Works accounts for 11,618 (59.5%) and Beneficiary Oriented Programmes for 7,901 (40.5%). Poverty allevation programme accounts for all 19,519 trainees in the focus-area breakdown, while GP Office Infrastructure records 0; the same focus area holds 93.8% of the 1,748 activities. Scheme values are not recorded for 19,512 of the 19,519 trainees in this theme, across 1,681 rows.

Other training categories also show narrow concentration. Under Theme 6 - Self-sufficient Infrastructure in Village, Health accounts for 19,757 of 38,347 trainees (51.5%) while holding 29.4% of the 4,693 activities. Where the sanctioning authority is Gram Panchayat, Technical training and vocational education accounts for all 152 trainees across 14 focus area values, while holding 1.8% of the 170 activities. Across all social composition groups, ALL/ General public accounts for the majority of trainees among who the work is for values, and Women and child development has the highest trainees among focus area values. Finally, Activity Approved accounts for the majority of trainees among activity status values in 17 of 20 Gram Panchayats; the exceptions are Barimunda, Boipariguda, and Laxmipur, where no clear pattern is visible.

What the officer sees instead:

```
- Within LSDG theme Theme 8 - Village with Good Governance, trainees totals 19,519 people across 6 fiscal years. It is concentrated: 2023-2024 accounts for 58.7% of it (11,462 people). The remaining 5 together account for 8,057 people. For size: 2023-2024 holds 39.0% of the 1,748 activities behind these totals, against 58.7% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, trainees totals 19,519 people across 6 scheme values. It is concentrated: (not recorded) accounts for 100.0% of it (19,512 people). The remaining 5 together account for 7 people. 1,681 rows carry no scheme on file; they are counted here as (not recorded) and account for 19,512 people.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, trainees totals 19,519 people across 2 activity type values. It is spread across them without one standing out: the largest is Public Works at 59.5% (11,618 people), then Beneficiary Oriented Programmes at 40.5% (7,901 people). For size: Public Works holds 27.3% of the 1,748 activities behind these totals, against 59.5% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, trainees totals 19,519 people across 9 districts. It is concentrated: Bargarh accounts for 73.9% of it (14,415 people). The remaining 8 together account for 5,104 people. For size: Bargarh holds 20.5% of the 1,748 activities behind these totals, against 73.9% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 8 - Village with Good Governance, trainees totals 19,519 people across 2 focus area values. It is concentrated: Poverty allevation programme accounts for 100.0% of it (19,519 people). The one remaining, GP Office Infrastructure, accounts for 0 people. For size: Poverty allevation programme holds 93.8% of the 1,748 activities behind these totals, against 100.0% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costed, trainees totals 23,681 people across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Hirlipali at 19.9% (4,714 people), then Chikilli at 18.2% (4,306 people). The remaining 18 together account for 14,661 people. For size: Hirlipali holds 3.8% of the 5,630 activities behind these totals, against 19.9% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costless, trainees totals 1,03,907 people across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Bandhpali at 26.9% (27,980 people), then Bheden at 16.5% (17,155 people). The remaining 18 together account for 58,772 people. For size: Bandhpali holds 7.6% of the 7,074 activities behind these totals, against 26.9% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costed, trainees totals 23,681 people across 7 LSDG theme values. It is concentrated: Theme 3 - Child Friendly Village accounts for 57.7% of it (13,658 people). The remaining 6 together account for 10,023 people. For size: Theme 3 - Child Friendly Village holds 3.7% of the 5,630 activities behind these totals, against 57.7% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within sanctioning authority Gram Panchayat, trainees totals 152 people across 14 focus area values. It is concentrated: Technical training and vocational education accounts for 100.0% of it (152 people). The remaining 13 together account for 0 people. For size: Technical training and vocational education holds 1.8% of the 170 activities behind these totals, against 100.0% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 3 - Child Friendly Village, trainees totals 50,577 people across 5 fund component values. It is concentrated: (not recorded) accounts for 100.0% of it (50,577 people). The remaining 4 together account for 0 people. 996 rows carry no fund component on file; they are counted here as (not recorded) and account for 50,577 people.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 6 - Self-sufficient Infrastructure in Village, trainees totals 38,347 people across 8 focus area values. It is concentrated: Health accounts for 51.5% of it (19,757 people). The remaining 7 together account for 18,590 people. For size: Health holds 29.4% of the 4,693 activities behind these totals, against 51.5% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within LSDG theme Theme 4 - Water Sufficient Village, trainees totals 1,207 people across 20 Gram Panchayats. It is concentrated: Dadhapatna accounts for 99.4% of it (1,200 people). The remaining 19 together account for 7 people. For size: Dadhapatna holds 4.6% of the 1,575 activities behind these totals, against 99.4% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within costed or costless Costless, trainees totals 1,03,907 people across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 3 - Child Friendly Village at 35.5% (36,919 people), then Theme 6 - Self-sufficient Infrastructure in Village at 33.5% (34,767 people). The remaining 5 together account for 32,221 people. For size: Theme 3 - Child Friendly Village holds 11.7% of the 7,074 activities behind these totals, against 35.5% of trainees -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most Gram Panchayats (17/20), Activity Approved accounts for the majority of trainees among activity status values. Exception: Barimunda (no clear pattern); Boipariguda (no clear pattern); Laxmipur (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Theme 3 - Child Friendly Village has the highest trainees among LSDG theme values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, ALL/ General public accounts for the majority of trainees among who the work is for values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

- Across all social composition groups, Women and child development has the highest trainees among focus area values
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### OPN-01 - How is GPDP implementation going under XV FC?

- used - of 9 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

What the officer sees instead:

```
- Within scheme XV Finance Commission, spending measured against plan totals Rs 3.61 crore below plan across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 18.7% (Rs 67.77 lakh below plan), then Dutimendi at 11.0% (Rs 39.63 lakh below plan). The remaining 17 together account for Rs 2.54 crore below plan. For size: Sharagada holds 4.7% of the 1,502 activities behind these totals, against 18.7% of spending measured against plan -- a group's total grows with how much of the work it holds. As a ratio rather than an amount, Sharagada is 68.4%.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, activities planned totals 1,502 activities across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Kalimela at 8.3% (125 activities), then Laxmipur at 7.3% (109 activities). The remaining 17 together account for 1,268 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, activities under approval totals 9 activities across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Bandhpali at 33.3% (3 activities), then Haldikudar at 22.2% (2 activities). The remaining 17 together account for 4 activities. For size: Bandhpali holds 4.1% of the 1,502 activities behind these totals, against 33.3% of activities under approval -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, spending, general component totals Rs 19.51 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 11.0% (Rs 2.15 crore), then Kalimela at 7.1% (Rs 1.38 crore). The remaining 17 together account for Rs 15.98 crore. For size: Sharagada holds 4.7% of the 1,502 activities behind these totals, against 11.0% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, planned cost totals Rs 19.83 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 10.8% (Rs 2.15 crore), then Kalimela at 7.1% (Rs 1.40 crore). The remaining 17 together account for Rs 16.28 crore. For size: Sharagada holds 4.7% of the 1,502 activities behind these totals, against 10.8% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, sanctioned amount totals Rs 19.80 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 10.8% (Rs 2.15 crore), then Kalimela at 7.0% (Rs 1.39 crore). The remaining 17 together account for Rs 16.26 crore. For size: Sharagada holds 4.7% of the 1,502 activities behind these totals, against 10.8% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Govindapur, activities ongoing totals 69 activities across 3 scheme values. It is concentrated: XV Finance Commission accounts for 72.5% of it (50 activities). The remaining 2 together account for 19 activities. 470 rows carry no scheme on file; they are counted here as (not recorded) and account for 0 activities. For size: XV Finance Commission holds 72.5% of the 69 activities behind these totals, against 72.5% of activities ongoing -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within scheme XV Finance Commission, tied grant planned totals Rs 10.91 crore across 19 Gram Panchayats. It is spread across them without one standing out: the largest is Sharagada at 10.3% (Rs 1.13 crore), then Biswamathpur at 7.6% (Rs 82.71 lakh). The remaining 17 together account for Rs 8.96 crore. For size: Sharagada holds 4.7% of the 1,502 activities behind these totals, against 10.3% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Across most fiscal years (5/6), XV Finance Commission has the lowest spending measured against plan among scheme values. Exception: 2024-2025 (no clear pattern)
   (not in the ranked shortlist — one of the wider set of patterns the analysis found but did not promote)

(as of 2026-09-11)
```

### OPN-03 - Is drinking water getting its share of the money?

- used - of 12 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 13 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 65): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Chikilli Gram Panchayat
- Chikilli Gram Panchayat has 640 planned activities, the 9th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 329 of them (51.4%) have no cost attached.
- Its planned cost is Rs 5.51 crore, the 6th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Nothing has been sanctioned on record.
- It spent Rs 1.39 crore on planned activities, the 9th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 25.2% of the planned cost, the 6th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 4.12 crore below plan.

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

- used - of 20 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 62): A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 20 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used 1 of 1 findings, 109 words, 5 sentences, 21.8 words per sentence, 11 figures, 100% of the handed figures, 1 tries

Across the sampled Gram Panchayat Profile data, spending measured against plan totals is Rs 51.96 crore below plan across 16 blocks. The shortfall is spread across blocks rather than concentrated in one: the largest single share is Rangeilunda at 17.5% (Rs 9.11 crore below plan), followed by Kalimela at 11.3% (Rs 5.90 crore below plan). The remaining 14 blocks together account for Rs 36.96 crore below plan. For perspective, Rangeilunda holds 9.2% of the 12,704 activities behind these totals while accounting for 17.5% of the below-plan amount. This is a descriptive breakdown of the recorded totals, not a mined pattern; the block-level parts add up to the overall shortfall.

### T07 - Where does the gap sit?

- used - of 15 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used 3 of 3 findings, 194 words, 8 sentences, 24.2 words per sentence, 32 figures, 96% of the handed figures, 1 tries

In the sample analysed as of 2026-09-11, recorded spending totals Rs 25.35 crore across 16 blocks, and the distribution is broad rather than concentrated: Bhubaneswar is the largest at 13.1% (Rs 3.33 crore), followed by Rangeilunda at 10.8% (Rs 2.73 crore); the remaining 14 blocks together account for Rs 19.29 crore. Bhubaneswar also holds 10.4% of the 12,704 recorded activities behind these totals, against 13.1% of spending, so its spending share is close to its activity share.

The district-level views show the same closeness between spending share and activity share, with the leading block in each district accounting for just under half of that district’s recorded total. In Ganjam, the three blocks record Rs 6.00 crore: Rangeilunda 45.5% (Rs 2.73 crore), Sheragada 31.3% (Rs 1.88 crore), and Khallikote Rs 1.39 crore. Rangeilunda holds 42.7% of the 2,723 activities, against 45.5% of spending. In Bargarh, the three blocks record Rs 5.44 crore: Barpali 48.4% (Rs 2.64 crore), Bheden 29.7% (Rs 1.62 crore), and Attabira Rs 1.19 crore. Barpali holds 47.3% of the 3,062 activities, against 48.4% of spending. Rangeilunda’s Rs 2.73 crore is the same block-level figure shown in both the whole-sample and Ganjam views.

### T09 - How is the total split across districts?

- used 1 of 1 findings, 105 words, 4 sentences, 26.2 words per sentence, 13 figures, 100% of the handed figures, 1 tries

For the question of how the total is split across districts, the Gram Panchayat Report Card by Year records Rs 25.35 crore across 9 districts as of 2026-09-11, and the spread does not show one district standing out. Ganjam accounts for the largest share at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore); the remaining 7 districts together account for Rs 13.90 crore. There are 12,704 recorded activities behind these totals, and Ganjam holds 21.4% of those activities against its 23.7% share of spending. This is a parts-to-whole breakdown of recorded totals, so the district shares add up to the whole.

### T10 - Who is driving the shortfall?

- used - of 9 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used 1 of 1 findings, 91 words, 4 sentences, 22.8 words per sentence, 11 figures, 88% of the handed figures, 1 tries

As of 2026-09-11, tied grant planned across the sample totals Rs 10.91 crore over six fiscal years. The planned amount is spread broadly evenly across those years: no single fiscal year accounts for the total, and the largest year, 2021-2022, holds 19.3% (Rs 2.11 crore), compared with an even share of 16.7%. In the underlying records, 2021-2022 accounts for 11.5% of the 960 activities behind these totals, while it accounts for 19.3% of the tied grant planned amount. This is a descriptive breakdown of recorded totals rather than a mined pattern.

### T13 - Tell me about untied grants.

- used - of 17 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (7 of 70): A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Ganjam district
- Ganjam district has 2,723 planned activities, the 2nd most of 9 districts. The middle value for these 9 is 1,129.
- 1,768 of them (64.9%) have no cost attached.
- Its planned cost is Rs 23.85 crore, the highest of 9 districts. The middle value is Rs 5.95 crore.
- Rs 6.30 crore has been sanctioned for the activities with an approval on file, the highest of 9 districts. The middle value is Rs 2.33 crore.
- It spent Rs 6.00 crore on planned activities, the highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 25.2% of the planned cost, the 3rd lowest of 9 districts. The middle value is 35.9%.
- Spending is Rs 17.85 crore below plan.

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

- used - of 20 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A2, A3, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A2, A3, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

(nothing written)

What the officer sees instead:

```
Chikilli Gram Panchayat
- Chikilli Gram Panchayat has 640 planned activities, the 9th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 329 of them (51.4%) have no cost attached.
- Its planned cost is Rs 5.51 crore, the 6th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Nothing has been sanctioned on record.
- It spent Rs 1.39 crore on planned activities, the 9th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is 25.2% of the planned cost, the 6th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- Spending is Rs 4.12 crore below plan.

Hirlipali Gram Panchayat
- Hirlipali Gram Panchayat has 777 planned activities, the 5th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 563 of them (72.5%) have no cost attached.
- Its planned cost is Rs 2.46 crore, the 7th lowest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- Rs 1.25 crore has been sanctioned for the activities with an approval on file, the 8th lowest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- It spent Rs 1.19 crore on planned activities, the 7th lowest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A2, A3, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

(nothing written)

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

Cuttack district
- Cuttack district has 1,104 planned activities, the 4th fewest of 9 districts. The middle value for these 9 is 1,129.
- 465 of them (42.1%) have no cost attached.
- Its planned cost is Rs 5.35 crore, the 4th lowest of 9 districts. The middle value is Rs 5.95 crore.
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

- used - of 16 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 10 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 10 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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

- used - of 11 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 0 tries
- **LOST** on writer call failed. The officer would see the plain stored sentences. What the writer wrote on its last try:

(nothing written)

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
