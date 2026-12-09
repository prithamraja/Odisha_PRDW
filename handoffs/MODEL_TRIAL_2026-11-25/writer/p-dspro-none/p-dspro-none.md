# Writer test: p-dspro-none

Run 2026-11-25T11:26:36 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4-pro-0813 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 3 |
| Answers lost (plain sentences shown instead) | 0 |
| Passed on the first try | 1 |
| Writer calls | 5 |
| Seconds per answer, middle | 14.6 |
| Findings used, of those handed (middle) | 8 of 8 |
| Words per answer, middle | 457 |
| Words per answer, most | 470 |
| Sentences per answer, middle | 21 |
| Words per sentence, middle | 22.4 |
| Sentences over 25 words | 26% |
| Figures per answer, middle | 62 |
| Figures per sentence, middle | 3.0 |
| Sentences with more than 2 figures | 55% |
| Share of the handed figures that appear, middle | 70% |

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

- used 12 of 12 findings, 470 words, 21 sentences, 22.4 words per sentence, 64 figures, 88% of the handed figures, 2 tries

No single block consistently dominates expenditure. In most views, spending is spread across blocks, and the same few blocks appear at the top only in specific datasets.

In the Gram Panchayat Report Card, total spending is Rs 25.35 crore across 16 blocks, with Bhubaneswar at 13.1% (Rs 3.33 crore) and Rangeilunda at 10.8% (Rs 2.73 crore); the other 14 blocks account for Rs 19.29 crore. Monthly Money Flows by Gram Panchayat shows a similar spread: Rs 24.00 crore across 16 blocks, with Bhubaneswar at 13.6% (Rs 3.26 crore) and Rangeilunda at 10.7% (Rs 2.57 crore), leaving Rs 18.16 crore across the other 14.

The same pattern appears in spending against plan, where spending is Rs 51.96 crore below plan across 16 blocks. Rangeilunda accounts for 17.5% of the gap (Rs 9.11 crore below plan) and Kalimela for 11.3% (Rs 5.90 crore below plan), with the remaining 14 blocks at Rs 36.96 crore below plan.

Fiscal-year views complicate any simple reading. In 2020-2021, spending linked to planned activity totals Rs 42.43 lakh, led by Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh). In 2021-2022, the total is Rs 4.16 crore, led by Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh). Rangeilunda’s high share in 2020-2021 sits alongside a relatively small voucher share — 8.7% of the 1,418 vouchers against 38.4% of spending. Barpali shows a similar concentration in 2021-2022, with 4.3% of the 1,318 vouchers against 18.3% of spending. Bhubaneswar’s 13.1% spending share in the Report Card is closer to its 10.4% share of the 12,704 activities.

Across most measures, two patterns recur: Bheden appears with the highest several measures in 6 of 9 measures, though Barpali leads on spending linked to planned activity, sanction records, and sanctioned amount. Separately, Bhubaneswar and Rangeilunda lead on 5 of 9 measures, with exceptions for payment amount mean, receipt amount mean, sanction records, and one other measure. Bhubaneswar also has the highest cashbook money paid out in most fiscal years — 4 of 6 — though no clear pattern in 2024-2025 and a different pattern in 2025-2026.

The distribution across fund components and work types is mostly even. In 15 of 16 blocks, spending against plan is spread evenly across fund component values, with Khallikote the only uneven case. In 14 of 16 blocks, spending against sanction is spread evenly across type of work values, with Khallikote and Laxmipur uneven. In 14 of 16 blocks, most voucher-linked spending falls under WORK ONGOING among activity status values, with no clear pattern only in Boipariguda and Laxmipur. Quarterly spending linked to planned activity is increasing in 9 of 16 blocks, with different patterns in Barpali, Bheden, Rangeilunda, and 4 others. These findings describe how totals are distributed within blocks, not how much any block spends overall.

### L06 - What should I know about Kalimela?

- used 4 of 8 findings, 395 words, 21 sentences, 18.8 words per sentence, 62 figures, 30% of the handed figures, 2 tries
- place facts used (21 of 61): A1, A3, A6, A7, B, B, B, B, B, A2, C, C, C, C, E1, E3, E5, F1, F2, G1, G3

Kalimela block stands out for the scale of its plan and the gap between that plan and actual spending. It has 852 planned activities, the 5th most among 16 blocks, and a planned cost of Rs 7.65 crore, the 2nd highest. Yet spending is 23.0% of planned cost, the 4th lowest among these blocks, leaving Rs 5.90 crore below plan.

The shortfall is concentrated in recent years. In 2023-2024, Rs 2.62 crore was planned but Rs 28.94 lakh was spent (11.1% of the plan); in 2024-2025, Rs 3.00 crore was planned but Rs 31.60 lakh was spent (10.5%). Earlier years show much higher execution: 93.6% in 2020-2021 and 80.6% in 2022-2023. The current year, 2025-2026, has Rs 58.60 lakh planned and Rs 11.20 lakh spent (19.1%).

A large share of the plan lacks basic classification. Of the 852 activities, 684 carry no fund component on file, and the same 684 rows account for Rs 5.57 crore of planned cost with no scheme recorded. Separately, 392 activities (46.0%) have no cost attached. This makes it difficult to see what the plan actually consists of.

Where spending is recorded, it is heavily concentrated in public works. Public Works accounts for 100.0% of spending under the general component (Rs 2.06 crore), while holding 82.3% of the 852 activities. Drinking water is the largest focus area by planned cost at Rs 3.74 crore (48.8% of the total), with Rs 60.98 lakh spent; sanitation follows at Rs 52.89 lakh planned and Rs 33.62 lakh spent. Two areas show no spending at all despite planned amounts: land improvement (Rs 73.95 lakh planned) and poverty allevation programme (Rs 37.09 lakh planned).

Work status also warrants attention. There are 154 works marked ongoing, the 5th most among 16 blocks, and 22 works marked abandoned with Rs 2.72 lakh planned on them, 21 of which were planned in 2024-2025. In addition, 55 works planned in 2022-2023 or earlier are still marked ongoing; Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).

Approval records are thin relative to the plan. Only 168 of 852 activities (19.7%) have an administrative approval on file, and 168 have a technical approval on file. The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, but only 33.3% of payments are linked to a planned activity, the 6th lowest among 16 blocks.

### TWO-01 - Compare Kalimela and Bheden

- used 8 of 8 findings, 457 words, 20 sentences, 22.9 words per sentence, 57 figures, 74% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A3, A3, A5, A5, A6, A6, A7, A7, A2, A2, A4, A4

Kalimela and Bheden are broadly similar in the volume of work they have recorded. Kalimela has 852 planned activities and Bheden has 838, placing them 5th and 6th among the 16 blocks, against a middle value of 712. Together they account for 22.9% and 22.5% of the 3,721 activities recorded across the six Gram Panchayats in this “panchayat bhawan No” group.

Both blocks also stand out for high planned cost but low execution. Kalimela’s planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks, while Bheden’s is Rs 7.22 crore, the 3rd highest; the middle value is Rs 4.48 crore. Yet spending is Rs 1.76 crore in Kalimela and Rs 1.62 crore in Bheden, only modestly above the middle value of Rs 1.40 crore. As a result, spending against plan is low in both: 23.0% in Kalimela (4th lowest) and 22.4% in Bheden (2nd lowest of 16 blocks). In absolute terms, Kalimela is Rs 5.90 crore below plan and Bheden is Rs 5.60 crore below plan. Within the six-Gram-Panchayat group, these two blocks alone account for 38.7% and 36.7% of the total shortfall of Rs 15.24 crore.

A likely contributor at the record level is the share of activities with no cost attached. Kalimela has 392 such activities, 46.0% of its total; Bheden has 466, 55.6% of its total. While Kalimela has more activities with a cost than Bheden — 460 against 372, or 26.2% against 21.1% of the group total — both hold a larger share of planned cost than their share of activities would suggest: Kalimela holds 22.9% of activities but 33.4% of planned cost, and Bheden holds 22.5% of activities but 31.5% of planned cost. This gap between activity share and cost share is consistent with the large uncosted-activity figures for both blocks.

Sanction levels are closer to the middle of the range. Kalimela has Rs 2.08 crore sanctioned (5th highest) and Bheden has Rs 1.76 crore (7th highest), against a middle value of Rs 1.51 crore. Within the group, Kalimela accounts for 23.4% and Bheden 19.8% of the sanctioned amount of Rs 8.88 crore. Reported population follows a similar pattern: Kalimela has 10,681 people (31.0% of the group) and Bheden has 9,005 (26.1%).

The general-component spending pattern does not diverge from the overall picture: Kalimela accounts for Rs 2.07 crore and Bheden Rs 1.72 crore of the Rs 8.53 crore spent across the group, at 24.2% and 20.2% respectively. Nothing in the breakdowns suggests one Gram Panchayat is driving the shortfall within either block; the totals track each block’s share of work and population. The practical concern for both blocks is the same: large plans and relatively limited sanctions or recorded spending, with a high proportion of activities lacking cost estimates.
