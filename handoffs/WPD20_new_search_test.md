# WP-D20 brief: does the new search keep more nuance? A writer test

**Workstream:** Discover. **Nature: TEST ONLY.** No change to any file the live service reads. No store rebuild. Nothing committed or pushed.
**Authored:** 2026-12-09, from a design session with the operator.
**For:** the operator-controlled coding agent.
**Comes after:** WP-D19 (the full mining run, whose list this uses).
**Design it tests:** `handoffs/DISCOVER_CHANGES_FOR_ALL_DEPLOYMENTS.md`, Parts A3, A5, B2 and C2. Read B2 and C2 before starting.

## Revision 2 (2026-12-09, after T1 to T3 had run)

**What changed:** the new arm no longer gets cards. It gets **fact lines**: for each name, its cleaned findings grouped by what they say about that name, one line each (new T3b). Cards (T2) stay built, as the stored detail, but are not sent.
**Why:** a card is organised around a story across all places, so a place-question had to dig the place out of hundreds of cards (32.6 million tokens whole; still 279,000 after a 40-card cap and trimming), and the cap cut in an order that put the broadest odd-one-out findings, the headlines, last. Fact lines fit whole, with no cap: 3,000 to 13,500 tokens per question, 168,000 for all 24 (PM's measurement on `local_only/wpd20/clean.pkl`).
**Already done, keep:** T1, T2, T3 and their outputs in `local_only/wpd20/`.
**Do next:** T3b, then the T4 counts for fact lines, then **STOP and report**. The two-round flow for arm B (T5) is being agreed with the operator and will be added to this brief before any model call.

## Revision 3 (2026-12-09): the flow for arm B, agreed with the operator

**After** the T3b/T4 stop has been reported, run T5 and T6 as now written. Changes from revision 2: arm B is two model calls (round 1 picks 20 fact lines; round 2 writes from them with rupee figures pulled by code); every model call uses Sonnet 5.5 (rule 3); T6 adds the list of broad lines round 1 did not pick.

## Revision 5 (2026-12-09): the writer moves to Claude Haiku 5.5, with a prompt tuned for it

**Why:** in revision 3, 44 of 48 Sonnet 5.5 answers failed the service's number check, all on one rule (`2_numerals_cited`): figures with no record tag in their sentence, mostly in bullet lists and short follow-on sentences, and some figures tagged to a record that does not hold them. The live writer prompt was tuned on gpt-6.2-sol. The operator chose Haiku 5.5 as the writer ("do it for haiku").

**Models:** the **writer** on both arms is `claude-haiku-5-5` (USD 0.10 / 0.50 per million input / output tokens, prompts under 100,000 tokens; thinking on by default, effort default "medium"; supports tool use, so the calculator in revision 4 step 8 works). The **round-1 picker also runs on Haiku 5.5** (operator: "let's use haiku in both places"), effort "medium", same prompt as revision 4 step 5. Every model call in the rerun is Haiku; rule 3's Sonnet setting applies only to the earlier runs. Report round 1's picks by kind and the broadest "does X instead" lines it left out (T6 item 5) next to revision 3's Sonnet figures, so the operator can see whether the cheaper picker holds up.

**Do this first (T7), before the revision-4 rerun:**

1. **Copy, never edit, the live writer prompt** (`context_brief.CONSOLIDATING_WRITER_PROMPT`) into `wpd20/writer_prompts/haiku_v1.txt`. `run_writer_trial.py --prompt-file` reads it; the live prompt stays as it is.
2. **Tuning set and hold-out:** run arm A's held picks with `--sheets` (the same records as revision 3). Tune on 10 of the 24 questions (L01, L06, T02, T14, GEO-06, GEO-18, GEO-29, TWO-01, OPN-03, T13). Keep the other 14 untouched until the end, to check the tuned prompt was not fitted to the 10.
3. **Round 0:** the live prompt as it is, on Haiku, effort "medium". Record kept/lost and every failure reason.
4. **Each round, change only what the failures point to.** Start from these, taken from the revision-3 failures:
   - every sentence **and every bullet** that has a figure ends with the tag of the record that figure comes from; a bullet counts as a sentence;
   - a sentence that uses figures from two records cites both;
   - no figures in headings;
   - years, ranks ("4th lowest") and counts are written exactly as the record writes them, never worked out;
   - one short worked example of a tagged bullet list.
   Keep the prompt's plain-English rules (every figure written out, short sentences) as they are.
5. **Stop** when the 10 tuning questions keep at least 9 answers, or after 4 rounds, or when two rounds in a row do not improve. Try effort "high" once if "medium" stalls; report both.
6. **Check on the hold-out 14** with the final prompt. Report kept/lost for tuning and hold-out separately, words per sentence and figures per answer against revision 3, and the final prompt in full, with a diff against the live one.
7. **Budget for T7:** USD 1. At Haiku's price that is many rounds; if it is reached, stop and report.

**Then the revision-4 rerun, with the tuned prompt and Haiku as picker and writer.** Because the writer changes, **arm A is rerun too** (its revision-3 answers were written by Sonnet). The USD 4 budget covers both arms with a wide margin: at Haiku's price the whole rerun should cost well under USD 1. Pilot 3 questions first as before and report the real cost.

## Revision 4 (2026-12-09, after the revision-3 report): how the lines are chosen

**Why:** in revision 3 round 1 picked 20 of up to 387 raw lines and passed over 128 of the 212 broadest "does X instead" lines; many lines were copies (the same fact at GP, block and district twins) or weak. The operator chose a new path, modelled on InsightPilot's insight ranking (`handoffs/InsightPilot.pdf`, section 5.3, steps 1 and 3; its embedding step is left out, see below).

**Rerun arm B; and, since revision 5 moves the writer to Haiku, arm A too.** Budget for this rerun: **USD 4** (the operator may change it); pilot 3 questions first as before.

**The new arm B, step by step (replaces T4's "what the new arm gets" and T5's arm B steps 1 and 4; T5 steps 2, 3 and 5 stay):**

1. **Clean the question's lines** (code). From the T3b lines of the named names (with their same-row twins):
   - **merge copies**: lines that say the same fact (same kind, split, top or bottom, leaders, what the name does instead or its category) become one, whichever twin or compared group they came from; keep every source line id;
   - **drop "differs" lines whose only content is "no clear leader"**;
   - **drop lines where the named name has fewer than 30 activities** in the line's broadest slice.
   PM's count: 4,363 lines → 2,158 for the 24 questions (Kalimela 250 → 118).
2. **Score each line with the engine's own score** (code): for each of the line's findings, `conciseness × impact` as in `phase2_engine.score_candidate`, with conciseness **recomputed on the cleaned finding** (`compute_conciseness`; T1 removed fake odd ones out, which inflate its entropy) and impact as stored in the full list. The line's score is the highest of its findings'. No new score is invented.
3. **Choose 60** (code):
   - **Two-name questions:** cross lines (T4) first, in score order.
   - **GEO-06:** lines in the money family first.
   - Then the rest **greedily, as `phase5_ranking.rank_metainsights` does**: at each step take the line with the highest score minus its overlap with the lines already taken (`compute_pairwise_overlap`, the paper's equation 20, applied to each line's highest-scoring finding). This keeps one topic from filling the list.
   - Stop at 60, or when the lines run out (13 of the 24 questions have 60 or fewer after step 1).
   - **No embedding step.** The PM tested embedding relevance on these lines (`local_only/wpd20/emb_test/`): it ranked lines on LSDG-theme wording whatever the question asked, and put Kalimela's top line 95th of 118. Do not use it.
4. **The descriptive facts: the whole sheet** (operator: "send the whole sheet, it's not big"). For every named place, every line of its place sheet, not a selection. Sector, scheme and fund questions have no sheet until Part E is built; note it, do not stand one in.
5. **Round 1 (Sonnet 5.5):** the model gets the question, the 60 lines and the whole sheet(s), and **picks 25** lines, most important first; ids only. Same prompt as revision 3 with "20" changed to "25".
6. **Code adds detail and rupee figures** to the 25, as in T5 step 3.
7. **Round 2, the writer (Sonnet 5.5):** the 25 lines with their detail and figures, plus the whole sheet(s), through `writer.consolidate` as before (limit raised to 25 in the test process).
8. **Comparisons (TWO-01 to TWO-03): a calculator tool** (operator: "the model should get descriptive stats and then tool call a calculator and do its own comparison"). Test-only, in `wpd20/`, offered to the writer on these three questions only:
   - operations: difference, ratio, percentage of, percentage change, sum;
   - **each operand must be a figure that appears in a record handed to the writer** (a sheet line, a fact line or its figures block), given with that record's id; code checks this and refuses any other number;
   - code does the arithmetic and returns the result with a new id (for example `calc-3`) and the operands it used; results are rounded the way the service writes money and shares;
   - the service's number check must accept a figure that comes from a calculator result cited in the same sentence; add this in the test process only.
   Report how many calls the writer made, how many were refused and why.

**T6 additions:** for each question, how many lines step 1 left and step 3 cut; whether the 10 broadest "does X instead" lines made the 60 (PM's check on the same data: 201 of 210 with score alone); round 1's picks by kind; for the comparisons, the calculator calls and the comparison sentences they support.

## The one question

For the same questions and the same writer, do reports built from the **new search** (a model picks 20 of all the fact lines about the names asked; code adds their detail and rupee figures) keep more of the specific detail about those names than reports built from **today's search** (the held judge picks)?

The operator's main concern is **not losing nuance**. Nuance is kept by grouping (a line holds every finding that says the same thing about the name, with how widely it holds), not by cutting: fact lines are small enough to send whole. Keep the test simple: the operator said "let's not over complicate".

## Rules

1. **Work only in the mirror** `C:\dev\odisha-d19` (a git working copy of `cc69020`, local only, no remote). Never in the Drive folder.
2. **The full list stays local.** Its findings, and anything built from them (cards, the index, the new arm's inputs and answers), go only in `C:\dev\odisha-d19\local_only\wpd20\`. `.git/info/exclude` already holds `local_only/` and `*_full_*`. What may come back to the Drive repo is listed under "What to hand back".
3. **Every model call in this test uses Claude Sonnet 5.5** (`claude-sonnet-5-5`; operator, 2026-12-09, "let's use sonnet for now"): the round-1 picker and the writer, on **both** arms. The key is `ANTHROPIC_API_KEY` in the Drive folder's `Insights\.env` (added by the operator). Read it from there into the process; never copy the key into the mirror or any other file. The service calls OpenAI only, so add a **test-only** stand-in for its model call inside `DiscoverChat/experiments/wpd20/`, used by this test's runs only; the live service code stays unchanged. Price used for the cost limit: USD 2 per million input tokens, USD 10 per million output tokens.
4. **No change to service code.** New scripts go in `DiscoverChat/experiments/wpd20/` in the mirror. If `run_writer_trial.py` needs a new switch (for example, to read findings from a file instead of `judge_picks.json`), add it there and say so in the report.
5. **Pilot first.** Run 3 questions on each arm, report the tokens and cost, then run the rest. Stop if the whole test heads past **USD 3** (operator's limit). If the pilot shows the full run cannot fit in USD 3, stop and report the estimate instead of trimming questions on your own.

## Inputs (all already in the mirror)

| What | Where |
|---|---|
| The full list of findings (116,662) | `local_only/view1_full_candidates.json` |
| The activities table | `Insights/views_prdw/view1_activity_lifecycle.parquet` |
| Held questions and today's picks | `DiscoverChat/experiments/judge_picks.json` (53 entries) |
| The writer test | `DiscoverChat/experiments/run_writer_trial.py` (calls the live `writer.consolidate`; `--sheets` goes through the service's own `Assembler.answer`) |
| Place sheets | `Insights/metainsights/profile_sheets*` (read through `DiscoverChat/profile_store.py`) |
| Rough prototypes by the PM | `local_only/wpd20_reference/`: `build_index.py` (the name index), `card_demo.py` (one card), `q.py` (helpers). Scratch code with hard-coded temp paths, to read, not to run as is. |

## T1. Clean the findings (code only)

Apply these to the full list, in order, and count what each removes:

1. **Drop every finding on `overspend_vs_plan` or `overspend_vs_sanction`.** The negative-number fault (A2) affects more than "spread evenly" on these measures. Dropping them all is the simple, safe choice for this test. Say how many go.
2. **Drop fake odd ones out (A3).** When a finding compares places (across `gp_name`, `block_name` or `district_name`), remove any exception that is a place with **no rows** in the finding's slice, and recount "holds in n of m" over the places that do have rows. Example: tied grants inside "remoteness = Near" says 14 of 20 with 6 exceptions; only 14 GPs are Near, so it becomes 14 of 14 with none.
3. **Drop empty measures as odd ones out.** When a finding compares measures (`extending_dimension == "measure"`), remove any exception that is a measure with no non-zero value in the slice, and recount.
4. **Merge slices with the same rows (A5).** Findings identical in pattern, split, measure and compared group, whose slices hold exactly the same rows (compare row lists), become one. Keep every slice name as an alias. In this sample, for example, Kalimela GP and Kalimela block hold the same rows.

After step 4, a finding left with no rule worth stating (fewer than half its places or measures follow) is dropped.

## T2. Make the cards (code only): loose grouping, one line per slice

These are the rules the operator agreed (B2). Revisit only if the test shows a problem.

- **One card per story.** A story is: the same split (`breakdown`), the same compared group (`extending_dimension`), the same **family of measures**, and the same **leading value**.
  - Families: **money** (`total_cost`, `work_proposed_cost`, `fund_sanctioned_total`, `total_expenditure`, `gen_amount`, `sc_amount`, `st_amount`, `fund_tied_total`, `fund_untied_total`, `fund_abandoned_total`); **counts and stages** (`n_activities`, `is_started`, `is_ongoing`, `is_completed`, `is_abandoned`, `is_under_approval`); **approvals and evidence** (`is_admin_approved`, `has_technical_approval`, `has_progress_evidence`, `evidence_uploads`); **people** (`beneficiaries_expected`, `trainees_total`); **across measures** (findings whose measure is `(varies)`).
  - Leading value: the first leader for "top" patterns (`OUTSTANDING_1`, `ATTRIBUTION`, `TOP_TWO`); the first for "bottom" patterns (`OUTSTANDING_LAST`, `LAST_TWO`), kept apart from top; "even" for `EVENNESS`.
  - "Top is A" and "top two are A and B" sit on **one card, as separate lines**.
- **Inside a card:**
  1. Headline from the line whose slice has the most rows, naming that slice.
  2. One line listing the slices where the rule holds with no odd one out.
  3. One line per other slice (and per measure, where they differ), with its odd ones out: "does X instead" first, then "a different kind of pattern", then "no clear leader". **Do not fold any line away.** The operator's concern is nuance.
  4. Each line says its measure, its slice, and "n of m".
- **Plain words:** use readable labels for fields and codes where they exist (for example "work type", "Maintenance works"), not raw column names.
- **Check:** every real odd one out in the source findings must appear on some card. Report the count checked and any failures. There must be none.
- **Worked example to reproduce:** tied grants, Drinking water and Sanitation are the top two sectors, compared across GPs. 25 findings become 1 card. After step 2, 31 of 46 odd ones out disappear as fake. Bheden differs in 5 slices. `card_demo.py` builds this card. Your output should agree with it.

## T3. The name index (code only)

Build the four DuckDB tables of C2 from the cards (`names`, `aliases`, `cards`, `mentions`), in `local_only/wpd20/`. Roles: slice, leader, odd one out, measure. Never write the "one of many that follow" role. `build_index.py` shows the shape. It was built from findings, not cards.

Report: build time, file size, rows per table, and the number of cards per question in T4.

**STOP and report** after T1 to T3 (counts only), before any model call. *(Done.)*

## T3b. Fact lines for every name (code only, new in revision 2)

From the cleaned findings (`clean.pkl`), build for **every name** (every value of every grouping column, every measure, and the whole table) a list of fact lines.

- **A fact line groups the findings that say the same thing about the name.** Three kinds, by the name's role:
  - **Inside** (the name is in the slice): key = split, compared group, the rule's leader(s), top or bottom.
  - **Leads** (the name is a leader of the rule, **or is what another member does instead**): key = split, compared group, top or bottom. The second case is new: for example "in most blocks GP X has the most; in Kalimela block, Kalimela instead". In the PM's check, 208 of Kalimela's findings mention it only this way and were missed before.
  - **Differs** (the name is a real odd one out): key = split, compared group, the rule's leader(s), and what the name does instead (or "different kind of pattern" / "no clear leader").
  - Ignored in every key: which measure, which slice, which kind of pattern.
- **Each line keeps:** the ids of its findings; the measures and their family; every slice it was found in, with the slice's rows and its "n of m"; the broadest slice. It is written as one plain sentence, for example: "Output type: in most places the top two are Code 101 and Code 105; in Kalimela, Code 101 and Code 104. Holds on 14 measures, in 22 slices, including all work."
- **Never filed:** "one of many that follow" (Kalimela: 7,183 findings). Findings removed in T1 are not filed either.
- **Order within a name:** "differs" lines that say what the name does instead, then the other "differs" lines, then "leads", then "inside"; within each, the broadest first (largest broadest slice, then most measures, then most slices).
- **Check:** every cleaned finding in which a name is the slice, a leader, an odd one out or what another member does instead appears in exactly one of that name's lines per role. Report the count and any failures. There must be none.
- **PM's figures to reproduce (without the "what another member does instead" case):** Kalimela GP alone 98 lines; Kalimela GP, block and Malkangiri district together 249 lines from 2,579 findings; 212 names, about 22,900 lines in all; Kalimela's three broadest "differs" lines are on output type (101 + 104 instead of 101 + 105), work type (New/Fresh + Unknown instead of Maintenance + New/Fresh) and theme (Theme 4 instead of Theme 6).

Report: lines per kind of name (fewest, middle, most), build time, and the check.

## T4. The questions

24 held questions that name something. In real use the names would come from a model plus the aliases table. For this test, use this fixed table (the operator may change it):

| Id | Question | Names |
|---|---|---|
| L01 | What should I know about Kandhamal? | district Kandhamal |
| L04 | what should I know about Cuttack? | district Cuttack |
| L06 | What should I know about Kalimela? | GP Kalimela (same rows as block Kalimela) |
| T02 | How is Chikilli doing? | GP Chikilli |
| T04 | How is Barpali block doing? | block Barpali |
| T14 | Anything I should be looking at in Ganjam? | district Ganjam |
| GEO-06 | How is Biswamathpur performing on spending? | GP Biswamathpur; measure family money |
| GEO-07 | What stands out in Boipariguda? | GP Boipariguda |
| GEO-12 | What does the analysis say about Haldikudar? | GP Haldikudar |
| GEO-18 | Is Laxmipur behind on anything? | GP Laxmipur |
| GEO-19 | Mendarajpur - show me what the analysis found. | GP Mendarajpur |
| GEO-20 | Anything notable about Sharagada? | GP Sharagada |
| GEO-22 | What has been found in Attabira block? | block Attabira |
| GEO-24 | Is Lahunipara block an exception to anything? | block Lahunipara |
| GEO-26 | How do the GPs in Sheragada block look? | block Sheragada |
| GEO-29 | How is Khordha district doing overall? | district Khordha |
| GEO-30 | What has the analysis found in Koraput? | district Koraput |
| GEO-32 | Sundergarh district - what should I look at? | district Sundargarh (spelled "Sundergarh" in the question) |
| TWO-01 | Compare Kalimela and Bheden | GP Kalimela; GP Bheden |
| TWO-02 | How does Chikilli compare with Hirlipali? | GP Chikilli; GP Hirlipali |
| TWO-03 | Compare Khordha and Cuttack districts | district Khordha; district Cuttack |
| OPN-01 | How is GPDP implementation going under XV FC? | scheme XV Finance Commission |
| OPN-03 | Is drinking water getting its share of the money? | sector Drinking water |
| T13 | Tell me about untied grants. | tied/untied = Untied |

**What the new arm gets, per question (revision 2):** every fact line of the named names (with their same-row twins, as in T4's current counts), in the T3b order. No cap.
- **Two-name questions** (TWO-01 to TWO-03): first the **cross lines**, the lines of either name that rest on at least one finding mentioning both names. When a line of each name rests on the same findings, keep only the one where the name differs or leads (the more specific side). Then the rest of each name's lines, taken in turn. In the PM's check for Kalimela and Drinking water: 141 findings mention both; 36 Kalimela lines and 24 Drinking water lines rest on them; 32 pairs are the same fact seen from two sides.
- **GEO-06:** lines in the money family first.
- **Size:** if a question's lines plus its place sheet go past the service's prompt limit (`config.MAX_PROMPT_TOKENS`, 16,000), report it. Do not cut. The flow in T5 decides how the limit is handled.

Report per question: lines by kind, cross lines (two-name questions), tokens. *(The card counts for revision 1 stay in the report as background.)*

## T5. The two arms

Both arms: same 24 questions, same writer (`writer.consolidate` through `run_writer_trial.py`), same prompt, **`--sheets` on** (the service default, so both get the same place sheets).

| Arm | Findings handed to the writer |
|---|---|
| **A, today** | the held judge picks for that question (`judge_picks.json`), as the service hands them |
| **B, new** | the 20 fact lines picked in round 1, each with its detail and rupee figures pulled by code (below) |

**Arm B, step by step (revision 3):**

1. **Round 1, pick (Sonnet 5.5, one call per question).** Input: the question, every fact line from T4 with its id, and the place sheet lines (as `--sheets` gives them). Ask: *pick the 20 lines most worth reporting to an officer for this question, in order of importance; return their ids only.* If a question has 20 lines or fewer, take them all without a call. A test-only prompt in `wpd20/`; keep it short and plain, and put it in the report in full. **How the picker should prioritise is for a later stage** (operator): no extra ranking rules now.
2. **Code checks the picks.** Every id must be a real line of that question; drop any that is not and count it. If fewer than 20 valid ids come back, do not top up.
3. **Code pulls the detail of each picked line:**
   - **Its findings:** the broadest 5, as plain sentences (slice, measure, rule, "n of m", the odd ones out that matter to the named name).
   - **Its rupee figures,** worked out by code from the activities table, never by a model. For the line's broadest slice and its lead measure (the first measure the line holds on in this order: `total_cost` (planned), `total_expenditure` (spent), `fund_sanctioned_total`, then any other money measure, then `n_activities`):
     - **"differs" and "inside" lines:** the named name's split on that measure: its top 3 values, each with Rs and share; and the same for the whole compared group taken together, so "most places" has figures too;
     - **"leads" lines:** the named name's value and share on that measure among its compared group, and the next-largest member's.
   - Every figures block opens with a plain label saying what it is, for example "Planned cost by output type, all work, Kalimela GP". Money in Rs lakh or crore as the service writes it.
4. **Round 2, write (Sonnet 5.5).** `writer.consolidate`, through `run_writer_trial.py` with `--sheets`, on the 20 picked lines as records: id = the line id, sentence = the line's sentence, then its findings, then its figures blocks. The live writer prompt, unchanged and the same as arm A. It already carries the plain-English rules from the writer tests (every figure written out, short sentences). The service's number check then sees every figure the writer may use in the record it cites.
5. **Code checks** as the service does (numbers), plus the slice check: every sentence about a line must name the line's slice when the slice is not "all work". Count failures; do not block.

**Cost estimate (PM):** round 1 about 170,000 input tokens for the 24 questions; round 2 and arm A about 6,000 input and 1,500 output tokens per answer. Roughly USD 1.5 to 2 for the whole test. The pilot (rule 5) checks this before the full run.

- Run arm A fresh on these 24 questions. Do not reuse old runs; the prompt has changed since.
- Same writer budget on both arms first. If arm B answers hit the budget or fall back to the plain sentences more than arm A, run arm B once more with double the budget and report both.
- One run per question per arm.

## T6. Measures

Per question and in total, for both arms:

1. **Nuance kept (the main measure).** From the cleaned index, list every distinct odd-one-out fact about the named places: the place, and what it does instead (or "different pattern" / "no clear leader"), together with the split and the slice. Count how many appear in each report. A fact counts if a sentence names the place and either the "instead" value(s) or the split and slice. State the matching rule you used and its known misses.
2. **Distinct records cited** (arm A: finding ids; arm B: fact-line ids).
3. What `run_writer_trial.py` already reports: kept or lost (fall-back), length, figures, coverage.
4. **Input size and cost:** input tokens, output tokens and USD per call, per arm (arm B: round 1 and round 2 separately).
5. **What round 1 left out (agreed with the operator).** Per question, list the "differs" lines that say what the named name does instead, among the 10 broadest of that kind, that round 1 did **not** pick: the line's sentence and its broadest slice. This is where a headline could be lost; the operator reviews it.
6. **Slice check failures** from arm B step 5, and the same check run on arm A.

Then write the three pairs side by side, **answers only**, for the operator to read: **L06** (Kalimela), **TWO-01** (Kalimela and Bheden), **OPN-03** (Drinking water).

## What to hand back

In the Drive repo, **not committed**:
- `handoffs/WPD20_REPORT.md`: what was done; counts from T1 to T3; the pilot; the measures table; the three answer pairs; anything that went wrong or surprised you; anything in this brief that was wrong.
- `handoffs/WPD20_new_search_test/`: the scripts (no findings inside them) and one JSON of counts.

The report may quote the three answer pairs in full and **at most 40 cards or findings** as examples. No file listing findings or cards one by one.

Everything else stays in `C:\dev\odisha-d19\local_only\wpd20\`.

## Out of scope

The name map and blank rules (Part 0; they need a re-mine), new plain facts (Part E), questions that name nothing, matching names by model, any change to the live store, comparing models, rules for how the picker prioritises (a later stage). Note in the report anything in these that got in the way.
