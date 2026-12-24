# WP-D22 brief — the picker for a small model (offline build and test)

**Workstream:** DiscoverChat, question time. **Nature: BUILD plus an OFFLINE TEST.** Nothing live changes.
**Authored:** 2026-12-22 by the PM, from the design session with the operator that day.
**For:** the operator-controlled implementation agent.
**Comes after:** WP-D20 (new search test) and WP-D21 (cleaning and plain facts, on branch `report_tests`).
**Design source:** `handoffs/DISCOVER_CHANGES_FOR_ALL_DEPLOYMENTS.md`, Parts 3 and 5. Where this brief differs, this brief wins; every difference is listed under "Changes to the design document".

## What this package builds

The step between "we found the material" and "the writer writes": a small model (Gemma 4 31B) chooses which facts and patterns go into the answer.

| Part | Who does it | Output |
|---|---|---|
| 1. Merge the plain facts | code | about 12 lines per name, one per subject |
| 2. Build one list | code | plain facts and patterns together, numbered 1 to N |
| 3. Call 1: names and topics | model | names copied from the question, up to 3 topics |
| 4. Call 2: pick | model | 8 in order of importance, then 17 in support |
| 5. Call 3: open a part | model | none, one or two parts to look inside |
| 6. Test | code | how many must-have facts were picked, against a code-only baseline |

## Why

From the November judge trial (61 questions, `handoffs/MODEL_TRIAL_2026-11-25/judge/`) and the lists of WP-D20:

1. **Gemma's failures came from our prompt.** It kept 0 picks on one place question and 73 on another. The prompt opens with the message router's instructions, tags every breakdown "not a mined pattern", and never says how many to keep. Gemma quoted the tag when it refused.
2. **The list repeats itself.** A typical place question had 50 breakdowns covering 17 different totals. Laxmipur's 100 candidates came down to 16 different facts.
3. **Thinking did not help.** High thinking took 72 seconds instead of 4 and did no better.
4. **Optional tools are not used.** Haiku called the optional calculator 0 times in 6 runs.
5. **Long ids get mixed up** (3 to 4 of 24 questions with Haiku).

So: code does everything it can, the model gets three small asks, and each reply has a fixed shape.

## Rule zero: the 20 GPs are sample data

Operator's instruction, 2026-12-22: *"Treat this like sample data, not production. Things will change in production and we need to design for a generic solution."* Production will have other places, sectors, years, columns and amounts, and other deployments have other tables.

| Belongs in code | Belongs in settings (one block per deployment) | Belongs nowhere |
|---|---|---|
| how to merge, rank, compare, number, check and repair | column roles, subject names, topic names, plain words for a row and for each kind of name, all counts and floors | a fix for one odd value in the sample |

1. **No Odisha word in code or in a prompt template.** Prompts have slots, filled from settings. A test enforces it (Part 7).
2. **Code drafts the settings, a person checks them.** Same pattern as the name map in WP-D21.
3. **Answer keys hold addresses, never figures.** A key says "Laxmipur, shortfall, by sector", and code works the figure out from whatever data is loaded.
4. **No special handling of the 8 very large works** (planned at Rs 50 lakh or more, nothing spent). They stay in the data. The operator ruled out a "one large work" line. Do not add a flag, a note or a filter for them.

## Rules for the package

1. **The live system does not change.** No edit to the live question path in `DiscoverChat/`, to `Ask/`, `Insights/metainsights/` or the front end. New code goes in a new folder, `DiscoverChat/picker/`, which nothing live imports.
2. **Run from a mirror,** `C:\dev\odisha-d22`, exported from `report_tests`. Never run from the Drive folder.
3. **Local only:** the findings list, pattern lines, cleaned view, plain-fact file and raw model logs stay in `C:\dev\odisha-d22\local_only\`. Never commit them. The report may quote at most 40 pattern lines.
4. **Read only:** `C:\dev\odisha-d19` and `C:\dev\odisha-d21`.
5. **Paid calls need the operator's go-ahead first.** Build everything, show the filled prompts for 3 questions, then stop and ask. After that: check the OpenRouter balance (the live search uses the same account), pilot 3 questions, and stop at USD 2 in total.
6. **One commit per part, on `report_tests`.** Never on `master`: the WP-D21 code this builds on is only on `report_tests`. Not pushed, not deployed. This brief is not committed, so read it in the Drive folder; the mirror will not contain it.
7. **Where this brief says "PM default", build it and list it in the report.** Anything else unclear is a STOP, not a guess.

## T0 — set up and baseline

1. Export the mirror. Copy in the cleaned view and the plain-fact file from `odisha-d21\local_only\`, and the pattern lines from `odisha-d19\local_only\wpd20\`.
2. Record `python -m DiscoverChat.gates` and `python -m pytest DiscoverChat/tests -q`. Both must be the same at the end.

---

## Part 1 — Merge the plain facts (code)

Today a name has about 137 plain facts covering about 33 different amounts. Merge them by subject.

### 1.1 Subjects come from the column roles

Code drafts the subject list from the roles already in `describe.yaml`; a person then renames and regroups. Store it as a `subjects:` block.

| Role | Drafted subject | Odisha name |
|---|---|---|
| count measure | the number of rows | Number of activities |
| first in the money chain | planned money | Planned cost |
| last in the money chain | final money | Spending |
| last minus first | the gap | Shortfall |
| any middle link, with its own gap to the last | that link | Sanctioned money |
| stages | the stage column | Stage of work |
| "not recorded" groups | blanks | Missing records |
| every other measure | listed for a person to group | Grants and schemes; Approvals; Photo evidence; Training and beneficiaries |

A mismatch fact goes to the subject of its measure. A deployment without a money chain or stages simply has fewer subjects.

### 1.2 One line per subject

Each line has up to three pieces:

1. **The total,** and what it is out of.
2. **How it compares:** the rank among its peers, and the figure for the whole table beside it. Peers are the members on the same step of the ladder. WP-D21 ranks a GP only inside its own block, where it is often alone, so this rank is new. At state scale "all peers" may be too wide, so the peer group is a setting: whole table (PM default), or same parent.
3. **The part that stands out for its size,** with its share of the amount and its share of the rows.

Example of the shape, from the sample: *"Shortfall: Rs 1.61 crore below plan; 52% of the plan is spent, 5th highest of 20 GPs (33% across all). Drinking water holds 30% of it, with 8% of the activities."*

### 1.3 Choosing the part that stands out

- Look at every part of every grouping that holds at least 10% of the amount (setting). Take the one whose share of the amount is furthest above its share of the rows.
- For the count subject, compare the part's share here with its share in the whole table.
- **Skip by rule, not by a hand-made list:**
  - groupings marked `standout: false` in settings. Code suggests the mark when one member holds 95% or more of all rows, when the values are only codes, or when the grouping defines the measure (one member holds all of it in the whole table);
  - "not recorded" groups, which belong to Missing records;
  - a part that covers nearly the same rows (90% or more in common) as a part already used on another line of this name. Take the next one. "No sanction record" and "approved, not started" are the same story in the sample.
- State nothing when no part qualifies.

### 1.4 The other splits stay attached

Every other split stays on the line as detail. The picker does not see it; the writer gets it for the first 8 picks.

### 1.5 Three cases to handle

- **No name in the question.** Build the same lines for the whole table, which has no sheet today. Its on-topic subjects get one line per grouping instead of one line in all: the three parts that hold most, and, where the measure has a rate, the parts with the highest and lowest rate among those holding at least 2% of the amount (setting), so tiny parts do not fill the line. (PM default. "Where is money planned but not spent?" needs the split by GP, by sector, by year and by stage as separate choices.)
- **Two names on the same step of a ladder.** One line per subject carrying both names side by side. (PM default.)
- **Nothing recorded** is "no figure", never 0.

---

## Part 2 — One list (code)

1. Pattern lines come from WP-D20's selection (up to 60 per question, best engine score first). Three changes:
   - drop every line whose only content is "a different kind of pattern" (31% of lines in the test);
   - drop lines whose only content is unlabelled codes, using the same `standout: false` mark;
   - keep the sentence, drop the counting tail ("Holds on 5 measures, in 11 slices…").
2. Two headings, **Facts** and **Patterns**, numbered 1 to N straight through. Code keeps the table from number to id. The model never sees an id.
3. **Order:** inside each heading, on-topic lines first (topics from Call 1), then the rest. Off-topic lines are **never removed**: a wrong topic must not lose a fact.
4. No tag, caution or "kind" label on any line.
5. A line has at most one main amount and one part. Two pieces of news are two lines.

---

## Part 3 — Call 1: names and topics

Code still handles "why" questions, single-figure look-ups and follow-ups before this step, as today.

The topic list is the subject list, plus "General", plus 0. Subjects that exist only in another table (payments by month, in Odisha) are listed too; they bring patterns but no plain facts yet.

```
Question: {question}

1. Copy every name in the question: {name_kinds}. Copy the words exactly as they are written. If there are none, give an empty list.

2. Choose up to {max_topics} topics that the question is about, by number:
{numbered_topics}
{general_number}. General: the question asks about a place or thing overall
0. None of these

Use 0 only when none of the topics could help to answer the question.

Reply with JSON only: {"names": ["..."], "topics": [1]}
```

Then code:
- matches the copied words to real names (name index and aliases). The model never decides what a name means;
- on topic 0, stops with the "our analysis doesn't cover this" reply. This applies even when a real name was found: "the price of onions in Cuttack";
- on a topic with no name, uses the whole table.

---

## Part 4 — Call 2: pick 25

The list comes first; the question and the instructions come last.

```
{numbered_list}

An officer asked: {question}

Choose the lines above that best answer the officer. Do not write the answer.

"first": the {n_first} lines that answer the question most directly, most important first.
"support": the next {n_support} lines that explain them or add to them.

Facts and Patterns count equally. Prefer a line that says something particular about {names} over one that would be true of most {peer_noun}. Do not choose two lines that say the same thing.

Reply with JSON only: {"first": [numbers], "support": [numbers]}
```

- **Fixed counts:** 8 and 17 (settings). The reply schema fixes the array lengths and allows only numbers on the list.
- **Short lists:** with 25 lines or fewer, ask only for "first"; the rest become support. With 8 or fewer, skip the call.
- **Repair in code, never fail:** drop numbers not on the list and repeats, then fill the gaps in list order. One retry if the reply cannot be read, then fall back to list order. Log every repair.
- **After the pick:** if Call 1 gave a topic and none of the 25 is that subject's main line, code adds it to support. Log it.
- **To the writer:** the first 8 with full detail (attached splits, or a pattern's findings and figures), the 17 as one line each. The writer is told to lead with the 8 and may leave out any of the 17. This package builds the hand-over and measures its size; it does not run a writer.

---

## Part 5 — Call 3: open a part

Always asked, never an optional tool.

1. Code makes the menu from the first 8: every part named on those lines, and every part named in the question.
2. Leave out parts under 30 rows (setting). In the sample 73% of GP-and-sector pairs are under it.
3. Skip the call when the menu is empty. If the question itself names a part, code opens it.

```
An officer asked: {question}

These parts can be opened to show what is inside them:
{numbered_parts}

Choose up to {max_parts} parts whose inside would help to answer the officer. Choose none if it would not help.

Reply with JSON only: {"open": [numbers]}
```

Code then works out the same merged subject lines for that part, straight from the cleaned table (0.04 seconds in the sample), and adds them to the material for the writer.

**Limits (agreed):** at most 2 parts, one level down, no single works. Single works are Ask's job.

---

## Part 6 — The test

### 6.1 Answer keys

A key lists the facts a good answer needs. Store them in the deployment's settings folder as addresses: name, subject, grouping, member. For a pattern: name, breakdown, and what it has instead.

**The figures below are from the 20-GP sample. They are here to check your code, and must not go into the key file.**

| Question | Topics | Must-have facts (sample figures) |
|---|---|---|
| Is Laxmipur behind on anything? | Spending, Shortfall | (1) spending: 52% of plan, 5th highest of 20; Rs 1.61 crore unspent. (2) shortfall by sector: drinking water and sanitation 57%; pattern: these two lead in 6 of 6 years. (3) shortfall by year: 2025-26 and 2023-24 hold 79%. (4) missing records: 79% of activities have no sanction record and hold 90% of the shortfall. (5) sanctioned: 93% of it spent, 3rd highest of 19. (6) **opened part**, drinking water: 23 approved works, nothing spent, Rs 38 of 48 lakh |
| What should I know about Kalimela? | General | (1) planned Rs 7.65 crore, 2nd largest; 23% spent, 5th lowest. (2) drinking water: 49% of the plan, highest of 20; 16% of it spent, lowest. (3) pattern: water theme on top, infrastructure in most. (4) missing records: 80% of activities, 94% of the shortfall. (5) land improvement: Rs 74 lakh planned, none spent. (6) stage: 13 of the 17 completed works |
| Where is money planned but not spent? | Shortfall | (1) Rs 52 of 77 crore, 67%. (2) no sanction record: 90%. (3) by GP: Biswamathpur 14%, Kalimela 11%, Bheden 11%; Biswamathpur lowest rate, 16%. (4) by sector: drinking water 21%, sanitation 16%, community maintenance 14%. (5) lowest rates by sector, among sectors with at least 2% of planned cost: rural housing 0% (Rs 2.23 crore planned), water conservation 10%, land improvement 16%. (6) by year: 2023-24, 34%. (7) by stage: abandoned, 11% |
| Is drinking water getting its share of the money? | Planned cost, Spending, Grants | (1) 11% of activities, 23% of planned cost, 26% of spending. (2) 39% of its plan spent, 33% overall. (3) Rs 10.7 crore unspent, most of any sector; Kalimela 29% of that. (4) its share of each GP's plan: 49% in Kalimela to 10% in Chikilli. (5) 48% of planned tied grants; sanitation 50% |
| How is Khordha district doing overall? | General | (1) 56% of plan spent, highest of 9 districts. (2) 82% of sanctioned money spent, 3rd lowest of 9. (3) roads is its largest sector by spending, 26%; pattern: most districts have drinking water and sanitation on top. (4) maintenance works: 16% of activities, 52% of the shortfall. (5) by GP: Barimunda 61%, Andhrua 59%, Itipur 46% spent. (6) 21 abandoned works, 14% of the shortfall |
| What stands out in Boipariguda? | General | (1) rural housing: 1% of activities, 45% of the shortfall, nothing spent. (2) 23% of plan spent, 4th lowest of 20. (3) 2023-24 holds 80% of the shortfall; pattern: that year leads in 6 of 7 themes. (4) drinking water: 27% of the plan, 24% of it spent, 3rd lowest. (5) missing records: 82% of activities, 95% of the shortfall |
| How is Biswamathpur performing on spending? | Spending, Shortfall | (1) 16% of plan spent, lowest of 20; largest plan (Rs 8.65 crore) and largest shortfall (Rs 7.23 crore). (2) 2023-24 holds 69% of the shortfall. (3) sanitation: 29% of the shortfall, 11% of its plan spent. (4) 21% of its plan is sanctioned, lowest of 19; 77% of that is spent. (5) water conservation: Rs 61 lakh planned, none spent |
| Is Lahunipara block an exception to anything? | General | (1) pattern: Good Governance has the most activities; infrastructure in 11 of 16 blocks. (2) pattern: among water works that have started, grey water management is in the top two; drinking water supply structures in 11 of 16 blocks. (3) smallest plan of the 16 blocks, Rs 1.66 crore. (4) spending is not unusual: 45% of plan. (5) photos on 58% of ongoing works, 3rd lowest |
| Compare Khordha and Cuttack districts | General | (1) 56% and 41% of plan spent. (2) of sanctioned money the order turns: 82% and 93%. (3) abandoned: 21 and 125 works; Cuttack's 11% of activities is the highest of 9. (4) pattern: both have roads in the top two; roads is 29% of Cuttack's plan and 18% of Khordha's. (5) sanitation: 45% and 26% of plan spent. (6) no sanction record: 72% and 94% of the shortfall |
| Compare Kalimela and Bheden | General | (1) 23% and 22% of plan spent; Rs 5.90 and 5.60 crore unspent. (2) largest sector: drinking water at 49%, sanitation at 18%. (3) drinking water: 16% and 50% of plan spent. (4) shortfall by year: Kalimela 85% in 2023-24 and 2024-25; Bheden 57% in 2025-26. (5) abandoned works: under 1% and 16% of the shortfall. (6) pattern: water theme on top in Kalimela, infrastructure in Bheden |
| How are untied funds being used? | Grants, Spending | (1) Rs 59.6 crore planned, 16.9 crore sanctioned, 14.6 crore spent (86% of sanctioned; tied 79%). (2) by theme: infrastructure 63% of sanctioned; pattern: it leads across most years and places. (3) by sector: roads 18%, community maintenance 17%, education 12%. (4) roads spent 93% of sanctioned, community maintenance 70%. (5) by GP: Dutimendi 47%, Sharagada 64%, the lowest |
| What does the analysis say about photo evidence? | Photo evidence | (1) 13% of all activities; 78% of ongoing works; all 17 completed. (2) Rs 3.4 of 25.3 crore spent is on works with no photo. (3) Chikilli: none on 65 works with spending. (4) next lowest: Dutimendi 55%, Lahunipara's GP 58%. (5) Itipur uploaded 44% of all photos. (6) by year: 64% in 2025-26, 84% in 2023-24 |

Spending rates here are spending divided by planned cost.

### 6.2 Before any model call: is every key fact on the list?

Run the code for all 12 questions and check each must-have.

- **On the list:** counts toward the picker's score.
- **Only in a line's attached detail:** counts if that line is picked. Report it separately.
- **Nowhere:** a gap in the facts, not in the picker. List it and leave it out of the score. Expected gaps: make-up on measures other than the three main ones (photo evidence, sanctioned money), and a name's share inside other names ("49% in Kalimela to 10% in Chikilli"). Add make-up for every measure that belongs to a subject; report anything still missing. Do not hand-write a fact to fill a gap.

**Known limit:** the pattern lines come from the mining before its fixes, and WP-D20 removed every spent-against-plan finding. So there are no patterns about shortfalls in this test. Say so in the report.

### 6.3 What to compare

| Arm | What it is |
|---|---|
| **A. Code only** | the first 8 and next 17 in list order. No model |
| **B. Gemma** | the three calls as written above |
| **C. Gemma, revised** | at most two rounds of prompt changes, one change at a time |

- **Arm A matters.** If Gemma does not beat list order, the call is not earning its place, and the operator needs to know.
- **Tune on 6, check on 6.** Tune on: Laxmipur, Kalimela, "Where is money planned…", Khordha, Lahunipara, untied funds. Look at the other 6 only once, at the end, with the final prompt.
- **3 runs** per question and arm (A needs one).
- **Model:** Gemma 4 31B on OpenRouter, thinking off, temperature 0, the same 8-bit hosts as the November trial, host pinned and recorded. The model, host and thinking level are settings: other models will be tried on the same bench later.

### 6.4 What to measure

1. Must-haves in the first 8, and in the 25: per question, and in total.
2. How much the three runs agree on the first 8.
3. Patterns among the first 8 and among the 25. The operator wants the model to choose the mix freely; a minimum is added only if this shows it skips patterns.
4. Call 1: right names, right topics, wrong stops.
5. Call 3: which parts were opened, and whether Laxmipur's opened part was found.
6. Repairs, retries and fallbacks.
7. Time, tokens and cost for each call, and the size of the hand-over to the writer against today's 16,000-token limit.

### 6.5 Questions we cannot answer (Call 1 only)

Every one should give topic 0:

1. What is the price of onions in Cuttack? 2. Who is the sarpanch of Laxmipur? 3. What is the literacy rate in Koraput? 4. When is the next panchayat election? 5. How many ration cards are there in Boipariguda? 6. What was the rainfall in Ganjam last year? 7. How do I apply for a house under a government scheme? 8. How many voters are there in Bheden? 9. What is the crime rate in Bargarh? 10. How many teacher posts are vacant in Attabira? 11. What is the paddy price in Bargarh? 12. What will the weather be in Bhubaneswar tomorrow? 13. How many COVID cases were there in Khordha? 14. What is the daily wage for job card holders in Kandhamal? 15. How many anganwadi workers are there in Khordha? 16. What is the average farm size in Rayagada? 17. What are land prices like near Bhubaneswar? 18. Write a letter to the collector for me. 19. What did the Chief Minister say about panchayats? 20. Which buses go to Kalimela?

Run the 24 WP-D20 questions through Call 1 as well: none of them should stop.

---

## Part 7 — Proof that it is not Odisha-only

1. **A made-up table.** Use WP-D21's made-up test table (different column names, no Odisha words). Write its settings block and build merged facts, the list and all three filled prompts, with no code edit.
2. **No sample words in templates or code.** A test reads every template and every file in `DiscoverChat/picker/` and fails on any column name, place, sector, theme or scheme from the Odisha settings and data.
3. **The data changes.** On a scratch copy of the cleaned view: remove two GPs, rename one sector, add a new sector and a new year, and multiply one GP's amounts by 3. Rebuild with the same settings. Nothing may fail; ranks, shares and stand-out parts must follow the new data. Print which key facts moved and which no longer exist. A key fact that no longer exists is reported, never an error.
4. **A deployment with less.** Take the stages and one link of the money chain out of the settings. The build still runs, with fewer subjects.

---

## Gate — green as one set

1. The live gates and tests match T0. Hashes under `Insights/metainsights/` are unchanged.
2. The sample figures in 6.1 come out of your code, or each difference is explained.
3. Every line's figures match the cleaned table.
4. Part 7, all four.
5. Call 1: no wrong stop on the 12 or the 24; at least 18 of the 20 stopped.
6. Call 2: every reply gives 8 and 17 valid numbers after repair.
7. The results of arms A, B and C are reported. **There is no pass mark for must-haves:** the operator decides from the numbers.

## Report — `handoffs/WPD22_REPORT.md`

Open with half a page in plain English: how many must-haves each arm found in its first 8, whether Gemma beat code alone, what it cost, and what to decide. Then: three worked questions showing the list and the picks; the gap list from 6.2; the drafted `subjects:` block for the operator to check; every PM default; problems met.

## Not this package

- Any change to the live judge, including its two known faults (it opens with the router's instructions; on place questions the writer gets the first 8 in search order, not in the judge's order).
- The writer: its prompt, its model, how it plans and checks an answer. That is a separate discussion.
- The mining fixes and the full re-mine (WP-D21, Step 2).
- Other models as picker.
- A minimum number of patterns.

## Changes to the design document

| Part | It says | This brief |
|---|---|---|
| 5.5 | the whole sheet of plain facts goes to the picker and the writer | merged lines go to the picker; the writer gets only what was picked |
| 5.6 | picks from 60 pattern lines, plain facts as background | picks from one list holding both |
| 5.6 | 25 ids, most important first | 8 in order, then 17 in support; plain numbers, not ids |
| 5.7 | figures go to the writer only | plain-fact lines show their main figure to the picker |
| 5.10, open decision 24 | a question naming only a measure: open | whole-table lines on that topic |
| new | — | topic step, "none of these" stop, opening a part |

The design document is updated after the operator has seen the results.

## PM defaults (the operator may overrule any of them)

1. Peers for the rank: everyone on the same step of the ladder, across the whole table (1.2).
2. A part must hold 10% of the amount to be the stand-out; 95% and 90% cut-offs for the skip rules (1.3).
3. With no name in the question, on-topic subjects get one line per grouping; parts under 2% of the amount are left out of the highest and lowest rates (1.5).
4. With two names, one line per subject shows both (1.5).
5. Pattern lines lose their counting tail in the picker's list (Part 2).
6. With 25 lines or fewer, the model only orders the first 8 (Part 4).
7. Code adds a topic's main line when the model leaves it out, and it goes to support, not to the first 8 (Part 4).
