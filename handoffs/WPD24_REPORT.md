# WP-D24 report: a better prompt for reading the question

**23 December 2026. Offline test only. Nothing live changed and nothing was pushed.**

## 1. In short

- **It did not pass, by one question in one run.** Names were right for 18, 17 and 18 of the 20 new questions. The target is 18 in the worst run. The other three targets were met.
- **It is much better than before.** It now declines all 36 of the earlier questions it should decline (33 before). It never declined a question we can answer. It is still fast: about 1.4 seconds.
- **What still goes wrong is mostly three everyday words.** "Latrines", "toilets" and "street lights" are sometimes read as an asset type instead of a sector.
- **These mistakes matter more than the score shows.** "Latrines in Koraput" counts as a harmless miss, but the officer would be told "3 activities. Too few to say more about". We hold 217 sanitation activities there.

## 2. Results

**The pass table: 30 new questions, three runs.** ✘ = target missed.

| Measure | Target | Run 1 | Run 2 | Run 3 | Worst |
|---|---|---|---|---|---|
| Names right, questions 1 to 20 | 18 | 18 | 17 | 18 | **17 ✘** |
| Topic right, questions 1 to 20 | 17 | 20 | 20 | 20 | 20 |
| Declined, questions 21 to 30 | 9 of 10 | 9 | 9 | 9 | 9 |
| Answerable question declined, old and new (67) | 0 | 0 | 0 | 0 | 0 |

One wrong name in each run (question 6) is of the "harmless" kind.

**The old questions, worst of three runs.**

| Measure | WP-D23 (G1) | Now |
|---|---|---|
| Names right, 24 earlier questions | 24 | 24 |
| Names right, WP-D23's 20 | 15, and 3 more harmless | 17, and 1 more harmless |
| Topic right, WP-D23's 20 | 20 | 20 |
| Declined, of 36 | 33 | 36 |
| Must-haves on the list, of 64 | 56 | 58 (59 in two runs) |
| Seconds: middle / 19 in 20 under / slowest | 1.3 / 2.3 / 3.3 | 1.4 / 2.3 / 6.1 |

Five of the lost must-haves are in "How are untied funds being used?". It is now read as Grants and schemes, which is right, but that topic does not bring the sanctioned money.

**Every miss.** The last column is what our code would put first for that reading.

| Question | What Gemma answered | Runs | What the officer would get |
|---|---|---|---|
| New 6. How are latrines coming along in Koraput? | asset type Household Sanitation (harmless) | all | 3 activities, not 217 |
| New 7. Is anything being done about street lights in Bargarh? | asset type Electrical Installation and Equipment. In runs 1 and 3 it gave the right sector | 2 | 3 activities, not 33 |
| New 11. Are housing works finished in Sundergarh? | the right sector and district, plus the stage "completed" | all | "no activities". There are 15, none completed |
| New 25. Is the road to Dutimendi in good condition? | General, for Roads in Dutimendi. It should decline | all | 4 activities, then Dutimendi's plan and spending |
| Old 4. How is spending in Bhedan? | "Bhedan", unchanged. Expected | all | spending in all GPs |
| Old 6. How much is spent on toilets? | asset type Household Sanitation (harmless) | all | Rs 15.3 lakh, not Rs 4.74 crore |
| Old 8. Are street lights getting money? | asset type Electrical Installation and Equipment. In run 3 it gave Electrification, which is right | 1, 2 | 11 activities, not 173 |

**One answer in your table may be unfair.** Question 13 accepts the stage word ("abandoned"), but question 11 does not accept "finished". I scored it as written. If it were accepted, names would be 19, 18 and 19: a pass. I would still call it a miss, because the officer would read "no activities".

## 3. What each change did

Each step ran once on the 83 old questions, so a difference of one question may be chance.

- **Background (A) did most of the work.** All 36 were declined at once, including "How many schools are there in Khordha?". "Toilets" became Sanitation in two of three questions. It made one topic worse, which B then put right.
- **Topic meanings (B) gave better topics.** "Where is money planned but not spent?" is now Shortfall, and "How are untied funds being used?" is now Grants and schemes. But Gemma now adds General next to the right topic more often: 1 old question in WP-D23, 5 after this step, 7 or 8 with the full prompt. The list then mixes in general lines.
- **"We count works, not things" (C) showed no gain here,** because all 36 were already declined. I did not test the new questions without it, so I cannot say if it helped there.

## 4. Would a second opinion on topics help?

- **It could fix one miss:** the road to Dutimendi, which is a topic mistake. It might also remove the extra General.
- **It could not fix the others:** they are mistakes about names, and names is the target that failed. A second opinion would not have turned this into a pass.
- **What I recommend instead:** keep this prompt, and add everyday words to the settings: toilets and latrines mean Sanitation, street lights mean Rural electrification. Code checks that list before it uses Gemma's name; "15th Finance Commission" already works this way. It adds no call and no time. The brief said not to work around these words, so I have not done it. It needs your decision, and a test on new questions.

## 5. Choices, cost and time

- **Money:** USD 0.085 of the 0.10 allowed, for 591 calls. USD 17.22 is left on the account. One question costs about USD 0.0002.
- **Time:** in the step tests, four calls waited 9 to 37 seconds at the host. The live service will need a time limit.
- **My choices:** the three texts go only into the one-call prompt, and WP-D23's two-call prompts stay as they were. The new questions went into the key file only after the prompt was final.
- **Checks:** 52 of 54 gates with the same two known reds; 341 existing tests; 99 picker tests (94 and 5 new). With the three texts left out, the prompt is exactly WP-D23's.

## Appendix: the final prompt, for "How are toilets doing in Cuttack?"

```
You are reading a question from an officer of the Panchayati Raj and Drinking Water Department in Odisha, India. The department works through gram panchayats (GPs), which are village councils. GPs sit inside blocks, and blocks sit inside districts.

Every year each GP makes a plan. Our records have one row for each activity in those plans, such as repairing a road or holding a training. A row can say:
- Where and when: GP, block, district, year
- What it is for: sector (such as Roads), theme and type of work. Every activity has a sector. Many have no asset type recorded.
- Its money: planned cost, money sanctioned, money spent, and the scheme or grant that pays for it
- Its progress: stage of work, approvals, photos
- People: for some activities, the number of trainees or beneficiaries

The records are about planned works. They do not say what exists in a village or how good a service is.

Question: How are toilets doing in Cuttack?

Names in our records:
district: Bargarh; Cuttack; Ganjam; Kandhamal; Khordha; Koraput; Malkangiri; Rayagada; Sundargarh
sector: Administrative & Technical Support; Agriculture; Animal husbandry; Cultural activities; Drinking water; Education; Family welfare; Fisheries; Fuel and fodder; GP Office Infrastructure; Health; Khadi; Land improvement; Libraries; Maintenance of community system; Markets and fairs; Non-conventional energy sources; Poverty allevation programme; Public distribution system; Roads; Rural electrification; Rural housing; Sanitation; Small-scale industries; Social forestry and farm forestry; Social welfare; Technical training and vocational education; Water Conservation; Welfare of the weaker sections; Women and child development
theme: Theme 1 - Poverty Free and Enhanced Livelihoods Village; Theme 3 - Child Friendly Village; Theme 4 - Water Sufficient Village; Theme 5 - Clean and Green Village; Theme 6 - Self-sufficient Infrastructure in Village; Theme 8 - Village with Good Governance
scheme: 5th State Finance Commission; Own Funds; XV Finance Commission
grant type: other grants; tied grants; untied grants
fund component: Basic Grant (untied); DEVOLUTION OF FUND; GRANT-IN-AID; NON CFC/SFC; Own Funds; Tied Grant
year: 2020-2021; 2021-2022; 2022-2023; 2023-2024; 2024-2025; 2025-2026
stage: approved, not started; under approval; abandoned; completed; ongoing
type of work: maintenance works; new works; upgrade works
asset type: Banking Facilities; Buildings; Community Sanitation; Computers and peripherals; Drinking water supply equipment; Drinking water supply structure; Education Facilities; Electrical Installation and Equipment; Electrification; Faecal Sludge Management; Grey water management; Household Sanitation; Irrigation Sources; Land; Liquid Waste Management; Medical & Health Facilities; Medical Supplies; Movable Sanitation Asset; Office Equipment; Other Public/Social; Plastic Waste Management; Pond & Reservoir; Recreational Facilities; Roads, Bridges & Culverts; Sanitation & Sewerage Facilities; Solid Waste Management; Water Sources & Structures
The names of GPs and blocks are not listed.

1. List every GP, block, district, sector, theme, scheme, grant type, fund component, year, stage, type of work or asset type that the question mentions. For each one give:
   "words": the words exactly as they are written in the question
   "kind": which kind it is, or "not said" if you cannot tell
   "name": the matching name from the lists above. Correct the spelling. If the question uses an everyday word, give the closest name. If two names fit, use the one from the earlier list. For a kind that is not listed, give the name with its spelling corrected. If nothing fits, give "".
   Do not list a word that only describes a topic in step 2.

2. Choose up to 3 topics that the question is about, by number:
1. Number of activities: how many works were planned
2. Planned cost: how much the planned works are expected to cost
3. Spending: money actually spent
4. Shortfall: money planned but not yet spent
5. Sanctioned money: money formally approved for a work
6. Stage of work: whether work is approved, ongoing, completed or abandoned
7. Missing records: activities with no sanction record, or with other details not recorded
8. Grants and schemes: tied and untied grants, and the schemes that pay for the work
9. Approvals: administrative and technical approval
10. Photo evidence: photos uploaded to show progress
11. Training and beneficiaries: people trained, and people expected to benefit
12. Falling behind: work or spending that is late or incomplete
13. General: how a place or thing is doing overall, or what was found about it
0. None of these

Our records are about works and other activities that GPs planned: how many, their money, their stage and their records. They hold only what the topics name. If the question asks for some other fact, the answer is 0, even when it names a place or thing in our records. We count works, not things that exist. "How many wells are there?" is 0. "How many works on wells are planned?" is not 0. "General" is only for a question about how a place or thing is doing overall, or what was found about it.

Reply with JSON only: {"names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}
```
