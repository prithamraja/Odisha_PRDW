# WP-D18 report: readable names and the highest/lowest groups in the search text

**Brief:** `handoffs/WPD18_readable_search_text.md` (the PM's file; still uncommitted, left as it is).
**Executed:** 2026-12-08, mirror `C:\dev\odisha-d18` (`git archive HEAD` at `b5c569f`, with LF line endings as committed, plus the four view parquets from `C:\dev\odisha-d15d-pm`). Results were copied back to the Drive repo and committed there, as in WP-D17. The mirrors are not git repositories.
**Commits (on `master`, pushed 2026-12-08):** `4abb078` T0+T1 (code, gate line, tests, evidence), `1a4b736` T2 (the first build), `cc45797` this report, `0301ec9` T2b (the second build, after the operator's ruling on the Lowest names), then this report's update.

**Final state, in one line.** Arm C is built with the operator's Lowest rule (§8). Line 1 of the search text is readable on 4,388 of 4,404 findings. 4,104 findings name their highest groups, and 3,730 of them also name their lowest. Against today's text, geo hit-rate rises from 44% to 71% and measure precision from 88.1% to 92.7%. No "none" question newly finds anything. Gate 52/54 (only the two D69 reds), suite 341 passed. Embedding spend: **$0.029** in all.

**How to read this report.** §0–§7 describe the first build, which followed the brief's WP-D4c rule (no lowest names under 8 groups). The operator then ruled (2026-12-08) that:
1. a lowest group is named unless it is already named highest;
2. C stays, rather than B;
3. no live judge-and-writer check is run on the dropped held picks;
4. the work is committed and pushed.

§8 gives the second build and its numbers, and supersedes the first build's figures where they differ. §1, §4 and §6 are updated to the code and store as committed.

**Things for the PM** (§7 and §8):
1. 76 held judge picks fall out of their question's pool (15 were already out under today's text). They are listed in full. By ruling, no live check was run.
2. Scores rose: the median best score per question is up by 0.025, and the median number of findings clearing 0.62 went from 7.5 to 21. Per the brief, nothing was retuned.
3. `place-switch-off-identical` turned red after each rebuild because search results changed. I re-made its baseline the way WP-D17 did, and it is green.
4. One "none" question ("Who is the current Sarpanch of Chikilli?") returns 4 findings under arm C against 1 under arm A. In the chat it never reaches search: a fixed rule sends it to Ask first. Not treated as a STOP.

---

## §0 The pass marks

| # | Pass mark | Result | Evidence |
|---|---|---|---|
| T0.2 | The unchanged builder reproduces the store | **PASS** | `--no-embed`: same 4,404 records, and `retrieval_corpus.json.gz` byte-identical. A full rebuild with the API key blanked: 0 embedded; the `.json.gz` and `.part0.npy` are byte-identical (`t0_rebuild_proof.json`). The stamp differs only in time, call counts and input-file hashes; §1 explains why |
| T0.3 | Readable sentence and figures run on all 4,404; ≤2% fail | **PASS** | 0 exceptions. 16 readable sentences (0.36%) are unusable and keep the engine sentence. 4,104 have figures; 300 have none, all "(varies)" (§2) |
| T0.4 | Import or move | **Imported** | `from phase5e_insight_prose import cleaned_sentence, _drop_degenerate_bottom, BOTTOM_VALUES_MIN_GROUPS`. Importing phase5e adds 0.01 s and needs no key and no network. `phase5e_insight_prose.py` is untouched, so the feed's 46 findings cannot change |
| T1 | B and C pass the STOP rules | **PASS, both** | Geo hit-rate and measure precision are above arm A for both; no "none" question newly returns anything (§3) |
| T2 | Build the chosen arm | **Arm C built** | 4,388 search texts changed; 0 embedding calls in the build (vectors taken from T1's file); the store's vectors equal the arm C matrix measured in T1 on 4,404 of 4,404 rows; a second build is byte-identical |
| Gate | 51/53 + `search-text-readable`; nothing green turns red | **PASS** | **52/54**; reds are only `judge-model-evidenced` and `classifier-model-evidenced` (D69). `place-switch-off-identical` went red, and is green after re-making its baseline (§5) |
| Suite | green | **PASS** | 324 → **341 passed** (17 new) |
| Held picks | `build_judge_picks.py --check` clean | **PASS** | 53 held, 50 reach the writer, 0 problems (the `sentence` field did not change) |
| Extra | | PASS | `phase5d … --embed-text ALL`: 4,404 MATCH, 0 MISMATCH. Profile sheets `--check`: all green |

---

## §1 What was built

| File | Change |
|---|---|
| `Insights/src/phase5d_retrieval_corpus.py` | Line 1 of `build_embed_text` is `readable_sentence(c, view)`: `cleaned_sentence` on the finding's own fields, or the engine sentence when `readable_failure` rejects it. New last line from `extremes_line(figures)`: `Highest: <first 3 of top_values>.` plus ` Lowest: <bottom_values, lowest first, leaving out any group already named highest>.` when any remain (operator ruling; the first build used phase5e's `_drop_degenerate_bottom`, i.e. no list under 8 groups, see §8). `build_records` calls `enrich_candidates_with_stats` once per view and stores `figures` (`total`, `measure_unit`, `how_aggregated`, `count_breakdown_values`, `top_values`, `bottom_values`, `what_this_is`); it is `null` when the measure or breakdown is "(varies)". `regenerate_embed_text` passes the stored figures, so the audit command still works. The stamp gains a `search_text` block (the 16 listed records and why) and `seeded_vectors`. New `--seed-vectors F.npz`: vectors keyed by the text's SHA-256 join the cache, and a file made under another pin is refused. Header comment updated (record count, what line 1 is, new inputs) |
| `DiscoverChat/gates.py` | New line `search-text-readable` (§4) |
| `DiscoverChat/tests/test_search_text.py` (new) | 17 tests: the Highest/Lowest rules, names only, "(varies)" records get no figures, the failure rule, line 1 readable while `sentence` stays the engine's, OUTLIER fallback, stamp list = failure set, rebuilt text = stored hash, `figures` keys, seed refuses another pin, seed never replaces, and the gate failing on a changed hash, on a builder that names a group not in the record's figures, and on figures without their line |
| `Insights/metainsights/retrieval_corpus.*` | Rebuilt from arm C |
| `handoffs/WPD15_trial/offline_baseline_answers.json.gz` | Re-made (§5) |
| `handoffs/WPD18_search_text/` | `t0_coverage.py/.json`, `compare_stores.py`, `t0_rebuild_proof.json`, `arms.py` (texts, balance, embed), `arm_texts.json.gz` (every record's B and C text and figures), `measure.py`, `query_vectors_run_arms.npz` (WP-D5's stored vectors for the 61 run_arms questions), `t1_measure.json`, `held_dropped.md`, `other_lines_unchanged.txt`, `samples.py/.md`, `t2_comparison.json`, `remake_baseline.py`, `embed_log.jsonl` |

**Not changed:** the record's `sentence` field (`t2_comparison.json`: only `embed_text_sha256` on 4,388 records and the new `figures` on 4,104 changed), `generate_nl_summary`, phase5e, the 0.50 floor and the 0.62 threshold, the breakdown store, the profile sheets, Ask, the front end. Every other line of the search text is unchanged on all 8,808 arm B and C texts: with line 1 put back and the new line removed, each one hashes to today's stored `embed_text_sha256` (`other_lines_unchanged.txt`). The candidate set is unchanged (`610cb3d26dff7bf3`), and so is the pin (`c2f9779ab6cf29d6`).

**The stamp's input-file hashes.** The old stamp hashed its inputs as Windows (CRLF) copies, and I confirmed all 15 match the committed files with CRLF line endings. The mirror holds the files as committed (LF), so the new stamp records LF hashes, and it also lists the two profile-sheet files added since the store was last built (2026-09-11). Nothing reads these hashes; the gate was green before and after. The store's hashed files (`.json.gz`, `.part0.npy`, the baseline `.json.gz`) are binary and were checked byte for byte after the commit: the committed blob equals the mirror file for each. The stamp JSON itself differs only in line endings, and nothing records its hash.

**What the commits add:** about **11.5 MB**. The new vector part is 9.0 MB (float vectors barely compress), the record file 0.67 MB, and the evidence folder about 1.8 MB (mostly `arm_texts.json.gz`, 1.0 MB, and `t1_measure.json`, 0.43 MB). The old vector part stays in history.

---

## §2 T0: the two functions over all 4,404 records

No call raised. `enrich_candidates_with_stats` took 49 s for the four views (one call per view); `cleaned_sentence` took 0.2 s.

| Pattern type | Records | Readable sentence unusable | Figures | No figures ("(varies)") |
|---|---|---|---|---|
| ATTRIBUTION | 1,048 | 0 | 1,013 | 35 |
| CHANGE_POINT | 5 | 0 | 1 | 4 |
| EVENNESS | 1,166 | 0 | 1,165 | 1 |
| LAST_TWO | 243 | 0 | 229 | 14 |
| OUTLIER | 16 | **16** | 0 | 16 |
| OUTSTANDING_1 | 493 | 0 | 460 | 33 |
| OUTSTANDING_LAST | 305 | 0 | 301 | 4 |
| SEASONALITY | 104 | 0 | 21 | 83 |
| TOP_TWO | 921 | 0 | 891 | 30 |
| TREND | 93 | 0 | 19 | 74 |
| UNIMODALITY | 10 | 0 | 4 | 6 |
| **All** | **4,404** | **16 (0.36%)** | **4,104** | **300** |

**The 16 failures** are every OUTLIER finding, `2-00139` to `2-00154`, all in view2 (the stamp lists them). The function prints the engine's highlight as Python, as in "values have an unusual value at **('2021-03', 'ABOVE')** in the months", and names only the first of several outliers. The feed never held an OUTLIER, so the function had never been asked to do this. The rule in code (`readable_failure`): the text is empty, or it contains `('`. Those records keep the engine sentence on line 1, and the gate checks that the list is exactly the records the rule rejects.

**Odd but kept (reported, not fixed):**
- 1,102 records use a measure that has no plain phrase in `MEASURE_PLAIN`. These read as the column name with spaces, for example "has progress evidence", "work proposed cost", "n completed", "st amount", and the view4 profile measures ("schools pre primary").
- Two dimensions have no plain name: `gp_size` reads "gp size" ("In 3 of the 4 gp size", which is ungrammatical) and `social_composition` reads "social composition".
- None of these is wrong about the data, and all of them are more readable than the raw sentence.

---

## §3 T1: the three arms

**How it was measured.** No query was embedded: a guard embedder raised if anything asked for one.
- The 61 `run_arms.py` questions use WP-D5's stored vectors, now kept at `handoffs/WPD18_search_text/query_vectors_run_arms.npz`.
- The 76 offline gate questions use WP-D15's vectors, and the 53 held questions use WP-D17's.
- 8 gate questions have no stored vector. All 8 are sent to Ask by a fixed rule before any search ("How much was spent…", "Give me the list…", "Who is the current Sarpanch…"), so they were skipped. That leaves 70 distinct pool questions.

Arm A is the stored matrix. Arms B and C were built per record from the T1 vectors, rounded to float16 exactly as the store holds them. Metrics use the shipped `Retriever.score` (place boost on, as in production) and `run_arms.metrics`; pools use the shipped `Retriever.pool` over both stores.

### The run_arms metrics

| Threshold | Arm | Geo hit-rate | Shown that name the place | Measure precision | "None" questions answered | Shown per geo question |
|---|---|---|---|---|---|---|
| **0.62** (production) | A (today) | 44.1% | 99.4% | 88.1% | 1 of 5 | 4.8 |
| | B | **70.6%** | 97.6% | **95.1%** | 1 of 5 | 6.1 |
| | **C (built)** | **67.6%** | 95.3% | **94.9%** | 1 of 5 | 5.7 |
| 0.60 | A / B / C | 55.9% / 82.4% / 79.4% | 99.1% / 98.0% / 95.2% | 89.0% / 92.9% / 94.2% | 1 / 1 / 1 | 6.6 / 8.6 / 7.9 |
| 0.65 | A / B / C | 23.5% / 52.9% / 52.9% | 100% / 99.3% / 95.8% | 87.1% / 95.1% / 95.1% | 0 / 1 / 1 | 2.1 / 4.0 / 3.5 |

**The "none" questions.** The one answered at 0.62 is "Who is the current Sarpanch of Chikilli?", in every arm: A shows 1 finding (`1-01299`), B and C show 4. In the chat, the rule "asks who holds a post or role" sends it to Ask before any search (checked through `Assembler.answer`: move `lookup`), so no officer sees these hits. The other four none questions ("price of onions in Cuttack", "rainfall forecast for Koraput", "teachers in the block primary schools", "pending court cases") return nothing in any arm. The brief's STOP is for a none question that now returns something. None does, so I went on. At 0.65, the Sarpanch question returns nothing under A and one finding under B and C. That is the same rule-routed question at a threshold the chat does not use.

**The gate's four no-match questions:**
- The two with stored vectors return nothing in all arms. Best cosine for "price of onions": 0.490 (A), 0.519 (B), 0.510 (C). For "rainfall forecast": 0.514 in all three.
- The other two never reach search.

**Arm B vs C.** B is slightly ahead on geo hit-rate (70.6% vs 67.6%: one question of 34) and on the share of shown findings that name the place (97.6% vs 95.3%). The Highest/Lowest line puts place names into texts that are not about that place: a finding grouped by block now names its top three blocks. The brief says to build C if it passes, and it passes, so C is built. If the PM prefers B, the change is one line in `build_embed_text` and a rebuild from the same T1 file, with no new embedding.

### Pools, held picks, score shift

| | B | C |
|---|---|---|
| Share of today's top-100 pool kept, middle question | 79% | 78% |
| … lowest question | 63% | 66% |
| Pools identical to today | 0 of 70 | 0 of 70 |
| Questions whose threshold-path hits changed | 51 of 70 | 53 of 70 |

**Held judge picks** (700 picks across the 70 questions):

| | A (today) | B | C |
|---|---|---|---|
| Picks not in their question's pool | 15 | 88 | 88 |
| … that were in the pool today and drop out | n/a | 73 | **73** |

The 73 under arm C span 27 questions. 63 are mined insights and 10 are breakdowns; the breakdowns move because the pool is shared between the two stores. 10 of the 73 drop out only under C, and a different 10 only under B. The full list, question by question, is in `handoffs/WPD18_search_text/held_dropped.md`. The largest losses:

| Held | Question | Picks out of the pool / held |
|---|---|---|
| MEA-03 | Anything about technical sanction? | 7 / 17 |
| T02 | How is Chikilli doing? | 6 / 20 |
| GEO-12 | What does the analysis say about Haldikudar? | 5 / 20 |
| GEO-26 | How do the GPs in Sheragada block look? | 5 / 19 |
| MEA-09 | Anything on administrative approval? | 5 / 17 |
| L02 | Which blocks stand out on expenditure? | 4 / 12 |
| T05 | Which places are behaving differently from the rest? | 4 / 20 |

The held picks themselves are unchanged: `--check` is clean, and nothing was re-judged. What changes is that the live judge would now be offered other findings in their place. Whether those are better was not measured, because that needs the judge, and the brief rules judge calls out.

**Score shift** (findings only, score = cosine + place boost, 70 questions):

| | A | B | C |
|---|---|---|---|
| Best score, median | 0.645 | 0.673 | 0.675 |
| Best score moved against A, median (lowest, highest) | | +0.024 (−0.038, +0.094) | +0.027 (−0.042, +0.094) |
| Findings at or above 0.50, median per question | 583 | 718 | 805 |
| Findings at or above 0.62, median per question | 7.5 | 22 | 21.5 |

The readable text sits closer to how questions are worded, so scores rise across the board. The 0.50 floor and the 0.62 threshold were set on today's text, and nothing was retuned. The visible effect is on the offline path (no judge): 9 of the 76 gate questions that found nothing now find something, all of them in-scope questions ("How is Kalimela block doing": 0 → 2; "Anything worth my attention this quarter?": 0 → 12; "Which places are behaving differently from the rest?": 0 → 14). None goes from something to nothing, and no route changed. On the judged path the pool is capped at 100, so more findings above the floor means more competition for those places, which is what moves the held picks.

**Embedding spend** (operator's paid-call practice):

| Step | Detail |
|---|---|
| Balance | $3.286 before anything was sent |
| Pilot | 20 texts, 1 call: cost too small to show on the balance ($0.00005 at the next reading) |
| Stop-floor | $3.20: the runner checked the balance before every 640 texts |
| Full run | 8,472 texts, 133 calls, 8.37 M characters (about 2.1 M tokens), no rate-limit waits |
| Spent | **$0.022** in total; balance $3.264 after |

Model and pin as today: `qwen/qwen3-embedding-8b`, 1,024 dimensions, `semantic_pin()` checked when the file was read. All 8,492 distinct texts were embedded once. 16 arm B texts and 16 arm C texts are identical to today's and reuse today's vectors.

---

## §4 T2: the store, and the new gate line

The build: `OPENROUTER_API_KEY= python Insights/src/phase5d_retrieval_corpus.py --seed-vectors …/arm_vectors.npz`. Blanking the key makes any embedding attempt stop the build instead of spending.
- Result: 4,388 vectors taken from the T1 file, 16 from today's store, **0 to embed**.
- A second build without the seed file reproduced the `.json.gz` and `.part0.npy` byte for byte.
- The committed stamp is the first build's, so it records the seed (`seeded_vectors`: file, SHA-256, 8,492 offered, 4,388 used).
- `compare_stores.py --expect search-text`: PASS.

`search-text-readable`, green:

```
4,404 search texts rebuilt twice, same bytes, each its embedded hash; line 1 readable on 4,388, the engine sentence on the 16 listed; 4,104 Highest/Lowest lines name only their own record's groups; 300 records with no figures have none
```

What it checks, on the stored file, with no parquet and no model:
1. Each search text is rebuilt twice from the stored record by the builder's own function. The two builds must be the same bytes, and they must hash to the record's `embed_text_sha256`.
2. Line 1 equals `cleaned_sentence(record)`, called by the gate itself. The exception is the records the stamp lists, whose line 1 must be the record's own `sentence`. The list must equal exactly the records the failure rule rejects.
3. The Highest names must be the first three keys of the record's own `top_values`. The Lowest names must be every key of its own `bottom_values`, lowest first, that is not already named highest. The Lowest part may be absent only when all of them are. No figure may appear in the line, and a record without figures may not have the line.

A test proves point 3 is not just the hash in disguise: a builder that names some other group produces its own text with its own hash, and the gate still fails it.

---

## §5 The switch-off baseline

After the rebuild, `place-switch-off-identical` was red: "66 answers differ with the switch off". This line compares today's answers, with place facts switched off, against a recording of what the pre-WP-D15 code (`f0c5efb`) answered on the old store. The store changed, so the old code's answers changed too. That is the situation WP-D17 met with its rebuilt breakdown store, and I handled it the same way:
- `handoffs/WPD18_search_text/remake_baseline.py` (WP-D17's script, with only its note changed) re-made the 76 answers.
- It ran on a tree from `git archive f0c5efb DiscoverChat Insights/src`, with today's `Ask/`, the view parquets and the new stores, using WP-D15's own questions and stored query vectors. No model, no embedding.
- 66 of 76 answers differ from the previous recording (50 in their text); no route changed.
- The line is green again: "switch off: 76 of 76 answers byte-identical to the pre-WP-D15 service; switch on: 27 answers carry place facts, the other 49 unchanged".
- The previous recording is kept at `C:\dev\odisha-d18-offline-baseline-before.json.gz`.

---

## §6 Three records, before and after

The full texts, with each record's stored `figures`, are in `handoffs/WPD18_search_text/samples.md`, along with one of the 16 OUTLIER records that keep the engine sentence. For each record, "before" is proved to be today's text: its SHA-256 equals the stored hash.

### 1-00121: the brief's example (OUTSTANDING_LAST, 6 statuses)

Before:
```
Across all activity_for_label values, Activity Approved has the lowest overspend_vs_plan among status_label values
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by activity status -- Current recorded status. Heavily skewed: Activity Approved 10,108; WORK ONGOING 2,110; WORK ABANDONED 420; UNDER APPROVAL 36; WORK COMPLETED 17; 'Buildings' is a known mis-coding affecting 13 rows.
Compared across who the work is for -- Who the work is for: 4 values. 'Unknown' means the code has no decode on file.
Within activity type Public Works.
Named: Public Works, ALL/ General public, General, sc, st, Activity Approved.
```
After:
```
Across every activity purpose (kind of activity: Public Works), Activity Approved has the lowest spending against planned cost of any recorded work status.
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by activity status -- Current recorded status. Heavily skewed: Activity Approved 10,108; WORK ONGOING 2,110; WORK ABANDONED 420; UNDER APPROVAL 36; WORK COMPLETED 17; 'Buildings' is a known mis-coding affecting 13 rows.
Compared across who the work is for -- Who the work is for: 4 values. 'Unknown' means the code has no decode on file.
Within activity type Public Works.
Named: Public Works, ALL/ General public, General, sc, st, Activity Approved.
Highest: WORK COMPLETED, Buildings, UNDER APPROVAL. Lowest: Activity Approved, WORK ABANDONED.
```
This is now exactly the brief's example line. The first build gave this record no Lowest list.

### 1-00135: EVENNESS, with exceptions, 16 blocks

Before (line 1 only; lines 2–7 are as after):
```
Across nearly all asset_category_label values (26/28), overspend_vs_plan is spread evenly across block_name values -- it belongs to all of them and no single block_name accounts for it. Uneven only in: Other Public/Social (not evenly spread); Banking Facilities (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
```
After:
```
In 26 of the 28 asset categories (activity purpose: ALL/ General public), spending against planned cost is spread evenly across the blocks — it belongs to all of them and no single block accounts for it. Not evenly spread in: Other Public/Social; Banking Facilities. This is about how totals are spread, not about how much any one of them spends.
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by block -- The Block the Gram Panchayat sits in, from the LGD-coded government roster. 16 blocks in this sample. Always name the block; never use a code.
Compared across asset category -- The asset the work creates - 27 named categories reach this view (several codes share a description and 8 codes have none); 'Uncategorised' covers 8,439 activities: the two-thirds without asset data plus 21 whose code has no description.
Within who the work is for ALL/ General public.
Named: ALL/ General public, Uncategorised, Buildings, Recreational Facilities, Drinking water supply structure, Water Sources & Structures, Roads, Bridges & Culverts, Community Sanitation, Plastic Waste Management, Solid Waste Management, Sanitation & Sewerage Facilities, Liquid Waste Management, Household Sanitation, Movable Sanitation Asset, Faecal Sludge Management, Education Facilities, Office Equipment, Medical & Health Facilities, Land, Irrigation Sources, Computers and peripherals, Electrification, Drinking water supply equipment, Pond & Reservoir, Electrical Installation and Equipment, Medical Supplies, Grey water management, Other Public/Social, Banking Facilities.
Highest: Lahunipara, Kalyansingpur, Baranga. Lowest: Rangeilunda, Boipariguda.
```
Stored figures: total Rs -36.57 crore over 16 blocks; highest Lahunipara Rs -38.63 lakh; lowest Rangeilunda Rs -7.69 crore. "Highest" on a signed measure means closest to plan.

### 1-03549: LAST_TWO with an exception, 9 districts

Before (line 1 only):
```
Across most theme values (6/7), Bargarh and Ganjam are lowest in overspend_vs_plan among district_name values. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in overspend_vs_plan among district_name values)
```
After (line 1 and the new line; lines 2–7 unchanged):
```
In 6 of the 7 themes (kind of activity: Public Works), Bargarh and Ganjam are lowest on spending against planned cost among the districts. The exception is: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest on spending against planned cost among the districts).
…
Highest: Rayagada, Sundargarh, Khordha. Lowest: Ganjam, Bargarh.
```
Stored figures: total Rs -48.59 crore; lowest Ganjam Rs -17.51 crore and Bargarh Rs -9.22 crore. These are the totals for all Public Works across every theme, not inside each theme, as `what_this_is` says.

---

## §7 For the PM

1. **The example and the rule disagree.** The brief's example, `Highest: WORK COMPLETED, Buildings, UNDER APPROVAL. Lowest: Activity Approved, WORK ABANDONED.`, is a 6-status record, but the rule it cites (WP-D4c: no bottom list under 8 groups) gives it no Lowest list. I followed the rule, and the example record (1-00121) has no Lowest names.
   - The WP-D4c rule exists because the feed shows the top **5**. With the top **3** here, no group could be listed as both whenever there are 5 or more groups.
   - A rule of "leave out any lowest group already named highest" would give a Lowest list to **1,379 more findings** (5–7 groups), including every finding grouped by work status. Today 1,374 findings name a lowest group, and 1,351 have fewer than 5 groups.
   - If the PM wants that rule: one function changes, those ~1,400 texts are re-embedded (well under a cent), and T1 is repeated.
2. **Held picks moving out of their pools:** 73 of 700, listed in `held_dropped.md`. The picks and `--check` are unaffected. A live check with the writer (as WP-D17 did) would show whether answers lose anything. It needs judge and writer calls, which this brief ruled out.
3. **Scores rose** (§3, score shift). On the offline path this turned 9 empty answers into found ones, all in scope. Whether 0.62 now admits too much is a question for the threshold's owner; nothing was retuned.
4. **B or C.** B is 3 points ahead on geo hit-rate (one question) and on place precision. C was built because the brief says so. Switching to B costs one line and a rebuild, with no embedding.
5. **Readable-sentence gaps** (§2): 16 OUTLIER sentences cannot be used, 1,102 records name measures with no plain phrase, and "gp size" is ungrammatical. Fixing these belongs in phase5e's tables; it was not in this package.
6. **Deploy.** Pushed 2026-12-08 on the operator's instruction. The live chat reads the store from git.

**Operator rulings, 2026-12-08:**
- On 1: yes, name the lowest groups unless they are already named highest ("in production, this would be useful"). Done in §8.
- On 2: no live check.
- On 4: keep C.
- On 6: commit and push.

Files beside the mirror:
- `C:\dev\odisha-d18-baseline-{gates,pytest,check}.txt` and `-final-{gates,pytest,check}.txt`
- `-t0-rebuild.txt`, `-t2-build.txt`, `-t2-rebuild.txt`
- `-store-before\` (the committed store)
- `-arms\` (`arm_texts.json.gz`, `arm_vectors.npz`: the 8,492 T1 vectors, 37 MB, not committed; `embed_full.txt`)
- `-f0c5efb\` (the tree the baseline was re-made in)
- `-offline-baseline-before.json.gz`, `-remake-baseline.txt`, `-embed-text-audit.txt`


---

## §8 The second build: a lowest group is named unless it is already named highest

**The change.** In `extremes_line`, the Lowest list is now `bottom_values`, lowest first, minus any group in the top three. The result by number of groups:
- 5 or more groups: both lowest groups are named.
- 4 groups: only the 4th is named.
- 3 or fewer: none, because every group is already named highest.

The gate line and the tests follow the new rule. The stored `figures` are as before; only their `what_this_is` wording changed.

**What it changed.**
- 2,356 search texts: 1,379 findings with 5–7 groups gain both lowest names, and 977 with 4 groups gain one.
- 3,730 findings now name lowest groups (1,374 before); 374 have a Highest line only.
- Line 1 and every other line are as in the first build. Arm B's texts are identical to the first run.

**Spend.** The balance was $3.264 before. A 20-text pilot cost too little to register, then 2,336 texts in 37 calls cost **$0.0065**, with the stop-floor at $3.20. The balance is $3.257 after. WP-D18 in all: $0.029.

**Re-measured against today's store** (same method and stored query vectors as §3; `t1b_measure.json`):

| Threshold 0.62 | A (today) | B | C, first build | **C, built** |
|---|---|---|---|---|
| Geo hit-rate | 44.1% | 70.6% | 67.6% | **70.6%** |
| Shown that name the place | 99.4% | 97.6% | 95.3% | 95.2% |
| Measure precision | 88.1% | 95.1% | 94.9% | **92.7%** |
| "None" questions answered | 1 of 5 | 1 of 5 | 1 of 5 | 1 of 5 (the same rule-routed Sarpanch question) |

The STOP rules pass. No none question newly returns anything, and the gate's two searchable no-match questions return nothing. Geo hit-rate and measure precision are both above A.

The trade, against the first build: one more place question is answered from a finding about that place (now equal to B), and measure precision is 2.2 points lower. I did not investigate why.

| Pools and scores | C, first build | **C, built** |
|---|---|---|
| Share of today's pool kept, middle / lowest question | 78% / 66% | 78% / 66% |
| Held picks in today's pool that drop out | 73 | **76**, across 27 questions (9 new, 6 of the first build's back) |
| Best score moved against A, median | +0.027 | +0.025 |
| Findings at or above 0.50 / 0.62, median per question | 805 / 21.5 | 815.5 / 21 |

The full list of dropped picks is in `held_dropped.md`; "(new)" marks those the first build kept. The largest losses are MEA-03 (7 of 17), GEO-12 (5 of 20), GEO-26 (5 of 19), MEA-09 (5 of 17), and L02, T02 and T05 (4 each).

**The build and its checks.**
- `--seed-vectors` from the second T1 file, with the API key blanked: 0 to embed.
- A second build is byte-identical, and the store's vectors equal the measured arm C matrix on 4,404 of 4,404 rows.
- `t2b_comparison.json` against today's store: only `embed_text_sha256` (4,388) and `figures` (4,104) changed.
- Switch-off baseline re-made from `f0c5efb` on this store: against the pre-WP-D18 recording, 66 of 76 answers differ and no route changed. 9 empty answers now find something: 8 as in §3, plus "What is unusual about water supply works?" (0 → 1). "Are the ODF and SBM works progressing?" found 1 under the first build and finds nothing again here, as today. No answer that finds something today finds nothing.
- Gate **52/54** (D69 reds only), `search-text-readable` green, suite **341 passed**, `--check` clean, `--embed-text ALL` 4,404 MATCH, profile sheets all green.
- Committed blobs equal the mirror files byte for byte.

**What this adds to the repository:** about 10.7 MB more. That is a second 9.0 MB vector part (the first build's stays in history), the 0.67 MB record file, `arm_texts_v2.json.gz` (1.0 MB), `t1b_measure.json`, and the baseline.

Files beside the mirror, for the second build:
- `C:\dev\odisha-d18-arms2\` (texts, the 10,848 vectors, `embed_full.txt`)
- `-store-c1\` (the first build's store)
- `-t2b-build.txt`, `-final2-{gates,pytest}.txt`, `-remake-baseline-c2.txt`, `-offline-baseline-c1.json.gz`, `-embed-text-audit2.txt`
