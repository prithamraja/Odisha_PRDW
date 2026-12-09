# Writer test: p-inkling-low

Run 2026-11-25T12:05:00 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | thinkingmachines/inkling |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 2 |
| Answers lost (plain sentences shown instead) | 1 (1 on 1_ids_known) |
| Passed on the first try | 1 |
| Writer calls | 5 |
| Seconds per answer, middle | 15.9 |
| Findings used, of those handed (middle) | 6.0 of 8.0 |
| Words per answer, middle | 370.5 |
| Words per answer, most | 385 |
| Sentences per answer, middle | 13.0 |
| Words per sentence, middle | 28.5 |
| Sentences over 25 words | 62% |
| Figures per answer, middle | 71.5 |
| Figures per sentence, middle | 5.5 |
| Sentences with more than 2 figures | 77% |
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

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 331 words, 13 sentences, 25.5 words per sentence, 55 figures, 88% of the handed figures, 2 tries
- **LOST** on 1_ids_known. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the sampled records, block-level expenditure is spread without a single dominant block, but Rangeilunda, Barpali, and Bhubaneswar repeatedly account for the largest shares, with their share of spending often exceeding their share of underlying activities or vouchers. In 2020-2021 plan-linked spending totals Rs 42.43 lakh across 16 blocks: Rangeilunda holds 38.4% (Rs 16.28 lakh) with 8.7% of 1,418 vouchers, and Barpali holds 25.7% (Rs 10.91 lakh). In Gram Panchayat Report Card totals of Rs 25.35 crore, Bhubaneswar is 13.1% (Rs 3.33 crore) with 10.4% of 12,704 activities, and Rangeilunda 10.8% (Rs 2.73 crore). In 2021-2022 plan-linked spending of Rs 4.16 crore, Barpali leads at 18.3% (Rs 76.26 lakh) with 4.3% of 1,318 vouchers, followed by Rangeilunda at 11.1% (Rs 46.15 lakh). In profile-plan comparisons, Rangeilunda shows Rs 9.11 crore below plan (17.5% of Rs 51.96 crore) against 9.2% of activities, and Kalimela Rs 5.90 crore below plan (11.3%). Monthly flow records show Rs 24.00 crore total, with Bhubaneswar at 13.6% (Rs 3.26 crore) despite 25.0% of 8,529 vouchers, and Rangeilunda at 10.7% (Rs 2.57 crore).

Measure-by-measure comparisons add further distinctions: Bheden leads on 6 of 9 measures except plan-linked spending, sanctions, and sanctioned amounts where Barpali is highest; Bhubaneswar and Rangeilunda lead on 5 of 9 measures, with Rangeilunda and Tangi Choudwar leading on payment_amount_mean. Bhubaneswar also records the highest cashbook money paid out in 4 of 6 fiscal years, with no clear pattern in 2024-2025 and a different pattern in 2025-2026. Quarterly trends in plan-linked spending rise in 9 of 16 blocks, with Barpali, Bheden, Rangeilunda, and four others differing. Voucher-linked spending is mostly WORK ONGOING in 14 of 16 blocks, except Boipariguda and Laxmipur. Fund-component spread is even in 15 of 16 blocks except Khallikote, and work-type spread is even in 14 of 16 except Khallikote and Laxmipur. These patterns suggest reconciling activity counts against expenditure shares for Rangeilunda, Barpali, and Bhubaneswar, and checking uneven distributions in Khallikote and Laxmipur, without implying cause. Analysis run as of 2026-09-11.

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

- used 4 of 8 findings, 385 words, 13 sentences, 29.6 words per sentence, 76 figures, 30% of the handed figures, 1 tries
- place facts used (35 of 61): A1, A3, A5, A6, A7, J, B, B, B, B, B, B, A2, F1, F2, H2, C, C, C, C, C, CT, CT, CT, CT, E1, E2, E3, E5, E4, G1, G3, A4, DS, DS

Kalimela block stands out for scale without execution: 852 planned activities (5th of 16 blocks) with a planned cost of Rs 7.65 crore (2nd highest), yet spending is Rs 1.76 crore—only 23.0% of plan, the 4th lowest, leaving Rs 5.90 crore below plan. The gap is recent and sharp: 2020-2021 through 2022-2023 executed 80.6% to 93.6%, but 2023-2024 fell to 11.1%, 2024-2025 to 10.5%, and 2025-2026 to 19.1%, even as planned activities jumped to 335, 268, and 169 respectively.

Record completeness is weak: 392 activities (46.0%) carry no cost, and only 168 activities (19.7%) have administrative approval on file; the same number have technical approval. Funding-source records are missing for 684 activities (80.3%) and scheme records for 684 rows covering Rs 5.57 crore (72.7%). Theme mapping is also incomplete, with 49 activities (Rs 34.90 lakh) unmapped.

Spending is heavily skewed: Drinking water accounts for Rs 3.74 crore planned (48.8%) but only Rs 60.98 lakh spent; Land improvement (Rs 73.95 lakh) and Poverty alleviation programme (Rs 37.09 lakh) show zero spending; Sanitation spent Rs 33.62 lakh of Rs 52.89 lakh planned; Maintenance of community systems spent Rs 11.54 lakh of Rs 62.03 lakh. By LSDG theme, Water Sufficient Village (Theme 4) has Rs 3.99 crore planned but Rs 65.19 lakh spent; Self-sufficient Infrastructure (Theme 6) Rs 2.27 crore planned, Rs 51.51 lakh spent; Clean and Green Village (Theme 5) aligns with sanitation; Child Friendly Village (Theme 3) has only Rs 98,869 spent of Rs 5.46 lakh.

Work-status tracking raises further questions: 154 works are marked ongoing (5th most), 13 completed (of 17 across the sample), and 22 abandoned—21 planned in 2024-2025 with Rs 2.72 lakh planned. Additionally, 55 works planned in 2022-2023 or earlier remain ongoing despite Rs 89.63 lakh spent of Rs 1.04 crore planned (86.0%). Photo evidence exists for 129 activities (553 uploads).

Financial reconciliation is strained: the cashbook shows Rs 4.63 crore received but Rs 5.28 crore paid out, and only 33.3% of payments are linked to a planned activity. Sanction records show Rs 2.08 crore sanctioned, mainly through XV Finance Commission (Rs 1.39 crore, 125 approvals) and 5th State Finance Commission (Rs 66.21 lakh, 41 approvals).

Overall, Kalimela requires immediate reconciliation between its large, recently expanded plan—especially in water, infrastructure, and sanitation—missing approvals and scheme records, stalled works, and cashbook-to-plan linkage gaps.

### TWO-01 - Compare Kalimela and Bheden

- used 8 of 8 findings, 356 words, 13 sentences, 27.4 words per sentence, 67 figures, 81% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A4, A4, A5, A5, A6, A7, A6, A7

Across the 6 Gram Panchayats with no panchayat bhawan, Kalimela and Bheden together dominate the record: they account for 852 and 838 planned activities respectively out of 3,721 total, with Kalimela at 22.9% and Bheden at 22.5% of that total. Both blocks rank near the top in scale—Kalimela 5th and Bheden 6th among 16 blocks—while the median is 712. Their planned costs are also the highest in the group: Kalimela Rs 7.65 crore (33.4%) and Bheden Rs 7.22 crore (31.5%) of Rs 22.92 crore, and they rank 2nd and 3rd among blocks, well above the median of Rs 4.48 crore. Yet large shares of activities lack costs—46.0% (392) in Kalimela and 55.6% (466) in Bheden —and within the six-panchayat set, 460 Kalimela activities (26.2%) and 372 Bheden activities (21.1%) have a cost attached out of 1,759.

Sanctions and spending are lower relative to plans. Kalimela has Rs 2.08 crore sanctioned (23.4%) and Bheden Rs 1.76 crore (19.8%) of Rs 8.88 crore in the group; block-level, they rank 5th and 7th, above the median Rs 1.51 crore. Actual spending is Rs 1.76 crore for Kalimela (24.2% of Rs 8.53 crore general-component spending in the group) and Rs 1.62 crore for Bheden (20.2%), with the remaining four together at Rs 4.75 crore; overall in the group, Kalimela’s Rs 1.76 crore is 22.9% and Bheden’s Rs 1.62 crore is 21.1% of Rs 7.68 crore. At block level they rank 5th and 7th in spending, median Rs 1.40 crore.

The gap to plan is large in both. Kalimela is Rs 5.90 crore below plan (38.7% of the group’s Rs 15.24 crore shortfall) and Bheden Rs 5.60 crore (36.7%). Block-level, spending is only 23.0% and 22.4% of planned cost—the 4th and 2nd lowest of 16, against a median of 36.6%—with shortfalls of Rs 5.90 crore and Rs 5.60 crore. Reported population in the group is 10,681 in Kalimela (31.0%) and 9,005 in Bheden (26.1%) of 34,462. The pattern to check is that both blocks carry the heaviest planning and sanction loads in this sample but show the widest execution gaps and high shares of uncosted activities, without evidence here of why.
