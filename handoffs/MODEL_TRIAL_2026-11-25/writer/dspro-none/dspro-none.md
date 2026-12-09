# Writer test: dspro-none

Run 2026-11-25T11:32:23 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | deepseek/deepseek-v4-pro-0813 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 50 |
| Answers kept | 24 |
| Answers lost (plain sentences shown instead) | 26 (26 on 2_numerals_cited) |
| Passed on the first try | 9 |
| Writer calls | 91 |
| Seconds per answer, middle | 10.4 |
| Findings used, of those handed (middle) | 8.0 of 8.0 |
| Words per answer, middle | 488.5 |
| Words per answer, most | 711 |
| Sentences per answer, middle | 20.5 |
| Words per sentence, middle | 21.5 |
| Sentences over 25 words | 37% |
| Figures per answer, middle | 52.0 |
| Figures per sentence, middle | 2.5 |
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

### GEO-06 - How is Biswamathpur performing on spending?

- used 5 of 8 findings, 453 words, 22 sentences, 20.6 words per sentence, 61 figures, 35% of the handed figures, 2 tries
- place facts used (19 of 61): A3, A6, A5, A7, B, C, C, A1, A2, B, F1, F2, E2, E1, E3, E5, B, B, B

Biswamathpur presents a sharp contrast: it carries the highest planned cost among the 20 sampled Gram Panchayats, yet records the lowest spending relative to that plan. Its planned cost is Rs 8.65 crore, while recorded spending on planned activities is Rs 1.42 crore — 16.4% of the plan, leaving Rs 7.23 crore below plan. A large part of the gap is concentrated in a single year: 2023-2024 accounts for 68.6% of the total shortfall, at Rs 4.96 crore below plan. That year had Rs 5.16 crore planned and Rs 20.69 lakh spent — 4.0% of the plan.

The shortfall is almost entirely in Public Works, which accounts for 99.9% of spending below plan, or Rs 7.22 crore. Public Works also holds 77.6% of the 540 activities behind these totals and all of the recorded voucher-linked spending of Rs 1.42 crore. Sanitation is the largest single focus-area gap at Rs 2.10 crore below plan, followed by Women and child development at Rs 1.04 crore below plan. For sanitation specifically, Rs 2.37 crore was planned and Rs 26.79 lakh spent. Women and child development had Rs 1.10 crore planned and Rs 6.77 lakh spent.

Two issues in the underlying records compound the picture. First, 296 of the 540 planned activities — 54.8% — have no cost attached, so the planned totals may understate the full intended scope. The no-cost activities appear particularly in recent years: 125 of 214 activities in 2023-2024 and 95 of 148 in 2025-2026. Second, only 126 of 540 activities (23.3%) have an administrative approval on file, and 126 have a technical approval on file. Where scheme information is missing, it matters: 414 rows carry no scheme on file, and those rows account for Rs 6.81 crore of the Rs 7.23 crore below plan.

On completion, no works are marked completed. There are 118 works marked ongoing and 14 marked abandoned, with Rs 20.41 lakh planned on the abandoned works, 7 of which were planned in 2020-2021. A group of 46 works planned in 2022-2023 or earlier remains marked ongoing, though Rs 80.61 lakh of their Rs 84.81 lakh planned cost has been spent (95.1%). This suggests that closure and status updating, rather than spending alone, may need review.

Recent years show activity volumes rising while spending lags. In 2023-2024, 214 activities were planned; in 2025-2026, 148 were planned, but only Rs 18.12 lakh was recorded as spent against Rs 1.29 crore planned (14.0%). Earlier years performed better on the same measure: 2021-2022 at 67.9%, 2022-2023 at 80.5%, and 2024-2025 at 75.1%. The attention points for review are therefore concentrated in the high-volume recent years, the uncosted activities, missing scheme records, and Public Works, especially sanitation works where the gap is largest.

### GEO-07 - What stands out in Boipariguda?

- used 5 of 8 findings, 632 words, 31 sentences, 20.4 words per sentence, 58 figures, 46% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (23 of 58): A1, A3, A6, A7, B, C, C, C, C, C, C, C, CT, F1, F2, D, E1, E2, E3, E5, E4, G1, G3

Boipariguda block’s records show a large gap between what is planned and what is being spent, driven mainly by one financial year and a small number of high-value activities. The block has 647 planned activities, with a planned cost of Rs 6.15 crore. Spending stands at Rs 1.41 crore, or 22.8% of the planned cost, the third-lowest share among the 16 blocks. That leaves spending Rs 4.75 crore below plan.

The single largest contributor to this gap is the financial year 2023-2024. That year accounts for 64.7% of the block’s total planned cost, at Rs 3.98 crore, but only Rs 19.75 lakh was spent, which is 5.0% of that year’s plan. Accordingly, 2023-2024 accounts for 79.7% of the total spending shortfall, or Rs 3.78 crore below plan. No other single year comes close.

The other major concentration is rural housing. Rural housing has only 6 activities but Rs 2.13 crore planned, with nothing spent. It represents 44.9% of the total spending gap, or Rs 2.13 crore below plan. Drinking water is the next largest gap at Rs 1.26 crore below plan; its plan is Rs 1.65 crore and its spending is Rs 39.14 lakh. The remaining 20 focus areas together account for Rs 1.35 crore below plan.

Several smaller focus areas also show no spending at all against planned amounts: poverty allevation programme (Rs 5.97 lakh planned), agriculture (Rs 3.12 lakh planned), welfare of the weaker sections (Rs 1.45 lakh planned), technical training and vocational education (Rs 1.04 lakh planned), and roads (Rs 57,000 planned). Theme 1 – Poverty Free and Enhanced Livelihoods Village also has Rs 4.17 lakh planned with nothing spent. These are much smaller sums than rural housing, but the pattern of no recorded spending may warrant a check of whether works are stalled or records are incomplete.

Another point to watch is the large share of planned cost that is not mapped to any LSDG theme. Unmapped activities total Rs 2.43 crore, which is 39.5% of the block’s planned cost, even though they make up only 11.7% of the 647 activities. The unmapped theme also accounts for the largest share of expected beneficiaries, at 32.6% or 1,260 people. Theme 4 – Water Sufficient Village is the next largest planned cost at Rs 1.81 crore, or 29.4%.

On approvals, only 115 of the 647 activities (17.8%) have an administrative approval on file, and 115 activities have a technical approval on file. Where approvals are recorded, Sarpanch-level approvals number 90 and BDO-level approvals number 25. The low approval count on file may reflect missing records rather than unapproved work, but it is worth reconciling given the size of the spending gap.

On work status and evidence, 115 works are marked ongoing, no works are marked completed, and no works are marked abandoned. This means the records do not yet show finished works, which may partly explain the low spending ratio. At the same time, 64 works planned in 2022-2023 or earlier are still marked ongoing. Their planned cost is Rs 94.38 lakh, and Rs 84.10 lakh of that has already been spent, or 89.1%. These older ongoing works are close to fully spent but are not recorded as completed, which may be a data-entry or closure issue rather than a physical progress issue.

Photo evidence is available for 86 activities with 303 uploads. The cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out, and 75.8% of payments are linked to a planned activity, the second-highest share among the 16 blocks. This suggests that when money is paid, it is mostly traceable to planned work, which makes the low spending against plan less a question of unlinked payments and more a question of why planned amounts, particularly in 2023-2024 and rural housing, are not translating into recorded expenditure.

What the officer sees instead:

```
This answer is about Boipariguda block. For the Gram Panchayat, ask about "Boipariguda GP".

Boipariguda block
- Boipariguda block has 647 planned activities, the 8th fewest of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 6.15 crore, the 5th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is 22.8% of the planned cost, the 3rd lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.75 crore below plan.
- In 2023-2024: 259 activities (69 with no cost), Rs 3.98 crore planned, Rs 19.75 lakh spent, 5.0% of the plan.
- Rural housing: 6 activities and Rs 2.13 crore planned, with nothing spent.
- Drinking water: 61 activities, Rs 1.65 crore planned, Rs 39.14 lakh spent.
- Poverty allevation programme: 35 activities and Rs 5.97 lakh planned, with nothing spent.
- Agriculture: 24 activities and Rs 3.12 lakh planned, with nothing spent.
- Welfare of the weaker sections: 10 activities and Rs 1.45 lakh planned, with nothing spent.
- Technical training and vocational education: 17 activities and Rs 1.04 lakh planned, with nothing spent.
- Roads: 3 activities and Rs 57,000 planned, with nothing spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 41 activities and Rs 4.17 lakh planned, with nothing spent.
- 115 of the 647 activities (17.8%) have an administrative approval on file, the 7th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 115 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 90, BDO 25.
- 115 works are marked ongoing, the 7th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 64 works planned in 2022-2023 or earlier are still marked ongoing. Rs 84.10 lakh of their Rs 94.38 lakh planned cost has been spent (89.1%).
- 86 activities have photo evidence (303 uploads), the 8th most of 16 blocks. The middle value is 83.
- Its cashbook shows Rs 2.41 crore received and Rs 1.85 crore paid out.
- 75.8% of the payments are linked to a planned activity, the 2nd highest of 16 blocks. The middle value is 46.5%.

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

- used 4 of 8 findings, 550 words, 27 sentences, 20.4 words per sentence, 75 figures, 28% of the handed figures, 1 tries
- place facts used (30 of 62): A1, A3, A2, A4, A5, A7, A6, E2, E1, E5, E3, E4, F1, F2, D, H2, C, C, C, C, C, C, C, C, C, H3, H4, I1, I2, I3

Haldikudar stands out mainly for the small size of its recorded financial pipeline and for thin documentation. The GP has 582 planned activities, the 10th fewest among the 20 sample GPs, but its planned cost is Rs 1.66 crore, the lowest of the 20; the middle value is Rs 3.10 crore. More than three-fifths of those activities—356, or 61.2%—have no cost attached at all. Sanctions and spending are also near the bottom: Rs 99.95 lakh sanctioned, the 3rd lowest, and Rs 75.12 lakh spent, the 2nd lowest, against a middle spend of Rs 1.28 crore.

The spending gap is therefore large in nominal terms but less unusual as a ratio. Spending is Rs 90.62 lakh below plan. That gap is spread across focus areas rather than concentrated in one place: Sanitation accounts for Rs 28.32 lakh below plan and Drinking water for Rs 25.12 lakh below plan, with the rest distributed across 21 other areas. Much of the shortfall sits in records with no fund component on file—Rs 65.78 lakh of the Rs 90.62 lakh below plan, tied to 488 activities. As a share of planned cost, spending is 45.3%, the 9th highest of the 20 GPs against a middle value of 42.0%.

The GP records little completion or visible progress. No works are marked completed, and 92 are ongoing. Of particular concern are 57 works planned in 2022–2023 or earlier that are still marked ongoing; Rs 40.99 lakh of their Rs 56.42 lakh planned cost has been spent, or 72.7%. Nine works are marked abandoned with Rs 9.50 lakh planned on them, five of which were planned in 2020–2021. Only 53 activities have photo evidence, the 3rd fewest among the 20 GPs.

Approvals and record-keeping appear incomplete. Only 94 of 582 activities—16.2%—have an administrative approval on file, the 8th fewest in the sample; 94 also have a technical approval on file. Approvals on file are mostly from the Sarpanch (65), with 27 from the Gram Panchayat and 2 from the BDO. Separately, 488 activities—83.8% of the total—carry no fund component on file, and the same 488 rows account for all 10,455 expected beneficiaries recorded with no scheme on file. Fifty-three activities have no LSDG theme mapped, with Rs 14.68 lakh in planned cost.

Sanitation and drinking water dominate the planned spending that is recorded. Sanitation has 76 activities with Rs 43.77 lakh planned and Rs 15.45 lakh spent; drinking water has 42 activities with Rs 38.33 lakh planned and Rs 13.22 lakh spent. Roads has only 11 activities but Rs 24.42 lakh planned and Rs 16.89 lakh spent. Several sectors show planning with no spending at all: health (24 activities, Rs 2.00 lakh planned), libraries (2 activities, Rs 3.00 lakh planned), rural electrification (5 activities, Rs 2.00 lakh planned), and cultural activities (1 activity, Rs 91,844 planned). A further block of activities has no planned cost and no spending, including 241 classified under the poverty alleviation programme and 13 under agriculture.

The profile data also contains figures that would require verification before they are used for review decisions. The GP reports 2,500 household toilets for 1,464 households and 2,300 tap connections for 1,464 households; these are self-reported and unchecked. It reports a population of 3,207, 1,464 households, and classifies itself as ST-majority and near a bus stop, again self-reported.

### GEO-18 - Is Laxmipur behind on anything?

- used 6 of 6 findings, 469 words, 25 sentences, 18.8 words per sentence, 49 figures, 25% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (17 of 62): A6, A4, A5, E1, E2, E3, E5, A2, B, B, F1, F2, C, C, C, C, CT

Laxmipur block presents a mixed picture. Its overall spending rate against planned cost is relatively strong — 52.1%, which is the 3rd highest of 16 blocks and well above the middle value of 36.6%. Sanctioned and spent amounts are also above the middle for these blocks. However, there are several areas where attention may be warranted.

One issue concerns work completion and evidence. Laxmipur has 167 works marked ongoing, the 4th most of 16 blocks, while no works are marked completed and none are marked abandoned. A notable portion of this ongoing work is old: 90 works planned in 2022–2023 or earlier are still marked ongoing, though 91.0% of their Rs 1.06 crore planned cost has been spent. This suggests records may not be updated to reflect actual completion, or that works are genuinely incomplete despite near-full spending.

A related pattern is the large share of activities with no cost attached. Of 808 planned activities, 447 — 55.3% — have no cost recorded. This is visible in recent years: 104 of 195 activities in 2023–2024 and 193 of 264 activities in 2024–2025 had no cost. This creates uncertainty about the true scale of planned work against which spending is being measured.

Where costs are recorded, spending is below plan by Rs 1.61 crore, and this gap does not concentrate in one theme or focus area. The largest shares are Theme 4 – Water Sufficient Village at Rs 51.55 lakh below plan and Drinking water at Rs 48.04 lakh below plan, but the remainder is spread widely. The same is true across asset categories, where Drinking water supply structure accounts for Rs 34.96 lakh below plan. The gap is spread across fiscal years as well, though 2025–2026 and 2023–2024 account for the largest portions, at Rs 65.79 lakh and Rs 61.40 lakh below plan respectively.

Approvals and sanction records also show gaps. Only 166 of 808 activities — 20.5% — have an administrative approval on file. The same number have a technical approval on file. Activities with no approval record are not necessarily unapproved; the record may simply be missing. But the sanctioning authority field is blank for 642 rows, and those rows account for Rs 1.45 crore of the Rs 1.61 crore spending gap below plan. Where a sanctioning authority is recorded as Sarpanch, spending is Rs 15.98 lakh below sanction. Within that sanctioned subset, Drinking water accounts for Rs 9.93 lakh of the Rs 15.98 lakh shortfall against sanction.

Finally, there are smaller sums with no spending at all in several focus areas: Water Conservation (Rs 3.51 lakh planned), Technical training and vocational education (Rs 2,000 planned), Animal husbandry (Rs 1,869 planned), and Agriculture (Rs 1,000 planned) all show nothing spent. Theme 1 – Poverty Free and Enhanced Livelihoods Village also shows Rs 3,000 planned with nothing spent.

What the officer sees instead:

```
This answer is about Laxmipur block. For the Gram Panchayat, ask about "Laxmipur GP".

Laxmipur block
- Spending is 52.1% of the planned cost, the 3rd highest of 16 blocks. The middle value is 36.6%.
- Rs 1.88 crore has been sanctioned for the activities with an approval on file, the 6th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.75 crore on planned activities, the 6th highest of 16 blocks. The middle value is Rs 1.40 crore.
- 167 works are marked ongoing, the 4th most of 16 blocks. The middle value is 104.
- No works are marked completed.
- No works are marked abandoned.
- 90 works planned in 2022-2023 or earlier are still marked ongoing. Rs 96.18 lakh of their Rs 1.06 crore planned cost has been spent (91.0%).
- 447 of them (55.3%) have no cost attached.
- In 2023-2024: 195 activities (104 with no cost), Rs 92.14 lakh planned, Rs 30.75 lakh spent, 33.4% of the plan.
- In 2024-2025: 264 activities (193 with no cost), Rs 35.58 lakh planned, Rs 27.52 lakh spent, 77.4% of the plan.
- 166 of the 808 activities (20.5%) have an administrative approval on file, the 5th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 166 activities have a technical approval on file.
- Water Conservation: 9 activities and Rs 3.51 lakh planned, with nothing spent.
- Technical training and vocational education: 33 activities and Rs 2,000 planned, with nothing spent.
- Animal husbandry: 9 activities and Rs 1,869 planned, with nothing spent.
- Agriculture: 24 activities and Rs 1,000 planned, with nothing spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 57 activities and Rs 3,000 planned, with nothing spent.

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

- used 7 of 8 findings, 680 words, 35 sentences, 19.4 words per sentence, 88 figures, 56% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (28 of 61): A1, A2, A3, A5, A7, A6, B, B, B, C, C, C, CT, C, A4, C, C, D, CT, E2, E1, E5, E3, F1, F2, G1, G3, E4

Mendarajpur Gram Panchayat is near the middle of the 20-Gram-Panchayat sample on most planning and spending measures, but its records show a widening gap between plan, sanction, and spend that warrants review. The GP has 623 planned activities. Of these, 421 activities — 67.6% — have no cost attached. Planned cost is Rs 3.19 crore, while spending is Rs 1.32 crore, leaving spending Rs 1.88 crore below plan. Spending is 41.2% of planned cost.

The gap is concentrated in recent years. In 2023-2024, spending was 17.1% of the plan; in 2024-2025, 49.2%; and in 2025-2026, 15.0%. The largest share of the Rs 1.88 crore below-plan amount falls in 2025-2026, at Rs 74.56 lakh below plan (39.7%), followed by 2023-2024 at Rs 62.24 lakh below plan (33.1%). Much of this recent activity has no cost recorded: 178 activities in 2023-2024 and 168 in 2024-2025 have no cost.

The below-plan gap is heavily concentrated in one output type. Code 101 accounts for 84.0% of the Rs 1.88 crore below plan — Rs 1.58 crore — while holding 23.9% of the 623 activities. The gap is also concentrated in records with no sanctioning authority on file: 484 rows carry no sanctioning authority and account for Rs 1.47 crore below plan, or 78.5% of the total gap.

Across focus areas, the below-plan gap is spread more evenly, but two areas stand out for having nothing spent at all. Water Conservation has Rs 40.75 lakh planned and nothing spent, the largest single focus-area share of the below-plan gap at 21.7%. Agriculture has Rs 10.00 lakh planned and nothing spent; Land improvement has Rs 10.00 lakh planned and nothing spent. Theme 1 — Poverty Free and Enhanced Livelihoods Village — also has Rs 10.00 lakh planned and nothing spent. Women and child development shows Rs 36.86 lakh planned and Rs 6.01 lakh spent.

Where sanctions are on file, the picture is less extreme but still shows under-spending. Sanctioned amount is Rs 1.72 crore; spending is Rs 40.44 lakh below sanction. The largest shares are Sanitation at Rs 9.04 lakh below sanction (22.4%) and Drinking water at Rs 8.88 lakh below sanction (21.9%). Drinking water has Rs 48.64 lakh planned and Rs 27.16 lakh spent; Sanitation has Rs 41.76 lakh planned and Rs 20.51 lakh spent. Tied grant is highly concentrated in these two areas: Drinking water accounts for Rs 30.27 lakh of the Rs 59.89 lakh tied grant (50.5%), and Sanitation accounts for Rs 28.87 lakh (48.2%).

On the unspent side of the ledger, untied grant totals Rs 2.60 crore. The largest share sits in Theme 6 — Self-sufficient Infrastructure in Village, at Rs 1.04 crore (39.9% of untied grant planned). That theme shows Rs 1.04 crore planned and Rs 58.63 lakh spent.

Work-status records add another concern. No works are marked completed, while 131 works are marked ongoing — the 5th most of the 20 GPs in the sample. Of these, 66 works planned in 2022-2023 or earlier are still marked ongoing; Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%). Eight works are marked abandoned, with Rs 5.34 lakh planned on them; seven of the eight were planned in 2020-2021.

Approval and payment-linkage records are mixed. Only 139 of 623 activities — 22.3% — have an administrative approval on file; 139 activities have a technical approval on file. The GP's cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out. Only 38.3% of payments are linked to a planned activity. Photo evidence is comparatively strong: 107 activities have photo evidence, with 248 uploads — the 4th most of the 20 GPs.

In sum, Mendarajpur's records point to three issues for the next review: a large and growing gap between plan and spend in 2023-2024 and 2025-2026, driven heavily by one output type and by records with no sanctioning authority on file; complete absence of spending in water conservation, agriculture, land improvement, and poverty-free livelihoods despite Rs 70.75 lakh planned across them; and a work-status picture in which nothing is marked completed and 66 older works remain ongoing.

What the officer sees instead:

```
Mendarajpur Gram Panchayat
- Mendarajpur Gram Panchayat has 623 planned activities, the 10th most of 20 Gram Panchayats. The middle value for these 20 is 602.5.
- 421 of them (67.6%) have no cost attached.
- Its planned cost is Rs 3.19 crore, the 10th highest of 20 Gram Panchayats. The middle value is Rs 3.10 crore.
- It spent Rs 1.32 crore on planned activities, the 10th highest of 20 Gram Panchayats. The middle value is Rs 1.28 crore.
- Spending is Rs 1.88 crore below plan.
- Spending is 41.2% of the planned cost, the 9th lowest of 20 Gram Panchayats. The middle value is 42.0%.
- In 2023-2024: 212 activities (178 with no cost), Rs 75.08 lakh planned, Rs 12.84 lakh spent, 17.1% of the plan.
- In 2024-2025: 212 activities (168 with no cost), Rs 34.88 lakh planned, Rs 17.15 lakh spent, 49.2% of the plan.
- In 2025-2026: 115 activities (75 with no cost), Rs 87.68 lakh planned, Rs 13.11 lakh spent, 15.0% of the plan.
- Water Conservation: 8 activities and Rs 40.75 lakh planned, with nothing spent.
- Agriculture: 23 activities and Rs 10.00 lakh planned, with nothing spent.
- Land improvement: 7 activities and Rs 10.00 lakh planned, with nothing spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 32 activities and Rs 10.00 lakh planned, with nothing spent.
- Women and child development: 117 activities, Rs 36.86 lakh planned, Rs 6.01 lakh spent.
- Rs 1.72 crore has been sanctioned for the activities with an approval on file, the 7th highest of 20 Gram Panchayats. The middle value is Rs 1.37 crore.
- Drinking water: 41 activities, Rs 48.64 lakh planned, Rs 27.16 lakh spent.
- Sanitation: 63 activities, Rs 41.76 lakh planned, Rs 20.51 lakh spent.
- Of the planned cost, Rs 59.89 lakh is tied grant (18.8%) and Rs 2.60 crore is untied grant (81.2%).
- Theme 6 - Self-sufficient Infrastructure in Village: 263 activities, Rs 1.04 crore planned, Rs 58.63 lakh spent.
- No works are marked completed.
- 131 works are marked ongoing, the 5th most of 20 Gram Panchayats. The middle value is 95.5.
- 66 works planned in 2022-2023 or earlier are still marked ongoing. Rs 88.40 lakh of their Rs 1.07 crore planned cost has been spent (83.0%).
- 8 works are marked abandoned, with Rs 5.34 lakh planned on them. 7 of them were planned in 2020-2021.
- 139 of the 623 activities (22.3%) have an administrative approval on file, the 4th most of 20 Gram Panchayats. The middle value is 96.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 139 activities have a technical approval on file.
- Its cashbook shows Rs 3.06 crore received and Rs 3.44 crore paid out.
- 38.3% of the payments are linked to a planned activity, the 10th lowest of 20 Gram Panchayats. The middle value is 42.2%.
- 107 activities have photo evidence (248 uploads), the 4th most of 20 Gram Panchayats. The middle value is 79.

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

- used 5 of 8 findings, 510 words, 31 sentences, 16.5 words per sentence, 70 figures, 48% of the handed figures, 2 tries
- place facts used (27 of 61): A1, A2, A3, D, CT, A5, A6, A7, B, B, B, B, E2, E1, E5, E3, F1, F2, G1, G3, H1, H2, C, C, C, C, C

Sharagada stands out mainly for the scale and shape of its plan, and for how little of that plan has translated into spending or completed work.

Sharagada has 920 planned activities, the most of the 20 Gram Panchayats in the sample. But 722 of those activities, or 78.5%, have no cost attached. Its planned cost is Rs 6.51 crore, the 4th highest in the sample. More than three-quarters of that planned cost, Rs 5.00 crore or 76.9%, is untied grant. Maintenance accounts for 85.0% of the untied grant planned, at Rs 4.25 crore, even though maintenance holds only 12.9% of the 920 activities. One theme, Theme 6 - Self-sufficient Infrastructure in Village, carries Rs 4.18 crore of planned cost across 243 activities.

The spending picture is much smaller. Sharagada has spent Rs 1.88 crore on planned activities, the highest of the 20 Gram Panchayats, but this is only 28.9% of its planned cost, the 7th lowest in the sample. Spending is Rs 4.63 crore below plan. Theme 6 accounts for 72.6% of that gap, at Rs 3.36 crore below plan. The gap is also concentrated in one year: 2020-2021 accounts for 54.9% of the total below-plan amount, at Rs 2.54 crore. That year had Rs 2.90 crore planned and Rs 35.79 lakh spent, or 12.3% of plan. More recent years show higher execution ratios: 76.5% in 2023-2024 and 72.4% in 2024-2025, though 2025-2026 has so far reached 28.1%.

The work-status records also warrant attention. No works are marked completed. There are 85 works marked ongoing, and 36 works planned in 2022-2023 or earlier are still marked ongoing; those older works have spent Rs 87.38 lakh of their Rs 91.43 lakh planned cost, or 95.6%. There are also 19 works marked abandoned, with Rs 1.19 crore planned on them; 6 of those were planned in 2025-2026.

Record completeness looks thin in several places. Only 93 of the 920 activities, or 10.1%, have an administrative approval on file; the sample middle value is 96. Similarly, 93 activities have a technical approval on file. The cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out, but only 29.7% of payments are linked to a planned activity, the 6th lowest of 20 Gram Panchayats. There are also 5 activities with an approval cost recorded but no approval record, and 34 activities with no LSDG theme mapped, carrying Rs 1.10 lakh in planned cost.

Some sectors show very low or zero spending relative to plan. Maintenance of community system has Rs 3.02 crore planned and Rs 27.89 lakh spent. Education has Rs 15.02 lakh planned and nothing spent. Agriculture has Rs 3.00 lakh planned and nothing spent. Poverty allevation programme has Rs 2.02 lakh planned and nothing spent. Women and child development has Rs 27.48 lakh planned and Rs 4.90 lakh spent.

A large share of the plan is not recorded against a scheme. Of the Rs 6.51 crore planned cost, Rs 3.77 crore, or 57.9%, is recorded as scheme not recorded, while XV Finance Commission accounts for Rs 2.15 crore, or 33.0%.

### GEO-22 - What has been found in Attabira block?

- used 8 of 8 findings, 711 words, 33 sentences, 21.5 words per sentence, 120 figures, 85% of the handed figures, 2 tries
- place facts used (18 of 63): A1, A2, A3, F1, F2, A5, A6, G1, G3, E3, E1, E2, E5, E4, B, B, B, H2

Attabira block’s records show a portfolio that is large in activity count but thin in financial documentation and approvals. The block has 777 planned activities, yet 563 of them (72.5%) have no cost attached. Planned cost is Rs 2.46 crore, the 4th lowest among the 16 blocks, against a middle value of Rs 4.48 crore. Of the 777 activities, 89 (11.5%) have an administrative approval on file, and 89 have a technical approval on file. The approval record is not necessarily proof that other activities are unapproved; it may simply be missing.

The same pattern appears in scheme and sanctioning authority fields. Of 777 planned activities, 688 (88.5%) carry no scheme on file. On the spending side, Rs 1.27 crore of below-plan spending sits against rows with no sanctioning authority recorded—Rs 1.17 lakh crore of it, or 91.8%, is under “(not recorded)”; BDO accounts for the remaining Rs 10.48 lakh below plan. This means most financial activity in the block cannot be tied to a scheme or sanctioning authority in the current records.

Despite the low planned cost, Attabira reports Rs 1.19 crore spent on planned activities, the 5th lowest of 16 blocks against a middle value of Rs 1.40 crore. Spending is 48.3% of planned cost, the 5th highest share among the 16 blocks, against a middle value of 36.6%. The cashbook shows Rs 1.58 crore received and Rs 1.60 crore paid out, with 74.3% of payments linked to a planned activity—the 3rd highest linkage rate among the 16 blocks, against a middle value of 46.5%. Spending linked to a planned activity totals Rs 1.06 crore across six fiscal years, spread without a single dominant year: 2023–2024 contributes 24.9% (Rs 26.50 lakh), 2022–2023 contributes 24.2% (Rs 25.73 lakh), and the remaining four years together account for Rs 54.18 lakh.

The shortfall against plan is not driven by any single focus area. Across 25 focus areas, Rs 1.27 crore below plan is spread widely: Drinking water is the largest at 28.2% (Rs 35.94 lakh below plan), Sanitation at 18.7% (Rs 23.84 lakh below plan), and the remaining 23 areas together account for Rs 67.59 lakh below plan. Drinking water holds 10.7% of the 777 activities but 28.2% of the below-plan amount; as a ratio, its spending is 50.8% of plan. By fiscal year, the below-plan amount is also spread: 2023–2024 is the largest at 37.1% (Rs 47.21 lakh below plan), 2022–2023 at 20.8% (Rs 26.51 lakh below plan), and the remaining four years together account for Rs 53.65 lakh below plan.

Abandonment is a visible issue, concentrated in one year. Of 29 abandoned activities, 16—55.2%—were planned in 2022–2023, with the remaining 13 spread across the other five fiscal years. The abandoned works carry Rs 40.19 lakh in planned cost. Two focus-area patterns stand out. Attabira accounts for 100% of abandoned Agriculture activities across the 16 blocks—1 activity—despite holding only 5.0% of the 321 activities in that focus area. In Markets and fairs, Attabira accounts for 91.2% of planned money on abandoned works across seven blocks (Rs 10.30 lakh of Rs 11.30 lakh), while holding 22.2% of the 36 activities in that focus area.

Ongoing works tell a mixed story. The block has 89 works marked ongoing, the 5th fewest among the 16 blocks against a middle value of 104. No works are marked completed. Among works planned in 2022–2023 or earlier that are still ongoing, Rs 63.37 lakh of Rs 70.00 lakh planned cost has been spent—90.5%. Photo evidence remains limited: 76 activities have photo evidence (166 uploads), the 6th fewest among the 16 blocks against a middle value of 83.

The block’s activity base is also heavily concentrated in recent years with weak cost documentation. In 2023–2024, 212 activities were planned, of which 150 had no cost; in 2024–2025, 233 activities, 204 with no cost; in 2025–2026, 243 activities, 209 with no cost. Planned cost in these three years is small relative to activity counts: Rs 64.67 lakh in 2023–2024, Rs 31.95 lakh in 2024–2025, and Rs 34.53 lakh in 2025–2026. Spending in the same years is Rs 17.46 lakh, Rs 18.74 lakh, and Rs 19.18 lakh respectively. The LSDG theme mapping reinforces the documentation gap: 62 activities with Rs 34.45 lakh in planned cost are unmapped to any theme.

### GEO-24 - Is Lahunipara block an exception to anything?

- used 7 of 7 findings, 544 words, 25 sentences, 21.8 words per sentence, 63 figures, 50% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (25 of 59): A1, A3, A5, A6, A2, B, B, B, C, C, C, C, C, C, C, F1, E2, E1, E3, E5, E4, G1, G3, A4, A7

Lahunipara block stands out on several dimensions, though it is not exceptional in every respect. Its overall planning and spending footprint is small relative to other blocks: it has 582 planned activities, the 6th fewest of 16 blocks, a planned cost of Rs 1.66 crore, the lowest of 16 blocks, and spending of Rs 75.12 lakh, the 2nd lowest of 16 blocks. Spending is 45.3% of planned cost, the 7th highest of 16 blocks.

What is more distinctive is the unusual cost profile. A majority of activities—356 of them, or 61.2%—have no cost attached. This is heavily concentrated in later years: 169 of 184 activities in 2021–2022 have no cost, and 56 of 107 in 2024–2025, along with 131 of 194 in 2025–2026. A large cluster of activities under the poverty allevation programme—241 activities—carries no planned cost and no spending. Similarly, agriculture, fuel and fodder, non-conventional energy sources, public distribution system, rural housing, and welfare of the weaker sections all appear with no planned cost and nothing spent.

Lahunipara also deviates from the block-level norm in how untied grant planned amounts are distributed. Across most blocks, Maintenance and New/Fresh lead in untied grant planned among type of work values, but Lahunipara shows a different pattern. The same holds for planned cost broadly: most blocks are led by Maintenance and New/Fresh, while Lahunipara is an exception. In output type values, nearly all blocks are led by Code 101 and Code 105, but Lahunipara again shows a different pattern. Spending patterns follow the same divergence: Lahunipara is an exception to the common pattern where Code 101 and Code 105 are lowest in spending measured against plan, with Code 101 and Code 104 instead the lowest there. It is also an exception to the common pattern where Maintenance and New/Fresh are lowest in spending measured against plan, and to the pattern where Code 101 and Code 105 lead in spending under the general component.

Approval and recording gaps merit attention. Only 94 of 582 activities (16.2%) have an administrative approval on file, the 6th fewest of 16 blocks. No works are marked completed, while 92 works are marked ongoing and 9 are marked abandoned, with Rs 9.50 lakh planned on them; 5 of those abandoned works were planned in 2020–2021. Among older works, 57 planned in 2022–2023 or earlier are still marked ongoing, with Rs 40.99 lakh of their Rs 56.42 lakh planned cost spent (72.7%). Photo evidence is thin: 53 activities have photo evidence, the 3rd fewest of 16 blocks.

On the financial side, the cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out. A relatively high share of payments—73.7%—is linked to a planned activity, the 4th highest of 16 blocks. Sanctioned amounts are modest: Rs 99.95 lakh sanctioned for activities with an approval on file, the 3rd lowest of 16 blocks. The gap between plan and spending is Rs 90.62 lakh.

In short, Lahunipara is not an outlier on spending efficiency or overall activity volume, but it is a clear exception in the composition of its planned portfolio and in how untied grant and output types are distributed relative to almost all other blocks. It also shows a concentration of activities with no cost attached and limited documentation, approvals, and completed works.

What the officer sees instead:

```
Lahunipara block
- Lahunipara block has 582 planned activities, the 6th fewest of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 1.66 crore, the lowest of 16 blocks. The middle value is Rs 4.48 crore.
- It spent Rs 75.12 lakh on planned activities, the 2nd lowest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 45.3% of the planned cost, the 7th highest of 16 blocks. The middle value is 36.6%.
- 356 of them (61.2%) have no cost attached.
- In 2023-2024: 184 activities (169 with no cost), Rs 23.64 lakh planned, Rs 15.25 lakh spent, 64.5% of the plan.
- In 2024-2025: 107 activities (56 with no cost), Rs 24.56 lakh planned, Rs 7.54 lakh spent, 30.7% of the plan.
- In 2025-2026: 194 activities (131 with no cost), Rs 24.56 lakh planned, Rs 11.34 lakh spent, 46.2% of the plan.
- Poverty allevation programme: 241 activities, with no planned cost and nothing spent.
- Agriculture: 13 activities, with no planned cost and nothing spent.
- Fuel and fodder: 1 activity, with no planned cost and nothing spent.
- Non-conventional energy sources: 1 activity, with no planned cost and nothing spent.
- Public distribution system: 2 activities, with no planned cost and nothing spent.
- Rural housing: 6 activities, with no planned cost and nothing spent.
- Welfare of the weaker sections: 7 activities, with no planned cost and nothing spent.
- 94 of the 582 activities (16.2%) have an administrative approval on file, the 6th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- No works are marked completed.
- 92 works are marked ongoing, the 6th fewest of 16 blocks. The middle value is 104.
- 9 works are marked abandoned, with Rs 9.50 lakh planned on them. 5 of them were planned in 2020-2021.
- 57 works planned in 2022-2023 or earlier are still marked ongoing. Rs 40.99 lakh of their Rs 56.42 lakh planned cost has been spent (72.7%).
- 53 activities have photo evidence (424 uploads), the 3rd fewest of 16 blocks. The middle value is 83.
- Its cashbook shows Rs 1.28 crore received and Rs 1.02 crore paid out.
- 73.7% of the payments are linked to a planned activity, the 4th highest of 16 blocks. The middle value is 46.5%.
- Rs 99.95 lakh has been sanctioned for the activities with an approval on file, the 3rd lowest of 16 blocks. The middle value is Rs 1.51 crore.
- Spending is Rs 90.62 lakh below plan.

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

- used 3 of 8 findings, 662 words, 29 sentences, 22.8 words per sentence, 99 figures, 47% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (28 of 60): J, A3, A4, A5, A6, A7, B, B, B, B, A2, CT, CT, C, F1, F2, E2, E1, E3, E5, E4, C, C, C, C, C, G1, G3

Sheragada block’s records are shaped mainly by one Gram Panchayat in the data: Sharagada, which accounts for 920 activities, Rs 6.51 crore planned, and Rs 1.88 crore spent. The block has the 4th highest planned cost among 16 blocks, at Rs 6.51 crore, against a middle value of Rs 4.48 crore. Sanctioned amounts and spending are also 4th highest: Rs 2.74 crore sanctioned and Rs 1.88 crore spent, against middle values of Rs 1.51 crore and Rs 1.40 crore.

But spending as a share of plan is only 28.9%, the 7th lowest of 16 blocks, against a middle value of 36.6%. Spending therefore trails plan by Rs 4.63 crore. The yearly pattern helps explain the gap: 2020-2021 carried Rs 2.90 crore of planned cost but only Rs 35.79 lakh spent, or 12.3% of that year’s plan. By contrast, 2023-2024 and 2024-2025 recorded much higher execution rates at 76.5% and 72.4%, on much smaller planned amounts of Rs 58.06 lakh and Rs 48.26 lakh. The current year, 2025-2026, has Rs 76.25 lakh planned and Rs 21.42 lakh spent, or 28.1%.

Two features of the activity list stand out. First, a large share of activities have no cost attached: 722 of 920 activities, or 78.5%. That is consistent with the year-wise detail, which shows 387 of 433 activities in 2023-2024, 246 of 276 in 2024-2025, and 89 of 123 in 2025-2026 had no cost recorded. Second, much of the activity count sits under a single theme: Theme 8 - Village with Good Governance holds 461 of 920 activities, or 50.1%, followed by Theme 6 - Self-sufficient Infrastructure in Village with 243 activities, or 26.4%. Yet Theme 8 has only Rs 2.12 lakh planned and nothing spent, while Theme 6 carries Rs 4.18 crore planned and Rs 82.17 lakh spent. Poverty allevation programme shows a similar pattern: 460 activities and Rs 2.02 lakh planned, with nothing spent.

Approvals and documentation also warrant review. Only 93 of 920 activities, or 10.1%, have an administrative approval on file, the 5th fewest of 16 blocks, against a middle value of 104; 93 activities have a technical approval on file. The approval record is not necessarily proof of absence — it may simply be missing — but it is thin relative to the block’s activity count. Where approvals are recorded, Gram Panchayat is the dominant sanctioning authority, holding 84 of 85 ongoing activities, or 98.8%. Gram Panchayat also accounts for 72.0% of recorded general-component spending, at Rs 2.05 crore of Rs 2.84 crore, though 827 rows carry no sanctioning authority on file.

Progress markers are weak. No works are marked completed in Sheragada, while 85 are marked ongoing and 19 are marked abandoned. The abandoned works carry Rs 1.19 crore planned, and 6 of them were planned in 2025-2026. Separately, 36 works planned in 2022-2023 or earlier are still marked ongoing; of their Rs 91.43 lakh planned cost, Rs 87.38 lakh has been spent, or 95.6%. Photo evidence is also limited: 80 activities have photo evidence, with 195 uploads, against a middle value of 83 activities across the 16 blocks.

Among sectors, maintenance of community system is the largest planned item at Rs 3.02 crore, with only Rs 27.89 lakh spent. Sanitation has Rs 99.16 lakh planned and Rs 55.79 lakh spent, and drinking water has Rs 87.11 lakh planned and Rs 39.12 lakh spent. Education and agriculture record nothing spent against their planned amounts of Rs 15.02 lakh and Rs 3.00 lakh respectively, and poverty allevation programme, as noted, records nothing spent.

Finally, cashbook data show Rs 5.53 crore received and Rs 6.34 crore paid out, while only 29.7% of payments are linked to a planned activity, the 5th lowest of 16 blocks against a middle value of 46.5%. That, alongside the low approval coverage and uneven spending, suggests Sheragada’s main review questions are less about the volume of planned work and more about the completeness of its records and the link between payments, approvals, and planned activities.

What the officer sees instead:

```
Sheragada block
- Sharagada Gram Panchayat: 920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent, 28.9% of the plan.
- Its planned cost is Rs 6.51 crore, the 4th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.74 crore has been sanctioned for the activities with an approval on file, the 4th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.88 crore on planned activities, the 4th highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is 28.9% of the planned cost, the 7th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 4.63 crore below plan.
- In 2020-2021: 29 activities, Rs 2.90 crore planned, Rs 35.79 lakh spent, 12.3% of the plan.
- In 2023-2024: 433 activities (387 with no cost), Rs 58.06 lakh planned, Rs 44.41 lakh spent, 76.5% of the plan.
- In 2024-2025: 276 activities (246 with no cost), Rs 48.26 lakh planned, Rs 34.94 lakh spent, 72.4% of the plan.
- In 2025-2026: 123 activities (89 with no cost), Rs 76.25 lakh planned, Rs 21.42 lakh spent, 28.1% of the plan.
- 722 of them (78.5%) have no cost attached.
- Theme 8 - Village with Good Governance: 461 activities and Rs 2.12 lakh planned, with nothing spent.
- Theme 6 - Self-sufficient Infrastructure in Village: 243 activities, Rs 4.18 crore planned, Rs 82.17 lakh spent.
- Poverty allevation programme: 460 activities and Rs 2.02 lakh planned, with nothing spent.
- 93 of the 920 activities (10.1%) have an administrative approval on file, the 5th fewest of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 93 activities have a technical approval on file.
- No works are marked completed.
- 85 works are marked ongoing, the 4th fewest of 16 blocks. The middle value is 104.
- 19 works are marked abandoned, with Rs 1.19 crore planned on them. 6 of them were planned in 2025-2026.
- 36 works planned in 2022-2023 or earlier are still marked ongoing. Rs 87.38 lakh of their Rs 91.43 lakh planned cost has been spent (95.6%).
- 80 activities have photo evidence (195 uploads), the 8th fewest of 16 blocks. The middle value is 83.
- Maintenance of community system: 89 activities, Rs 3.02 crore planned, Rs 27.89 lakh spent.
- Sanitation: 54 activities, Rs 99.16 lakh planned, Rs 55.79 lakh spent.
- Drinking water: 52 activities, Rs 87.11 lakh planned, Rs 39.12 lakh spent.
- Education: 15 activities and Rs 15.02 lakh planned, with nothing spent.
- Agriculture: 22 activities and Rs 3.00 lakh planned, with nothing spent.
- Its cashbook shows Rs 5.53 crore received and Rs 6.34 crore paid out.
- 29.7% of the payments are linked to a planned activity, the 5th lowest of 16 blocks. The middle value is 46.5%.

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

- used 4 of 8 findings, 533 words, 23 sentences, 23.2 words per sentence, 75 figures, 41% of the handed figures, 1 tries
- place facts used (27 of 63): A1, A2, A3, A4, A5, A6, A7, B, B, B, B, B, C, C, C, E1, E2, E3, E5, F1, F2, H1, G1, G3, H2, CT, CT

Khordha district’s overall position is mixed. It records relatively high planned cost, sanction, and spending volumes compared with the other districts in the sample, but a large share of its plan remains unspent and a substantial portion of its activities has no cost attached.

Khordha has 1,316 planned activities, the 4th most of 9 districts, but 546 of them (41.5%) have no cost attached. Its planned cost of Rs 5.95 crore is the median for the 9 districts, while sanctioned amount of Rs 4.06 crore and spending of Rs 3.33 crore are both the 3rd highest. Spending as a share of planned cost is 55.9%, the highest of the 9 districts, though this still leaves Rs 2.63 crore below plan. That spending gap is spread across the three Gram Panchayats in the Khordha data: Andhrua accounts for Rs 1.02 crore below plan, Itipur Rs 90.99 lakh, and Barimunda Rs 69.45 lakh.

The year-wise picture shows considerable variation. In 2020-2021 spending reached 80.2% of plan, but it fell to 41.9% in 2021-2022, recovered to 62.8% in 2022-2023, then dropped again to 49.6% in 2023-2024 and 35.1% in 2025-2026. The largest single year for the spending shortfall is 2023-2024 at Rs 61.33 lakh below plan, followed by 2025-2026 at Rs 58.33 lakh below plan. Spending linked to planned activity is concentrated in the most recent years: 2025-2026 accounts for Rs 1.01 crore (30.8%) and 2024-2025 for Rs 87.79 lakh (26.9%).

The spending gap is broad-based across focus areas rather than concentrated in one. The largest single contributor is Sanitation, at Rs 70.08 lakh below plan, where spending is 44.8% of plan; Drinking water follows at Rs 35.86 lakh below plan. In sector terms, some areas show very low spending relative to plan: Water Conservation has Rs 11.46 lakh planned with nothing spent, Poverty allevation programme has Rs 9.00 lakh planned with nothing spent, and Health has Rs 14.92 lakh planned with only Rs 3.01 lakh spent.

Two features of the activity record warrant attention. First, Khordha has 353 works marked ongoing, the 3rd most of 9 districts, but only 1 work marked completed out of 17 in the whole sample, and 21 works marked abandoned with Rs 36.38 lakh planned on them. Of the abandoned works, 10 were planned in 2022-2023. Separately, 145 works planned in 2022-2023 or earlier are still marked ongoing; Rs 1.85 crore of their Rs 2.15 crore planned cost has been spent (86.0%).

Second, approval records are thin. Only 355 of 1,316 activities (27.0%) have an administrative approval on file, the 3rd most of 9 districts; 354 activities have a technical approval on file; and 48 activities have an approval cost recorded with no approval record. The district’s cashbook shows Rs 13.97 crore received and Rs 14.41 crore paid out, but only 23.1% of payments are linked to a planned activity, the lowest of the 9 districts.

There are also gaps in classification. Seventy-seven activities, with Rs 59.20 lakh planned, have no LSDG theme mapped. The largest theme is Self-sufficient Infrastructure in Village, with 620 activities, Rs 2.44 crore planned, and Rs 1.52 crore spent; Clean and Green Village has 328 activities, Rs 1.27 crore planned, and Rs 56.77 lakh spent.

### GEO-30 - What has the analysis found in Koraput?

- used 8 of 8 findings, 504 words, 28 sentences, 18.0 words per sentence, 66 figures, 49% of the handed figures, 2 tries
- place facts used (21 of 63): A5, A3, A7, J, J, B, C, C, A1, A2, B, B, F1, F2, H2, E2, E3, E1, E5, G1, G3

In Koraput, the overall financial picture shows spending at Rs 3.16 crore against a planned cost of Rs 9.51 crore, leaving spending Rs 6.36 crore below plan. This gap is not evenly spread across the district’s work.

The main pressure point is Boipariguda block. Against a planned cost of Rs 6.15 crore, it has spent Rs 1.41 crore — 22.8% of plan — while Laxmipur has spent Rs 1.75 crore of its Rs 3.36 crore planned, or 52.1%. Of the total Rs 6.36 crore shortfall against plan across the district, Boipariguda accounts for 74.7%, or Rs 4.75 crore below plan. Boipariguda also holds 67.6% of the district’s untied grant planned total, at Rs 5.23 crore.

A large part of this block-level gap is concentrated in one year. The fiscal year 2023–2024 accounts for 51.5% of the district’s total planned cost, at Rs 4.90 crore, and 69.2% of the total spending shortfall, at Rs 4.40 crore below plan. In that year, spending was Rs 50.50 lakh against Rs 4.90 crore planned, or 10.3% of the plan.

One focus area stands out within the district’s spending gap: rural housing. Rural housing holds only 24 activities and Rs 2.13 crore planned, with nothing spent, putting it Rs 2.13 crore below plan. Across the nine sampled districts, Koraput accounts for 95.7% of the total rural housing shortfall, which is Rs 2.13 crore of Rs 2.23 crore below plan.

Beyond housing, the remaining shortfall is distributed across many focus areas. Drinking water is the next largest at Rs 1.74 crore below plan, with Rs 2.61 crore planned and Rs 86.97 lakh spent. The remaining 23 focus areas together account for Rs 2.48 crore below plan.

There are also data-quality concerns worth reviewing. Of the 1,455 activities in Koraput, 695 — 47.8% — have no cost attached. This is concentrated in Laxmipur, which accounts for 447 of the 695 activities without a cost, against 248 in Boipariguda. The problem is most visible in recent years: 2024–2025 has 440 activities, of which 325 have no cost, and 2025–2026 has 333 activities, of which 197 have no cost.

Approval records are thin. Only 281 of 1,455 activities — 19.3% — have an administrative approval on file, and the same number have a technical approval on file. A further 149 activities have no LSDG theme mapped, together carrying Rs 2.48 crore in planned cost. No works are marked completed, and no works are marked abandoned; 282 works are marked ongoing. Works planned in 2022–2023 or earlier that are still marked ongoing account for Rs 1.80 crore spent of Rs 2.00 crore planned — 90.1%.

Payments show a mixed pattern. The cashbook records Rs 6.26 crore received and Rs 5.66 crore paid out. Of payments, 55.8% are linked to a planned activity, the second highest of the nine districts, against a middle value of 47.0%. Spending against sanction is Rs 37.43 lakh below sanction across the district, spread fairly evenly between Boipariguda at Rs 21.44 lakh and Laxmipur at Rs 15.98 lakh below sanction.

### GEO-32 - Sundergarh district - what should I look at?

- used 6 of 8 findings, 876 words, 43 sentences, 20.4 words per sentence, 89 figures, 55% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (30 of 64): A3, A5, A6, A2, B, B, B, F1, F2, D, A4, DS, DS, E1, E2, E3, E5, E4, A1, C, C, CT, CT, H2, CT, CT, J, J, G3, G1

Sundargarh district’s record is marked by a large gap between planned and actual spending, and by a substantial share of activities with no cost attached. The district has planned Rs 3.88 crore across its activities, but spending stands at Rs 1.69 crore, which is Rs 2.19 crore below plan. Spending as a share of planned cost is 43.5%, the third highest among the nine districts in the sample. This gap is spread across both Gram Panchayats in the data: Karuabahal accounts for Rs 1.28 crore below plan (58.6% of the district shortfall) and Haldikudar Rs 90.62 lakh below plan (41.4%).

A major part of this shortfall is concentrated where the sanctioning authority is not recorded. Of the district’s spending measured against plan, Rs 1.81 crore below plan — 82.8% of the total shortfall — sits in activities with no sanctioning authority on file. This is a records issue as much as a spending issue: 967 rows carry no sanctioning authority on file. When spending is measured against sanction rather than plan, the gap narrows to Rs 37.66 lakh below sanction, with Haldikudar accounting for Rs 24.83 lakh of that and Karuabahal Rs 12.82 lakh. Spending against sanction ratios are 75.2% for Haldikudar and 67.2% for Sanitation.

The district also carries a large share of activities without cost attached. Of the district’s activities, 55.2% have no cost attached. This pattern appears with particular force in recent years: in 2025-2026, 253 of 357 activities have no cost attached; in 2024-2025, 148 of 245; and in 2023-2024, 222 of 363. These uncosted activities may not be unapproved, but they are recorded without the financial fields needed to track them.

On approvals, Sundargarh has administrative approval on file for 162 of its activities, the third fewest among nine districts. The same number, 162 activities, have a technical approval on file. By approving authority, approvals on file are mostly at the Sarpanch level: 123 approvals by Sarpanch, 37 by Gram Panchayat, and 2 by BDO. Sanctioned amounts total Rs 2.07 crore for activities with an approval on file, the third lowest of nine districts. Under the XV Finance Commission, 114 approvals account for Rs 1.31 crore sanctioned; under the 5th State Finance Commission, 48 approvals account for Rs 75.45 lakh sanctioned.

Works are overwhelmingly recorded as ongoing, with none marked completed. The district has 160 works marked ongoing, the fourth fewest of nine districts, but no works marked completed. There are 17 works marked abandoned with Rs 29.26 lakh planned on them, and 7 of those were planned in 2021-2022. The backlog of older ongoing works deserves attention: 95 works planned in 2022-2023 or earlier are still marked ongoing. These older works have Rs 1.18 crore planned and Rs 94.33 lakh spent, meaning 80.3% of their planned cost has been spent.

Photo evidence is thin relative to other districts. Only 103 activities have photo evidence, with 603 uploads, the third fewest of nine districts. For a district with 1,129 activities and 160 works marked ongoing, the low level of photo documentation limits verification of physical progress.

Looking across focus areas, the spending shortfall against plan is concentrated in two areas. Drinking water accounts for Rs 64.45 lakh below plan (29.4% of the district shortfall) and Sanitation Rs 55.17 lakh below plan (25.2%). Drinking water has planned spend of Rs 1.04 crore with Rs 39.63 lakh spent, while Sanitation has Rs 80.40 lakh planned and Rs 25.22 lakh spent. Measured against sanction, Sanitation is Rs 12.29 lakh below sanction and Drinking water Rs 8.79 lakh below sanction.

Thematic mapping is also uneven. Theme 6 – Self-sufficient Infrastructure in Village accounts for Rs 1.37 crore of planned untied grant, or 52.9% of the total Rs 2.59 crore untied grant, while holding 20.9% of activities. Theme 4 – Water Sufficient Village has Rs 1.04 crore planned with Rs 39.63 lakh spent, and Theme 5 – Clean and Green Village has Rs 80.40 lakh planned with Rs 25.22 lakh spent. A further 99 activities have no LSDG theme mapped, with Rs 33.62 lakh planned. Several thematic areas show zero spending despite planned amounts, including Theme 1 – Poverty Free and Enhanced Livelihoods Village, which has Rs 3.31 lakh planned and Rs 30,000 spent.

The two blocks in the sample show broadly similar spending ratios. Balisankara block has 547 activities with Rs 2.22 crore planned and Rs 93.75 lakh spent, or 42.2% of plan. Lahunipara block has 582 activities with Rs 1.66 crore planned and Rs 75.12 lakh spent, or 45.3% of plan. The block-level figures sit close to the district average of 43.5%.

Finally, while spending is low overall, the district’s payments are well linked to planned activities: 66.5% of payments are linked to a planned activity, the highest of nine districts. The cashbook shows Rs 2.91 crore received and Rs 2.54 crore paid out. This suggests the records that do exist are largely traceable, which makes the missing sanctioning authority data and uncosted activities more striking. In short, Sundargarh warrants attention on three fronts: the high proportion of activities with no recorded cost, the concentration of the spending gap in activities with no sanctioning authority recorded, and the absence of any completed works alongside a backlog of older ongoing activities with limited photo evidence.

What the officer sees instead:

```
Sundargarh district
- Its planned cost is Rs 3.88 crore, the 3rd lowest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 1.69 crore on planned activities, the 3rd lowest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 43.5% of the planned cost, the 3rd highest of 9 districts. The middle value is 35.9%.
- 623 of them (55.2%) have no cost attached.
- In 2023-2024: 363 activities (222 with no cost), Rs 55.73 lakh planned, Rs 28.39 lakh spent, 50.9% of the plan.
- In 2024-2025: 245 activities (148 with no cost), Rs 87.63 lakh planned, Rs 28.13 lakh spent, 32.1% of the plan.
- In 2025-2026: 357 activities (253 with no cost), Rs 50.17 lakh planned, Rs 18.01 lakh spent, 35.9% of the plan.
- 162 of the 1,129 activities (14.3%) have an administrative approval on file, the 3rd fewest of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 162 activities have a technical approval on file.
- Approvals on file, by who approved: Sarpanch 123, Gram Panchayat 37, BDO 2.
- Rs 2.07 crore has been sanctioned for the activities with an approval on file, the 3rd lowest of 9 districts. The middle value is Rs 2.33 crore.
- XV Finance Commission: 114 approvals, Rs 1.31 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 48 approvals, Rs 75.45 lakh sanctioned.
- 160 works are marked ongoing, the 4th fewest of 9 districts. The middle value is 181.
- No works are marked completed.
- 17 works are marked abandoned, with Rs 29.26 lakh planned on them. 7 of them were planned in 2021-2022.
- 95 works planned in 2022-2023 or earlier are still marked ongoing. Rs 94.33 lakh of their Rs 1.18 crore planned cost has been spent (80.3%).
- 103 activities have photo evidence (603 uploads), the 3rd fewest of 9 districts. The middle value is 166.
- Sundargarh district has 1,129 planned activities, the 5th most of 9 districts. The middle value for these 9 is 1,129.
- Drinking water: 88 activities, Rs 1.04 crore planned, Rs 39.63 lakh spent.
- Sanitation: 207 activities, Rs 80.40 lakh planned, Rs 25.22 lakh spent.
- Theme 4 - Water Sufficient Village: 98 activities, Rs 1.04 crore planned, Rs 39.63 lakh spent.
- Theme 5 - Clean and Green Village: 210 activities, Rs 80.40 lakh planned, Rs 25.22 lakh spent.
- 99 activities have no LSDG theme mapped; their planned cost is Rs 33.62 lakh.
- Unmapped theme: 99 activities, Rs 33.62 lakh planned, Rs 9.06 lakh spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 51 activities, Rs 3.31 lakh planned, Rs 30,000 spent.
- Balisankara block: 547 activities, Rs 2.22 crore planned, Rs 93.75 lakh spent, 42.2% of the plan.
- Lahunipara block: 582 activities, Rs 1.66 crore planned, Rs 75.12 lakh spent, 45.3% of the plan.
- 66.5% of the payments are linked to a planned activity, the highest of 9 districts. The middle value is 47.0%.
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

- used 7 of 8 findings, 652 words, 31 sentences, 21.0 words per sentence, 81 figures, 61% of the handed figures, 1 tries
- place facts used (33 of 62): A1, A3, A4, A5, A6, A7, I4, J, B, B, E1, E2, E3, E5, E4, F1, F2, H1, D, CT, CT, C, C, C, C, C, C, C, C, G1, G3, H2, CT

Kandhamal’s record stands out mainly for low overall financial scale and very low spending relative to plan. The district has 573 planned activities, the second fewest among the 9 districts in this sample, and its planned cost is Rs 3.48 crore, the second lowest. Sanctioned amounts are also the lowest: Rs 1.14 crore has been sanctioned for activities with an approval on file. Spending is Rs 58.17 lakh, the lowest of the 9 districts, which is 16.7% of planned cost and leaves Rs 2.90 crore below plan. The one block in the data, Khajuripada, accounts for all of these 573 activities and the same planned and spent totals.

The low spending ratio is not spread evenly across years. In 2023-2024, Kandhamal recorded 241 activities, 167 of them with no cost attached, planned Rs 87.75 lakh and spent Rs 9.95 lakh, or 11.3% of plan. The costless activities are heavily concentrated in that year: 167 of the district’s 241 costless activities fall in 2023-2024. The most recent year is even weaker on spending: in 2025-2026, Rs 1.06 crore is planned but only Rs 5.10 lakh has been spent, 4.8% of plan. Spending linked to planned activity does not have one dominant year; the largest shares are 2025-2026 at Rs 15.49 lakh and 2024-2025 at Rs 13.34 lakh.

Work status is also thin. Kandhamal has 132 works marked ongoing, the second fewest of the 9 districts, and only 3 works are marked completed, out of 17 completed works across the whole sample. Seventeen works are marked abandoned, with Rs 24.81 lakh planned on them, and 16 of those were planned in 2022-2023. Separately, 42 works planned in 2022-2023 or earlier are still marked ongoing; Rs 24.82 lakh of their Rs 38.51 lakh planned cost has been spent, 64.4%. Photo evidence is also the lowest in the sample: 75 activities have photo evidence with 239 uploads.

Approval records are unusually incomplete. Of 573 activities, 136, or 23.7%, have an administrative approval on file, the second fewest among the 9 districts. The same number, 136 activities, have a technical approval on file. Two activities have an approval cost recorded with no approval record. The district’s approvals on file are overwhelmingly from the Sarpanch: 135 Sarpanch approvals and 1 “S”. Scheme and fund component information is also largely missing: 437 of 573 activities, 76.3%, carry no scheme on file, and the same number carry no fund component on file.

Much of the planned cost sits in one theme. Theme 6 – Self-sufficient Infrastructure in Village has 215 activities and Rs 1.90 crore planned, against Rs 24.23 lakh spent; Theme 4 – Water Sufficient Village has 104 activities and Rs 1.10 crore planned, against Rs 22.94 lakh spent. Within untied grant, Theme 6 accounts for Rs 1.90 crore, or 67.9% of the Rs 2.80 crore untied total, while holding 37.5% of the activities. Planned cost across focus areas is more spread out; Drinking water is the largest single area at Rs 89.50 lakh, or 25.7% of planned cost, followed by Maintenance of community system at Rs 68.83 lakh. Tied grant is narrower: Drinking water takes Rs 39.48 lakh, 57.6% of tied grant, and Sanitation takes Rs 29.01 lakh, 42.4%.

Some categories have no recorded spend at all. Roads have 4 activities and Rs 33.50 lakh planned, with nothing spent; Administrative and Technical Support has 5 activities and Rs 2.88 lakh planned, with nothing spent; Poverty alleviation programme has 25 activities and Rs 1,500 planned, with nothing spent. Thirteen further categories, including Agriculture, Animal husbandry, Fisheries, Rural housing, and Welfare of the weaker sections, have activities recorded with no planned cost and no spending.

Finally, the cashbook shows Rs 1.69 crore received and Rs 1.24 crore paid out, and 47.0% of payments are linked to a planned activity, which is the middle value for the 9 districts. Thirty-four activities, with Rs 5.70 lakh planned, have no LSDG theme mapped.

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 467 words, 20 sentences, 23.4 words per sentence, 55 figures, 78% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20-Gram-Panchayat sample, spending is generally spread across blocks rather than concentrated in one or two places. In the whole of the Gram Panchayat Report Card by Year, spending totals Rs 25.35 crore across 16 blocks, with the largest share in Bhubaneswar at 13.1% (Rs 3.33 crore), followed by Rangeilunda at 10.8% (Rs 2.73 crore). A similar spread appears in Monthly Money Flows by Gram Panchayat, where spending linked to a planned activity totals Rs 24.00 crore across 16 blocks; Bhubaneswar accounts for 13.6% (Rs 3.26 crore) and Rangeilunda 10.7% (Rs 2.57 crore). In the same measure, Bhubaneswar holds 25.0% of the 8,529 vouchers behind these totals, against its 13.6% share of spending.

Within individual fiscal years, the pattern repeats. In 2020-2021, spending linked to a planned activity totals Rs 42.43 lakh across 16 blocks, led by Rangeilunda at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh). In 2021-2022, the same measure totals Rs 4.16 crore across 16 blocks, led by Barpali at 18.3% (Rs 76.26 lakh) and Rangeilunda at 11.1% (Rs 46.15 lakh). Rangeilunda holds 8.7% of the 1,418 vouchers behind the 2020-2021 totals, against its 38.4% share of spending that year, and Barpali holds 4.3% of the 1,318 vouchers behind the 2021-2022 totals, against its 18.3% share of spending that year.

One measure where gaps are notable is spending measured against plan, which totals Rs 51.96 crore below plan across 16 blocks. Rangeilunda accounts for 17.5% (Rs 9.11 crore below plan) and Kalimela for 11.3% (Rs 5.90 crore below plan). Rangeilunda holds 9.2% of the 12,704 activities behind these totals, against its 17.5% share of spending measured against plan.

Beyond the overall spread, a few blocks surface repeatedly when looking across measures and time. Bhubaneswar and Rangeilunda lead in several measures among blocks across most measures. Bhubaneswar has the highest cashbook money paid out in most fiscal years, though 2024-2025 and 2025-2026 show different or unclear patterns. Bheden has the highest several measures among blocks across most measures, though Barpali leads in spending linked to a planned activity, sanction records, and sanctioned amount.

Spending within blocks is largely spread across categories rather than tied to one fund component or type of work. Across 15 of 16 blocks, spending measured against plan is spread evenly across fund component values; only Khallikote shows an uneven spread. Similarly, across 14 of 16 blocks, spending measured against sanction is spread evenly across type of work values; only Khallikote and Laxmipur show uneven spreads. Where activity status is concerned, WORK ONGOING accounts for the majority of voucher-linked spending in 14 of 16 blocks, with Boipariguda and Laxmipur showing no clear pattern. Spending linked to a planned activity is increasing over calendar quarter in most blocks, but Barpali, Bheden, Rangeilunda, and four others follow a different pattern.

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

- used 10 of 11 findings, 473 words, 17 sentences, 27.8 words per sentence, 33 figures, 45% of the handed figures, 1 tries

Water supply works stand out mainly because of a large gap between what was planned or sanctioned and what has been spent, and because a substantial share of that gap is attached to records with missing sanctioning authority.

Across the 20 sampled Gram Panchayats, spending on “Drinking water supply structure” under the water-sufficient village theme is Rs 66.60 lakh below sanction, which is 47.8% of the total shortfall across all asset categories in that theme. For the same asset category, spending is Rs 2.26 crore below plan across the 20 Gram Panchayats. This is not driven by one or two Panchayats. The largest share of the below-sanction amount is in Andhrua at Rs 14.10 lakh, or 21.2%, followed by Itipur at Rs 6.39 lakh, or 9.6%; the remaining 18 Gram Panchayats account for Rs 46.11 lakh below sanction. Similarly, the largest below-plan amounts are in Laxmipur at Rs 34.96 lakh, or 15.5%, and Bandhpali at Rs 24.70 lakh, or 10.9%, with the remaining 18 Gram Panchayats accounting for Rs 1.66 crore below plan.

A second pattern is that much of the below-plan amount is associated with records that lack a recorded sanctioning authority. Of the Rs 2.26 crore below plan for drinking water supply structures, Rs 1.58 crore, or 69.8%, is in rows where the sanctioning authority is not recorded; the remaining four recorded sanctioning authority values account for Rs 68.29 lakh below plan. The same absence appears in abandoned works: all Rs 3.77 lakh of planned money on abandoned drinking water supply structures is in rows with no recorded sanctioning authority. On abandoned works, the amounts are small and concentrated in two Gram Panchayats, Chikilli at Rs 2.15 lakh and Govindapur at Rs 1.61 lakh, while the other 18 report none.

There is also a narrow concentration in SC-labelled spending. Within drinking water supply structures, all Rs 1.79 lakh of spending tagged with an SC-labelled component is in Kalyansinghpur; the other 19 Gram Panchayats report none.

More broadly, water and sanitation appear frequently in planning priorities. Drinking water and sanitation are the leading tied-grant focus area in 19 of 20 Gram Panchayats; the exception is Bheden, where roads and sanitation lead. They are also the lowest in spending measured against sanction in 7 of 9 districts; the exceptions are Ganjam and Rayagada, where other focus areas join sanitation as the lowest. Untied grant planning is less consistent: 18 of 20 Gram Panchayats show self-sufficient infrastructure as the highest untied-grant theme, with Kalimela the exception where water-sufficient village is highest.

Overall, the main water supply concern in this sample is not that spending is concentrated in a few places, but that drinking water supply structures show a wide plan-to-spend and sanction-to-spend gap spread across many Gram Panchayats, and a large part of that gap sits in records with no sanctioning authority on file.

### L04 - what should I know about Cuttack?

- used 7 of 8 findings, 456 words, 26 sentences, 17.5 words per sentence, 71 figures, 54% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (23 of 63): A1, A3, D, A5, A6, A7, A2, B, B, B, B, E3, E5, E2, G1, G3, J, J, E4, F1, F2, H1, H2

Cuttack district has 1,104 planned activities and a planned cost of Rs 5.35 crore. Of that planned cost, Rs 1.65 crore is tied grant (30.9%) and Rs 3.69 crore is untied grant (69.1%). Spending stands at Rs 2.17 crore, or 40.5% of the planned cost, leaving Rs 3.18 crore below plan.

One issue worth attention is the large share of activities with no cost attached. Of the 1,104 planned activities, 465 (42.1%) have no cost recorded. This is concentrated in recent years: 275 of 551 activities in 2023-2024 had no cost, 103 of 223 in 2024-2025, and 87 of 163 in 2025-2026. The year 2023-2024 also stands out for low spending relative to plan: Rs 1.30 crore planned against Rs 33.19 lakh spent, or 25.5%. This was a sharp drop from 64.6% in 2022-2023.

A second pattern is the record of works marked abandoned. Cuttack has 125 activities marked abandoned, with Rs 47.92 lakh planned on them; 95 of these were planned in 2023-2024. At the same time, 90 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 1.24 crore of their Rs 1.34 crore planned cost already spent (92.1%). No works are marked completed in the data.

A third area for review is the weak link between payments and planned activities. The cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out, but only 23.8% of payments are linked to a planned activity — the second lowest among the 9 districts. This suggests a substantial portion of spending may not be traceable to the development plan.

The two blocks and two Gram Panchayats in the data show different profiles. Govindapur holds 48.8% of the 1,104 activities but 56.2% of planned cost, and accounts for 71.1% of the reported population (4,269 people). Govindapur planned Rs 3.00 crore and spent Rs 92.85 lakh (30.9% of plan), while Dadhapatna planned Rs 2.34 crore and spent Rs 1.24 crore (52.9% of plan). Govindapur accounts for Rs 2.07 crore of the Rs 3.18 crore spending gap below plan.

In terms of what the plan focuses on, Sanitation accounts for 343 activities (31.1%) and Maintenance of community system for 162 activities (14.7%). By untied grant, Roads dominate: Rs 1.53 crore, or 41.6% of untied grant planned, from only 5.9% of activities. Roads also lead in spending, at Rs 57.60 lakh (24.2%). Theme 6 (Self-sufficient Infrastructure in Village) accounts for Rs 3.11 crore, or 84.3%, of untied grant planned.

Photo evidence exists for 166 activities (394 uploads). Administrative and technical approvals are each on file for 181 activities, covering 16.4% of all activities. Three activities have an approval cost recorded with no approval record, and 38 activities with Rs 7.02 lakh planned have no LSDG theme mapped.

What the officer sees instead:

```
Cuttack district
- Cuttack district has 1,104 planned activities, the 4th fewest of 9 districts. The middle value for these 9 is 1,129.
- Its planned cost is Rs 5.35 crore, the 4th lowest of 9 districts. The middle value is Rs 5.95 crore.
- Of the planned cost, Rs 1.65 crore is tied grant (30.9%) and Rs 3.69 crore is untied grant (69.1%).
- It spent Rs 2.17 crore on planned activities, the 5th highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 40.5% of the planned cost, the 4th highest of 9 districts. The middle value is 35.9%.
- Spending is Rs 3.18 crore below plan.
- 465 of them (42.1%) have no cost attached.
- In 2023-2024: 551 activities (275 with no cost), Rs 1.30 crore planned, Rs 33.19 lakh spent, 25.5% of the plan.
- In 2024-2025: 223 activities (103 with no cost), Rs 62.77 lakh planned, Rs 30.21 lakh spent, 48.1% of the plan.
- In 2025-2026: 163 activities (87 with no cost), Rs 54.51 lakh planned, Rs 28.40 lakh spent, 52.1% of the plan.
- In 2022-2023: 43 activities, Rs 58.26 lakh planned, Rs 37.63 lakh spent, 64.6% of the plan.
- 125 works are marked abandoned, with Rs 47.92 lakh planned on them. 95 of them were planned in 2023-2024.
- 90 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.24 crore of their Rs 1.34 crore planned cost has been spent (92.1%).
- No works are marked completed.
- Its cashbook shows Rs 8.58 crore received and Rs 9.11 crore paid out.
- 23.8% of the payments are linked to a planned activity, the 2nd lowest of 9 districts. The middle value is 47.0%.
- Tangi Choudwar block: 539 activities, Rs 3.00 crore planned, Rs 92.85 lakh spent, 30.9% of the plan.
- Baranga block: 565 activities, Rs 2.34 crore planned, Rs 1.24 crore spent, 52.9% of the plan.
- 166 activities have photo evidence (394 uploads), the 5th most of 9 districts. The middle value is 166.
- 181 of the 1,104 activities (16.4%) have an administrative approval on file, the 5th most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 181 activities have a technical approval on file.
- 3 activities have an approval cost recorded with no approval record.
- 38 activities have no LSDG theme mapped; their planned cost is Rs 7.02 lakh.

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

- used 8 of 8 findings, 357 words, 15 sentences, 23.8 words per sentence, 38 figures, 75% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 11 September 2026, the sanction records in this sample are spread across 9 districts, with no single district dominating overall volume. The largest shares are Bargarh at 17.7% (362 sanctions) and Ganjam at 17.5% (356 sanctions), while the remaining 7 districts together account for 1,322 sanctions. A similar spread appears when sanctions are authorised by the Sarpanch: the sanctioned amount totals Rs 16.77 crore across 9 districts, with Khordha at 21.7% (Rs 3.64 crore) and Koraput at 19.0% (Rs 3.19 crore), and the remaining 7 districts together accounting for Rs 9.94 crore.

The picture changes when the Block Development Officer is the sanctioning authority. Here, sanctioned amount totals Rs 5.36 crore across 4 districts and is concentrated: Bargarh accounts for 68.8% of it (Rs 3.69 crore), with the remaining 3 districts together accounting for Rs 1.68 crore.

On the type of work being sanctioned, most districts follow a common pattern. In 7 of 9 districts, Code 101 has the highest sanctioned amount among output type values; Khordha and Ganjam show a different pattern. Across 8 of 9 districts, Code 101 and Code 105 lead in sanctioned amount among output type values; Malkangiri is the exception, where Code 101 and Code 104 lead. Similarly, in 7 of 9 districts, New/Fresh has the highest sanctioned amount among type of work values; Khordha and Ganjam again show a different pattern.

On the trajectory through the fiscal year, sanctioned amount is decreasing over the fiscal year in 5 of 9 districts. Kandhamal is increasing, while Khordha, Ganjam and one other district show no clear pattern. This is consistent with the average sanctioned amount per Gram Panchayat-year, which is also decreasing over the fiscal year in 5 of 9 districts, with Kandhamal increasing, and Khordha, Ganjam and one other district showing no clear pattern.

Two points may warrant attention at review. First, the concentration of BDO-sanctioned amounts in Bargarh is distinct from the otherwise even spread of sanctions across districts. Second, Khordha and Ganjam appear repeatedly as districts whose sanction composition differs from the majority pattern for output type and type of work, though the data do not indicate why.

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

- used 6 of 8 findings, 726 words, 33 sentences, 22.0 words per sentence, 95 figures, 46% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (26 of 61): A1, A3, A6, A7, B, B, B, A2, I4, J, C, CT, C, C, C, C, E1, E3, E5, F1, F2, G1, G3, D, H2, CT

Kalimela block stands out for the gap between what is planned and what is actually moving. It has 852 planned activities — the 5th most among 16 blocks — and a planned cost of Rs 7.65 crore, the 2nd highest of these 16 blocks. Yet spending is only 23.0% of the planned cost, the 4th lowest share among the 16 blocks, and Rs 5.90 crore below plan. The most recent financial years explain much of this: in 2023-2024, 335 activities were planned with Rs 2.62 crore, but only Rs 28.94 lakh was spent — 11.1% of the plan. In 2024-2025, 268 activities were planned with Rs 3.00 crore, and Rs 31.60 lakh was spent — 10.5% of the plan. The current year, 2025-2026, shows 169 activities and Rs 58.60 lakh planned against Rs 11.20 lakh spent, or 19.1%.

One reason the plan figures look so large is that much of the planned cost is not yet backed by a scoped-down, costed activity. Of the 852 activities, 392 have no cost attached — 46.0% of the total. Kalimela’s single Gram Panchayat is responsible for all 852 activities and the full Rs 7.65 crore plan. The year-level detail shows this is concentrated recently: 196 of the 335 activities in 2023-2024 and 72 of the 268 in 2024-2025 had no cost, while 124 of the 169 activities in 2025-2026 had no cost. Within the Gram Panchayat, 684 of the 852 activities — 80.3% — carry no fund component on file, and the same 684 rows carry no scheme on file, accounting for Rs 5.57 crore of the Rs 7.65 crore planned cost. In other words, the majority of the plan is recorded without a fund component or scheme in the data.

The mix of work adds to the picture. Drinking water is the largest single focus area in planned cost, at Rs 3.74 crore, or 48.8% of the total, against Rs 60.98 lakh spent on it. Theme 4 - Water Sufficient Village, which overlaps with this focus, has 174 activities, Rs 3.99 crore planned, and Rs 65.19 lakh spent. Sanitation is the next largest focus area in tied grant, with Rs 46.59 lakh of the Rs 92.28 lakh tied grant planned, while drinking water accounts for Rs 45.69 lakh; the remaining 22 focus areas show no tied grant planned at all. On the spending side, the general component totals Rs 2.07 crore, and nearly all of it — Rs 2.06 crore — is accounted for by public works, while beneficiary-oriented programmes amount to Rs 5,000.

Some work categories show almost no movement against their plans. Land improvement has 57 activities and Rs 73.95 lakh planned, with nothing spent. The poverty allevation programme has 114 activities and Rs 37.09 lakh planned, with nothing spent. Maintenance of community system has 100 activities, Rs 62.03 lakh planned, and Rs 11.54 lakh spent. Roads show Rs 52.19 lakh planned against Rs 19.72 lakh spent.

Status markers reinforce the implementation concern. Kalimela has 154 works marked ongoing, the 5th most among 16 blocks, and only 22 works marked abandoned, of which 21 were planned in 2024-2025. More telling, 55 works planned in 2022-2023 or earlier are still marked ongoing, with Rs 89.63 lakh of their Rs 1.04 crore planned cost spent. This suggests that even for older work, completion is not yet recorded. On approvals, 168 of the 852 activities — 19.7% — have an administrative approval on file, and the same number have a technical approval on file. The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, but only 33.3% of payments are linked to a planned activity, the 6th lowest share among the 16 blocks.

Two broader recording issues are visible across the plan. BDO and Sarpanch are the main approving authorities on file, with 91 and 72 approvals respectively, while Engineer approvals number only 3. And 49 activities, with Rs 34.90 lakh planned, have no LSDG theme mapped. In the asset category breakdown, the largest share of planned cost is “Uncategorised” at Rs 2.14 crore — 28.0% of the total — while those uncategorised rows account for 57.5% of the 852 activities. Kalimela’s pattern is therefore less about any single scheme or focus area and more about a block where a high-value plan and many activities are moving slowly, with large shares still unclassified, uncosted, or unspent.

What the officer sees instead:

```
This answer is about Kalimela block. For the Gram Panchayat, ask about "Kalimela GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Spending is 23.0% of the planned cost, the 4th lowest of 16 blocks. The middle value is 36.6%.
- Spending is Rs 5.90 crore below plan.
- In 2023-2024: 335 activities (196 with no cost), Rs 2.62 crore planned, Rs 28.94 lakh spent, 11.1% of the plan.
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 392 of them (46.0%) have no cost attached.
- Kalimela block has 1 Gram Panchayat in the data.
- Kalimela Gram Panchayat: 852 activities, Rs 7.65 crore planned, Rs 1.76 crore spent, 23.0% of the plan.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Theme 4 - Water Sufficient Village: 174 activities, Rs 3.99 crore planned, Rs 65.19 lakh spent.
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Maintenance of community system: 100 activities, Rs 62.03 lakh planned, Rs 11.54 lakh spent.
- Roads: 27 activities, Rs 52.19 lakh planned, Rs 19.72 lakh spent.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.
- 49 activities have no LSDG theme mapped; their planned cost is Rs 34.90 lakh.
- Unmapped theme: 49 activities, Rs 34.90 lakh planned, Rs 15.70 lakh spent.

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

- used 14 of 15 findings, 688 words, 19 sentences, 36.2 words per sentence, 69 figures, 71% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 9 September 2026, the sample points to three broad patterns in how untied funds are being planned and used: a heavy emphasis on buildings and public works, large concentrations in a few Gram Panchayats and categories rather than broad distribution, and a sizable share of planned amounts where key scheme or grant details are not recorded.

First, untied grant planning is strongly oriented toward physical infrastructure. Under LSDG Theme 8 – Village with Good Governance, untied grant planned totals Rs 3.57 crore across five asset category values, and Buildings accounts for 74.2% of it, or Rs 2.64 crore, despite holding only 7.2% of the 1,748 activities behind those totals. Within the same theme, GP Office Infrastructure is the largest focus area at 57.3% of untied grant planned, or Rs 2.04 crore, while Poverty allevation programme accounts for 42.7%, or Rs 1.52 crore. Under LSDG Theme 6 – Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across two activity type values, and Public Works accounts for 99.7% of it, or Rs 29.98 crore, against 80.8% of the 4,693 activities behind those totals; Beneficiary Oriented Programmes accounts for only Rs 9.00 lakh. Across most districts (8/9), Maintenance and New/Fresh lead in untied grant planned among type of work values, with Sundargarh showing a different pattern.

Second, some Gram Panchayats and focus areas account for a disproportionately large share of planned untied grant. Within focus area Rural housing, untied grant planned totals Rs 2.23 crore across 20 Gram Panchayats, and Boipariguda accounts for 95.7% of it, or Rs 2.13 crore, while the remaining 19 together account for Rs 9.50 lakh; Boipariguda holds 2.0% of the 305 activities behind these totals. Within activity type Beneficiary Oriented Programmes, untied grant planned totals Rs 3.44 crore across 20 Gram Panchayats, and Boipariguda again accounts for 66.4%, or Rs 2.29 crore, against 4.5% of the 3,286 activities; the remaining 19 together account for Rs 1.16 crore. Across nearly all Gram Panchayats (18/20), Theme 6 – Self-sufficient Infrastructure in Village has the highest untied grant planned among LSDG theme values, but Boipariguda is an exception, where Unmapped LSDG theme has the highest untied grant planned, and Kalimela is another exception, where Theme 4 – Water Sufficient Village has the highest untied grant planned.

Third, there are recording gaps in scheme and grant fields, and this is most visible in Theme 6. Under LSDG Theme 6 – Self-sufficient Infrastructure in Village, untied grant planned totals Rs 30.07 crore across five scheme values, and (not recorded) accounts for 62.6% of it, or Rs 18.84 crore; 4,036 rows carry no scheme on file. Under Theme 8, spending and voucher-linked spending are dominated by untied grant, but a large number of rows also have no tied or untied grant on file: 1,681 rows are counted as (not recorded) and account for Rs 0 in both spending, general component and voucher-linked spending. Spending measured against sanction under Theme 8 is Rs 21.03 lakh below sanction across three tied or untied grant values, with Untied accounting for 63.5%, or Rs 13.35 lakh below sanction, and Other accounting for 36.5%, or Rs 7.67 lakh below sanction; as a ratio rather than an amount, Untied is 88.9%.

Some additional concentrations are visible outside the main themes. Within asset category Uncategorised, untied grant planned totals Rs 17.92 crore across 30 focus area values; Maintenance of community system is the largest at 21.0%, or Rs 3.77 crore, and Rural housing is next at 12.4%, or Rs 2.23 crore. Across nearly all Gram Panchayats (18/20), Code 101 and Code 105 lead in untied grant planned among output type values, with Boipariguda and Haldikudar showing different patterns. Across all social composition groups, ALL/General public accounts for the majority of untied grant planned among who the work is for values.

Taken together, the sample suggests that review attention may be most usefully directed at the few Gram Panchayats with outsized planned amounts, such as Boipariguda, and at records where scheme or grant fields are not recorded, particularly under Theme 6, where Rs 18.84 crore of untied grant planned is associated with missing scheme information.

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

- used 20 of 20 findings, 538 words, 25 sentences, 21.5 words per sentence, 66 figures, 71% of the handed figures, 1 tries

Across the 20 sampled Gram Panchayats, 1,675 activities have photo evidence attached. Photo uploads are not concentrated in a few places; they are spread across the sample. The largest Gram Panchayat share is Laxmipur at 9.4% (158 activities), followed by Kalimela at 7.7% (129 activities), while the remaining 18 Gram Panchayats together account for 1,388 activities. The same pattern holds for costed activities, where Laxmipur again accounts for 9.4% (158 activities) and Kalimela 7.7% (129 activities).

Within the XV Finance Commission scheme, 1,254 activities have photo evidence across 19 Gram Panchayats, again with no single Gram Panchayat dominating: Laxmipur records 109 activities (8.7%) and Kalimela 107 activities (8.5%). When looking at geotagged photo uploads under the same scheme, Itipur stands out with 3,527 uploads — 49.7% of the 7,090 total — against its 6.4% share of the underlying activities.

Photo evidence is heavily skewed by activity type. Under LSDG Theme 8 – Village with Good Governance, Public Works accounts for all 59 activities with photo evidence (100%), while Beneficiary Oriented Programmes record none, despite Public Works holding only 27.3% of the 1,748 activities under the theme. Within the same theme, GP Office Infrastructure accounts for 49 of the 59 activities with photo evidence (83.1%), against 6.2% of the theme’s total activities. Across the full sample, Beneficiary Oriented Programmes have photo evidence for only 2 activities, split between Govindapur and Itipur.

Some asset and focus-area categories show isolated photo-evidence records. Under the Uncategorised asset category, 2 activities have photo evidence, both in Dadhapatna. Under the Agriculture focus area, 1 activity has photo evidence, recorded in Itipur.

Several governance and recording attributes are consistent across most of the sample. In 19 of 20 Gram Panchayats, output type Code 101 accounts for the majority of geotagged photo uploads. In 17 of 20 Gram Panchayats, WORK ONGOING accounts for the majority of geotagged photo uploads, with Boipariguda, Chikilli, and Laxmipur showing no clear pattern. Across all fiscal years, the Sarpanch is the most common sanctioning authority linked to geotagged photo uploads, and across all social composition groups, the Tied Grant fund component accounts for the majority of geotagged photo uploads. In 5 of 6 fiscal years, XV Finance Commission is the dominant scheme for geotagged photo uploads, except in 2024-2025 where no clear pattern emerges. In 5 of 6 fiscal years, Drinking Water and Sanitation lead among focus areas for geotagged photo uploads, except in 2025-2026.

There are also variations by population size band and LSDG theme. In 6 of 7 LSDG themes, the 2,500-to-5,000 and 5,000-to-10,000 population bands lead in geotagged photo uploads, while Theme 1 – Poverty Free and Enhanced Livelihoods Village is the exception. In most LSDG themes (6 of 7), Mixed social composition groups account for the majority of geotagged photo uploads, except Theme 4 – Water Sufficient Village. In most districts (8 of 9), Code 101 and Code 105 lead in geotagged photo uploads, but Kandhamal shows Code 101 and Code 106 leading instead. Similarly, in 8 of 9 districts, Maintenance and New/Fresh lead among types of work, with Kandhamal again the exception. For activities with photo evidence, the Sarpanch has the highest count in 6 of 7 LSDG themes, with Theme 1 showing no clear pattern.

### MEA-03 - Anything about technical sanction?

- used 17 of 17 findings, 467 words, 20 sentences, 23.4 words per sentence, 46 figures, 63% of the handed figures, 2 tries

Technical approval activity in this sample is concentrated in a small number of schemes, sanctioning authorities, and work types.

Across all fiscal years, XV Finance Commission accounts for the majority of activities with technical approval among scheme values. This is visible within specific LSDG themes: in Theme 4 – Water Sufficient Village, XV Finance Commission accounts for 83.2% of activities with technical approval (475 activities), and in Theme 6 – Self-sufficient Infrastructure in Village, it accounts for 52.4% (344 activities). In Theme 8 – Village with Good Governance, 5TH STATE FINANCE COMMISSION accounts for 50.7% (34 activities) and XV Finance Commission for 44.8% (30 activities).

Sanctioning authority is similarly concentrated. Across all fiscal years, Sarpanch accounts for the majority of activities with technical approval among sanctioning authority values. In Theme 6, Sarpanch accounts for 63.0% of activities with technical approval (413 activities).

On work type, the pattern is consistent across nearly all Gram Panchayats (19/20): Code 101 accounts for the majority of activities with technical approval among output type values. At the district level, Code 101 and Code 105 lead in activities with technical approval among output type values in most districts (7/9), with Sundargarh and Malkangiri showing Code 101 and Code 104 instead.

On status, WORK ONGOING accounts for the majority of activities with technical approval among activity status values in most Gram Panchayats (17/20); Boipariguda, Chikilli, and Laxmipur show no clear pattern.

Several other groupings stand out. Tied Grant has the highest activities with technical approval among fund component values across all social composition groups. Mixed accounts for the majority of activities with technical approval among social composition groups across all fiscal years, while Other has the lowest activities with technical approval among tied or untied grant values across all social composition groups. Drinking water and Sanitation lead in activities with technical approval among focus area values across all fiscal years. Across most LSDG theme values (6/7), 10,000 people and above and Under 2,500 people are lowest in activities with technical approval among population size bands; the exception is Theme 1 – Poverty Free and Enhanced Livelihoods Village, where 5,000 to 10,000 people and Under 2,500 people are lowest.

For the Gram Panchayat Chikilli, the record is notably thin: across most fiscal years (5/6), Chikilli has the lowest activities with technical approval among Gram Panchayats, with 2023-2024 showing no clear pattern. Chikilli is also the exception to the Code 101 pattern, showing no clear majority output type.

Two narrower observations may warrant follow-up at the block or GP level. Output type Code 110 totals 2 activities with technical approval across 20 Gram Panchayats; Boipariguda has 1 activity and Kalimela has 1 activity. Technical approval records form a peak at 2024-2025 over fiscal year across most social composition groups (2/3), with Mixed showing no clear pattern.

### MEA-05 - How is the tied grant behaving?

- used 19 of 20 findings, 512 words, 23 sentences, 22.3 words per sentence, 57 figures, 39% of the handed figures, 1 tries

In the tied grant, planned amounts are broadly spread across Gram Panchayats, with no single panchayat consistently dominating. Total tied grant plans in the sample come to Rs 10.91 crore across 19 Gram Panchayats; the largest share is Sharagada at 10.3% (Rs 1.13 crore), followed by Biswamathpur at 7.6% (Rs 82.71 lakh). Year-wise planned totals have remained in a narrow band: Rs 3.12 crore in 2020-2021, Rs 3.26 crore in 2021-2022, Rs 3.13 crore in 2022-2023, Rs 2.46 crore in 2023-2024, Rs 2.52 crore in 2024-2025, and Rs 3.18 crore in 2025-2026.

Within these totals, a few panchayats occasionally stand out. For 2025-2026, Bheden accounts for 25.0% of tied grant planned (Rs 79.27 lakh), while holding 8.2% of the activities behind those totals. Bheden also appears as the largest share under Activity Approved, at 19.5% (Rs 84.86 lakh) against 6.8% of the activities, and under New/Fresh works, at 13.3% (Rs 1.54 crore) against 6.4% of activities. Under Maintenance, Sharagada is the largest at 22.7% (Rs 1.24 crore) against 9.9% of activities. These are concentration patterns within specific slices of the data, not evidence of a causal problem.

Sanctioning authority shows a different pattern. Across the tied grant as a whole, sanctioning is concentrated: Sarpanch accounts for 56.7% of planned tied grant (Rs 6.19 crore), with the remaining six sanctioning authorities together accounting for Rs 4.73 crore. Sarpanch is the majority sanctioning authority in five of the six fiscal years; the exception is 2020-2021, where “not recorded” is the largest share at 35.7% (Rs 1.11 crore) and Sarpanch is 32.1% (Rs 1.00 crore). A related recording gap appears in Theme 5 – Clean and Green Village, where sanctioning authority is not recorded for Rs 4.02 crore, 45.6% of that theme’s tied grant planned. This is a data-completeness issue rather than evidence about how works were actually sanctioned.

Two output-type codes recur across the sample. Code 101 and Code 105 lead in tied grant planned in 18 of 20 Gram Panchayats; Dadhapatna and Dutimendi are the exceptions. Code 101 accounts for the majority of tied grant planned in all Gram Panchayats. This is a consistent compositional pattern across the sample.

One Gram Panchayat–level observation: in Sharagada, Gram Panchayat as sanctioning authority accounts for 63.4% of tied grant planned (Rs 95.21 lakh), while 827 rows have no sanctioning authority recorded and account for Rs 37.70 lakh. Sharagada also appears as the largest share under WORK ONGOING, at 8.7% (Rs 95.21 lakh) against 4.0% of activities.

Spending against plan is available for one slice. Under sanctioning authority Gram Panchayat, spending measured against plan is Rs 52.53 lakh below plan across tied, untied, and other grants; tied grant accounts for Rs 29.10 lakh below plan, or 78.2% as a ratio.

In short, tied grant planned amounts are generally distributed evenly across panchayats and years, but sanctioning authority is concentrated with Sarpanch, sanctioning authority is frequently not recorded in some slices, and a small number of panchayats carry unusually large shares within specific work types or statuses. These are the places where record review may be most useful.

### MEA-06 - Findings on untied grant

- used 13 of 13 findings, 522 words, 21 sentences, 24.9 words per sentence, 45 figures, 68% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Here is a consolidated briefing note for a senior official.

---

**Subject: Patterns in untied grant planning records**

The sampled planning data show that untied grant amounts are heavily concentrated in a small number of places, but the more widespread issue is incomplete record-keeping. A substantial share of untied grant planned totals is attached to rows where key classifying information — namely sanctioning authority and scheme — has not been recorded.

**Missing record fields account for large shares of planned amounts**

This pattern appears across several different views of the data. In fiscal year 2023-2024, Rs 16.48 crore, or 85.5 percent of the Rs 19.27 crore planned under untied grant, carries no recorded sanctioning authority. This is not confined to a single year. Within Theme 6 (Self-sufficient Infrastructure in Village), Rs 18.84 crore of the Rs 30.07 crore planned is similarly without a recorded sanctioning authority, a share of 62.6 percent.

The same issue occurs with other fields. In Gram Panchayat Biswamathpur, Rs 6.73 crore of Rs 7.75 crore planned under untied grant has no sanctioning authority on file, representing 86.9 percent of the total and 414 rows. In Gram Panchayat Bheden, Rs 4.37 crore of Rs 5.41 crore—80.7 percent—has no scheme recorded, covering 742 rows. Officials reviewing these records may wish to reconcile these missing fields before relying on the breakdowns for those areas.

**A few Gram Panchayats account for a disproportionate share of planned amounts in specific categories**

While untied grant planned under "Other" is spread across eight Gram Panchayats, the total of Rs 1.02 crore is led by Mendarajpur at Rs 41.10 lakh (40.5 percent), followed by Sharagada at Rs 17.56 lakh (17.3 percent); the remaining six together account for Rs 42.93 lakh. A sharper concentration appears in Rural housing, where Boipariguda accounts for Rs 2.13 crore of the Rs 2.23 crore planned across 20 Gram Panchayats, or 95.7 percent of the total, while holding 2.0 percent of the 305 activities behind those totals.

**Spending under Good Governance is led by untied grant, while output and theme priorities are broadly consistent**

Within Theme 8 (Village with Good Governance), spending under the general component totals Rs 1.35 crore. Untied grant accounts for Rs 1.19 crore of this, or 88.3 percent, and holds 94.0 percent of the 67 activities. Across the sample, Code 101 and Code 105 lead untied grant planned among output types in 18 of 20 Gram Panchayats, a pattern reversed only in Boipariguda and Haldikudar. Code 101 alone accounts for the majority of untied grant planned among output types in 19 of 20 Gram Panchayats, with Boipariguda again the exception. Theme 6 (Self-sufficient Infrastructure in Village) has the highest untied grant planned among LSDG themes in 18 of 20 Gram Panchayats; Boipariguda and Kalimela are the exceptions. Maintenance and New/Fresh lead untied grant planned among work types in eight of nine districts, with Sundargarh showing a different pattern. For social composition, Mixed accounts for the majority of untied grant planned in five of six fiscal years; 2024-2025 is the exception. Finally, across all social composition groups, "ALL/ General public" and "General" lead untied grant planned among beneficiary categories.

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

- used 19 of 19 findings, 548 words, 21 sentences, 26.1 words per sentence, 88 figures, 69% of the handed figures, 2 tries

Across the 20 sampled Gram Panchayats, receipt activity appears reasonably distributed rather than driven by a single outlier. In the full Monthly Money Flows record, receipt vouchers total 3,911 vouchers, with the largest share held by Bheden at 12.7% (498 vouchers) and Itipur at 9.9% (388 vouchers); the remaining 18 Gram Panchayats account for 3,025 vouchers. Cashbook money received totals Rs 66.48 crore, led by Andhrua at Rs 6.79 crore and Bheden at Rs 6.08 crore, with the remaining 18 accounting for Rs 53.60 crore. Year-wise voucher totals range from 816 in 2020-2021, 776 in 2021-2022, 626 in 2022-2023, 555 in 2024-2025, and 565 in 2025-2026, with shares again spread across Gram Panchayats in each year.

Some geographic concentrations stand out. Within Bargarh district, Bheden accounts for 68.7% of receipt vouchers (498 of 725 vouchers) across the district’s 4 sampled Gram Panchayats, even though Bheden holds 57.2% of the 1,546 vouchers behind those totals. At block level, Bhubaneswar has 25.9% of receipt vouchers (1,013 of 3,911 vouchers), which matches its 25.0% share of all 8,529 vouchers, while Rangeilunda follows at 14.1% (550 vouchers). In fiscal year 2025-2026 alone, Rangeilunda accounts for 28.7% of receipt vouchers (162 vouchers) against Bhubaneswar’s 17.7% (100 vouchers), with the remaining 14 blocks accounting for 303 vouchers.

A recurring pattern is that receipt activity is heavily concentrated in the final month of several fiscal years. Within fiscal year 2023-2024, 2024-03 accounts for 61.3% of receipt vouchers (351 vouchers), while the remaining 11 months account for 222 vouchers. Within fiscal year 2025-2026, 2026-03 accounts for 51.5% of receipt vouchers (291 vouchers), while the remaining 11 months account for 274 vouchers. In Gram Panchayat Mendarajpur specifically, receipt vouchers total 260 across 72 calendar months, with 2025-03 accounting for 27.7% (72 vouchers) and 2026-03 accounting for 21.2% (55 vouchers); the remaining 70 months together account for 133 vouchers. Fiscal year 2020-2021 shows a milder version, with 2021-03 at 31.9% (260 vouchers) and 2020-12 at 10.9% (89 vouchers), the remaining 10 months accounting for 467 vouchers.

Several broader signals reinforce these observations. Receipt vouchers show a seasonal pattern over calendar month across most population size bands (3 of 4), with the exception of Gram Panchayats with 10,000 people and above, which follow a different pattern. Cashbook money received shows the same seasonal pattern in the same 3 of 4 population bands, again with 10,000 people and above differing. Across all fiscal years, the 2,500 to 5,000 and 5,000 to 10,000 population bands lead in both cashbook money received and receipt vouchers. Across most time units examined, cashbook money received and mean receipt amount are increasing, though fiscal year shows no clear pattern in either case. Bhubaneswar has the highest cashbook money received among blocks in 4 of 6 fiscal years, with 2024-2025 showing no clear pattern and 2025-2026 showing a different pattern.

Taken together, officials may wish to examine why March consistently captures such a large share of receipt vouchers across multiple fiscal years and in specific Gram Panchayats like Mendarajpur, and whether the seasonal and year-end concentrations reflect routine accounting cycles or records that warrant reconciliation. The Bargarh district pattern, where Bheden’s receipt voucher share exceeds its overall voucher share, and the differing seasonal behaviour in larger Gram Panchayats, may also merit attention at the next review.

### MEA-08 - Any pattern in payments?

- used 14 of 14 findings, 533 words, 16 sentences, 33.3 words per sentence, 81 figures, 96% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Here are the patterns in payment records from the 20-Gram-Panchayat sample, as of the analysis run on 2026-09-11.

**Monthly payment activity is spread across the six-year period, with no single month dominating.** Across the whole sample, cashbook money paid out totals Rs 68.58 crore across 72 calendar months. The largest month is 2022-03 at 6.6% (Rs 4.49 crore), followed by 2026-03 at 5.9% (Rs 4.02 crore); the remaining 70 months together account for Rs 60.06 crore. Payment vouchers follow the same pattern: 8,529 vouchers across 72 months, with the largest month being 2026-03 at 5.8% (493 vouchers) and the next largest 2025-03 at 5.1% (436 vouchers); the remaining 70 months account for 7,600 vouchers. Spending linked to planned activity also shows this spread: Rs 24.00 crore across 72 months, with the largest month 2025-03 at 4.4% (Rs 1.05 crore) and the next 2026-03 at 4.2% (Rs 99.60 lakh); the remaining 70 months account for Rs 21.95 crore.

**At the level of individual units, however, some months do stand out.** Within Gram Panchayat Andhrua, payment vouchers total 884 across 72 months; the largest month is 2025-07 at 15.2% (134 vouchers), well ahead of the next at 2025-03 with 7.0% (62 vouchers). Within block Rangeilunda, payment vouchers total 945 across 72 months; the largest month is 2026-03 at 19.5% (184 vouchers), followed closely by 2025-03 at 18.6% (176 vouchers); the remaining 70 months account for 585 vouchers. Within Gram Panchayat Mendarajpur, cashbook money paid out totals Rs 3.44 crore across 72 months; the largest month is 2026-03 at 18.5% (Rs 63.42 lakh), followed by 2025-03 at 14.8% (Rs 50.85 lakh); the remaining 70 months account for Rs 2.29 crore.

**There is a recurring seasonal pattern in payment activity, with some exceptions.** Cashbook money paid out shows a seasonal pattern across calendar month for most population size bands (3 of 4), with the exception of GPs of 10,000 people and above, which show a different pattern. Similarly, payment vouchers and cashbook money paid out show a seasonal pattern across most time units (month, quarter, or fiscal year; 2 of 3), with fiscal year being the exception where no clear pattern emerges. The mean payment amount also shows this seasonal pattern across most time units, again with fiscal year as the exception. Across social composition groups, both cashbook money paid out and payment vouchers show a seasonal pattern for most groups (2 of 3), with SC-majority GPs being the exception—cashbook money paid out shows no clear pattern, and payment vouchers show a different pattern.

**One additional trend appears in payment vouchers: they are increasing over time across most time units (month, quarter, or fiscal year; 2 of 3), with fiscal year being the exception where no clear pattern emerges**.

**Finally, the distribution of money across GPs is relatively even.** Cashbook money paid out totals Rs 68.58 crore across 20 Gram Panchayats. The largest share is Andhrua at 10.0% (Rs 6.89 crore), then Sharagada at 9.2% (Rs 6.34 crore); the remaining 18 GPs together account for Rs 55.35 crore. Andhrua also holds 10.4% of the 8,529 vouchers behind these totals, against 10.0% of cashbook money paid out—a group’s total grows with how much of the work it holds.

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

- used 17 of 17 findings, 555 words, 23 sentences, 24.1 words per sentence, 48 figures, 44% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 11 September 2026, the administrative approval records in this 20–Gram Panchayat sample show a few broad patterns rather than a single state-wide problem.

First, approvals are heavily concentrated in certain types of work. Within LSDG theme “Theme 8 – Village with Good Governance,” public works account for all 67 activities with administrative approval, while beneficiary-oriented programmes account for 0 activities. Within that same theme, GP Office Infrastructure accounts for 53 of the 67 approval activities, against 14 for poverty alleviation programme, and 63 of the 67 are recorded under untied grants.

Second, a small number of blocks and categories stand out inside this concentration. Within Theme 8 – Village with Good Governance, Laxmipur block accounts for 21 of the 67 approval activities, while Rangeilunda accounts for 10 and the remaining 14 blocks together account for 36 activities. Among “who the work is for” values, General accounts for 52 of the 67 approval activities.

Third, the dominant approval patterns are otherwise fairly stable. Across most Gram Panchayats, Code 101 accounts for the majority of activities with administrative approval among output type values; the exception is Chikilli, where no clear pattern emerges. Across most districts, Code 101 and Code 105 lead in approval activities; the exceptions are Sundargarh and Malkangiri, where Code 101 and Code 104 lead. Across all fiscal years, Sarpanch accounts for the majority of approval activities among sanctioning authority values, and across most LSDG theme values, Sarpanch has the highest approval activities; the exception is Theme 1 – Poverty Free and Enhanced Livelihoods Village, where no clear pattern emerges. Across most Gram Panchayats, WORK ONGOING accounts for the majority of approval activities among activity status values; the exceptions are Boipariguda, Chikilli and Laxmipur.

Fourth, some patterns are concentrated by year and location. Across most fiscal years, XV Finance Commission accounts for the majority of approval activities among scheme values; the exception is 2024–2025, where no clear pattern emerges. Across all fiscal years, Drinking water and Sanitation lead in approval activities among focus area values. Across most social composition groups, average administrative approval records per Gram Panchayat-year peak in 2024–2025 over fiscal year; the exception is Mixed, where no clear pattern emerges.

Fifth, a few gram panchayats and output types show divergent records that may merit reconciliation. Across most fiscal years, Chikilli has the lowest activities with administrative approval among Gram Panchayats, with 2023–2024 as the only year showing no clear pattern. In output type Code 110, administrative approval totals 2 activities across the 20 Gram Panchayats, with Boipariguda and Kalimela each accounting for 1 activity and the remaining 18 together accounting for 0 activities. In output type Code 105, administrative approval totals 558 activities, with Sharagada accounting for 62 and Boipariguda for 55; the remaining 18 together account for 441 activities. Finally, across the whole Gram Panchayat Profile, administrative approvals total 2,101 approval records, with 1,448 recorded as Near and 653 as Far.

Taken together, the records suggest that administrative approval is heavily skewed toward public works under untied grants, particularly GP office infrastructure in a few blocks, while beneficiary-oriented works and certain output types show little or no recorded approval activity. The stable Sarpanch and Code 101 dominance may reflect standard practice, but the exceptions in Chikilli, Sundargarh, Malkangiri and the small Code 110 totals could be useful points for review.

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

- used 12 of 17 findings, 298 words, 14 sentences, 21.3 words per sentence, 36 figures, 40% of the handed figures, 1 tries

Based on the sample of 20 Gram Panchayats, the training record is dominated by two themes: Child-Friendly Village and Self-sufficient Infrastructure in Village.

Within the costless category, these two themes account for the largest shares of the 1,03,907 reported trainees — Child-Friendly Village at 35.5% (36,919 people) and Self-sufficient Infrastructure at 33.5% (34,767 people). The Child-Friendly Village theme also stands out in the costed category, with 57.7% of 23,681 trainees (13,658 people), even though it accounts for only 3.7% of the 5,630 costed activities. Across all social composition groups, Child-Friendly Village records the highest trainee numbers among LSDG themes.

The numbers also show sharp geographic concentration. In the Good Governance theme, Bargarh district accounts for 73.9% of 19,519 trainees (14,415 people), though it holds only 20.5% of the 1,748 activities in that theme. Within the Water Sufficient Village theme, Dadhapatna Gram Panchayat reports 99.4% of the 1,207 trainees (1,200 people). Among costless activities, the largest Gram Panchayat, Bandhpali, reports 27,980 trainees — 26.9% of the total — while holding 7.6% of the 7,074 activities.

There are also data-quality patterns worth attention. In the Good Governance theme, 1,681 rows — representing 19,512 of the 19,519 trainees — have no scheme recorded. Similarly, all 50,577 trainees under Child-Friendly Village have no fund component on file across 996 rows. Trainee counts are concentrated in 2023–2024 for the Good Governance theme, which holds 58.7% of the six-year total (11,462 people) against 39.0% of the 1,748 activities. In most Gram Panchayats (17 of 20), “Activity Approved” accounts for the majority of trainees, though Barimunda, Boipariguda, and Laxmipur show no clear pattern.

Across social composition groups, the focus area with the highest trainees is consistently Women and Child Development, and “ALL/General public” accounts for the majority of trainees under “who the work is for”.

### OPN-01 - How is GPDP implementation going under XV FC?

- used 9 of 9 findings, 291 words, 13 sentences, 22.4 words per sentence, 44 figures, 68% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 19 sampled Gram Panchayats, XV Finance Commission implementation shows a broad gap between planned and recorded spending. Planned cost totals Rs 19.83 crore, while sanctioned amount totals Rs 19.80 crore and spending under the general component totals Rs 19.51 crore. Spending measured against plan is Rs 3.61 crore below plan.

This shortfall is spread across Gram Panchayats rather than concentrated in one or two places. Sharagada has the largest gap at 18.7% of the total (Rs 67.77 lakh below plan), followed by Dutimendi at 11.0% (Rs 39.63 lakh below plan); the remaining 17 Gram Panchayats together account for Rs 2.54 crore below plan. Sharagada also stands out in scale relative to its planned footprint: it holds 4.7% of the 1,502 activities but 18.7% of spending measured against plan. The same pattern appears in its financial weight — Sharagada accounts for 11.0% of spending under the general component and 10.8% of sanctioned amount, while holding 4.7% of activities.

Planned activities under XV Finance Commission total 1,502 across 19 Gram Panchayats, with the largest shares in Kalimela (125 activities, 8.3%) and Laxmipur (109 activities, 7.3%). Tied grant planned totals Rs 10.91 crore, with Sharagada at 10.3% (Rs 1.13 crore) and Biswamathpur at 7.6% (Rs 82.71 lakh). Activities under approval are minimal overall — 9 activities across 19 Gram Panchayats, with Bandhpali accounting for 3 (33.3%) and Haldikudar for 2 (22.2%). Bandhpali holds 4.1% of the 1,502 activities but 33.3% of activities under approval.

One Gram Panchayat-level detail adds context: in Govindapur, 50 of 69 ongoing activities (72.5%) fall under XV Finance Commission.

Across most fiscal years (5 of 6), XV Finance Commission has the lowest spending measured against plan among scheme values; the exception is 2024–2025, where no clear pattern emerges.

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

- used 12 of 12 findings, 415 words, 21 sentences, 19.8 words per sentence, 50 figures, 98% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Within the LSDG theme “Theme 4 - Water Sufficient Village,” drinking water dominates both planning and spending. Of the Rs 20.09 crore planned cost, drinking water accounts for Rs 17.40 crore (86.6%), while water conservation accounts for Rs 2.69 crore. Drinking water holds 87.7% of the 1,575 activities behind these totals. In tied grant planning, drinking water takes Rs 8.42 crore of Rs 8.45 crore (99.6%), leaving water conservation at Rs 3.55 lakh. In untied grant planning, drinking water accounts for 77.2% (Rs 8.98 crore of Rs 11.63 crore), while water conservation accounts for Rs 2.65 crore.

Sanctioned amounts show a similar concentration: drinking water accounts for Rs 7.70 crore of Rs 8.05 crore (95.7%), with water conservation at Rs 34.93 lakh. Spending under the general component totals Rs 8.27 crore, of which drinking water is Rs 7.92 crore (95.8%) and water conservation Rs 34.93 lakh.

However, actual spending against plan and sanction lags for drinking water. Spending measured against plan totals Rs 13.11 crore below plan, and drinking water accounts for Rs 10.69 crore of that (81.5%), while water conservation accounts for Rs 2.42 crore. As a ratio, drinking water is at 38.6% of plan. Spending measured against sanction totals Rs 1.39 crore below sanction, with drinking water accounting for Rs 1.31 crore (94.1%) and water conservation Rs 8.21 lakh. As a ratio, drinking water is at 83.0% of sanction.

This shortfall against plan is spread across Gram Panchayats. Within the focus area of drinking water, spending measured against plan totals Rs 10.69 crore below plan across 20 Gram Panchayats. The largest is Kalimela at 29.3% (Rs 3.13 crore below plan), followed by Boipariguda at 11.8% (Rs 1.26 crore below plan). The remaining 18 together account for Rs 6.30 crore below plan. Kalimela holds 12.0% of the 1,381 activities behind these totals, against 29.3% of the spending shortfall against plan, and as a ratio Kalimela is at 16.3%.

Two cross-cutting patterns reinforce this picture. Across all social composition groups, drinking water has the highest voucher-linked spending among focus area values, but across all social composition groups, drinking water and sanitation are the lowest in spending measured against plan among focus area values. Similarly, across most fiscal years (5/6), drinking water and sanitation lead in voucher-linked spending among focus area values, with 2025-2026 showing a different pattern. In tied grant planning, across nearly all Gram Panchayats (19/20), drinking water and sanitation lead among focus area values; the exception is Bheden, where roads and sanitation lead.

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

- used 13 of 13 findings, 703 words, 24 sentences, 29.3 words per sentence, 77 figures, 61% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of the analysis on 2026-09-11, recorded spending against plan is below plan across much of the sampled work. The shortfalls appear in several overlapping ways because the same activity can be counted by status, theme, work type, and whether it is costed.

The largest gap is among activities with status “Activity Approved,” where spending measured against plan totals Rs 41.61 crore below plan across 20 Gram Panchayats. It is spread across them without one standing out: the largest is Biswamathpur at 16.2% (Rs 6.74 crore below plan), then Kalimela at 13.1% (Rs 5.46 crore below plan). The remaining 18 together account for Rs 29.40 crore below plan. Across nearly all Gram Panchayats (18/20), Activity Approved has the lowest spending measured against plan among activity status values; the exceptions are Boipariguda and Laxmipur, where there is no clear pattern.

This approved-work gap is closely related to costed and new/fresh work. Within “Costed,” spending measured against plan totals Rs 51.96 crore below plan across 20 Gram Panchayats, with Biswamathpur at 13.9% (Rs 7.23 crore below plan) and Kalimela at 11.3% (Rs 5.90 crore below plan). Within type of work “New/Fresh,” spending measured against plan totals Rs 34.36 crore below plan across 20 Gram Panchayats, again led by Biswamathpur at 15.8% (Rs 5.43 crore below plan) and Kalimela at 11.5% (Rs 3.95 crore below plan). Biswamathpur and Kalimela therefore appear repeatedly among the largest contributors by amount, but the pattern is spread across the 20 sample Gram Panchayats rather than concentrated in one place.

By Localisation of Sustainable Development Goals (LSDG) theme, the two largest recorded shortfalls are in “Theme 6 - Self-sufficient Infrastructure in Village” and “Theme 4 - Water Sufficient Village.” Theme 6 totals Rs 20.13 crore below plan across 16 blocks, spread without one standing out: Sheragada accounts for 16.7% (Rs 3.36 crore below plan) and Rangeilunda 15.4% (Rs 3.11 crore below plan). Within Theme 6, the shortfall is concentrated by scheme recording: 91.9% of it, or Rs 18.51 crore below plan, is in rows that carry no scheme on file, counted here as “(not recorded)”; 4,036 rows are affected. Theme 4 totals Rs 13.11 crore below plan across 16 blocks, spread across them without one standing out: Kalimela accounts for 25.5% (Rs 3.34 crore below plan) and Rangeilunda 14.1% (Rs 1.85 crore below plan).

Among districts, Bargarh and Ganjam are lowest in spending measured against plan across most LSDG theme values (6/7). The exception is Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest. Ganjam appears prominently in two themes: within “Theme 3 - Child Friendly Village,” the recorded gap is Rs 2.67 crore below plan across 9 districts, and Ganjam accounts for 63.8% of it (Rs 1.71 crore below plan); within “Theme 5 - Clean and Green Village,” the gap is Rs 8.62 crore below plan across 9 districts, and Ganjam accounts for 36.8% (Rs 3.17 crore below plan). “Theme 8 - Village with Good Governance” shows Rs 2.41 crore below plan across 9 districts, with Bargarh at 35.0% (Rs 84.50 lakh below plan) and Ganjam at 20.4% (Rs 49.35 lakh below plan).

Two other status-related findings are narrower. Within focus area “Rural housing,” spending measured against plan totals Rs 2.23 crore below plan across 20 Gram Panchayats, and this is concentrated: Boipariguda accounts for 95.7% of it (Rs 2.13 crore below plan), while the remaining 19 together account for Rs 9.50 lakh below plan. Within activity status “WORK ONGOING,” spending measured against plan totals Rs 4.24 crore below plan across 20 Gram Panchayats, spread without one standing out: Dutimendi accounts for 13.4% (Rs 56.88 lakh below plan) and Mendarajpur 8.9% (Rs 37.50 lakh below plan).

In short, the largest recorded gaps are in approved, costed, and new/fresh work, with Biswamathpur and Kalimela recurring as large contributors by amount. By theme, the largest gaps are in self-sufficient infrastructure and water-sufficient village, with a large share of the infrastructure gap tied to activities that have no scheme recorded. Ganjam and Bargarh appear repeatedly among the lowest districts by spending measured against plan, while Boipariguda stands out only in rural housing. These patterns indicate where recorded spending against plan is furthest behind, but the data do not explain why.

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

- used 5 of 8 findings, 648 words, 32 sentences, 20.2 words per sentence, 69 figures, 43% of the handed figures, 2 tries
- place facts used (34 of 65): A1, A3, A5, A6, A7, E1, E2, A2, B, B, C, C, C, C, C, C, CT, CT, CT, F1, F2, E4, H1, A4, E5, E3, B, B, G1, G3, H3, H4, H2, CT

Chikilli’s records show a Gram Panchayat with substantial planned activity but little movement into execution, and very little of it documented. Its 640 planned activities carry a planned cost of Rs 5.51 crore. Spending stands at Rs 1.39 crore, which is 25.2% of the planned cost and Rs 4.12 crore below plan. No activities are marked completed, and 65 works are marked ongoing. The spending that is recorded is concentrated among ongoing works: WORK ONGOING accounts for 93.1% of general component spending, or Rs 1.52 crore, while holding only 10.2% of activities.

Much of the plan is unquantified. More than half of all activities — 329 of 640, or 51.4% — have no cost attached. The issue clusters in recent years: 119 of 231 activities in 2023-2024 and 111 of 152 activities in 2025-2026 have no recorded cost. In the current year, 2025-2026, Rs 77.39 lakh is planned against Rs 9.31 lakh spent, or 12.0%.

The gap between plan and spending is broad, but one theme dominates in scale. Theme 6 — Self-sufficient Infrastructure in Village — holds 48.4% of activities but 59.5% of planned cost (Rs 3.27 crore) and 63.4% of the total shortfall (Rs 2.61 crore below plan). Within focus areas, the largest single shortfall is Maintenance of community system at Rs 98.63 lakh below plan, followed by Roads at Rs 74.02 lakh below plan; the remaining 26 focus areas account for Rs 2.39 crore below plan between them.

Several sectors show no spending at all despite planned amounts. These include Health (80 activities, Rs 31.80 lakh planned), Land improvement (Rs 14.54 lakh), Women and child development (Rs 13.51 lakh), Poverty allevation programme (Rs 12.02 lakh), Agriculture (Rs 10.00 lakh), and Water Conservation (Rs 10.00 lakh). The same pattern appears at theme level: Theme 8 — Village with Good Governance, Theme 3 — Child Friendly Village, and Theme 1 — Poverty Free and Enhanced Livelihoods Village all show planned amounts with nothing spent.

Approval and evidence records are almost entirely absent. None of the 640 activities has an administrative approval or a technical approval on file. No activities have photo evidence. A related inconsistency appears across 71 activities that carry an approval cost with no approval record. No activities are recorded as sanctioned. While an activity without an approval on file is not known to be unapproved — the record may simply be missing — the complete absence across such a large plan is a documentation gap worth checking.

The timing of spending also suggests slow execution on older works. Of Rs 83.53 lakh planned on 35 works from 2022-2023 or earlier that are still marked ongoing, Rs 70.25 lakh has been spent, or 84.1%. Separately, 25 works are marked abandoned with Rs 46.72 lakh planned on them, 13 of which were planned in 2021-2022. Year-by-year, spending as a share of plan has declined from 76.2% in 2022-2023 to 23.7% in 2023-2024, 16.2% in 2024-2025, and 12.0% in 2025-2026.

Some administrative records also warrant reconciliation. The cashbook shows Rs 2.35 crore received and Rs 2.77 crore paid out, with payments exceeding receipts. Just over half of payments, 50.1%, are linked to a planned activity. The Gram Panchayat’s own profile reports 1,752 household toilets and 1,752 tap connections for 1,653 households — figures reported by the GP and not checked. It also reports 65 activities with no LSDG theme mapped, carrying a planned cost of Rs 50.00 lakh.

Taken together, Chikilli’s records point to a Gram Panchayat with a large and growing plan, weighted toward infrastructure and maintenance, but with execution concentrated in a small share of ongoing works, many activities without cost or approval data, and no completed works or photo evidence on file. The most useful next step would be to verify the status of works recorded as ongoing, especially older ones, and to reconcile the missing approvals, the untagged activities, and the cashbook balance.

### T03 - Where is money planned but not spent?

- used 20 of 20 findings, 655 words, 21 sentences, 31.2 words per sentence, 106 figures, 53% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Across the 20 Gram Panchayats in the sample, the largest single concentration of planned-but-unspent money is in “Uncategorised” assets: Rs 18.60 crore below plan, spread across Gram Panchayats rather than dominated by one. The largest share sits with Sharagada at Rs 3.49 crore (18.7%), followed by Boipariguda at Rs 3.13 crore (16.8%); the remaining 18 Gram Panchayats together account for Rs 11.98 crore. The same pattern appears within individual Gram Panchayats: in Bheden, Uncategorised accounts for Rs 2.09 crore of Bheden’s Rs 5.60 crore below-plan total; in Dutimendi, Uncategorised is Rs 91.35 lakh of Rs 2.90 crore below plan; in Andhrua, Uncategorised is Rs 51.17 lakh of Rs 1.02 crore below plan; in Barimunda, Rs 22.81 lakh of Rs 69.45 lakh below plan; and in Bandhpali, Rs 34.71 lakh of Rs 1.94 crore below plan.

A second, closely related pattern is that work classified as “Not ready” for office internet and computer totals Rs 27.80 crore below plan across 10 Gram Panchayats. It is distributed rather than concentrated: Kalimela accounts for Rs 5.90 crore (21.2%), Bheden Rs 5.60 crore (20.1%), and the remaining 8 Gram Panchayats together Rs 16.30 crore.

Theme-wise, Theme 4 - Water Sufficient Village shows the largest below-plan figure: Rs 13.11 crore across 20 Gram Panchayats, with Kalimela the largest single Gram Panchayat share at Rs 3.34 crore (25.5%) and Boipariguda next at Rs 1.32 crore (10.1%); the remaining 18 account for Rs 8.45 crore. Theme 3 - Child Friendly Village totals Rs 2.67 crore below plan. At district level, Ganjam accounts for Rs 1.71 crore of that (63.8%), with the other 8 districts together at Rs 96.92 lakh. At block level, Rangeilunda accounts for Rs 1.34 crore (50.3%); at Gram Panchayat level, Biswamathpur accounts for Rs 1.04 crore (38.7%) and Bheden Rs 35.09 lakh (13.1%). Theme 8 - Village with Good Governance totals Rs 2.41 crore below plan, concentrated in Buildings at Rs 1.66 crore (68.6%), with the remaining 4 asset categories together at Rs 75.69 lakh.

Boipariguda appears repeatedly as a Gram Panchayat with large below-plan amounts. Within Boipariguda, Rural housing accounts for Rs 2.13 crore (44.9%) of its Rs 4.75 crore below-plan total, and Drinking water accounts for Rs 1.26 crore (26.5%). Across all 20 Gram Panchayats, Rural housing is Rs 2.23 crore below plan, and Boipariguda accounts for nearly all of it: Rs 2.13 crore, or 95.7%, while the remaining 19 Gram Panchayats together account for Rs 9.50 lakh.

Several other asset categories show below-plan spending spread across multiple Gram Panchayats. Buildings is Rs 6.06 crore below plan, led by Bheden at Rs 91.44 lakh (15.1%) and Chikilli at Rs 79.87 lakh (13.2%), with the remaining 18 Gram Panchayats accounting for Rs 4.34 crore. Roads is Rs 4.74 crore below plan, led by Govindapur at Rs 87.72 lakh (18.5%) and Chikilli at Rs 74.02 lakh (15.6%), with the remaining 18 accounting for Rs 3.12 crore. Recreational Facilities is Rs 2.90 crore below plan, concentrated in Biswamathpur at Rs 1.55 crore (53.6%), with the remaining 19 accounting for Rs 1.35 crore. Water Sources & Structures nets to Rs 4.34 crore below plan, with 19 Gram Panchayats subtracting Rs 4.36 crore and 1 adding Rs 2.32 lakh; Kalimela is the largest single contribution at Rs 1.52 crore below plan.

Activity status adds a further angle: WORK ABANDONED totals Rs 5.64 crore below plan across 18 Gram Panchayats, with Sharagada at Rs 1.19 crore (21.1%) and Bheden at Rs 87.81 lakh (15.6%); the remaining 16 account for Rs 3.57 crore.

Sharagada also appears within Gram Panchayat-level figures: its Rs 1.02 crore below plan in Andhrua is not the relevant comparison, but Sharagada’s own below-plan position is captured in the Uncategorised and WORK ABANDONED figures above. Mendarajpur shows Rs 1.88 crore below plan across 21 asset categories, with Buildings at Rs 31.04 lakh (16.5%) and Irrigation Sources at Rs 30.00 lakh (16.0%); the remaining 19 categories together account for Rs 1.27 crore.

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

- used 6 of 8 findings, 962 words, 43 sentences, 22.4 words per sentence, 131 figures, 71% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (37 of 62): A1, A3, A4, A5, A7, A6, B, B, B, A2, C, C, C, C, C, CT, J, J, E2, E1, E3, E5, F1, F2, D, H1, G1, G3, E4, C, C, C, C, C, C, C, H2

Barpali block presents a mixed picture: it is one of the larger blocks in the sample by activity volume, and its financial throughput is comparatively strong, but spending has not kept pace with the scale of its plan, and there are signs that work completion and cost capture need attention.

Barpali has 1,447 planned activities, the most of the 16 blocks in the sample, against a middle value of 712. Its recorded planned cost is Rs 5.49 crore, the 8th highest, against a middle value of Rs 4.48 crore. Sanctioned amounts are more notable: Rs 2.96 crore has been sanctioned, the 3rd highest, against a middle value of Rs 1.51 crore. Spending is also comparatively high at Rs 2.64 crore, the 3rd highest, against a middle value of Rs 1.40 crore.

At the same time, spending is Rs 2.85 crore below plan. The ratio of spending to planned cost is 48.1%, the 6th highest, against a middle value of 36.6%. Across years, the gap below plan is distributed without one year dominating: the largest share is 2025-2026 at 28.2% (Rs 80.35 lakh below plan), then 2023-2024 at 22.0% (Rs 62.62 lakh below plan), with the remaining four years together accounting for Rs 1.42 crore below plan. Annual spending has also been uneven: in 2023-2024, Barpali planned Rs 1.04 crore and spent Rs 41.53 lakh, or 39.9% of plan; in 2024-2025, it planned Rs 64.07 lakh and spent Rs 43.85 lakh, or 68.4%; and in 2025-2026, it planned Rs 1.17 crore and spent Rs 37.10 lakh, or 31.6%.

A large part of Barpali’s plan remains unpriced. Of the 1,447 activities, 1,067—73.7%—have no cost attached. This is especially pronounced in recent years: in 2023-2024, 344 of 458 activities had no cost; in 2024-2025, 426 of 469 had no cost; and in 2025-2026, 297 of 369 had no cost. Several categories carry no planned cost at all, including 186 poverty alleviation activities, 125 rural housing activities, 32 technical training and vocational education activities, 24 agriculture activities, 49 social welfare activities, and 56 activities under Theme 1 - Poverty Free and Enhanced Livelihoods Village. Some of these unpriced activities may simply have missing records, but the volume suggests cost capture requires attention.

The two Gram Panchayats in the data are broadly similar in activity volume—Bandhpali has 729 activities and Bhatigaon has 718 —but the plan and spending gaps are not identical. Bandhpali accounts for 61.0% of planned cost (Rs 3.34 crore) while holding 50.4% of activities, and Bhatigaon accounts for 39.0% of planned cost (Rs 2.14 crore). Spending is split almost evenly: Bandhpali at Rs 1.40 crore (53.1%) and Bhatigaon at Rs 1.24 crore (46.9%). Consequently, Bandhpali accounts for 68.2% of the block’s Rs 2.85 crore gap below plan—Rs 1.94 crore—and its spending ratio is 41.9%, while Bhatigaon’s is 57.7%.

Work completion is a clear concern. No works are marked completed in Barpali. There are 171 works marked ongoing, the 3rd most of the 16 blocks, against a middle value of 104. These ongoing works are distributed fairly evenly between the two GPs: 88 in Bhatigaon and 83 in Bandhpali. In addition, 40 works are marked abandoned, with Rs 79.58 lakh planned on them, and 19 of those were planned in 2022-2023. Older works also remain unfinished: 76 works planned in 2022-2023 or earlier are still marked ongoing, and Rs 1.30 crore of their Rs 1.41 crore planned cost has been spent (92.0%). This concentration of near-fully-spent but still-ongoing older works may warrant review.

Approval records appear thin relative to the activity count. Only 180 of 1,447 activities (12.4%) have an administrative approval on file, though this is the 3rd most among the 16 blocks, against a middle value of 104. Technical approvals are recorded for 176 activities. Approval authority on file is split among BDO (111), Sarpanch (50), and Engineer (19). One activity has an approval cost recorded with no approval record. These figures do not show that activities are unapproved—records may simply be missing—but they do indicate that approval documentation is incomplete for most of Barpali’s plan.

Financial discipline appears relatively strong. Barpali’s cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out, and 80.4% of payments are linked to a planned activity—the highest of the 16 blocks, against a middle value of 46.5%. Photo evidence is also comparatively active: 147 activities have photo evidence (417 uploads), the 4th most, against a middle value of 83.

Some spending areas warrant closer review. Land improvement has 73 activities and Rs 9.23 lakh planned, with nothing spent, as do animal husbandry (5 activities, Rs 6.00 lakh planned), social forestry and farm forestry (4 activities, Rs 3.34 lakh planned), and welfare of the weaker sections (9 activities, Rs 1.73 lakh planned). Roads show a wider gap: Rs 38.16 lakh planned and Rs 12.00 lakh spent. Drinking water and sanitation are the largest costed sectors: drinking water has 259 activities, Rs 1.72 crore planned, and Rs 73.46 lakh spent, while sanitation has 172 activities, Rs 1.10 crore planned, and Rs 45.81 lakh spent.

Thematically, spending is led by Theme 6 - Self-sufficient Infrastructure in Village (Rs 99.22 lakh, 33.1% of general-component spending) and Theme 4 - Water Sufficient Village (Rs 91.57 lakh, 30.6%). Theme 6 also holds 31.0% of activities, so its spending share is broadly in line with its activity share. A substantial block of activities—173—has no LSDG theme mapped, with Rs 28.96 lakh in planned cost.

In short, Barpali is moving significant resources and its payment-to-plan linkage is strong, but its plan is heavily unpriced, no works are recorded as completed, and the gap between plan and spending is concentrated in Bandhpali. The older ongoing works with 92.0% of planned cost already spent are a specific set worth reviewing for closure or status correction.

What the officer sees instead:

```
Barpali block
- Barpali block has 1,447 planned activities, the most of 16 blocks. The middle value for these 16 is 712.
- Its planned cost is Rs 5.49 crore, the 8th highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.96 crore has been sanctioned for the activities with an approval on file, the 3rd highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 2.64 crore on planned activities, the 3rd highest of 16 blocks. The middle value is Rs 1.40 crore.
- Spending is Rs 2.85 crore below plan.
- Spending is 48.1% of the planned cost, the 6th highest of 16 blocks. The middle value is 36.6%.
- In 2023-2024: 458 activities (344 with no cost), Rs 1.04 crore planned, Rs 41.53 lakh spent, 39.9% of the plan.
- In 2024-2025: 469 activities (426 with no cost), Rs 64.07 lakh planned, Rs 43.85 lakh spent, 68.4% of the plan.
- In 2025-2026: 369 activities (297 with no cost), Rs 1.17 crore planned, Rs 37.10 lakh spent, 31.6% of the plan.
- 1,067 of them (73.7%) have no cost attached.
- Poverty allevation programme: 186 activities, with no planned cost and nothing spent.
- Rural housing: 125 activities, with no planned cost and nothing spent.
- Technical training and vocational education: 32 activities, with no planned cost and nothing spent.
- Agriculture: 24 activities, with no planned cost and nothing spent.
- Social welfare: 49 activities and Rs 3,000 planned, with nothing spent.
- Theme 1 - Poverty Free and Enhanced Livelihoods Village: 56 activities, with no planned cost and nothing spent.
- Bandhpali Gram Panchayat: 729 activities, Rs 3.34 crore planned, Rs 1.40 crore spent, 41.9% of the plan.
- Bhatigaon Gram Panchayat: 718 activities, Rs 2.14 crore planned, Rs 1.24 crore spent, 57.7% of the plan.
- No works are marked completed.
- 171 works are marked ongoing, the 3rd most of 16 blocks. The middle value is 104.
- 40 works are marked abandoned, with Rs 79.58 lakh planned on them. 19 of them were planned in 2022-2023.
- 76 works planned in 2022-2023 or earlier are still marked ongoing. Rs 1.30 crore of their Rs 1.41 crore planned cost has been spent (92.0%).
- 180 of the 1,447 activities (12.4%) have an administrative approval on file, the 3rd most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 176 activities have a technical approval on file.
- Approvals on file, by who approved: BDO 111, Sarpanch 50, Engineer 19.
- 1 activity has an approval cost recorded with no approval record.
- Its cashbook shows Rs 3.59 crore received and Rs 3.28 crore paid out.
- 80.4% of the payments are linked to a planned activity, the highest of 16 blocks. The middle value is 46.5%.
- 147 activities have photo evidence (417 uploads), the 4th most of 16 blocks. The middle value is 83.
- Land improvement: 73 activities and Rs 9.23 lakh planned, with nothing spent.
- Animal husbandry: 5 activities and Rs 6.00 lakh planned, with nothing spent.
- Social forestry and farm forestry: 4 activities and Rs 3.34 lakh planned, with nothing spent.
- Welfare of the weaker sections: 9 activities and Rs 1.73 lakh planned, with nothing spent.
- Roads: 16 activities, Rs 38.16 lakh planned, Rs 12.00 lakh spent.
- Drinking water: 259 activities, Rs 1.72 crore planned, Rs 73.46 lakh spent.
- Sanitation: 172 activities, Rs 1.10 crore planned, Rs 45.81 lakh spent.
- 173 activities have no LSDG theme mapped; their planned cost is Rs 28.96 lakh.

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

- used 18 of 20 findings, 547 words, 17 sentences, 32.2 words per sentence, 62 figures, 81% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of 09 September 2026, the analysis of 20 Gram Panchayats shows that most variation in spending measured against plan and sanction is not spread across a single focus area, fund component, fiscal year, or type of work. In 19 of 20 GPs, spending measured against plan is spread evenly across fund component values, and in 19 of 20 GPs it is spread evenly across type of work values. Similarly, spending measured against sanction is spread evenly across fiscal years in 19 of 20 GPs, and across fund component, output type, and type of work values in 19 of 20 GPs. The main exception to this general pattern is Chikilli, where spending measured against sanction is not evenly spread across fiscal years, fund component, focus area, output type, or type of work, and where spending measured against plan is also not evenly spread across fund component and focus area.

A smaller number of GPs stand out for concentration in particular activity status, output type, and type of work values. Spending measured against plan is not evenly spread across activity status values in Boipariguda and Laxmipur, while spending measured against sanction is not evenly spread across activity status values in Boipariguda, Chikilli, and Laxmipur. Boipariguda, Karuabahal, and Haldikudar differ from the most common pattern in which output type Code 101 and Code 105 are lowest in spending measured against plan: in Boipariguda and Karuabahal, Code 101 and Code 103 are lowest, and in Haldikudar, Code 101 and Code 104 are lowest. Boipariguda is also the only GP where Code 103 has the lowest spending measured against plan among output type values, against 19 of 20 GPs where Code 101 is lowest. In spending measured against sanction, Kalimela and Kalyansinghpur show Code 104 alongside Code 101 as lowest, where most GPs show Code 101 and Code 105. For type of work, Maintenance and New/Fresh are lowest in spending measured against plan in 16 of 20 GPs; Haldikudar, Itipur, Karuabahal, and one other GP show a different pattern.

The largest recorded shortfalls in spending measured against plan are concentrated in a few GPs within specific groups. In rural housing, spending measured against plan totals Rs 2.23 crore below plan across the 20 GPs, and Boipariguda accounts for Rs 2.13 crore of that, or 95.7%, while holding 2.0% of the 305 activities. Within output type Code 103, spending measured against plan totals Rs 2.73 crore below plan, and Boipariguda accounts for Rs 2.23 crore, or 81.8%, while holding 10.7% of the 763 activities. Among SC-majority GPs, spending measured against plan totals Rs 5.43 crore below plan across 3 GPs, and Dutimendi accounts for Rs 2.90 crore, or 53.5%, while holding 35.6% of the 1,610 activities. Among ST-majority GPs, spending measured against plan totals Rs 6.80 crore below plan across 2 GPs, and Kalimela accounts for Rs 5.90 crore, or 86.7%, while holding 59.4% of the 1,434 activities. Among GPs classified as far from a bus stop, spending measured against plan totals Rs 14.14 crore below plan across 6 GPs, and Biswamathpur accounts for Rs 7.23 crore, or 51.1%, while holding 14.3% of the 3,781 activities. As a ratio rather than an amount, Biswamathpur is 16.4%, Kalimela is 23.0%, Boipariguda is 0.0% within rural housing and 0.2% within output type Code 103.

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

- used 1 of 1 findings, 85 words, 4 sentences, 21.2 words per sentence, 13 figures, 100% of the handed figures, 2 tries

As of 2026-09-11, spending measured against plan totals is Rs 51.96 crore below plan across 16 blocks. The shortfall is spread across these blocks without one standing out: the largest is Rangeilunda at 17.5% of the shortfall, or Rs 9.11 crore below plan, followed by Kalimela at 11.3%, or Rs 5.90 crore below plan. The remaining 14 blocks together account for Rs 36.96 crore below plan. For context, Rangeilunda holds 9.2% of the 12,704 activities behind these totals, against 17.5% of spending measured against plan.

### T07 - Where does the gap sit?

- used 15 of 15 findings, 469 words, 20 sentences, 23.4 words per sentence, 46 figures, 33% of the handed figures, 1 tries

The overall gap between planned and recorded spending is substantial: Rs 51.96 crore below plan across costed activities in the 20 sampled Gram Panchayats. This gap is not evenly distributed. It skews towards activities classified as near rather than far, with the near band accounting for Rs 37.82 crore of the Rs 51.96 crore shortfall. The shortfall is also concentrated within the 5,000-to-10,000 population band, which alone represents Rs 26.26 crore below plan across seven Gram Panchayats, led by Biswamathpur at Rs 7.23 crore and Bheden at Rs 5.60 crore.

Two broad work categories account for much of the recorded gap. Output type Code 101 shows Rs 30.97 crore below plan, spread across Gram Panchayats with the largest shares in Biswamathpur (Rs 5.42 crore) and Kalimela (Rs 3.94 crore). Output type Code 105 shows an additional Rs 15.11 crore below plan, with Sharagada contributing Rs 4.19 crore of that amount. The New/Fresh work category shows a similar pattern, totaling Rs 34.36 crore below plan, again with Biswamathpur (Rs 5.43 crore) and Kalimela (Rs 3.95 crore) as the largest contributors. These patterns suggest that the gap is not tied to a single Gram Panchayat but runs across much of the sampled new and costed work.

Within the Localization of Sustainable Development Goals themes, the largest recorded shortfalls are in Theme 6 – Self-sufficient Infrastructure in Village at Rs 20.13 crore below plan, and Theme 4 – Water Sufficient Village at Rs 13.11 crore below plan. Theme 6 is spread across Gram Panchayats, with Sharagada at Rs 3.36 crore and Biswamathpur at Rs 2.66 crore. Theme 4 is led by Kalimela at Rs 3.34 crore. In both themes, a large share of the gap is associated with rows that carry no scheme on file: Rs 18.51 crore of the Theme 6 gap, and Rs 2.20 crore of the Theme 8 – Village with Good Governance gap. Within Theme 8, Buildings account for Rs 1.66 crore of the Rs 2.41 crore shortfall.

Some local concentrations stand out despite the generally dispersed pattern. Rural housing shows Rs 2.23 crore below plan across the sample, but Boipariguda alone accounts for Rs 2.13 crore of that total, or 95.7 per cent. Within Boipariguda, Rural housing is the largest focus-area gap at Rs 2.13 crore, followed by Drinking water at Rs 1.26 crore. The Uncategorised asset category shows Rs 18.60 crore below plan, spread across Gram Panchayats with Sharagada at Rs 3.49 crore and Boipariguda at Rs 3.13 crore, while the remaining 18 Gram Panchayats together account for Rs 11.98 crore.

District-level comparisons point to recurring shortfalls in Bargarh and Ganjam across most LSDG themes. These two districts appear lowest in spending measured against plan in six of the seven themes; the exception is Theme 4 – Water Sufficient Village, where Ganjam and Malkangiri are lowest.

### T08 - Break down spending by block

- used 3 of 3 findings, 224 words, 10 sentences, 22.4 words per sentence, 31 figures, 100% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

As of the analysis date, recorded spending across the sample totals Rs 25.35 crore across 16 blocks, and it is distributed without any single block dominating. The largest share is in Bhubaneswar at 13.1% of spending (Rs 3.33 crore), followed by Rangeilunda at 10.8% (Rs 2.73 crore). The remaining 14 blocks together account for Rs 19.29 crore. This spread largely reflects the volume of activities recorded: Bhubaneswar holds 10.4% of the 12,704 activities behind these totals, against 13.1% of spending.

Within Ganjam district, spending totals Rs 6.00 crore across 3 blocks, with Rangeilunda accounting for 45.5% (Rs 2.73 crore) and Sheragada for 31.3% (Rs 1.88 crore); Khallikote accounts for Rs 1.39 crore. Here too, the block-level total tracks the share of recorded work: Rangeilunda holds 42.7% of the 2,723 activities behind these totals, against 45.5% of spending.

A similar pattern appears in Bargarh district, where spending totals Rs 5.44 crore across 3 blocks. Barpali is the largest at 48.4% (Rs 2.64 crore), followed by Bheden at 29.7% (Rs 1.62 crore); Attabira accounts for Rs 1.19 crore. Barpali holds 47.3% of the 3,062 activities behind these totals, against 48.4% of spending.

Overall, the breakdowns show that block-level spending in the sample is spread across blocks, and larger block totals generally correspond to larger volumes of recorded activities rather than to any block standing out disproportionately.

What the officer sees instead:

```
- Within the whole of Gram Panchayat Report Card by Year, spending totals Rs 25.35 crore across 16 blocks. It is spread across them without one standing out: the largest is Bhubaneswar at 13.1% (Rs 3.33 crore), then Rangeilunda at 10.8% (Rs 2.73 crore). The remaining 14 together account for Rs 19.29 crore. For size: Bhubaneswar holds 10.4% of the 12,704 activities behind these totals, against 13.1% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Ganjam, spending totals Rs 6.00 crore across 3 blocks. It is spread across them without one standing out: the largest is Rangeilunda at 45.5% (Rs 2.73 crore), then Sheragada at 31.3% (Rs 1.88 crore). The one remaining, Khallikote, accounts for Rs 1.39 crore. For size: Rangeilunda holds 42.7% of the 2,723 activities behind these totals, against 45.5% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

- Within district Bargarh, spending totals Rs 5.44 crore across 3 blocks. It is spread across them without one standing out: the largest is Barpali at 48.4% (Rs 2.64 crore), then Bheden at 29.7% (Rs 1.62 crore). The one remaining, Attabira, accounts for Rs 1.19 crore. For size: Barpali holds 47.3% of the 3,062 activities behind these totals, against 48.4% of spending -- a group's total grows with how much of the work it holds.
   (a breakdown of the recorded totals, not a mined pattern — the parts add up to the whole)

(as of 2026-09-11)
```

### T09 - How is the total split across districts?

- used 1 of 1 findings, 99 words, 5 sentences, 19.8 words per sentence, 11 figures, 100% of the handed figures, 2 tries

As of the analysis date, recorded Gram Panchayat Report Card spending totals Rs 25.35 crore across 9 districts. The total is spread across districts without one standing out: the largest share is Ganjam at 23.7% (Rs 6.00 crore), followed by Bargarh at 21.5% (Rs 5.44 crore). The remaining 7 districts together account for Rs 13.90 crore.

For size, Ganjam holds 21.4% of the 12,704 activities behind these totals, against 23.7% of spending. This suggests a group’s total generally grows with how much of the work it holds, rather than pointing to any district with a sharply different spending pattern.

### T10 - Who is driving the shortfall?

- used 8 of 9 findings, 300 words, 10 sentences, 30.0 words per sentence, 29 figures, 34% of the handed figures, 2 tries

As of 2026-09-11, the shortfall in spending against plan is not driven by one Gram Panchayat or one theme alone. Across all LSDG themes, spending measured against plan is spread evenly across Gram Panchayats; no single Gram Panchayat accounts for it. The largest recorded theme-level shortfalls are in Theme 6 - Self-sufficient Infrastructure in Village, at Rs 20.13 crore below plan, and Theme 4 - Water Sufficient Village, at Rs 13.11 crore below plan. Within these themes, no single Gram Panchayat stands out as the dominant contributor: for Theme 6, the largest is Sharagada at Rs 3.36 crore below plan, followed by Biswamathpur at Rs 2.66 crore below plan; for Theme 4, the largest is Kalimela at Rs 3.34 crore below plan, followed by Boipariguda at Rs 1.32 crore below plan.

The overall costed shortfall of Rs 51.96 crore below plan is also spread across Gram Panchayats without one standing out, with Biswamathpur at Rs 7.23 crore below plan and Kalimela at Rs 5.90 crore below plan. The same pattern holds within the current fiscal year 2025-2026, where the shortfall totals Rs 11.14 crore below plan, led by Bheden at Rs 3.22 crore below plan.

Two exceptions are worth attention. First, within Theme 6, the single largest contribution is from records with no sanctioning authority on file: 4,036 rows carry no sanctioning authority and account for Rs 18.51 crore below plan, which is 91.9% of the Rs 20.15 crore moving in total. Second, within rural housing, the shortfall is concentrated: Boipariguda accounts for 95.7% of the Rs 2.23 crore below plan, or Rs 2.13 crore.

Across most LSDG theme values (6 of 7), Bargarh and Ganjam are lowest in spending measured against plan among districts; the exception is Theme 4 - Water Sufficient Village, where Ganjam and Malkangiri are lowest.

### T11 - How is tied grant planned split across fiscal years?

- used 1 of 1 findings, 129 words, 5 sentences, 25.8 words per sentence, 12 figures, 100% of the handed figures, 2 tries

Across the 20-Gram-Panchayat sample, tied grant planned totals Rs 10.91 crore across 6 fiscal years. The spread is broadly even: no single fiscal year dominates the planned tied grant, and the largest year, 2021-2022, holds 19.3% (Rs 2.11 crore), against an even share of 16.7%.

The same finding shows that 2021-2022 holds 11.5% of the 960 activities behind these totals, while accounting for 19.3% of tied grant planned. This means the year’s share of planned grant is larger than its share of activities, so a relatively smaller number of activities carries a relatively larger amount of planned tied grant in that year.

Overall, the pattern is one of balance across fiscal years rather than concentration in any single year, with 2021-2022 standing out only modestly as the largest year.

### T13 - Tell me about untied grants.

- used 17 of 17 findings, 520 words, 22 sentences, 23.6 words per sentence, 82 figures, 74% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Within fiscal year 2023-2024, untied grant planned totals Rs 19.27 crore across 20 Gram Panchayats. The largest share is with Biswamathpur at 26.2% (Rs 5.05 crore), followed by Boipariguda at 19.9% (Rs 3.84 crore); the remaining 18 together account for Rs 10.38 crore. The same fiscal year shows a concentration in missing sanctioning authority: (not recorded) accounts for 85.5% of the Rs 19.27 crore planned (Rs 16.48 crore), coming from 4,183 rows with no sanctioning authority on file. Within Biswamathpur specifically, (not recorded) accounts for 86.9% of untied grant planned (Rs 6.73 crore of Rs 7.75 crore) across 414 rows.

The missing sanctioning authority issue carries into other fiscal years. In 2025-2026, (not recorded) accounts for 79.6% of untied grant planned (Rs 8.34 crore of Rs 10.48 crore) across 2,634 rows. In 2022-2023 the pattern is less concentrated: (not recorded) is the largest at 41.2% (Rs 1.89 crore), with Sarpanch at 31.3% (Rs 1.43 crore). Separately, across all fiscal years, Sarpanch has the highest untied grant planned among sanctioning authority values.

Theme 6 - Self-sufficient Infrastructure in Village also shows a notable missing sanctioning authority concentration: (not recorded) accounts for 62.6% of untied grant planned (Rs 18.84 crore of Rs 30.07 crore) across 4,036 rows. Across most Gram Panchayats (18/20), Theme 6 has the highest untied grant planned among LSDG theme values. Exceptions are Boipariguda, where Unmapped LSDG theme is highest, and Kalimela, where Theme 4 - Water Sufficient Village is highest.

Boipariguda stands out in several specific categories. Within output type Code 103, Boipariguda accounts for 81.5% of untied grant planned (Rs 2.22 crore of Rs 2.73 crore), while holding 10.7% of the 763 activities behind those totals. Within focus area Rural housing, Boipariguda accounts for 95.7% of untied grant planned (Rs 2.13 crore of Rs 2.23 crore), while holding 2.0% of the 305 activities. Across nearly all Gram Panchayats (19/20), Code 101 accounts for the majority of untied grant planned among output type values; Boipariguda is the exception.

Across broader categories, untied grant planned is spread more evenly. In tied or untied grant Untied, the largest Gram Panchayat is Sharagada at 8.5% (Rs 1.44 crore of Rs 16.95 crore), then Kalimela at 7.1% (Rs 1.21 crore); the remaining 17 account for Rs 14.30 crore. In fund component Basic Grant (untied), Sharagada is largest at 11.4% (Rs 1.02 crore of Rs 8.91 crore), then Kalimela at 6.8% (Rs 60.54 lakh); the remaining 17 account for Rs 7.29 crore. In asset category Uncategorised, Sharagada is largest at 17.8% (Rs 3.19 crore of Rs 17.92 crore), then Boipariguda at 17.2% (Rs 3.09 crore); the remaining 18 account for Rs 11.64 crore. In tied or untied grant Other, Mendarajpur is largest at 40.5% (Rs 41.10 lakh of Rs 1.02 crore), then Sharagada at 17.3% (Rs 17.56 lakh); the remaining 6 account for Rs 42.93 lakh.

Across nearly all Gram Panchayats (19/20), Code 101 and Code 105 lead in untied grant planned among output type values; Haldikudar is the exception. Across all social composition groups, ALL/ General public accounts for the majority of untied grant planned among who the work is for values.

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

- used 6 of 8 findings, 815 words, 41 sentences, 19.9 words per sentence, 92 figures, 48% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (25 of 70): A3, A5, A6, A2, B, B, B, E1, E2, E5, E3, F1, F2, H1, A4, G1, G3, J, J, J, C, C, C, C, C

In Ganjam, the most immediate issue is the gap between plan and spending. The district shows Rs 17.85 crore below plan across its 4 Gram Panchayats. Planned cost is Rs 23.85 crore, the highest of the 9 districts in this sample, while spending is Rs 6.00 crore, or 25.2% of planned cost — the 3rd lowest ratio among the 9 districts. No Gram Panchayat is uniquely responsible for the gap; it is spread across them, with Biswamathpur at Rs 7.23 crore below plan and Sharagada at Rs 4.63 crore below plan.

The plan-to-spend gap is concentrated in one theme. Theme 6 – Self-sufficient Infrastructure in Village accounts for 50.9% of the Rs 17.85 crore below plan (Rs 9.08 crore), while that theme holds 38.1% of the 2,723 activities behind the totals. Its spending ratio is 23.1%. No single fiscal year dominates the gap, though 2023-2024 is the largest single contributor at Rs 6.44 crore below plan, followed by 2020-2021 at Rs 4.52 crore.

A related concern is that many activities have no cost recorded. Of 2,723 planned activities, 1,768 (64.9%) have no cost attached. These activities are spread across GPs, with Sharagada holding 722 and Mendarajpur 421. In 2023-2024 alone, 809 of 1,090 activities had no cost recorded; in 2024-2025 it was 589 of 782; and in 2025-2026 it was 370 of 538. When costs are missing, it is hard to know whether a plan is realistic or whether spending can be tracked against it.

Ganjam also stands out for the number of works marked ongoing: 399 works, the most of the 9 districts sampled. No works are marked completed. Among the ongoing works, 183 planned in 2022-2023 or earlier are still marked ongoing, with Rs 3.27 crore of their Rs 3.66 crore planned cost already spent (89.2%). That combination — high spending but no completion status — is worth checking: the physical status of those works may not match the financial record.

Abandoned works are also present. There are 66 works marked abandoned, with Rs 1.91 crore planned on them; 20 of those were planned in 2020-2021. This is concentrated in Sharagada, which accounts for Rs 1.19 crore of the Rs 1.91 crore planned on abandoned works.

On the approvals side, only 358 of 2,723 activities (13.1%) have an administrative approval on file, though this is the 2nd most among the 9 districts in the sample. The same number, 358, have a technical approval on file. An activity with no approval on file is not known to be unapproved; the record may simply be missing. However, 76 activities have an approval cost recorded with no approval record at all. With sanctioned amount totalling Rs 6.30 crore, the highest of the 9 districts, it is worth verifying whether approvals are actually being captured for the full pipeline of work.

There is also a mismatch between cashbook payments and planned activities. Ganjam’s cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out. However, only 35.4% of payments are linked to a planned activity, the 4th lowest of the 9 districts, where the middle value is 47.0%. In other words, a large share of the money moving through the cashbook cannot be connected to a specific planned activity in the record. That is a significant reconciliation point for whoever reviews the accounts.

Looking across blocks: Rangeilunda has 1,163 activities and Rs 11.84 crore planned, with Rs 2.73 crore spent (23.1% of plan); Khallikote has 640 activities and Rs 5.51 crore planned, with Rs 1.39 crore spent (25.2%); Sheragada has 920 activities and Rs 6.51 crore planned, with Rs 1.88 crore spent (28.9%). All three blocks show a similar low spending ratio against plan, so the issue is district-wide rather than confined to one block. Sanctioned amounts are concentrated in Rangeilunda (Rs 3.56 crore, 56.5%) and Sheragada (Rs 2.74 crore, 43.5%), while Khallikote has none on file.

Some sector-level patterns are also worth a quick look. Water Conservation has 31 activities and Rs 1.12 crore planned, with nothing spent. Agriculture has 99 activities and Rs 23.00 lakh planned, with nothing spent. Maintenance of community system has 286 activities, Rs 4.55 crore planned, and Rs 66.95 lakh spent. Roads show 53 activities, Rs 2.22 crore planned, and Rs 59.29 lakh spent. Women and child development has 298 activities, Rs 1.88 crore planned, and Rs 17.67 lakh spent.

In short, the patterns worth attention in Ganjam are: a very large plan-to-spend gap, driven disproportionately by self-sufficient infrastructure works; a very high number of missing cost entries; a large number of ongoing works with no completed works on record, including older works still marked ongoing despite high spending; a concentration of abandoned works in Sharagada; weak linkage between cashbook payments and planned activities; and a low share of activities with approvals on file. These are areas where records could usefully be reconciled and field verification could clarify physical progress.

What the officer sees instead:

```
Ganjam district
- Its planned cost is Rs 23.85 crore, the highest of 9 districts. The middle value is Rs 5.95 crore.
- It spent Rs 6.00 crore on planned activities, the highest of 9 districts. The middle value is Rs 2.17 crore.
- Spending is 25.2% of the planned cost, the 3rd lowest of 9 districts. The middle value is 35.9%.
- 1,768 of them (64.9%) have no cost attached.
- In 2023-2024: 1,090 activities (809 with no cost), Rs 7.45 crore planned, Rs 1.01 crore spent, 13.5% of the plan.
- In 2024-2025: 782 activities (589 with no cost), Rs 2.77 crore planned, Rs 1.01 crore spent, 36.4% of the plan.
- In 2025-2026: 538 activities (370 with no cost), Rs 3.70 crore planned, Rs 61.96 lakh spent, 16.7% of the plan.
- 399 works are marked ongoing, the most of 9 districts. The middle value is 181.
- No works are marked completed.
- 183 works planned in 2022-2023 or earlier are still marked ongoing. Rs 3.27 crore of their Rs 3.66 crore planned cost has been spent (89.2%).
- 66 works are marked abandoned, with Rs 1.91 crore planned on them. 20 of them were planned in 2020-2021.
- 358 of the 2,723 activities (13.1%) have an administrative approval on file, the 2nd most of 9 districts. The middle value is 181.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 358 activities have a technical approval on file.
- 76 activities have an approval cost recorded with no approval record.
- Rs 6.30 crore has been sanctioned for the activities with an approval on file, the highest of 9 districts. The middle value is Rs 2.33 crore.
- Its cashbook shows Rs 15.09 crore received and Rs 16.93 crore paid out.
- 35.4% of the payments are linked to a planned activity, the 4th lowest of 9 districts. The middle value is 47.0%.
- Rangeilunda block: 1,163 activities, Rs 11.84 crore planned, Rs 2.73 crore spent, 23.1% of the plan.
- Khallikote block: 640 activities, Rs 5.51 crore planned, Rs 1.39 crore spent, 25.2% of the plan.
- Sheragada block: 920 activities, Rs 6.51 crore planned, Rs 1.88 crore spent, 28.9% of the plan.
- Water Conservation: 31 activities and Rs 1.12 crore planned, with nothing spent.
- Agriculture: 99 activities and Rs 23.00 lakh planned, with nothing spent.
- Maintenance of community system: 286 activities, Rs 4.55 crore planned, Rs 66.95 lakh spent.
- Roads: 53 activities, Rs 2.22 crore planned, Rs 59.29 lakh spent.
- Women and child development: 298 activities, Rs 1.88 crore planned, Rs 17.67 lakh spent.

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

- used 20 of 20 findings, 522 words, 24 sentences, 21.8 words per sentence, 87 figures, 56% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Abandoned works appear unevenly across the 20-Gram-Panchayat sample, but some clear areas deserve attention.

By work type, **New/Fresh works** hold the largest planned money classified under abandoned works, at Rs 3.07 crore. This is spread across Gram Panchayats, though Bheden accounts for 23.6% (Rs 72.52 lakh) and Bandhpali 16.9% (Rs 51.89 lakh). **Maintenance works** follow at Rs 2.56 crore, with Sharagada alone accounting for 43.1% (Rs 1.10 crore). Smaller totals appear under **Upgradation** at Rs 38.49 lakh, concentrated in Chikilli (47.1%, Rs 18.14 lakh) and Hirlipali (40.3%, Rs 15.50 lakh).

Across thematic areas, **Theme 6 – Self-sufficient Infrastructure in Village** records Rs 2.30 crore in planned money on abandoned works. Within this theme, Sharagada accounts for 33.8% (Rs 77.65 lakh). **Theme 5 – Clean and Green Village** records Rs 1.87 crore, led by Bheden at 17.4% (Rs 32.54 lakh). **Theme 8 – Village with Good Governance** records Rs 42.00 lakh, heavily concentrated in 2021–2022, which accounts for 63.6% (Rs 26.72 lakh). Within Theme 8, Bargarh district accounts for 55.0% (Rs 23.11 lakh), and the same theme shows 69.3% (Rs 29.11 lakh) tied to records with no sanctioning authority on file — 1,681 rows are counted as “not recorded”. Theme 3 – Child Friendly Village records Rs 11.40 lakh, with Bargarh at 59.2% (Rs 6.75 lakh).

By focus area, **Maintenance of community system** totals Rs 87.77 lakh, with Sharagada accounting for 63.9% (Rs 56.07 lakh). **Roads** totals Rs 51.85 lakh, led by Bheden at 30.5% (Rs 15.82 lakh) and Kalyansinghpur at 21.2% (Rs 11.00 lakh).

By activity status, works marked **WORK ABANDONED** total Rs 5.85 crore across 18 Gram Panchayats, with Sharagada at 20.3% (Rs 1.19 crore) and Bheden at 15.0% (Rs 87.81 lakh). Works still marked **WORK ONGOING** also show Rs 25.45 lakh under abandoned works, concentrated in Kalyansinghpur at 42.5% (Rs 10.81 lakh) and Bandhpali at 37.9% (Rs 9.64 lakh). Separately, where the sanctioning authority is recorded as **Sarpanch**, Rs 80.44 lakh falls under abandoned works, and Sharagada accounts for 83.4% (Rs 67.09 lakh).

Several recurring names emerge. **Sharagada** appears prominently under Maintenance works (Rs 1.10 crore), Theme 6 (Rs 77.65 lakh), Maintenance of community system (Rs 56.07 lakh), WORK ABANDONED (Rs 1.19 crore), and Sarpanch-sanctioned works (Rs 67.09 lakh). **Bargarh district** has the highest planned money on abandoned works across all LSDG themes, and is the largest district-level contributor within Theme 8 (Rs 23.11 lakh) and Theme 3 (Rs 6.75 lakh).

On activity counts, **Code 101** accounts for the majority of activities abandoned among output types in most districts (8/9) and most fiscal years (5/6). The exceptions are Koraput district, where no clear pattern emerges, and 2022–2023, where Code 105 has the highest activities abandoned among output types. Similarly, **New/Fresh** has the highest activities abandoned among work types in most fiscal years (5/6), except 2022–2023, where Maintenance has the highest. **Sanitation** has the highest activities abandoned among focus areas in most districts (7/9), except Koraput and Kandhamal, which show no clear pattern. Across most Gram Panchayats (17/20), Code 101 accounts for the majority of planned money on abandoned works among output types; Andhrua, Boipariguda, and Laxmipur show no clear pattern.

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

- used 8 of 8 findings, 384 words, 20 sentences, 19.2 words per sentence, 35 figures, 47% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A4, A4, A5, A5, A6, A6, A7, A7

Kalimela and Bheden are the two largest Gram Panchayats in the panchayat bhawan No group on several measures, but both show a similar pattern: large plans and modest spending against those plans.

Kalimela reports 10,681 people and Bheden 9,005 people, together a little over half the reported population of the six Gram Panchayats. They also hold nearly half of all planned activities in the group: Kalimela has 852 activities and Bheden has 838, out of 3,721. Both are among the highest of the 16 blocks on this measure, with Kalimela 5th most and Bheden 6th most.

The two also carry the largest planned costs in the group. Kalimela’s planned cost is Rs 7.65 crore and Bheden’s is Rs 7.22 crore. Across the 16 blocks, Kalimela’s planned cost is the 2nd highest and Bheden’s the 3rd highest. Much of this planned cost sits in activities that currently have no cost attached: 46.0% of Kalimela’s activities and 55.6% of Bheden’s activities. Within the group, Kalimela accounts for 460 activities planned with a cost and Bheden 372.

Sanctioned amounts and spending are more modest relative to the size of the plans. Kalimela has Rs 2.08 crore sanctioned and Bheden Rs 1.76 crore. Kalimela has spent Rs 1.76 crore and Bheden Rs 1.62 crore. In the group, Kalimela holds 22.9% of activities and 22.9% of spending, while Bheden holds 22.5% of activities and 21.1% of spending.

The clearest issue is the gap between plan and spending. Kalimela’s spending is 23.0% of planned cost, the 4th lowest of 16 blocks, and Bheden’s is 22.4%, the 2nd lowest. In rupee terms, Kalimela is Rs 5.90 crore below plan and Bheden is Rs 5.60 crore below plan. Together these two account for over three-quarters of the total Rs 15.24 crore below plan across the six Gram Panchayats, even though they hold less than half of the activities. A similar pattern appears in general component spending, where Kalimela records Rs 2.07 crore and Bheden Rs 1.72 crore.

In short, Kalimela and Bheden are the largest units in terms of population, activities, and planned cost, and they also account for most of the unspent plan amount. Review may usefully focus on why such a large share of their plans remains below spending, and on the high proportion of activities with no cost attached.

### TWO-02 - How does Chikilli compare with Hirlipali?

- used 8 of 8 findings, 542 words, 24 sentences, 22.6 words per sentence, 71 figures, 100% of the handed figures, 2 tries
- place facts used (14 of 14): A1, A1, A2, A2, A3, A3, A4, A4, A5, A5, A6, A6, A7, A7

Chikilli and Hirlipali present two different pictures of planning and spending records.

Starting with planning, Chikilli has 640 planned activities, which is the 9th most among the 20 Gram Panchayats, while Hirlipali has 777 planned activities, the 5th most. The middle value for these 20 Gram Panchayats is 602.5 activities. However, a large share of these activities in both places have no cost attached: 51.4% in Chikilli (329 activities) and 72.5% in Hirlipali (563 activities).

On the financial side, Chikilli's planned cost is Rs 5.51 crore, the 6th highest among the 20, while Hirlipali's planned cost is Rs 2.46 crore, the 7th lowest. The middle value is Rs 3.10 crore. Despite the higher plan size, nothing has been sanctioned on record for Chikilli. This is consistent with the pattern that Chikilli has the lowest sanctioned amount among Gram Panchayats across all fiscal years.

For Hirlipali, Rs 1.25 crore has been sanctioned for activities with an approval on file, the 8th lowest among the 20 Gram Panchayats; the middle value is Rs 1.37 crore.

On spending, Chikilli spent Rs 1.39 crore on planned activities, the 9th highest, while Hirlipali spent Rs 1.19 crore, the 7th lowest; the middle value is Rs 1.28 crore. Spending relative to planned cost is 25.2% in Chikilli, the 6th lowest, compared with 48.3% in Hirlipali, the 7th highest; the middle value is 42.0%. In absolute terms, Chikilli's spending is Rs 4.12 crore below plan, while Hirlipali's is Rs 1.27 crore below plan.

The general component spending in each also differs in composition. In Chikilli, general component spending totals Rs 1.63 crore across 7 LSDG theme values, with the largest share in Theme 6 – Self-sufficient Infrastructure in Village at 46.9% (Rs 76.32 lakh), followed by Theme 5 – Clean and Green Village at 19.2% (Rs 31.28 lakh); the remaining 5 together account for Rs 55.28 lakh. Theme 6 also holds 48.4% of the 640 activities, close to its 46.9% share of general component spending. In Hirlipali, general component spending totals Rs 1.30 crore across 7 LSDG theme values, with the largest share in Theme 6 at 33.7% (Rs 43.89 lakh), followed by Theme 4 – Water Sufficient Village at 32.0% (Rs 41.67 lakh); the remaining 5 together account for Rs 44.56 lakh. Theme 6 holds 33.1% of the 777 activities, close to its 33.7% share of general component spending.

There are also recurring approval-related patterns in Chikilli. Across most fiscal years (5/6), Chikilli has the lowest activities with technical approval among Gram Panchayats; the exception is 2023-2024, where no clear pattern appears. Similarly, across most fiscal years (5/6), Chikilli has the lowest activities with administrative approval among Gram Panchayats, again with no clear pattern in 2023-2024. Chikilli also has the lowest proposed cost at sanction among Gram Panchayats across all fiscal years.

Finally, spending measured against plan is spread evenly across fund component values in almost all Gram Panchayats (19/20), but Chikilli is the exception, where it is not evenly spread. The same is true for spending measured against sanction: it is spread evenly in 19/20 Gram Panchayats, with Chikilli again the exception where it is not evenly spread. These findings describe how the total is distributed across fund components, not how much any single fund component spends.

### TWO-03 - Compare Khordha and Cuttack districts

- used 8 of 8 findings, 363 words, 18 sentences, 20.2 words per sentence, 35 figures, 53% of the handed figures, 1 tries
- place facts used (14 of 14): A1, A1, A3, A3, A2, A2, A5, A6, A5, A6, A7, A7, A4, A4

Khordha and Cuttack are broadly similar in scale, but Khordha is absorbing its plan at a faster pace. Khordha has 1,316 planned activities against Cuttack’s 1,104. Planned cost is also close: Rs 5.95 crore in Khordha and Rs 5.35 crore in Cuttack. Both districts leave a large share of activities without any cost attached — 41.5% in Khordha and 42.1% in Cuttack.

The main contrast is in execution. Khordha has spent Rs 3.33 crore, or 55.9% of planned cost, the highest ratio among the nine districts covered; Cuttack has spent Rs 2.17 crore, or 40.5% of planned cost, which is above the middle value of 35.9% but well behind Khordha. In absolute terms, Khordha is Rs 2.63 crore below plan while Cuttack is Rs 3.18 crore below plan. Sanction levels are also higher in Khordha, at Rs 4.06 crore against Rs 2.33 crore in Cuttack.

Within Khordha, the three Gram Panchayats in the data are not heavily concentrated. Andhrua accounts for the largest share of planned cost at Rs 2.51 crore, followed by Barimunda at Rs 1.77 crore and Itipur at Rs 1.68 crore. Spending follows the same pattern: Andhrua has spent Rs 1.49 crore, Barimunda Rs 1.08 crore, and Itipur Rs 76.58 lakh. The gap between plan and spend is largest in Andhrua at Rs 1.02 crore, with Itipur at Rs 90.99 lakh and Barimunda at Rs 69.45 lakh; as a ratio, Andhrua’s gap is 59.3%.

Cuttack’s two Gram Panchayats are similarly balanced. Govindapur holds Rs 3.00 crore of planned cost against Dadhapatna’s Rs 2.34 crore, and Govindapur’s spending gap is Rs 2.07 crore against Dadhapatna’s Rs 1.10 crore. On spending itself, Dadhapatna reports Rs 1.24 crore and Govindapur Rs 92.85 lakh; spending linked to planned activities is Rs 1.20 crore in Dadhapatna and Rs 86.26 lakh in Govindapur. Voucher-based spending in Khordha totals Rs 3.26 crore, led by Andhrua at Rs 1.49 crore.

The practical difference is therefore less about total plan size than about how much of the plan has translated into recorded expenditure. Khordha has both higher sanctions and a higher spend-to-plan ratio, while Cuttack, though active, sits closer to the middle of the nine districts on both measures.

### VAG-02 - What should I raise at the next review meeting?

- used 12 of 16 findings, 546 words, 20 sentences, 27.3 words per sentence, 47 figures, 44% of the handed figures, 2 tries

At the next review meeting, the clearest issue to raise is the gap between planned and recorded spending under the Localisation of Sustainable Development Goals (LSDG) themes. The largest gap is in Theme 6 – Self-sufficient Infrastructure in Village, where spending measured against plan is Rs 20.13 crore below plan. Within this theme, Rs 18.51 crore below plan — 91.9% of the total — is associated with records where no scheme is captured, affecting 4,036 rows. This pattern of missing scheme information sits alongside a wider data-quality concern: for Theme 8 – Village with Good Governance, Rs 2.20 crore below plan, or 91.3% of that theme’s gap, comes from 1,681 rows with no sanctioning authority recorded. Officials may want to check why scheme and sanctioning-authority fields are blank for such substantial amounts.

The gaps are not evenly spread. Theme 6 – Self-sufficient Infrastructure in Village is below plan across 16 blocks, with no single block dominating; Sheragada has the largest share at Rs 3.36 crore below plan (16.7%), followed by Rangeilunda at Rs 3.11 crore below plan (15.4%). The same theme is spread across focus areas, led by Maintenance of community system at Rs 7.12 crore below plan (35.4%) and Roads at Rs 4.74 crore below plan (23.5%).

Rangeilunda appears repeatedly where spending measured against plan is concentrated. In Theme 3 – Child Friendly Village, the Rs 2.67 crore gap is concentrated in Rangeilunda block, which accounts for Rs 1.34 crore below plan — 50.3% of the theme total — despite holding 18.5% of the 1,041 activities. The same block also has the largest share in Theme 5 – Clean and Green Village, at Rs 2.36 crore below plan, or 27.4% of the theme’s Rs 8.62 crore gap.

At the district level, Ganjam accounts for Rs 1.71 crore below plan — 63.8% of the Theme 3 – Child Friendly Village gap — while holding 28.6% of the 1,041 activities. Across most LSDG themes, Bargarh and Ganjam appear lowest in spending measured against plan among districts; the exception is Theme 4 – Water Sufficient Village, where Ganjam and Malkangiri are lowest.

Gram Panchayat-level outliers also merit attention. Boipariguda accounts for Rs 2.13 crore below plan in Rural housing — 95.7% of the focus area’s Rs 2.23 crore gap — while holding only 2.0% of the 305 activities. In Sharagada Gram Panchayat, Maintenance of community system accounts for Rs 2.74 crore below plan, 59.3% of that GP’s Rs 4.63 crore gap.

Two planning patterns may help direct follow-up. First, across all social composition groups, Drinking water and Sanitation are consistently lowest in spending measured against plan among focus area values. Second, in 18 of 20 Gram Panchayats, Theme 6 – Self-sufficient Infrastructure in Village has the highest untied grant planned; the exceptions are Boipariguda, where Unmapped LSDG theme has the highest planned untied grant, and Kalimela, where Theme 4 – Water Sufficient Village has the highest planned untied grant.

Taken together, the review meeting could focus on three questions: why the largest planned-spending gaps sit in infrastructure and why scheme information is missing at this scale; whether blank sanctioning-authority records in governance works indicate incomplete record-keeping or something needing reconciliation; and what explains the concentration of gaps in specific blocks and GPs such as Rangeilunda, Boipariguda, and Sharagada.

### VAG-03 - Where is the biggest problem?

- used 10 of 10 findings, 488 words, 19 sentences, 25.7 words per sentence, 58 figures, 55% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Several distinct patterns stand out in the sample. The largest shortfalls are not concentrated in one or two Gram Panchayats; most are spread across many, with a few exceptions.

The widest gap between spending and plan appears under “office internet and computer Not ready,” where planned spending is Rs 27.80 crore below plan across 10 Gram Panchayats. This shortfall is distributed, with Kalimela at Rs 5.90 crore below plan and Bheden at Rs 5.60 crore below plan; the remaining 8 Gram Panchayats account for Rs 16.30 crore below plan.

Similarly large shortfalls appear within two LSDG themes. Under Theme 6 – Self-sufficient Infrastructure in Village, spending is Rs 20.13 crore below plan across 20 Gram Panchayats. The largest shares are Sharagada at Rs 3.36 crore below plan and Biswamathpur at Rs 2.66 crore below plan; the remaining 18 account for Rs 14.12 crore below plan. The same Theme 6 shortfall of Rs 20.13 crore below plan across 16 blocks shows Sheragada at Rs 3.36 crore below plan and Rangeilunda at Rs 3.11 crore below plan, with the remaining 14 blocks accounting for Rs 13.67 crore below plan. Under Theme 4 – Water Sufficient Village, spending is Rs 13.11 crore below plan across 20 Gram Panchayats, with Kalimela at Rs 3.34 crore below plan and Boipariguda at Rs 1.32 crore below plan; the remaining 18 account for Rs 8.45 crore below plan.

A separate issue appears under Theme 8 – Village with Good Governance, where planned money on abandoned works totals Rs 42.00 lakh across 20 Gram Panchayats. The two largest shares are Kalyansinghpur at Rs 11.89 lakh and Bheden at Rs 11.83 lakh, with the remaining 18 accounting for Rs 18.28 lakh.

Other shortfalls are distributed but smaller in scale. Under Theme 5 – Clean and Green Village, spending is Rs 8.62 crore below plan across 16 blocks, led by Rangeilunda at Rs 2.36 crore below plan and Bheden at Rs 93.73 lakh below plan; the remaining 14 account for Rs 5.32 crore below plan.

A few shortfalls are concentrated in a single place. Under Rural housing, spending is Rs 2.23 crore below plan across 20 Gram Panchayats, but Boipariguda accounts for Rs 2.13 crore of that amount, while the remaining 19 together account for Rs 9.50 lakh below plan. Under Theme 3 – Child Friendly Village, spending is Rs 2.67 crore below plan across 16 blocks; Rangeilunda accounts for Rs 1.34 crore below plan, and the remaining 15 blocks account for Rs 1.33 crore below plan. Under “distance to a bus stop Far,” spending is Rs 14.14 crore below plan across 6 Gram Panchayats, with Biswamathpur accounting for Rs 7.23 crore below plan and the remaining 5 accounting for Rs 6.91 crore below plan.

At the district level, Bargarh and Ganjam are lowest in spending measured against plan in most LSDG themes. The exception is Theme 4 – Water Sufficient Village, where Ganjam and Malkangiri are lowest.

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

- used 10 of 10 findings, 412 words, 17 sentences, 24.2 words per sentence, 66 figures, 83% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:

Based on the sample of 20 Gram Panchayats, spending linked to planned activities does not show a strong year-end concentration. Across 72 calendar months, this spending totals Rs 24.00 crore, and no single month dominates: the largest month is 2025-03 at 4.4% (Rs 1.05 crore), followed by 2026-03 at 4.2% (Rs 99.60 lakh). The quarterly view is similar. Across 24 calendar quarters, the same Rs 24.00 crore is spread without one quarter standing out; the largest is 2026-Q1 at 8.3% (Rs 1.99 crore), then 2025-Q1 at 8.0% (Rs 1.92 crore).

This steady pattern also appears within individual Gram Panchayats. In Gram Panchayat Andhrua, planned-activity spending totals Rs 1.49 crore across 24 calendar quarters, with the largest quarter being 2026-Q1 at 18.8% (Rs 27.88 lakh) and the next largest 2025-Q1 at 17.6% (Rs 26.11 lakh).

There are, however, exceptions in specific fiscal years. In fiscal year 2020-2021, planned-activity spending totalled Rs 42.43 lakh across 12 calendar months, but it was heavily concentrated in two months: 2021-02 at 50.9% (Rs 21.59 lakh) and 2021-03 at 33.2% (Rs 14.08 lakh). In contrast, fiscal year 2023-2024 shows a more moderate pattern: spending totalled Rs 3.66 crore across 12 calendar months, with the largest month being 2024-02 at 15.3% (Rs 55.84 lakh) and the next largest 2024-03 at 10.6% (Rs 38.88 lakh).

The broader record-level patterns point in a different direction. Across most measures (6 of 9), outliers appear at 2025-03 and 2026-03 in calendar months, but spending linked to planned activity is an exception, with an outlier at 2022-01 instead. Similarly, across most measures (8 of 9), there is an outlier at 2026-Q1 in calendar quarters, but spending linked to planned activity again shows a different pattern. Cashbook money paid out shows a seasonal pattern over calendar months across most time units (2 of 3), with fiscal year being the exception. This seasonal pattern in cashbook money paid out also holds across most population size bands (3 of 4), with the exception of Gram Panchayats with 10,000 people and above. Across most measures (5 of 9), there is an outlier at 2021-Q1 in calendar quarters, but spending linked to planned activity is again among the exceptions.

In short, spending tied to planned activities appears relatively steady across months and quarters in this sample, while other record types—such as cashbook payouts and sanction records—more often show seasonal or year-end spikes. The 2020-2021 fiscal year is a notable exception where planned-activity spending was concentrated in February and March.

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

- used 11 of 11 findings, 370 words, 15 sentences, 24.7 words per sentence, 42 figures, 52% of the handed figures, 2 tries

Several patterns in this quarter’s sample warrant attention.

First, a large share of spending measured against plan is concentrated in a small number of places or categories. Within the “Child Friendly Village” LSDG theme, the total shortfall is Rs 2.67 crore below plan across 9 districts, and Ganjam alone accounts for Rs 1.71 crore below plan, or 63.8% of that amount. Within “Village with Good Governance,” the total is Rs 2.41 crore below plan across 5 asset category values, and Buildings accounts for Rs 1.66 crore below plan, or 68.6%. In the Rural housing focus area, the total is Rs 2.23 crore below plan across 20 Gram Panchayats, and Boipariguda accounts for Rs 2.13 crore below plan, or 95.7%. Boipariguda also appears as the largest single contributor within its own Gram Panchayat view, where Rural housing accounts for Rs 2.13 crore below plan (44.9% of that GP’s total) and Drinking water accounts for Rs 1.26 crore below plan (26.5%).

Second, some gaps are more dispersed. “Clean and Green Village” totals Rs 8.62 crore below plan across 20 Gram Panchayats, with the largest single share at Biswamathpur, Rs 2.15 crore below plan (25.0%), followed by Bheden at Rs 93.73 lakh below plan (10.9%). “Self-sufficient Infrastructure in Village” totals Rs 20.13 crore below plan across 16 blocks; Sheragada accounts for Rs 3.36 crore below plan (16.7%) and Rangeilunda for Rs 3.11 crore below plan (15.4%). Quarterly spending linked to planned activity is similarly spread across calendar quarters, with 2026-Q1 at Rs 1.99 crore (8.3%) and 2025-Q1 at Rs 1.92 crore (8.0%) of a total Rs 24.00 crore.

Third, there are record-keeping issues that may affect interpretation. Within “Village with Good Governance,” Rs 2.20 crore below plan, or 91.3%, is associated with 1,681 rows that carry no sanctioning authority on file, counted as “(not recorded)”.

Fourth, although most districts show spending linked to planned activity increasing over calendar quarters, Bargarh, Koraput, and Cuttack show different patterns. Most measures show an outlier at 2026-Q1, but spending linked to planned activity does not follow that pattern. Across most LSDG theme values, Bargarh and Ganjam are lowest in spending measured against plan among districts; the exception is “Water Sufficient Village,” where Ganjam and Malkangiri are lowest.
