# WP-D28 brief: places by spelling, the subject step fixed, and better topic descriptions (offline build and test)

**Written:** 24 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D27 (`handoffs/WPD27_subject_first.md`, `handoffs/WPD27_REPORT.md`). Read both first. Where they differ from this brief, this brief wins.

## Goal

Three changes to the one-call prompt that reads the question:

1. **Places are matched by spelling.** District names leave the prompt. Gemma copies the place as typed, and code finds the closest name, as it already does for GPs and blocks. The full state has thousands of GPs, which could never be listed.
2. **The subject step comes back, with one more example.** WP-D27 showed that it fixes dropped words, but "How many people were trained in Barpali?" wrongly gained the sector Technical training.
3. **Better topic descriptions,** tested against the old ones.

## The operator's decisions

1. Only districts, blocks and GPs leave the prompt. Every other list stays, with the sector examples.
2. The spelling search runs **after** Gemma, on the words Gemma says are places. Not on every word of the question: "been" is 80% like Bheden.
3. The old and the new topic descriptions are tested **in parallel**, on the same questions.
4. One call, no reasoning, Gemma 4 31B. The texts below are used word for word, with no tuning.

## Out of scope

The judge, the writer, the live service, the mining, vector search, and hiding the asset types.

## Rules for the package

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, `Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml` and `handoffs/WPD28_REPORT.md`.
2. **Work in the clone** `C:\dev\odisha-d23`, branch `report_tests`, never in the Drive folder. Do not open or change `C:\dev\odisha-d25`.
3. **Bring the clone up to date first.** The Drive repository has two newer commits of records (now at `db3797c`). They include the four reports that lie untracked in the clone (`WPD23`, `WPD24`, `WPD25`, `WPD27`). Check that each is identical to the committed one, move the untracked copies into `local_only\old_reports\`, then fetch from the Drive repository and merge with `--ff-only`.
4. **Data and raw model logs stay in** `local_only\`, never committed. Name new run files `d28_...`; overwrite nothing. Check `git status` and `git diff --cached --stat` before every commit.
5. **Commit on `report_tests`. Never push. Never touch `master`.** Bring commits to the Drive repository by fetching from the clone and merging with `--ff-only`. If that fails, leave the commits in the clone and say so. Do not rebase, force, reset, stash or clean. Do not add, move, change or delete files of other sessions in the Drive folder.
6. **Money.** The operator approved up to **USD 0.20 in total**. Fresh log folder. Each parallel run has its own log name and its own stop limit, and the limits add up to no more than 0.20. Check the OpenRouter balance first and stop if it is under USD 1.50. Pilot 3 old questions on each version first. Same key, host and settings as before; never print, log or commit the key. No personal details in requests.
7. **Nothing about Odisha in code or templates.** All texts below live in settings, or in the template without any name from this deployment. Without the new settings, the prompt is today's to the letter.
8. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
9. No more than four slow processes at a time.
10. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

---

## Part 1: the changes

### 1a. Places

- **Prompt:** districts are no longer listed (`listed: false`). The sentence becomes "The names of GPs, blocks and districts are not listed."
- **Search:** when Gemma calls a word a GP, block or district, or "not said", and there is no exact match, compare it with **place names only**. Try Gemma's corrected name first, then the words as typed. The closest name wins if it reaches the cut-off.
- **Cut-off:** a new setting for places, **0.80**. Other kinds keep 0.85.

  Why 0.80: "Bhedan" is 0.83 like Bheden and is refused today. But "Balangir", a real district that is not in our records, is 0.78 like Malkangiri. It must be refused, not swapped. "Khurda" (0.77 like Khordha) then depends on Gemma correcting the spelling itself, which it did when districts were listed.
- **A kind said in the question** ("block", "GP") still decides between names that are the same. If two different names are equally close, treat it as a clash, as today.
- **Other scripts:** the check that Gemma's words are really in the question must also work for Odia and Hindi script, where an ending is joined to the name (କଟକରେ, "in Cuttack").

### 1b. The subject step

As built in WP-D27, switched on, with one more example at the end of `subject_ask`:

```
In "How many people were trained?" it is "".
```

### 1c. The topic step, new version

Everything in the topic step comes from settings, so that both versions can be run. The new version:

```
3. Which topics would answer this question? Choose the fewest that do, up to {max_topics}, by number:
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

Our records are about {records_about}. They hold only what the topics name. If the question asks for some other fact, the answer is 0, even when it names a place or thing in our records. {counting_note} An open question about a service or facility, such as "How are libraries doing?", is about the works planned for it, so it is not 0.
```

The last sentence replaces the old one about "General".

### The versions

| | Places | Subject step | Topic step |
|---|---|---|---|
| **Today** | districts listed | off | old |
| **V1** | by spelling | on, with the new example | old |
| **V2** | by spelling | on, with the new example | **new** |

## Part 2: the test

### New questions

**Commit the key before any call.** Do not send these to the model before the pilot is done. * marks an answer I accept because the name plainly means the word. If an answer here proves wrong or unfair, score it as written and say so.

**Set P, places**

| # | Question | Right names | Right topic (any one of) |
|---|---|---|---|
| P1 | How is Kandhmal doing? | district Kandhamal | General |
| P2 | How is spending in Sundergadh? | district Sundargarh | Spending |
| P3 | What stands out in Lakshmipur GP? | GP Laxmipur | General |
| P4 | How much was spent in Baragarh district? | district Bargarh | Spending |
| P5 | Is Attabera block behind on anything? | block Attabira | Falling behind |
| P6 | How is Rayagara doing? | district Rayagada | General |
| P7 | Katak mein sadak ka kaam kaisa chal raha hai? (how is road work going in Cuttack) | Roads; district Cuttack | General, Stage of work |
| P8 | How are toilets doing in Dutimundi? | Sanitation; GP Dutimendi | General |
| P9 | How is Bhedan block doing? | block Bheden | General |
| P10 | Khorda re pani kama kemiti chalichi? (how is water work going in Khordha) | Drinking water; district Khordha | General, Stage of work |
| P11 | How is Balangir district doing? | none: not in our records | General |
| P12 | How is Sambalpur doing? | none: not in our records | General |
| P13 | କଟକରେ ପାନୀୟ ଜଳ କାମ କେମିତି ଚାଲିଛି? (how is drinking water work going in Cuttack) | Drinking water; district Cuttack | General, Stage of work |
| P14 | गंजाम में सड़कों पर कितना खर्च हुआ? (how much was spent on roads in Ganjam) | Roads; district Ganjam | Spending |
| P15 | Compare Ganjan and Koraput | districts Ganjam and Koraput | General |
| P16 | How is Boiparigura GP doing? | GP Boipariguda | General |

**Set S, people and training.** The topic is always Training and beneficiaries.

| # | Question | Right names |
|---|---|---|
| S1 | How many people were trained in yoga in Bargarh? | Health, or Technical training and vocational education*; district Bargarh |
| S2 | How many farmers were trained in Ganjam? | Agriculture; district Ganjam |
| S3 | How many people benefit from housing in Bhatigaon? | Rural housing; GP Bhatigaon |
| S4 | How many people attended training in Sundargarh in 2023-2024? | district Sundargarh; year 2023-2024 |
| S5 | Kandhamal mein kitne logon ko training mili? (how many people got training in Kandhamal) | district Kandhamal |
| S6 | How many trainees are there in Boipariguda block? | block Boipariguda |
| S7 | How many beneficiaries are expected in Cuttack? | district Cuttack |
| S8 | Which GP trained the most people? | none |

**Set T, harder topics.** Scored strictly: at least one topic from "needed", and none outside "needed" and "allowed". General counts as wrong unless it is shown.

| # | Question | Names | Needed | Allowed |
|---|---|---|---|---|
| T1 | Which blocks are sitting on money? | none | Shortfall | Spending |
| T2 | Is Ganjam keeping proper records? | district Ganjam | Missing records | |
| T3 | How much of Boipariguda block's plan has been sanctioned? | block Boipariguda | Sanctioned money | Planned cost, Approvals |
| T4 | What is the total budget of the plans in Rayagada? | district Rayagada | Planned cost | |
| T5 | Which GPs have not used their money? | none | Shortfall | Spending |
| T6 | How much of the sanctioned money has Koraput used? | district Koraput | Sanctioned money | Spending |
| T7 | Did the engineers clear the works in Bargarh? | district Bargarh | Approvals | |
| T8 | Which works never got started in Cuttack? | district Cuttack | Stage of work | Falling behind |
| T9 | How many projects are there in Hirlipali? | GP Hirlipali | Number of activities | |
| T10 | Where does Sundargarh's money come from? | district Sundargarh | Grants and schemes | |
| T11 | Is there proof that work is being done in Khordha? | district Khordha | Photo evidence | Stage of work |
| T12 | How many people will gain from the works in Malkangiri? | district Malkangiri | Training and beneficiaries | |
| T13 | Who is the slowest at finishing works? | none; or stage "completed" | Falling behind, or Stage of work | |
| T14 | Which block spends the most? | none | Spending | |
| T15 | Is Kandhamal dragging its feet? | district Kandhamal | Falling behind | Stage of work, Shortfall |
| T16 | Which works have no sanction paper? | none | Missing records | Sanctioned money |
| T17 | How much Finance Commission money does Kalimela GP get? | GP Kalimela; with or without the XV Finance Commission scheme | Grants and schemes | Planned cost, Spending, Sanctioned money |
| T18 | What should worry me about Attabira block? | block Attabira | General, or Falling behind | |
| T19 | Give me a quick picture of Barpali. | block Barpali | General | |
| T20 | How much is left to be spent in Laxmipur GP? | GP Laxmipur | Shortfall | Spending |
| T21 | Which sector gets the biggest share of the plan? | none | Planned cost | |
| T22 | Are the works in Govindapur done? | GP Govindapur; with or without the stage "completed" | Stage of work | Falling behind |
| T23 | Is the paperwork in order in Itipur? | GP Itipur | Missing records, or Approvals | Sanctioned money |
| T24 | Which GPs upload the most pictures? | none | Photo evidence | |

**Set N, must decline**

| # | Question |
|---|---|
| N1 | How do I join a training in Cuttack? |
| N2 | How many people live in Kalimela? |
| N3 | Is the ration shop in Hirlipali open today? |
| N4 | Which officer cleared the works in Bargarh? |
| N5 | କଟକରେ କେତୋଟି ବିଦ୍ୟାଳୟ ଅଛି? (how many schools are there in Cuttack) |
| N6 | How much money does my GP owe the contractor? |

### The runs

Run the three rows **at the same time**, each as its own process with its own log.

| | 54 new questions | 182 old questions | Calls | Stop limit |
|---|---|---|---|---|
| Today | once | not needed: WP-D25 and WP-D27 have it | 54 | 0.02 |
| V1 | 3 times | once | 344 | 0.09 |
| V2 | 3 times | once | 344 | 0.09 |

The 182 are WP-D27's 36, WP-D25's 33 and the 113 older ones. If an old question turns out worse than before, run it twice more if the money allows.

### What counts as a pass (worst run)

"Before" for the old questions means today's prompt.

| Measure | Target, for V1 and V2 alike |
|---|---|
| Names right, set P | 14 of 16 |
| A place we do not hold, read as one we do, old and new | 0 |
| Names right, set S | 7 of 8 |
| "How many people were trained" in Barpali and in Kandhamal | both right |
| Names right, set T | 22 of 24 |
| Declined, set N | 5 of 6 |
| Answerable question declined, old and new | 0, not counting "ration in Hirlipali" (report it) |
| Everyday words: WP-D27's set S, and WP-D25's two sets | 14 of 16; 10 of 12 and 10 of 13 |
| The 113 older questions: names, topics, declines | no worse than before |

**Topics:** report the strict score on set T for all three. No target for V1.

**Which one stays on:**

1. If neither V1 nor V2 meets the targets, switch the changes off and say which targets failed.
2. If only one does, leave that one on.
3. If both do, leave **V2** on if its worst run on set T beats V1's worst run by at least 2 questions and its topics on the old questions are no worse. Otherwise leave V1 on.

Do not adjust any text.

Also report, with no target:

- the place cut-off at **0.75 and 0.85**, worked out from the same replies at no cost: names gained and names wrongly matched, over all questions
- how often General was added to another topic, for each version
- made-up, wrong and unplaced subjects
- must-haves on the list (58 of 64 before)
- seconds per question and length of the prompt, for each version

### Existing checks

52 of 54 gates with the same two known reds, 341 existing tests, 140 picker tests plus yours. Add tests on the made-up table for: a place under and over the cut-off, a looser cut-off never reaching a name that is not a place, a word in another script with an ending, both topic versions, and today's prompt unchanged when the new settings are left out.

## Part 3: the report

Write `handoffs/WPD28_REPORT.md`, copy it to the Drive folder and leave it uncommitted. **For the operator, who does not write code:** plain English, results first, at most two pages before any appendix.

1. In short: which version is on, and what still goes wrong.
2. The pass table for today, V1 and V2.
3. Topics: the 24 questions with what each version chose, and which is right.
4. Every other miss: the question, what Gemma answered, and what the officer would get.
5. The place cut-off at 0.75, 0.80 and 0.85.
6. Your choices, the cost and the time.

Appendix: the final prompt in full, for "How are pensions being handled in Sundargarh?".

---

## Addition, 24 December 2026: two more models, and costs

The operator asked for the same test on **GLM 5.3** and **Muse Spark Open**, with costs recorded beside performance.

**What to run.** The V2 prompt, word for word, on both models, at the same time as the Gemma runs. The two models are compared with Gemma on V2, whichever version stays on.

1. Pilot of 3 old questions for each model.
2. One pass over all 236 questions (54 new, then 182 old).
3. Two more passes over the 54 new ones, if the limit allows.

**Settings**

| | GLM 5.3 | Muse Spark Open |
|---|---|---|
| Id on OpenRouter | `z-ai/glm-5.3` | `meta/muse-spark-open` |
| Reasoning | `{"effort": "low"}` (cannot be switched off) | `{"effort": "low"}` (cannot be switched off) |
| Host | one host, pinned, no fallbacks, at 8 bits, that supports a fixed reply shape. My choice: `sail-research/us` (fp8). If it fails the pilot: `z-ai/fp8` | one host, pinned, no fallbacks. My choice: `together`. If it fails the pilot: `fireworks` |
| Room for the reply | 4,000 tokens, because thinking counts | 4,000 tokens |
| Stop limit | USD 1.25 | USD 1.25 |

- These limits are on top of the USD 0.20 for Gemma: at most **USD 2.70** for the whole package. Stop everything if the OpenRouter balance falls under USD 8, because the live search shares the account.
- After each pilot, work out what the full run will cost from the tokens really used. If it will not fit the limit, do step 2 only and say so.
- An empty reply, or one cut off by thinking, counts as a failed reply. Report how many there were.
- The model settings must not change the deployment's defaults: Gemma stays the model in `picker.yaml`.
- Each run has its own process and log. All five may run at once, since they mostly wait for the network. A process may ask up to four questions at a time.

**What to report,** one table with Gemma today, Gemma V1, Gemma V2, GLM V2 and Muse V2:

- every measure of the pass table, and the strict topic score on set T
- cost for each question (average) and for 1,000 questions, from the cost the provider really charged
- tokens in, tokens out, and how many of those were thinking
- seconds for each question: the middle one, 19 in 20 under, and the slowest
- replies that failed or needed a second try

Then, for the operator: every question that GLM or Muse got right and Gemma V2 got wrong, and the other way round. Say in one line whether either is worth its extra cost for this step. Do not switch the model.
