# WP-D26 report: a judge that scores every line

23 December 2026. Offline test, nothing live changed. The work is in the clone `C:\dev\odisha-d25`, branch `report_tests`, and is not merged.

## 1. In short

**Scoring does not beat code's order on the most important test.** Lead points are what a good answer should open with. Code puts 20 of the 24 in the first five lines. The three scoring set-ups put 10 to 15 there on average, and never more than 18 in any run. Asking the model to pick, as before, gives 19.

**Scoring does bring up unusual insights, which code's order does not.** Code has none of the 10 in its first eight lines. Gemma's scores put 5 to 6 there. Picking puts 3 there.

So the two are good at different things. Code knows which lines are the main facts. The model sees which insights stand out.

**My recommendation: do not let the scores decide the whole order. Keep code's first three lines on top, and let Gemma's scores (three calls at once) order the rest.** I worked this out afterwards from the saved scores, at no cost:

| | Must-haves in the 25 (of 64) | Must-haves in the first 8 | Lead points in the first 5 (of 24) | Unusual in the 25 (of 10) | Unusual in the first 8 |
|---|---|---|---|---|---|
| Code's order | 63 | 59 | **20** | 7 | 0 |
| Gemma's scores alone, three calls | 59.7 | 50 | 10 | 8.7 | **5.3** |
| Code's first three lines, then Gemma's scores | 62 | 55.3 | 18 | 8.3 | **5** |

It takes about 8 seconds and USD 0.001 a question. **This is an idea to test, not a result.** I tried keeping one to five lines and chose three, on the same 12 questions it is measured on. It needs new questions first.

## 2. Results

Average of the runs. The targets are in the first row.

| Set-up | Runs | Must-haves in the 25 (of 64) | Lead points in the first 5 (of 24) | Unusual in the 25 (of 10) | Unusual in the first 8 (of 10) | Must-haves in the first 8 |
|---|---|---|---|---|---|---|
| **Target** | | **60** | **over 20** | **8** | **4** | none |
| C: code's order | 1 | 63 | 20 | 7 | 0 | 59 |
| P1: Gemma picks | 1 | 62 | 19 | 8 | 3 | 49 |
| P2: DeepSeek picks | 1 | 61 | 19 | 7 | 3 | 53 |
| S1: Gemma scores, one call | 3 | 55.3 | 12.3 | 9.7 | 6.3 | 44.3 |
| S2: Gemma scores, three calls | 3 | 59.7 | 10 | 8.7 | 5.3 | 50 |
| S3: DeepSeek scores | 3 | 62.7 | 15.3 | 8 | 3 | 47 |
| S1x: S1, lines shuffled | 1 | 62 | 13 | 7 | 4 | 46 |
| S3x: S3, lines shuffled | 1 | 63 | 14 | 8 | 3 | 47 |
| S1n: S1, no figures on insights | 1 | 58 | 14 | 10 | 6 | 47 |
| S3n: S3, no figures on insights | 1 | 64 | 18 | 9 | 3 | 51 |

The other two targets:

| | Target | S1 | S2 | S3 |
|---|---|---|---|---|
| Same lines in the 25, normal order against shuffled | 80% | 78% | not tested | 84% |
| Replies that could not be used after one retry | 0 | 0 | 0 | 0 |

- **No scoring set-up passes every target.** All three miss on lead points. S1 also misses on must-haves and the shuffle, S2 just misses on must-haves, and S3 misses on unusual insights in the first eight.
- **Detail.** Under picking, only the first eight lines bring their detail. So only 56 (P1) and 57 (P2) of the must-haves reach the writer. Under scoring, nearly all that are chosen do.
- **Runs differ.** S3's lead points were 13, 18 and 15. A gap of two or three between set-ups with one run means little.
- **One line explains most of S1's missing must-haves.** In K11 (untied funds) five of the must-haves sit in one line, "Sanctioned money". S1 left that line out in all three runs. I scored it as written.

### What the figures on the insight lines are worth

You asked for this comparison. **They did not help the judge choose.** Both models did as well or slightly better without them, on almost every measure. It is one run each, so read it as "no gain", not as "harmful".

With the figures, both models gave insights higher MATTERS scores (Gemma 4.6 against 3.7, DeepSeek 4.1 against 3.4), so more insights moved ahead of the main facts. The prompt is also about a quarter longer.

The figures may still help the writer. This test does not cover that.

### Speed and cost for each question

Seconds are the model's time only. With four questions running together, building the list added about 2 to 4 seconds.

| | Middle | 19 in 20 under | Slowest | Tokens in / out | USD |
|---|---|---|---|---|---|
| P1 | 3.3 | 4.1 | 4.1 | 3,747 / 99 | 0.0006 |
| P2 | 12.1 | 17.2 | 17.2 | 3,526 / 3,514 | 0.0050 |
| S1 | 16.2 | 23.2 | 25.5 | 4,271 / 1,031 | 0.0008 |
| S2 | **7.5** | 10.6 | 12.2 | 5,603 / 1,024 | 0.0010 |
| S3 | 22.6 | 42.3 | 43.6 | 4,304 / 7,900 | 0.0098 |

## 3. The first ten lines for four questions

Code's order next to Gemma in three calls. I chose that set-up because it adds the most that code's order lacks, and it is the fastest. The three numbers are ANSWERS / MATTERS / UNUSUAL.

### K02. What should I know about Kalimela?

**Code's order**

1. Planned cost: Rs 7.65 crore, 10% of the total for all GPs together, 2nd largest of 20 GPs. Maintenance works: 26% of it, with 8% of the activities.
2. Spending: Rs 1.76 crore, out of Rs 7.65 crore planned cost, 2nd largest of 20 GPs. Work for the general category: 61% of it, with 11% of the activities.
3. Shortfall: Rs 5.90 crore below plan; 23% of the plan is spent, 5th lowest of 20 GPs (33% across all GPs). Drinking water: 53% of it, with 19% of the activities.
4. Stage of work: most are approved, not started (77%). Completed: 13 (2%, the highest of 20 GPs); that is 13 of the 17 in all GPs together, with 7% of the activities.
5. Missing records: 684 of 852 activities (80%) have no sanction record, 9th lowest of 20 GPs; they hold 94% of the shortfall.
6. Number of activities: 852 activities, 7% of the total for all GPs together, 2nd largest of 20 GPs. Work for SC households: 11% of them, against 1% across all GPs.
7. Sanctioned money: Rs 2.08 crore; 85% of it is spent, 7th lowest of 19 GPs (83% across all GPs). 2020-2021: 21% of it, with 11% of the activities with a figure.
8. Planned tied grants: Rs 92.3 lakh, 5% of the total for all GPs together, 7th largest of 20 GPs. Sanitation: 50% of it, with 14% of the activities.
9. Planned untied grants: Rs 6.73 crore, 11% of the total for all GPs together, 2nd largest of 20 GPs. Public works: over 99% of it, with 82% of the activities.
10. Administrative approval: 168 of 168 activities with a sanction record (100%), against 100% across all GPs.

**Scored by Gemma in three calls (first run)**

1. **9 / 10 / 9** Missing records: 684 of 852 activities (80%) have no sanction record, 9th lowest of 20 GPs; they hold 94% of the shortfall.
2. **9 / 10 / 8** Shortfall: Rs 5.90 crore below plan; 23% of the plan is spent, 5th lowest of 20 GPs (33% across all GPs). Drinking water: 53% of it, with 19% of the activities.
3. **9 / 9 / 9** Stage of work: most are approved, not started (77%). Completed: 13 (2%, the highest of 20 GPs); that is 13 of the 17 in all GPs together, with 7% of the activities.
4. **9 / 8 / 9** Works completed by GP: in 4 of 6 years Kalimela GP (13, 76% in all) is largest.
5. **8 / 9 / 10** Works abandoned by asset type: in 5 of 9 districts Asset type not recorded is largest; in Kalimela GP, asset type Solid Waste Management (20, 91%) instead.
6. **9 / 9 / 6** Number of activities by stage, in Kalimela GP: in 3 of 4 types of work approved, not started (656, 77% in all) and ongoing (154, 18% in all) are the top two.
7. **9 / 7 / 6** Planned cost: Rs 7.65 crore, 10% of the total for all GPs together, 2nd largest of 20 GPs. Maintenance works: 26% of it, with 8% of the activities.
8. **9 / 6 / 7** Number of activities by theme, within output type Code 101: in 9 of 16 blocks Theme 5 - Clean and Green Village and Theme 6 - Self-sufficient Infrastructure in Village are the top two; in Kalimela GP, Theme 4 - Water Sufficient Village (128, 37%) and Theme 5 - Clean and Green Village (110, 32%) instead.
9. **9 / 6 / 7** Spending by theme, within 2023-2024: in 10 of 16 blocks Theme 6 - Self-sufficient Infrastructure in Village is largest; in Kalimela GP, Theme 4 - Water Sufficient Village (Rs 14.6 lakh, 50%) instead.
10. **9 / 5 / 8** Expected beneficiaries by stage, within works with a cost: in 6 of 9 districts approved, not started is largest; in Kalimela GP, ongoing (2,155, 87%) instead.


### K05. How is Khordha district doing overall?

**Code's order**

1. Planned cost: Rs 5.95 crore, 8% of the total for all GPs together, 5th largest of 9 districts. Work for the general category: 51% of it, with 16% of the activities.
2. Spending: Rs 3.33 crore, out of Rs 5.95 crore planned cost, 3rd largest of 9 districts. Roads: 26% of it, with 6% of the activities.
3. Shortfall: Rs 2.63 crore below plan; 56% of the plan is spent, the highest of 9 districts (33% across all GPs). Maintenance works: 52% of it, with 16% of the activities.
4. Stage of work: most are approved, not started (71%). Ongoing: 353 (27%, the highest of 9 districts); that is 353 of the 2,110 in all GPs together, with 10% of the activities.
5. Missing records: 961 of 1,316 activities (73%) have no sanction record, the lowest of 9 districts; they hold 72% of the shortfall.
6. Number of activities: 1,316 activities, 10% of the total for all GPs together, 4th largest of 9 districts. Public works: 89% of them, against 74% across all GPs.
7. Sanctioned money: Rs 4.06 crore; 82% of it is spent, 4th lowest of 9 districts (83% across all GPs). Untied grants: 58% of it, with 45% of the activities with a figure.
8. Planned tied grants: Rs 2.13 crore, 12% of the total for all GPs together, 3rd largest of 9 districts. Drinking water: 46% of it, with 8% of the activities.
9. Planned untied grants: Rs 3.82 crore, 6% of the total for all GPs together, 5th largest of 9 districts. Theme 6 - Self-sufficient Infrastructure in Village: 64% of it, with 47% of the activities.
10. Administrative approval: 355 of 355 activities with a sanction record (100%), against 100% across all GPs.

**Scored by Gemma in three calls (first run)**

1. **9 / 10 / 10** Missing records: 961 of 1,316 activities (73%) have no sanction record, the lowest of 9 districts; they hold 72% of the shortfall.
2. **9 / 9 / 10** Shortfall: Rs 2.63 crore below plan; 56% of the plan is spent, the highest of 9 districts (33% across all GPs). Maintenance works: 52% of it, with 16% of the activities.
3. **8 / 9 / 9** Stage of work: most are approved, not started (71%). Ongoing: 353 (27%, the highest of 9 districts); that is 353 of the 2,110 in all GPs together, with 10% of the activities.
4. **8 / 9 / 9** Expected beneficiaries by stage, within 2025-2026: in 5 of 9 districts approved, not started is largest; in Khordha district, abandoned (575, 64%) instead.
5. **7 / 8 / 9** Works abandoned by type of work: in 9 of 16 blocks new works is largest; in Khordha district, maintenance works (14, 67%) instead.
6. **7 / 8 / 9** Expected beneficiaries by stage: in 5 of 9 districts approved, not started and ongoing are the top two; in Khordha district, approved, not started (21,494, 97%) and abandoned (575, 3%) instead.
7. **8 / 7 / 6** Spending: Rs 3.33 crore, out of Rs 5.95 crore planned cost, 3rd largest of 9 districts. Roads: 26% of it, with 6% of the activities.
8. **8 / 7 / 6** Sanctioned money: Rs 4.06 crore; 82% of it is spent, 4th lowest of 9 districts (83% across all GPs). Untied grants: 58% of it, with 45% of the activities with a figure.
9. **7 / 7 / 8** Planned untied grants by stage, within work for everyone: in 9 of 16 blocks approved, not started is largest; in Khordha district, ongoing (Rs 1.11 crore, 59%) instead.
10. **7 / 6 / 8** Works ongoing by sector, within new works: in 7 of 9 districts Drinking water and Sanitation are the top two; in Khordha district, Sanitation (110, 53%) and Roads (55, 26%) instead.


### K08. Is Lahunipara block an exception to anything?

**Code's order**

1. Planned cost: Rs 1.66 crore, 2% of the total for all GPs together, the smallest of 16 blocks. Untied grants: 41% of it, with 8% of the activities.
2. Spending: Rs 75.1 lakh, out of Rs 1.66 crore planned cost, 2nd smallest of 16 blocks. Theme 6 - Self-sufficient Infrastructure in Village: 43% of it, with 19% of the activities.
3. Shortfall: Rs 90.6 lakh below plan; 45% of the plan is spent, 7th highest of 16 blocks (33% across all GPs). Work for the general category: 57% of it, with 17% of the activities.
4. Stage of work: most are approved, not started (82%).
5. Missing records: 488 of 582 activities (84%) have no sanction record, 8th highest of 16 blocks; they hold 73% of the shortfall.
6. Number of activities: 582 activities, 5% of the total for all GPs together, 6th smallest of 16 blocks. Poverty allevation programme: 41% of them, against 13% across all GPs.
7. Sanctioned money: Rs 99.9 lakh; 75% of it is spent, 3rd lowest of 15 blocks (83% across all GPs). Asset type Roads, Bridges & Culverts: 24% of it, with 11% of the activities with a figure.
8. Planned tied grants: Rs 61.5 lakh, 3% of the total for all GPs together, the smallest of 16 blocks. Drinking water: 58% of it, with 7% of the activities.
9. Planned untied grants: Rs 1.04 crore, 2% of the total for all GPs together, the smallest of 16 blocks. Public works: over 99% of it, with 51% of the activities.
10. Administrative approval: 94 of 94 activities with a sanction record (100%), against 100% across all GPs.

**Scored by Gemma in three calls (first run)**

1. **9 / 8 / 10** Number of activities by type of work: in 14 of 16 blocks maintenance works and new works are the top two; in Lahunipara block, new works (530, 91%) and Work type not recorded (37, 6%) instead.
2. **9 / 8 / 9** Planned untied grants by stage, within work for everyone: in 9 of 16 blocks approved, not started is largest; in Lahunipara block, ongoing (Rs 27.2 lakh, 62%) instead.
3. **9 / 7 / 9** Number of activities by theme: in 11 of 16 blocks Theme 6 - Self-sufficient Infrastructure in Village is largest; in Lahunipara block, Theme 8 - Village with Good Governance (246, 42%) instead.
4. **9 / 7 / 8** Planned tied grants by sector, within approved, not started: in 12 of 20 GPs Sanitation is largest; in Lahunipara block, Drinking water (Rs 16.4 lakh, 62%) instead.
5. **9 / 6 / 9** Planned cost by type of work, within Asset type not recorded: in 12 of 16 blocks maintenance works is largest; in Lahunipara block, Work type not recorded (Rs 13.8 lakh, 79%) instead.
6. **9 / 6 / 9** Photos uploaded by asset type, within Theme 4 - Water Sufficient Village: in 12 of 20 GPs asset type Drinking water supply structure is largest; in Lahunipara block, asset type Grey water management (325, 94%) instead.
7. **9 / 6 / 8** Planned tied grants by theme, within approved, not started: in 12 of 20 GPs Theme 5 - Clean and Green Village is largest; in Lahunipara block, Theme 4 - Water Sufficient Village (Rs 16.4 lakh, 62%) instead.
8. **9 / 6 / 8** Works ongoing by asset type, within Theme 4 - Water Sufficient Village: in 14 of 20 GPs asset type Drinking water supply structure and asset type Water Sources & Structures are the top two; in Lahunipara block, asset type Grey water management (10, 48%) and asset type Water Sources & Structures (5, 24%) instead.
9. **8 / 9 / 7** Stage of work: most are approved, not started (82%).
10. **9 / 5 / 8** Expected beneficiaries by theme, within activities with no cost: in 9 of 16 blocks Theme 6 - Self-sufficient Infrastructure in Village is largest; in Lahunipara block, Theme not mapped (4,136, 40%) instead.


### K09. Compare Khordha and Cuttack districts

**Code's order**

1. Planned cost. Khordha district: Rs 5.95 crore, 8% of the total for all GPs together, 5th largest of 9 districts. Cuttack district: Rs 5.35 crore, 7% of the total for all GPs together, 4th smallest of 9 districts. Ongoing: 68% of it in Khordha district and 44% of it in Cuttack district.
2. Spending. Khordha district: Rs 3.33 crore, out of Rs 5.95 crore planned cost, 3rd largest of 9 districts. Cuttack district: Rs 2.17 crore, out of Rs 5.35 crore planned cost, 5th largest of 9 districts. New works: 54% of it in Khordha district and 71% of it in Cuttack district.
3. Shortfall. Khordha district: Rs 2.63 crore below plan; 56% of the plan is spent, the highest of 9 districts (33% across all GPs). Cuttack district: Rs 3.18 crore below plan; 41% of the plan is spent, 4th highest of 9 districts (33% across all GPs). 2020-2021: 7% of it in Khordha district and 32% of it in Cuttack district.
4. Stage of work: abandoned, 21 in Khordha district (2% of its activities, 3rd lowest of 9 districts) and 125 in Cuttack district (11% of its activities, the highest of 9 districts).
5. Missing records. Khordha district: 961 of 1,316 activities (73%) have no sanction record, the lowest of 9 districts; they hold 72% of the shortfall. Cuttack district: 923 of 1,104 activities (84%) have no sanction record, 4th highest of 9 districts; they hold 94% of the shortfall.
6. Number of activities. Khordha district: 1,316 activities, 10% of the total for all GPs together, 4th largest of 9 districts. Cuttack district: 1,104 activities, 9% of the total for all GPs together, 4th smallest of 9 districts. Abandoned: 2% of them in Khordha district and 11% of them in Cuttack district.
7. Sanctioned money. Khordha district: Rs 4.06 crore; 82% of it is spent, 4th lowest of 9 districts (83% across all GPs). Cuttack district: Rs 2.33 crore; 92% of it is spent, the highest of 9 districts (83% across all GPs). Maintenance works: 40% of it in Khordha district and 21% of it in Cuttack district.
8. Planned tied grants. Khordha district: Rs 2.13 crore, 12% of the total for all GPs together, 3rd largest of 9 districts. Cuttack district: Rs 1.65 crore, 9% of the total for all GPs together, 5th largest of 9 districts. Approved, not started: 17% of it in Khordha district and 36% of it in Cuttack district.
9. Planned untied grants. Khordha district: Rs 3.82 crore, 6% of the total for all GPs together, 5th largest of 9 districts. Cuttack district: Rs 3.69 crore, 6% of the total for all GPs together, 4th smallest of 9 districts. Theme 6 - Self-sufficient Infrastructure in Village: 64% of it in Khordha district and 84% of it in Cuttack district.
10. Administrative approval. Khordha district: 355 of 355 activities with a sanction record (100%), against 100% across all GPs. Cuttack district: 181 of 181 activities with a sanction record (100%), against 100% across all GPs. Sanitation: 41% of it in Khordha district and 19% of it in Cuttack district.

**Scored by Gemma in three calls (first run)**

1. **10 / 9 / 9** Missing records. Khordha district: 961 of 1,316 activities (73%) have no sanction record, the lowest of 9 districts; they hold 72% of the shortfall. Cuttack district: 923 of 1,104 activities (84%) have no sanction record, 4th highest of 9 districts; they hold 94% of the shortfall.
2. **9 / 10 / 10** Stage of work: abandoned, 21 in Khordha district (2% of its activities, 3rd lowest of 9 districts) and 125 in Cuttack district (11% of its activities, the highest of 9 districts).
3. **10 / 9 / 8** Shortfall. Khordha district: Rs 2.63 crore below plan; 56% of the plan is spent, the highest of 9 districts (33% across all GPs). Cuttack district: Rs 3.18 crore below plan; 41% of the plan is spent, 4th highest of 9 districts (33% across all GPs). 2020-2021: 7% of it in Khordha district and 32% of it in Cuttack district.
4. **10 / 8 / 7** Number of activities. Khordha district: 1,316 activities, 10% of the total for all GPs together, 4th largest of 9 districts. Cuttack district: 1,104 activities, 9% of the total for all GPs together, 4th smallest of 9 districts. Abandoned: 2% of them in Khordha district and 11% of them in Cuttack district.
5. **9 / 8 / 9** Expected beneficiaries. Khordha district: 22,201, 11% of the total for all GPs together, 2nd largest of 9 districts. Cuttack district: 9,165, 4% of the total for all GPs together, 4th smallest of 9 districts. Works with a cost: 96% of it in Khordha district and under 1% of it in Cuttack district.
6. **9 / 8 / 8** Sanctioned money. Khordha district: Rs 4.06 crore; 82% of it is spent, 4th lowest of 9 districts (83% across all GPs). Cuttack district: Rs 2.33 crore; 92% of it is spent, the highest of 9 districts (83% across all GPs). Maintenance works: 40% of it in Khordha district and 21% of it in Cuttack district.
7. **9 / 7 / 9** Photos uploaded. Khordha district: 4,154, 50% of the total for all GPs together, the largest of 9 districts. Cuttack district: 394, 5% of the total for all GPs together, 3rd smallest of 9 districts. Fund component Tied Grant: 91% of it in Khordha district and 40% of it in Cuttack district.
8. **8 / 9 / 9** Expected beneficiaries by stage, within works with a cost: in 6 of 9 districts approved, not started is largest; in Cuttack district, abandoned (30, 94%) instead.
9. **10 / 8 / 5** Spending. Khordha district: Rs 3.33 crore, out of Rs 5.95 crore planned cost, 3rd largest of 9 districts. Cuttack district: Rs 2.17 crore, out of Rs 5.35 crore planned cost, 5th largest of 9 districts. New works: 54% of it in Khordha district and 71% of it in Cuttack district.
10. **9 / 7 / 8** Trainees. Khordha district: 510, under 1% of the total for all GPs together, the smallest of 9 districts. Cuttack district: 7,632, 6% of the total for all GPs together, 4th largest of 9 districts. 2024-2025: 20% of it in Khordha district and 51% of it in Cuttack district.

## 4. What went wrong

1. **The plain total scores low.** "Works with a photo: 1,653 of 2,110 ongoing works (78%)" is the main answer to K12 (photo evidence). Gemma gave it 10 / 6 / 5, which put it 21st to 25th. A total is not unusual, and on its own it gives nothing to act on. UNUSUAL and MATTERS therefore pull it down.
2. **Small numbers still score high.** In K05 above, "maintenance works (14, 67%)" got 8 for MATTERS. That is 14 works. In K09, 30 beneficiaries got 9. The figure was in the line, and the model did not use it.
3. **UNUSUAL is sometimes wrong.** In K02 above, "9th lowest of 20 GPs" is the middle of the list. Gemma gave it 9.
4. **Gemma left out the line numbers in one pilot reply**, and again on the retry. I fixed this by pinning the numbers in the reply's shape. Since then every Gemma scoring reply (168 questions) could be read the first time.
5. **DeepSeek needed a second try on 5 of 48 questions** in the normal and shuffled runs. It worked each time, but it doubles the wait. Four of the five were the same missing line numbers, so DeepSeek needs the pinned numbers too. The fifth used all its room for thinking.

### SAME AS links

I read every link that code used, for one run of each set-up.

| | Links used | Wrong | Doubtful |
|---|---|---|---|
| S1 | 17 | 3 | 1 |
| S2 | 11 | 1 | 3 |
| S3 | 39 | 1 | 4 |
| S1x | 33 | 10 | 7 |
| S3x | 26 | 0 | 1 |
| S1n | 14 | 3 | 3 |
| S3n | 13 | 1 | 4 |

- **DeepSeek is good at this. Gemma finds fewer repeats and makes more mistakes**, most of all when the lines are shuffled. One wrong link from S1 joined "works abandoned: maintenance of community system is largest (6%)" to "works abandoned: sanitation is largest (53%)".
- **The rule that two facts are never repeats is not always right.** It blocked 11 links in S3's run. Six of them were rightly blocked, such as administrative and technical approval. The other five were real repeats. Four are in K11 (untied funds), where "Planned cost" and "Planned untied grants" are both on the list with the same amounts.
- **S2 lets repeats through**, because each call sees only a third of the lines. I counted this on 50 true pairs, found by S1 and S3. In the first run, 13 pairs had both lines in S2's 25, against 10 for S1 and 3 for S3. Code's own order had 6.

### The two prompt changes I tried

Both on the six tuning questions, three runs each. **I dropped both, so the prompt is your text, word for word.**

| | Lead points (of 13) S1 / S2 | Must-haves in the 25 (of 34) S1 / S2 | Unusual in the first 8 (of 4) S1 / S2 |
|---|---|---|---|
| Your text | 7.3 / 6 | 28.3 / 33.3 | 3.3 / 3.3 |
| Added: "The line with the total for what was asked, or the overall share, answers it directly." | 6 / 8.7 | 29 / 34 | 3.3 / 2 |
| ANSWERS 9-10 only "for the whole of what was asked"; 6-8 for "one part only" | 7 / 6 | 29.7 / 33 | 3.7 / 3 |
| Code's order | 10 | 34 | 0 |

The first change helped S2 on lead points but cost it unusual insights, and did nothing for S1.

## 5. Decisions needed

1. **Should the scores decide the order?** I recommend no. Keep code's first three lines on top and let the scores order the rest. It needs a small code change and a test on new questions, about USD 0.05.
2. **Which model?** I recommend Gemma in three calls. DeepSeek is steadier on must-haves and better at repeats, but it takes three times as long, costs ten times as much, and brings up no more unusual insights than picking does.
3. **Figures on the insight lines?** I recommend showing them to the writer but not to the judge. Today one switch covers both, so this also needs a small change.
4. **Should code find repeats itself?** I recommend yes, if you choose three calls. For example, "tied grants by sector" and "tied grants by theme" carry the same amounts for the same place. Code can see that. The same check would catch the repeated facts in K11. It would replace SAME AS, which works poorly on Gemma.
5. **Wording of the counts.** "In 9 of 16 blocks new works is largest" counts the blocks where it is *clearly* largest, by the mining's rule. By size alone the number is often higher. I kept the brief's wording. I recommend "clearly largest".

## 6. Cost, time and my own choices

**Cost:** USD 0.91 of the USD 1.00 allowed. The balance is now USD 16.23. All runs in the brief were done, and no repeat was cut.

**Checks**

- I worked out every figure on the insight lines a second time, with separate code, over 3,465 question set-ups: 187,765 lines, 195,409 amounts and shares, 9,921 different findings. **None was wrong.** The lists get about 11% longer.
- By size alone, more places agree than the line says for 3,521 of the 9,921 findings (see decision 5).
- With the figures turned off, all 3,465 lists are the same as WP-D23's.
- Gates 52 of 54 with the same two known reds. 341 existing tests and 130 picker tests pass.

**Other figures you asked for**

- **How the scores spread** (share of lines at each value, over all three runs):

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 ANSWERS | 7% | 7% | 8% | 3% | 17% | 16% | 12% | 8% | 17% | 5% |
| S1 MATTERS | 0% | 4% | 20% | 24% | 16% | 18% | 9% | 5% | 3% | 1% |
| S1 UNUSUAL | 0% | 10% | 10% | 11% | 8% | 17% | 20% | 18% | 7% | 1% |
| S2 ANSWERS | 6% | 6% | 11% | 8% | 11% | 17% | 9% | 15% | 10% | 6% |
| S2 MATTERS | 2% | 9% | 23% | 17% | 11% | 16% | 8% | 6% | 5% | 2% |
| S2 UNUSUAL | 3% | 14% | 11% | 11% | 6% | 10% | 18% | 17% | 10% | 1% |
| S3 ANSWERS | 4% | 9% | 12% | 17% | 18% | 14% | 9% | 8% | 9% | 1% |
| S3 MATTERS | 3% | 13% | 15% | 18% | 18% | 13% | 10% | 5% | 3% | 1% |
| S3 UNUSUAL | 2% | 3% | 8% | 13% | 21% | 25% | 16% | 9% | 4% | 0% |

- **The rest, for S1 / S2 / S3:**

| | S1 | S2 | S3 |
|---|---|---|---|
| Lines sharing the total of the 25th line, on average (most) | 8 (26) | 4.4 (13) | 6.2 (28) |
| How far a score moves between runs: ANSWERS, MATTERS, UNUSUAL | 0.31, 0.32, 0.38 | 0.25, 0.19, 0.25 | 0.72, 0.65, 0.67 |
| Same lines in the 25 between two runs | 88 to 92% | 91 to 95% | 84 to 87% |
| Lines dropped for ANSWERS, for each question | 9.5 | 7.6 | 8.4 |
| Lines dropped for MATTERS | 1.2 | 2.7 | 4.6 |
| Lines kept by the 9-or-10 rule | 0.3 | 0.1 | 0 |
| Lines left out as repeats | 1.8 | 1.0 | 2.3 |
| Average ANSWERS, facts against insights | 6.4 / 5.6 | 7.0 / 5.4 | 6.8 / 4.5 |
| Average MATTERS, facts against insights | 5.7 / 4.6 | 6.0 / 4.4 | 6.2 / 4.1 |
| Average UNUSUAL, facts against insights | 5.8 / 5.7 | 5.9 / 5.5 | 6.1 / 5.3 |
| Hand-over size in tokens, average (most) | 8,761 (12,732) | 8,899 (12,894) | 9,277 (12,758) |
| Points that got their detail, of about 25 | 21.3 | 20.6 | 19.1 |
| A topic's main line had to be put back | 6 of 36 | 3 of 36 | 4 of 36 |

- **Other ways to add up the same scores.** None changes the picture.

| | Must-haves in the 25 S1 / S2 / S3 | Lead points S1 / S2 / S3 | Unusual in the first 8 S1 / S2 / S3 |
|---|---|---|---|
| As decided | 55.3 / 59.7 / 62.7 | 12.3 / 10 / 15.3 | 6.3 / 5.3 / 3 |
| ANSWERS + MATTERS only | 56.3 / 60.7 / 63 | 14.7 / 12.3 / 17 | 6 / 5 / 3 |
| ANSWERS counted once | 55.3 / 59.7 / 63.3 | 12.3 / 10 / 15 | 6 / 6 / 3 |

**My own choices**

- The reply's shape pins each line's number. It was on for Gemma and off for DeepSeek in this test, because DeepSeek's host adds the shape to the prompt (4,500 more tokens for 39 lines).
- Leading groups say "34% in all", so that the share is not read as one block's share.
- A SAME AS that points to a later line counts as none. Two lines can be repeats only if they are about exactly the same names.
- The hand-over adds detail from the top and stops at the first one that does not fit. "[Name]" stands before a point only where the list covers several names.
- The picking rows (P1, P2) use WP-D22's prompt unchanged, on today's lists.
- The new setting `judge: step` is on "score" in `picker.yaml`; "pick" gives the old way. Nothing live reads this file's judge part.
- I ran all 12 questions once with your text before trying the two prompt changes. While tuning I looked closely at the six tuning questions only.
- One line in an existing test changed, from the old field for the first lines to the new one for the points.
