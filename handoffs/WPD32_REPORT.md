# WP-D32 report: Gemma, DeepSeek, Sonnet and Opus as the scoring judge

24 December 2026. Offline test, nothing live changed. The work is in the clone `C:\dev\odisha-d25`, branch `report_tests`, and is not merged or pushed.

## 1. In short

- **Sonnet and Opus put more of the right lines near the top.** In the first 8 lines they have 59 and 58 of the 72 right lines. DeepSeek has 52, code's own order 47 and Gemma 46. The gap is larger than the spread between runs (3 at most). Sonnet and Opus ran only once.
- **We cannot tell Sonnet and Opus apart in this test.** Sonnet costs half as much: USD 0.017 a question, against 0.034. Gemma costs 0.0008 and DeepSeek 0.008.
- **They were also the fastest:** 6 and 8 seconds in the middle, against 16 and 15.
- **On what an answer should open with, no model clearly beats code's order.** Code has 20 of the 24 lead points in its first 5 lines, Opus 21 and Sonnet 19. Gemma and DeepSeek have about 15.
- **Gemma is still best at bringing up unusual insights:** 5 to 6 of the 10 in its first 8 lines. The other three models have 3, and code has none.
- **Sonnet and Opus mostly put the main facts in a better order.** Outside K08 (the question about exceptions), they put about one insight in the first 8 lines for every four questions.
- **The new opening, the new weights and the hidden figures brought no visible gain for Gemma or DeepSeek.**

**Added later the same day:** Muse Glimmer 1.5, Muse Spark Open and Amazon Ergo 1.0. Glimmer does as well as DeepSeek for a quarter of the money. See section 8.

**And Mistral 5 Flash:** as good as Glimmer near the top of the list, better on the smaller insights, but it takes 50 seconds a question instead of 3. See section 9.

One caution: as far as I can tell, both answer keys were written in Claude sessions. A Claude judge may agree with them more easily than another model does. Your own reading of section 5 is the better check.

## 2. Results

Average of the runs. Names and topics come from the key, so only the judge is tested. Seconds are the model's time only.

| | Runs | Right lines, first 3 (of 35) | Right lines, first 8 (of 72) | Right lines, the 25 (of 72) | Must-haves, the 25 (of 64) | Lead points, first 5 (of 24) | Unusual, first 8 (of 10) | Unusual, the 25 (of 10) | Seconds: middle / slowest | USD a question |
|---|---|---|---|---|---|---|---|---|---|---|
| Code's order, no model | 1 | 18 | 47 | 68 | 63 | 20 | 0 | 7 | none | 0 |
| Gemma 4 31B | 3 | 16.3 | 46.3 | 69.3 | 57 | 14.7 | 5.7 | 10 | 16.0 / 23.5 | 0.0008 |
| DeepSeek V4.1 Flash | 3 | 19.7 | 52 | 70 | 63 | 14.7 | 3 | 8.7 | 14.6 / 28.5 | 0.0078 |
| Sonnet 5.6 | 1 | 20 | 59 | 70 | 63 | 19 | 3 | 10 | 6.3 / 7.1 | 0.0174 |
| Opus 5.6 | 1 | 16 | 58 | 72 | 63 | 21 | 3 | 10 | 7.5 / 9.1 | 0.0338 |
| *WP-D26, as it ran* | | | | | | | | | | |
| P1: Gemma picks | 1 | 20 | 43 | 63 | 62 | 19 | 3 | 8 | 3.3 / 4.1 | 0.0006 |
| P2: DeepSeek picks | 1 | 22 | 52 | 64 | 61 | 19 | 3 | 7 | 12.1 / 17.2 | 0.0050 |
| S1: Gemma scores, one call | 3 | 19 | 46.3 | 67.3 | 55.3 | 12.3 | 6.3 | 9.7 | 16.2 / 25.5 | 0.0008 |
| S2: Gemma scores, three calls | 3 | 15.7 | 48.3 | 66.3 | 59.7 | 10 | 5.3 | 8.7 | 7.5 / 12.2 | 0.0010 |
| S3: DeepSeek scores | 3 | 21 | 49.3 | 68.7 | 62.7 | 15.3 | 3 | 8 | 22.6 / 43.6 | 0.0098 |
| S1n: as S1, no figures on insights | 1 | 19 | 50 | 69 | 58 | 14 | 6 | 10 | 14.7 / 25.5 | 0.0009 |
| S3n: as S3, no figures on insights | 1 | 23 | 52 | 69 | 64 | 18 | 3 | 9 | 18.1 / 30.2 | 0.0084 |

- **Right lines** come from the key in `WPD26_what_the_picker_sees.md`. **Must-haves, lead points and unusual insights** are WP-D26's own measures.
- The WP-D26 rows are as they ran: old opening, weights 2, 1 and 1. The judge saw the figures, except in S1n and S3n. **S1n and S3n are the fairest comparison** for Gemma and DeepSeek.
- **Compared with code's order, question by question** (right lines in the first 8, average of the runs): Sonnet is better on 9 questions and equal on 3. Opus is better on 7 and equal on 5. Neither is worse on any. DeepSeek is better on 5 and worse on 2, and Gemma is better on 3 and worse on 5.
- **Gemma's 57 must-haves** are mostly one line again. In K11 (untied funds) five must-haves sit in "Sanctioned money", and Gemma's score for it fell just short of the 25 in all three runs.

## 3. Which gaps are real

Lowest and highest of the three runs:

| | Gemma, 3 runs | DeepSeek, 3 runs | Sonnet, 1 run | Opus, 1 run | Code's order |
|---|---|---|---|---|---|
| Right lines, first 3 | 16 to 17 | 19 to 20 | 20 | 16 | 18 |
| Right lines, first 8 | 45 to 48 | 51 to 53 | 59 | 58 | 47 |
| Right lines, the 25 | 68 to 70 | 69 to 71 | 70 | 72 | 68 |
| Must-haves, the 25 | 57, all three | 62 to 64 | 63 | 63 | 63 |
| Lead points, first 5 | 14 to 15 | 14 to 15 | 19 | 21 | 20 |
| Unusual, first 8 | 5 to 6 | 3, all three | 3 | 3 | 0 |
| Unusual, the 25 | 10, all three | 8 to 9 | 10 | 10 | 7 |

- **Real by the brief's rule:** Sonnet and Opus above the others on right lines in the first 8, and above Gemma and DeepSeek on lead points. Gemma above the rest on unusual insights in the first 8, and below the rest on must-haves.
- **Less sure than it looks:** the lead points. DeepSeek's runs differ by 1 here, but in WP-D26 they went from 13 to 18.
- **Not clear:** the first 3 lines. Sonnet has 20 and Opus 16, but each ran once, and Opus missed all three on one question (K08).
- **No real difference:** the 25 lines as a whole. All four models, and code's order, bring nearly all the right lines.

**The weights.** I added up the same replies with the old weights too. For Gemma the new weights are worse in the first 8: 46.3 right lines against 49.7, and lower in each of the three runs. For the other three models the first 8 change by less than one line.

## 4. How the models scored

For each question, out of 64 lines on average:

| | Gemma | DeepSeek | Sonnet | Opus |
|---|---|---|---|---|
| Dropped for ANSWERS | 8.6 | 10.4 | 24.3 | 15.3 |
| Dropped for MATTERS | 3.3 | 4.0 | 12.5 | 5.6 |
| Lines the model called a repeat | 1.7 | 1.2 | 8.2 | 8.7 |
| Left out as a repeat | 0.6 | 0.4 | 1.8 | 4.3 |
| Lines with a 9 or 10 on any score | 15.8 | 6.1 | 4.3 | 5.8 |
| … on ANSWERS / MATTERS / UNUSUAL | 13.2 / 2.6 / 3.5 | 5.1 / 1.8 / 1.8 | 3.8 / 1.7 / 0.7 | 4.4 / 2.6 / 1.7 |
| Lines sharing the total of the 25th | 9.1 | 10.1 | 3.2 | 3.5 |
| Points for the writer (fewest) | 24.9 (22) | 25.0 (24) | 22.2 (15) | 24.6 (20) |
| Replies that failed, or needed a second try | 0 | 0 | 0 | 0 |

- **Sonnet is the strictest.** It drops more than half the lines, so 6 of its 12 questions have fewer than 25 points.
- **Sonnet and Opus are better at finding repeats.** I read the insights they left out for this. Of Sonnet's 22, 2 were wrong and 5 doubtful. Of Opus's 50, 1 was wrong and about 9 doubtful. This is one reader's view.
- **Sonnet and Opus hardly thought before answering.** The setting was "low", as in the brief, and the model decides how much to use. Sonnet used 51 tokens on average and Opus none. DeepSeek used 5,512. So this is a test of Sonnet and Opus almost without thinking.

## 5. The first ten lines, side by side

The three numbers are ANSWERS / MATTERS / UNUSUAL. The number in square brackets is the line's place in the list, which is code's order. Gemma and DeepSeek are shown in their first run. The judges read the insight lines without the amounts and counts; the writer gets them as printed here.

### K02. What should I know about Kalimela?

| | Gemma | DeepSeek | Sonnet | Opus |
|---|---|---|---|---|
| 1 | Missing records [5]<br>**9 / 10 / 8** | Stage of work [4]<br>**9 / 8 / 9** | Stage of work [4]<br>**10 / 10 / 9** | Stage of work [4]<br>**10 / 9 / 9** |
| 2 | Shortfall [3]<br>**9 / 9 / 7** | Shortfall [3]<br>**9 / 9 / 7** | Shortfall [3]<br>**10 / 10 / 7** | Shortfall [3]<br>**10 / 9 / 8** |
| 3 | Stage of work [4]<br>**8 / 8 / 9** | Missing records [5]<br>**9 / 9 / 6** | Planned cost [1]<br>**9 / 8 / 7** | Missing records [5]<br>**9 / 9 / 5** |
| 4 | Works completed by GP [16]<br>**8 / 7 / 9** | Planned cost [1]<br>**8 / 8 / 7** | Missing records [5]<br>**9 / 9 / 5** | Planned cost [1]<br>**9 / 7 / 7** |
| 5 | Planned cost [1]<br>**8 / 7 / 6** | Number of activities [6]<br>**8 / 7 / 8** | Number of activities [6]<br>**8 / 6 / 7** | Spending [2]<br>**9 / 7 / 7** |
| 6 | Spending [2]<br>**8 / 6 / 4** | Spending [2]<br>**8 / 7 / 6** | Spending [2]<br>**8 / 6 / 6** | Planned untied grants [9]<br>**8 / 7 / 7** |
| 7 | Number of activities [6]<br>**7 / 6 / 6** | Planned untied grants [9]<br>**7 / 7 / 6** | Planned untied grants [9]<br>**7 / 7 / 6** | Number of activities [6]<br>**8 / 6 / 7** |
| 8 | Planned cost by sector, in Kalimela GP [45]<br>**7 / 6 / 4** | Works completed by GP [16]<br>**7 / 6 / 7** | Sanctioned money [7]<br>**8 / 6 / 4** | Sanctioned money [7]<br>**8 / 6 / 4** |
| 9 | Planned cost by theme, in Kalimela GP [46]<br>**7 / 6 / 4** | Sanctioned money [7]<br>**7 / 6 / 5** | Works with a photo [12]<br>**7 / 6 / 5** | Works with a photo [12]<br>**7 / 6 / 5** |
| 10 | Planned untied grants [9]<br>**6 / 6 / 6** | Photos uploaded [13]<br>**6 / 5 / 6** | Planned tied grants [8]<br>**6 / 5 / 4** | Planned tied grants [8]<br>**7 / 6 / 4** |

The lines in full, as the writer gets them:

- [1] Planned cost: Rs 7.65 crore, 10% of the total for all GPs together, 2nd largest of 20 GPs. Maintenance works: 26% of it, with 8% of the activities.
- [2] Spending: Rs 1.76 crore, out of Rs 7.65 crore planned cost, 2nd largest of 20 GPs. Work for the general category: 61% of it, with 11% of the activities.
- [3] Shortfall: Rs 5.90 crore below plan; 23% of the plan is spent, 5th lowest of 20 GPs (33% across all GPs). Drinking water: 53% of it, with 19% of the activities.
- [4] Stage of work: most are approved, not started (77%). Completed: 13 (2%, the highest of 20 GPs); that is 13 of the 17 in all GPs together, with 7% of the activities.
- [5] Missing records: 684 of 852 activities (80%) have no sanction record, 9th lowest of 20 GPs; they hold 94% of the shortfall.
- [6] Number of activities: 852 activities, 7% of the total for all GPs together, 2nd largest of 20 GPs. Work for SC households: 11% of them, against 1% across all GPs.
- [7] Sanctioned money: Rs 2.08 crore; 85% of it is spent, 7th lowest of 19 GPs (83% across all GPs). 2020-2021: 21% of it, with 11% of the activities with a figure.
- [8] Planned tied grants: Rs 92.3 lakh, 5% of the total for all GPs together, 7th largest of 20 GPs. Sanitation: 50% of it, with 14% of the activities.
- [9] Planned untied grants: Rs 6.73 crore, 11% of the total for all GPs together, 2nd largest of 20 GPs. Public works: over 99% of it, with 82% of the activities.
- [12] Works with a photo: 116 of 154 ongoing works (75%), 6th lowest of 20 GPs (78% across all GPs). Fund component Tied Grant: 61% of it, with 49% of the ongoing works.
- [13] Photos uploaded: 553, 7% of the total for all GPs together, 2nd largest of 20 GPs. 2022-2023: 20% of it, with 3% of the activities.
- [16] Works completed by GP: in 4 of 6 years Kalimela GP (13, 76% in all) is largest.
- [45] Planned cost by sector, in Kalimela GP: in 3 of 4 groups the work is for Drinking water (Rs 3.74 crore, 49% in all) is largest.
- [46] Planned cost by theme, in Kalimela GP: in 3 of 4 groups the work is for Theme 4 - Water Sufficient Village (Rs 3.99 crore, 52% in all) is largest.

### K05. How is Khordha district doing overall?

| | Gemma | DeepSeek | Sonnet | Opus |
|---|---|---|---|---|
| 1 | Missing records [5]<br>**8 / 10 / 9** | Shortfall [3]<br>**9 / 8 / 9** | Shortfall [3]<br>**10 / 9 / 9** | Shortfall [3]<br>**10 / 9 / 9** |
| 2 | Shortfall [3]<br>**8 / 9 / 9** | Missing records [5]<br>**8 / 9 / 8** | Stage of work [4]<br>**9 / 8 / 7** | Stage of work [4]<br>**10 / 9 / 9** |
| 3 | Works abandoned by type of work [25]<br>**7 / 8 / 8** | Stage of work [4]<br>**8 / 8 / 8** | Missing records [5]<br>**7 / 8 / 9** | Missing records [5]<br>**9 / 9 / 8** |
| 4 | Stage of work [4]<br>**7 / 7 / 9** | Trainees [14]<br>**6 / 7 / 9** | Spending [2]<br>**9 / 7 / 5** | Spending [2]<br>**9 / 7 / 5** |
| 5 | Expected beneficiaries by stage [30]<br>**7 / 7 / 8** | Expected beneficiaries [15]<br>**6 / 7 / 8** | Planned cost [1]<br>**8 / 6 / 4** | Planned cost [1]<br>**9 / 7 / 4** |
| 6 | Expected beneficiaries by stage, within 2025-2026 [37]<br>**7 / 7 / 8** | Photos uploaded [13]<br>**5 / 7 / 9** | Sanctioned money [7]<br>**8 / 6 / 4** | Photos uploaded [13]<br>**6 / 7 / 9** |
| 7 | Works ongoing by sector, within new works [16]<br>**7 / 6 / 7** | Spending [2]<br>**7 / 6 / 4** | Number of activities [6]<br>**7 / 5 / 6** | Number of activities [6]<br>**8 / 6 / 5** |
| 8 | Spending by sector [17]<br>**7 / 6 / 7** | Sanctioned money [7]<br>**7 / 5 / 4** | Photos uploaded [13]<br>**6 / 5 / 8** | Trainees [14]<br>**6 / 6 / 9** |
| 9 | Planned untied grants by stage, within work for everyone [22]<br>**6 / 6 / 8** | Spending by district, within GPs of 5,000 to 10,000 people [19]<br>**5 / 5 / 8** | Planned tied grants [8]<br>**6 / 6 / 5** | Expected beneficiaries [15]<br>**6 / 7 / 7** |
| 10 | Works ongoing by theme, within XV Finance Commission [57]<br>**6 / 5 / 7** | Works ongoing by district, within GPs with no common service centre [21]<br>**5 / 5 / 8** | Planned untied grants [9]<br>**6 / 5 / 4** | Sanctioned money [7]<br>**8 / 6 / 4** |

The lines in full, as the writer gets them:

- [1] Planned cost: Rs 5.95 crore, 8% of the total for all GPs together, 5th largest of 9 districts. Work for the general category: 51% of it, with 16% of the activities.
- [2] Spending: Rs 3.33 crore, out of Rs 5.95 crore planned cost, 3rd largest of 9 districts. Roads: 26% of it, with 6% of the activities.
- [3] Shortfall: Rs 2.63 crore below plan; 56% of the plan is spent, the highest of 9 districts (33% across all GPs). Maintenance works: 52% of it, with 16% of the activities.
- [4] Stage of work: most are approved, not started (71%). Ongoing: 353 (27%, the highest of 9 districts); that is 353 of the 2,110 in all GPs together, with 10% of the activities.
- [5] Missing records: 961 of 1,316 activities (73%) have no sanction record, the lowest of 9 districts; they hold 72% of the shortfall.
- [6] Number of activities: 1,316 activities, 10% of the total for all GPs together, 4th largest of 9 districts. Public works: 89% of them, against 74% across all GPs.
- [7] Sanctioned money: Rs 4.06 crore; 82% of it is spent, 4th lowest of 9 districts (83% across all GPs). Untied grants: 58% of it, with 45% of the activities with a figure.
- [8] Planned tied grants: Rs 2.13 crore, 12% of the total for all GPs together, 3rd largest of 9 districts. Drinking water: 46% of it, with 8% of the activities.
- [9] Planned untied grants: Rs 3.82 crore, 6% of the total for all GPs together, 5th largest of 9 districts. Theme 6 - Self-sufficient Infrastructure in Village: 64% of it, with 47% of the activities.
- [13] Photos uploaded: 4,154, 50% of the total for all GPs together, the largest of 9 districts. Asset type Household Sanitation: 84% of it, with 9% of the activities.
- [14] Trainees: 510, under 1% of the total for all GPs together, the smallest of 9 districts. 2025-2026: 72% of it, with 43% of the activities with a figure.
- [15] Expected beneficiaries: 22,201, 11% of the total for all GPs together, 2nd largest of 9 districts. Barimunda GP: 93% of it, with 10% of the activities with a figure.
- [16] Works ongoing by sector, within new works: in 7 of 9 districts Drinking water and Sanitation are the top two; in Khordha district, Sanitation (110, 53%) and Roads (55, 26%) instead.
- [17] Spending by sector: in 5 of 9 districts Drinking water and Sanitation are the top two; in Khordha district, Roads (Rs 85.4 lakh, 26%) and Drinking water (Rs 76.0 lakh, 23%) instead.
- [19] Spending by district, within GPs of 5,000 to 10,000 people: in 5 of 6 years Khordha district (Rs 1.49 crore, 14% in all) is smallest.
- [21] Works ongoing by district, within GPs with no common service centre: in 5 of 6 years Khordha district (353, 38% in all) is largest.
- [22] Planned untied grants by stage, within work for everyone: in 9 of 16 blocks approved, not started is largest; in Khordha district, ongoing (Rs 1.11 crore, 59%) instead.
- [25] Works abandoned by type of work: in 9 of 16 blocks new works is largest; in Khordha district, maintenance works (14, 67%) instead.
- [30] Expected beneficiaries by stage: in 5 of 9 districts approved, not started and ongoing are the top two; in Khordha district, approved, not started (21,494, 97%) and abandoned (575, 3%) instead.
- [37] Expected beneficiaries by stage, within 2025-2026: in 5 of 9 districts approved, not started is largest; in Khordha district, abandoned (575, 64%) instead.
- [57] Works ongoing by theme, within XV Finance Commission: in 5 of 9 districts Theme 4 - Water Sufficient Village and Theme 5 - Clean and Green Village are the top two; in Khordha district, Theme 5 - Clean and Green Village (146, 54%) and Theme 6 - Self-sufficient Infrastructure in Village (64, 24%) instead.

### K08. Is Lahunipara block an exception to anything?

| | Gemma | DeepSeek | Sonnet | Opus |
|---|---|---|---|---|
| 1 | Number of activities by type of work [16]<br>**8 / 6 / 8** | Number of activities by type of work [16]<br>**9 / 6 / 9** | Number of activities by type of work [16]<br>**9 / 6 / 8** | Planned cost [1]<br>**9 / 7 / 9** |
| 2 | Missing records [5]<br>**7 / 8 / 6** | Planned untied grants by stage, within work for everyone [18]<br>**9 / 6 / 9** | Number of activities by theme [17]<br>**9 / 6 / 8** | Works with a photo [12]<br>**8 / 8 / 8** |
| 3 | Number of activities by theme [17]<br>**8 / 5 / 8** | Planned tied grants by sector, within approved, not started [20]<br>**9 / 6 / 9** | Works with a photo [12]<br>**8 / 7 / 8** | Planned untied grants [9]<br>**8 / 7 / 9** |
| 4 | Planned untied grants by stage, within work for everyone [18]<br>**8 / 5 / 8** | Planned tied grants by theme, within approved, not started [21]<br>**9 / 6 / 9** | Planned cost [1]<br>**8 / 5 / 9** | Number of activities by theme [17]<br>**9 / 6 / 8** |
| 5 | Planned cost by type of work, within Asset type not recorded [19]<br>**8 / 4 / 8** | Spending by theme, within 2023-2024 [25]<br>**9 / 6 / 9** | Spending [2]<br>**7 / 6 / 8** | Number of activities [6]<br>**8 / 7 / 8** |
| 6 | Planned tied grants by sector, within approved, not started [20]<br>**8 / 4 / 8** | Planned cost by asset type, within approved, not started [28]<br>**9 / 6 / 9** | Planned cost by asset type, within approved, not started [28]<br>**8 / 5 / 7** | Number of activities by type of work [16]<br>**9 / 6 / 7** |
| 7 | Planned tied grants by theme, within approved, not started [21]<br>**8 / 4 / 8** | Number of activities by theme [17]<br>**9 / 5 / 9** | Sanctioned money [7]<br>**7 / 5 / 8** | Planned tied grants [8]<br>**8 / 6 / 9** |
| 8 | Works ongoing by asset type, within Theme 4 - Water Sufficient Village [24]<br>**8 / 4 / 8** | Planned cost by type of work, within Asset type not recorded [19]<br>**9 / 5 / 9** | Planned untied grants by stage, within work for everyone [18]<br>**8 / 4 / 7** | Planned untied grants by stage, within work for everyone [18]<br>**8 / 6 / 7** |
| 9 | Spending by theme, within 2023-2024 [25]<br>**8 / 4 / 8** | Works ongoing by asset type, within Theme 4 - Water Sufficient Village [24]<br>**9 / 5 / 9** | Number of activities [6]<br>**7 / 5 / 7** | Planned tied grants by sector, within approved, not started [20]<br>**8 / 6 / 7** |
| 10 | Planned cost by asset type, within approved, not started [28]<br>**8 / 4 / 8** | Number of activities by asset type, within Maintenance of community system [26]<br>**9 / 5 / 9** | Planned tied grants [8]<br>**7 / 4 / 8** | Planned cost by asset type, within approved, not started [28]<br>**8 / 6 / 7** |

The lines in full, as the writer gets them:

- [1] Planned cost: Rs 1.66 crore, 2% of the total for all GPs together, the smallest of 16 blocks. Untied grants: 41% of it, with 8% of the activities.
- [2] Spending: Rs 75.1 lakh, out of Rs 1.66 crore planned cost, 2nd smallest of 16 blocks. Theme 6 - Self-sufficient Infrastructure in Village: 43% of it, with 19% of the activities.
- [5] Missing records: 488 of 582 activities (84%) have no sanction record, 8th highest of 16 blocks; they hold 73% of the shortfall.
- [6] Number of activities: 582 activities, 5% of the total for all GPs together, 6th smallest of 16 blocks. Poverty allevation programme: 41% of them, against 13% across all GPs.
- [7] Sanctioned money: Rs 99.9 lakh; 75% of it is spent, 3rd lowest of 15 blocks (83% across all GPs). Asset type Roads, Bridges & Culverts: 24% of it, with 11% of the activities with a figure.
- [8] Planned tied grants: Rs 61.5 lakh, 3% of the total for all GPs together, the smallest of 16 blocks. Drinking water: 58% of it, with 7% of the activities.
- [9] Planned untied grants: Rs 1.04 crore, 2% of the total for all GPs together, the smallest of 16 blocks. Public works: over 99% of it, with 51% of the activities.
- [12] Works with a photo: 53 of 92 ongoing works (58%), 3rd lowest of 16 blocks (78% across all GPs). Works sanctioned by Sarpanch: 81% of it, with 71% of the ongoing works.
- [16] Number of activities by type of work: in 14 of 16 blocks maintenance works and new works are the top two; in Lahunipara block, new works (530, 91%) and Work type not recorded (37, 6%) instead.
- [17] Number of activities by theme: in 11 of 16 blocks Theme 6 - Self-sufficient Infrastructure in Village is largest; in Lahunipara block, Theme 8 - Village with Good Governance (246, 42%) instead.
- [18] Planned untied grants by stage, within work for everyone: in 9 of 16 blocks approved, not started is largest; in Lahunipara block, ongoing (Rs 27.2 lakh, 62%) instead.
- [19] Planned cost by type of work, within Asset type not recorded: in 12 of 16 blocks maintenance works is largest; in Lahunipara block, Work type not recorded (Rs 13.8 lakh, 79%) instead.
- [20] Planned tied grants by sector, within approved, not started: in 12 of 20 GPs Sanitation is largest; in Lahunipara block, Drinking water (Rs 16.4 lakh, 62%) instead.
- [21] Planned tied grants by theme, within approved, not started: in 12 of 20 GPs Theme 5 - Clean and Green Village is largest; in Lahunipara block, Theme 4 - Water Sufficient Village (Rs 16.4 lakh, 62%) instead.
- [24] Works ongoing by asset type, within Theme 4 - Water Sufficient Village: in 14 of 20 GPs asset type Drinking water supply structure and asset type Water Sources & Structures are the top two; in Lahunipara block, asset type Grey water management (10, 48%) and asset type Water Sources & Structures (5, 24%) instead.
- [25] Spending by theme, within 2023-2024: in 9 of 16 blocks Theme 4 - Water Sufficient Village and Theme 6 - Self-sufficient Infrastructure in Village are the top two; in Lahunipara block, Theme 6 - Self-sufficient Infrastructure in Village (Rs 10.8 lakh, 71%) and Theme 5 - Clean and Green Village (Rs 3.5 lakh, 23%) instead.
- [26] Number of activities by asset type, within Maintenance of community system: in 13 of 16 blocks asset type Buildings and Asset type not recorded are the top two; in Lahunipara block, Asset type not recorded (11, 35%) and asset type Recreational Facilities (8, 26%) instead.
- [28] Planned cost by asset type, within approved, not started: in 9 of 16 blocks Asset type not recorded is largest; in Lahunipara block, asset type Water Sources & Structures (Rs 12.4 lakh, 23%) instead.

**What I noticed**

- **Gemma gives small things high scores.** In K05 it puts 14 abandoned maintenance works third, with 8 for MATTERS. The figure was hidden this time, but in WP-D26 Gemma saw it and still gave 8 for MATTERS. The other three leave this line out of their first ten.
- **Gemma calls ordinary things unusual.** In K02, "9th lowest of 20 GPs" is the middle of the list. Gemma gives it 8 for UNUSUAL, DeepSeek 6, Sonnet and Opus 5.
- **Many equal scores.** In K08, DeepSeek gives its first six lines the same 9 / 6 / 9, and Gemma gives six of its first ten 8 / 4 / 8. List order then decides. Sonnet and Opus separate the lines better.
- **K08 is a matter of taste.** Opus opens with "smallest of 16 blocks" facts, and the key wanted insights there.

## 6. What is not certain

1. **Sonnet and Opus ran once.** Two more runs of each would cost about USD 1.23. That fits the approved USD 3.00, but the brief asks for one run, so I did not do it.
2. **The 12 questions are the ones used in WP-D26,** and six of them were used to try out prompt changes there.
3. **The keys may lean towards Claude** (section 1).
4. **I did not test more thinking.** It could change Sonnet and Opus, and would make them slower and dearer.
5. **Nobody has read written answers yet.** A better order of lines is not yet a better answer. That is Part 3.

## 7. Cost, checks and choices

**Cost: USD 0.92 of the USD 3.00.** All calls in the brief were made.

| | Calls | USD | Paid from |
|---|---|---|---|
| Gemma | 36 | 0.029 | OpenRouter balance |
| DeepSeek | 36 | 0.282 | OpenRouter balance |
| Sonnet | 12 | 0.209 | your Anthropic key |
| Opus | 12 | 0.405 | your Anthropic key |

- The OpenRouter balance fell by USD 0.31, which matches. USD 11.64 is left. I cannot see the balance of the Anthropic account.
- The first Sonnet call was checked before the second: the program counted USD 0.0199, the same as the tokens at the list price.
- After the pilot I expected USD 0.61 for Sonnet and Opus together. It came to 0.61. This is under the brief's estimate because they hardly thought.

**Checks**

- The reading step's prompt is the same, byte for byte, before and after, for all 12 questions. In the judge's prompt only the first sentence and the figures on insight lines changed.
- The WP-D26 set-ups still send exactly what they sent then.
- I counted the main table a second time from the raw replies, with separate code. All 96 choices of lines and all totals agree.
- 154 picker tests pass (24 new), and all 341 existing tests. Gates are 52 of 54, with the same two known reds as before.

**Different from the brief**

- **The reply's shape.** Anthropic refused the shape that pins each line's number (that request cost nothing). Sonnet and Opus used the simpler shape, like DeepSeek. Every reply was complete.

**My own choices**

- The new sentence is a setting of its own, `judge_opening`. Code puts it in the place of the background's first sentence, which ends at the first full stop. The background text itself is untouched.
- `insight_figures` is replaced by `writer_figures` (on) and `judge_figures` (off).
- The new weights are in `picker.yaml`. The program's own defaults are still 2, 1 and 1, so that the existing tests stay as they were. A new deployment that leaves the weights out gets those.
- Sonnet and Opus were pinned to Anthropic's own host, as in WP-D29, with room for 16,000 tokens.
- The three pilot replies count as the run's answers for K02, K05 and K08. The request was the same.
- When a host refuses a request, the program now shows the host's words.
- The right-lines key is held as line numbers in `local_only/`, not in the keys file. I checked each number against the key's description. The numbers fit today's lists only, so WP-D31 will make them out of date.

## 8. Added later on 24 December: Muse Glimmer 1.5, Amazon Ergo 1.0 and Muse Spark Open

You asked for three more models on the same test: the same 12 questions, prompt, weights and hidden figures. Before paying for anything I checked that each would get exactly Gemma's prompt, byte for byte, on all 12 questions. The merge of the new step before the judge did not change these 12 lists, so the results belong in the same table.

### In short

- **Muse Glimmer does as well as DeepSeek, for a quarter of the money and in about a fifth of the time.** It has 51.7 right lines in the first 8 (DeepSeek 52), costs USD 0.002 a question and takes 3 seconds. It is below Sonnet and Opus (59 and 58).
- **Muse Spark Open is a little higher in the first 8 (54), but it ran once and costs four times as much as Glimmer.** It scores coarsely, so on some questions code's order decides more than the model does.
- **Amazon Ergo was stopped after its three pilot questions.** It ignores "low" and thinks for about 25,600 tokens on each question. That makes it the dearest (USD 0.089 a question) and the slowest (about a minute). On those three questions it had fewer right lines in the first 8 than every other model but Gemma. Three questions say little, though.
- **Sonnet and Opus are still best at putting the right lines near the top.** Among the cheap models, Glimmer looks like the best value. Gemma is still better at bringing up unusual insights.

### Results

| | Runs | Right lines, first 3 (of 35) | Right lines, first 8 (of 72) | Right lines, the 25 (of 72) | Must-haves, the 25 (of 64) | Lead points, first 5 (of 24) | Unusual, first 8 (of 10) | Unusual, the 25 (of 10) | Seconds: middle / slowest | USD a question | Thinking tokens a question |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Code's order, no model | 1 | 18 | 47 | 68 | 63 | 20 | 0 | 7 | none | 0 | none |
| Gemma 4 31B | 3 | 16.3 | 46.3 | 69.3 | 57 | 14.7 | 5.7 | 10 | 16.0 / 23.5 | 0.0008 | 0 |
| DeepSeek V4.1 Flash | 3 | 19.7 | 52 | 70 | 63 | 14.7 | 3 | 8.7 | 14.6 / 28.5 | 0.0078 | 5,512 |
| Sonnet 5.6 | 1 | 20 | 59 | 70 | 63 | 19 | 3 | 10 | 6.3 / 7.1 | 0.0174 | 51 |
| Opus 5.6 | 1 | 16 | 58 | 72 | 63 | 21 | 3 | 10 | 7.5 / 9.1 | 0.0338 | 0 |
| **Muse Glimmer 1.5** | 3 | 18.3 | 51.7 | 69.3 | 63 | 14 | 3 | 8 | 3.2 / 4.6 | 0.0020 | 414 |
| **Muse Spark Open** | 1 | 18 | 54 | 70 | 60 | 17 | 4 | 8 | 3.3 / 4.9 | 0.0081 | 0 |

Ergo cannot go in that table, because it answered only K02, K05 and K08. The same three questions for everyone:

| | Right lines, first 3 (of 8) | Right lines, first 8 (of 18) | Right lines, the 25 (of 18) | Must-haves, the 25 (of 17) | Lead points, first 5 (of 6) | Unusual, first 8 (of 4) | Unusual, the 25 (of 4) |
|---|---|---|---|---|---|---|---|
| Code's order, no model | 4 | 12 | 17 | 17 | 5 | 0 | 3 |
| Gemma 4 31B, average of 3 runs | 3.3 | 10 | 17.7 | 17 | 4 | 3.3 | 4 |
| DeepSeek V4.1 Flash, average of 3 runs | 4.3 | 12.3 | 17.3 | 16.7 | 4 | 2 | 3.7 |
| Sonnet 5.6 | 5 | 15 | 17 | 17 | 6 | 2 | 4 |
| Opus 5.6 | 3 | 14 | 18 | 17 | 6 | 2 | 4 |
| **Muse Glimmer 1.5**, average of 3 runs | 4 | 12.7 | 17 | 16.7 | 4 | 2 | 3 |
| **Muse Spark Open** | 3 | 13 | 18 | 17 | 6 | 2 | 3 |
| **Amazon Ergo 1.0** | 3 | 12 | 18 | 17 | 4 | 0 | 4 |

**Glimmer's three runs** are close to each other: right lines in the first 3, 18 to 19; in the first 8, 51 to 52; in the 25, 69 to 70; must-haves 63 in all three; lead points 13 to 15; unusual 3 and 8 in all three. Two runs share 87% to 93% of their 25 lines, about the same as Gemma (92% to 94%) and DeepSeek (85% to 90%).

**Which gaps are real** (larger than the spread between runs):

- Glimmer above Gemma on right lines in the first 8 (51 to 52 against 45 to 48) and on must-haves (63 against 57). Gemma above Glimmer on unusual insights in the first 8 (5 to 6 against 3).
- Glimmer and DeepSeek: no real difference on any measure of the first 8 or the 25. DeepSeek is about one line ahead in the first 3.
- Glimmer below Sonnet and Opus: on average by 6 to 7 right lines in the first 8, and by 5 to 7 lead points.
- Spark Open below Sonnet and Opus, by 4 to 5 right lines in the first 8.
- Spark Open against Glimmer and DeepSeek: 2 lines in the first 8. That is not clear from one run.
- Against code's order, question by question, on right lines in the first 8: Glimmer is better on 5, equal on 7 and worse on none. Spark Open is better on 6, equal on 5 and worse on 1.

**Lines shared in the 25,** on average: Glimmer has 85% in common with DeepSeek, 81% with Opus, 80% with Gemma, 79% with code's order and 75% with Sonnet. Spark Open has 71% to 79% in common with each of the others.

**The weights.** With the old weights (2, 1, 1) Glimmer has 51 right lines in the first 8 and Spark Open 54, so nothing changes.

### How they scored

For each question, out of 64 lines on average (60 for Ergo's three):

| | Glimmer | Spark Open | Ergo, 3 questions |
|---|---|---|---|
| Dropped for ANSWERS | 10.9 | 10.9 | 0 |
| Dropped for MATTERS | 3.8 | 12.3 | 9.3 |
| Lines left after the drops: lowest / middle | 16 / 45 | 13 / 33 | 37 / 48 |
| Lines the model called a repeat | 1.9 | 1.5 | 3.3 |
| Left out as a repeat | 0.6 | 0.3 | 3.0 |
| Lines with a 9 or 10 on any score | 6.1 | 9.8 | 13.7 |
| … on ANSWERS / MATTERS / UNUSUAL | 4.6 / 2.0 / 1.6 | 8.2 / 2.4 / 1.8 | 10.3 / 2.7 / 5.7 |
| Points for the writer (fewest) | 24.4 (16) | 23.6 (13) | 25 (25) |
| Questions with fewer than 25 points | 5 of 36 | 2 of 12 | 0 of 3 |
| Replies that failed, were cut off or were asked again | 0 | 0 | 0 |

- **Spark Open uses mostly 1, 3 and 6.** These are eight in ten of all its scores. So many lines end on the same total: in K04, 60 of 79 lines tie with the 25th. Code's order then picks among them.
- **Spark Open's 60 must-haves** come from one line, as with Gemma: "Sanctioned money" in K11 (untied funds), which counts for four.
- **Lines left after the drops, for comparison** (lowest / middle): Gemma 22 / 48.5, DeepSeek 24 / 39, Sonnet 15 / 26.5, Opus 20 / 41.5.
- **Thinking.** All three were asked for "low". Spark Open did not think at all, as in WP-D28. Glimmer used 64 to 1,529 tokens. Ergo used 22,761 to 28,452.

### Insights among the first 8 lines, by question

| | K01 | K02 | K03 | K04 | K05 | K06 | K07 | K08 | K09 | K10 | K11 | K12 | Average | Without K08 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Code's order, no model | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gemma 4 31B | 1 | 2 | 0.3 | 0 | 5 | 5 | 3.3 | 7 | 1.7 | 0 | 3.3 | 0 | 2.4 | 2 |
| DeepSeek V4.1 Flash | 1 | 0.3 | 0 | 0 | 0.3 | 1.7 | 1 | 8 | 0 | 0.3 | 0 | 0 | 1.1 | 0.4 |
| Sonnet 5.6 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 4 | 0 | 0 | 0 | 0 | 0.6 | 0.3 |
| Opus 5.6 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 0.5 | 0.3 |
| **Muse Glimmer 1.5** | 1 | 0.7 | 0 | 0 | 0 | 2.3 | 1.3 | 6.7 | 0 | 0 | 1 | 0 | 1.1 | 0.6 |
| **Muse Spark Open** | 0 | 1 | 0 | 0 | 0 | 2 | 3 | 5 | 1 | 0 | 0 | 0 | 1 | 0.6 |
| **Amazon Ergo 1.0** |  | 0 |  |  | 0 |  |  | 3 |  |  |  |  | 1 | 0 |

K08 is the question about exceptions, where insights belong at the top. For models with three runs the numbers are averages.

### The first ten lines

Numbers as in section 5: ANSWERS / MATTERS / UNUSUAL, and the line's place in the list in square brackets. Glimmer is shown in its first run.

#### K02. What should I know about Kalimela?

| | Glimmer | Spark Open | Ergo |
|---|---|---|---|
| 1 | Shortfall [3]<br>**9 / 9 / 8** | Stage of work [4]<br>**9 / 9 / 10** | Stage of work [4]<br>**10 / 9 / 10** |
| 2 | Missing records [5]<br>**9 / 9 / 6** | Planned cost [1]<br>**9 / 9 / 8** | Shortfall [3]<br>**10 / 10 / 8** |
| 3 | Stage of work [4]<br>**8 / 7 / 9** | Spending [2]<br>**9 / 8 / 8** | Missing records [5]<br>**10 / 10 / 6** |
| 4 | Number of activities [6]<br>**8 / 7 / 9** | Shortfall [3]<br>**9 / 9 / 6** | Planned cost [1]<br>**9 / 8 / 8** |
| 5 | Planned untied grants [9]<br>**8 / 8 / 7** | Missing records [5]<br>**9 / 9 / 3** | Planned untied grants [9]<br>**9 / 8 / 8** |
| 6 | Planned cost [1]<br>**8 / 7 / 7** | Number of activities [6]<br>**6 / 6 / 8** | Spending [2]<br>**9 / 7 / 6** |
| 7 | Spending [2]<br>**8 / 7 / 7** | Planned untied grants [9]<br>**6 / 6 / 8** | Number of activities [6]<br>**8 / 6 / 9** |
| 8 | Sanctioned money [7]<br>**7 / 6 / 5** | Expected beneficiaries by stage, within works with a cost [22]<br>**6 / 6 / 6** | Planned tied grants [8]<br>**8 / 6 / 6** |
| 9 | Photos uploaded [13]<br>**6 / 6 / 7** | Sanctioned money [7]<br>**6 / 6 / 3** | Works with a photo [12]<br>**8 / 6 / 4** |
| 10 | Works completed by GP [16]<br>**6 / 6 / 7** | Works ongoing by type of work [20]<br>**6 / 3 / 6** | Photos uploaded [13]<br>**7 / 5 / 7** |

Lines not yet quoted in section 5 (the others are there in full):

- [20] Works ongoing by type of work: in 12 of 16 blocks maintenance works and new works are the top two; in Kalimela GP, new works (118, 77%) and Work type not recorded (24, 16%) instead.
- [22] Expected beneficiaries by stage, within works with a cost: in 6 of 9 districts approved, not started is largest; in Kalimela GP, ongoing (2,155, 87%) instead.

#### K05. How is Khordha district doing overall?

| | Glimmer | Spark Open | Ergo |
|---|---|---|---|
| 1 | Shortfall [3]<br>**9 / 9 / 9** | Shortfall [3]<br>**9 / 8 / 9** | Shortfall [3]<br>**10 / 9 / 10** |
| 2 | Missing records [5]<br>**8 / 8 / 7** | Missing records [5]<br>**9 / 8 / 9** | Stage of work [4]<br>**9 / 9 / 9** |
| 3 | Stage of work [4]<br>**8 / 7 / 8** | Stage of work [4]<br>**9 / 7 / 9** | Missing records [5]<br>**9 / 9 / 9** |
| 4 | Photos uploaded [13]<br>**7 / 7 / 8** | Spending [2]<br>**9 / 7 / 4** | Spending [2]<br>**9 / 7 / 6** |
| 5 | Spending [2]<br>**8 / 7 / 5** | Planned cost [1]<br>**9 / 6 / 3** | Photos uploaded [13]<br>**7 / 6 / 10** |
| 6 | Expected beneficiaries [15]<br>**7 / 7 / 7** | Sanctioned money [7]<br>**9 / 6 / 3** | Expected beneficiaries [15]<br>**7 / 7 / 8** |
| 7 | Number of activities [6]<br>**8 / 6 / 5** | Photos uploaded [13]<br>**6 / 5 / 9** | Number of activities [6]<br>**8 / 6 / 6** |
| 8 | Planned cost [1]<br>**8 / 6 / 4** | Expected beneficiaries [15]<br>**6 / 5 / 8** | Planned tied grants [8]<br>**7 / 7 / 6** |
| 9 | Planned tied grants [8]<br>**7 / 6 / 5** | Trainees [14]<br>**6 / 4 / 9** | Spending by district, within GPs of 5,000 to 10,000 people [19]<br>**6 / 6 / 9** |
| 10 | Spending by sector [17]<br>**6 / 6 / 7** | Planned untied grants by stage, within work for everyone [22]<br>**6 / 5 / 6** | Works ongoing by district, within GPs with no common service centre [21]<br>**6 / 6 / 9** |

All these lines are in section 5 in full.

#### K08. Is Lahunipara block an exception to anything?

| | Glimmer | Spark Open | Ergo |
|---|---|---|---|
| 1 | Planned untied grants [9]<br>**8 / 7 / 9** | Planned cost [1]<br>**6 / 6 / 9** | Sanctioned money [7]<br>**9 / 8 / 9** |
| 2 | Number of activities by type of work [16]<br>**9 / 6 / 8** | Planned tied grants [8]<br>**6 / 6 / 9** | Works with a photo [12]<br>**9 / 8 / 9** |
| 3 | Number of activities by theme [17]<br>**9 / 6 / 8** | Planned untied grants [9]<br>**6 / 6 / 9** | Planned untied grants [9]<br>**9 / 7 / 10** |
| 4 | Spending by theme, within 2023-2024 [25]<br>**9 / 6 / 8** | Number of activities by type of work [16]<br>**9 / 3 / 6** | Planned cost by asset type, within approved, not started [28]<br>**9 / 8 / 8** |
| 5 | Number of activities [6]<br>**8 / 7 / 8** | Number of activities by theme [17]<br>**9 / 3 / 6** | Planned cost by type of work, within Asset type not recorded [19]<br>**9 / 7 / 8** |
| 6 | Planned untied grants by stage, within work for everyone [18]<br>**9 / 5 / 8** | Planned untied grants by stage, within work for everyone [18]<br>**9 / 3 / 6** | Planned cost [1]<br>**9 / 5 / 10** |
| 7 | Planned cost by type of work, within Asset type not recorded [19]<br>**9 / 5 / 8** | Planned cost by type of work, within Asset type not recorded [19]<br>**9 / 3 / 6** | Planned tied grants [8]<br>**9 / 5 / 10** |
| 8 | Planned tied grants by sector, within approved, not started [20]<br>**9 / 5 / 8** | Planned tied grants by sector, within approved, not started [20]<br>**9 / 3 / 6** | Planned tied grants by sector, within approved, not started [20]<br>**9 / 6 / 8** |
| 9 | Planned tied grants by theme, within approved, not started [21]<br>**9 / 5 / 8** | Planned tied grants by theme, within approved, not started [21]<br>**9 / 3 / 6** | Number of activities by type of work [16]<br>**9 / 6 / 7** |
| 10 | Expected beneficiaries by theme, within activities with no cost [23]<br>**9 / 5 / 8** | Expected beneficiaries by block, within GPs with a panchayat bhawan [22]<br>**9 / 3 / 6** | Planned untied grants by stage, within work for everyone [18]<br>**9 / 5 / 8** |

Lines not yet quoted in section 5 (the others are there in full):

- [22] Expected beneficiaries by block, within GPs with a panchayat bhawan: in 4 of 7 themes Attabira block (57,816, 40% in all) is largest; Lahunipara block instead in Theme not mapped.
- [23] Expected beneficiaries by theme, within activities with no cost: in 9 of 16 blocks Theme 6 - Self-sufficient Infrastructure in Village is largest; in Lahunipara block, Theme not mapped (4,136, 40%) instead.

**What I noticed**

- **K05 (Khordha):** Glimmer, Spark Open and Ergo all open with Shortfall, Missing records and Stage of work, as DeepSeek, Sonnet and Opus do. None brings up the small thing that Gemma puts third (14 abandoned works).
- **K08 (exceptions):** Spark Open gives 14 of the 24 insights the same 9 / 3 / 6. List order then decides.

### Cost, hosts and choices

**Cost: USD 0.44 of the USD 1.00.** The OpenRouter balance went from 11.59 to 11.15, which matches.

| | Calls | USD | Host | Precision |
|---|---|---|---|---|
| Glimmer | 39 (36 and a pilot of 3) | 0.079 | Inworld (`inworld/us`) | not stated |
| Spark Open | 12 (the pilot counts) | 0.097 | Together (`together`), as in WP-D28 | not stated |
| Ergo | 3 (the pilot) | 0.267 | Amazon Bedrock (`amazon-bedrock/global`), the maker's own | not stated |

- **No host states 8 bits or better for any of the three.** For each model, the hosts that state a precision say 4 bits. I took hosts that state none. Amazon publishes Ergo's weights in 4 bits, and in 16 bits as well.
- **Why Ergo stopped.** The nine questions left would have cost about USD 0.80 to 0.90 more. All three models together would then have come to about USD 1.25 to 1.35, over your limit of 1.00. As the brief says, I ran the other two and left Ergo. Finishing it would also need more room for the reply: its longest was 29,169 tokens of the 32,000 allowed, on a list of 65 lines, and some lists have 80.
- **Reply shape.** All three hosts took the shape that pins each line's number, as with Gemma. On Bedrock it more than doubles the tokens sent.
- **Temperature** is 0, as with Gemma and DeepSeek. Bedrock does not take that setting for Ergo, so it was left out there.
- I counted everything a second time from the raw replies, with separate code. All 51 choices of lines and all totals agree.

### What is not certain

1. **Spark Open ran once,** and Ergo on three questions only.
2. **The precision** behind these results is unknown. Another host may score differently.
3. **I did not try Ergo on another host,** where "low" might be followed.
4. **Seconds** were measured at a different time of day than for the first four models.
5. The cautions of section 6 hold here too: the questions are the ones used before, and the keys may lean towards Claude.

## 9. Added later on 24 December: Mistral 5 Flash

You asked for this model too, on the same test: the same 12 questions, prompt, weights and hidden figures, three runs. All 12 prompts are the same, byte for byte, as the ones Glimmer was sent.

### In short

- **Mistral puts the right lines near the top as well as Glimmer, and no better.** It has 51.7 right lines in the first 8, the same as Glimmer. Sonnet and Opus have 59 and 58.
- **It is far slower.** It takes 50 seconds a question in the middle and 109 at worst. Glimmer takes 3 and 5. It was asked for little thinking, but thinks about 16 times as much as Glimmer.
- **It costs a little more:** USD 0.0027 a question, against 0.0020.
- **It is better than Glimmer on the smaller insights.** All 10 unusual insights are in its 25 lines in every run (Glimmer 8). It keeps "Kalimela's abandoned works are mostly solid waste" every time, where Glimmer never does.
- **It is less steady.** Two of its runs share 83% to 86% of their 25 lines (Glimmer 87% to 93%).
- **One model for both jobs:** Mistral's choice of lines is good enough for it. But the writer would start about 50 seconds after the judge does, instead of 3.

### Results, in the same table as the others

These are counted without the later step that joins a fact and its own split, because the other judges ran before it.

| | Runs | Right lines, first 3 (of 35) | Right lines, first 8 (of 72) | Right lines, the 25 (of 72) | Must-haves, the 25 (of 64) | Lead points, first 5 (of 24) | Unusual, first 8 (of 10) | Unusual, the 25 (of 10) | Seconds: middle / slowest | USD a question | Thinking tokens a question |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Code's order, no model | 1 | 18 | 47 | 68 | 63 | 20 | 0 | 7 | none | 0 | none |
| Gemma 4 31B | 3 | 16.3 | 46.3 | 69.3 | 57 | 14.7 | 5.7 | 10 | 16.0 / 23.5 | 0.0008 | 0 |
| DeepSeek V4.1 Flash | 3 | 19.7 | 52 | 70 | 63 | 14.7 | 3 | 8.7 | 14.6 / 28.5 | 0.0078 | 5,512 |
| Sonnet 5.6 | 1 | 20 | 59 | 70 | 63 | 19 | 3 | 10 | 6.3 / 7.1 | 0.0174 | 51 |
| Opus 5.6 | 1 | 16 | 58 | 72 | 63 | 21 | 3 | 10 | 7.5 / 9.1 | 0.0338 | 0 |
| Muse Glimmer 1.5 (the judge now) | 3 | 18.3 | 51.7 | 69.3 | 63 | 14 | 3 | 8 | 3.2 / 4.6 | 0.0020 | 414 |
| Muse Spark Open | 1 | 18 | 54 | 70 | 60 | 17 | 4 | 8 | 3.3 / 4.9 | 0.0081 | 0 |
| **Mistral 5 Flash** | 3 | 16 | 51.7 | 70.3 | 61.7 | 13.3 | 2.7 | 10 | 50.0 / 109.1 | 0.0027 | 6,647 |

Mistral's replies were all complete: none failed, was cut off or was asked again.

Each run:

| | Right lines, first 3 | Right lines, first 8 | Right lines, the 25 | Must-haves, the 25 | Lead points, first 5 | Unusual, first 8 | Unusual, the 25 |
|---|---|---|---|---|---|---|---|
| Mistral, run 1 | 18 | 52 | 70 | 64 | 14 | 3 | 10 |
| Mistral, run 2 | 15 | 51 | 71 | 58 | 13 | 2 | 10 |
| Mistral, run 3 | 15 | 52 | 70 | 63 | 13 | 3 | 10 |
| Glimmer, run 1 | 19 | 51 | 70 | 63 | 13 | 3 | 8 |
| Glimmer, run 2 | 18 | 52 | 69 | 63 | 14 | 3 | 8 |
| Glimmer, run 3 | 18 | 52 | 69 | 63 | 15 | 3 | 8 |

**Which gaps are real** (larger than the spread between runs):

- Mistral above Glimmer on unusual insights in the 25: 10 against 8, in every run.
- Mistral above Gemma on right lines in the first 8 (51 to 52 against 45 to 48), and below Sonnet and Opus (59 and 58).
- Mistral and Glimmer: no real difference in the first 8, the 25, the must-haves or the lead points. In the first 3 lines Mistral is about two lines lower, but its best run equals Glimmer's lowest.
- **Run 2 has only 58 must-haves** because "Sanctioned money" in K11 (untied funds) came 29th, so it missed the 25. That one line counts for four must-haves. Gemma and Spark Open lost the same line.

Right lines in the first 8, by question:

| | K01 | K02 | K03 | K04 | K05 | K06 | K07 | K08 | K09 | K10 | K11 | K12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Code's order | 5 | 4 | 3 | 5 | 5 | 3 | 5 | 3 | 4 | 5 | 3 | 2 |
| Gemma 4 31B | 5 | 4 | 4 | 4 | 3.7 | 3 | 4 | 2.3 | 4.7 | 5 | 2.7 | 4 |
| DeepSeek V4.1 Flash | 5 | 4 | 4 | 5 | 5.7 | 4.7 | 5 | 2.7 | 4 | 4.3 | 4 | 3.7 |
| Sonnet 5.6 | 5 | 4 | 4 | 6 | 6 | 4 | 5 | 5 | 5 | 6 | 4 | 5 |
| Opus 5.6 | 5 | 4 | 4 | 6 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 5 |
| Muse Glimmer 1.5 | 5 | 4 | 4 | 5 | 5.7 | 4 | 5 | 3 | 4 | 5 | 4 | 3 |
| Muse Spark Open | 5 | 4 | 5 | 6 | 6 | 4 | 5 | 3 | 4 | 4 | 4 | 4 |
| **Mistral 5 Flash** | 5 | 4 | 4.7 | 5 | 4.3 | 4 | 4.7 | 2.3 | 4.7 | 5.3 | 3.7 | 4 |

Against Glimmer, Mistral is better on 4 questions, equal on 4 and worse on 4. It loses most on K05 (Khordha), where it puts two or three insights in the first 8 and Glimmer puts none.

### With a fact and its own split joined

This is how the program works since `c3847f5`. A chosen split goes under its fact, and the freed place goes to the next line. The same saved scores were put through that step for every judge. The number without joining is in brackets.

| | Runs | Right lines, first 3 (of 35) | Right lines, first 8 (of 72) | Right lines, the 25 (of 72) | Must-haves, the 25 (of 64) | Lead points, first 5 (of 24) | Unusual, first 8 (of 10) | Unusual, the 25 (of 10) | Splits joined, a question | Points, a question |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma 4 31B | 3 | 18.7 (16.3) | 53 (46.3) | 70.3 (69.3) | 57 (57) | 16 (14.7) | 5.7 (5.7) | 10 (10) | 3.6 | 24.4 |
| DeepSeek V4.1 Flash | 3 | 23.7 (19.7) | 59 (52) | 70.3 (70) | 63 (63) | 19 (14.7) | 3 (3) | 8.7 (8.7) | 4.4 | 23.4 |
| Sonnet 5.6 | 1 | 24 (20) | 64 (59) | 70 (70) | 63 (63) | 19 (19) | 3 (3) | 10 (10) | 4.1 | 19.4 |
| Opus 5.6 | 1 | 21 (16) | 62 (58) | 72 (72) | 63 (63) | 22 (21) | 3 (3) | 10 (10) | 4.2 | 23.8 |
| Muse Glimmer 1.5 | 3 | 23.7 (18.3) | 58.3 (51.7) | 70 (69.3) | 63 (63) | 18.7 (14) | 3 (3) | 8 (8) | 4.3 | 24 |
| Muse Spark Open | 1 | 21 (18) | 58 (54) | 71 (70) | 64 (60) | 21 (17) | 4 (4) | 8 (8) | 4.3 | 22.2 |
| **Mistral 5 Flash** | 3 | 20.7 (16) | 56.7 (51.7) | 71 (70.3) | 63.3 (61.7) | 17 (13.3) | 2.7 (2.7) | 10 (10) | 4.1 | 24.1 |

Each run, joined:

| | Right lines, first 3 | Right lines, first 8 | Right lines, the 25 | Must-haves, the 25 | Lead points, first 5 | Unusual, first 8 | Unusual, the 25 |
|---|---|---|---|---|---|---|---|
| Mistral, run 1 | 22 | 57 | 71 | 64 | 18 | 3 | 10 |
| Mistral, run 2 | 20 | 57 | 71 | 62 | 17 | 2 | 10 |
| Mistral, run 3 | 20 | 56 | 71 | 64 | 16 | 3 | 10 |
| Glimmer, run 1 | 25 | 58 | 70 | 63 | 18 | 3 | 8 |
| Glimmer, run 2 | 23 | 58 | 70 | 63 | 18 | 3 | 8 |
| Glimmer, run 3 | 23 | 59 | 70 | 63 | 20 | 3 | 8 |

- **Joined, Glimmer is slightly ahead near the top:** 58 to 59 right lines in the first 8, against 56 to 57, and 23 to 25 in the first 3, against 20 to 22.
- **Every judge rises in the first 8, but part of that is only the way of counting.** A joined split counts at the place of its fact, so 8 places can now hold more than 8 lines.

### Steadiness, and lines shared with Opus

| | Mistral | Glimmer |
|---|---|---|
| Two runs share, of the 25 | 83% to 86% | 87% to 93% |
| Two runs share, of the first 8 | 6.4 to 6.6 lines | 6.9 to 7.4 lines |
| Shared with Opus, of the first 8 | 6.0 lines | 6.5 lines |
| Shared with Opus, of the 25 | 83% (20.6 lines) | 81% (20.1 lines) |
| *Joined:* two runs share, of the 25 | 84% to 87% | 89% to 93% |
| *Joined:* shared with Opus, of the first 8 | 5.9 points | 6.1 points |
| *Joined:* shared with Opus, of the 25 | 80% (19.7 points) | 78% (18.9 points) |

- Mistral and Glimmer share 80% of their 25 lines, and 6.3 of the first 8.
- Mistral is least steady on K01 (Laxmipur). Its runs share only 63% there, and one of them left 13 points where the others had 25.

### How it scored

For each question:

| | Mistral | Glimmer | Opus |
|---|---|---|---|
| Lines the model called a repeat | 4.1 | 1.9 | 8.7 |
| Left out as a repeat | 2.1 | 0.6 | 4.3 |
| Dropped for ANSWERS | 12.9 | 10.9 | 15.3 |
| Dropped for MATTERS | 4.1 | 3.8 | 5.6 |
| Lines with a 9 or 10 on any score | 11.1 | 6.1 | 5.8 |
| … on ANSWERS / MATTERS / UNUSUAL | 7.5 / 3.7 / 6.2 | 4.6 / 2.0 / 1.6 | 4.4 / 2.6 / 1.7 |
| Lines on the same total as the last point | 3.0 | 7.9 | 3.4 |

How often each score was given, all three scores together:

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Mistral | 9% | 14% | 15% | 13% | 11% | 9% | 10% | 10% | 6% | 3% |
| Glimmer | 6% | 13% | 19% | 17% | 12% | 13% | 9% | 6% | 4% | 0% |
| Opus | 6% | 20% | 24% | 16% | 10% | 10% | 5% | 4% | 4% | 1% |

- **Mistral uses the scale more widely than any other judge here.** Few lines end on the same total, so code's order decides less often than with Glimmer.
- **It is generous on UNUSUAL:** 40% of its scores there are 7 or more, against 18% for Glimmer. That probably helps insights reach the top.
- **Its scores move more between runs:** by 0.7 to 0.8 on average, against 0.4 to 0.5 for Glimmer.

### The solid waste line and the photo lines

Places in the list of points, run by run. "Out" means it is not among the 25. Joining changes none of these places.

"Works abandoned by asset type: … in Kalimela GP, asset type Solid Waste Management (20, 91%) instead":

| | K02, Kalimela | K10, Kalimela and Bheden |
|---|---|---|
| Gemma 4 31B | 14 / 8 / 8 | 15 / 17 / 15 |
| DeepSeek V4.1 Flash | 25 / out / 14 | out / out / out |
| Sonnet 5.6 | 13 | 14 |
| Opus 5.6 | 20 | 21 |
| Muse Glimmer 1.5 | out / out / out | out / out / out |
| Muse Spark Open | out | out |
| **Mistral 5 Flash** | 12 / 16 / 15 | 17 / 18 / 18 |

Glimmer gives this line about the same scores as Opus does. It falls out because Glimmer scores other lines higher, not because it thinks little of this one.

The two photo facts, on the questions about places:

| | Works with a photo: Mistral | … Glimmer | … Opus | Photos uploaded: Mistral | … Glimmer | … Opus |
|---|---|---|---|---|---|---|
| K01 | 3 / 5 / 3 | 4 / 4 / 4 | 6 | 9 / 18 / 7 | 12 / 20 / 20 | 13 |
| K02 | 13 / 9 / 14 | 15 / 23 / 23 | 9 | 10 / 8 / 12 | 9 / 10 / 10 | 13 |
| K05 | 16 / 21 / 24 | 18 / 18 / 19 | 15 | 8 / 13 / 11 | 4 / 5 / 4 | 6 |
| K06 | 13 / 22 / 16 | 21 / 19 / 19 | 8 | out / out / out | 17 / 16 / 16 | out |
| K07 | out / out / out | out / out / out | 20 | out / out / out | out / out / out | out |
| K08 | 10 / 2 / 6 | 22 / 21 / 21 | 2 | 25 / 20 / 25 | 24 / 25 / 25 | 15 |
| K09 | 7 / 9 / 10 | 10 / 14 / 12 | 8 | 8 / 5 / 5 | 4 / 4 / 3 | 9 |
| K10 | 9 / 4 / 5 | 13 / 12 / 12 | 11 | 13 / 13 / 13 | 11 / 13 / 13 | 13 |

- **The count of photos uploaded** stands lower with Mistral than with Glimmer on Khordha (K05: 8 to 13, against 4 or 5) and on Khordha and Cuttack (K09: 5 to 8, against 3 or 4). On K02 the two are about the same. On K06 Mistral leaves it out, as Opus does.
- **The share of works with a photo** stands higher with Mistral on K08 and K10. In Lahunipara (K08) only 58% of ongoing works have one, the third lowest of 16 blocks. Mistral puts that at 10, 2 and 6, Opus at 2, and Glimmer at 21 or 22.

### Cost, host and checks

- **Cost: USD 0.098 of the USD 0.30,** for 36 calls. The OpenRouter balance went from 9.22 to 9.12, which matches.
- **A question asked for the first time costs about USD 0.0033.** Repeated prompts were partly billed at a lower rate, which brings the average down to 0.0027.
- **The listing marks a 50% discount on this model.** We were billed at the listed price. If the discount ends, I expect the cost to double.
- **This host seems to count the shape of the reply as input:** a question is 10,600 tokens in, against 3,300 for Glimmer.
- **Host:** `mistral/zdr` only, with no fallback. It does not state the precision.
- **Settings:** low thinking, no temperature (the model does not take one), and the same reply shape as Glimmer, with each line's number pinned. The host took that shape.
- The three pilot replies count as run 1's answers for K02, K05 and K08.
- I counted everything a second time with separate code, with and without joining. All 180 choices of lines, for all seven judges, agree both ways.
- 282 picker tests pass, and all 341 older tests. Gates are 52 of 54, with the same two known reds. The saved runs of the other judges, `picker.yaml` and the judge's model (Glimmer) are unchanged.

### What is not certain

1. **Seconds:** up to 9 questions ran at the same time, against 4 for Glimmer. That is not the main reason for the gap: in the pilot, with 3 at a time, Mistral took 32 to 50 seconds. The time goes into thinking.
2. **I did not try other thinking levels.** The model cannot turn thinking off.
3. The cautions of section 6 hold here too: the questions are the ones used before, and the keys may lean towards Claude.
