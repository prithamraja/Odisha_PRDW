# Writer test: p-glm-cap

Run 2026-11-25T11:26:32 on the held judge picks (held 2026-11-24T19:43:47).

| | |
|---|---|
| Writer model | z-ai/glm-5.3 |
| Prompt | the live prompt (context_brief.py) |
| Every finding must be mentioned | log |
| Questions | 3 |
| Answers kept | 1 |
| Answers lost (plain sentences shown instead) | 2 (2 on 2_numerals_cited) |
| Passed on the first try | 0 |
| Writer calls | 6 |
| Seconds per answer, middle | 15.3 |
| Findings used, of those handed (middle) | 12 of 12 |
| Words per answer, middle | 646 |
| Words per answer, most | 646 |
| Sentences per answer, middle | 19 |
| Words per sentence, middle | 34.0 |
| Sentences over 25 words | 58% |
| Figures per answer, middle | 67 |
| Figures per sentence, middle | 3.5 |
| Sentences with more than 2 figures | 47% |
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

### L02 - Which blocks stand out on expenditure?

- used 12 of 12 findings, 646 words, 19 sentences, 34.0 words per sentence, 67 figures, 92% of the handed figures, 2 tries

**Which blocks stand out on expenditure? (as of the analysis run)**

The broad picture is that no single block dominates expenditure; the sample's spending is spread across all blocks rather than concentrated in one place. Across the full Gram Panchayat Report Card by Year, spending totals Rs 25.35 crore across 16 blocks, with Bhubaneswar the largest at 13.1% (Rs 3.33 crore) and Rangeilunda second at 10.8% (Rs 2.73 crore), the remaining 14 together accounting for Rs 19.29 crore. A similar picture holds for vouchers: spending linked to a planned activity in Monthly Money Flows totals Rs 24.00 crore across 16 blocks, with Bhubaneswar largest at 13.6% (Rs 3.26 crore) and Rangeilunda next at 10.7% (Rs 2.57 crore), the remaining 14 together accounting for Rs 18.16 crore. In Bhubaneswar's case, its share of spending (13.6%) is somewhat above its share of the 8,529 vouchers (25.0%), while in the Report Card data its share of spending (13.1%) exceeds its share of the 12,704 activities (10.4%) — figures that describe the recorded spread, not mined anomalies.

Rangeilunda, however, recurs across several measures and is worth watching. It leads in underspending against plan: across the Gram Panchayat Profile, spending measured against plan totals Rs 51.96 crore below plan across 16 blocks, and Rangeilunda holds the largest share at 17.5% (Rs 9.11 crore below plan), with Kalimela second at 11.3% (Rs 5.90 crore below plan) and the remaining 14 together at Rs 36.96 crore below plan — a share well above its 9.2% of the 12,704 activities. It also leads on payment amounts (payment_amount_mean) alongside Tangi Choudwar, and appears among the small set of blocks whose spending linked to a planned activity does not follow the general upward trend across calendar quarters — a group that also includes Barpali, Bheden and 4 others, while most blocks (9/16) show an increase.

Barpali shows a distinct spending profile of its own. It has the highest sanction records and the highest sanctioned amount among blocks, and in fiscal year 2021-2022 it accounted for the largest share of spending linked to a planned activity — 18.3% (Rs 76.26 lakh) of a Rs 4.16 crore total across 16 blocks, with Rangeilunda second at 11.1% (Rs 46.15 lakh) and the remaining 14 together at Rs 2.93 crore. Barpali also does not follow the general quarterly increase in spending linked to a planned activity. By contrast, in fiscal year 2020-2021 the same measure totals only Rs 42.43 lakh across 16 blocks, with Rangeilunda largest at 38.4% (Rs 16.28 lakh) and Barpali at 25.7% (Rs 10.91 lakh), the remaining 14 together at Rs 15.24 lakh — Rangeilunda's spending share here far exceeds its 8.7% share of the 1,418 vouchers. (These fiscal-year figures are breakdowns of recorded totals, not mined patterns.)

Two other names recur at the block level. Bheden has the highest values on most measures (6/9), except spending linked to a planned activity, sanction records and sanctioned amount, where Barpali leads. Bhubaneswar has the highest cashbook money paid out among blocks in most fiscal years (4/6), with no clear pattern in 2024-2025 and a different pattern in 2025-2026.

On composition rather than volume, spending is broadly distributed: in nearly all blocks (15/16), spending measured against plan is spread evenly across fund components, with Khallikote the only uneven case; and in most blocks (14/16), spending measured against sanction is spread evenly across types of work, with Khallikote and Laxmipur uneven. Similarly, in most blocks (14/16), WORK ONGOING accounts for the majority of voucher-linked spending among activity statuses, with Boipariguda and Laxmipur showing no clear pattern.

In short: expenditure is not concentrated in any one block, but Rangeilunda, Barpali, Bheden and Bhubaneswar each recur as leaders on particular measures, and Khallikote and Laxmipur stand out on how their spending is distributed. These are patterns in the records, not conclusions about cause, and the sample covers only the Gram Panchayats analysed.

### L06 - What should I know about Kalimela?

- used 6 of 8 findings, 603 words, 22 sentences, 27.4 words per sentence, 92 figures, 43% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (29 of 61): A1, A3, A5, A6, A7, B, B, B, B, B, A2, F1, F2, E1, E5, E2, E3, E4, C, D, C, C, C, G1, G3, A4, DS, DS, D

Kalimela is one of the larger, slower-moving blocks in this sample, and the records suggest its records-keeping deserves as much attention as its spending.

**Planning and spending picture.** The block's single Gram Panchayat plans a large programme: 852 planned activities, the 5th most of 16 blocks, with a planned cost of Rs 7.65 crore, the 2nd highest of 16 blocks. Yet only Rs 1.76 crore has been spent — the 5th highest of 16 blocks — which is 23.0% of plan, the 4th lowest of 16 blocks. Spending is Rs 5.90 crore below plan.

**The pattern is recent and structural.** This is not a long-standing shortfall. In 2020-2021 the GP spent 93.6% of plan (Rs 42.01 lakh of Rs 44.90 lakh), 80.6% in 2022-2023, but from 2023-2024 execution collapsed: 11.1% of plan that year, 10.5% in 2024-2025 and 19.1% in 2025-2026. Incomplete records run alongside this: 392 of the 852 activities (46.0%) have no cost attached, 684 activities (80.3%) carry no fund component on file, and 72.7% of planned cost (Rs 5.57 crore) has no scheme recorded against it. Documentation of approvals is also thin: 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks against a middle value of 104, with the same number holding technical approvals. Missing records do not mean unapproved work; the files may simply be absent.

**Works in limbo.** 154 works are marked ongoing, the 5th most of 16 blocks, including 55 planned in 2022-2023 or earlier; of their Rs 1.04 crore planned cost, Rs 89.63 lakh (86.0%) has already been spent while they remain open. On the other hand, 13 of the 17 works marked completed across the whole sample are in Kalimela. 22 works are marked abandoned, carrying Rs 2.72 lakh of planned cost, 21 of them planned in 2024-2025. Photo evidence is relatively strong: 129 activities have photo evidence with 553 uploads, the 5th most of 16 blocks.

**Where the money goes.** Drinking water dominates: Rs 3.74 crore of planned cost (48.8%), against 19.5% of activities, with Rs 60.98 lakh spent. Tied grant is small — Rs 92.28 lakh, 12.1% of plan, against Rs 6.73 crore untied (87.9%) — and is planned entirely for Sanitation (Rs 46.59 lakh) and Drinking water (Rs 45.69 lakh). Several focus areas show no spending at all: Land improvement (57 activities, Rs 73.95 lakh planned) and Poverty alleviation programme (114 activities, Rs 37.09 lakh) have nothing spent. Sanitation is the one strong performer, at Rs 33.62 lakh spent of Rs 52.89 lakh planned, which is also 20.0% of general-component spending; virtually all spending, general component, sits in Public Works — Rs 2.06 crore of Rs 2.07 crore.

**Financial records worth reconciling.** The cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out, while only 33.3% of payments are linked to a planned activity — the 6th lowest of 16 blocks, against a middle value of 46.5%. Sanctions on file total Rs 2.08 crore, the 5th highest of 16 blocks, mostly under XV Finance Commission (Rs 1.39 crore across 125 approvals) and 5th State Finance Commission (Rs 66.21 lakh across 41 approvals). Approvals are signed by BDO (91) or Sarpanch (72) in nearly all cases.

**In short:** Kalimela has one of the largest plans in the sample with among the lowest execution rates, thin record completeness (missing costs, schemes, fund components), a large ongoing-works backlog, and a cashbook that pays out more than it records receiving. The most useful next steps would be to ask why 2023-2024 onwards diverged from earlier years, and to reconcile the cashbook and payment linkage gaps.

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
- In 2024-2025: 268 activities (72 with no cost), Rs 3.00 crore planned, Rs 31.60 lakh spent, 10.5% of the plan.
- In 2025-2026: 169 activities (124 with no cost), Rs 58.60 lakh planned, Rs 11.20 lakh spent, 19.1% of the plan.
- 392 of them (46.0%) have no cost attached.
- 168 of the 852 activities (19.7%) have an administrative approval on file, the 4th most of 16 blocks. The middle value is 104.
   (An activity with no approval on file is not known to be unapproved; the record may simply be missing.)
- 168 activities have a technical approval on file.
- 154 works are marked ongoing, the 5th most of 16 blocks. The middle value is 104.
- 55 works planned in 2022-2023 or earlier are still marked ongoing. Rs 89.63 lakh of their Rs 1.04 crore planned cost has been spent (86.0%).
- 13 works are marked completed, out of 17 in the whole sample.
- 22 works are marked abandoned, with Rs 2.72 lakh planned on them. 21 of them were planned in 2024-2025.
- 129 activities have photo evidence (553 uploads), the 5th most of 16 blocks. The middle value is 83.
- Drinking water: 166 activities, Rs 3.74 crore planned, Rs 60.98 lakh spent.
- Of the planned cost, Rs 92.28 lakh is tied grant (12.1%) and Rs 6.73 crore is untied grant (87.9%).
- Land improvement: 57 activities and Rs 73.95 lakh planned, with nothing spent.
- Poverty allevation programme: 114 activities and Rs 37.09 lakh planned, with nothing spent.
- Sanitation: 118 activities, Rs 52.89 lakh planned, Rs 33.62 lakh spent.
- Its cashbook shows Rs 4.63 crore received and Rs 5.28 crore paid out.
- 33.3% of the payments are linked to a planned activity, the 6th lowest of 16 blocks. The middle value is 46.5%.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- XV Finance Commission: 125 approvals, Rs 1.39 crore sanctioned.
- 5TH STATE FINANCE COMMISSION: 41 approvals, Rs 66.21 lakh sanctioned.
- Approvals on file, by who approved: BDO 91, Sarpanch 72, Engineer 3, all others 2.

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

- used 7 of 8 findings, 415 words, 17 sentences, 24.4 words per sentence, 37 figures, 34% of the handed figures, 2 tries
- **LOST** on 2_numerals_cited. The officer would see the plain stored sentences. What the writer wrote on its last try:
- place facts used (10 of 14): A1, A2, A3, A4, A5, A1, A2, A3, A4, A5

Kalimela and Bheden are, on almost every measure this sample records, close peers — and both plan large relative to what they spend.

The two blocks are similar in scale of activity. Kalimela has 852 planned activities and Bheden 838 — the 5th and 6th most among the 16 blocks compared, against a middle value of 712. Their reported populations are also of similar size: Kalimela 10,681 people and Bheden 9,005.

Where they differ most is in how much of their planning carries a cost. Bheden leaves 466 of its activities (55.6%) with no cost attached, against 392 (46.0%) in Kalimela. Yet despite costing fewer of its activities, Bheden's planned cost — Rs 7.22 crore, the 3rd highest of 16 — sits close to Kalimela's Rs 7.65 crore, the 2nd highest, both well above the middle value of Rs 4.48 crore. In the group of six Gram Panchayats compared here, these two blocks account for Rs 14.87 crore of the Rs 22.92 crore in planned cost, so any questions about planning in this group concentrate on them.

The same pattern holds at the sanction and spending stages. Kalimela has Rs 2.08 crore sanctioned (5th highest of 16) and Bheden Rs 1.76 crore (7th highest), against a middle value of Rs 1.51 crore. Spending is Rs 1.76 crore in Kalimela and Rs 1.62 crore in Bheden — again ranked 5th and 7th of 16, near but above the middle value of Rs 1.40 crore. Nearly all of this is under the general component: Rs 2.07 crore and Rs 1.72 crore respectively.

Because both blocks plan large but spend at these levels, each carries a substantial gap against plan — Rs 5.90 crore in Kalimela and Rs 5.60 crore in Bheden — which together make up most of the Rs 15.24 crore below plan recorded across the six Gram Panchayats. Neither block stands out from the other here; the two sit together at the top of the below-plan totals for this group.

In short, the two blocks look alike: high activity counts, high planned costs, mid-to-high sanctions and spending, and the largest plan-versus-spending shortfalls in their group. The one clear difference is that a larger share of Bheden's activities carries no cost at all. The data cannot say why spending trails plan in either block — whether plans were over-ambitious, work is still in progress, or records need reconciliation — but both blocks merit attention at the next review, particularly on costing of planned activities in Bheden.

What the officer sees instead:

```
This answer is about Kalimela block and Bheden block. For the Gram Panchayats, ask about "Kalimela GP" or "Bheden GP".

Kalimela block
- Kalimela block has 852 planned activities, the 5th most of 16 blocks. The middle value for these 16 is 712.
- 392 of them (46.0%) have no cost attached.
- Its planned cost is Rs 7.65 crore, the 2nd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 2.08 crore has been sanctioned for the activities with an approval on file, the 5th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.76 crore on planned activities, the 5th highest of 16 blocks. The middle value is Rs 1.40 crore.

Bheden block
- Bheden block has 838 planned activities, the 6th most of 16 blocks. The middle value for these 16 is 712.
- 466 of them (55.6%) have no cost attached.
- Its planned cost is Rs 7.22 crore, the 3rd highest of 16 blocks. The middle value is Rs 4.48 crore.
- Rs 1.76 crore has been sanctioned for the activities with an approval on file, the 7th highest of 16 blocks. The middle value is Rs 1.51 crore.
- It spent Rs 1.62 crore on planned activities, the 7th highest of 16 blocks. The middle value is Rs 1.40 crore.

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
