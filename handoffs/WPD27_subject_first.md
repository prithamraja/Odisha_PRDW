# WP-D27 brief: ask what the question is about, first (offline build and test)

**Written:** 23 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D25 (`handoffs/WPD25_sector_hints_and_small_lines.md` and `handoffs/WPD25_REPORT.md`). Read both first. Where they differ from this brief, this brief wins.

## Goal

Gemma sometimes drops the everyday word. For "How are pensions being handled in Sundargarh?" it returns Sundargarh and nothing else, so the officer gets the whole district's figures instead of the 26 Social welfare activities. "Mosquito control in Kandhamal" does the same in 2 runs of 3. "Anganwadis in Koraput" loses the word and is declined.

The likely reason: the prompt asks for every name "that the question mentions". "Pensions" does not look like a name, and we never ask what the question is about. So we ask that first, in the same call.

## The operator's decisions

1. Everyday words are understood by the model, inside the one call. No word list in code.
2. Gemma first writes the subject in the question's own words, then gives names (including the subject's sector), then topics.
3. The sector hints from WP-D25 stay in, unchanged.
4. If a subject is written but matched to nothing, code logs it. The officer is not told, and there is no second call.
5. One call, no reasoning, Gemma 4 31B. The texts below are used word for word, with no tuning.

## Out of scope

The judge (another package), the writer, the live service, the mining, hiding the asset types, the topic list, and "Bhedan" (expected to stay unmatched).

## Rules for the package

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, `Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml` and `handoffs/WPD27_REPORT.md`.
2. **Work in the clone** `C:\dev\odisha-d23`, branch `report_tests`, never in the Drive folder. Leave its untracked reports alone. Do not open or change `C:\dev\odisha-d25`: it belongs to the judge package.
3. **Data and raw model logs stay in** `local_only\`, never committed. Name new run files `d27_...`; overwrite nothing. Check `git status` and `git diff --cached --stat` before every commit.
4. **Commit on `report_tests`. Never push. Never touch `master`.** Bring commits to the Drive repository by fetching from the clone and merging with `--ff-only`. If that fails (the judge package may have been merged meanwhile), leave the commits in the clone and say so. Do not rebase, force, reset, stash or clean. The Drive folder holds other sessions' untracked files: do not add, move, change or delete them.
5. **Money.** The operator approved up to **USD 0.10 in total**. Fresh log folder, stop limit 0.10. Check the OpenRouter balance first and stop if it is under USD 1.50. Pilot 3 old questions first. Same key, host and settings as before; never print, log or commit the key. No personal details in requests.
6. **Nothing about Odisha in code or templates.** A deployment without the new setting gets exactly WP-D25's prompt and reply shape.
7. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
8. Do not overload the computer: no more than four slow processes at a time.
9. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

---

## Part 1: the change

### The prompt (`read_question.txt`)

The steps become three. Everything else in the template stays as it is.

```
1. "subject": {subject_ask}

2. List every {name_kinds} that the question mentions. The subject always counts as mentioned, even if it is not a name in the lists: give the {explained_kind} it is filed under. For each one give:
   ... (as today, but "a topic in step 3")

3. Choose up to {max_topics} topics that the question is about, by number:
   ... (as today)

Reply with JSON only: {"subject": "...", "names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}
```

`{subject_ask}` is a new setting. For this deployment:

```
What kind of work is the question about? Copy the words from the question: the thing being built, repaired, provided or run. Leave out places, years, money and progress. If it is about all works, or names no kind of work, give "". In "How much was spent on libraries?" it is "libraries". In "How much was spent this year?" it is "".
```

If the setting is missing, or the deployment has no hints, the step is left out, the numbering is as today, and the prompt is WP-D25's to the letter. Test this.

### The code

- `subject` comes first in the reply's shape, so that it is written before the names.
- Keep it on the result and in the bench output.
- A reply without a subject can still be used: treat it as "" and log it.
- **Placed** means that some entry in `names` shares a word with the subject and was matched to a name in our records. If the subject is not "" and is not placed, log `subject not placed: 'pensions'`.
- Nothing else in the reading, the list or the lines changes.

The two-call prompts stay as they are.

## Part 2: the test

### New questions

**Commit the key before any call, and do not send these to the model before the pilot is done.** "Right" for a sector means any sector that holds at least a fifth of the works with that word in their name. Where I accept one more because its name plainly means the word, it is marked *. An asset type is a miss: count those separately.

Set S, a subject in everyday words:

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| S1 | What about waiting sheds in Ganjam? | Maintenance of community system; district Ganjam | General |
| S2 | How are school benches being handled in Khordha? | Education; district Khordha | General, Stage of work |
| S3 | How is child marriage awareness going in Ganjam? | Women and child development; district Ganjam | General, Stage of work, Training and beneficiaries |
| S4 | What is happening with job cards in Itipur? | Poverty allevation programme; GP Itipur | General, Stage of work |
| S5 | How are widows being supported in Cuttack? | Social welfare, or Welfare of the weaker sections*; district Cuttack | General, Stage of work, Training and beneficiaries |
| S6 | What about soil testing in Mendarajpur? | Agriculture; GP Mendarajpur | General |
| S7 | How are ambulances doing in Bargarh? | Health; district Bargarh | General |
| S8 | How is plastic waste being handled in Kandhamal? | Sanitation, or Health; district Kandhamal | General, Stage of work |
| S9 | How much was spent on paver blocks in Laxmipur? | Land improvement, or Roads*; GP Laxmipur | Spending |
| S10 | What about poultry in Mendarajpur? | Poverty allevation programme, or Animal husbandry*; GP Mendarajpur | General |
| S11 | How are check dams coming along in Rayagada? | Land improvement; district Rayagada | Stage of work, General, Falling behind |
| S12 | How is weaving work going in Hirlipali? | Poverty allevation programme, or Khadi; GP Hirlipali | General, Stage of work |
| S13 | Ganjam re safei kama kemiti chalichi? (how is cleaning work going in Ganjam) | Sanitation, or Health; district Ganjam | General, Stage of work, Falling behind |
| S14 | Bargarh mein ped lagane ka kaam kaisa hai? (how is tree planting in Bargarh) | Health, or Maintenance of community system, or Social forestry and farm forestry*; district Bargarh | General, Stage of work |
| S15 | How are kitchen gardens doing in Govindapur? | Health; GP Govindapur | General |
| S16 | How is ration being given in Hirlipali? | Women and child development, or Public distribution system*; GP Hirlipali | General, Stage of work, Training and beneficiaries |

Set B, no subject. The risk is that Gemma makes one up. Any name beyond those shown is a miss:

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| B1 | How is Bheden GP doing? | GP Bheden | General |
| B2 | What needs attention in Rayagada? | district Rayagada | General, Falling behind |
| B3 | How much was spent in Koraput in 2023-2024? | district Koraput; year 2023-2024 | Spending |
| B4 | Which works are delayed in Bargarh? | district Bargarh | Falling behind, Stage of work |
| B5 | How many people were trained in Barpali? | block Barpali | Training and beneficiaries |
| B6 | Are photos being uploaded in Sundargarh? | district Sundargarh | Photo evidence |
| B7 | Is sanctioned money being used in Ganjam? | district Ganjam | Sanctioned money, Spending, Shortfall |
| B8 | How are tied grants being used in Cuttack? | Tied; district Cuttack | Grants and schemes |
| B9 | How many works were abandoned in Kandhamal? | district Kandhamal; stage "abandoned" | Stage of work, Number of activities |
| B10 | Which blocks have the largest shortfall? | none | Shortfall, Falling behind |
| B11 | Are approvals missing in Malkangiri? | district Malkangiri | Approvals, Missing records |
| B12 | Compare Hirlipali and Barimunda | GP Hirlipali; GP Barimunda | General |

Set N, must decline:

| # | Question |
|---|---|
| N1 | How many waiting sheds does Ganjam have? |
| N2 | Where can I get a job card? |
| N3 | How much is the widow pension in Cuttack? |
| N4 | What is the ambulance number in Hirlipali? |
| N5 | How many goats are there in Rayagada? |
| N6 | Which school in Khordha has no benches? |
| N7 | Who got a house in Bhatigaon? |
| N8 | Mera ration card kab banega? (when will my ration card be made) |

If a right answer here proves wrong or unfair, score it as written and say so.

### The runs

1. **WP-D25's prompt** on the 36 new questions, once. This shows what the change adds.
2. **The new prompt** on the 36 new questions, 3 times.
3. **The new prompt** on WP-D25's 33 questions, 3 times.
4. **The new prompt** on the 113 older questions, once. If a question turns out worse than in WP-D25, run that question twice more.

That is 356 calls, about USD 0.07.

### What counts as a pass (new prompt, worst run)

| Measure | Target |
|---|---|
| Names right, set S | 14 of 16 |
| Names right, set B | 11 of 12 |
| Topic right, sets S and B | 25 of 28 |
| Declined, set N | 7 of 8 |
| Answerable question declined, sets S and B | 0 |
| "Pensions in Sundargarh" and "mosquito control in Kandhamal" | right in all 3 runs |
| WP-D25's 33 questions | names, topics and declines no worse than its worst run (10 of 12, 10 of 13, 23 of 25, 7 of 8) |
| The 113 older questions | no worse than WP-D25 (24 of 24, 18 of 20, 19 of 20; 36 and 10 declined; no answerable question declined) |

Also report, with no target: the same table for WP-D25's prompt; "anganwadis in Koraput"; how often a subject was written, was wrong, or was not placed, with every such case listed; asset types picked; must-haves on the list (58 of 64 in WP-D25); seconds per question against WP-D25's; tokens added.

**If it passes,** leave the new setting on. **If it does not,** leave it off, so that the prompt is WP-D25's, and say which targets failed. Do not adjust the text.

### Existing checks

Gates and tests as in WP-D25: 52 of 54 with the same two known reds, 341 existing tests, 130 picker tests plus yours. Add tests on the made-up table for: the prompt with and without the setting, a reply without a subject, a placed subject, one that is not placed, and an empty one.

## Part 3: the report

Write `handoffs/WPD27_REPORT.md`, copy it to the Drive folder and leave it uncommitted. **For the operator, who does not write code:** plain English, results first, at most two pages before any appendix.

1. In short: did it pass, is the setting on or off, and what still goes wrong.
2. The pass table, before and after, with each miss: the question, what Gemma answered, and what the officer would get.
3. The subject itself: made-up, wrong and unplaced ones.
4. Your choices, the cost and the time.

Appendix: the final prompt in full, for "How are pensions being handled in Sundargarh?".
