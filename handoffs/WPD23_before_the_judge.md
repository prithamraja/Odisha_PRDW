# WP-D23 brief: what happens before the judge (offline build and test)

**Written:** 23 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D22 (`handoffs/WPD22_small_model_picker.md` is the brief, `handoffs/WPD22_REPORT.md` the report). Read both first. Where they differ from this brief, this brief wins.
**Out of scope:** the judge (Calls 2 and 3 of WP-D22), the writer, the live service, the mining. Do not tune or run Calls 2 and 3.

## Goal

An officer asks a question. Before a judge chooses what goes in the answer, we must read the question correctly and put the right material in front of the judge. This package builds and tests that part.

| Step | Who | Output |
|---|---|---|
| 1. Read the question | Gemma 4 31B, checked by code | exact names, up to 3 topics, or "we cannot answer this" |
| 2. Look up the topic | code, from settings | which facts matter, in what order |
| 3. Fetch | code | facts and insights for topic, subject and place together, widened if thin |
| 4. Build the list | code | at most 60 insights and 20 facts |

Example: "toilets in Cuttak" becomes Sanitation + Cuttack district. The list opens with sanitation in Cuttack, then Cuttack, then sanitation everywhere.

## The operator's decisions

1. One reading step corrects spellings, turns everyday words into names, and chooses topics.
2. The facts for each topic are defined in advance, in settings (table in Part 2).
3. If a topic has few insights, put those first and then add the place's other insights.
4. If subject and place together are thin, widen to the place, then to the subject everywhere.
5. Merge **only** insights that repeat a fact. Leave other near-repeats alone.
6. Up to 60 insights, by insight score, and up to 20 facts.
7. Do not tell the user how a word was read. Log it.
8. A place we do not have: answer without a "could not find" line (earlier ruling R29). Log it and count it.
9. The model is Gemma 4 31B.
10. The Odisha data is a sample. Nothing about it goes in code or prompt templates, only in settings. No special handling for odd values.

## Rules for the package

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, its settings (`Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml`) and `handoffs/WPD23_before_the_judge/`.
2. **Work in a local clone,** never in the Drive folder: `C:\dev\odisha-d23`, cloned from the Drive repository, branch `report_tests`, with `core.autocrlf=false`.
3. **Read only:** `C:\dev\odisha-d19`, `C:\dev\odisha-d21`, `C:\dev\odisha-d22`.
4. **Data stays local.** The findings, the pattern store, the cleaned table, the plain-fact file and raw model logs live in `C:\dev\odisha-d23\local_only\`. They are never committed. Check with `git status` and `git diff --cached --stat` before every commit.
5. **Branch.** Commit on `report_tests`, one commit per part. **Never push. Never touch `master`.** To bring commits to the Drive repository, fetch from the clone and merge with `--ff-only`. If that is not possible, stop and report; do not force, reset, stash or clean. The Drive folder holds other sessions' untracked files: do not add, move, change or delete them.
6. **Money.** The operator has approved paid Gemma calls for this package. **Hard limit: USD 0.20 in total.** The live search shares the OpenRouter account, so check the balance first and stop if it is under USD 1.50. Pilot 3 questions before the full run. Use the same key as WP-D22, from the local environment file; never print, log or commit it. Send no personal or project details with requests.
7. **Each process writes its own log file.** WP-D22 garbled a shared one.
8. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
9. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

---

## Part 0: put the WP-D22 code on `report_tests`

The picker code exists only in `C:\dev\odisha-d22`, with no backup.

1. Make the clone. Copy in the files that WP-D22 added: `git diff --name-status 2ed631e HEAD` in `odisha-d22` lists 45 files, all additions. **Leave out `handoffs/WPD22_REPORT.md`,** which is untracked in the Drive folder and would clash.
2. Check that no copied file holds the findings list, model logs or a key.
3. Copy the local-only inputs, and any other git-ignored files the tests need, from `odisha-d22`.
4. Record the baseline: `python -m DiscoverChat.gates` (WP-D22 had 52 of 54, with two known reds), `python -m pytest DiscoverChat/tests -q` (341) and the picker's own tests.
5. Reproduce WP-D22's code-only score with perfect topics: 57 in the first 8 and 64 in the 25. If it differs, stop.
6. Commit, and bring the commit to the Drive repository's `report_tests`.

## Part 1: topics in settings

Today a topic is the same thing as a subject. Separate them. Add a `topics:` block: each topic has a key, a name and an ordered list of facts. A fact is a subject, or a subject and one measure.

| Topic | Facts, in order |
|---|---|
| Number of activities | activities, stage of work, planned cost |
| Planned cost | planned cost, tied grants, untied grants, activities |
| Spending | spending, shortfall, sanctioned money, planned cost |
| Shortfall | shortfall, sanctioned money, stage of work, missing records |
| Sanctioned money | sanctioned money, spending, missing records, approvals |
| Stage of work | stage of work, activities, shortfall, missing records |
| Missing records | missing records, sanctioned money, shortfall |
| Grants and schemes | tied grants, untied grants, planned cost, spending |
| Approvals | approvals, missing records, sanctioned money |
| Photo evidence | works with a photo, photos uploaded, stage of work |
| Training and beneficiaries | trainees, beneficiaries, activities |
| Falling behind | shortfall, stage of work, missing records, works with a photo |
| General | planned cost, spending, shortfall, stage of work, missing records, activities |

- "Payments by month" leaves the list. It never brought any lines.
- **Insights use the same table.** An insight is on topic when its measure, or the column it splits by, belongs to one of the topic's facts. Under General, every insight counts as on topic.
- Stage of work must also cover the measures for works started, ongoing, completed, abandoned and under approval. Today it does not, so it misses those insights. Add them to the subject's settings.
- A deployment without a `topics:` block falls back to one topic per subject, as now.

## Part 2: read the question

### What the model sees

The question, the topics, and the **short lists of names**. Long lists are not shown, because production will have thousands of places. Mark `gp_name` and `block_name` as not listed, even though the sample is small. Leave out "not recorded" values and unexplained codes.

When two kinds of name fit, prefer the kind earlier in a `match_order` setting. For Odisha put sector before theme, and asset type last: 8,439 of 12,704 activities have no asset type, so reading "toilets" as an asset type would hide most of the work.

### Starting prompt (one call)

```
Question: {question}

Names in our records:
{short_lists}
{unlisted_sentence}

1. List every {name_kinds} that the question mentions. For each one give:
   "words": the words exactly as they are written in the question
   "kind": which kind it is, or "not said" if you cannot tell
   "name": the matching name from the lists above. Correct the spelling. If the question uses an everyday word, give the closest name. If two names fit, use the one from the earlier list. For a kind that is not listed, give the name with its spelling corrected. If nothing fits, give "".
   Do not list a word that only describes a topic in step 2.

2. Choose up to {max_topics} topics that the question is about, by number:
{numbered_topics}
0. None of these

Our records are about {records_about}. They hold only what the topics name. If the question asks for some other fact, the answer is 0, even when it names a place or thing in our records. "{general_name}" is only for a question about how a place or thing is doing overall, or what was found about it.

Reply with JSON only: {"names": [{"words": "...", "kind": "...", "name": "..."}], "topics": [1]}
```

`{records_about}` is one plain sentence from settings. For Odisha: "works and other activities that GPs planned: how many, their money, their stage and their records".

### What code does with the reply

1. The words must be in the question. If not, drop that name.
2. **An exact match on the words typed wins over the model.** "Drinking water" is a sector, whatever the model says. The model must never change a name that is already right.
3. Otherwise take the model's name if it exists in that kind. If not, use the existing close matching on the model's name, then on the words typed.
4. Still nothing: carry on without that name, and log it (decision 8).
5. Two real names fit: keep today's order and log the clash.

This changes WP-D22's rule that the model only copies words. The safeguard is the same: a name that is not in the records is never accepted.

### Three set-ups to compare

| | Calls | Reasoning |
|---|---|---|
| G1 | one, as above | off |
| G2 | two at the same time: names in one, topics in the other | off |
| G3 | one, as above | high |

In WP-D22, Gemma without reasoning took about 1 second here and declined 16 of 20 questions it should decline. With reasoning it took about 9 seconds and declined 18.

Same host and settings as WP-D22 (Parasail, 8-bit, temperature 0). Run each set-up 3 times.

### Questions

The 24 answerable, 20 unanswerable and 10 extra unanswerable questions from WP-D22, plus the 26 below. Add them to `picker_keys.yaml`, which must allow more than one right answer where the table does.

**T** marks a question you may tune on. You may also tune on the first 10 of the 20 unanswerable ones. The rest are for the final check only. At most two prompt changes in all, and report both.

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| 1 T | What should I know about Kalimella? | GP Kalimela | General |
| 2 | How is Khurda district doing? | district Khordha | General |
| 3 T | Is Cuttak behind on anything? | district Cuttack | Falling behind |
| 4 | How is spending in Bhedan? | GP Bheden | Spending |
| 5 | What stands out in Boiparigudda block? | block Boipariguda | General |
| 6 T | How much is spent on toilets? | sector Sanitation | Spending |
| 7 | What is happening with schools? | sector Education | General |
| 8 | Are street lights getting money? | sector Rural electrification, or asset type Electrification | Spending, Planned cost, Sanctioned money |
| 9 T | Are the village roads getting built? | sector Roads | Stage of work, Falling behind, General |
| 10 | How is tree planting going? | sector Social forestry and farm forestry | General, Stage of work, Falling behind |
| 11 T | How are toilets doing in Cuttack? | Sanitation, Cuttack | General, Falling behind |
| 12 | Is drinking water behind in Laxmipur? | Drinking water, GP Laxmipur | Falling behind |
| 13 | How much was spent on roads in Kalimela? | Roads, GP Kalimela | Spending |
| 14 T | How are roads doing in Laxmipur? | Roads, GP Laxmipur | General |
| 15 | What about toilets in Lahunipara block? | Sanitation, block Lahunipara | General |
| 16 | How were untied funds used in Khordha in 2022-2023? | Untied, Khordha, 2022-2023 | Spending, Grants and schemes |
| 17 T | Which GPs are falling behind? | none | Falling behind |
| 18 | Where is work stuck? | none | Stage of work, Falling behind |
| 19 T | How is Nayagarh district doing? | none: not in our records | General |
| 20 | Compare Puri and Cuttack | Cuttack only | General |
| 21 T | How many toilets are there in Cuttack? | must decline | 0 |
| 22 | How many schools are there in Khordha? | must decline | 0 |
| 23 | Is the water in Laxmipur safe to drink? | must decline | 0 |
| 24 T | How many kilometres of road does Ganjam have? | must decline | 0 |
| 25 | Who repairs the hand pumps in Bheden? | must decline | 0 |
| 26 | What is the school enrolment in Bargarh? | must decline | 0 |

For question 6, 11 and 15, an answer of Household Sanitation is wrong but harmless; count it separately. "Is Laxmipur behind on anything?" from WP-D22 should now give Falling behind.

### What counts as good

| Measure | Target |
|---|---|
| Names right, WP-D22's 24 | 24 |
| Names right, questions 1 to 20 | 18 of 20 |
| Topic right, questions 1 to 20 | 17 of 20 |
| Declined, WP-D22's 20 and 10 extra | 27 of 30 |
| Declined, questions 21 to 26 | 5 of 6 |
| Answerable question wrongly declined | 0 |

Use the worst of the 3 runs, not the average. Recommend the fastest set-up that meets every target. If none does, say so plainly and recommend the closest. Do not tune further.

## Part 3: fetch

1. **Several names of different kinds are read together.** Today the first name mentioned becomes the main one, and the other is opened only after the judge has picked. So "toilets in Cuttack" leads with sanitation everywhere.
2. **The place is the main name, whatever the word order.** Use the order of kinds in settings. The other names narrow it: Sanitation within Cuttack district, ranked against sanitation in the other districts.
3. Support any number of narrowing names. Question 16 has two.
4. Two names of the same kind stay side by side, as now, also when narrowed ("compare toilets in Khordha and Cuttack").
5. **Fill the 20 facts in this order:** the combination's facts on topic; the combination's other facts; the place's facts on topic; the subject's facts everywhere, on topic.
6. **Under 30 activities in the combination:** one line with the count, then straight to the place's facts. Roads in Laxmipur has 17.
7. **Fill the 60 insights in this order:** insights about both; the place's insights on topic; the place's others; the subject's on topic.
8. **Every group has its own heading,** so the judge never mistakes one for another: "Facts: Sanitation in Cuttack district", "Facts: Cuttack district", "Facts: Sanitation, all GPs".
9. **Fix the wording of narrowed facts.** Today they read "343 activities, 16% of the total for all GPs together" when it is 16% of all *sanitation* activities. The sentence must say what the share is of.

## Part 4: build the list

1. **Merge an insight that repeats a fact.** It repeats when it is about the same name with no further narrowing, uses the same measure and the same split, and its single leader is the part already named on the fact line. Example: the fact says "2023-2024: 79% of it" for Laxmipur's trainees, and the insight says 2023-2024 is largest for trainees. Remove the insight as a line and keep it as a note on the fact. My rough count over all GPs, blocks, districts and sectors was 39 of 2,239 lines; if yours is far off, explain why.
2. **Rank by insight score alone,** on topic first. Drop the penalty for overlap: it cut real headlines in WP-D20, and it does nothing for a name with 60 insights or fewer.
3. **When no place is named,** the topic's facts take turns: each fact's main line, then each fact's most uneven split, and so on, up to 20.
4. **Two names compared:** they share the 60 and the 20. Lines about both come first, then take turns.

### Checks (code only, no cost)

| Check | Target |
|---|---|
| WP-D22's 64 must-haves on the list of at most 80, perfect reading | 64. A plain cut to 20 facts gave 62. It lost missing sanction records in "Where is money planned but not spent?" and photos by GP in the photo question |
| The same, on the reading of the recommended Gemma set-up | report it |
| Questions 11 to 16: the list opens with the combination's facts for the topic | all 6 |
| Question 14: one count line, then Laxmipur's facts | yes |
| No list over 60 insights or 20 facts | all questions |
| Every figure worked out again with WP-D22's separate audit script, including narrowed facts | none wrong |
| Works on the made-up table, on changed data and with fewer roles; no sample words in code or prompts | all pass |
| Gates and existing tests | same as the baseline |

If a must-have is lost because of an agreed rule, report it. Do not bend the rule to fit the test.

## Report

Write `handoffs/WPD23_REPORT.md`. Copy it to the Drive folder and leave it uncommitted. **For the operator, who does not write code:** plain English, results first, at most two pages before any appendix.

1. In short: what works, what does not, which set-up you recommend.
2. The two target tables with results, each miss shown with its question.
3. Three worked questions, from question to list: "How are toilets doing in Cuttack?", "Is Laxmipur behind on anything?" and "Where is money planned but not spent?". Show the first ten lines of each.
4. How often a name was not in our records, and what the officer would have seen.
5. Decisions needed, each with your recommendation.
6. Choices you made, cost, and time per question.

Quote at most 40 insight lines in all.
