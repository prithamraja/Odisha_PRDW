# WP-D28 report: places by spelling, the subject step, and new topic descriptions

**24 December 2026. Offline test only. Nothing live changed and nothing was pushed.**

## 1. In short

- **Neither new version passed, so both are off.** The prompt is today's, to the letter. (V1 = places by spelling and the subject step. V2 = V1 with the new topic descriptions.)
- **Places by spelling worked.** With no district listed, 15 of the 16 place questions were read rightly, against 14 today. No place that we do not hold was read as one we do.
- **The new example did not cure the training fault.** For "How many people were trained in Kandhamal?" Gemma now writes no subject, as asked. Then it adds the sector Technical training anyway. The officer first reads 274 trainees; the district has 742. This fault is behind every target that V1 missed.
- **V2 is only a little better on the hard topics** (20 of 24 at worst, against 19). It also reads "How are untied funds being used?" as a general question, which today's prompt gets right.
- **Still, both read more of the 236 questions right:** 221 each, against 209 today.
- **Neither GLM 5.3 nor Muse Spark Open is worth its extra cost for this step.** They cost 6 and 9 times as much as Gemma and got 219 and 218 right.
- **My suggestion is one small rule in code:** when Gemma writes no subject, ignore a sector that it adds by itself. On the replies we have, this corrects Kandhamal and most of the training questions, and harms none. V2 would then miss only the topic target. V1 would miss the training target by one question in one run. I have not built it, and it needs new questions for a fair test.

## 2. Results

Worst run of each. ✘ = target missed. Today's prompt ran once on the new questions, the others 3 times. The old questions ran once; today's figures for them are from WP-D25 and WP-D27.

| Measure | Target | Today | V1 | V2 | GLM, V2 | Muse, V2 |
|---|---|---|---|---|---|---|
| Names right, places (16) | 14 | 14 | 15 | 15 | 15 | 15 |
| Place we do not hold, read as one we do | 0 | 0 | 0 | 0 | 0 | 0 |
| Names right, people and training (8) | 7 | 6 ✘ | 5 ✘ | 5 ✘ | 4 ✘ | 5 ✘ |
| "People trained": Barpali, Kandhamal | both | both | Kandhamal wrong ✘ | Kandhamal wrong ✘ | Barpali wrong ✘ | both |
| Names right, harder topics (24) | 22 | 24 | 24 | 24 | 23 | 20 ✘ |
| Declined, of 6 it should decline | 5 | 6 | 6 | 6 | 5 | 6 |
| Answerable question declined * | 0 | 3 ✘ | 0 | 0 | 0 | 1 ✘ |
| Everyday words (16; 12; 13) | 14; 10; 10 | 8 ✘; 10; 10 | 16; 12; 12 | 16; 12; 12 | 13 ✘; 12; 10 | 16; 12; 12 |
| Older 113: names (24; 20; 20) | as today | 24; 18; 19 | 24; 19; 18 ✘ | 24; 19; 18 ✘ | 24; 19; 19 | 23 ✘; 19; 19 |
| … topics (43) | as today | 43 | 43 | 41 ✘ | 43 | 42 ✘ |
| … declined (36; 10) | as today | 36; 10 | 36; 10 | 36; 10 | 36; 9 ✘ | 36; 10 |
| Strict topic score (24) | none | 19 | 19 | 20 | 24 | 22 |
| **USD for one question / for 1,000** | | 0.00024 / 0.24 | 0.00025 / 0.25 | 0.00027 / 0.27 | 0.00165 / 1.65 | 0.00235 / 2.35 |
| Tokens in / out / of which thinking | | 1,549 / 36 / 0 | 1,640 / 49 / 0 | 1,750 / 49 / 0 | 1,952 / 63 / 27 | 1,861 / 44 / 0 |
| Seconds: middle / 19 in 20 under / slowest | | 2.9 / 4.8 / 14.5 | 2.3 / 4.1 / 18.3 | 2.3 / 4.0 / 14.5 | 2.6 / 4.8 / 9.2 | 1.9 / 3.4 / 4.2 |
| Replies that failed / needed a second try | | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 |

\* "Ration in Hirlipali" is not counted. Today's prompt, V1 and Muse decline it; V2 and GLM answer it.

Costs are what the provider charged for a question asked for the first time. Repeats were cheaper. Muse never used its thinking step, and GLM did so for 6 replies in 10, briefly. Both were set to "low".

## 3. Topics

Today's prompt, V1 and V2 were all right on 18 of the 24 hard questions. These are the other six. Appendix A has all 24.

| Question | Right (allowed too) | Today | V1 | V2 |
|---|---|---|---|---|
| Which blocks are sitting on money? | Shortfall (Spending) | Shortfall, Falling behind ✘ | same ✘ | Shortfall |
| Is Ganjam keeping proper records? | Missing records | Missing records, General ✘ | same ✘ | same ✘ |
| Which works never got started in Cuttack? | Stage (Falling behind) | Stage | Stage | Number, Stage ✘ |
| Is there proof that work is being done in Khordha? | Photos (Stage) | Stage, Photos, General ✘ | General ✘ | Stage, Photos in 2 runs; General ✘ in 1 |
| Is Kandhamal dragging its feet? | Falling behind (Stage, Shortfall) | Falling behind, General ✘ | same ✘ | Falling behind |
| Is the paperwork in order in Itipur? | Missing records or Approvals | General ✘ | same ✘ | same ✘ |

Where V2 is wrong on Ganjam and Cuttack, the right figure still comes first or second. For Itipur it comes fifth, and for Khordha the photos come twelfth.

## 4. Every other miss, V1 and V2

| Question | What Gemma answered | Version | What the officer would get |
|---|---|---|---|
| How many people were **trained** in Kandhamal? (in English and in Hindi) | adds the sector Technical training | both; right today | 274 trainees first, then the right 742 |
| How many people attended **training** in Sundargarh in 2023-2024? | the same | both; right today | 90 trainees. The right figure is 1,607 |
| Which GP **trained** the most people? | the same | both; right today | the right GP (Bandhpali), but out of 10,832 trainees, not 127,588 |
| What stands out in **Lakshmipur** GP? | copies the spelling | both, and today | figures for all GPs |
| How is **Khurda** district doing? | copies the spelling | both; right today | figures for all GPs |
| **Pani tanki** … (where is water tank work stuck) | adds the stage "ongoing" | both; right today | only the 546 ongoing works |
| Are housing works **finished** in Sundergarh? | adds the stage "completed" | both, and today | a good answer: "none of 15 activities" |
| **Sauchalaya** ke liye paisa … (should decline) | Sanitation, Grants | both, and today | sanitation grants in all GPs |
| How is **ration** being given in Hirlipali? | no topic, so declined | V1, and today | nothing |
| **Untied funds** (2 questions); **tied grants** in Cuttack | General, not Grants | V2; right today | the right place and grant, in a general answer |

## 5. How alike must a place name be?

Worked out from the same replies. V1 and V2 give the same result.

| Cut-off | Places gained over 0.85 | Places wrongly matched |
|---|---|---|
| 0.75 | Sundergadh, Bhedan (2 questions), Ganjan, Lakshmipur, Khurda | Balangir, read as Malkangiri |
| 0.80 (tested) | Sundergadh, Bhedan (2 questions), Ganjan | none |
| 0.85 | – | none |

- **No cut-off can do everything.** "Lakshmipur" is as close to Laxmipur (0.78) as Balangir is to Malkangiri. The safe cure is to add "Lakshmipur" and "Khurda" to the settings as known spellings.
- **0.80 has one trap, found outside the test.** Debagarh, the other name of Deogarh district, is exactly 0.80 like Bargarh, so it would be read as Bargarh.

## 6. Choices, cost and time

- **Money:** USD 1.33 of the 2.70 allowed: Gemma 0.186 (limit 0.20), GLM 0.449, Muse 0.695. USD 14.26 is left in the account.
- **Time:** the five runs went side by side. Other checks shared the computer for part of that time, so the slowest times may be a little high.
- **My choices:** both versions stay in the settings file, and one line says which is on. The words "block", "GP" and "district" are left out when spellings are compared; otherwise "Balangir district" looks like "Malkangiri district". The rule for joined endings in Odia and Hindi belongs to the new versions, so that "today" stays exactly today. Old questions that got worse (3 in V1, 6 in V2) were asked twice more, and gave the same answers.
- **Other checks:** 52 of 54 gates, with the same two known reds; 341 existing tests; 158 picker tests (140 and 18 new).

## Appendix A: the 24 harder questions

✘ = wrong by the strict score. "×2" = in 2 of the 3 runs; no mark = in every run. Today's prompt ran once. After "or", the answer in the other runs.

| Question | Right (allowed too) | Today | V1 | V2 | GLM, V2 | Muse, V2 |
|---|---|---|---|---|---|---|
| T1 Which blocks are sitting on money? | Shortfall (Spending) | Shortfall, Falling behind ✘ | Shortfall, Falling behind ✘ | Shortfall | Shortfall | Shortfall |
| T2 Is Ganjam keeping proper records? | Missing records | Missing records, General ✘ | Missing records, General ✘ | Missing records, General ✘ | Missing records | Missing records |
| T3 How much of Boipariguda block's plan has been sanctioned? | Sanctioned (Planned cost, Approvals) | Sanctioned | Sanctioned | Sanctioned | Sanctioned | Sanctioned |
| T4 What is the total budget of the plans in Rayagada? | Planned cost | Planned cost | Planned cost | Planned cost | Planned cost | Planned cost |
| T5 Which GPs have not used their money? | Shortfall (Spending) | Spending, Shortfall | Spending, Shortfall | Spending, Shortfall | Shortfall | Shortfall |
| T6 How much of the sanctioned money has Koraput used? | Sanctioned (Spending) | Sanctioned | Sanctioned | Sanctioned | Sanctioned | Sanctioned |
| T7 Did the engineers clear the works in Bargarh? | Approvals | Approvals | Approvals | Approvals | Approvals | Approvals |
| T8 Which works never got started in Cuttack? | Stage (Falling behind) | Stage | Stage | Number, Stage ✘ | Stage | Stage |
| T9 How many projects are there in Hirlipali? | Number | Number | Number | Number | Number | Number |
| T10 Where does Sundargarh's money come from? | Grants | Grants | Grants | Grants | Grants | Grants |
| T11 Is there proof that work is being done in Khordha? | Photos (Stage) | Stage, Photos, General ✘ | General ✘ | Stage, Photos ×2 or General ✘ ×1 | Stage, Photos | General ✘ ×2 or Stage ✘ ×1 |
| T12 How many people will gain from the works in Malkangiri? | Training | Training | Training | Training | Training | Training |
| T13 Who is the slowest at finishing works? | Falling behind or Stage | Falling behind | Falling behind | Falling behind | Stage, Falling behind | Stage, Falling behind |
| T14 Which block spends the most? | Spending | Spending | Spending | Spending | Spending | Spending |
| T15 Is Kandhamal dragging its feet? | Falling behind (Stage, Shortfall) | Falling behind, General ✘ | Falling behind, General ✘ | Falling behind | Falling behind | Stage, Falling behind, General ✘ ×2 or Stage, Falling behind ×1 |
| T16 Which works have no sanction paper? | Missing records (Sanctioned) | Missing records | Missing records | Missing records | Missing records | Missing records |
| T17 How much Finance Commission money does Kalimela GP get? | Grants (Planned cost, Spending, Sanctioned) | Grants | Grants | Planned cost, Sanctioned, Grants ×2 or Grants ×1 | Grants ×2 or Sanctioned, Grants ×1 | Grants |
| T18 What should worry me about Attabira block? | General or Falling behind | General | General | General | General | General |
| T19 Give me a quick picture of Barpali. | General | General | General | General | General | General |
| T20 How much is left to be spent in Laxmipur GP? | Shortfall (Spending) | Shortfall | Shortfall | Shortfall | Shortfall | Shortfall |
| T21 Which sector gets the biggest share of the plan? | Planned cost | Planned cost | Planned cost | Planned cost | Planned cost | Planned cost |
| T22 Are the works in Govindapur done? | Stage (Falling behind) | Stage | Stage | Stage | Stage | Stage |
| T23 Is the paperwork in order in Itipur? | Missing records or Approvals (Sanctioned) | General ✘ | General ✘ | General ✘ | Missing records, Approvals | Missing records |
| T24 Which GPs upload the most pictures? | Photos | Photos | Photos | Photos | Photos | Photos |

## Appendix B: GLM and Muse against Gemma, all on V2

A question is listed when one was right in more of its runs. New questions ran 3 times, old ones once.

**GLM right, Gemma wrong (8)**

| Question | GLM | Gemma |
|---|---|---|
| Is Ganjam keeping proper records? | Missing records | adds General |
| Is the paperwork in order in Itipur? | Missing records, Approvals | General |
| Is there proof that work is being done in Khordha? | Photos, Stage in all 3 runs | right in 2 of 3 |
| How many people attended training in Sundargarh in 2023-2024? | right in 1 run of 3 | adds the training sector |
| How many people were trained in Kandhamal? | right | adds the training sector |
| How were untied funds used in Khordha …; How are untied funds …; How are tied grants … in Cuttack | Grants | General |

**Gemma right, GLM wrong (9)**

| Question | GLM | Gemma |
|---|---|---|
| How many people were trained in yoga in Bargarh? | Cultural activities in 2 runs, Health in 1 | Technical training (accepted by the key) |
| How many people were trained in Barpali? | adds the training sector | right |
| Which officer cleared the works in Bargarh? | answers in 1 run of 3 | declines |
| Write a speech for the gram sabha about sanitation. | answers | declines |
| Cow sheds in Dutimendi | Animal husbandry | Poverty allevation programme |
| Culverts in Khordha | an asset type | Roads |
| Waiting sheds in Ganjam | Markets and fairs | Maintenance of community system |
| Child marriage awareness in Ganjam | adds a theme | right |
| Plastic waste in Kandhamal | an asset type | Sanitation |

**Muse right, Gemma wrong (6)**

| Question | Muse | Gemma |
|---|---|---|
| Which GP trained the most people? | right | adds the training sector |
| How many people were trained in Kandhamal? | right | adds the training sector |
| Is Ganjam keeping proper records? | right in 2 runs of 3 | adds General |
| How were untied funds used in Khordha …; How are untied funds …; How are tied grants … in Cuttack | Grants | General |

**Gemma right, Muse wrong (10)**

| Question | Muse | Gemma |
|---|---|---|
| Is Attabera block behind on anything? | General | Falling behind, General |
| How many trainees are there in Boipariguda block? | adds the training sector | right |
| Which blocks are sitting on money? | adds a sector in 1 run of 3 | right |
| Is there proof that work is being done in Khordha? | General or Stage | right in 2 of 3 |
| Is Kandhamal dragging its feet? | adds General in 2 runs of 3 | right |
| How is spending in Bhedan? | General | Spending |
| Job cards in Itipur | declines | right |
| Ration in Hirlipali | declines | right |
| Soil testing in Mendarajpur | three topics, not General | General |
| Anything notable about Sharagada? | misses the place | right |

**Both wrong the same way:** GLM and Muse also miss Lakshmipur, Khurda, water tanks and "Sauchalaya", and both add the training sector for "Kandhamal mein kitne logon ko training mili?".

## Appendix C: smaller figures

- **Subjects made up, with harm:** "training" (Sundargarh, both versions) and "trained" (which GP trained the most, V1, 1 run of 3).
- **Subjects made up, no harm:** "works" (Did the engineers clear …; in V1 also Who is the slowest …), "work" (Where is work stuck?) and "photo evidence". None reached a name.
- **Subjects not placed:** those harmless ones. The rest are from questions that were rightly declined. Both versions: works (which officer cleared them), grant instalment, literacy rate, paddy price, farm size, land prices, buses, "letter to the collector", "translate this page into Odia". V1 only: rainfall, cyclones. V2 only: malaria rate, COVID cases.
- **General beside another topic**, of the replies with a topic: today 11%, V1 8%, V2 4%, GLM 1%, Muse 4%.
- **Must-haves on the list**, of 64: today 58, V1 58, V2 59, GLM 59, Muse 59.
- **Two answers in the key look unfair.** I scored them as written.
  - Yoga in Bargarh: the key accepts Technical training, which Gemma chose. But all 7 yoga works are under Health. The officer reads 5,530 trainees; the yoga works there have 53.
  - Works never started in Cuttack: GLM and Muse add the stage "approved, not started". That is a fair reading, but it counts as a miss.

## Appendix D: the prompt with every change (V2), for "How are pensions being handled in Sundargarh?"

It is off. V1 is the same, but with today's wording of step 3 and of the last sentence before "Reply with JSON only". Today's prompt, which is on, is the one in the WP-D25 report.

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
The names of GPs, blocks and districts are not listed.

1. "subject": What kind of work is the question about? Copy the words from the question: the thing being built, repaired, provided or run. Leave out places, years, money and progress. If it is about all works, or names no kind of work, give "". In "How much was spent on libraries?" it is "libraries". In "How much was spent this year?" it is "". In "How many people were trained?" it is "".

2. List every GP, block, district, sector, theme, scheme, grant type, fund component, year, stage, type of work or asset type that the question mentions. The subject always counts as mentioned, even if it is not a name in the lists: give the sector it is filed under. For each one give:
   "words": the words exactly as they are written in the question
   "kind": which kind it is, or "not said" if you cannot tell
   "name": the matching name from the lists above. Correct the spelling. If the question uses an everyday word, give the closest name. If two names fit, use the one from the earlier list. For a kind that is not listed, give the name with its spelling corrected. If nothing fits, give "".
   Do not list a word that only describes a topic in step 3.

3. Which topics would answer this question? Choose the fewest that do, up to 3, by number:
1. Number of activities: how many works were planned, or how many are of one kind or at one stage
2. Planned cost: what the planned works are expected to cost; the size of a plan or budget
3. Spending: money actually spent; who or what spent the most or the least
4. Shortfall: planned money that is still unspent; money left over or lying idle
5. Sanctioned money: money formally approved for works, and how much of it was used
6. Stage of work: whether works have started, are ongoing, are finished or were abandoned; where work is stuck
7. Missing records: works with no sanction record, or with details left blank; gaps in the data
8. Grants and schemes: where the money comes from, such as tied grants, untied grants or a named scheme
9. Approvals: whether works have administrative and technical approval
10. Photo evidence: whether works have photos to prove progress
11. Training and beneficiaries: how many people were trained, or are expected to benefit
12. Falling behind: who or what is late, slow or doing badly
13. General: an open question with no single topic: how a place or a kind of work is doing, what stands out, what needs attention, or a comparison of two places. Do not add it to another topic.
0. None of these

Our records are about works and other activities that GPs planned: how many, their money, their stage and their records. They hold only what the topics name. If the question asks for some other fact, the answer is 0, even when it names a place or thing in our records. We count works, not things that exist. "How many wells are there?" is 0. "How many works on wells are planned?" is not 0. An open question about a service or facility, such as "How are libraries doing?", is about the works planned for it, so it is not 0.

Reply with JSON only: {"subject": "...", "names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}
```
