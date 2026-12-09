# Writer test: dsflash

Run 2026-11-25T11:15:45 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4.1-flash-1017 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 21 |
| Answers lost (plain sentences shown instead) | 29 (28 on empty reply, 1 on 2_numerals_cited) |
| Passed on the first try | 15 |
| Writer calls | 81 |
| Seconds per answer, middle | 0.0 |
| Findings used, of those handed (middle) | 9 of 11 |
| Words per answer, middle | 394 |
| Words per answer, most | 644 |
| Sentences per answer, middle | 12 |
| Words per sentence, middle | 32.7 |
| Sentences over 25 words | 70% |
| Figures per answer, middle | 74 |
| Figures per sentence, middle | 5.7 |
| Sentences with more than 2 figures | 76% |
| Share of the handed figures that appear, middle | 90% |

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

- used 6 of 6 findings, 604 words, 17 sentences, 35.5 words per sentence, 96 figures, 90% of the handed figures, 1 tries
- place facts used (19 of 62): A1, A2, A3, A4, A5, A6, I4, J, A7, E2, E1, E5, E4, F1, F2, H1, H2, G3, G1

Laxmipur is not uniformly behind in this 20-GP sample, but it is behind on specific fronts. Laxmipur block has 808 planned activities, 7th most of 16 blocks (middle value 712), but 447 of them (55.3%) have no cost attached. Its planned cost is Rs 3.36 crore, 7th lowest of 16 (middle value Rs 4.48 crore), while Rs 1.88 crore has been sanctioned for activities with an approval on file, 6th highest (middle value Rs 1.51 crore), and Rs 1.75 crore has been spent on planned activities, 6th highest (middle value Rs 1.40 crore). Spending is 52.1% of planned cost, 3rd highest of 16 (middle value 36.6%). Because Laxmipur block has 1 Gram Panchayat in the data, these GP-level figures describe the block’s recorded position: 808 activities, Rs 3.36 crore planned, Rs 1.75 crore spent, 52.1% of the plan. The qualification is that spending is still Rs 1.61 crore below plan in absolute terms.

That below-plan gap is broad rather than concentrated by theme, focus area, year or asset category. The largest slices are Theme 4 - Water Sufficient Village at 32.0% (Rs 51.55 lakh below plan) and Theme 6 - Self-sufficient Infrastructure in Village at 28.7% (Rs 46.21 lakh), with the remaining five themes together at Rs 63.17 lakh; drinking water at 29.9% (Rs 48.04 lakh) and sanitation at 27.5% (Rs 44.29 lakh), with the remaining 23 focus areas at Rs 68.60 lakh; 2025-2026 at 40.9% (Rs 65.79 lakh) and 2023-2024 at 38.2% (Rs 61.40 lakh), with the remaining four years at Rs 33.74 lakh; and drinking water supply structure at 21.7% (Rs 34.96 lakh) and liquid waste management at 14.4% (Rs 23.14 lakh), with the remaining 21 asset categories at Rs 1.03 crore. As ratios, Theme 4 is 48.1%, drinking water is 49.9% and drinking water supply structure is 36.0%.

The most concentrated reconciliation signal is by sanctioning authority: rows with no sanctioning authority on file account for 90.1% of the below-plan gap (Rs 1.45 crore), while Sarpanch accounts for Rs 15.98 lakh; 642 rows carry no sanctioning authority and are counted in that (not recorded) group. Separately, spending measured against sanction totals is Rs 15.98 lakh below sanction across focus areas, with drinking water accounting for 62.1% (Rs 9.93 lakh below sanction) and the remaining 24 focus areas Rs 6.06 lakh; drinking water is 82.8% against sanction.

Completion and record-completeness also need review: no works are marked completed, while 167 are marked ongoing, 4th most of 16 (middle value 104); 90 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 96.18 lakh of their Rs 1.06 crore planned cost spent (91.0%). Laxmipur is not behind on photo evidence: 158 activities have photo evidence (312 uploads), 3rd most of 16 (middle value 83). Only 166 of 808 activities (20.5%) have an administrative approval on file, 5th most of 16 (middle value 104), and 166 have a technical approval; a missing approval record does not by itself mean an activity is unapproved. Five activities have an approval cost recorded with no approval record, and 73 activities have no LSDG theme mapped, with planned cost Rs 5.31 lakh. For payment reconciliation, 46.1% of payments are linked to a planned activity, 8th lowest of 16 (middle value 46.5%), and the cashbook shows Rs 3.85 crore received and Rs 3.80 crore paid out.

So the answer is: Laxmipur is not behind on utilisation rate in this sample, but it is behind on the absolute plan-to-spend gap, on completion/status recording, and on key record linkages, with the below-plan gap mostly sitting in rows without a recorded sanctioning authority and, against sanctions, disproportionately in drinking water.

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

- used 7 of 7 findings, 459 words, 13 sentences, 35.3 words per sentence, 76 figures, 88% of the handed figures, 1 tries
- place facts used (17 of 59): A1, A2, A3, A4, A5, A6, A7, I4, J, F1, F2, E4, E2, E1, E3, E5, G3

Yes. Lahunipara is an exception in the sample, but the exception is a repeated departure from common block-level patterns in work/output mix and in spending against plan rather than a single odd result. Its planning scale is low: 582 planned activities, the 6th fewest of 16 blocks (middle value 712), with 356 (61.2%) having no cost attached; planned cost is Rs 1.66 crore, the lowest of 16 blocks (middle value Rs 4.48 crore); sanctioned amount is Rs 99.95 lakh, the 3rd lowest of 16 blocks (middle value Rs 1.51 crore); and spending is Rs 75.12 lakh, the 2nd lowest of 16 blocks (middle value Rs 1.40 crore). At the same time, spending is 45.3% of planned cost, the 7th highest of 16 blocks (middle value 36.6%), and is Rs 90.62 lakh below plan.

The repeated exception is in category patterns. In most blocks, Maintenance and New/Fresh lead in untied-grant planning (13/16) and planned cost (14/16), and are lowest in spending against plan (14/16); Lahunipara shows a different pattern on each of these type-of-work comparisons. Likewise, Code 101 and Code 105 lead in untied-grant planning (15/16), planned cost (15/16), and spending in the general component (14/16), and are lowest in spending against plan (14/16); Lahunipara shows a different pattern, or for spending against plan has Code 101 and Code 104 lowest rather than the common Code 101/Code 105 pattern.

A key reading caveat is that the block has 1 Gram Panchayat in the data, Haldikudar, whose figures match the block totals: 582 activities, Rs 1.66 crore planned, Rs 75.12 lakh spent, 45.3% of the plan. Record completeness and work status also warrant attention: 94 of the 582 activities (16.2%) have an administrative approval on file, the 6th fewest of 16 blocks (middle value 104), and 94 activities have a technical approval on file; 53 activities have photo evidence (424 uploads), the 3rd fewest of 16 blocks (middle value 83); no works are marked completed; 92 works are marked ongoing, the 6th fewest of 16 blocks (middle value 104); and 9 works are marked abandoned, with Rs 9.50 lakh planned on them, 5 of them planned in 2020-2021. A missing approval on file is not proof of an unapproved activity; the record may simply be missing. Of works planned in 2022-2023 or earlier, 57 are still marked ongoing, with Rs 40.99 lakh of their Rs 56.42 lakh planned cost spent (72.7%). Payment linkage is relatively strong: 73.7% of payments are linked to a planned activity, the 4th highest of 16 blocks (middle value 46.5%). In short, Lahunipara is an exception to the common category patterns; the block-level record also points to reconciliation needs in planning detail, approvals/photo evidence, and old ongoing/abandoned works, while its spend-to-plan ratio is above the middle value.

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

- used 8 of 8 findings, 707 words, 16 sentences, 44.2 words per sentence, 116 figures, 93% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (18 of 64): A1, A2, A3, A5, A6, A7, F1, F2, D, A4, H2, E4, E1, E2, E3, E5, D, G1

In Sundargarh, start with the scale of activity and the completeness of cost and approval records: the district has 1,129 planned activities, the 5th most of 9 districts, with a middle value of 1,129, but 623 of them (55.2%) have no cost attached, and planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts against a middle value of Rs 5.95 crore. Spending is Rs 1.69 crore, the 3rd lowest of 9 districts against a middle value of Rs 2.17 crore, yet it is 43.5% of planned cost, the 3rd highest of 9 districts against a middle value of 35.9%, leaving spending Rs 2.19 crore below plan.

The approval trail is thin in the records: 162 of the 1,129 activities (14.3%) have an administrative approval on file, the 3rd fewest of 9 districts against a middle value of 181, and 162 activities have a technical approval on file; approvals on file are recorded as Sarpanch 123, Gram Panchayat 37 and BDO 2; sanctioned amount for activities with an approval on file is Rs 2.07 crore, the 3rd lowest of 9 districts against a middle value of Rs 2.33 crore. A missing approval should not be read as proof of an unapproved activity; the record may simply be missing. The sanctioning-authority field is also incomplete: 967 entries carry no sanctioning authority on file and account for Rs 1.81 crore of the Rs 2.19 crore shortfall against plan (82.8%). Separately, 99 activities have no LSDG theme mapped, with planned cost of Rs 33.62 lakh, and 103 activities have photo evidence (603 uploads), the 3rd fewest of 9 districts against a middle value of 166.

Works status also merits reconciliation: 160 works are marked ongoing, the 4th fewest of 9 districts against a middle value of 181; no works are marked completed; 17 works are marked abandoned, with Rs 29.26 lakh planned on them, and 7 of them were planned in 2021-2022. In addition, 95 works planned in 2022-2023 or earlier are still marked ongoing, and Rs 94.33 lakh of their Rs 1.18 crore planned cost has been spent (80.3%).

The spending shortfall against plan and sanction has specific GP and focus-area figures to check: against plan, the Rs 2.19 crore shortfall across 2 Gram Panchayats is split between Karuabahal at 58.6% (Rs 1.28 crore below plan) and Haldikudar at 41.4% (Rs 90.62 lakh below plan), with Karuabahal at 42.2% as a ratio rather than an amount. Against sanction, the Rs 37.66 lakh shortfall is split between Haldikudar at 65.9% (Rs 24.83 lakh below sanction) and Karuabahal at 34.1% (Rs 12.82 lakh below sanction), with Haldikudar at 75.2% as a ratio rather than an amount. By focus area, the plan shortfall is led by Drinking water at 29.4% (Rs 64.45 lakh below plan), then Sanitation at 25.2% (Rs 55.17 lakh below plan), with the remaining 25 accounting for Rs 99.40 lakh, and Drinking water at 38.1% as a ratio; against sanction, it is led by Sanitation at 32.6% (Rs 12.29 lakh below sanction), then Drinking water at 23.3% (Rs 8.79 lakh below sanction), with the remaining 25 accounting for Rs 16.58 lakh, and Sanitation at 67.2% as a ratio.

Grant mapping and payment linkage are another review track: of planned cost, Rs 1.29 crore is tied grant (33.3%) and Rs 2.59 crore is untied grant (66.7%). Untied grant planned totals Rs 2.59 crore across 7 LSDG themes and is concentrated: Theme 6 - Self-sufficient Infrastructure in Village accounts for 52.9% (Rs 1.37 crore), while holding 20.9% of the 1,129 activities behind these totals, and the other 6 themes together account for Rs 1.22 crore. Across 27 focus areas, untied grant planned is spread without one standing out: Roads is the largest at 22.3% (Rs 57.84 lakh) while holding 2.1% of the 1,129 activities behind these totals, then Drinking water at 13.8% (Rs 35.67 lakh), with the remaining 25 accounting for Rs 1.65 crore. Voucher-linked spending totals Rs 1.69 crore: Roads is 23.6% (Rs 39.90 lakh) and Drinking water 23.5% (Rs 39.63 lakh), with the remaining 25 accounting for Rs 89.33 lakh. On the payment side, the cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid out, and 66.5% of payments are linked to a planned activity,

What the officer sees instead:

```
Sundargarh district
- Sundargarh district has 1,129 planned activities, the 5th most of 9 districts. The middle value for these 9 is 1,129.
- 623 of them (55.2%) have no cost attached.
- Its planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 1.69 crore on planned activities, the 3rd lowest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 43.5% of the planned cost, the 3rd highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 2.19 crore below plan.
- 162 of the 1,129 activities (14.3%) have an administrative approval on file, the 3rd fewest of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 162 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 123, Gram Panchayat 37, BDO 2.
- Rs 2.07 crore has been sanctioned for the activities with an approval on file, the 3rd lowest of 9 districts. The middle value is Rs 2.33 crore.
- 99 activities have no LSDG theme mapped; their planned cost is Rs 33.62 lakh.
- 103 activities have photo evidence (603 uploads), the 3rd fewest of 9 districts. The middle value is 166.
- 160 works are marked ongoing, the 4th fewest of 9 districts. The middle value is 181.
- No works are marked completed.
- 17 works are marked abandoned, with Rs 29.26 lakh planned on them. 7 of them were planned in 2021-2022.
- 95 works planned in 2022-2023 or earlier are still marked ongoing. Rs 94.33 lakh of their Rs 1.18 crore planned cost has been spent (80.3%).
- Of the planned cost, Rs 1.29 crore is tied grant (33.3%) and Rs 2.59 crore is untied grant (66.7%).
- Its cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid out.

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

- used 8 of 8 findings, 644 words, 21 sentences, 30.7 words per sentence, 126 figures, 88% of the handed figures, 2 tries
- place facts used (23 of 62): A1, A2, A3, A4, A5, A6, A7, I4, J, B, B, G1, H2, F1, F2, H1, E4, G3, D, E1, E2, E3, E5

Kandhamal’s recorded portfolio in this sample is small and spends well below its plan. It has 573 planned activities, the 2nd fewest of 9 districts (middle value 1,129), and 241 of them (42.1%) have no cost attached. Planned cost is Rs 3.48 crore, the 2nd lowest of 9 (middle Rs 5.95 crore); sanctioned amount is Rs 1.14 crore, the lowest of 9 (middle Rs 2.33 crore); spending is Rs 58.17 lakh, the lowest of 9 (middle Rs 2.17 crore), equal to 16.7% of planned cost, the lowest of 9 (middle 35.9%), and Rs 2.90 crore below plan. The data covers 1 block and 1 Gram Panchayat, with Khajuripada block carrying the 573 activities, Rs 3.48 crore planned, Rs 58.17 lakh spent and 16.7% of the plan.

The costless records are concentrated in 2023-2024: there are 241 costless activities across 6 fiscal years, 167 of them in 2023-2024 (69.3%), and 74 across the remaining 5. That year had 241 activities (167 with no cost), Rs 87.75 lakh planned and Rs 9.95 lakh spent, or 11.3% of the plan, while 2025-2026 had 106 activities (42 with no cost), Rs 1.06 crore planned and Rs 5.10 lakh spent, or 4.8% of the plan. Spending linked to a planned activity totals Rs 51.44 lakh across 6 fiscal years, with the largest share in 2025-2026 at 30.1% (Rs 15.49 lakh), then 2024-2025 at 25.9% (Rs 13.34 lakh), and the remaining 4 at Rs 22.61 lakh. The cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out.

A second pattern is incomplete metadata on the record. 437 activities (76.3%) have no scheme on file, leaving 136 across the remaining 2 scheme values, and 437 (76.3%) have no fund component on file, leaving 136 across the remaining 3. 34 activities have no LSDG theme mapped, with Rs 5.70 lakh planned. Only 136 of 573 activities (23.7%) have an administrative approval on file, the 2nd fewest of 9 (middle 181), and 136 have a technical approval on file; a missing approval record is not evidence that an activity is unapproved, since the record may simply be missing. Two activities have an approval cost recorded with no approval record, and photo evidence exists for 75 activities (239 uploads), the fewest of 9 (middle 166). Payments linked to a planned activity are 47.0%, the 5th highest of 9, with the middle value also 47.0%, and approvals on file are recorded as Sarpanch 135 and S 1.

Work-status records also warrant reconciliation. 132 works are marked ongoing, the 2nd fewest of 9 (middle 181); 3 are marked completed out of 17 in the whole sample; 17 are marked abandoned, with Rs 24.81 lakh planned on them, and 16 of these were planned in 2022-2023; 42 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 24.82 lakh spent of Rs 38.51 lakh planned (64.4%).

Where costs and themes are recorded, they are concentrated. Untied-grant planning totals Rs 2.80 crore across 7 theme values, with Theme 6 - Self-sufficient Infrastructure in Village at 67.9% (Rs 1.90 crore) and the other 6 at Rs 89.87 lakh. Planned cost is largest for Drinking water at 25.7% (Rs 89.50 lakh) and Maintenance of community system at 19.8% (Rs 68.83 lakh), with the remaining 23 focus areas at Rs 1.90 crore; tied grant is Drinking water at 57.6% (Rs 39.48 lakh) and Sanitation at 42.4% (Rs 29.01 lakh). Ongoing works are spread across 7 themes, with Theme 4 - Water Sufficient Village at 40.2% (53 activities), Theme 5 - Clean and Green Village at 28.0% (37), and the remaining 5 at 42. For the next review, these patterns point to reconciling costless and missing-metadata activities, verifying approval, photo and status records including the abandoned and long-running works, and seeking an account of the low spend against plan and the concentration of untied grant in Theme 6.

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

- used 4 of 11 findings, 140 words, 3 sentences, 46.7 words per sentence, 16 figures, 25% of the handed figures, 1 tries

Drinking water and Sanitation lead tied-grant planning among focus area values in 19/20 Gram Panchayats, with Bheden the exception where Roads and Sanitation lead; in 7/9 districts they are lowest in spending measured against sanction among focus area values, with exceptions Ganjam (Maintenance of community system and Sanitation lowest) and Rayagada (GP Office Infrastructure and Sanitation lowest). Untied-grant planning is led by Theme 6 - Self-sufficient Infrastructure in Village in 18/20 Gram Panchayats, except Boipariguda (Unmapped LSDG theme highest) and Kalimela (Theme 4 - Water Sufficient Village highest).

In Theme 4 - Water Sufficient Village, spending measured against sanction is Rs 1.39 crore below sanction across 13 asset category values; Drinking water supply structure accounts for 47.8% (Rs 66.60 lakh below sanction) and Water Sources & Structures 38.0% (Rs 53.00 lakh below sanction), with the remaining 11 together at Rs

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

- used 8 of 8 findings, 287 words, 7 sentences, 41.0 words per sentence, 48 figures, 100% of the handed figures, 1 tries

Sanction records and Sarpanch-sanctioned amounts are spread across 9 districts without one district standing out: 2,040 sanction records include Bargarh at 17.7% (362) and Ganjam at 17.5% (356), with the remaining 7 together accounting for 1,322; Sarpanch-sanctioned amount totals Rs 16.77 crore, with Khordha at 21.7% (Rs 3.64 crore), Koraput at 19.0% (Rs 3.19 crore), and the remaining 7 together at Rs 9.94 crore. The breakdowns also show these totals aligning with each district’s share of the underlying vouchers or activities: Bargarh holds 18.1% of the 8,529 vouchers against 17.7% of sanction records, and Khordha holds 23.3% of the 1,319 activities against 21.7% of Sarpanch-sanctioned amount. By contrast, BDO-sanctioned amount is concentrated: Rs 5.36 crore across 4 districts, with Bargarh accounting for 68.8% (Rs 3.69 crore) and the remaining 3 together accounting for Rs 1.68 crore; Bargarh also holds 66.0% of the 347 activities behind these totals against 68.8% of sanctioned amount.

Within the fiscal year, sanctioned amount is decreasing in 5/9 districts, with Kandhamal increasing over the fiscal year, Khordha and Ganjam showing no clear pattern, and 1 other district. Average sanctioned amount per Gram Panchayat-year shows the same broad pattern: decreasing in 5/9 districts, with Kandhamal increasing, Khordha and Ganjam showing no clear pattern, and 1 other district.

Across most districts, sanctioned amount is associated with particular output and work-type categories: Code 101 has the highest sanctioned amount in 7/9 districts, Code 101 and Code 105 lead in 8/9 districts, and New/Fresh has the highest sanctioned amount among type of work values in 7/9 districts. Khordha and Ganjam are recurring exceptions, showing different patterns for Code 101 and New/Fresh, while Malkangiri is the exception where Code 101 and Code 104 lead among output type values.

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

- used 15 of 15 findings, 620 words, 18 sentences, 34.4 words per sentence, 94 figures, 95% of the handed figures, 2 tries

In this 20-Gram-Panchayat sample, untied grant planning is mostly infrastructure-facing. Within Theme 6 - Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore; Public Works accounts for 99.7% (Rs 29.98 crore), while Beneficiary Oriented Programmes accounts for Rs 9.00 lakh. Within the same theme, 62.6% of untied grant planned (Rs 18.84 crore) is under scheme values recorded as (not recorded), the remaining four scheme values together account for Rs 11.24 crore, and 4,036 rows carry no scheme on file. Theme 6 has the highest untied grant planned among LSDG themes in 18 of 20 GPs, with Boipariguda (Unmapped LSDG theme highest) and Kalimela (Theme 4 - Water Sufficient Village highest) as exceptions. New/Fresh is the highest type of work by untied grant planned in 6 of 7 LSDG theme values, with Theme 1 - Poverty Free and Enhanced Livelihoods Village showing no clear pattern; across 8 of 9 districts, Maintenance and New/Fresh lead, with Sundargarh showing a different pattern. Codes 101 and 105 lead among output type values in 18 of 20 GPs, except Boipariguda (101 and 103 lead) and Haldikudar (different pattern), and across all social composition groups ALL/ General public accounts for the majority of untied grant planned.

Within Theme 8 - Village with Good Governance, untied grant planned totals Rs 3.57 crore and is concentrated in Buildings at 74.2% (Rs 2.64 crore), while the other four asset categories together account for Rs 92.15 lakh. By focus area, GP Office Infrastructure accounts for 57.3% (Rs 2.04 crore) and Poverty allevation programme 42.7% (Rs 1.52 crore). Recorded spending in Theme 8 also leans to untied: general-component spending totals Rs 1.35 crore, of which untied is 88.3% (Rs 1.19 crore), with the remaining two grant values together at Rs 15.81 lakh; voucher-linked spending totals Rs 1.15 crore, of which untied is 92.9% (Rs 1.07 crore), with the remaining two at Rs 8.14 lakh. In both spending views, 1,681 rows carry no tied/untied grant on file and account for Rs 0. Spending measured against sanction is Rs 21.03 lakh below sanction across the three grant values; untied accounts for 63.5% of that gap (Rs 13.35 lakh below sanction), Other accounts for 36.5% (Rs 7.67 lakh below sanction), (not recorded) accounts for Rs 0, and as a ratio Untied is 88.9%.

Concentration is also visible in particular GPs and categories. Within Rural housing, untied grant planned totals Rs 2.23 crore across 20 GPs; Boipariguda accounts for 95.7% (Rs 2.13 crore) and the remaining 19 together account for Rs 9.50 lakh. Within Beneficiary Oriented Programmes, untied grant planned totals Rs 3.44 crore; Boipariguda accounts for 66.4% (Rs 2.29 crore) and the remaining 19 together account for Rs 1.16 crore. Under the Uncategorised asset category, untied grant planned totals Rs 17.92 crore across 30 focus areas and is spread without one standing out: Maintenance of community system is largest at 21.0% (Rs 3.77 crore), Rural housing is 12.4% (Rs 2.23 crore), and the remaining 28 together account for Rs 11.92 crore.

The activity counts behind these totals do not move in step with the amounts: Buildings holds 7.2% of 1,748 Theme 8 activities against 74.2% of untied grant planned; GP Office Infrastructure holds 6.2% of activities against 57.3%; Public Works holds 80.8% of 4,693 Theme 6 activities against 99.7%; and Boipariguda holds 2.0% of 305 Rural housing activities against 95.7% and 4.5% of 3,286 Beneficiary Oriented activities against 66.4%. In Theme 8 spending, Untied holds 94.0% of the 67 activities against 88.3% of general-component spending, 92.9% of voucher-linked spending, and 63.5% of the below-sanction amount, with a ratio of 88.9%. These patterns point to reviewing missing scheme/grant records and the GP/category concentrations rather than assuming a single uniform pattern of untied-fund use.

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

- used 17 of 17 findings, 421 words, 14 sentences, 30.1 words per sentence, 74 figures, 90% of the handed figures, 1 tries

On technical approval, the theme-level findings show 656 activities in Theme 6 - Self-sufficient Infrastructure in Village, 571 in Theme 4 - Water Sufficient Village, and 67 in Theme 8 - Village with Good Governance. In Theme 6, XV Finance Commission is 52.4% (344 activities) and 5TH STATE FINANCE COMMISSION is 45.4% (298 activities), with the remaining 3 schemes accounting for 14 activities. In Theme 4, XV Finance Commission is 83.2% (475 activities) and the remaining 4 schemes account for 96. In Theme 8, 5TH STATE FINANCE COMMISSION is 50.7% (34 activities), XV Finance Commission is 44.8% (30 activities), and the remaining 4 schemes account for 3. Across fiscal years, XV Finance Commission accounts for the majority of activities with technical approval in 5/6 years, with 2024-2025 the exception.

Sarpanch accounts for 63.0% (413 activities) of Theme 6 technical-approval activities, with the remaining 11 authorities accounting for 243, and Sarpanch accounts for the majority of technical-approval activities across all fiscal years. Drinking water and Sanitation lead as the focus area across all fiscal years, Tied Grant is highest among fund components across all social composition groups, and Mixed is the majority social composition group across all fiscal years. Other is the lowest among tied or untied grant values across all social composition groups, and for 2/3 social composition groups technical-approval records peak at 2024-2025, with Mixed showing no clear pattern.

Code 101 accounts for the majority of technical-approval activities in 19/20 Gram Panchayats, with Chikilli the exception; Code 101 and Code 105 lead in 7/9 districts, while Sundargarh and Malkangiri have Code 101 and Code 104 leading. WORK ONGOING accounts for the majority in 17/20 Gram Panchayats, with Boipariguda, Chikilli and Laxmipur as exceptions. Code 110 has only 2 activities across the 20 Gram Panchayats, with Boipariguda and Kalimela at 50.0% (1 activity) each. Chikilli is also the lowest Gram Panchayat for technical-approval activities in 5/6 fiscal years, with 2023-2024 the exception.

Population-band patterns vary by theme: in 6/7 LSDG themes, the 10,000 people and above and Under 2,500 people bands have the lowest technical-approval activities, while in Theme 1 - Poverty Free and Enhanced Livelihoods Village the lowest are 5,000 to 10,000 people and Under 2,500 people. For record reconciliation, Theme 6 has 4,036 records with no scheme on file and 4,036 with no sanctioning authority on file, though these account for 0 activities with technical approval; Theme 4 has 1,002 records with no scheme on file and Theme 8 has 1,681, also accounting for 0 activities with technical approval.

### MEA-05 - How is the tied grant behaving?

- used 20 of 20 findings, 532 words, 10 sentences, 53.2 words per sentence, 94 figures, 60% of the handed figures, 1 tries

In this 20-Gram-Panchayat sample, tied grant planning is broadly spread overall, but specific years, work slices and sanctioning-authority records show concentration or gaps. At fund-component level, tied grant planned totals Rs 10.91 crore across 19 Gram Panchayats, with the largest share only Sharagada at 10.3% (Rs 1.13 crore), followed by Biswamathpur at 7.6% (Rs 82.71 lakh), and the remaining 17 together accounting for Rs 8.96 crore. Year-wise, 2020-2021 totals Rs 3.12 crore across 20 Gram Panchayats, with Bheden largest at 9.7% (Rs 30.39 lakh); 2021-2022 totals Rs 3.26 crore, with Sharagada largest at 10.7% (Rs 34.77 lakh); 2022-2023 totals Rs 3.13 crore, with Sharagada largest at 13.3% (Rs 41.72 lakh); 2023-2024 totals Rs 2.46 crore, with Govindapur largest at 6.9% (Rs 16.94 lakh); 2024-2025 totals Rs 2.52 crore, with Sharagada largest at 7.2% (Rs 18.25 lakh); and 2025-2026 totals Rs 3.18 crore, with Bheden largest at 25.0% (Rs 79.27 lakh).

Concentration is more visible in particular work slices. New/Fresh tied grant planned totals Rs 11.58 crore across 20 Gram Panchayats, with Bheden largest at 13.3% (Rs 1.54 crore) and Kalimela next at 7.3% (Rs 85.05 lakh); Maintenance totals Rs 5.49 crore, with Sharagada largest at 22.7% (Rs 1.24 crore) and Andhrua next at 10.5% (Rs 57.86 lakh); WORK ONGOING totals Rs 10.98 crore, with Sharagada largest at 8.7% (Rs 95.21 lakh) and Kalimela next at 6.8% (Rs 74.46 lakh); and Activity Approved totals Rs 4.36 crore, with Bheden largest at 19.5% (Rs 84.86 lakh) and Boipariguda next at 7.2% (Rs 31.51 lakh). A sharper exception appears in the “st” category of who the work is for: tied grant planned totals Rs 26.16 lakh across 5 Gram Panchayats, and Kalyansinghpur accounts for 95.8% of it (Rs 25.07 lakh).

On sanctioning authority, Sarpanch accounts for the majority of tied grant planned in 5 of 6 fiscal years, with 2020-2021 as the exception; at fund-component level, Sarpanch accounts for 56.7% (Rs 6.19 crore) across seven sanctioning authority values. Missing authority records are material in some slices: in 2020-2021, “(not recorded)” is 35.7% (Rs 1.11 crore) and Sarpanch is 32.1% (Rs 1.00 crore), with 209 rows lacking sanctioning authority; in Theme 5 - Clean and Green Village, tied grant planned totals Rs 8.82 crore across eight sanctioning authority values, with “(not recorded)” at 45.6% (Rs 4.02 crore) and Sarpanch at 28.9% (Rs 2.55 crore), with 1,507 rows lacking sanctioning authority; and in Sharagada, tied grant planned totals Rs 1.50 crore across three sanctioning authority values, Gram Panchayat accounts for 63.4% (Rs 95.21 lakh), and 827 rows carry no sanctioning authority and account for Rs 37.70 lakh.

Output-type patterns are consistent but not universal: Code 101 accounts for the majority of tied grant planned across all Gram Panchayats, and Code 101 and Code 105 lead among output type values in 18 of 20 Gram Panchayats, with Dadhapatna and Dutimendi showing a different pattern. For works under Gram Panchayat sanctioning authority, spending measured against plan totals Rs 52.53 lakh below plan across three tied or untied grant values; Tied accounts for Rs 29.10 lakh below plan (55.4%), Untied for Rs 22.69 lakh below plan (43.2%), and Other for Rs 72,855 below plan; as a ratio, Tied is 78.2%.

### MEA-06 - Findings on untied grant

- used - of 13 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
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

- used 19 of 19 findings, 360 words, 11 sentences, 32.7 words per sentence, 84 figures, 67% of the handed figures, 1 tries

In this 20-Gram-Panchayat sample, receipt vouchers total 3,911 across 20 Gram Panchayats over the whole GP money-flow record, with the largest GP, Bheden, at 12.7% (498 vouchers) and Itipur next at 9.9% (388 vouchers). The same 3,911 vouchers across 16 blocks are led by Bhubaneswar at 25.9% (1,013 vouchers) and Rangeilunda at 14.1% (550 vouchers). Cashbook money received totals Rs 66.48 crore across 20 Gram Panchayats, with Andhrua largest at 10.2% (Rs 6.79 crore) and Bheden next at 9.2% (Rs 6.08 crore). Fiscal-year GP views also generally show no single GP dominating: in 2024-25 the largest was Mendarajpur at 14.1% (78 vouchers), followed by Biswamathpur at 13.5% (75 vouchers); in 2022-23, Andhrua was at 15.0% (94 vouchers) and Kalimela at 14.9% (93 vouchers); in 2021-22, Barimunda was at 16.0% (124 vouchers) and Bheden at 13.9% (108 vouchers). Specific views show larger single shares: within Bargarh, Bheden accounts for 68.7% of 725 receipt vouchers (498 vouchers) across four Gram Panchayats; in 2025-26, Rangeilunda is largest among 16 blocks at 28.7% of 565 receipt vouchers (162 vouchers), followed by Bhubaneswar at 17.7% (100 vouchers). Across fiscal years, Bhubaneswar has the highest cashbook money received among blocks in most fiscal years (4/6), with no clear pattern in 2024-25 and a different pattern in 2025-26.

Receipt timing is not flat: in 2023-24, 2024-03 accounted for 61.3% of 573 receipt vouchers (351 vouchers); in 2025-26, 2026-03 accounted for 51.5% of 565 receipt vouchers (291 vouchers); in 2020-21, 2021-03 accounted for 31.9% of 816 receipt vouchers (260 vouchers), with 2020-12 next at 10.9% (89 vouchers). At GP level, Mendarajpur’s 260 receipt vouchers over 72 calendar months had 2025-03 at 27.7% (72 vouchers) and 2026-03 at 21.2% (55 vouchers). Across most population size bands (3/4), both receipt vouchers and cashbook money received show a 12-month seasonal pattern over calendar month, with the 10,000-and-above band showing a different pattern. For most time-unit views (2/3), cashbook money received and average receipt amount are increasing over several measures, but for fiscal year there is no clear pattern.

Across all fiscal years, the 2,500-5,000 and 5,000-10,000 population bands lead among population size bands in cashbook money received and in receipt vouchers.

### MEA-08 - Any pattern in payments?

- used 14 of 14 findings, 394 words, 13 sentences, 30.3 words per sentence, 75 figures, 94% of the handed figures, 2 tries

Most payment views show a recurring 12-month seasonal pattern: across 2/3 of time-unit views, cashbook money paid out, payment vouchers and average payment amount show this pattern, with the fiscal-year view consistently the exception showing no clear pattern. Across 3/4 population-size bands, cashbook money paid out shows a calendar-month seasonal pattern, with the 10,000-and-above band different; across 2/3 social-composition groups, cashbook money paid out shows calendar-month seasonality except SC-majority (no clear pattern), and payment vouchers show calendar-month seasonality except SC-majority (different pattern). Payment vouchers also show an increasing pattern over several measures across 2/3 time-unit views, with fiscal year again the exception.

At aggregate level, the 72-month totals are broadly spread rather than dominated by one month. Planned-activity spending totals Rs 24.00 crore across 72 calendar months; the largest month is 2025-03 at 4.4% (Rs 1.05 crore), then 2026-03 at 4.2% (Rs 99.60 lakh), and the remaining 70 months account for Rs 21.95 crore. Payment vouchers total 8,529 across 72 calendar months; the largest is 2026-03 at 5.8% (493 vouchers), then 2025-03 at 5.1% (436 vouchers), with the remaining 70 at 7,600 vouchers. Cashbook money paid out totals Rs 68.58 crore across 72 calendar months; the largest is 2022-03 at 6.6% (Rs 4.49 crore), then 2026-03 at 5.9% (Rs 4.02 crore), with the remaining 70 at Rs 60.06 crore. Across 20 Gram Panchayats, cashbook money paid out is also spread: the largest is Andhrua at 10.0% (Rs 6.89 crore), then Sharagada at 9.2% (Rs 6.34 crore), and the remaining 18 account for Rs 55.35 crore; Andhrua holds 10.4% of the 8,529 vouchers against 10.0% of cashbook money paid out.

Local and block records are where month-level concentrations stand out and should be checked against supporting records. In block Rangeilunda, payment vouchers are largest in 2026-03 at 19.5% (184 vouchers), then 2025-03 at 18.6% (176 vouchers), with the remaining 70 at 585 vouchers. In Gram Panchayat Mendarajpur, cashbook money paid out is largest in 2026-03 at 18.5% (Rs 63.42 lakh), then 2025-03 at 14.8% (Rs 50.85 lakh), with the remaining 70 at Rs 2.29 crore. In Gram Panchayat Andhrua, payment vouchers are largest in 2025-07 at 15.2% (134 vouchers), then 2025-03 at 7.0% (62 vouchers), with the remaining 70 at 688 vouchers. These are breakdowns of recorded totals, not mined patterns, so they are prompts to reconcile records rather than explanations of why payments occurred.

### MEA-09 - Anything on administrative approval?

- used 17 of 17 findings, 445 words, 13 sentences, 34.2 words per sentence, 74 figures, 91% of the handed figures, 2 tries

In this sample, administrative approval is concentrated in particular output types. Code 101 accounts for the majority of activities with administrative approval in 19/20 Gram Panchayats, with Chikilli the exception; across districts, Code 101 and Code 105 lead in 7/9, while Sundargarh and Malkangiri show Code 101 and Code 104 leading. Code 105 totals 558 activities with administrative approval across 20 Gram Panchayats, spread with Sharagada at 11.1% (62 activities), Boipariguda at 9.9% (55 activities), and the remaining 18 together at 441 activities. Code 110 totals only 2 activities across 20 Gram Panchayats, split as Boipariguda at 50.0% (1 activities) and Kalimela at 50.0% (1 activities), with the remaining 18 together at 0 activities.

Within LSDG Theme 8 – Village with Good Governance, the 67 activities with administrative approval are concentrated by category: General accounts for 77.6% (52 activities) across four who-the-work-is-for values, with the remaining 3 together at 15 activities; GP Office Infrastructure accounts for 79.1% (53 activities) across two focus areas, with Poverty allevation programme at 14 activities; Public Works accounts for 100.0% (67 activities) across two activity types, with Beneficiary Oriented Programmes at 0 activities; and Untied accounts for 94.0% (63 activities) across three tied/untied grant values, with the remaining 2 together at 4 activities. The same 67 activities are spread across 16 blocks, with Laxmipur at 31.3% (21 activities), Rangeilunda at 14.9% (10 activities), and the remaining 14 together at 36 activities. For tied/untied grant, 1,681 rows carry no tied or untied grant on file and account for 0 activities.

Across sanctioning authority, Sarpanch accounts for the majority of activities with administrative approval in all fiscal years, and Sarpanch has the highest activities with administrative approval in 6/7 LSDG theme values, with Theme 1 – Poverty Free and Enhanced Livelihoods Village the exception. WORK ONGOING accounts for the majority among activity status values in 17/20 Gram Panchayats, with Boipariguda, Chikilli, and Laxmipur the exceptions. Drinking water and Sanitation lead among focus area values in all fiscal years, while XV Finance Commission accounts for the majority among scheme values in 5/6 fiscal years, with 2024-2025 the exception. Chikilli has the lowest activities with administrative approval among Gram Panchayats in 5/6 fiscal years, with 2023-2024 the exception, and Chikilli is also the exception to the Code 101 majority pattern. Average administrative approval records per Gram Panchayat-year peak at 2024-2025 in 2/3 social composition groups, with Mixed the exception.

In the Gram Panchayat Profile – Who Lives There and What They Have, 2,101 approval records fall across two distance bands: Near accounts for 68.9% (1,448 approval records) and Far accounts for 653 approval records; Near holds 70.2% of the 12,704 activities behind these totals.

### MEA-10 - What has been found about training?

- used 17 of 17 findings, 512 words, 16 sentences, 32.0 words per sentence, 97 figures, 90% of the handed figures, 2 tries

Costless training accounts for 1,03,907 trainees across 20 Gram Panchayats, with Bandhpali at 26.9% (27,980 people), Bheden at 16.5% (17,155 people), and the remaining 18 together at 58,772 people; Bandhpali holds 7.6% of the 7,074 activities behind these totals. Costed training accounts for 23,681 trainees across 20 Gram Panchayats, with Hirlipali at 19.9% (4,714 people), Chikilli at 18.2% (4,306 people), and the remaining 18 together at 14,661 people; Hirlipali holds 3.8% of the 5,630 activities behind these totals. Within costed training, Theme 3 - Child Friendly Village accounts for 57.7% (13,658 people) of 23,681 trainees across 7 themes, with the remaining six together at 10,023 people. Within costless training, the largest themes are Theme 3 - Child Friendly Village at 35.5% (36,919 people) and Theme 6 - Self-sufficient Infrastructure in Village at 33.5% (34,767 people) of 1,03,907 trainees, with the remaining five together at 32,221 people.

Within Theme 8 - Village with Good Governance, trainees total 19,519 people across 6 fiscal years; 2023-2024 accounts for 58.7% (11,462 people), the remaining five together account for 8,057 people, and 2023-2024 holds 39.0% of the 1,748 activities behind these totals. Within the same theme, 19,519 trainees are divided across 2 activity types, with Public Works at 59.5% (11,618 people) and Beneficiary Oriented Programmes at 40.5% (7,901 people). Across 9 districts, Bargarh accounts for 73.9% (14,415 people) of Theme 8 trainees, the remaining eight districts together account for 5,104 people, and Bargarh holds 20.5% of the 1,748 activities behind these totals. Theme 8 focus-area records show Poverty allevation programme at 100.0% (19,519 people), GP Office Infrastructure at 0 people, and Poverty allevation programme holding 93.8% of the 1,748 activities behind these totals.

Missing metadata is a repeated feature of the training records. In Theme 8, (not recorded) scheme accounts for 100.0% (19,512 people), the remaining five scheme values together account for 7 people, and 1,681 records carry no scheme on file. In Theme 3 - Child Friendly Village, 50,577 trainees are recorded, the (not recorded) fund component accounts for 100.0% (50,577 people), and 996 records carry no fund component on file.

Within Theme 6 - Self-sufficient Infrastructure in Village, Health accounts for 51.5% (19,757 people) of 38,347 trainees across 8 focus areas, with the remaining seven together at 18,590 people. Theme 4 - Water Sufficient Village has 1,207 trainees across 20 Gram Panchayats; Dadhapatna accounts for 99.4% (1,200 people), the remaining 19 together account for 7 people, and Dadhapatna holds 4.6% of the 1,575 activities behind these totals. Within Gram Panchayat sanctioning authority, Technical training and vocational education accounts for 100.0% (152 people) of 152 trainees across 14 focus areas, with the remaining 13 together at 0 people. Across all social composition groups, Theme 3 - Child Friendly Village has the highest trainees among LSDG theme values, ALL/General public accounts for the majority of trainees among the intended-beneficiary categories, and Women and child development has the highest trainees among focus area values. In 17/20 Gram Panchayats, Activity Approved accounts for the majority of trainees among activity status values; Barimunda, Boipariguda, and Laxmipur show no clear pattern.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 370 words, 12 sentences, 30.8 words per sentence, 70 figures, 98% of the handed figures, 1 tries

Under XV Finance Commission, the 19 Gram Panchayats in these records show spending measured against plan at Rs 3.61 crore below plan, spread across the GPs without one standing out: Sharagada accounts for 18.7% (Rs 67.77 lakh below plan), Dutimendi for 11.0% (Rs 39.63 lakh below plan), and the remaining 17 together for Rs 2.54 crore below plan. Planned activities total 1,502 across the same 19 GPs, also without one standing out—Kalimela at 8.3% (125 activities), Laxmipur at 7.3% (109 activities), and the remaining 17 at 1,268 activities. Sharagada holds 4.7% of the 1,502 activities behind these totals, against 18.7% of spending measured against plan; as a ratio rather than an amount, Sharagada is 68.4%. Activities under approval total 9 across the 19 GPs, with Bandhpali at 33.3% (3 activities), Haldikudar at 22.2% (2 activities), and the remaining 17 at 4 activities.

The main XVFC money totals are close: planned cost is Rs 19.83 crore across the 19 GPs, sanctioned amount Rs 19.80 crore, and general-component spending Rs 19.51 crore. In planned cost, Sharagada is the largest GP at 10.8% (Rs 2.15 crore), Kalimela next at 7.1% (Rs 1.40 crore), and the remaining 17 at Rs 16.28 crore. In sanctioned amount, Sharagada is at 10.8% (Rs 2.15 crore), Kalimela at 7.0% (Rs 1.39 crore), and the remaining 17 at Rs 16.26 crore. In general-component spending, Sharagada is at 11.0% (Rs 2.15 crore), Kalimela at 7.1% (Rs 1.38 crore), and the remaining 17 at Rs 15.98 crore. Tied-grant planned totals are Rs 10.91 crore across the 19 GPs, with Sharagada at 10.3% (Rs 1.13 crore), Biswamathpur at 7.6% (Rs 82.71 lakh), and the remaining 17 at Rs 8.96 crore.

Across most fiscal years (5/6), XV Finance Commission has the lowest spending measured against plan among scheme values; 2024-2025 is the exception, with no clear pattern. In Govindapur, ongoing activities total 69 across 3 scheme values, with XV Finance Commission accounting for 72.5% (50 activities), the remaining 2 scheme values for 19 activities, and 470 entries with no scheme on file for 0 activities. For review attention, these patterns point to reconciling XVFC spending-against-plan positions—especially Sharagada’s share and the component totals—alongside the small set of activities under approval and the 2024-2025 exception.

### OPN-03 - Is drinking water getting its share of the money?

- used 12 of 12 findings, 399 words, 12 sentences, 33.2 words per sentence, 44 figures, 85% of the handed figures, 1 tries

Within the 20-Gram-Panchayat sample, drinking water is the dominant focus area in the water theme’s money records. It accounts for 86.6% of Theme 4 planned cost (Rs 17.40 crore of Rs 20.09 crore), 95.8% of general-component spending (Rs 7.92 crore of Rs 8.27 crore), 95.7% of sanctioned amount (Rs 7.70 crore of Rs 8.05 crore), and 99.6% of tied-grant planned amounts (Rs 8.42 crore of Rs 8.45 crore). Its untied-grant planned share is lower at 77.2% (Rs 8.98 crore of Rs 11.63 crore). Drinking water holds 87.7% of the 1,575 activities behind these totals; planned cost and general-component spending are broadly in line with or above that activity share, while tied-grant planning is far above it and untied-grant planning is below it.

The main reconciliation signal is the gap against plan and sanction. Within Theme 4, spending measured against plan is Rs 13.11 crore below plan across the two focus areas; drinking water accounts for 81.5% of that (Rs 10.69 crore below plan) and has a spending-against-plan ratio of 38.6%. Spending measured against sanction is Rs 1.39 crore below sanction; drinking water accounts for 94.1% (Rs 1.31 crore below sanction) and has a spending-against-sanction ratio of 83.0%. Across all social composition groups, drinking water has the highest voucher-linked spending among focus area values, while drinking water and sanitation are lowest in spending measured against plan.

The below-plan drinking-water gap is spread across all 20 Gram Panchayats without one standing out: the largest is Kalimela at 29.3% (Rs 3.13 crore below plan), then Boipariguda at 11.8% (Rs 1.26 crore below plan), and the remaining 18 together account for Rs 6.30 crore below plan. Kalimela holds 12.0% of the 1,381 activities behind these totals against 29.3% of the below-plan amount, and its ratio is 16.3%. Other records point to a consistent priority for drinking water and sanitation: in 19 of 20 GPs, drinking water and sanitation lead tied-grant planned among focus area values, with Bheden the exception where roads and sanitation lead; in 5 of 6 fiscal years, drinking water and sanitation lead voucher-linked spending, with 2025-2026 the exception.

Taken together, the sample does not show drinking water as a low-allocation area in the water theme; it shows drinking water as the dominant planned, sanctioned and voucher-linked focus area, with the main official attention point being the large recorded below-plan and below-sanction amounts concentrated in drinking water and spread across GPs.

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

- used 1 of 1 findings, 107 words, 4 sentences, 26.8 words per sentence, 11 figures, 100% of the handed figures, 1 tries

Within the recorded Gram Panchayat Profile totals, spending measured against plan is Rs 51.96 crore below plan across 16 blocks, spread across them without one standing out. The largest is Rangeilunda at 17.5% (Rs 9.11 crore below plan), then Kalimela at 11.3% (Rs 5.90 crore below plan); the remaining 14 blocks together account for Rs 36.96 crore below plan. Rangeilunda holds 9.2% of the 12,704 activities behind these totals, against 17.5% of spending measured against plan, and a group’s total grows with how much of the work it holds. This is a breakdown of recorded totals, not a mined pattern, and the parts add to the whole.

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

- used 3 of 3 findings, 175 words, 7 sentences, 25.0 words per sentence, 37 figures, 100% of the handed figures, 1 tries

Recorded Gram Panchayat Report Card by Year spending totals Rs 25.35 crore across 16 blocks and is spread without one block standing out. Bhubaneswar is the largest at 13.1% (Rs 3.33 crore), then Rangeilunda at 10.8% (Rs 2.73 crore); the remaining 14 blocks together account for Rs 19.29 crore. Bhubaneswar holds 10.4% of the 12,704 activities behind these totals, against 13.1% of spending.

The district-level totals are also dispersed across their blocks. In Ganjam, spending totals Rs 6.00 crore across 3 blocks: Rangeilunda at 45.5% (Rs 2.73 crore), Sheragada at 31.3% (Rs 1.88 crore), and Khallikote at Rs 1.39 crore; Rangeilunda holds 42.7% of the 2,723 activities against 45.5% of spending. In Bargarh, spending totals Rs 5.44 crore across 3 blocks: Barpali at 48.4% (Rs 2.64 crore), Bheden at 29.7% (Rs 1.62 crore), and Attabira at Rs 1.19 crore; Barpali holds 47.3% of the 3,062 activities against 48.4% of spending. In each case, the largest block’s spending share is close to its share of recorded activities (13.1% against 10.4%; 45.5% against 42.7%; 48.4% against 47.3%).

### T09 - How is the total split across districts?

- used 1 of 1 findings, 81 words, 4 sentences, 20.2 words per sentence, 11 figures, 100% of the handed figures, 1 tries

The recorded total is Rs 25.35 crore across 9 districts. The spread does not show one district standing out: Ganjam is largest at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore), and the remaining 7 districts together account for Rs 13.90 crore. For scale, Ganjam holds 21.4% of the 12,704 activities behind these totals, against 23.7% of spending. This is a breakdown of recorded totals, not a mined pattern, and the parts add up to the whole.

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

- used 1 of 1 findings, 80 words, 4 sentences, 20.0 words per sentence, 10 figures, 100% of the handed figures, 1 tries

Within the Tied Grant component, tied-grant planning totals Rs 10.91 crore across 6 fiscal years and is spread evenly, with no single fiscal year accounting for the total. The largest fiscal year, 2021-2022, holds 19.3% (Rs 2.11 crore), against an even share of 16.7%. For the 960 activities behind these totals, 2021-2022 holds 11.5% of activities but 19.3% of tied-grant planned. The finding describes an association in which a group’s total is larger where it holds more of the work.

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

- used 20 of 20 findings, 586 words, 15 sentences, 39.1 words per sentence, 120 figures, 79% of the handed figures, 2 tries

Under activity status WORK ABANDONED, planned money on abandoned works totals Rs 5.85 crore across 18 Gram Panchayats; Sharagada accounts for 20.3% (Rs 1.19 crore), Bheden for 15.0% (Rs 87.81 lakh), and the remaining 16 Gram Panchayats for Rs 3.78 crore. Under WORK ONGOING, planned money on abandoned works totals Rs 25.45 lakh across 20 Gram Panchayats, with Kalyansinghpur at 42.5% (Rs 10.81 lakh), Bandhpali at 37.9% (Rs 9.64 lakh), and the remaining 18 Gram Panchayats at Rs 5.00 lakh.

By type of work, New/Fresh records Rs 3.07 crore across 20 Gram Panchayats, with Bheden at 23.6% (Rs 72.52 lakh), Bandhpali at 16.9% (Rs 51.89 lakh), and the remaining 18 Gram Panchayats at Rs 1.82 crore. Maintenance records Rs 2.56 crore across 20 Gram Panchayats, with Sharagada at 43.1% (Rs 1.10 crore), Kalyansinghpur at 11.1% (Rs 28.39 lakh), and the remaining 18 Gram Panchayats at Rs 1.17 crore. Upgradation records Rs 38.49 lakh across 17 Gram Panchayats, with Chikilli at 47.1% (Rs 18.14 lakh), Hirlipali at 40.3% (Rs 15.50 lakh), and the remaining 15 Gram Panchayats at Rs 4.85 lakh. New/Fresh has the highest activities abandoned in 5 of 6 fiscal years, with 2022-2023 the exception where Maintenance is highest.

Theme-wise, Theme 6 records Rs 2.30 crore across 20 Gram Panchayats, with Sharagada at 33.8% (Rs 77.65 lakh), Kalyansinghpur at 11.2% (Rs 25.81 lakh), and the remaining 18 Gram Panchayats at Rs 1.26 crore. Theme 5 records Rs 1.87 crore across 20 Gram Panchayats, with Bheden at 17.4% (Rs 32.54 lakh), Sharagada at 10.8% (Rs 20.12 lakh), and the remaining 18 Gram Panchayats at Rs 1.34 crore. Theme 8 records Rs 42.00 lakh across 6 fiscal years; 2021-2022 accounts for 63.6% (Rs 26.72 lakh) and the remaining 5 years for Rs 15.28 lakh. Within Theme 8, across 9 districts, Bargarh accounts for 55.0% (Rs 23.11 lakh), Rayagada for 28.3% (Rs 11.89 lakh), and the remaining 7 districts for Rs 7.00 lakh; across 5 sanctioning authority values, (not recorded) accounts for 69.3% (Rs 29.11 lakh), the remaining 4 values for Rs 12.89 lakh, and 1,681 rows with no sanctioning authority on file account for Rs 29.11 lakh. Theme 3 records Rs 11.40 lakh across 9 districts, with Bargarh at 59.2% (Rs 6.75 lakh) and the remaining 8 districts at Rs 4.65 lakh. Across all LSDG theme values, Bargarh has the highest planned money on abandoned works among districts.

Focus-area records show Maintenance of community system at Rs 87.77 lakh, with Sharagada at 63.9% (Rs 56.07 lakh) and the remaining 19 Gram Panchayats at Rs 31.70 lakh; Roads at Rs 51.85 lakh, with Bheden at 30.5% (Rs 15.82 lakh), Kalyansinghpur at 21.2% (Rs 11.00 lakh), and the remaining 18 Gram Panchayats at Rs 25.03 lakh; and Sanitation highest for activities abandoned in 7 of 9 districts, with Koraput and Kandhamal as exceptions showing no clear pattern.

Output-type records repeatedly point to Code 101: it accounts for the majority of planned money on abandoned works among output types in 17 of 20 Gram Panchayats, with Andhrua, Boipariguda and Laxmipur as exceptions showing no clear pattern; the majority of activities abandoned in 8 of 9 districts, with Koraput as the exception showing no clear pattern; and the highest activities abandoned in 5 of 6 fiscal years, with 2022-2023 as the exception where Code 105 is highest. Under Sarpanch sanctioning authority, planned money on abandoned works is Rs 80.44 lakh across 17 Gram Panchayats, with Sharagada at 83.4% (Rs 67.09 lakh) and the remaining 16 Gram Panchayats at Rs 13.35 lakh.

### TWO-01 - Compare Kalimela and Bheden

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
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

- used - of 8 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:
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

- used 2 of 16 findings, 54 words, 2 sentences, 27.0 words per sentence, 6 figures, 7% of the handed figures, 1 tries

At the next review, I would raise these as connected issues rather than as separate theme findings. Theme 6 - Self-sufficient Infrastructure in Village has a below-plan total of Rs 20.13 crore across 8 focus-area values and 16 blocks; within it, Maintenance of community system accounts for Rs 7.12 crore (35.4%) and Roads Rs

### VAG-03 - Where is the biggest problem?

- used - of 10 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 2 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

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

- used 10 of 10 findings, 371 words, 11 sentences, 33.7 words per sentence, 79 figures, 100% of the handed figures, 1 tries

The overall answer is mixed: in this 20-Gram-Panchayat sample, planned-activity spending over the full period does not show a single dominant year-end month or quarter. Across 72 calendar months, planned-activity spending totals Rs 24.00 crore; the largest month is 2025-03 at 4.4% (Rs 1.05 crore), followed by 2026-03 at 4.2% (Rs 99.60 lakh), with the remaining 70 months accounting for Rs 21.95 crore. Across 24 calendar quarters, planned-activity spending totals Rs 24.00 crore; the largest quarter is 2026-Q1 at 8.3% (Rs 1.99 crore), followed by 2025-Q1 at 8.0% (Rs 1.92 crore), with the remaining 22 quarters accounting for Rs 20.08 crore. In Andhrua, planned-activity spending across 24 quarters totals Rs 1.49 crore; the largest quarters are 2026-Q1 at 18.8% (Rs 27.88 lakh) and 2025-Q1 at 17.6% (Rs 26.11 lakh), with the remaining 22 quarters accounting for Rs 94.56 lakh.

Timing signals are nevertheless present in some views. In FY 2023-2024, planned-activity spending across 12 calendar months totals Rs 3.66 crore; the largest month is 2024-02 at 15.3% (Rs 55.84 lakh), followed by 2024-03 at 10.6% (Rs 38.88 lakh), with the remaining 10 months accounting for Rs 2.71 crore. In FY 2020-2021, planned-activity spending across 12 calendar months totals Rs 42.43 lakh; the largest month is 2021-02 at 50.9% (Rs 21.59 lakh), followed by 2021-03 at 33.2% (Rs 14.08 lakh), with the remaining 10 months accounting for Rs 6.76 lakh. Across most measures (6/9), 2025-03 and 2026-03 are calendar-month outliers, with exceptions including spending linked to a planned activity at 2022-01, sanction records at 2022-09 and 2025-08, and sanctioned amount showing a different pattern. Across most measures (8/9), 2026-Q1 is an outlier, with spending linked to a planned activity showing a different pattern; across most measures (5/9), 2021-Q1 is an outlier, with exceptions including payment vouchers, spending linked to a planned activity, sanction records, and 1 others. Cashbook money paid out shows a seasonal pattern (PERIOD_12) in 2/3 time units, with fiscal year showing no clear pattern, and in 3/4 population-size bands over calendar month, with 10,000 people and above showing a different pattern. For review, the key distinction is between the broadly spread long-run planned-activity picture and the more timing-specific signals in some fiscal years, cross-measure March/quarter outliers, and cashbook seasonality.

### VAG-06 - Anything worth my attention this quarter?

- used - of 11 findings, 0 words, 0 sentences, 0 words per sentence, 0 figures, - of the handed figures, 1 tries
- **LOST** on empty reply. The officer would see the plain stored sentences. What the writer wrote on its last try:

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
