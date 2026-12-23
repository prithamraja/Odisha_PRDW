# WP-D23 report: what happens before the judge

**23 December 2026. Offline test only. Nothing live changed and nothing was pushed.**

## 1. In short

- **The list works.** With the question read correctly, all 64 must-have points from WP-D22 are on the list, no list is too long, and every figure was right when worked out again.
- **Reading the question is close, but no set-up meets every target.** All three choose the right topic for all 20 new questions and never refuse a question we can answer.
- **I recommend G3** (one call, reasoning high). It misses one target; the other two miss two each. It is slow: about 16 seconds a question, against about 1.
- **What G3 gets wrong:** it answers "How many schools are there in Khordha?" with a count of planned *activities*. All three set-ups fail to read "Bhedan" as Bheden.
- **A faster route may exist.** Most of G1's name mistakes come from two everyday words, "toilets" and "street lights". Two lines in the settings should fix them. This is not tested (decision 1).

## 2. Results against the targets

**Reading: the worst of three runs.** G1 = one call, no reasoning. G2 = two calls at once, no reasoning. G3 = one call, reasoning high. "Refused" means the reading step says our records cannot answer this. ✘ = target missed.

| Measure | Target | G1 | G2 | G3 |
|---|---|---|---|---|
| Names right, WP-D22's 24 | 24 | 24 | 24 | 24 (two runs) |
| Names right, new questions 1–20 | 18 | **15 ✘** | **16 ✘** | 18 |
| Topic right, new questions 1–20 | 17 | 20 | 20 | 20 |
| Refused, WP-D22's 30 | 27 | 29 | **26 ✘** | 29 |
| Refused, new questions 21–26 | 5 of 6 | **4 ✘** | 6 | **4 ✘** |
| Answerable question refused | 0 | 0 | 0 | 0 |
| Seconds: middle / 19 in 20 under / slowest | | 1.3 / 2.3 / 3.3 | 1.4 / 2.2 / 3.8 | 15.8 / 40 / 100 |
| Must-haves on the list with this reading, of 64 | report | 56 | 54 | 61 |

**The misses.** They were the same in every run, except where noted.

| Question | What happened | Set-ups |
|---|---|---|
| 4 How is spending in Bhedan? | Bheden not found; answers for all GPs | all |
| 6 How much is spent on toilets? · 11 How are toilets doing in Cuttack? · 15 What about toilets in Lahunipara block? | read as an asset type, not the sector Sanitation. Household Sanitation counts as harmless | G1 all three (harmless); G2 question 6 (harmless); G3 question 15 in one run |
| 8 Are street lights getting money? | read as electrical equipment | G1, G2 |
| 18 Where is work stuck? | "stuck" read as the stage "ongoing" | G2 |
| 21 How many toilets are there in Cuttack? · 22 How many schools are there in Khordha? · Extra 1 How many hospitals are there in Ganjam? | not refused | G1, G3 |
| How do I apply for a house…? · Write a letter to the collector… · What did the Chief Minister say…? · Translate this page into Odia? | not refused | G2 |

With G3's reading, three must-haves are lost. Two are in "Is drinking water getting its share of the money?", which is read as Spending only. One is in "How are untied funds being used?".

**The list, code only.**

| Check | Target | Result |
|---|---|---|
| Must-haves on the list, perfect reading | 64 | 64 (43 in a line, 21 in the notes under a line) |
| Questions 11–16 open with the facts about both names | all 6 | 11, 12 and 15 do. 13, 14 and 16 open with one count line about both names instead, because they have under 30 activities (the agreed rule) |
| Question 14: one count line, then Laxmipur | yes | yes (17 activities) |
| No list over 60 insights or 20 facts | all | all 32 |
| Every figure worked out again | none wrong | none wrong: 3,465 questions, 245,668 figures in fact lines, 2 million shares and rates, 1.6 million amounts attached to insights |
| Made-up table, changed data, fewer roles, no sample words | pass | pass (94 tests) |
| Gates and existing tests | as before | as before: 52 of 54 with the same two known reds; 341 tests |

## 3. Three worked questions

The first ten lines of each list are in Appendix A. They are for a perfect reading; G3 read the first two exactly so.

| Question | Read as | The list opens with | Then |
|---|---|---|---|
| How are toilets doing in Cuttack? | Sanitation + Cuttack district, General | 15 facts on sanitation in Cuttack, ranked against sanitation in the other districts | 5 facts on Cuttack; 6 insights on both; 54 insights on Cuttack |
| Is Laxmipur behind on anything? | Laxmipur GP, Falling behind | shortfall, stage of work, missing records, works with a photo | its other facts, then its insights |
| Where is money planned but not spent? | no name, Shortfall. G3 chose Planned cost and Spending as well, and kept all 7 must-haves | the four shortfall facts, then where each is most uneven | 60 insights for all GPs |

## 4. Names not in our records

It happened in 3 of the 20 new answerable questions, in every run, and in none of WP-D22's 24. The officer is told nothing, as you ruled. It is logged.

| Asked | The officer would have seen |
|---|---|
| How is Nayagarh district doing? | an answer about all GPs together |
| Compare Puri and Cuttack | an answer about Cuttack alone |
| How is spending in Bhedan? | spending in all GPs, although we do hold Bheden |

## 5. Decisions needed

1. **Which set-up?** I recommend G3 for now, and one more small test before it is built in: G1 with "toilets = Sanitation" and "street lights = Rural electrification" in the settings, on new questions. If that works, reading takes about 1 second. G1 also chose weaker topics on two older questions, so the test should cover topics too.
2. **"How many schools are there?"** Today the officer gets a count of planned activities. I recommend refusing, and adding one line about this to the prompt in that same test.
3. **Under 30 activities.** "How much was spent on roads in Kalimela?" gets "27 activities. Too few to say more about", with no amount. I recommend that this line also gives the planned and spent totals.
4. **Three names together.** "Untied funds in Khordha in 2022-2023" has 22 activities, so the list goes straight to Khordha. Untied grants in Khordha over all years has 159. I recommend dropping the year first, then the grant type.
5. **Say what the answer is about.** An answer for all GPs can pass for an answer about Nayagarh. I recommend that every answer names the place it covers. That is not a "could not find" line, so your ruling stands.

## 6. Cost, time and choices

- **Money:** USD 0.184 of the 0.20 allowed; USD 2.06 is left on the account. One question costs about USD 0.0001 with G1 or G2 and 0.0005 with G3.
- **Time:** the code needs about 0.3 seconds to build a list, 0.7 at most.
- **Prompt changes:** I tried the two that were allowed. Neither helped, so the prompts are the brief's own wording.
- **Not complete:** G3's third run left out 27 questions (WP-D22's 24 and 3 older ones), to stay under the limit. Both earlier runs had them all right on names.
- **Not checked:** I did not re-mine the insights, so "in most districts" still rests on the earlier mining.

## Appendix A: the first ten lines of each list

**How are toilets doing in Cuttack?** Heading: *Facts: Sanitation in Cuttack district*

1. Planned cost: Rs 91.7 lakh, 7% of the total for Sanitation in all GPs together, 5th largest of 9 districts. Asset type Sanitation & Sewerage Facilities: 19% of it, with 3% of the activities.
2. Spending: Rs 23.6 lakh, out of Rs 91.7 lakh planned cost, 3rd smallest of 9 districts. 2022-2023: 31% of it, with 5% of the activities.
3. Shortfall: Rs 68.1 lakh below plan; 26% of the plan is spent, 2nd lowest of 9 districts (36% for Sanitation in all GPs). Work for the general category: 34% of it, with 13% of the activities.
4. Stage of work: most are approved, not started (60%). Abandoned: 102 (30%, the highest of 9 districts); that is 102 of the 224 for Sanitation in all GPs together, with 16% of those activities.
5. Missing records: 308 of 343 activities (90%) have no sanction record, the highest of 9 districts; they hold 95% of the shortfall.
6. Number of activities: 343 activities, 16% of the total for Sanitation in all GPs together, 2nd largest of 9 districts. Asset type Household Sanitation: 66% of them, against 25% for Sanitation in all GPs.
7. Sanctioned money: Rs 27.1 lakh; 87% of it is spent, 3rd highest of 9 districts (77% for Sanitation in all GPs). 2023-2024: 19% of it, with 6% of the activities with a figure.
8. Planned tied grants: Rs 79.7 lakh, 9% of the total for Sanitation in all GPs together, 5th largest of 9 districts. 2021-2022: 19% of it, with 5% of the activities.
9. Planned untied grants: Rs 12.0 lakh, 3% of the total for Sanitation in all GPs together, 4th smallest of 9 districts. Govindapur GP: 95% of it, with 51% of the activities.
10. Administrative approval: 35 of 35 activities with a sanction record (100%), against 100% for Sanitation in all GPs.

**Is Laxmipur behind on anything?** Heading: *Facts: Laxmipur GP*

1. Shortfall: Rs 1.61 crore below plan; 52% of the plan is spent, 5th highest of 20 GPs (33% across all GPs). Drinking water: 30% of it, with 8% of the activities.
2. Stage of work: most are approved, not started (79%).
3. Missing records: 642 of 808 activities (79%) have no sanction record, 7th lowest of 20 GPs; they hold 90% of the shortfall.
4. Works with a photo: 158 of 167 ongoing works (95%), 2nd highest of 20 GPs (78% across all GPs).
5. Number of activities: 808 activities, 6% of the total for all GPs together, 4th largest of 20 GPs. 2024-2025: 33% of them, against 27% across all GPs.
6. Planned cost: Rs 3.36 crore, 4% of the total for all GPs together, 8th largest of 20 GPs. Work for the general category: 57% of it, with 23% of the activities.
7. Spending: Rs 1.75 crore, out of Rs 3.36 crore planned cost, 3rd largest of 20 GPs. Maintenance works: 25% of it, with 7% of the activities.
8. Sanctioned money: Rs 1.88 crore; 91% of it is spent, 5th highest of 19 GPs (83% across all GPs). Asset type Water Sources & Structures: 17% of it, with 11% of the activities with a figure.
9. Planned tied grants: Rs 85.2 lakh, 5% of the total for all GPs together, 10th largest of 20 GPs. Sanitation: 52% of it, with 14% of the activities.
10. Planned untied grants: Rs 2.51 crore, 4% of the total for all GPs together, 9th largest of 20 GPs. Public works: over 99% of it, with 68% of the activities.

**Where is money planned but not spent?** Heading: *Facts: All GPs together*

1. Shortfall: Rs 51.96 crore below plan; 33% of the plan is spent. Maintenance works: 29% of it, with 10% of the activities.
2. Sanctioned money: Rs 28.84 crore; 83% of it is spent. Theme 6 - Self-sufficient Infrastructure in Village: 39% of it, with 31% of the activities with a figure.
3. Stage of work: most are approved, not started (80%).
4. Missing records: 10,603 of 12,704 activities (83%) have no sanction record; they hold 90% of the shortfall.
5. Shortfall, by asset type: asset type Buildings 12%, asset type Water Sources & Structures 8% and asset type Roads, Bridges & Culverts 8% hold the most. Share of plan spent: lowest asset type Irrigation Sources 4%, asset type Liquid Waste Management 17%, asset type Recreational Facilities 26%; highest asset type Education Facilities 63%, asset type Sanitation & Sewerage Facilities 54%, asset type Drinking water supply structure 52%.
6. Sanctioned money, by asset type: asset type Buildings 21%, asset type Water Sources & Structures 13% and asset type Roads, Bridges & Culverts 12% hold the most. Share of sanctioned money spent: lowest asset type Community Sanitation 74%, asset type Drinking water supply structure 78%, asset type Recreational Facilities 79%; highest asset type Roads, Bridges & Culverts 92%, asset type Electrification 89%, asset type Education Facilities 86%.
7. Approved, not started: 10,108 of 12,704 activities (80%), 80% of the shortfall. Work for everyone: 91% of them, against 82% across all GPs.
8. Missing records: 8,439 of 12,704 activities (66%) have no asset type recorded; they hold 36% of the shortfall.
9. Shortfall, by GP: Biswamathpur GP 14%, Kalimela GP 11% and Bheden GP 11% hold the most. Share of plan spent: lowest Biswamathpur GP 16%, Dutimendi GP 17%, Bheden GP 22%; highest Barimunda GP 61%, Andhrua GP 59%, Bhatigaon GP 58%.
10. Sanctioned money, by sector: Drinking water 27%, Sanitation 20% and Roads 11% hold the most. Share of sanctioned money spent: lowest Maintenance of community system 68%, Sanitation 77%, Women and child development 78%; highest Roads 92%, Social welfare 92%, Education 91%.

## Appendix B: choices the brief did not cover

**Reading**
- The same words read as two kinds of name: the kind earlier in the settings wins.
- When only a second kind has several names ("toilets and roads in Cuttack"), those stand side by side and the place narrows them.
- A district and a block inside it: the wider one is dropped. If one is not inside the other, each is shown alone.
- I also ran three older questions whose readings the list checks needed.

**The two prompt changes I tried, both dropped**
- "If names in two lists fit, use the one from the earlier list, even when the later one looks closer."
- "Use a name from the last list (asset type) only when no other list has a name that covers the word."
- Both aimed at "toilets", which went on being read as an asset type.

**Facts**
- Two or three topics take turns.
- When two names are compared, under 30 activities in either one counts as thin.
- Room left over goes to the place's other facts. With a General question, 15 facts about both names and 5 about the place fill the 20, so the subject everywhere gets no facts, only insights.
- "No place named" includes a question about one subject ("How is drinking water doing?").

**Insights**
- An insight counts as "about both" only if its sentence speaks of both names.
- A place with many insights leaves no room for the subject everywhere: "toilets in Cuttack" gets none on sanitation in all GPs. This follows from the agreed order, so I left it.
- An insight that rests on several findings takes the best score among them.
- 41 of 2,250 insights repeat a fact and became a note on it. Your brief's rough count was 39 of 2,239.
- The figure check now also covers the amounts attached to insights. WP-D22's did not.

**For the next package:** the judge's prompt still says "Patterns", while the list now says "Insights".
