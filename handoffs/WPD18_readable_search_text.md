# WP-D18 brief — readable names and the highest/lowest groups in the search text

**Workstream:** Discover. **Nature: BUILD + MEASURE.** The search store of mined
insights is rebuilt with new search text, and search is compared before and
after. Paid calls: **embedding calls only** (about 9,000 short texts). No judge,
writer or classifier call. **Authored:** 2026-12-08, from a chat with the
operator. **For:** the operator-controlled implementation agent.
**Comes after:** WP-D15d (`cf40941`). Nothing else is running on these files.

## The problem

Every mined insight (4,404 records in `Insights/metainsights/retrieval_corpus*`)
is found by DiscoverChat through a search vector. The text behind that vector
is built by `build_embed_text` (`Insights/src/phase5d_retrieval_corpus.py:885`).
Its **first line is the engine's raw sentence**, written in column names:

> Across all activity_for_label values, Activity Approved has the lowest
> overspend_vs_plan among status_label values

An officer never types `activity_for_label` or `overspend_vs_plan`. The text
also never says **which groups came out highest and lowest**, so a question
like "which theme has the most unspent money?" has nothing to match on except
the theme names that happen to appear in the "Named:" line.

Both fixes already exist in the code, deterministic, no model:

| Piece | Where | Today used for |
|---|---|---|
| The readable sentence | `cleaned_sentence(row)`, `Insights/src/phase5e_insight_prose.py:841` | the 46 feed findings only |
| The figures (total, top and bottom groups, formatted rupees) | `enrich_candidates_with_stats(view, rows, config)`, `Insights/src/phase5b_report.py:2421` | the 46 feed findings only |

Measured in chat on three records (mirror `C:\dev\odisha-d15d-pm`, 0.03–0.2 s
each, no model):

| | |
|---|---|
| Raw | Across all activity_for_label values, Activity Approved has the lowest overspend_vs_plan among status_label values |
| Readable | Across every activity purpose (kind of activity: Public Works), Activity Approved has the lowest spending against planned cost of any recorded work status. |
| Figures | total Rs -48.59 crore over 6 statuses; bottom: Activity Approved Rs -38.26 crore, WORK ABANDONED Rs -5.62 crore; top: WORK COMPLETED Rs 18,797, … |

## What changes, and what does not

1. **Line 1 of the search text** becomes the readable sentence instead of the
   raw one.
2. **One new line** names the highest and lowest groups, names only, no
   figures: `Highest: WORK COMPLETED, Buildings, UNDER APPROVAL. Lowest:
   Activity Approved, WORK ABANDONED.` Top 3 from `top_values`, bottom from
   `bottom_values` after the WP-D4c rule (`_drop_degenerate_bottom`,
   `phase5e_insight_prose.py:455`: no bottom list under 8 groups, so no group
   is listed as both). Display labels as phase5e shows them. Left out when the
   finding has no figures (`measure` or `breakdown` is `(varies)`).
3. **The figures are stored on each record** as a new field `figures`: `total`,
   `measure_unit`, `how_aggregated`, `count_breakdown_values`, `top_values`,
   `bottom_values`, as `enrich_candidates_with_stats` returns them. **Nothing
   reads this field in this package**; it is there so a later package can let
   DiscoverChat quote figures for any insight, not just the 46. The figures
   are totals for the whole slice the finding sits in (e.g. Activity Approved
   summed across all activity purposes), **not** the figure inside each member
   of the pattern. The field says so in a `what_this_is` string.
4. **Unchanged:** the record's `sentence` field (DiscoverChat shows it, the
   number check reads it, and `gates.py:913` asserts it); every other line of
   the search text; `generate_nl_summary`; the 0.50 floor and the 0.62
   threshold; the breakdown store (66,779 records); the profile sheets; Ask;
   the front end.

Rupee figures stay **out** of the search text on purpose: officers type names,
not amounts, and numbers in the text would blur the vectors.

## Before building — T0

1. Make a fresh mirror: export the committed tree (`git archive HEAD`) to
   `C:\dev\odisha-d18`, and copy in the four view parquets from
   `C:\dev\odisha-d15d-pm\Insights\views_prdw\`. Work and commit there.
2. Rebuild the store with the **unchanged** builder (`--no-embed` is enough
   for the text) and show it equals the committed one record for record.
3. Run `cleaned_sentence` and `enrich_candidates_with_stats` over **all 4,404**
   records. Both were written for feed rows; report how many fail or return
   something odd, by pattern type. Call `enrich_candidates_with_stats` once per
   view with the whole list (it reads the parquet on every call). A record
   whose readable sentence fails keeps the raw sentence on line 1. List them.
   More than 2% failing is a STOP.
4. Importing `phase5e_insight_prose` into phase5d: import, do not copy. If the
   import needs an API key, a network call or anything slow, move
   `cleaned_sentence` and the small helpers it calls into a shared module that
   phase5e imports back, and show phase5e's output for the 46 feed findings is
   byte-identical before and after. Either way, report which you did.

## T1 — three arms, measured offline

Build three versions of the search text and embed each one into **experiment
files, not the store**:

| Arm | Line 1 | Highest/Lowest line |
|---|---|---|
| A (today) | raw sentence | no |
| B | readable sentence | no |
| C | readable sentence | yes |

Arm A reuses today's stored vectors; B and C are about 4,404 texts each.

**Paid-call practice (operator's standing rule):** check the OpenRouter balance
first, embed a pilot of 20 texts and report the cost, set a stop-floor on the
balance, then run the rest. Same model and pin as today
(`qwen/qwen3-embedding-8b`, 1,024 dims, `semantic_pin()`); the query side is
not re-embedded. The stored query vectors are used throughout.

Measure each arm with the **stored query vectors** (no query is embedded again):

1. `DiscoverChat/experiments/run_arms.py` metrics: geo hit-rate, measure
   precision, and the "none" questions (anything returned is wrong).
2. For the 76 offline gate questions and the 53 held questions: how much of
   each top-100 pool (above the 0.50 floor) is the same as arm A.
3. **Held judge picks:** how many of the insights the judge picked for each held
   question are still in that question's pool. List every one that drops out,
   with its question.
4. **Score shift:** for each arm, the median top-1 score and how many records
   clear 0.50 and 0.62 per question. The floor and threshold were set on
   today's text. If B or C moves scores enough that this matters, report it;
   **do not retune**.

**STOP and report** if, in arm B or C, any "none" question now returns
something, or the geo hit-rate or measure precision is lower than arm A.

## T2 — build the chosen arm into the store

Use arm C if it passes T1; else B if it passes; else nothing is built and the
report says why.

1. `build_embed_text` makes the chosen text; `build_records` adds `figures`.
   Update the file's header comment (it still says 4,239 records and that every
   sentence is `generate_nl_summary`; line 1 of the search text no longer is).
2. Rebuild the store with the arm's vectors. The stamp and pin follow the
   existing machinery; `candidate_set_id` is unchanged.
3. Build check, in `DiscoverChat/gates.py`, one new line
   `search-text-readable`: for every record, line 1 of the search text is its
   readable sentence (or the raw one, for the listed failures); every name in
   the Highest/Lowest line is a key of that record's `figures`; building the
   text twice gives the same bytes.
4. Note: the repo has `core.autocrlf=true`, which changes line endings in text
   files and breaks their hashes. Check that every hashed text file survives
   the commit unchanged.

## Gate — green as one set

1. T0 proof (unchanged builder reproduces the store); T1 table; T2 store
   rebuilt from the chosen arm.
2. `python -m DiscoverChat.gates`: 51/53 as today plus `search-text-readable`
   green. The two reds are the known D69 pair; nothing that was green turns
   red. `python -m pytest DiscoverChat/tests -q` green (324 today).
3. Held judge picks: `build_judge_picks.py --check` clean (the `sentence`
   field did not change, so it should be).
4. Committed in the mirror; **not pushed, not deployed.**

## Report — `handoffs/WPD18_REPORT.md`

- Three records shown before and after (search text in full), one of them an
  EVENNESS finding and one with exceptions.
- The T0 failure counts by pattern type.
- The T1 table for all three arms, the held picks that dropped out, the
  score shift, and the embedding spend.
- Which arm was built and why; gate and suite results; commit range; how many
  MB the commit adds.

## Not this package

- Showing the stored figures in DiscoverChat answers (later package; the field
  is only stored here).
- The breakdown store (`phase5f_decompose.py`, 66,779 records) and the profile
  sheets.
- Changing the `sentence` field, `generate_nl_summary`, the 0.50 floor or the
  0.62 threshold.
- Any judge, writer or classifier call; re-judging held questions.
- Ask, the front end, pushing, deploying.
