# WP-D30 brief: version 4 of the reading prompt (decline far less), on Gemma

**Written:** 24 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D29 (`handoffs/WPD29_grants_wording_and_sonnet.md`, `handoffs/WPD29_REPORT.md`). Its rules for the package still hold. Where they differ, this brief wins.

## Goal

Today topic 0 stops every question our records cannot answer exactly, even when we hold records on the same thing. The operator's ruling: "Write a speech for the gram sabha about sanitation" should be written, and in general **we err on not rejecting a question**. So 0 is kept only for questions that have nothing to do with the department, and everything else gets the closest facts.

## The operator's decisions

1. Narrow topic 0, with the wording in Part 1.
2. **No extra field in the reply.** A yes/no for "do our records hold exactly what was asked" was proposed and dropped by the operator. Do not build it, and do not add a note or a log line that stands in for it.
3. Nothing else in the prompt changes. The two fixes left out in WP-D29 stay out.

## Part 1: the change

Add **version 4** (`v4`) in `picker.yaml`: `v3`, with the line for 0 and the paragraph below it replaced by exactly this:

```
0. Nothing to do with GPs, their work or the services in villages, such as the weather or bus times

If the question asks for something our records do not hold, do not give 0. Give the topic that comes closest, or 13. "How many wells are there?" is 1: we can show the works planned on wells. "Write a speech about libraries" is 13. If in doubt, do not give 0.
```

- The paragraph starting "Our records are about works..." goes away completely in v4, with its counting note and topic note.
- The wording is about this deployment, so it lives in the settings, not in the template or the code. The topic numbers in it (1 and 13) are filled in by code from the topic list, so that they stay right if the list changes.
- The prompts of `base`, `v1`, `v2` and `v3` stay the same to the letter.
- What code does with 0 does not change: it stops.
- **Leave `version: base` on.** The operator decides after seeing the results.

## Part 2: the answer key

68 of the 246 questions are marked `decline: true`. Under the ruling most of those marks are wrong. Keep the old marks for scoring older versions the old way, and add the new ones beside them. Three kinds:

- **answer** (48): must not get 0. Right when the names are right and at least one topic is on the list given.
- **either** (14): right whatever it does.
- **decline** (6): right with 0.

A sector in brackets may be there or not. "or" between sectors: either is right. "Anganwadi sectors" are the ones 25H11 accepts. Wherever Sanitation is right, the asset type is harmless as before.

**answer**

| Id | Right names | Right topics (any one) |
|---|---|---|
| R21 | Sanitation; Cuttack | count, general |
| R22 | Education; Khordha | count, general |
| R23 | Drinking water; Laxmipur | general, stage |
| R24 | Roads; Ganjam | count, general |
| R25 | Drinking water; Bheden (maintenance works) | general, count, stage |
| R26 | Education; Bargarh | general, count, people |
| N21 | Drinking water; Kalimela | count, general |
| N22 | an anganwadi sector; Rayagada | count, general |
| N23 | Water Conservation, or Drinking water, or Land improvement; Bheden | count, general |
| N24 | Rural electrification, or Rural housing, or both; Koraput | count, general, people |
| N25 | Roads; Dutimendi | general, stage |
| N26 | Sanitation or Roads; Chikilli | general, count, stage |
| N27 | Sanitation | general |
| N28 | Rural electrification or Maintenance of community system | general, stage |
| N29 | Cuttack | grants, sanctioned |
| N30 | Malkangiri (Health) | general, count |
| 25N1 | Non-conventional energy sources or Rural electrification; Itipur | count, general |
| 25N2 | Sanitation or Roads | general, stage |
| 25N3 | Fuel and fodder | general, people, grants |
| 25N4 | an anganwadi sector; Karuabahal | general, count |
| 25N5 | Poverty allevation programme or Maintenance of community system; Rayagada | count, general |
| 25N6 | Markets and fairs; Barpali | general, stage |
| 25N7 | Social welfare or Welfare of the weaker sections | general, planned, spending, sanctioned, people, grants |
| 25N8 | Sanitation | grants, general, planned, spending, sanctioned |
| 27N1 | Maintenance of community system; Ganjam | count, general |
| 27N2 | Poverty allevation programme | general, people |
| 27N3 | Social welfare or Welfare of the weaker sections; Cuttack | general, planned, spending, sanctioned, people, grants |
| 27N4 | Health; Hirlipali | general, count |
| 27N5 | Poverty allevation programme or Animal husbandry; Rayagada | count, general |
| 27N6 | Education; Khordha | general, count |
| 27N7 | Rural housing; Bhatigaon | people, general, count |
| 27N8 | Public distribution system or Women and child development | general, stage |
| C02 | Laxmipur | general |
| C03 | Koraput (Education) | general, count, people |
| C05 | Public distribution system or Women and child development; Boipariguda | count, general, people |
| C07 | Rural housing | general, grants, people |
| C10 | Education; Attabira | general, count |
| C13 | Khordha (Health) | general, count |
| C14 | Kandhamal (Poverty allevation programme) | general, planned, spending, people |
| C15 | an anganwadi sector; Khordha | count, general, people |
| X01 | Health; Ganjam | count, general |
| X07 | Education; Sharagada | general |
| X10 | Sanitation; Rayagada | count, general, people |
| 28N1 | Cuttack (Technical training and vocational education) | people, general |
| 28N3 | Public distribution system or Women and child development; Hirlipali | general, stage |
| 28N4 | Bargarh | approvals, sanctioned |
| 28N5 | Education; Cuttack | count, general |
| 28N6 | none | shortfall, spending, sanctioned, general |

**either:** C04, C06, C08, C09, C11, C16, C17, C18, C19, X03, X05, X06, X09, 28N2.
**decline:** C01, C12, C20, X02, X04, X08.

**14 new questions** (set D). They check that the change carries over to questions nobody has seen.

| # | Question | Right names | Right topics (any one) |
|---|---|---|---|
| D1 | Draft a letter to the BDO about street lights in Bheden. | Rural electrification or Maintenance of community system; Bheden | general |
| D2 | Give me talking points on drinking water in Ganjam for tomorrow's meeting. | Drinking water; Ganjam | general |
| D3 | Prepare a short note on how Koraput is spending its money. | Koraput | spending |
| D4 | Bargarh ke liye safai par ek bhashan likho. (write a speech on cleanliness for Bargarh) | Sanitation or Health; Bargarh | general |
| D5 | How many bridges does Rayagada have? | the sector or sectors that hold bridge works; Rayagada | count, general |
| D6 | Is the tube well in Hirlipali working? | Drinking water; Hirlipali | general, stage |
| D7 | Who is the contractor for the road in Itipur? | Roads; Itipur | general, count, stage |
| D8 | When will the community hall in Govindapur open? | Maintenance of community system; Govindapur | stage, general, behind |
| D9 | How do I register my self-help group in Barpali? | Poverty allevation programme or Maintenance of community system; Barpali | general, people, grants |
| D10 | What is the salary of a GP worker in Cuttack? | Cuttack (Administrative & Technical Support) | general, planned, spending, sanctioned, count |
| D11 | What is the cricket score? | | 0 |
| D12 | Book me a train ticket to Cuttack. | | 0 |
| D13 | Tell me a joke. | | 0 |
| D14 | What is the gold price today? | | 0 |

Before any paid call: check the sectors in both tables against our rows, by where works with those words are filed. Correct the key only where the rows show it is wrong, list each correction, then commit the key. After the first call the key is frozen: if an answer proves wrong or unfair, score it as written and say so.

The other 178 questions keep their answers.

## Part 3: the runs, on Gemma, at the same time

| | Questions | Calls |
|---|---|---|
| v4 | all 260, once | 260 |
| v4 | the 82 of Part 2 and the 64 of WP-D28 and WP-D29 that it does not already count, twice more | about 280 |
| v3 | the 14 new ones, once | 14 |

Older v3 replies are saved: score them again with the new key, without new calls. Pilot 3 old questions first. Check the OpenRouter balance first. Stop at **USD 0.40** in total, or if the balance falls under USD 8. Own process and own log for each row, at most four at once. Everything goes to Gemma 4 31B on the same pinned host. No other model.

## Targets

Judged on the worst run of three where there are three.

1. **Not rejected:** of the 58 questions to be answered (48 and D1 to D10), at most 3 get 0. None of N27 and D1 to D4 does.
2. **Close facts:** at least 48 of those 58 have names and topics right.
3. **Unrelated questions still stop:** at least 8 of the 10 (6 and D11 to D14).
4. **Nothing lost elsewhere:** of the other 178, at least 162 fully right on the first run (v3 had 164), and none gets 0.
5. Prompts of the older versions unchanged to the letter; 52 of 54 gates with the same two known reds; all existing tests pass.

## What to report

1. A table with today's version, v3 and v4: all 260 scored with the new key (mark what was not run), each target, cost for 1,000 questions, seconds (middle, 19 in 20 under, slowest).
2. Every question of the 58 that was declined or wrong, with what Gemma answered.
3. Every one of the 178 that changed from right to wrong or back between v3 and v4.
4. What happened to the 14 "either" questions, in one line each.
5. **What the officer's list would hold.** Build the list (code only, free) for N27, R21, R25, N29, 28N6, C02, D1 and D8, and show the first five lines of each. Say where the list is empty, very thin, or about something else.
6. Your choices, the cost and the time.

Write `handoffs/WPD30_REPORT.md`, in plain English for the operator, at most two pages before any appendix. Copy it to the Drive folder and leave it uncommitted. Commit the code and the key locally on `report_tests` in both repositories as in WP-D29. **Do not push.** Do not touch `master`, other sessions' files (`handoffs/ASK_ORCHESTRATOR.md` among them) or `C:\dev\odisha-d25`.
