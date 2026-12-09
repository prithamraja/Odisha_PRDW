# Writer test: dsflash-low

Run 2026-12-09T16:19:13 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4.1-flash-1017 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 2 |
| Answers lost (plain sentences shown instead) | 1 (1 on 2_numerals_cited) |
| Passed on the first try | 2 |
| Writer calls | 4 |
| Seconds per answer, middle | 47.0 |
| Findings used, of those handed (middle) | 14.0 of 14.0 |
| Words per answer, middle | 558.0 |
| Words per answer, most | 650 |
| Sentences per answer, middle | 15.5 |
| Words per sentence, middle | 38.0 |
| Sentences over 25 words | 68% |
| Figures per answer, middle | 94.5 |
| Figures per sentence, middle | 6.4 |
| Sentences with more than 2 figures | 68% |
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

### L06 - What should I know about Kalimela?

- used 0 of 8 findings, 149 words, 5 sentences, 29.8 words per sentence, 29 figures, 12% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (9 of 61): I4, J, A1, A3, A2, A4, A5, A6, A7

Kalimela block has 1 Gram Panchayat in the data; the Gram Panchayat record shows 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, at 23.0% of the plan. At block level, Kalimela has 852 planned activities, the 5th most of 16 blocks (middle value 712), and planned cost of Rs 7.65 crore, the 2nd highest of 16 blocks (middle value Rs 4.48 crore). 392 of those activities (46.0%) have no cost attached. Sanctioned amount for activities with an approval on file is Rs 2.08 crore, the 5th highest of 16 blocks (middle value Rs 1.51 crore), while spending is Rs 1.76 crore, the 5th highest (middle value Rs 1.40 crore); spending is 23.0% of planned cost, the 4th lowest of 16 blocks (middle value 36.6%), and Rs 5.90 crore below plan. The main pattern is a large plan with comparatively low spending against plan and incomplete records [p-block-3843-A3

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 1 Gram Panchayat in the data.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- 392 of them (46.0%) have no cost attached.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.

- Within Gram Panchayat Kalimela, spending linked to a planned activity totals Rs 1.76 crore across 72 calendar months. It is spread across them without one standing out: the largest is 2023-03 at 15.4% (Rs 27.08 lakh), then 2024-03 at 8.4% (Rs 14.83 lakh). The remaining 70 together account for Rs 1.34 crore.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, sanctioned amount totals Rs 2.08 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 4 - Water Sufficient Village at 37.2% (Rs 77.25 lakh), then Theme 6 - Self-sufficient Infrastructure in Village at 28.9% (Rs 60.08 lakh). The remaining 5 together account for Rs 70.51 lakh. For size: Theme 4 - Water Sufficient Village holds 20.4% of the 852 activities behind these totals, against 37.2% of sanctioned amount -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, untied grant planned totals Rs 6.73 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 48.7% (Rs 3.28 crore), then Land improvement at 11.0% (Rs 73.95 lakh). The remaining 22 together account for Rs 2.71 crore. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 48.7% of untied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, spending, general component totals Rs 2.07 crore across 24 focus area values. It is spread across them without one standing out: the largest is Drinking water at 34.3% (Rs 70.85 lakh), then Sanitation at 20.0% (Rs 41.40 lakh). The remaining 22 together account for Rs 94.29 lakh. For size: Drinking water holds 19.5% of the 852 activities behind these totals, against 34.3% of spending, general component -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, tied grant planned totals Rs 92.28 lakh across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 5 - Clean and Green Village  at 50.5% (Rs 46.59 lakh), then Theme 4 - Water Sufficient Village at 49.5% (Rs 45.69 lakh). The remaining 5 together account for Rs 0. For size: Theme 5 - Clean and Green Village  holds 14.3% of the 852 activities behind these totals, against 50.5% of tied grant planned -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities planned totals 852 activities across 6 fund component values. It is concentrated: (not recorded) accounts for 80.3% of it (684 activities). The remaining 5 together account for 168 activities. 684 rows carry no fund component on file; they are counted here as (not recorded) and account for 684 activities.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, planned cost totals Rs 7.65 crore across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 4 - Water Sufficient Village at 52.1% (Rs 3.99 crore), then Theme 6 - Self-sufficient Infrastructure in Village at 29.7% (Rs 2.27 crore). The remaining 5 together account for Rs 1.39 crore. For size: Theme 4 - Water Sufficient Village holds 20.4% of the 852 activities behind these totals, against 52.1% of planned cost -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within Gram Panchayat Kalimela, activities completed totals 13 activities across 7 LSDG theme values. It is spread across them without one standing out: the largest is Theme 6 - Self-sufficient Infrastructure in Village at 53.8% (7 activities), then Theme 5 - Clean and Green Village  at 30.8% (4 activities). The remaining 5 together account for 2 activities. For size: Theme 6 - Self-sufficient Infrastructure in Village holds 36.4% of the 852 activities behind these totals, against 53.8% of activities completed -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T03 - Where is money planned but not spent?

- used 20 of 20 findings, 650 words, 13 sentences, 50.0 words per sentence, 105 figures, 53% of the handed figures, 1 tries

In this 20-Gram-Panchayat sample, planned-but-unspent money does not appear as one uniform gap; it shows up as several large theme or asset-category totals, with GP-level concentrations inside them. Notable recorded totals include the Uncategorised asset category at Rs 18.60 crore below plan across 20 Gram Panchayats, Theme 4 - Water Sufficient Village at Rs 13.11 crore, Buildings at Rs 6.06 crore, Roads at Rs 4.74 crore, Water Sources & Structures at a signed net Rs 4.34 crore below plan, Recreational Facilities at Rs 2.90 crore, and Child Friendly Village at Rs 2.67 crore. Even where these totals are spread, the largest named units are material: Sharagada accounts for 18.7% (Rs 3.49 crore) of the Uncategorised gap and Boipariguda 16.8% (Rs 3.13 crore); Kalimela accounts for 25.5% (Rs 3.34 crore) of the Water Sufficient Village gap and Boipariguda 10.1% (Rs 1.32 crore); Bheden accounts for 15.1% (Rs 91.44 lakh) of the Buildings gap and Chikilli 13.2% (Rs 79.87 lakh); Govindapur accounts for 18.5% (Rs 87.72 lakh) of the Roads gap and Chikilli 15.6% (Rs 74.02 lakh).

A recurring reconciliation item is the Uncategorised asset category: it is the largest below-plan category in Bheden at 37.3% (Rs 2.09 crore) of that GP’s Rs 5.60 crore, in Biswamathpur at 23.6% (Rs 1.70 crore) of Rs 7.23 crore, in Barimunda at 32.8% (Rs 22.81 lakh) of Rs 69.45 lakh, in Dutimendi at 31.5% (Rs 91.35 lakh) of Rs 2.90 crore, in Andhrua at 50.1% (Rs 51.17 lakh) of Rs 1.02 crore, and in Bandhpali at 17.9% (Rs 34.71 lakh) of Rs 1.94 crore. The ratios vary—46.8% in Barimunda, 17.0% in Andhrua, 11.2% in Bandhpali, 3.3% in Bheden, 2.6% in Biswamathpur and 0.3% in Dutimendi—so the amount and the share do not move together.

Boipariguda warrants separate attention: within the GP, Rs 4.75 crore is below plan across 22 focus areas, with Rural housing at 44.9% (Rs 2.13 crore) and Drinking water at 26.5% (Rs 1.26 crore). The same Rural housing line accounts for 95.7% (Rs 2.13 crore) of the Rural housing below-plan total across the 20 GPs, while the remaining 19 together account for Rs 9.50 lakh; Boipariguda holds 2.0% of the 305 activities behind these totals and its ratio is 0.0%. Boipariguda also appears in the Uncategorised total at 16.8% (Rs 3.13 crore) and in Water Sufficient Village at 10.1% (Rs 1.32 crore).

Other concentrations sit in named themes or asset categories: Theme 8 - Village with Good Governance has Rs 2.41 crore below plan, with Buildings at 68.6% (Rs 1.66 crore) and a 37.4% ratio; Child Friendly Village has Rs 2.67 crore below plan, with Biswamathpur at 38.7% (Rs 1.04 crore) and Bheden at 13.1% (Rs 35.09 lakh), while Ganjam district accounts for 63.8% (Rs 1.71 crore) of the district-level total; Recreational Facilities has Rs 2.90 crore below plan, with Biswamathpur at 53.6% (Rs 1.55 crore). Water Sources & Structures is a signed net figure of Rs 4.34 crore below plan: 1 GP adds Rs 2.32 lakh and 19 subtract Rs 4.36 crore, with Kalimela at Rs 1.52 crore below plan, 34.7% of the Rs 4.39 crore moving in total. Haldikudar’s Water Sources & Structures line is 24.1% (Rs 21.81 lakh) of its Rs 90.62 lakh below-plan total, and Mendarajpur’s Buildings line is 16.5% (Rs 31.04 lakh) of its Rs 1.88 crore below-plan total. Agriculture has Rs 60.96 lakh below plan across 20 GPs, with Bheden at 42.3% (Rs 25.80 lakh) and Chikilli at 16.4% (Rs 10.00 lakh); Bheden’s ratio is 0.0%.

For follow-up, the records point to three review tracks: reconcile Uncategorised entries in Bheden, Biswamathpur, Barimunda, Dutimendi, Andhrua and Bandhpali; question the Boipariguda Rural housing and Drinking water lines; and check the named theme and asset concentrations in Theme 8 Buildings, Child Friendly Village in Biswamathpur/Bheden/Ganjam, Recreational Facilities in Biswamathpur, Water Sufficient Village and Water Sources & Structures in Kalimela/Haldikudar, Roads in Govindapur/Chikilli, Buildings in Bheden/Chikilli/Mendarajpur, and Agriculture in Bheden/Chikilli.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 466 words, 18 sentences, 25.9 words per sentence, 84 figures, 96% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A4, A5, A5, A6, A6, A7, A7

Khordha and Cuttack have comparable planning volumes: Khordha records 1,316 planned activities and Cuttack 1,104. A similar share in each has no cost attached—546 activities (41.5%) in Khordha and 465 (42.1%) in Cuttack. Khordha’s planned cost is Rs 5.95 crore, against Cuttack’s Rs 5.35 crore. Sanctions for activities with an approval on file are Rs 4.06 crore in Khordha and Rs 2.33 crore in Cuttack. Spending on planned activities is Rs 3.33 crore in Khordha and Rs 2.17 crore in Cuttack, equal to 55.9% of planned cost in Khordha and 40.5% in Cuttack. Both remain below plan—Khordha by Rs 2.63 crore and Cuttack by Rs 3.18 crore.

At GP level, the recorded totals are spread over a small number of GPs: two in Cuttack and three in Khordha. In Cuttack, planned cost is Rs 5.35 crore, with Govindapur at 56.2% (Rs 3.00 crore) and Dadhapatna at 43.8% (Rs 2.34 crore); Govindapur holds 48.8% of the 1,104 activities against 56.2% of planned cost. Spending is Rs 2.17 crore, with Dadhapatna at 57.1% (Rs 1.24 crore) and Govindapur at 42.9% (Rs 92.85 lakh); Dadhapatna holds 51.2% of activities against 57.1% of spending. Spending linked to a planned activity is Rs 2.07 crore, with Dadhapatna at 58.3% (Rs 1.20 crore) and Govindapur at 41.7% (Rs 86.26 lakh); Dadhapatna holds 42.5% of the 831 vouchers against 58.3% of this spending.

In Khordha, planned cost is Rs 5.95 crore across three GPs: Andhrua 42.1% (Rs 2.51 crore), Barimunda 29.7% (Rs 1.77 crore), and Itipur Rs 1.68 crore; Andhrua holds 37.5% of the 1,316 activities against 42.1% of planned cost. Spending is Rs 3.33 crore: Andhrua 44.7% (Rs 1.49 crore), Barimunda 32.3% (Rs 1.08 crore), and Itipur Rs 76.58 lakh; Andhrua holds 37.5% of activities against 44.7% of spending. Spending linked to a planned activity is Rs 3.26 crore: Andhrua 45.5% (Rs 1.49 crore), Barimunda 31.4% (Rs 1.02 crore), and Itipur Rs 75.26 lakh; Andhrua holds 41.4% of the 2,135 vouchers against 45.5% of this spending.

The below-plan position shows the clearest difference in concentration. Cuttack’s gap is Rs 3.18 crore across two GPs: Govindapur accounts for 65.3% (Rs 2.07 crore below plan) and Dadhapatna 34.7% (Rs 1.10 crore below plan); Govindapur holds 48.8% of activities against 65.3% of the gap, and its ratio is 30.9%. Khordha’s gap is Rs 2.63 crore across three GPs: Andhrua 38.9% (Rs 1.02 crore below plan), Itipur 34.7% (Rs 90.99 lakh below plan), and Barimunda Rs 69.45 lakh below plan; Andhrua holds 37.5% of activities against 38.9% of the gap, with a ratio of 59.3%. Thus Cuttack’s below-plan gap is more concentrated in one GP at 65.3% than Khordha’s largest gap share at 38.9%. The findings present these spending and gap shares alongside activity and voucher shares; they describe recorded distributions and do not establish cause.
