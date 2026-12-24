# WP-D29 report: the Grants wording, and Claude Sonnet 5.6

**24 December 2026. Offline test only. Nothing live changed or was pushed. Today's prompt is still on.**

## 1. In short

- **The new Grants wording worked.** Version 3 gets back all three grant questions that version 2 lost. On the 10 new grant questions it scores 8, against 6 for version 2.
- **It cost two questions:** "Which scheme pays for the most works?" and "Is there proof that work is being done in Khordha?" The second was already unsteady on version 2.
- **Overall, version 3 is slightly ahead.** It read 223 of the 236 older questions right, against 221 for version 2 and 209 today. It still has the training fault: "How many people were trained in Kandhamal?" wrongly adds the training sector.
- **Sonnet 5.6 read best of the four models: 232 of 236, and all 10 grant questions.** It has no training fault. It costs 29 times as much as Gemma: USD 7.91 for 1,000 questions, against USD 0.27. It ran only once, so we do not know how steady it is.
- **Sonnet was not paid from the OpenRouter balance.** Your OpenRouter account is linked to an Anthropic key, and OpenRouter billed Sonnet to that key: USD 1.98. I cannot see the balance of that Anthropic account.

## 2. Results

Worst run of each. GLM and Muse ran in WP-D28 on **version 2, an earlier version of the prompt**.

| Measure (out of) | Gemma today | Gemma v2 | Gemma v3 | Sonnet v3 | GLM v2 | Muse v2 |
|---|---|---|---|---|---|---|
| Names right, places (16) | 14 | 15 | 15 | 15 | 15 | 15 |
| Place we do not hold, read as one we do | 0 | 0 | 0 | 0 | 0 | 0 |
| Names right, people and training (8) | 6 | 5 | 5 | 8 | 4 | 5 |
| "People trained": Barpali, Kandhamal | both right | Kandhamal wrong | Kandhamal wrong | both right | Barpali wrong | both right |
| Names right, harder topics (24) | 24 | 24 | 24 | 23 | 23 | 20 |
| Declined, of 6 it should decline | 6 | 6 | 6 | 6 | 5 | 6 |
| Answerable question declined * | 3 | 0 | 0 | 0 | 0 | 1 |
| Everyday words (16; 12; 13) | 8; 10; 10 | 16; 12; 12 | 16; 12; 12 | 16; 12; 12 | 13; 12; 10 | 16; 12; 12 |
| Older 113: names (24; 20; 20) | 24; 18; 19 | 24; 19; 18 | 24; 19; 18 | 24; 20; 20 | 24; 19; 19 | 23; 19; 19 |
| … topics (43) | 43 | 41 | 43 | 43 | 43 | 42 |
| … declined (36; 10) | 36; 10 | 36; 10 | 36; 10 | 36; 9 | 36; 9 | 36; 10 |
| Strict topic score, harder topics (24) | 19 | 20 | 20 | 24 | 24 | 22 |
| **Strict topic score, new grant questions (10)** | – | 6 | 8 | 10 | – | – |
| **All 236 older questions, fully right, first run** | 209 | 221 | 223 | 232 | 219 | 218 |
| **USD for 1,000 questions** | 0.24 | 0.27 | 0.27 | 7.91 | 1.65 | 2.35 |
| Tokens in / out / of which thinking | 1,549 / 36 / 0 | 1,750 / 49 / 0 | 1,749 / 48 / 0 | 3,085 / 174 / 111 | 1,952 / 63 / 27 | 1,861 / 44 / 0 |
| Seconds: middle / 19 in 20 under / slowest | 2.9 / 4.8 / 14.5 | 2.3 / 4.0 / 14.5 | 1.7 / 3.1 / 4.2 | 2.5 / 3.8 / 5.2 | 2.6 / 4.8 / 9.2 | 1.9 / 3.4 / 4.2 |
| Replies that failed / needed a second try | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

\* "Ration in Hirlipali" is not counted, as in WP-D28. "–" = not asked. Every name in the 10 grant questions was read rightly by all three. Speeds were measured at different hours. Sonnet counts the same prompt as more tokens.

## 3. Did the Grants wording work?

| Question | v2 | v3 |
|---|---|---|
| How were untied funds used in Khordha …; How are untied funds …; How are tied grants … in Cuttack (the three lost) | General ✘ | **Grants** |
| How is the tied money being used in Ganjam?; What happened to the untied grants in Koraput? | General ✘ | **Grants** |
| Rayagada mein untied paisa kahan gaya? | Spending only ✘ | **Spending, Grants** |
| How are Finance Commission funds being used in Bargarh? | General ✘ | Grants, General ✘ |
| State Finance Commission money in Khordha; own funds; share of Sundargarh's plan | right | right |
| The two that are not about grants (Cuttack, Malkangiri) | right | right |
| **Worse:** Which scheme pays for the most works? | Number, Grants | Number only ✘ |
| **Worse:** Is there proof that work is being done in Khordha? | Stage, Photos in 2 runs of 3 | General in all 3 ✘ |

**The officer gains less than the score suggests.** For "How are untied funds being used?", version 2's General answer gives the spending second: Rs 14.58 crore of Rs 16.95 crore. Version 3's Grants answer opens with "Planned tied grants: Rs 0", and the spending comes fourth. That order comes from the list of facts under Grants in the settings, not from the prompt. Moving spending up in that list should fix it. I have not changed it.

## 4. Every question Gemma v3 still gets wrong (15 of 246), and Sonnet beside it

| Question | What Gemma v3 answered | What the officer would get | Sonnet |
|---|---|---|---|
| How many people were trained in Kandhamal? (English and Hindi, 2 questions) | adds the training sector | 274 trainees first, then the right 742 | right |
| How many people attended training in Sundargarh in 2023-2024? | the same | 90 trainees. The right figure, 1,607, is not shown | right |
| Which GP trained the most people? | the same | the right GP, but out of 10,832 trainees, not 127,588 | right |
| How is Khurda district doing? | copies the spelling | figures for all GPs | right |
| What stands out in Lakshmipur GP? | copies the spelling | figures for all GPs | **wrong too** |
| Is Ganjam keeping proper records? | adds General | the right figure first, then general ones | right |
| Which works never got started in Cuttack? | adds Number | the right figure second | **wrong too** † |
| Is there proof that work is being done in Khordha? | General | the photo figure, but twelfth | right |
| Is the paperwork in order in Itipur? | General | the right figure, but fifth | right |
| How are Finance Commission funds being used in Bargarh? | adds General | the right grants first; little harm | right |
| Which scheme pays for the most works? | Number, not Grants | 12,704 activities, not split by scheme ‡ | right |
| Pani tanki … (where is water tank work stuck) | adds the stage "ongoing" | only the 546 ongoing works | right |
| Are housing works finished in Sundergarh? | adds the stage "completed" | a good answer: "none of 15 activities" | right |
| Sauchalaya ke liye paisa … (should decline) | Sanitation, Grants | sanitation grants in all GPs | right |

† Sonnet adds the stage "approved, not started". That is a fair reading, and the officer gets those 796 works first. The key counts it as a miss.
‡ Even the right answer in the key, Grants, shows spending by scheme and not the number of works. So the key is a little unfair here. I scored it as written.

**So Sonnet is right and Gemma v3 wrong on 13 questions. The other way round there are 2:**

- "Write a speech for the gram sabha about sanitation." Sonnet answers with sanitation figures; it should decline.
- "How are playgrounds doing in Ganjam?" Sonnet files playgrounds under Cultural activities. The officer first reads "No activities".

## 5. Choices, cost and time

- **Money: USD 2.08 of the 2.40 allowed.** Gemma v2 0.007 (limit 0.02), Gemma v3 0.091 (limit 0.13), Sonnet 1.983 (limit 2.25). USD 13.99 is left at OpenRouter. Sonnet got one pass only: asking the 64 new questions twice more would have brought it to about USD 3.00.
- **The limit had a gap, and I closed it.** OpenRouter reports a cost of 0 for calls billed to your own key, so neither the stop limit nor the balance check saw Sonnet's spending. I saw this after the 3 pilot calls. The program now counts what Anthropic charges, and the full run started after that.
- **Time:** the three runs went side by side and took 3 minutes. No reply stopped for its shape or was declined by the model.
- **Other checks:** 52 of 54 gates, with the same two known reds; 341 existing tests; 170 picker tests (12 new). Versions 2 and 3 differ in the Grants line only, and Gemma's request is unchanged.

## Added later: Muse Glimmer 1.5 and Muse Spark Open on version 3

**24 December 2026.** Both models got the same 246 prompts as Gemma, byte for byte. All four columns are version 3. Version 4 has been switched on since, but no model has been run on it.

**In short**

- **Glimmer and Gemma are level.** Glimmer read 225 of the 236 older questions right on its first run, Gemma 223. That lead is smaller than Glimmer's own change from run to run. They fail on different questions. Glimmer costs 2.8 times as much.
- **Spark Open is a little behind: 217 of 236.** It often answers "in general" when the question asks about one topic. It is better than Gemma on grants: 10 of 10 against 8. It costs 8 times as much as Gemma.
- **Sonnet is still ahead of all three,** at 29 times Gemma's cost.

### The table

Worst run of each. Sonnet ran once.

| Measure (out of) | Gemma | Glimmer | Spark Open | Sonnet |
|---|---|---|---|---|
| Names right, places (16) | 15 | 14 | 14 | 15 |
| Place we do not hold, read as one we do | 0 | 0 | 0 | 0 |
| Names right, people and training (8) | 5 | 5 | 5 | 8 |
| "People trained": Barpali, Kandhamal | Kandhamal wrong | both right | Kandhamal wrong | both right |
| Names right, harder topics (24) | 24 | 22 | 22 | 23 |
| Declined, of 6 it should decline | 6 | 6 | 6 | 6 |
| Answerable question declined * | 0 | 0 | 2 | 0 |
| Everyday words (16; 12; 13) | 16; 12; 12 | 16; 12; 11 | 16; 12; 13 | 16; 12; 12 |
| Older 113: names (24; 20; 20) | 24; 19; 18 | 24; 19; 19 | 24; 19; 18 | 24; 20; 20 |
| … topics (43) | 43 | 43 | 41 | 43 |
| … declined (36; 10) | 36; 10 | 36; 9 | 36; 10 | 36; 9 |
| Strict topic score, harder topics (24) | 20 | 22 | 21 | 24 |
| Strict topic score, grant questions (10) | 8 | 9 | 10 | 10 |
| **All 236 older questions, fully right, first run** | 223 | 225 | 217 | 232 |
| **USD for 1,000 questions asked for the first time** | 0.27 | 0.75 | 2.21 | 7.91 |
| Tokens in / out / of which thinking | 1,749 / 48 / 0 | 1,868 / 222 / 167 | 1,860 / 44 / 0 | 3,085 / 174 / 111 |
| Seconds: middle / 19 in 20 under / slowest | 1.7 / 3.1 / 4.2 | 1.6 / 2.3 / 7.0 | 1.4 / 1.9 / 2.6 | 2.5 / 3.8 / 5.2 |
| Replies that failed / needed a second try | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Must-have facts that reach the list (64) | 59 | 59 | 59 | 59 |

\* As above, "Ration in Hirlipali" is not counted. Spark Open declined that one too. Speeds were measured at different hours.

### How steady

64 questions were asked 3 times.

| | Gemma | Glimmer | Spark Open |
|---|---|---|---|
| Same mark in all 3 runs (64) | 64 | 57 | 59 |
| Right in each run (64) | 54, 54, 54 | 58, 55, 55 | 54, 53, 55 |

Glimmer's first run was its best. With its second or third run in place of the first, it would have 223 of the 236, the same as Gemma.

### Glimmer against Gemma

"2 of 3" means right in 2 runs of 3. Where no count is given, the question was asked once.

**Glimmer right, Gemma wrong: 8 questions**

| Question | Glimmer | Gemma | Harm to the officer from Gemma's reading |
|---|---|---|---|
| Which GP trained the most people? | right, 3 of 3 | adds the training sector, 0 of 3 | wrong sector: 10,832 trainees, not 127,588 |
| How many people were trained in Kandhamal? | right | adds the training sector | wrong sector first: 274 trainees, then the right 742 |
| The same in Hindi | right, 2 of 3 | the same fault, 0 of 3 | the same |
| Is there proof that work is being done in Khordha? | Photos, 3 of 3 | General, 0 of 3 | wrong topic: the photo figure comes twelfth |
| Is Ganjam keeping proper records? | right, 3 of 3 | adds General, 0 of 3 | extra topic only: the right figure is first |
| Is the paperwork in order in Itipur? | right, 1 of 3; otherwise adds Photos | General, 0 of 3 | wrong topic: the right figure comes fifth |
| Which scheme pays for the most works? | Number and Grants, 1 of 3; otherwise Number only | Number only, 0 of 3 | wrong topic: a count of all works, not split by scheme |
| Pani tanki … (where is water tank work stuck) | right | adds the stage "ongoing" | sees only the 546 ongoing works |

**Gemma right, Glimmer wrong: 7 questions**

| Question | Glimmer | Harm to the officer from Glimmer's reading |
|---|---|---|
| How much Finance Commission money does Kalimela GP get? | State Finance Commission in 2 runs of 3 | wrong scheme: untied Rs 66.2 lakh, tied Rs 0 |
| How many people were trained in yoga in Bargarh? | files yoga under Cultural activities in 2 of 3 | wrong sector: "no trainees recorded" |
| Katak mein sadak ka kaam … (road work in Cuttack) | copies "Katak" in 2 of 3 | place not found: roads in all GPs |
| How many farmers were trained in Ganjam? | drops Agriculture in 1 of 3 | no sector: 20,746 trainees of all kinds, not 44 |
| How are cow sheds doing in Dutimendi? | Animal husbandry | wrong sector: 2 activities, not 25 |
| Is the road to Dutimendi in good condition? (should decline) | answers with planned road works | little harm |
| How are playgrounds doing in Ganjam? | asset type Recreational Facilities, not the sector | none: a sensible answer, but the key does not allow it |

Both are wrong on "How are Finance Commission funds being used in Bargarh?", but not equally. Gemma only adds General. Glimmer reads the State Finance Commission in all 3 runs, which is the wrong scheme.

### Spark Open against Gemma

**Spark Open right, Gemma wrong: 6 questions.** Gemma's faults and their harm are in the table above, except for Bargarh.

| Question | Spark Open |
|---|---|
| Which GP trained the most people? | right, 3 of 3 |
| Is Ganjam keeping proper records? | right, 3 of 3 |
| Which scheme pays for the most works? | Grants, 3 of 3 |
| How are Finance Commission funds being used in Bargarh? | right, 3 of 3 (Gemma adds General: extra topic only) |
| Pani tanki … | right |
| Is the paperwork in order in Itipur? | right, 1 of 3; once it adds the office support sector; once it declines, so nothing is found |

**Gemma right, Spark Open wrong: 12 questions**

| Question | Spark Open | Harm to the officer |
|---|---|---|
| How is spending in Sundergadh? | General, wrong in all 3 runs | wrong topic: spending comes second |
| How is spending in Bhedan? | General | the same |
| Is Attabera block behind on anything? | General, wrong in all 3 | wrong topic: the shortfall comes third |
| Is Kandhamal dragging its feet? | General, wrong in all 3 | the same |
| Is Cuttak behind on anything? | General | the same |
| What is happening with job cards in Itipur? | declines | nothing found |
| How is ration being given in Hirlipali? | declines | nothing found |
| Where does Sundargarh's money come from? | reads "money" as the poverty sector in 1 of 3 | wrong sector: Rs 2,400 |
| Katak mein sadak ka kaam … | copies "Katak" in 1 of 3 | place not found: roads in all GPs |
| How many trainees are there in Boipariguda block? | adds the training sector in 1 of 3 | wrong sector first: 392 trainees, then the right 6,572 |
| Did the engineers clear the works in Bargarh? | adds Stage in 1 of 3 | extra topic only: the right figure is second |
| How many waiting sheds does Ganjam have? (should decline) | counts all 286 works of the sector | a wrong count |

### Which gaps are bigger than the wobble

- **Glimmer and Gemma: level.** The gap is 2 questions of 236. Glimmer alone moves by 3 between runs on just 64 questions.
- **What is steady in Glimmer's favour (3 of 3):** Which GP trained the most people, records in Ganjam, proof of work in Khordha. It never adds General next to another topic; Gemma did in 12 of 265 replies.
- **What is steady against Glimmer:** it reads "Finance Commission" as the State one in 5 of 6 replies across two questions.
- **Spark Open's 6 fewer is a real gap, but a small one.** On its three runs of the newer questions it moves by 2. The General fault came back every time it was asked again. The harm is mostly small: the right figure is second or third.
- **Spark Open's lead on grants (10 against 8) is steady,** the same in all three runs. It is only 2 questions.
- **Sonnet's lead is bigger than any wobble seen here:** 7 over Glimmer, 9 over Gemma. But Sonnet ran once.
- **The list of facts does not change.** All four get the same 59 of 64 must-have facts onto the list, and lose the same five.

**My one-line view:** on this step neither Muse model is clearly better than Gemma, and both cost more.

### Cost, time and choices

- **Money: USD 0.86 of the 1.40 allowed.** Glimmer 0.23 (limit 0.45), Spark Open 0.63 (limit 0.95). USD 10.16 is left at OpenRouter.
- **Time:** 377 calls each, 3 of them the pilot. The full runs went side by side and took 3 minutes.
- **Hosts:** Glimmer ran at Inworld only, Spark Open at Together only. Inworld does not say how far it has compressed the model.
- **Glimmer writes the subject after the names,** in every reply logged, though the prompt asks for it first. Its host puts the parts in alphabetical order. So the "subject first" step does not work there as we meant it. Glimmer thinks before it replies, which may make up for this; I have not tested it.
- **Spark Open did no thinking,** though it was set to low.
- **Second count:** I counted the marks again from the raw replies with separate code. It agrees on every question. One Glimmer reply (Pani tanki …) is missing from the raw log, because two calls wrote to the file at the same moment. Its reading was saved, so it is in the table, but I could not count it twice.
- **No code or settings changed.** The list step was run again on today's code for Gemma too, so that all four compare fairly.
