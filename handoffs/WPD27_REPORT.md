# WP-D27 report: ask what the question is about, first

**23 December 2026. Offline test only. Nothing live changed and nothing was pushed.**

## 1. In short

- **It did not pass, so the setting is off.** Two of the eight targets were missed, each by one question:
  - "How is ration being given in Hirlipali?" is declined. The target was that no such question is. It is declined without the new step too.
  - "How many people were trained in Kandhamal?" was right before and is now wrong, so one group of older questions is one below WP-D25.
- **It does do what it was built for.** With everyday words, names were right for 16 of 16 questions, against 8 without it. "Pensions", "mosquito control" and "anganwadis" are now right in every run.
- **Over all 120 questions that we can answer,** names and topic were both right for 114. Before, it was 102 or 103.
- **The new fault is serious.** Gemma takes "people were trained" as a kind of work and looks only at the training sector. For Barpali the officer would be told 3,420 trainees. The block has 36,048.
- **My suggestion: do not switch it on as it is.** Let the setting say that people trained are not a kind of work, then test that on a few new questions about training. I have not tried this, because the brief rules out changing the text.

## 2. Results

✘ = target missed. "Before" is WP-D25's prompt: one run today on the 36 new questions, and WP-D25's own worst run on the rest.

| Measure | Target | Before | Now: runs 1, 2, 3 | Worst |
|---|---|---|---|---|
| Names right, everyday words (16) | 14 | 8 | 16, 16, 16 | 16 |
| Names right, no subject (12) | 11 | 12 | 11, 11, 11 | 11 |
| Topic right, both sets (28) | 25 | 25 | 27, 27, 27 | 27 |
| Declined, of the 8 it should decline | 7 | 8 | 8, 8, 8 | 8 |
| Answerable question declined, both sets | 0 | 3 | 1, 1, 1 | **1 ✘** |
| "Pensions" and "mosquito control" | right in all 3 runs | never; 1 run of 3 | right in all 3 | met |
| WP-D25's 33: names, words in the hints (12) | 10 | 10 | 12, 12, 12 | 12 |
| … names, words not in the hints (13) | 10 | 10 | 12, 12, 12 | 12 |
| … topic (25), declined (8) | 23, 7 | 23, 7 | 25, 7 in each run | 25, 7 |
| Older 113: names, 24 earlier questions | 24 | 24 | 24 (one run) | 24 |
| … names, WP-D23's 20 | 18 | 18 | 19 (one run) | 19 |
| … names, WP-D24's 20 | 19 | 19 | 18 (one run) | **18 ✘** |
| … declined, of 36 and of 10 | 36, 10 | 36, 10 | 36, 10 (one run) | 36, 10 |
| … answerable question declined | 0 | 0 | 0 (one run) | 0 |

**Every miss with the new prompt**

| Question | What Gemma answered | Runs | What the officer would get |
|---|---|---|---|
| How is **ration** being given in Hirlipali? | the right sector, Public distribution system, but no topic, so declined | all 3 | nothing. We hold 4 such activities there |
| How many **people were trained** in Barpali? | Barpali, and the sector Technical training | all 3 | 3,420 trainees, for that sector. The block has 36,048 |
| How many **people were trained** in Kandhamal? | the same | 1, and both repeats | 274 trainees, for that sector. The next line has the district's 742 |
| **Pani tanki** ka kaam kahan ruka hua hai? (where is water tank work stuck) | Drinking water, and the stage "ongoing" | all 3 | only the 546 ongoing works of 1,381. The 55% that have not started are left out. WP-D25 had this right |
| Sauchalaya ke liye paisa kaise milega? (should decline) | Sanitation, Grants and schemes | all 3 | sanitation grants in all GPs. The same as in WP-D25 |
| How is spending in **Bhedan**? | no place, as expected | 1 | figures for all GPs |
| Are housing works **finished** in Sundergarh? | Rural housing, and the stage "completed" | 1 | a good answer: "Completed: none of 15 activities" |

- WP-D25's misses on playgrounds, culverts, LPG connections and toilets in Lahunipara are right now too.
- **Asset types:** picked in none of the 322 replies. In WP-D25 it was 2 of 33 questions in every run.
- **Must-haves on the list:** 58 of 64, as in WP-D25.

## 3. The subject itself

- Every reply had a subject field, written first. It held a subject for 115 of the 182 questions, and never changed between runs.
- **Made up, with harm:** "people were trained" (Barpali and Kandhamal), as above.
- **Made up, no harm:** "work" (Where is work stuck?) and "photo evidence" (What does the analysis say about photo evidence?). Neither was matched to a name, code logged both, and the answers were right.
- **Wrong:** no others. Every real subject in a question that we can answer reached a sector.
- **Not placed:** the two above, and seven in questions that were rightly declined: rainfall, crime rate, land prices, buses, cyclones, "a letter to the collector" and "translate this page into Odia".

**Two right answers in the key are too kind.** I scored them as written, but the officer would be badly served:

- **Poultry in Mendarajpur.** Gemma chose Animal husbandry, which the key accepts for its name. It has no activities there, so the officer reads "No activities". The 8 poultry works are under Poverty allevation programme.
- **Weaving in Hirlipali.** Gemma chose Khadi, with 2 activities. Another 8 weaving works are under Poverty allevation programme.

## 4. Choices, cost and time

- **Money:** USD 0.084 of the 0.10 allowed, for 361 calls. The account itself fell by USD 0.096. I cannot see what the other 0.012 was; other sessions use the same account. USD 16.01 is left.
- **Time:** 1.8 seconds for the middle question, and the same today with WP-D25's prompt. WP-D25 measured 2.5, so the host was faster today. The new step adds 116 tokens to about 1,550.
- **My choices:**
  - There is still one template. The parts about the subject are marked, and code takes them out when it is not asked.
  - The setting stays in the settings file, switched off, with a note on how to switch it on.
  - "Shares a word" is taken literally, apart from capitals and punctuation. A subject that is not placed is logged for declined questions too.
  - One older question got worse (people trained in Kandhamal), so only that one was run twice more.
- **Other checks:** 52 of 54 gates with the same two known reds; 341 existing tests; 140 picker tests (130 and 10 new). With the setting off, the prompt is exactly WP-D25's for all 182 questions.

## Appendix: the final prompt, for "How are pensions being handled in Sundargarh?"

This is with the setting on. It is now off.

```
You are reading a question from an officer of the Panchayati Raj and Drinking Water Department in Odisha, India. The department works through gram panchayats (GPs), which are village councils. GPs sit inside blocks, and blocks sit inside districts.

Every year each GP makes a plan. Our records have one row for each activity in those plans, such as repairing a road or holding a training. A row can say:
- Where and when: GP, block, district, year
- What it is for: sector (such as Roads), theme and type of work. Every activity has a sector. Many have no asset type recorded.
- Its money: planned cost, money sanctioned, money spent, and the scheme or grant that pays for it
- Its progress: stage of work, approvals, photos
- People: for some activities, the number of trainees or beneficiaries

The records are about planned works. They do not say what exists in a village or how good a service is.

Question: How are pensions being handled in Sundargarh?

Names in our records:
district: Bargarh; Cuttack; Ganjam; Kandhamal; Khordha; Koraput; Malkangiri; Rayagada; Sundargarh
sector:
- Administrative & Technical Support: staff wages, office bills, internet, audit fees
- Agriculture: help for farmers, farm produce, soil, farm bunds
- Animal husbandry: poultry farms, animal health centres
- Cultural activities
- Drinking water: piped water, tube wells, rainwater harvesting
- Education: school furniture, uniforms, mid-day meals
- Family welfare
- Fisheries: fish farming
- Fuel and fodder: cooking gas connections, firewood
- GP Office Infrastructure: panchayat bhawan, store rooms, office Wi-Fi
- Health: health sub-centres, health cards, kitchen gardens, cleanliness drives, care in pregnancy
- Khadi: handloom, weaving centres
- Land improvement: land levelling, check dams, paver blocks
- Libraries: books, journals
- Maintenance of community system: community halls, boundary walls, crematoriums
- Markets and fairs: markets, bathing ghats
- Non-conventional energy sources: biogas units
- Poverty allevation programme: self-help groups, cattle and goats, job scheme works
- Public distribution system: food ration benefits
- Roads: village roads, concrete roads
- Rural electrification: street lights, household electricity connections
- Rural housing: houses under government schemes
- Sanitation: toilets, drains, soak pits, compost, waste
- Small-scale industries: processing units
- Social forestry and farm forestry: tree planting
- Social welfare: pensions, help for people with disabilities
- Technical training and vocational education: skill training, career counselling
- Water Conservation: water bodies, drip irrigation, water treatment
- Welfare of the weaker sections: help for migrant workers and sanitation workers
- Women and child development: child nutrition, anganwadis
theme: Theme 1 - Poverty Free and Enhanced Livelihoods Village; Theme 3 - Child Friendly Village; Theme 4 - Water Sufficient Village; Theme 5 - Clean and Green Village; Theme 6 - Self-sufficient Infrastructure in Village; Theme 8 - Village with Good Governance
scheme: 5th State Finance Commission; Own Funds; XV Finance Commission
grant type: other grants; tied grants; untied grants
fund component: Basic Grant (untied); DEVOLUTION OF FUND; GRANT-IN-AID; NON CFC/SFC; Own Funds; Tied Grant
year: 2020-2021; 2021-2022; 2022-2023; 2023-2024; 2024-2025; 2025-2026
stage: approved, not started; under approval; abandoned; completed; ongoing
type of work: maintenance works; new works; upgrade works
asset type: Banking Facilities; Buildings; Community Sanitation; Computers and peripherals; Drinking water supply equipment; Drinking water supply structure; Education Facilities; Electrical Installation and Equipment; Electrification; Faecal Sludge Management; Grey water management; Household Sanitation; Irrigation Sources; Land; Liquid Waste Management; Medical & Health Facilities; Medical Supplies; Movable Sanitation Asset; Office Equipment; Other Public/Social; Plastic Waste Management; Pond & Reservoir; Recreational Facilities; Roads, Bridges & Culverts; Sanitation & Sewerage Facilities; Solid Waste Management; Water Sources & Structures
The words after a sector are examples of what is filed under it. Use them to place everyday words, and words in other languages, even if the exact word is not there. Give only the sector's name.
The names of GPs and blocks are not listed.

1. "subject": What kind of work is the question about? Copy the words from the question: the thing being built, repaired, provided or run. Leave out places, years, money and progress. If it is about all works, or names no kind of work, give "". In "How much was spent on libraries?" it is "libraries". In "How much was spent this year?" it is "".

2. List every GP, block, district, sector, theme, scheme, grant type, fund component, year, stage, type of work or asset type that the question mentions. The subject always counts as mentioned, even if it is not a name in the lists: give the sector it is filed under. For each one give:
   "words": the words exactly as they are written in the question
   "kind": which kind it is, or "not said" if you cannot tell
   "name": the matching name from the lists above. Correct the spelling. If the question uses an everyday word, give the closest name. If two names fit, use the one from the earlier list. For a kind that is not listed, give the name with its spelling corrected. If nothing fits, give "".
   Do not list a word that only describes a topic in step 3.

3. Choose up to 3 topics that the question is about, by number:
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

Reply with JSON only: {"subject": "...", "names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}
```
