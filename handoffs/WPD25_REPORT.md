# WP-D25 report: fuller lines for small combinations, and hints for each sector

**23 December 2026. Offline test only. Nothing live changed and nothing was pushed.**

## 1. In short

- **Small combinations now get a real answer.** "Roads in Kalimela" says how many works there are, their stages, the plan and the spending. Every check passed.
- **The hints did not pass: two targets were missed, each by one question.** Names were right for 10 of the 12 words that the hints name (target 11). One question we can answer was declined (target 0).
- **They still help a great deal.** On the 25 new questions we can answer, names were right for 4 without hints and for 20 or 21 with them. Asset types were picked 12 or 13 times in 33 questions before, and twice now.
- **What still goes wrong has changed.** Gemma mostly no longer puts a word in the wrong place. It sometimes leaves the word out ("pensions", "mosquito control"), and the officer gets figures for the whole district.
- **My suggestion: keep the hints.** On the old questions every total is as good as WP-D24's worst run, or better, and an answer takes no longer.

## 2. Results

**The pass table: 33 new questions, three runs each.** ✘ = target missed.

| Measure | Target | Before hints, worst run | With hints: runs 1, 2, 3 | Worst |
|---|---|---|---|---|
| Names right, words in the hints (12) | 11 | 1 | 10, 10, 10 | **10 ✘** |
| Names right, words not in the hints (13) | 10 | 3 | 11, 10, 10 | 10 |
| Topic right (25) | 21 | 22 | 23, 23, 23 | 23 |
| Declined, of the 8 it should decline | 7 | 7 | 7, 7, 7 | 7 |
| Answerable question declined, old and new | 0 | 3 | 1, 1, 1 | **1 ✘** |
| Old questions (table below) | no worse | | | met |

**Every miss on the new questions, with hints**

| Question | What Gemma answered | Runs | What the officer would get |
|---|---|---|---|
| How are **anganwadis** doing in Koraput? | declined. Without hints it was right | all | nothing. We hold about 47 such works there |
| How are **pensions** being handled in Sundargarh? | Sundargarh only, General | all | the whole district's plan and spending, not the 26 Social welfare activities |
| What about **mosquito control** in Kandhamal? | Kandhamal only. In run 1 it gave Health, which is right | 2, 3 | the whole district's plan and spending |
| How are **playgrounds** doing in Ganjam? | asset type Recreational Facilities | all | a plan of Rs 2.69 crore. The right sector has Rs 4.55 crore |
| How much was spent on **culverts** in Khordha? | asset type Roads, Bridges & Culverts | all | Rs 88.4 lakh. Roads has Rs 85.4 lakh, so little harm |
| Are **LPG connections** being given? | the right sector, but the topic Training and beneficiaries | all | "no figure" twice, before anything useful |
| Sauchalaya ke liye paisa kaise milega? (should decline) | Sanitation, Grants and schemes | all | sanitation grants in all GPs, not how to get money. The same without hints |

**The old questions**

| Measure | WP-D24, worst run | Now, one run |
|---|---|---|
| Names right, 24 earlier questions | 24 | 24 |
| Names right, WP-D23's 20 | 17 | 18 |
| Names right, WP-D24's 20 | 17 | 19 |
| Topic right, both 20s | 20 and 20 | 20 and 20 |
| Declined, of 36 and of 10 | 36 and 9 | 36 and 10 |
| Must-haves on the list, of 64 | 58 (59 in the other two) | 58 |

- "Toilets", "latrines" and "street lights" now give the sector. No old question gave an asset type (3 or 4 a run before).
- **One old question got worse, once.** "What about toilets in Lahunipara block?" lost "toilets". I ran it twice more and it was right both times.
- Two old misses remain: "Bhedan", as expected, and "Are housing works finished in Sundergarh?". Gemma still adds the stage "completed" there, but the officer now gets a good answer (next section).

## 3. Small combinations: before and after

Before, each line ended "Too few to say more about."

| Question | Before | Now |
|---|---|---|
| Roads in Kalimela | 27 activities | 27 activities: 14 ongoing; 10 approved, not started; 3 completed. Planned cost Rs 52.2 lakh, spending Rs 19.7 lakh. |
| Untied grants in Khordha, 2022-2023 | 22 activities | 22 activities: all ongoing. Planned cost Rs 44.8 lakh, spending Rs 43.9 lakh. |
| Photos of roads in Kalimela | 27 activities | *As in the first row, and:* Works with a photo: 14 of 14 ongoing works. |
| Rural housing **finished** in Sundargarh | no activities | Completed: none of 15 activities. *Next line:* 15 activities: all approved, not started. Planned cost Rs 8.0 lakh, no spending. |
| Sanitation **finished** in Cuttack | no activities | Completed: none of 343 activities. *Then the usual facts about sanitation in Cuttack.* |
| **Compare** roads in Kalimela and Laxmipur | Kalimela GP: 27 activities; Laxmipur GP: 17 activities | *Line 1:* Kalimela GP. *(as in the first row)* *Line 2:* Laxmipur GP. 17 activities: 10 ongoing; 7 approved, not started. Planned cost Rs 16.7 lakh, spending Rs 10.3 lakh. |

**Checks.** Your four examples have the right figures. I worked out again every sector with every GP, block and district under 30, on every topic: 1,016 pairs, 51,324 facts, none wrong. WP-D23's wider audit, of the whole lists for 3,465 questions, also found nothing wrong. With a perfect reading, all 64 must-haves are on the lists, and none of 77 lists is too long.

## 4. Would hiding the asset types fix it?

- **No, it would not turn this into a pass.** Neither failed target involves an asset type: "anganwadis" was declined and "pensions" was left out.
- **It could fix two misses:** playgrounds and culverts. Both are in the set that already passed.
- **It could not fix the rest:** a word left out, a wrong topic, and a question that should be declined.

## 5. Choices, cost and time

- **Money:** USD 0.060 of the 0.10 allowed, for 316 calls. USD 17.16 is left on the account. One question costs about USD 0.0002.
- **Time:** 2.5 seconds for the middle question, with hints and without. WP-D24 measured 1.4, so the host was slower today. The hints add 297 tokens to about 1,250.
- **My choices:**
  - Stages are separated by semicolons, because "approved, not started" has a comma in it.
  - A named stage gets a line of its own, before the fuller line or the usual facts.
  - Shortfall and Falling behind add nothing, because the plan and the spending are already there.
  - For Grants, and for Training and beneficiaries, a first amount of nothing gives way to the next one. Otherwise a question on untied grants would be told "no planned tied grants".
  - The hints go only into the one-call prompt, not WP-D23's two-call prompts.
- **Other checks:** 52 of 54 gates with the same two known reds; 341 existing tests; 130 picker tests (99 and 31 new). With the hints left out, the prompt is exactly WP-D24's. WP-D23's audit script does not know the new wording and is outside the files I could change, so I ran a changed copy, kept off the repository.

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
