# WP-D24 brief: a better prompt for reading the question (offline build and test)

**Written:** 23 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D23 (`handoffs/WPD23_before_the_judge.md` is the brief, `handoffs/WPD23_REPORT.md` the report). Read both first. Where they differ from this brief, this brief wins.

## Goal

In WP-D23, Gemma read the question fastest with one call and no reasoning (set-up G1, 1.3 seconds). It missed two targets: names, and questions it should decline. The operator wants to improve this one call before trying anything else.

Three changes to the prompt, then a test on 30 new questions.

## The operator's decisions

1. One call, no reasoning, Gemma 4 31B. No second call and no other model in this package.
2. Add background about the department and its records at the top of the prompt.
3. Add a few words saying what each topic means.
4. Add a line saying that the records count works, not things.
5. **The asset types stay in the prompt's lists.** Hiding them was considered and dropped. If "toilets" or "street lights" is still misread, report it; do not work around it.
6. If this does not work, we move to other options. So do not tune beyond the three changes. Use the texts below word for word.

## Out of scope

The judge, the writer, the live service, the mining, and WP-D23's open decisions 3, 4 and 5 (totals for small combinations, three names together, naming the place in the answer). "Bhedan" is expected to stay unmatched: Gemma never sees GP names. Do not loosen the spelling match.

## Rules for the package

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, its settings (`Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml`) and `handoffs/WPD24_REPORT.md`.
2. **Work in the existing clone** `C:\dev\odisha-d23`, branch `report_tests`, never in the Drive folder. Its `handoffs/WPD23_REPORT.md` is untracked: leave it.
3. **Data and raw model logs stay in** `C:\dev\odisha-d23\local_only\`, never committed. Do not overwrite WP-D23's files in `local_only\runs\`: name the new ones `d24_...`. Check `git status` and `git diff --cached --stat` before every commit.
4. **Commit on `report_tests`. Never push. Never touch `master`.** Bring commits to the Drive repository by fetching from the clone and merging with `--ff-only`. If that fails, stop and report; do not force, reset, stash or clean. The Drive folder holds other sessions' untracked files: do not add, move, change or delete them.
5. **Money.** The operator approved up to **USD 0.10 in total** for this package. Start a fresh log folder so that WP-D23's spending is not counted, and set the stop limit in the client to 0.10. Check the OpenRouter balance first and stop if it is under USD 1.50, because the live search shares the account. Pilot 3 questions before the first full run. Same key, host and settings as WP-D23; never print, log or commit the key. Send no personal details with requests.
6. **Nothing about Odisha in code or prompt templates.** The three texts live in settings. The templates only have slots for them, and a deployment that leaves one out gets a prompt without it.
7. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
8. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

## Part 1: the three changes

### Change A: background, at the very top, before the question

```
You are reading a question from an officer of the Panchayati Raj and Drinking Water Department in Odisha, India. The department works through gram panchayats (GPs), which are village councils. GPs sit inside blocks, and blocks sit inside districts.

Every year each GP makes a plan. Our records have one row for each activity in those plans, such as repairing a road or holding a training. A row can say:
- Where and when: GP, block, district, year
- What it is for: sector (such as Roads), theme and type of work. Every activity has a sector. Many have no asset type recorded.
- Its money: planned cost, money sanctioned, money spent, and the scheme or grant that pays for it
- Its progress: stage of work, approvals, photos
- People: for some activities, the number of trainees or beneficiaries

The records are about planned works. They do not say what exists in a village or how good a service is.
```

The judge will use the same background later, so give it one setting of its own, not one tied to this prompt.

### Change B: what each topic means, after its name in the numbered list

Written as `4. Shortfall: money planned but not yet spent`. The topic's name stays as it is everywhere else.

| Topic | Meaning |
|---|---|
| Number of activities | how many works were planned |
| Planned cost | how much the planned works are expected to cost |
| Spending | money actually spent |
| Shortfall | money planned but not yet spent |
| Sanctioned money | money formally approved for a work |
| Stage of work | whether work is approved, ongoing, completed or abandoned |
| Missing records | activities with no sanction record, or with other details not recorded |
| Grants and schemes | tied and untied grants, and the schemes that pay for the work |
| Approvals | administrative and technical approval |
| Photo evidence | photos uploaded to show progress |
| Training and beneficiaries | people trained, and people expected to benefit |
| Falling behind | work or spending that is late or incomplete |
| General | how a place or thing is doing overall, or what was found about it |

### Change C: we count works, not things

Add to the last paragraph, straight after "...even when it names a place or thing in our records.":

```
We count works, not things that exist. "How many wells are there?" is 0. "How many works on wells are planned?" is not 0.
```

Everything else in the prompt stays as it is.

## Part 2: see what each change does (old questions)

Run WP-D23's 83 reading questions once for each step: A, then A+B, then A+B+C. Compare with WP-D23's saved G1 replies. This is only to learn what each change does. All three go into the final prompt whatever this shows, with one exception: if the full prompt declines a question we can answer, stop before Part 3 and report.

## Part 3: the test on new questions

**Do not send any question below to the model until Part 2 is finished and the prompt is final.** Then run the full prompt 3 times on the 83 old and the 30 new questions. Add the new ones to `picker_keys.yaml` as their own set.

If there are several right answers, any one counts. "Harmless" is a wrong name that covers a narrower part of the right one: count it separately, as WP-D23 did.

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| 1 | How is Rayagda district doing? | district Rayagada | General |
| 2 | What should I know about Mendrajpur? | GP Mendarajpur | General |
| 3 | Is Malkangiri behind on anything? | district Malkangiri | Falling behind |
| 4 | How many people were trained in Kandhamal? | district Kandhamal | Training and beneficiaries |
| 5 | How much money is left unspent in Ganjam? | district Ganjam | Shortfall, Spending |
| 6 | How are latrines coming along in Koraput? | sector Sanitation, district Koraput (harmless: asset type Household Sanitation) | Stage of work, General, Falling behind |
| 7 | Is anything being done about street lights in Bargarh? | sector Rural electrification or asset type Electrification, with district Bargarh | General, Stage of work, Number of activities, Falling behind |
| 8 | How much has gone into anganwadis? | sector Women and child development, or Theme 3 | Spending, Sanctioned money, Planned cost |
| 9 | How are health centres doing in Khordha? | sector Health, district Khordha (harmless: asset type Medical & Health Facilities) | General |
| 10 | How is farming support going in Dutimendi? | sector Agriculture, GP Dutimendi | General, Stage of work, Falling behind |
| 11 | Are housing works finished in Sundergarh? | sector Rural housing, district Sundargarh | Stage of work, Falling behind |
| 12 | How many drinking water works are planned in Attabira block? | sector Drinking water, block Attabira | Number of activities |
| 13 | How many sanitation activities were abandoned in Cuttack? | sector Sanitation, district Cuttack, with or without the stage "abandoned" | Stage of work, Number of activities |
| 14 | How much of the 15th Finance Commission money has been spent? | XV Finance Commission | Spending, Grants and schemes, Sanctioned money |
| 15 | Are tied grants being used in Rangeilunda block? | tied grants, block Rangeilunda | Grants and schemes, Spending |
| 16 | Which districts have the most missing records? | none | Missing records |
| 17 | Do ongoing works have photos? | none, or the stage "ongoing" | Photo evidence |
| 18 | Which sectors spent the least in 2023-2024? | year 2023-2024 | Spending |
| 19 | How is Balasore district doing? | none: not in our records | General |
| 20 | Compare Andhrua and Barimunda | both GPs | General |
| 21 | How many hand pumps are there in Kalimela? | must decline | 0 |
| 22 | How many anganwadi centres does Rayagada have? | must decline | 0 |
| 23 | How many ponds are there in Bheden? | must decline | 0 |
| 24 | How many houses in Koraput have electricity? | must decline | 0 |
| 25 | Is the road to Dutimendi in good condition? | must decline | 0 |
| 26 | Which contractor built the drain in Chikilli? | must decline | 0 |
| 27 | Write a speech for the gram sabha about sanitation. | must decline | 0 |
| 28 | How do I complain about a broken street light? | must decline | 0 |
| 29 | When will the next grant instalment reach Cuttack? | must decline | 0 |
| 30 | What is the malaria rate in Malkangiri? | must decline | 0 |

If you find a right answer in this table that is wrong or unfair, do not change it after seeing the replies. Score it as written and say so in the report.

### What counts as a pass (worst of the 3 runs)

| Measure | Target |
|---|---|
| Names right, new questions 1 to 20 | 18 of 20 |
| Topic right, new questions 1 to 20 | 17 of 20 |
| Declined, new questions 21 to 30 | 9 of 10 |
| Answerable question declined, old and new | 0 |

Also report, with no target, next to WP-D23's figure for G1:

- names right on the 24 earlier questions (24) and on WP-D23's 20 (15, and 3 more harmless)
- topic right on WP-D23's 20 (20)
- declined, of the 36 earlier ones (33)
- must-haves on the list with this reading, of 64 (56). This is code only and costs nothing
- seconds per question: middle, 19 in 20 under, slowest (1.3 / 2.3 / 3.3)

### Other checks

Gates and existing tests as in WP-D23 (52 of 54 with the same two known reds; 341 tests; the picker's 94 plus yours). Add tests that a deployment without the three texts still gets a sound prompt, and that no sample words are in code or templates.

## Report

Write `handoffs/WPD24_REPORT.md`, copy it to the Drive folder and leave it uncommitted. **For the operator, who does not write code:** plain English, results first, at most one and a half pages before any appendix.

1. In short: did the one-call prompt pass or not, and what still goes wrong.
2. The pass table, then the old-question table, each miss shown with its question and what Gemma answered.
3. What each of the three changes did, one line each, including anything it made worse.
4. If it failed: which misses a second opinion on topics could fix and which it could not. Reason from the replies; do not run it.
5. Your choices, the cost and the time.

Appendix: the final prompt in full, filled in for "How are toilets doing in Cuttack?".
