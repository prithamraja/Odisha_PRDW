# Writer test: p-dspro-low

Run 2026-11-25T11:28:09 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4-pro-0813 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 0 |
| Answers lost (plain sentences shown instead) | 3 (2 on 2_numerals_cited, 1 on empty reply, 1 on 1_ids_known) |
| Passed on the first try | 0 |
| Writer calls | 6 |
| Seconds per answer, middle | 95.9 |
| Findings used, of those handed (middle) | None of None |
| Words per answer, middle | None |
| Words per answer, most | None |
| Sentences per answer, middle | None |
| Words per sentence, middle | None |
| Sentences over 25 words | 0% |
| Figures per answer, middle | None |
| Figures per sentence, middle | None |
| Sentences with more than 2 figures | 0% |
| Share of the handed figures that appear, middle | - |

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

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 529 words, 23 sentences, 23.0 words per sentence, 78 figures, 98% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 2026-09-11, the expenditure views do not show one block dominating the sample. In the Gram Panchayat Report Card by Year view, spending totals Rs 25.35 crore across 16 blocks; Bhubaneswar records Rs 3.33 crore (13.1%) and Rangeilunda Rs 2.73 crore (10.8%), while the other 14 blocks together account for Rs 19.29 crore. In Monthly Money Flows by Gram Panchayat, spending linked to a planned activity totals Rs 24.00 crore across 16 blocks, with Bhubaneswar at Rs 3.26 crore (13.6%) and Rangeilunda at Rs 2.57 crore (10.7%); the remaining 14 account for Rs 18.16 crore. These totals are spread rather than concentrated in one block.

For individual fiscal years, plan-linked spending in 2020-2021 totals Rs 42.43 lakh across 16 blocks. Rangeilunda records Rs 16.28 lakh (38.4%) and Barpali Rs 10.91 lakh (25.7%), leaving Rs 15.24 lakh across the other 14 blocks. In 2021-2022, plan-linked spending totals Rs 4.16 crore across 16 blocks; Barpali records Rs 76.26 lakh (18.3%) and Rangeilunda Rs 46.15 lakh (11.1%), with Rs 2.93 crore across the remaining 14 blocks. When spending is measured against plan, the recorded amount is Rs 51.96 crore below plan across 16 blocks, with Rangeilunda at Rs 9.11 crore below plan (17.5%) and Kalimela at Rs 5.90 crore below plan (11.3%); the remaining 14 account for Rs 36.96 crore below plan.

The relationship between spending share and record share is not uniform. For example, Rangeilunda accounts for 38.4% of 2020-2021 plan-linked spending while holding 8.7% of the 1,418 vouchers. Barpali accounts for 18.3% of 2021-2022 plan-linked spending while holding 4.3% of the 1,318 vouchers. Rangeilunda accounts for 17.5% of the below-plan amount while holding 9.2% of the 12,704 activities. In the Report Card view, Bhubaneswar accounts for 13.1% of spending while holding 10.4% of the 12,704 activities. In Monthly Money Flows, Bhubaneswar holds 25.0% of the 8,529 vouchers but 13.6% of spending.

A small set of blocks reappears at the upper end across different measures. Bhubaneswar has the highest cashbook money paid out in 4 of 6 fiscal years; 2024-2025 shows no clear pattern and 2025-2026 shows a different pattern. Bhubaneswar and Rangeilunda lead in several measures among blocks in 5 of 9 measures, though payment_amount_mean is led by Rangeilunda and Tangi Choudwar, receipt_amount_mean has no clear pattern, and sanction records show a different pattern, with one other exception. Bheden has the highest several measures among blocks in 6 of 9 measures; the exceptions are spending linked to a planned activity, sanction records, and sanctioned amount, where Barpali has the highest several measures among blocks.

The internal composition is mostly similar across blocks. In 15 of 16 blocks, spending measured against plan is spread evenly across fund component values, with Khallikote as the only uneven case. In 14 of 16 blocks, spending measured against sanction is spread evenly across type of work values, with Khallikote and Laxmipur as uneven cases. WORK ONGOING accounts for the majority of voucher-linked spending among activity status values in 14 of 16 blocks; Boipariguda and Laxmipur have no clear pattern. Spending linked to a planned activity is increasing over calendar quarter in 9 of 16 blocks; Barpali, Bheden, Rangeilunda, and 4 others show different patterns.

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

### TWO-01 - Compare Kalimela and Bheden

- used 4 of 8 findings, 274 words, 12 sentences, 22.8 words per sentence, 46 figures, 70% of the handed figures, 2 tries
- **LOST** on 1_ids_known, 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (14 of 14): A1, A2, A3, A4, A5, A6, A7, A1, A2, A3, A4, A5, A6, A7

Kalimela and Bheden are close in scale and are the two largest units in the six-Gram-Panchayat set. Kalimela has 852 planned activities and Bheden has 838; within the group, Kalimela accounts for 22.9% of 3,721 activities and Bheden 22.5%. Planned cost is Rs 7.65 crore in Kalimela and Rs 7.22 crore in Bheden, the second- and third-highest among 16 blocks, and they are the largest two shares of the group’s Rs 22.92 crore planned cost: 33.4% and 31.5%. Sanctioned amounts are close — Rs 2.08 crore and Rs 1.76 crore — and within the group they represent 23.4% and 19.8% of Rs 8.88 crore sanctioned. Spending is also similar at Rs 1.76 crore and Rs 1.62 crore, or 22.9% and 21.1% of the group’s Rs 7.68 crore spending.

Execution is weak in both. Spending is 23.0% of planned cost in Kalimela and 22.4% in Bheden, the fourth-lowest and second-lowest among 16 blocks. The shortfall is large and concentrated: Kalimela is Rs 5.90 crore below plan and Bheden is Rs 5.60 crore below plan; in the group’s Rs 15.24 crore below-plan amount, Kalimela accounts for 38.7% and Bheden for 36.7%.

The clearest difference is in uncosted activities. Kalimela has 392 of 852 activities (46.0%) with no cost attached, while Bheden has 466 of 838 (55.6%). This shows up in the group figures for activities planned with a cost: Kalimela has 460 (26.2% of 1,759) and Bheden has 372 (21.1%). Both are also the most populous in the group — Kalimela has 10,681 people (31.0%) and Bheden 9,005 (26.1%) — and general component spending follows the same pattern at Rs 2.07 crore and Rs 1.72 crore.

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
