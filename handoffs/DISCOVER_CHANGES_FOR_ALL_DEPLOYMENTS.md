# Discover: how findings are mined, stored and fetched — change list for all deployments

**Written:** 2026-12-09, from the Odisha PR&DW design session of 2026-12-08.
**Updated:** 2026-12-09, from the check of "Report 2" (Drinking water, Theme 4) against the full list: A2 note, A8 to A10, Part D, and the lists at the end.
**Updated again:** 2026-12-09, Part E (basic insights), with matching notes in A9, A10, B3 and the lists at the end.
**Updated a fourth time:** 2026-12-09, from the search and consolidation session: new Part 0 (clean names and blanks before mining), the empty-place fault in A3, same-row slices in A5, A10 settled, the code-only card in B2, name matching in C1, the name index in C2, and the lists at the end.
**For:** the operator, and whoever applies these changes to another deployment of the same engine.
**What this is:** a list of changes and the reason for each. It is not code. Nothing here is built yet except where marked **Done**.

## In short

1. The mining keeps only its best 5,000 findings. In Odisha that threw away 96% of what it found, including everything inside a sector, scheme, year or single place.
2. Two faults in the mining produce findings that are not real: a "spread evenly" test that passes on negative totals, and members with no data reported as the odd one out.
3. A size floor of 1% removes small names. At full state scale it would remove every GP and block.
4. Reports should stop finding content by wording search. Each name (a place, a scheme, a sector, a year) gets a file of everything known about it, with repeats grouped. A question pulls the file by name and the model chooses from the complete list.
5. Parts A1 to A5 below are worth doing on every deployment even if the rest is never built.
6. The mining never looks at a split into only two groups, so "Drinking water is 88% of Theme 4" can never be found. One test, "holds most of it", should be allowed to run on two groups (A8).
7. Each finding's figures are stored but never reach the writer. They should, with a plain label saying what they are figures of (Part D).
8. Most of what a report needs is plain description (totals, shares, who is largest, how many are ongoing), which the mining is built not to produce. A new step, run with the mining, works out a fixed set of plain facts for every name from column roles each deployment declares. The model picks which to use (Part E).
9. Before any mining, names and blanks are cleaned by rules each deployment sets when it defines its views: a name map for typos, junk and codes, and one rule per column for what a blank means (Part 0). Today the engine silently drops every blank.
10. Search finds findings through an index of names, like the index of a book: each name, each finding it appears in, and the role it plays there. One question is one database look-up (C2).

## Status words

| Word | Meaning |
|---|---|
| **Agreed** | The operator agreed the direction in chat. No decision number yet. |
| **Proposed** | The PM's recommendation. Put to the operator, no ruling yet. |
| **Measured** | Counted on Odisha data. No code changed. |
| **Done** | Built and pushed in Odisha. |

## Words used

| Plain word | Name in the code |
|---|---|
| finding | a MetaInsight candidate (`view*_candidates.json`) |
| name | one value of one dimension, such as GP = Kalimela or scheme = XV Finance Commission |
| slice | `base_subspace`: the rows left after one or two filters |
| split | `breakdown`: the dimension the measure is divided by |
| compared group | `extending_dimension`: the siblings a rule is tested across |
| rule | `commonness_sets`: what most members of the group do |
| odd one out | `exceptions`: a member that does not follow the rule |
| breakdowns store | `decompose_corpus` |
| overview sheet | profile sheet (`profile_sheets*`) |
| fingerprint | embedding |

## Which folders carry this engine

Checked on 2026-12-09 by searching for the code lines. Whether each deployment's data triggers each fault was **not** checked.

| Folder | Engine path | Where the 5,000 cut is | "Spread evenly" test |
|---|---|---|---|
| `Odisha_PRDW` | `Insights/src` | `phase2_engine.py:1769` (`RANKING_PREFILTER_CAP`, inside the miner) | `phase4a_engine.py:410` |
| `Decision_Aid_Master` | `Engine/discover/src` | `phase2_engine.py:1494` (same, inside the miner) | `phase4a_engine.py:223` |
| `AB_UP_insights` | `Metainsights_anomalies/src` | `phase5_ranking.py:145` (at ranking) | `phase4a_engine.py:310` |
| `Decision_Aids_Template` | `Metainsights_anomalies/src` | `phase5_ranking.py:145` (at ranking) | `phase4a_engine.py:310` |
| `MoRD_Decision_Aids` | `Metainsights_anomalies/src` | `phase5_ranking.py:145` (at ranking) | `phase4a_engine.py:310` |
| `Hypothsaes/AP_RTGS_Agri` | `Metainsights_anomalies/src` | `phase5_ranking.py:202` (at ranking) | `phase4a_engine.py:539` |

All six have the same three lines in the "spread evenly" test. `Dontuse_Decision_Aids` has the same code and was left out because of its name.

Where the cut is "at ranking", the mined file on disk may already be the full list. That was not checked.

---

## Part 0 — Before mining: clean names and blanks

Runs on every data refresh, before the mining, the plain facts (Part E) and the name index (C2). Its rules are set per deployment **when the views are defined**, next to `ViewConfig`. Code applies them; nothing is guessed at run time.

### 0.1 A name map: typos, junk, wrong-column values, codes

- **What:** one file per deployment that maps raw values to clean ones.
  - Typos and variants → the right name ("SARAPNCH", "sarapacnh", "SWARPANCH" → Sarpanch; "GRAMPANCHAYATKS" → Gram Panchayat).
  - Junk ("12", "14", "S", "sar" as a sanctioning authority) → blank, which then follows the column's blank rule (0.3).
  - A value in the wrong column ("Kalyansinghpur", a GP, as a sanctioning authority; "Buildings" as a status) → blank.
  - Codes → their labels from the source's lookup tables. A code with no label is marked "unlabelled" and never offered as a name.
  - A plain word for each name a person would not recognise or type ("Code 105" → Maintenance works; has a CSC = Yes → "GPs with a CSC"; remoteness = Far → "remote GPs"). These are also what search matches (C1).
- **Why code cannot merge look-alikes on its own (Odisha):** a "these look alike" test (85% the same letters) flags SC-majority / ST-majority, Solid / Liquid Waste Management and Code 105 / Code 106. All are different things. The only real typos were in "sanctioned by".
- **Who writes it (operator, 2026-12-09):** code extracts the suggestions from the data; **a person validates each one before it is applied.** Once validated, an entry is applied automatically on every later run; only new values go to the person.
  - **How code finds them (tested on Odisha's activities table):** a value is suggested when it is rare and (a) at least 75% alike a common value in the same column (typo of it), (b) exactly a common value of another column (wrong column), or (c) only digits or very short, and at most 5 rows (junk). It found all 9 real problems (4 typos, 2 wrong-column values, junk "12", "14", "15", "S", "sar") and left SC-majority / ST-majority, Solid / Liquid Waste and Code 105 / 106 alone. Without the 5-row limit it wrongly flagged "sc" (109 rows, a real value).
  - **Until a person validates a suggestion,** the value stays as it is in the data and is listed in the run report (0.4).
  - **Blanks are different:** code can show which columns go blank together (total cost is blank exactly on costless works; the sanctioned amount exactly when there is no sanction record), but what a blank means is set by a person at view definition (0.3).
- **Odisha findings:** typos only in "sanctioned by"; codes with no labels in five columns ("Code 1769.0", "Code 657.0"; the ".0" suggests the codes were read in as decimals); place names spelled the same in all four tables of the sample.
- **Status:** Agreed (operator, 2026-12-09: "we need a step before mining that covers typos, similar names and handles null values"). Code extracts, a person validates (operator, same day). This reverses "loose spelling of place names: parked".

### 0.2 Places are known by code, not by name

- **What:** where the source has official codes for places, the code is the place's identity. The name is used for display and search only. Every GP must sit in exactly one block, and every block in one district; the run checks this.
- **Why:** at 8,000 GPs, tables from different systems may spell one GP two ways, and different GPs share names. A code cannot split one GP into two or merge two into one.
- **Status:** Agreed (operator, 2026-12-09).

### 0.3 What a blank means: one rule per column

Set per column when the view is defined. Labels that stand for "nothing recorded" ("Unknown", "Uncategorised", "Unmapped theme") and values sent to blank by the name map count as blanks first.

| Kind | Meaning | What code does | Example |
|---|---|---|---|
| 1. Means a value | the blank stands for something definite | fill it with the stated value | blank abandoned amount = 0 |
| 2. Ignore | the field does not apply to this row | leave the row out for that column only, never as a zero | training fields on works that are not trainings |
| 3. Missing, worth mining | the gap is information | a named group with its own plain label, mined like any other group (slice, leader, odd one out) | "No sanction record" |

- **Rule:** every column with blanks must have a kind. A column without one stops the run.
- **Columns that go blank together** are declared as one family with one label. In Odisha the sanction record's authority, scheme, fund component, tied/untied and sanctioned amount are all blank together. Same-row merging (A5) then removes the copies.
- **Each kind-3 group has its own plain label**, never a bare "not recorded".
- **Why (Odisha):** today the engine drops blank cells at every split (`dropna()` in `phase2_engine.py` and the `phase4a_engine.py` tests), so the three kinds are not told apart. Activities with no sanction record are 83% of rows and hold Rs 48.4 crore of planned cost, only Rs 1.5 crore of spending and Rs 46.9 crore of the Rs 52 crore gap below plan. No finding can say so today.
- **Watch for:** a kind-3 group can be the largest group almost everywhere. "No sanction record" is the largest by count of activities in 94 of 96 single slices (30+ rows), and the largest by spending in only 4. Grouping (B2) turns the 94 into one card; the exceptions are the news.
- **Odisha activities table (operator, 2026-12-09):**

| Column(s) | Blank or label | Rows | Kind |
|---|---|---|---|
| Sanction family: authority, scheme, fund component, tied/untied, sanctioned amounts, technical approval | blank | 83% | 3, "No sanction record" |
| Asset category | "Uncategorised" | 66% | 3, "Asset type not recorded" (confirmed by the operator) |
| Theme | "Unmapped theme" | 8% | 3, "Theme not mapped" |
| Work type | "Unknown" | 3% | 3, "Work type not recorded" |
| Planned cost and planned fund columns | blank on costless works | 56% | 1, zero / no planned money |
| Abandoned amount | blank | 97% | 1, zero |
| Training fields | blank | 92% | 2, applies to trainings only |
| Expected beneficiaries, community service fields | blank | 94% | 2, applies to community service only |

  Only the asset row was confirmed in words; the operator raised no objection to the rest.
- **What it settles:** A10 (blank groups in the mining) and much of A6 (measures with nothing recorded named as the odd one out about 105,000 times, once kind 2 keeps them out).
- **Status:** Agreed (operator ruling, 2026-12-09). Not built.

### 0.4 The run checks itself

- **What:** each run reports what it fixed, lists every value not yet in the name map (a new typo, a new code, a new GP) and every column with blanks but no rule. Above a set amount of unknowns, it stops before mining.
- **Status:** Proposed.

---

## Part A — Mining: faults and settings

These apply to every deployment, with or without the redesign in parts B and C.

### A1. Keep every finding. No "best 5,000" cut.

- **What:** the miner writes its full list. Nothing is dropped by score.
- **Why (Odisha):** the run found 116,662 findings and kept 5,000. The score is multiplied by the size of the slice, so all 5,000 kept sit in slices holding 64% or more of the table. Findings inside a sector: 8,322 found, 0 kept. Inside a scheme: 3,514 found, 0 kept. Inside a year: 8,603, 0 kept. Inside a place: 14,286, 0 kept. 66 of 187 names had no finding at all until the cut was lifted.
- **Where:** `RANKING_PREFILTER_CAP` and `TopKStore` in `phase2_engine.py`; `prefilter_candidates` in `phase5_ranking.py`. The command-line switch is `--top-k`.
- **Status:** Measured (WP-D19). Keeping the full list in the live system is Proposed.
- **Withdrawn idea:** "keep the best N per name". In Odisha, 52% to 90% of each name's top 10 were the fault in A2. After grouping (B2) the files are small enough to keep whole.
- **Where the full list lives:** in Odisha it is **not committed and not pushed**. It lives only in `C:\dev\odisha-d19\local_only\` (operator's instruction, 2026-12-08, "for now"). On another deployment, follow the same rule until the operator says otherwise.

### A2. Fix the "spread evenly" test for totals that can be negative

- **What:** the test must not run on a measure that can be negative, and must require every value to be zero or more.
- **Why:** the test divides the spread by the average (`dist.std() / mean >= 0.15`). When the average is negative the result is negative, so the test always passes. In Odisha the two overspend measures (spent minus planned, spent minus sanctioned) are negative almost everywhere. Every split of them is called "spread evenly": 34 of 34 whole-table splits, against 0 of 34 when the same test is run on sizes.
- **Size of the problem (Odisha):** all 1,141 "spread evenly" findings in the kept 5,000; about 14,300 of 92,246 in the full list; and **1,166 of the 4,404 records in the live search store today**.
- **Where:** `evaluate_evenness` in `phase4a_engine.py`.
- **Status:** fault confirmed in code. The fix and the clean-up of the live store are Proposed.
- **On another deployment:** list every measure that can go below zero (differences, balances, net changes). If there is none, the fault is asleep, but fix the test anyway.
- **Same totals, other tests (seen 2026-12-09):** negative totals also mislead the "top one" and "holds most of it" tests. On spent minus planned, the "top" group is the one *least* below plan. Inside Drinking water in Odisha, these measures produced only false "spread evenly" findings, so "Kalimela is furthest below plan (Rs -3.13 crore)" could not be mined. The fix for A2 should cover every test that reads these measures.

### A3. A member with no data is not an odd one out

- **What:** when a member of the compared group has no records for the measure, leave it out of the group. Do not report it as the exception.
- **Why (Odisha):** Chikilli GP has no sanction record at all (0 of 640 rows). It appears as "the exception" in finding after finding on the sanction-based measure. That is a gap in the data, not a finding. 662 findings have only such members as their exceptions.
- **Where:** the step that labels exceptions as `NO_PATTERN`, in the miner.
- **Status:** Measured. The fix is Proposed.
- **Wider form found 2026-12-09: places with no rows in the slice.** When a finding compares places inside a slice that only some places belong to, places with **no activities at all** in that slice are listed as odd ones out ("no clear leader") and still count in the "more than half" rule.
  - **Example:** tied grants, Drinking water and Sanitation are the top two sectors GP by GP. Inside "Near GPs" the finding says 14 of 20, with 6 exceptions. Only 14 GPs are Near; all 6 exceptions are Far GPs. The truth is 14 of 14.
  - **It also hides findings:** inside "Far GPs" (6 GPs, Rs 4.6 crore of tied grants) there is no finding at all, because 6 of 20 is under half. All 6 Far GPs do follow the rule.
  - **Size (full list):** 2,202 findings (665 across GPs, 831 across blocks, 706 across districts) carry 6,483 such exceptions, about 13% of all exceptions in comparisons of places. None are in the kept 5,000, which sit in slices every place belongs to.
  - **Root cause:** `extend_subspace` in `phase2_engine.py` (both ways of extending) lists the places to compare from the whole table (`df[dim].dropna().unique()`), not from the rows of the current slice. The same line is in `AB_UP_insights`.
  - **Fix:** take the places to compare from the slice's own rows. Until the re-mine, consolidation (B2) can drop such exceptions and recount, but cannot bring back findings that were never made.
  - **At full scale it grows:** comparing GPs within a block, inside slices like "remote GPs", would hit it constantly.

### A4. Size floor: a count, not a share, for single slices of chosen kinds

- **What:** today a slice is used only if it holds 1% of the records or 1% of the main money measure. For single slices of chosen kinds, replace this with a minimum count of records (suggested: 30). Slices with two filters keep the 1% floor.
- **Why (Odisha sample):** the floor cuts 12 of 30 sectors, 3 of 5 schemes and 5 of 8 fund components. These get no breakdowns and are never searched inside. A share does not grow with more data, so the same names stay cut at state scale.
- **Why (state scale):** each GP is about 0.01% of the state, so every GP and every block would be cut. In Odisha, 78% of what the judge picked for one-place questions came from the place's own slice.
- **Chosen kinds in Odisha:** GP, block, scheme, sector, fund component. Theme needs nothing (all 7 pass).
- **Cost:** in the sample, 15 more slices on top of 141 (about +0.4% of the mining). At state scale, about 3.8 million look-ups for 8,000 GPs, roughly twice today's whole run. This is an estimate, not measured.
- **Where:** `min_impact` in the view settings; `build_priority_queue` in `phase2_engine.py`; `subspaces_for` in `phase5f_decompose.py`. In Odisha the state-scale setting also leaves GP and block out as slice kinds (`_VIEW1_GEO_DIMS`); they go back in as single slices only.
- **Status:** Proposed. The operator asked for the floor to come off for these kinds; the count of 30 is not ruled.

### A5. Remove disguised repeats

- **What:** a slice with two filters where one filter adds nothing, because every row with the first already has the second. The finding is a word-for-word copy of the one-filter finding.
- **Examples (Odisha):** "GP Kalimela and block Kalimela" (852 rows together, 852 for the GP alone). "XV Finance Commission and Costed" (1,502 and 1,502). Each of the 30 sectors sits in exactly one theme.
- **How to find them:**
  1. Build an "implies" table once. For each pair of slice kinds, for each name of the first kind: do all its rows carry one single value of the second kind? If yes, the name implies that value.
  2. For each two-filter finding, check the table. If one filter implies the other, the slice is the first filter alone.
  3. If the same finding exists under that one filter, delete the copy. If not, keep it rewritten with one filter.
- **Size (Odisha):** 897 "implies" links among 187 names. 3,085 of 21,618 two-filter findings are copies of 982 originals. All 3,085 originals are in the list, so nothing is lost.
- **Better still:** use the same table so the miner never visits these slices. In Odisha that is 432 of 3,617 two-filter slices, about 12% of that work.
- **Status:** Measured. Proposed.
- **Also: two one-filter slices with exactly the same rows (added 2026-12-09).** Merge them into one, found by comparing row lists on every refresh, not from a fixed list.
  - **Kinds that stay at full scale** (they follow from what the columns mean): the same thing in two columns (output type Code 105 = Maintenance, 104 = Unknown, 106 = Upgradation; fund component "Tied Grant" = tied/untied "Tied"; "Own Funds" as fund component and as scheme; a column family that goes blank together); a name that holds only one child (Theme 3 = Women and child development); two names where one always sits inside the other (A5 above).
  - **Kinds that go away at full scale:** a place that is the only one of its kind in the data. In the Odisha sample 15 such groups (Chikilli GP = Khallikote block; Dutimendi GP = Khajuripada block = Kandhamal district), because most sampled blocks have one GP.
  - **Kind that appears at full scale:** chance matches in small slices, such as a scheme and a sector covering the same 12 activities inside one GP.
  - **The merged card uses the plain word** (Maintenance works, not Code 105; Kalimela GP, not "Kalimela GP and remote GPs"). Every merged name is kept in the name index so search still finds the card.
  - **Status:** Agreed (operator, 2026-12-09). Size in the sample: about 3,000 findings, 4%.

### A6. Findings that compare across measures: keep them apart

- **What:** findings whose compared group is the list of measures ("for 20 of 22 measures, X is top").
- **Why:** they are 25% of the Odisha full list (29,520). About 19,900 name the same few sparse measures as the exception every time and say little. Every two-filter finding in the run is of this kind.
- **Status:** Open. In the Odisha counts for parts B and C they were left out.
- **Decided 2026-12-09, to revisit only if needed:** they go into the name index and the cards like any other finding. Most of their noise came from blank measures named as the odd one out, which Part 0.3 (kind 2) removes. For "drinking water in Kalimela" the 9 best findings were all of this kind.

### A7. Notes for whoever runs the mining

- The Odisha full run took 2 h 18 min on 6 workers and about 4 GB of memory. It was short of free memory, not time: close other programs first.
- The "dropped" number in the run log adds up each worker's own drops, so it counts some findings more than once. Odisha's log said 156,595 dropped; the real figure was 111,662.
- Do not compare two findings files byte for byte. Scores are rounded when saved and the two filters of a slice are written in no fixed order. Compare the findings as a set.

### A8. Let "holds most of it" run on a split into two groups

- **The problem:** every test refuses a split with fewer than 3 groups ("top two" needs 4). The split is skipped without any message.
- **What it hides (Odisha):**
  - Themes 1, 4, 5 and 8 each hold only 2 sectors, and Theme 3 holds 1. So "which sector leads inside this theme" can never be found for 5 of the 7 themes.
  - Public Works vs Beneficiary-oriented, and Costed vs Costless, always have exactly 2 values. They are tried as splits and give nothing every time.
- **What:** in the "holds most of it" test (`evaluate_attribution`) only, lower the minimum number of groups from 3 to 2. Its two thresholds stay as they are: more than half the total, and at least twice the next group. With two groups that means two-thirds or more.
- **Not a new pattern.** It is one line in one of the existing 11 tests. The other tests keep their minimums, because "top one", "top two", "bottom one" and "spread evenly" mean nothing with two groups. (Only 6 of the 11 run on the Odisha activities table. The other 5 are for time series.)
- **What it would find (checked on Odisha data, not mined yet):**
  - Inside Theme 4, Drinking water holds most of it on 20 of 21 measures (77% to 100%). The one exception is expected beneficiaries, where Water Conservation holds 69.5%. That one finding covers four claims in Report 2: Drinking water's share of activities, of photo evidence and of abandoned money, and Water Conservation's lead on beneficiaries.
  - Inside Drinking water, Public Works holds most of it on every money, count and status measure (99.5% to 100%).
- **Known side effects:**
  - "Public Works holds most of it" will be true in almost every slice (9,418 of 12,704 activities). Correct but repetitive.
  - Costed vs Costless would say "costed work holds all the money". Odisha already switches that split off for money and evidence measures (`excluded_pairs` in `phase2_engine.py`). Check the same on other deployments.
  - Spent minus planned still gives wrong answers in two-group splits until A2 is fixed.
  - A split with one group (Theme 3) stays skipped. That is right: there is nothing to compare.
- **Needs a full re-mine.** A finding compares a whole set of similar slices, for example Theme 4 (2 sectors) beside Theme 6 (8 sectors). If one member's result changes, the whole set's rule and exceptions can change. A partial run would need new code to pick out those sets and merge them back, which is more work and risk than re-running.
- **Odisha cost:** about 2 h 20 min of mining (last run: 2 h 18 min, 6 workers, about 4 GB), plus about 20 minutes before and 20 to 30 minutes after to count. No paid calls.
- **First step:** a count-only run, full list kept local as in A1. Count the new findings, how many are only "Public Works holds most of it", and whether the Theme 4 finding with the beneficiaries exception comes out.
- **Where:**

| Folder | Line with the 3-group minimum in `evaluate_attribution` |
|---|---|
| `Odisha_PRDW` | `Insights/src/phase4a_engine.py:453` |
| `Decision_Aid_Master` | `Engine/discover/src/phase4a_engine.py:266` |
| `AB_UP_insights`, `Decision_Aids_Template`, `MoRD_Decision_Aids` | `Metainsights_anomalies/src/phase4a_engine.py:353` |
| `Hypothsaes/AP_RTGS_Agri` | `Metainsights_anomalies/src/phase4a_engine.py:582` |

- **Status:** Agreed (operator, 2026-12-09). Not built. The re-mine is deferred: "let's do it later". No brief written yet.

### A9. One-off "who is largest" facts are not mined

- **What the mining does:** it only states a rule that holds across most of a set of similar slices, with the exceptions. It works out "who leads this one slice" millions of times along the way but never saves it.
- **Two filters stop a one-off fact:**
  1. The "top one" test asks for a clear winner: at least 1.49 times the runner-up, and well above the rest. Bandhpali's 214 Drinking-water activities against Kalimela's 166 is 1.29 times, so it fails. 2024-25 spending (1.12 times) and Kalimela's 50 ongoing works (1.19 times) fail too.
  2. A winner that passes is kept only if the same winner holds in more than half of the similar slices. Kalimela's planned cost in Drinking water (Rs 3.74 crore, 2.26 times the next) passes the test. But across the 30 sectors, 15 have no clear leader and Kalimela leads 2, so the whole set is dropped (`phase2_engine.py:1425`). It survives in one narrower form: inside Drinking water, Kalimela leads 3 of 4 "work is for" groups (score 0.123, outside the kept 5,000).
- **Decided:** do not change the mining's tests for this. Plain facts (largest, how many, which year) come from a separate step that runs with the mining (Part E). No clear-winner bar, exact numbers.
- **Status:** Agreed (operator, 2026-12-09): built during the mining, not at question time. See Part E.

### A10. Records with a blank value never form a group

- **What happens:** before a split, records with a blank value are left out. So a "nothing recorded" group can never appear in a finding.
- **Example (Odisha):** 841 Drinking-water rows have no sanctioning authority recorded. They account for Rs -9.35 crore, 87.5% of Drinking water's spending-against-plan gap. No finding can say so.
- **Status:** Open for the mining. Part E keeps blanks as their own "not recorded" group in its plain facts (E3), and the model decides whether to mention them (operator, 2026-12-09).
- **Settled later on 2026-12-09 by Part 0.3:** each column's blank is declared. Kind 3 ("missing, worth mining") becomes a named group that the mining uses like any other, so "841 Drinking-water rows with no sanction record" can be found.

---

## Part B — New offline step: one file per name

Built once per data refresh, after the mining.

### B1. File each finding under every name it speaks about

Each name gets three drawers:

| Drawer | What goes in |
|---|---|
| Odd one out | findings where this name is the exception to a rule |
| Inside | findings whose slice is exactly this name |
| Named top or bottom | findings where this name is the highest or lowest value |

The same file holds the name's overview sheet (B3) and its breakdowns. The whole table gets a file too.

- **Status:** Proposed.
- **Update 2026-12-09:** the drawers are built as the name index in C2. A name's role in a finding is one of: slice (Inside), leader (Named top or bottom), odd one out. A fourth role, "one of the many that follow the rule", is never filed: it says nothing about the name. Fake odd ones out (A3, places with no rows in the slice) are never filed. At 8,000 GPs filing ahead is required, not optional: the findings are too many to search whole at question time. **Agreed (operator, 2026-12-09).**

### B2. Group repeats into facts (code only, no model)

- **Why repeats exist:** related measures move together, so one pattern appears once per measure. Slices nest, so the whole table and a slice holding 95% of it give near-copies.
- **Key, odd-one-out drawer:** the split, the rule, and what this name does instead.
- **Key, inside drawer:** the split and the rule.
- **Ignored in both:** which measure, which slice, which kind of pattern.
- Findings with the same key become one fact. The fact keeps the list of measures and slices it holds for, and its strongest count ("18 of 20").
- One finding speaks for the fact: the widest slice first, then a fixed order of measures set by the deployment.
- **Example (Odisha):** Kalimela is the odd one out in 22 whole-table findings. They are 3 facts. One of them: "Output type: in most GPs the top two are Code 101 and 105; in Kalimela, 101 and 104. Holds for 10 measures."
- **Sizes (Odisha sample):**

| File | Odd one out: findings → facts | Inside: findings → facts |
|---|---|---|
| A GP (middle one) | 642 → 55 | 88 → 13 |
| A district (middle one) | 1,366 → 123 | 179 → 20 |
| A year (middle one) | 1,579 → 138 | 730 → 46 |
| Scheme XV Finance Commission | 36 → 3 | 1,130 → 58 |
| Sector Drinking water | 31 → 6 | 994 → 39 |
| Whole table | – | 2,045 → 334 |

  Largest file: 85 lines for any GP, 160 for any district, about 220 for any year or theme.
- **Two choices still open:** group across all measures (counted above) or only within a family of measures; and whether "top is A" and "top two are A and B" merge.
- **Not yet grouped:** the "named top or bottom" drawer.
- **Status:** Measured. Proposed.
- **The card, worked through 2026-12-09 (code only, no model).** The operator's worry was losing nuance. Grouping loses nothing if a card may never drop a line that holds an odd one out. Rules:
  1. Headline from the slice with the most rows, naming that slice ("for all work: 20 of 20 GPs").
  2. One line listing the slices where the rule holds with no odd one out. This is the evidence the pattern is solid.
  3. One line per narrower slice with odd ones out: "does X instead" first, then "a different kind of pattern"; lines with only "no clear leader" folded into one.
  4. Fake odd ones out (A3) removed and the counts redone ("14 of 14", not "14 of 20").
  5. Code checks that every real odd one out in the source findings is on the card; otherwise the card is refused.
  6. When filing by name, code counts how many slices or cards each name is the odd one out in ("Bheden differs in 5 slices").
- **Worked example (Odisha):** tied grants, Drinking water and Sanitation are the top two sectors GP by GP. 25 findings became 1 card. Maintenance and Code 105 merged (A5). 31 of the 46 odd ones out in the originals were fake; five slices that looked weak (12 to 15 of 20) were in fact perfect. All 15 real odd ones out kept. Laid side by side, the card shows Bheden going its own way in 5 slices (Roads in recent and approved work; Education in maintenance and uncategorised assets), which no single finding says.
- **Left out of the first version:** a "not found in" line (slices where the story is missing). In the example almost every entry was either hidden by the A3 fault (no CSC, no Panchayat Bhawan, Far GPs) or expected (asset types tied to a sector).
- **Why code and not the model:** a fixed-size list sent to the model fills with copies; counting and matching slices is where models slip (Report 2's 18-of-20 slip); the grouping would differ every run and be paid for every question. The model still decides what matters for the question.
- **Status of the card rules:** Agreed (operator, 2026-12-09): code-only cards that keep every real odd one out, checked by code. **Loose grouping** (operator, same day): findings with the same split, compared group and leaders join one card whatever their odd ones out; each different set of odd ones out becomes a line naming its slice. Chosen over strict (identical odd ones out only), which gave 8 cards for the tied-grant story instead of 1 and scattered Bheden's repeated difference across 4 cards.
- **Decided 2026-12-09, to revisit only if needed (operator: "we are overthinking consolidation — make a decision and revisit later"):**
  - Measures are grouped **within families** (money, counts, progress), not across all measures, so near-copy measures do not make a story look stronger than it is.
  - "Top is A" and "top two are A and B" for the same split and compared group are **separate lines on one card**, not merged into one statement.

### B3. An overview sheet for every name, not only places

- **What:** a short sheet of key figures for each name. The report opens with one overview paragraph built from it.
- **Odisha's six families of names:** Place; Money source; Kind of work; Stage of work; Year; Kind of GP.
- **Odisha's eight core figures, for any name:** size and share; planned cost and share; sanctioned and number approved; spent and spent as a share of planned; standing among its own kind; reach (how many GPs); state of works (completed, ongoing, abandoned); the by-year list.
- **Status:** Agreed in direction (the overview paragraph and the families were the operator's idea). The exact figures are a draft. Odisha has sheets for places only today.
- **How it is built:** Part E. The eight core figures above are folded into E3's list of fact types.

### B4. One plain line per fact, with its figure

- **What:** each fact is written from a template as one short sentence. The figure comes from the stored breakdown, never from the model.
- **Why (Odisha):** only 513 of 2,886 exceptions in the live store say what the name does instead. The rest say only "different pattern".
- **Status:** Open (wording not settled).

### B5. Storage at full scale

- Files are text, fetched by name. They need no fingerprints.
- Fingerprints are kept for the **list of names** only, so loose words can be matched to a name.
- If breakdowns are still fingerprinted, fingerprint each kind of record once (Odisha: 343 kinds for a GP), not once per GP.
- **Status:** Proposed.

---

## Part C — Question time

### C1. Read every name and measure in the question

- Today the reader pulls out a place and a measure only. It must also read schemes, sectors, themes, years, stages and kinds of GP.
- Code matches against the name list. One small model call handles loose words ("toilets" → Sanitation) by choosing from that list.
- **Status:** Agreed in direction.
- **Worked out 2026-12-09. All points below agreed by the operator the same day:**
  - **A name's kind is the column it comes from.** "Kalimela" is in the GP column and the block column, so it is both. Nobody decides it; it updates with the data.
  - **The model only pulls the words out of the question.** Code turns them into exact names through the aliases table (C2), so the model cannot invent a name.
  - **An exact match wins.** "Drinking water" is exactly a sector, so the two asset types that contain the words are not offered. Only when nothing matches exactly do partial matches become choices.
  - **A real clash gets a follow-up question to the user** ("Kalimela: the GP or the block?") (operator, 2026-12-09). A clash is real only when the two names cover different rows. Names with the same rows are already merged (A5), and wrong-column values are cleaned (0.1), so the user is never asked "Kalyansinghpur: the GP or the sanctioning authority?".
  - **At full scale, clashes also happen inside one kind**: two GPs with the same name in different blocks. The follow-up then offers the parents ("Kalimela in Kalimela block, Malkangiri, or in X block?"). The index already stores parents.
  - **Per deployment, a short setup file:** which columns are names and the plain word for each kind (used in follow-up questions); words for kinds ("panchayat" → GP; "focus area" → sector); phrases for values nobody types (has a CSC = Yes → "GPs with a CSC"; remoteness = Far → "remote GPs", since a bare "far" also appears in "so far"). Odisha needs about 25 columns and 30 phrases.

### C2. Fetch by name, not by wording

- Pull the file of each name in the question. If no name is given, pull the whole-table file.
- **Why (Odisha):** "Compare Kalimela and Bheden" got 1 record about either place out of 18. Every place is an odd one out in some finding, but the judge was shown almost none of them (Kalimela: 0 of 17).
- **Status:** Agreed in direction.
- **How: a name index, like the index of a book (agreed 2026-12-09).** Four tables in DuckDB:

| Table | One row per | Holds |
|---|---|---|
| `names` | name | kind (column), exact value, parent block and district |
| `aliases` | word a person might type | which name it points to: plain words, codes, typos, phrases, merged same-row names |
| `findings` (later: cards) | finding | pattern, split, measure, compared group, "holds in n of m", slice size, score, the full finding |
| `mentions` | name in a finding | which name, which finding, its role (slice, leader, odd one out, measure) and, for an odd one out, what it does instead |

  `mentions` is stored sorted by name, so a look-up reads only the rows of the names asked about. The "one of many that follow" role and fake odd ones out (A3) are never written.
- **One question, in steps:** the model pulls out the words; `aliases` gives exact names (or a follow-up question, C1); one query returns the findings where the names appear, in levels: both names are the slice; one is the slice and the other leads or is the odd one out; the rest. Within a level, smaller and closer slices first; the score only breaks ties. A fixed number of cards (about 40) goes on, with the name's plain facts (Part E).
- **Order by role, not score:** for "drinking water in Kalimela", the best 9 findings (both names are the slice) score 0.004 to 0.018, near the bottom of the whole list, and none is in the kept 5,000. A plain name search finds 227 findings, the top ones useless: Kalimela is just one of 20 GPs that follow.
- **If too little is found, widen in steps:** inside the place about any sector; the same sector in the place's block; the sector statewide. Record how far it widened. The report uses the wider findings quietly, with no "nothing specific was found" line (operator, 2026-12-09).
- **Status of the index, the roles indexed, the order by role, the card count and the widening steps:** Agreed (operator, 2026-12-09).
- **Measured on the Odisha full list (prototype, 2026-12-09, scratch only, nothing in the repo):** built in 9 seconds; 211 names, 102,423 findings (14,239 known-false "spread evenly" left out), 684,172 mentions; 46 MB. "Drinking water in Kalimela": 16 ms, 76 findings (18 at the top level, all in GP/block twin pairs that A5 merges).
- **At 8,000 GPs (estimate, not measured):** about 8,600 names, perhaps 3 million findings and 20 million mentions, 1 to 2 GB, mostly the finding bodies (these can sit in a separate file). A question still reads only its own names' rows, so it stays in tens of milliseconds. No search engine or vector store needed.
- **Revised 2026-12-09 after the WP-D20 test (operator):** the model no longer reads cards. Each name's findings are grouped into **fact lines** (B1's drawer key: what the findings say about that name). At question time: clean the lines (merge copies, drop "no clear leader" and lines on fewer than 30 of the name's activities); score each by the engine's own `conciseness × impact` (conciseness recomputed after cleaning); choose **60** as InsightPilot does (section 5.3: redundancy removal, then the MetaInsight score with its overlap penalty; cross lines first for two names); add the **whole plain-fact sheet** of each name; the model picks **25**; code adds detail and rupee figures; the writer writes. **No embedding step:** tested on the WP-D20 lines, embedding relevance followed theme wording whatever the question asked. Measured: a top-60 by score keeps 201 of the 210 broadest "does X instead" lines; what it cuts is mostly "inside" facts, which Part E's make-up facts (E3, type 3) carry with figures.
- **Questions that name nothing** are the one case the index cannot serve. Many seem to but do not: a measure ("where is spending lowest?") or a kind ("which schemes…?") is in the index and is looked up as usual. **When a question truly names nothing, the answer is Discover's top 20 findings** (operator, 2026-12-09).
  - **Condition:** the top 20 must be rebuilt from the cleaned findings (Part 0, A2, A3, B2). Today's Discover list (`global_feed.json`, 46 items from the kept 5,000) has 4 known-false "spread evenly" findings on spending against plan or sanction in its top 20, including number 1. Number 11 ("lowest" on spending against plan) may be hit by the same negative-number fault, and number 16 is on expected beneficiaries, which Part 0.3 now leaves out where it does not apply.
  - The score favours findings about large slices, which suits a question about everything.

### C3. Narrow by code, only on what the question names

| The question names | Code keeps |
|---|---|
| a measure | lines on that measure |
| two names | lines where both appear |
| a comparison | the two files paired line by line |

Two-name questions are served by findings inside one name that speak about the other. There are no ordinary findings inside the pair itself.

- **Status:** Proposed.

### C4. Model round 1: pick and merge

- The model sees the overview sheet and the fact lines. It returns about a dozen points and says which lines each rests on.
- **Not tested:** whether a model picks well from 100 to 200 lines. A mid-size model may need the list split by family of measures.
- **Status:** Proposed.

### C5. Code pulls the full records; model round 2 writes

- Overview paragraph first, then the points. Code checks every figure, as today.
- **Status:** Proposed.
- **Added 2026-12-09, decided, to revisit only if needed: code also checks the slice.** Each sentence must name the slice of the card line it cites ("in Kalimela block", "in uncategorised assets"). This matters more because widening is quiet (C2): without it a block-level fact can be written as if it were about the GP, as Report 2 did with its 18-of-20.

### C6. Taken out

- The fingerprint search over findings and breakdowns.
- The shared pool of 100, the two score thresholds and the boosts.

---

## Part D — A finding's figures reach the writer

This works in today's system and carries over into the redesign (it is how B4's "figure from the stored breakdown" gets to the writer).

**Today, in Odisha:**
- Since WP-D18 each finding in the store carries a block of figures: the slice's total, and its top 5 and bottom 2 groups with their shares. Example, "Drinking water and Sanitation lead tied grants": "Sanitation Rs 8.82 crore, 50.0%; Drinking water Rs 8.39 crore, 47.6%; …".
- The writer is sent only `[id] sentence` (`DiscoverChat/writer.py:239-258`). The figures are read only by a check on the search text (`DiscoverChat/gates.py:1574`). The store's own note says "read by nothing yet".
- Of the 4,404 store records, 4,104 "across slices" findings have figures. The 195 "across measures" findings and the 105 time-pattern findings from the monthly spending table have none.
- Figures are added when the store is built, not during mining. The local full list has none.

### D1. Figures for the "across measures" findings

- **What:** for a finding like "Drinking water holds most of it on 20 of 21 measures", give the leader's share on each measure, one line per measure. Example for Theme 4: "Drinking water: 87.7% of activities, 95.8% of general spending, 91.6% of abandoned money … Water Conservation: 69.5% of expected beneficiaries."
- **Why:** A8's two-group findings are of this kind. Without this they reach the writer with no numbers.
- **Search text:** leave it unchanged for these records and add the figures to the stored record only. Changing the "Highest / Lowest" line would mean re-embedding them and re-running the gate.
- **Status:** Agreed (operator, 2026-12-09: "Let's only do 195"). Not built.

### D2. A plain label on every figures block

- **The risk:** the figures are totals for the whole slice, not for each member of the pattern. For "Drinking water and Sanitation lead tied grants in 18 of 20 GPs", the figures are for all 20 GPs together. A writer could say "Bheden had Rs 8.39 crore on Drinking water", which is wrong. A mid-size model is more likely to slip.
- **What:** write the label from the finding's own fields, one form per kind of finding:
  - across slices: "Figures for all Theme 6 activities together, split by sector. Not figures for each GP."
  - across measures: "Drinking water's share of Theme 4 on each measure."
  - whole table: say "the whole 20-GP sample", so a sample-wide total is not presented as "in these 5 districts".
- **No code guard is possible.** The number check would pass "Bheden had Rs 8.39 crore [id]", because 8.39 is in that finding's figures. Knowing which place a sentence attaches a number to is too fragile for code. The verifier is the only guard; its prompt already fails "a figure attached to the wrong group", but only if it sees the label.
- **Status:** Agreed. Not built.

### D3. The writer, the number check and the verifier see the same figures

Two of these would break answers if missed:
1. **Number check.** A number in the prose passes only if it is in the stored sentence of the finding cited beside it (`DiscoverChat/checks.py:391`, `:430`). Figures are outside the sentence, so every quoted figure would fail and the answer would fall back. Let the check accept a cited finding's figures, as it already does for breakdown records (`checks.py:133-143`, rule D6.1).
2. **Verifier.** It gets its own view of each finding (`DiscoverChat/verifier.py:70`): sentence, table, slice, names. Give it the figures with the same label.

- **Status:** Agreed. Not built.

### D4. Negative figures carry their direction in words

- **What:** write spent-minus-planned figures as "Rs 10.69 crore below plan" in the block, not "Rs -10.69 crore", as WP-D13 Fix 1 already does for breakdown records.
- **Why:** the direction check covers only breakdown records and the overview sheet's below-plan line (`checks.py:686`).
- **Status:** Agreed. Not built.

### D5. Figures go to the writer only

- **What:** the step that picks findings does not get the figures. Only the findings handed to the writer do.
- **Why:** each block adds about 8 lines. That is fine for the 15 to 30 findings a writer gets. Under C4, where the model picks from 100 to 200 lines per name, it would make the list several times longer.
- **Status:** Agreed (operator, 2026-12-09).

### D6. Known gaps, accepted

- **Exception places have no figures.** The block holds the whole slice's top 5 and bottom 2 only, so "Khordha pairs Drinking water with Roads" has no Khordha figure. The writer can name the exception but not give its figure. The writer prompt should say not to look for one.
- **Repeated blocks.** Many findings share one slice, split and measure, so their blocks are identical. Showing each block once saves space but adds code. Left out at first.

### D7. Build order and test

1. D1, figures for the 195 "across measures" findings.
2. D2, the plain label.
3. D3, the same view for the writer, the number check and the verifier.
4. D4, direction in words.
5. Run the held questions. Look specifically for figures put on the wrong place.

- **Status:** Agreed. Nothing built yet (operator, 2026-12-09: "let's not build anything yet").

---

## Part E — Basic insights: plain facts, worked out with the mining

Written as a package that any deployment can use with its own settings and no code changes.

### E0. Why

- **Report 2 showed the gap.** 15 of its 17 claims were plain description: totals, shares, who is largest, how many are ongoing, how many rows are blank. All were correct against the activities table. None were mined.
- **The mining is built not to produce them.** Its tests fire only when something stands out (a clear winner, a shape) and when most similar slices agree (A9). Run through the engine's own tests, only 2 of Report 2's 15 missing claims would pass: Kalimela's planned cost in Drinking water ("top one") and Kalimela's gap against plan ("bottom one"). Bandhpali's 214 activities, 2024-25 as the largest year and Kalimela's 50 ongoing works all fail the clear-winner bar.
- **The paper names this kind.** InsightPilot (`handoffs/InsightPilot.pdf`), page 3, section 3 "Data Insight": insights are either **basic** ("directly derived from data") or **compound** ("build upon other insights"; a meta-insight is one kind). Page 4, section 5.1: the "Understand" action makes basic insights (QuickInsight). Page 6, Figure 3: a finding labelled "Basic Insight". This engine keeps only compound ones (meta-insights).
- **Definition used here:** a *plain fact* is any figure from the recipe in E3. A *basic insight* is a plain fact that also passes one of the engine's existing "stands out" tests. One computation, two uses: the overview paragraph uses plain facts; "what stands out" uses basic insights plus the mined findings. There is no second analysis.

### E1. Runs as part of the mining

- **What:** a "describe" step that runs in the same run as the mining and writes its own file next to the findings: one sheet of plain facts per name, plus the whole table.
- **Replaces** the place-only overview sheets builder (`Insights/src/phase5g_profile_sheets.py`). That builder is 2,042 lines with Odisha column names written into the code (`gp_name`, `total_cost`, `fund_tied_total` …), so no other deployment can use it as it is.
- **Test of the new step:** run it on Odisha places and check that it gives the same figures as today's sheets.
- **Status:** Agreed (operator, 2026-12-09: "pre-build at the same time as mining"). Not built.

### E2. Step 1: every column gets a role (set per deployment)

About half of this is already set in each view's engine settings (`ViewConfig` in `phase2_engine.py`) and in the wording file (`insight_prose_config.py`). Five things are new.

| Role | Set today? | Odisha (activities) | AB/UP (hospital claims) |
|---|---|---|---|
| Groupings | Yes (`dimensions`) | 23 columns | 13 columns |
| Time | Yes (`temporal_dimensions`) | fiscal year (set as a grouping) | month, quarter, year |
| Measures and how they add up | Yes (`measures`, sum or avg) | all sum | some **avg**: length of stay, turnaround days |
| Units and money basis | Yes, in the wording file | "rupees, PLANNED basis" | not written yet |
| **Ladders** (parent → child) | **No** | district → block → GP; theme → sector | division → district; hospital type → sub-type |
| **Stages, in order** | **No** | approved → ongoing → completed / abandoned | two stage columns: pre-authorisation, claim status |
| **Measure kind** (count, money, people, gap, yes/no, average) | **No** | all but average | count, money, yes/no, average |
| **Money chain** | **No** | planned → sanctioned → spent | claimed → approved → paid |
| **Main measures** for the opening | Partly (`impact_measures`) | activities, planned cost | case count, … |

Ladders give every slice a **parent** and **siblings**: Drinking water's parent is Theme 4; its siblings are the other sectors.

### E3. Step 2: one fixed recipe, run on every name

| # | Fact type | What it works out | Report 2 example |
|---|---|---|---|
| 1 | Size | count and main money totals | 1,381 activities, Rs 17.40 crore planned |
| 2 | Share of parent | slice ÷ parent, on each main measure | 87.7% of Theme 4 activities, 95.8% of general spending |
| 3 | Make-up | for each grouping: the largest group and its share | Public Works 99.5% |
| 4 | Largest / smallest member | top and bottom one level down the ladder | Bandhpali most activities; Kalimela largest planned cost |
| 5 | Over time | by year: largest, first against last | six years, 2024-25 largest at Rs 1.52 crore |
| 6 | Stage funnel | counts by stage, in stage order | 546 ongoing, 2 completed, Rs 1.02 crore abandoned |
| 7 | Gaps | total gap, and who adds most to it, by sign | Rs 10.69 crore below plan; Kalimela 3.13 below |
| 8 | Blanks | rows with a blank key field, as their own group | 841 rows with no authority hold 87.5% of the gap |
| 9 | Mismatch | measures where the slice's share is furthest from its share of the count | Water Conservation: 12.3% of activities, 69.5% of expected beneficiaries |

Rules that make it work on any data:
- **No "stands out" test and no 3-group minimum.** This is description. A two-group split such as Theme 4 is fine.
- **Blanks are a group** ("not recorded"), not dropped.
- **Gaps are read by sign.** Total and largest contributors, written as "below plan" in words (as in D4). Never "spread evenly". This sidesteps the A2 fault.
- **A size floor** (suggested: 30 rows) on facts 3 and 4, set per deployment, never in code.
- **A fact type with no matching role is skipped.** No ladder below the slice: no fact 4. No stage column: no fact 6.

### E4. Each fact has the paper's shape

Each fact is stored as: slice, split, measure, fact type, figures. That is the paper's form on page 3 (query, type, property), with types such as SHARE, MAKE-UP, FUNNEL, BLANKS. A fact that also passes an existing test ("top one", "bottom one", "holds most of it" …) is marked as a basic insight. No new test is written.

### E5. The model picks; code guards the numbers

- **What:** code works out every fact for a name. The model chooses which go into the overview paragraph and the report. The number check accepts a figure only if it is in a fact the sentence cites (same rule as D3).
- **Blanks (fact 8):** always worked out; the model decides whether to mention them.
- **Status:** Agreed (operator, 2026-12-09: "model picks"; blanks: "let the model decide").

### E6. Editing it for a new deployment

One block added to each view's settings. No change to the recipe code. Odisha's activities view would read:

```python
describe = DescribeConfig(
    count_measure = "n_activities",
    main_measures = ["n_activities", "total_cost", "total_expenditure"],
    ladders       = [["district_name", "block_name", "gp_name"],
                     ["theme", "focus_area_name"]],
    time          = "fiscal_year",
    stages        = {"status_label": ["UNDER APPROVAL", "Activity Approved",
                                      "WORK ONGOING", "WORK COMPLETED",
                                      "WORK ABANDONED"]},
    money_chain   = ["total_cost", "fund_sanctioned_total", "total_expenditure"],
    kinds         = {"beneficiaries_expected": "people",
                     "overspend_vs_plan": "gap",
                     "is_completed": "yes_no", ...},
    min_rows      = 30,
)
```

AB/UP would set `case_count`, the ladder division → district, two stage columns, the chain `amount_claimed → amount_approved → amount_paid`, and mark `length_of_stay` and `settlement_tat_days` as averages.

Code can suggest most of the block for a person to confirm:

| Code can guess from the data | A person must set |
|---|---|
| Kind: a 0/1 column is yes/no; a column with negatives is a gap | Stage order (data cannot say what comes first) |
| Ladders: each district sits under exactly one division | Money chain order (planned before spent) |
| Blanks | What one row means (the count measure) |

### E7. Traps when moving to another deployment

1. **Averages cannot be shares.** "Length of stay is 12% of the division's" means nothing. Facts 2 and 9 need another form for averages, or leave them out (open, E9).
2. **What one row means.** In Odisha's activities table a row is an activity. In its monthly table (view 2) a row is a GP-month, so "count" is months, not works. The count measure is set per view, never guessed.
3. **Gaps may not be stored.** Odisha stores spent minus planned. AB/UP does not; the recipe works gaps out from the money chain (claimed minus paid).
4. **More than one time grain.** AB/UP has month, quarter and year. The opening uses one (suggested: year).
5. **Sample-sized settings.** A floor of 30 rows suits 20 GPs, not a whole state. Like the engine's floors, it lives in the settings.

### E8. How it touches the rest of this list

| Item | Effect |
|---|---|
| A8 (two-group "holds most of it") | Overlaps. Fact 2 gives Drinking water's share of Theme 4 without re-mining. A8 still gives the rule across themes and its exception (beneficiaries). Whether A8 is still needed is open. |
| A9 (one-off "largest") | Settled by facts 4 and 5. |
| A10 (blank groups) | Settled for plain facts by fact 8. Still open for the mining. |
| B1 (files per name) | Each name's file holds its plain-fact sheet. |
| B3 (overview sheet for every name) | Built by this step. |
| D (figures to the writer) | Plain facts carry their own figures, so D's label rule (D2) applies to them too. |

### E9. Still open in Part E

1. **Fact 9 (mismatch).** It compares a slice with its parent. The operator turned down a "how different from the whole" score for breakdowns on 2026-12-08 ("wouldn't the mined patterns have found them all? why are we re-doing structured analysis?"; see "Decided: not changing"). Fact 9 is narrower (one slice: share of the count against share of another measure) and was not ruled on. Keep or drop.
2. **Averages.** Compare a slice's average with its parent's (4.1 days against 3.6), or leave averages out of the opening.
3. **Two-name slices.** Pre-build plain facts for every two-filter slice the mining visits, or only for single names.
4. **The exact list of fact types** for Odisha, and which are always worked out.
5. **The Odisha settings block** (E6) needs the operator's check, above all the stage order.

- **Status of Part E:** Agreed in direction. Nothing built.

---

## Decided: not changing

| Item | Decision | Why |
|---|---|---|
| The "more than half" rule for forming a rule | No change | The trouble it caused was tiny sectors and schemes in the sample. Full data fixes it. |
| A second "how unusual" score computed at question time | Not added | Operator: the mined patterns already carry this. No second analysis. |
| Arithmetic at question time | ~~Only subtraction, for comparisons~~ **Changed 2026-12-09:** for comparisons the writer calls a calculator tool. The model chooses what to compare; code does the arithmetic, only on figures handed to the writer, and the number check accepts the results | Code still guards numbers; the model does not compute. Operator: "the model should get descriptive stats and then tool call a calculator and do its own comparison". |
| ~~Loose spelling of place names~~ | ~~Parked by the operator~~ **Reversed 2026-12-09:** now Part 0.1 | Was: "Don't over engineer… deal with that later." |
| Three-filter slices | Not pursued | About 16 million look-ups and 20 hours in Odisha. |
| A 12th pattern for two-group splits | Not added | A8 changes the minimum of the existing "holds most of it" test instead. |
| The other tests' minimum of 3 groups | No change | "Top one", "top two", "bottom one" and "spread evenly" mean nothing with two groups. |
| A partial re-mine of only the two-group splits | Not pursued | Needs new code to pick out and merge back whole sets of slices. A full re-mine is simpler. |
| Figures for the 105 time-pattern findings | Not now | Operator chose the 195 "across measures" findings only (2026-12-09). These need month-by-month figures, a different shape. |

## What each deployment must set for itself

1. Its slice kinds, and the families they fall into.
2. Which kinds nest (in Odisha: GP inside block inside district).
3. Its measures, the families of measures, and the fixed order used to pick the lead measure in B2.
4. Which measures can be negative (A2).
5. Which slice kinds get the count floor, and the count (A4).
6. Its core overview figures (B3).
7. Where the full list of findings is kept (A1).
8. Which slice kinds have only two values, and which measure-and-split pairs are true by construction and must stay switched off (A8; in Odisha, money against Costed/Costless).
9. The wording of the figures label for each kind of finding (D2).
10. The plain-facts settings block for each view (E6): count measure, main measures, ladders, time, stages in order, money chain, measure kinds, size floor.
11. The name map (0.1): typos, junk, wrong-column values, code labels, plain words.
12. A blank rule for every column with blanks (0.3): kind 1 with its value, kind 2 with where the field applies, or kind 3 with its plain label; and which columns go blank together.
13. The name-matching setup (C1): which columns are names, the plain word for each kind, words for kinds, phrases for values nobody types.

## Checks to run on a deployment before changing anything

All are read-only counts.

1. **The cut.** How many findings does the mining find, and how many are kept? What is the smallest slice among the kept ones?
2. **Spread evenly.** Is any measure negative in total? How many "spread evenly" findings sit on such measures, in the mined file and in the live store?
3. **No-data members.** How many findings have only no-data members as exceptions?
4. **The floor.** For each slice kind, how many names fall under it?
5. **Disguised repeats.** Build the "implies" table. What share of two-filter slices does it catch?
6. **File sizes.** For a few names of each kind, how many findings and how many facts after grouping?
7. **Two-group splits.** Which slice kinds, and which slices of nested kinds (like sectors inside a theme), have only two groups? These are what A8 would open up.
8. **Figures.** Does the deployment's chat send any figures with a finding to its writer? (Only `Odisha_PRDW` has `DiscoverChat`; the others were not checked.)
9. **Column roles.** Which ladders, stage columns, averages and money chains does each view have? Is any gap measure stored, or must it be worked out from the chain? (E2, E7)
10. **Blanks and messy names.** For each column: how many blanks, and which labels mean "nothing recorded"? Which columns go blank together? Which look-alike values does a similarity test flag, and which are real typos? Which columns hold only codes? (0.1, 0.3)
11. **Places with no rows counted as odd ones out.** How many findings name a place with no rows in the slice as an exception? (A3)
12. **Same-row slices.** Which one-filter slices have exactly the same rows? (A5)

The Odisha brief for check 1 is `handoffs/WPD19_full_mine.md`. It applies as written only to the newer engine layout (`Odisha_PRDW`, `Decision_Aid_Master`).

## Still open

1. Clean the 1,166 faulty records out of Odisha's live store now, or wait for the rebuild (A2).
2. The count for the floor, and which kinds get it (A4).
3. ~~Whether findings across measures go into the files (A6).~~ Decided 2026-12-09: yes (revisit if needed).
4. ~~Grouping across all measures or within a family; merging "top is A" with "top two are A and B" (B2).~~ Decided 2026-12-09: loose grouping across slices; within families of measures; "top one" and "top two" as separate lines on one card (revisit if needed).
5. The wording of a fact line (B4).
6. Opening the whole-table sheet when a question names only a measure. In Odisha this changes ruling R16.
7. A fixed overview paragraph partly revisits Odisha ruling R19.
8. ~~Questions that name nothing: the whole-table file is too long for one call (334 facts in Odisha).~~ Settled 2026-12-09 (operator): answer with Discover's top 20, rebuilt from cleaned findings (C2).
9. A test of the model's picking on Odisha's 18 held one-place questions, before any build.
10. Which tab answers "rank all the GPs" questions, since Ask already does rankings.
11. When to run A8's count-only re-mine, and its brief (deferred by the operator, 2026-12-09).
12. ~~One-off "who is largest" facts: overview paragraph or mining (A9).~~ Settled 2026-12-09: a plain-facts step run with the mining (Part E).
13. A "nothing recorded" group in the mining (A10). Settled for plain facts (E3, fact 8).
14. **A report quoted a narrower slice as if it were the whole.** Report 2 says "Drinking water and Sanitation lead tied grants in 18 of 20 GPs; Bheden and Karuabahal differ". That finding is only for activities with asset category "Uncategorised". Across all activities the mined finding says 20 of 20, with no exceptions, and it is in the kept 5,000. Nothing checks that a report keeps a finding's slice. **Decided 2026-12-09:** code checks it (C5).
15. Part E's own open points: fact 9 (mismatch), averages, two-name slices, the exact fact list, the Odisha settings block (E9).
16. Whether A8 is still needed once Part E gives two-group shares (E8).
17. ~~Who confirms the name map for a new deployment.~~ Settled 2026-12-09 (operator): code extracts suggestions from the data; a person validates each before it is applied (0.1).
18. ~~Places known by official code rather than name (0.2).~~ Settled 2026-12-09: agreed.
19. How many unknown values stop the run (0.4).
20. ~~When search has to widen (C2), does the report say plainly "nothing specific was found for X in Y; this is true for its block", or use the wider findings quietly?~~ Settled 2026-12-09 (operator): use the wider findings quietly.
21. The mining fix for places with no rows in the slice (A3), with the other mining changes ("mining later", operator, 2026-12-09).

## Already built in Odisha

| Package | What | Commits |
|---|---|---|
| WP-D18 | The search text of each finding starts with a readable sentence and names the highest and lowest group. | `4abb078..cc69020`, pushed |
| WP-D19 | The full mining run, counts only. No code changed. | report not committed |

## Where the Odisha evidence is

| What | Where |
|---|---|
| Full-run brief and report | `handoffs/WPD19_full_mine.md`, `handoffs/WPD19_REPORT.md`, `handoffs/WPD19_full_mine/` |
| The full list of findings | `C:\dev\odisha-d19\local_only\` only. Not in the repo. |
| Held questions and judge picks | `DiscoverChat/experiments/judge_picks.json` |
| Overview sheet rules | `handoffs/PROFILE_SHEET_SPEC.md` |
| Search and consolidation session (2026-12-09, later) | Not saved in the repo. The name-index prototype, the tied-grant card and the counts in 0.1, 0.3, A3 and A5 were run as scratch scripts against `C:\dev\odisha-d19\local_only\view1_full_candidates.json` and the activities table. |
| Report 2 check (2026-12-09) | Not saved as a file. Result: of the report's 17 claims, all figures are correct against the activities table, but only 2 were in the full list (tied grants across GPs, voucher spending across districts), and neither is in the kept 5,000. The rest are two-group shares (A8), one-off "largest" facts (A9), overspend (A2) or a blank-value group (A10). |
