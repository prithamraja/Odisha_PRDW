# Writer test: gemma

Run 2026-12-09T16:18:07 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | google/gemma-4-31b-it |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 3 |
| Answers lost (plain sentences shown instead) | 0 |
| Passed on the first try | 3 |
| Writer calls | 3 |
| Seconds per answer, middle | 7.1 |
| Findings used, of those handed (middle) | 6 of 8 |
| Words per answer, middle | 228 |
| Words per answer, most | 427 |
| Sentences per answer, middle | 12 |
| Words per sentence, middle | 19.0 |
| Sentences over 25 words | 28% |
| Figures per answer, middle | 30 |
| Figures per sentence, middle | 2.5 |
| Sentences with more than 2 figures | 46% |
| Share of the handed figures that appear, middle | 30% |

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

- used 6 of 8 findings, 228 words, 12 sentences, 19.0 words per sentence, 30 figures, 26% of the handed figures, 1 tries
- place facts used (15 of 61): A1, A3, A7, A6, B, B, B, I4, A2, G3, C, C, E1, E5, E3

Kalimela block has 852 planned activities with a planned cost of Rs 7.65 crore. However, spending is Rs 5.90 crore below plan, with only 23.0% of the planned cost spent. This follows a recent trend of low execution: spending was 11.1% of the plan in 2023-2024, 10.5% in 2024-2025, and 19.1% in 2025-2026.

There are significant gaps in the planning and financial records for the Kalimela Gram Panchayat:
* **Missing Costing and Classification:** 392 planned activities have no cost attached. Additionally, 80.3% (684 activities) have no fund component on file, and 72.7% (Rs 5.57 crore) of the planned cost has no associated scheme.
* **Payment Reconciliation:** Only 33.3% of payments are linked to a planned activity.
* **Asset Categorization:** 28.0% (Rs 2.14 crore) of the planned cost is listed as Uncategorised.

In terms of sector-specific spending, Drinking Water represents the largest share of both planned cost (48.8% or Rs 3.74 crore) and general component spending (34.3% or Rs 70.85 lakh). Other sectors show varying levels of activity; for example, nothing has been spent on Land Improvement (Rs 73.95 lakh planned) or Poverty Alleviation Programmes (Rs 37.09 lakh planned). All recorded general component spending (Rs 2.06 crore) is attributed to Public Works.

Regarding project status, 154 works are marked ongoing, including 55 works from 2022-2023 or earlier. Twenty-two works are marked abandoned, 21 of which were planned in 2024-2025.

### T03 - Where is money planned but not spent?

- used 19 of 20 findings, 427 words, 19 sentences, 22.5 words per sentence, 52 figures, 27% of the handed figures, 1 tries

As of 2026-09-11, the analysis of 20 Gram Panchayats reveals several patterns where planned spending has not been realized.

**High-Value Under-spending by Category and Theme**
The most significant gaps in spending are found in the "office internet and computer Not ready" status, which is Rs 27.80 crore below plan across 10 Gram Panchayats. This is followed by "Uncategorised" assets, which are Rs 18.60 crore below plan. 

Regarding LSDG themes, "Theme 4 - Water Sufficient Village" shows a total gap of Rs 13.11 crore. Other notable gaps include "Theme 3 - Child Friendly Village" at Rs 2.67 crore and "Theme 8 - Village with Good Governance" at Rs 2.41 crore.

**Concentrated Areas of Under-spending**
Certain locations and categories show a high concentration of unplanned spending:
* **Boipariguda GP:** This Gram Panchayat accounts for 95.7% (Rs 2.13 crore) of the total under-spending in "Rural housing". Overall, Boipariguda is Rs 4.75 crore below plan across its focus areas, with "Rural housing" (Rs 2.13 crore) and "Drinking water" (Rs 1.26 crore) as the largest contributors.
* **Ganjam District and Rangeilunda Block:** For "Theme 3 - Child Friendly Village," under-spending is concentrated in Ganjam district, which accounts for 63.8% (Rs 1.71 crore), and Rangeilunda block, which accounts for 50.3% (Rs 1.34 crore).
* **Specific Asset Categories:** In "Recreational Facilities," Biswamathpur accounts for 53.6% (Rs 1.55 crore) of the total Rs 2.90 crore under-spending. In "Theme 8 - Village with Good Governance," "Buildings" account for 68.6% (Rs 1.66 crore) of the total gap.

**Widespread Under-spending Patterns**
Other gaps are spread across multiple entities without a single dominant outlier:
* **Buildings:** Spending is Rs 6.06 crore below plan across 20 Gram Panchayats.
* **Water Sources & Structures:** Spending is net Rs 4.34 crore below plan across 20 Gram Panchayats, with Kalimela contributing the largest negative amount at Rs 1.52 crore.
* **Roads:** Spending is Rs 4.74 crore below plan across 20 Gram Panchayats.
* **Abandoned Work:** For activities marked "WORK ABANDONED," spending is Rs 5.64 crore below plan across 18 Gram Panchayats.

**Gram Panchayat Level Observations**
Several Gram Panchayats show recurring gaps in "Uncategorised" assets:
* **Bheden:** Total under-spending is Rs 5.60 crore, with "Uncategorised" assets accounting for 37.3% (Rs 2.09 crore).
* **Andhrua:** Total under-spending is Rs 1.02 crore, with "Uncategorised" accounting for 50.1% (Rs 51.17 lakh).
* **Dutimendi:** Total under-spending is Rs 2.90 crore, with "Uncategorised" accounting for 31.5% (Rs 91.35 lakh).
* **Bandhpali:** Total under-spending is Rs 1.94 crore, with "Uncategorised" at 17.9% (Rs 34.71 lakh).
* **Barimunda:** Total under-spending is Rs 69.45 lakh, with "Uncategorised" at 32.8% (Rs 22.81 lakh).

### TWO-03 - Compare Khordha and Cuttack districts

- used 4 of 8 findings, 217 words, 12 sentences, 18.1 words per sentence, 28 figures, 36% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A3, A2, A4, A1, A3, A2, A4, A5, A6, A7, A5, A6, A7

As of 2026-09-11, a comparison between Khordha and Cuttack districts shows the following patterns:

**Planning and Sanctions**
Khordha district has 1,316 planned activities with a planned cost of Rs 5.95 crore, of which 546 activities (41.5%) have no cost attached. In Khordha, Rs 4.06 crore has been sanctioned for activities with an approval on file.

Cuttack district has 1,104 planned activities with a planned cost of Rs 5.35 crore, and 465 activities (42.1%) have no cost attached. Sanctions for activities with an approval on file in Cuttack total Rs 2.33 crore.

**Spending and Budget Variance**
Khordha spent Rs 3.33 crore on planned activities, which is 55.9% of its planned cost. This leaves the district Rs 2.63 crore below plan. Within its sampled Gram Panchayats, spending is distributed across Andhrua (Rs 1.49 crore), Barimunda (Rs 1.08 crore), and Itipur (Rs 76.58 lakh). The variance below plan is primarily driven by Andhrua (Rs 1.02 crore), Itipur (Rs 90.99 lakh), and Barimunda (Rs 69.45 lakh).

Cuttack spent Rs 2.17 crore on planned activities, which is 40.5% of its planned cost. This leaves the district Rs 3.18 crore below plan. Spending in Cuttack is spread across Dadhapatna (Rs 1.24 crore) and Govindapur (Rs 92.85 lakh). The variance below plan is concentrated in Govindapur (Rs 2.07 crore) and Dadhapatna (Rs 1.10 crore).
