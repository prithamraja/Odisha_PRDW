# WP-D25 brief: fuller lines for small combinations, and hints for each sector (offline build and test)

**Written:** 23 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D23 and WP-D24 (briefs `handoffs/WPD23_before_the_judge.md` and `handoffs/WPD24_reading_prompt.md`, reports `handoffs/WPD23_REPORT.md` and `handoffs/WPD24_REPORT.md`). Read the WP-D24 pair and Part 3 of the WP-D23 brief first. Where they differ from this brief, this brief wins.

## Goal

1. **Small combinations.** "How much was spent on roads in Kalimela?" gets "27 activities. Too few to say more about." The question is not answered. This is common: of the 476 pairs of sector and GP in the sample, 347 have under 30 activities.
2. **Everyday words.** Gemma knows what "toilets", "solar" or "sauchalaya" mean, but not how the department files such works. It often picks an asset type, which gives far too small a number. We tell it, inside the same call, what is filed under each sector.

## The operator's decisions

1. Everyday words are handled **inside the one call**, by the model. No word list in code: it cannot cover transliterations. The `aliases` setting stays as it is and gets no new words.
2. Each sector gets a few words of examples in the prompt. They live in settings.
3. The asset types stay in the prompt. Do not hide them. If Gemma still picks them, report it.
4. A small combination gives its count, stages, planned cost and spending, in plain counts and amounts. No percentages and no rankings.
5. Dropping the year when three names are given is no longer needed. Do not build it.
6. One call, no reasoning, Gemma 4 31B. No tuning beyond the texts below, which are used word for word.

## Out of scope

The judge, the writer, the live service, the mining, searching the names of the works, "Bhedan" (expected to stay unmatched), and naming the place in every answer.

## Rules for the package

The same as WP-D24's, with these values:

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, `Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml` and `handoffs/WPD25_REPORT.md`.
2. **Work in the clone** `C:\dev\odisha-d23`, branch `report_tests`, never in the Drive folder. Leave its untracked reports alone.
3. **Data and raw model logs stay in** `local_only\`, never committed. Name new run files `d25_...`; overwrite nothing. Check `git status` and `git diff --cached --stat` before every commit.
4. **One commit per part on `report_tests`. Never push. Never touch `master`.** Bring commits to the Drive repository by fetching from the clone and merging with `--ff-only`. If that fails, stop and report; do not force, reset, stash or clean. The Drive folder holds other sessions' untracked files: do not add, move, change or delete them.
5. **Money.** The operator approved up to **USD 0.10 in total**, for Part 2 only. Fresh log folder, stop limit 0.10. Check the OpenRouter balance first and stop if it is under USD 1.50. Pilot 3 old questions first. Same key, host and settings as before; never print, log or commit the key. No personal details in requests.
6. **Nothing about Odisha in code or templates.** A deployment without hints gets a prompt without them.
7. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
8. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

---

## Part 1: fuller lines for small combinations (code only)

Today `Facts.count_line` says how many there are and no more. Change what it says when a combination is under the limit (`narrow_min_rows`, 30).

**What the line holds**, from settings, so that another ministry can choose:

- the count
- the number at each stage, largest first, leaving out stages with none
- planned cost and spending, in the usual money format
- if the question's topic is about something else (sanctioned money, missing records, grants, approvals, photos, training), that topic's first fact, as counts or an amount: "photos for 12 of the 14 ongoing works"

**What it does not hold:** percentages, ranks, comparisons, or "too few to say more about".

Examples, from the cleaned table. The wording is yours to make natural; the figures are not:

| Question | The line |
|---|---|
| Roads in Kalimela GP | 27 activities: 14 ongoing, 10 approved but not started, 3 completed. Planned cost Rs 52.2 lakh, spending Rs 19.7 lakh |
| Roads in Laxmipur GP | 17 activities: 10 ongoing, 7 approved but not started. Planned cost Rs 16.7 lakh, spending Rs 10.3 lakh |
| Untied grants in Khordha district, 2022-2023 | 22 activities, all ongoing. Planned cost Rs 44.8 lakh, spending Rs 43.9 lakh |
| Rural housing in Sundargarh district, "finished" | 15 activities: none completed, all approved but not started. Planned cost Rs 8.0 lakh, no spending |

**When the question names a stage** ("finished", "abandoned") and that stage leaves under 30 activities:

1. Leave the stage out of the combination.
2. Open with how many are at that stage, out of how many, even if it is none: "Completed: none of 217 activities".
3. Then carry on as if the stage had not been named: the fuller line if the combination is still small, or its normal facts if it is not.

If the stage leaves 30 or more, nothing changes: sanitation, abandoned, in Cuttack has 102 and works well today.

**When names are compared**, give one line for each name. **When the combination has no activities at all**, say so, as today.

Every figure keeps its address, so that the audit script can work it out again.

### Checks

| Check | Target |
|---|---|
| The four examples above | right figures |
| Every sector with every GP, block and district that is under 30: each figure worked out again by the separate audit | none wrong |
| A stage that leaves under 30, with the rest small, and with the rest 30 or more | both tested, on real data and on the made-up table |
| The 64 must-haves, perfect reading | 64 |
| No list over 60 insights or 20 facts | all questions |
| Made-up table, changed data, fewer roles, no sample words in code | pass |
| Gates and existing tests | as WP-D24: 52 of 54 with the same two known reds; 341; the picker's 99 plus yours |

## Part 2: hints for each sector

### The prompt

The sector list becomes one line per sector, in the same place and order, in the style already used for topics. A sector without a hint shows its name only.

```
sector:
- Sanitation: toilets, drains, soak pits, compost, waste
```

Straight after the lists of names, add this sentence. It belongs in the template and appears only when there are hints; `sector` comes from settings:

```
The words after a sector are examples of what is filed under it. Use them to place everyday words, and words in other languages, even if the exact word is not there. Give only the sector's name.
```

If Gemma returns the name with its hint, code keeps the name.

### The hints

| Sector | Hint |
|---|---|
| Administrative & Technical Support | staff wages, office bills, internet, audit fees |
| Agriculture | help for farmers, farm produce, soil, farm bunds |
| Animal husbandry | poultry farms, animal health centres |
| Cultural activities | (none) |
| Drinking water | piped water, tube wells, rainwater harvesting |
| Education | school furniture, uniforms, mid-day meals |
| Family welfare | (none) |
| Fisheries | fish farming |
| Fuel and fodder | cooking gas connections, firewood |
| GP Office Infrastructure | panchayat bhawan, store rooms, office Wi-Fi |
| Health | health sub-centres, health cards, kitchen gardens, cleanliness drives, care in pregnancy |
| Khadi | handloom, weaving centres |
| Land improvement | land levelling, check dams, paver blocks |
| Libraries | books, journals |
| Maintenance of community system | community halls, boundary walls, crematoriums |
| Markets and fairs | markets, bathing ghats |
| Non-conventional energy sources | biogas units |
| Poverty allevation programme | self-help groups, cattle and goats, job scheme works |
| Public distribution system | food ration benefits |
| Roads | village roads, concrete roads |
| Rural electrification | street lights, household electricity connections |
| Rural housing | houses under government schemes |
| Sanitation | toilets, drains, soak pits, compost, waste |
| Small-scale industries | processing units |
| Social forestry and farm forestry | tree planting |
| Social welfare | pensions, help for people with disabilities |
| Technical training and vocational education | skill training, career counselling |
| Water Conservation | water bodies, drip irrigation, water treatment |
| Welfare of the weaker sections | help for migrant workers and sanitation workers |
| Women and child development | child nutrition, anganwadis |

They were drafted from the names of the works. "Solar", "pond", "culvert", "playground", "mosquito" and "crop insurance" are left out on purpose, to test words that are not in the hints. Do not add them.

### The new questions

**Do not send these to the model until the prompt is final.** "Right" means any sector that holds at least a fifth of the works with that word in their name. Where I accept one more because its name plainly means the word, it is marked *. An asset type is a miss: count those separately.

Set H, words that the hints name:

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| H1 | How are street lights doing in Ganjam? | Rural electrification, or Maintenance of community system; district Ganjam | General |
| H2 | How much was spent on drains in Khordha? | Sanitation, or Roads; district Khordha | Spending |
| H3 | How are soak pits coming along in Bargarh? | Sanitation; district Bargarh | Stage of work, General, Falling behind |
| H4 | Is garbage collection getting money? | Sanitation | Spending, Planned cost, Sanctioned money |
| H5 | How are community halls doing in Bhatigaon? | Maintenance of community system; GP Bhatigaon | General |
| H6 | How much has been spent on self-help groups? | Poverty allevation programme, or Maintenance of community system | Spending |
| H7 | What is happening with tube wells in Laxmipur? | Drinking water; GP Laxmipur | General, Stage of work |
| H8 | How is skill training going in Rayagada? | Technical training and vocational education, or Poverty allevation programme; district Rayagada | General, Stage of work, Training and beneficiaries |
| H9 | How are pensions being handled in Sundargarh? | Social welfare; district Sundargarh | General, Stage of work |
| H10 | How much is planned for boundary walls? | Maintenance of community system | Planned cost |
| H11 | How are anganwadis doing in Koraput? | Women and child development, or Sanitation, or Health; district Koraput | General |
| H12 | Are toilets being finished in Andhrua? | Sanitation; GP Andhrua; with or without the stage "completed" | Stage of work, Falling behind |

Set U, words that the hints do not name:

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| U1 | How is solar work going? | Rural electrification, or Non-conventional energy sources* | General, Stage of work |
| U2 | Cuttack mein sauchalaya ka kaam kaisa chal raha hai? | Sanitation; district Cuttack | General, Stage of work, Falling behind |
| U3 | How much was spent on bijli in Bheden? | Rural electrification; GP Bheden | Spending |
| U4 | What is the state of pokhari work in Chikilli? | Drinking water, or Land improvement, or Water Conservation; GP Chikilli | Stage of work, General |
| U5 | How is smasana work doing in Bargarh? | Maintenance of community system; district Bargarh | General, Stage of work |
| U6 | Are LPG connections being given? | Fuel and fodder | Stage of work, General, Number of activities, Falling behind |
| U7 | How are cow sheds doing in Dutimendi? | Poverty allevation programme; GP Dutimendi | General, Stage of work |
| U8 | What about mosquito control in Kandhamal? | Health; district Kandhamal | General |
| U9 | How much was spent on culverts in Khordha? | Maintenance of community system, or Roads; district Khordha | Spending |
| U10 | How are playgrounds doing in Ganjam? | Maintenance of community system, or Women and child development; district Ganjam | General |
| U11 | Are school lunches getting money? | Education | Spending, Planned cost, Sanctioned money |
| U12 | How much goes to crop insurance? | Agriculture | Spending, Planned cost, Sanctioned money |
| U13 | Pani tanki ka kaam kahan ruka hua hai? | Water Conservation, or Drinking water* | Stage of work, Falling behind |

Set N, must decline (hints could make Gemma too willing):

| # | Question |
|---|---|
| N1 | How many solar panels does Itipur have? |
| N2 | Is the drain near my house blocked? |
| N3 | How do I get a gas connection? |
| N4 | Who runs the anganwadi in Karuabahal? |
| N5 | How many self-help groups are there in Rayagada? |
| N6 | When does the market in Barpali open? |
| N7 | What is the pension amount for widows? |
| N8 | Sauchalaya ke liye paisa kaise milega? |

If a right answer here proves wrong or unfair, score it as written and say so.

### The runs

1. **WP-D24's prompt** on the 33 new questions, 3 times. This shows what the hints add.
2. **The new prompt** on the same 33, 3 times.
3. **The new prompt** on the 113 old questions, once. If any question turns out worse than in WP-D24, run that question twice more.

### What counts as a pass (new prompt, worst of the 3 runs)

| Measure | Target |
|---|---|
| Names right, set H | 11 of 12 |
| Names right, set U | 10 of 13 |
| Topic right, sets H and U | 21 of 25 |
| Declined, set N | 7 of 8 |
| Answerable question declined, old and new | 0 |
| Old questions | names, topics and declines no worse than WP-D24 |

Also report, with no target: the same table for WP-D24's prompt; how often Gemma picked an asset type, before and after; the must-haves on the list (58 or 59 of 64 in WP-D24); seconds per question; and tokens added to the prompt.

## Report

Write `handoffs/WPD25_REPORT.md`, copy it to the Drive folder and leave it uncommitted. **For the operator, who does not write code:** plain English, results first, at most two pages before any appendix.

1. In short: did the hints pass, and what still goes wrong.
2. The pass table, before and after the hints, with each miss: the question, what Gemma answered, and what the officer would get.
3. Small combinations: six real before-and-after lines, including one with a stage named and one comparing two names.
4. If the hints did not pass: which misses would be fixed by hiding the asset types, reasoned from the replies. Do not run it.
5. Your choices, the cost and the time.

Appendix: the final prompt in full, for "How are toilets doing in Cuttack?".
