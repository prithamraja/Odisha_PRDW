# Discover and DiscoverChat: changes to carry to every deployment

**As of:** 2026-12-09.
**For:** the operator, and whoever applies these changes to another deployment of the same engine.
**What this is:** the design for how findings are cleaned, mined, described, filed and fetched, with the reason for each change and what each deployment must set for itself. It is not code. The evidence comes from the Odisha PR&DW deployment, whose activities table is a 20-GP sample of 12,704 activities.

## In short

1. **Keep every finding.** The mining kept only its best 5,000. In Odisha that threw away 96% of the 116,662 it found, including everything inside a sector, a scheme, a year or a single place.
2. **Fix three faults that make findings which are not real.** Tests that misread negative totals; members with no rows in a slice counted as the odd one out; blank cells added up as zero. A check after every mining run fails the run if any of them comes back.
3. **Clean names and blanks before mining.** A name map (code suggests, a person validates) and one rule per column for what a blank means. Set per deployment, when the views are defined.
4. **Work out plain facts for every name.** Most of what a report needs is plain description (totals, shares, who is largest, how many are ongoing, where the gap sits). The mining is built not to produce it. A separate step works out nine kinds of fact for every name, from column roles each deployment declares.
5. **Fetch by name, not by wording.** Each name's findings are grouped into fact lines. A name index, like the index of a book, fetches them. No fingerprint search over findings.
6. **At question time:** code chooses 60 lines by the engine's own score, adds the named name's plain facts, a model picks 25, code adds detail and rupee figures, the writer writes, and code checks every number.
7. **The model picks the content; code guards the numbers.** No new score was invented: the ranking reuses the engine's. No model does arithmetic.
8. **Tested on 24 held questions with today's model.** With plain facts, the new search gave the better answer on 10 questions, today's search on 2, and 12 were about equal. Without plain facts it lost, 6 to 10. As run, it costs about twice as much per answer.
9. **Parts 1 and 2 are worth doing on every deployment** even if the rest is never built.
10. **Not built yet:** the engine fixes and the re-mine on the cleaned table. Everything after the mining has so far been tested on the old list with the faults removed after the fact.

## Status words

| Word | Meaning |
|---|---|
| **Built** | In Odisha's repo and live. |
| **Prototype** | Built and checked in a local copy of Odisha. Not in the repo, not live. |
| **Tested** | Run as an experiment with test-only code. |
| **Agreed** | The operator agreed it. Not built. |
| **Default** | The PM's choice, written into a brief or a prototype. The operator has not ruled and may overrule it. |
| **Open** | Not decided. |

## Words used

| Plain word | Meaning, and its name in the code |
|---|---|
| finding | one mined pattern: a MetaInsight candidate (`view*_candidates.json`) |
| name | one value of one column, such as GP = Kalimela or scheme = XV Finance Commission |
| slice | the rows left after one or two filters (`base_subspace`) |
| split | the column a measure is divided by (`breakdown`) |
| compared group | the siblings a rule is tested across (`extending_dimension`) |
| rule | what most members of the group do (`commonness_sets`) |
| odd one out | a member that does not follow the rule (`exceptions`) |
| twins | names whose slices hold exactly the same rows |
| plain fact | one descriptive figure about a name, from the fixed recipe in Part 3 |
| basic insight | a plain fact that also passes one of the engine's existing tests |
| fact line | all the findings that say the same thing about one name, as one sentence |
| name index | the look-up from a name to its fact lines |
| breakdown store | code-computed splits of every total (`decompose_corpus`) |
| place sheet | today's sheet of key figures for a place (`profile_sheets*`) |
| fingerprint | embedding |

## The pipeline at a glance

**Offline, on every data refresh**

| # | Step | Writes | Status |
|---|---|---|---|
| 1 | Clean names and blanks | cleaned tables, a names list, a run report | Prototype |
| 2 | Mine, with the faults fixed and no cut | the full list of findings | Not built. The full list from the unfixed engine: Tested |
| 3 | Tidy and check | repeats merged, every merged name kept as an alias; the run fails on any known fault | Tested as a clean-up after the fact. The engine version is not built |
| 4 | Plain facts | one sheet of facts per name | Prototype |
| 5 | Fact lines | each name's findings grouped into lines | Tested |
| 6 | Name index | names, the words people type, lines, and who appears where | Tested |

**For each question**

| # | Step | Who | Status |
|---|---|---|---|
| 7 | Read the names in the question | model pulls out the words; code matches them | Agreed. Not tested with a model |
| 8 | Fetch the names' lines, clean them, score them, choose 60 | code | Tested |
| 9 | Add each named name's plain facts | code | Tested |
| 10 | Pick 25 lines | model | Tested |
| 11 | Add each picked line's findings and rupee figures | code | Tested |
| 12 | Write the report; a calculator for comparisons | model; code does the arithmetic | Tested |
| 13 | Check every number | code | Built (today's check), extended in the test |

## Where the engine lives

| Folder | Engine path | Notes |
|---|---|---|
| `Odisha_PRDW` | `Insights/src` | Live. The only data with negative totals today. The only one known to have a chat service (`DiscoverChat`); the older copies were not checked for one. |
| `Decision_Aid_Master` | `Engine/discover/src` | The shared engine, with one pack per deployment under `Packs/` (`odisha_prdw`, `ap_rtgs`, `up_pmjay`, `_template`). No chat service was seen in it. |
| `AB_UP_insights`, `Decision_Aids_Template`, `MoRD_Decision_Aids` | `Metainsights_anomalies/src` | Older standalone copies. |
| `Hypothsaes/AP_RTGS_Agri` | `Metainsights_anomalies/src` | Older standalone copy. |

All six carry the same mining tests and the same faults. `Dontuse_Decision_Aids` has the same code and is left out because of its name. Whether each deployment's data triggers each fault was not checked. Which copies get the fixes, and in what order, is Open; the Odisha build brief changes Odisha's copy only.

Lines to find in each copy (checked on 2026-12-09; line numbers will drift):

| Folder | The cut at 5,000 | "Spread evenly" test | 3-group minimum in "holds most of it" |
|---|---|---|---|
| `Odisha_PRDW` | `phase2_engine.py:1769`, inside the miner | `phase4a_engine.py:410` | `phase4a_engine.py:453` |
| `Decision_Aid_Master` | `phase2_engine.py:1494`, inside the miner | `phase4a_engine.py:223` | `phase4a_engine.py:266` |
| the three older copies | `phase5_ranking.py:145`, at ranking | `phase4a_engine.py:310` | `phase4a_engine.py:353` |
| `Hypothsaes/AP_RTGS_Agri` | `phase5_ranking.py:202`, at ranking | `phase4a_engine.py:539` | `phase4a_engine.py:582` |

Where the cut is at ranking, the mined file on disk may already be the full list. That was not checked.

---

## Part 1 — Clean names and blanks

Runs first, on every data refresh. The rules live in the deployment's settings beside its view definitions. Code applies them; nothing is guessed at run time. It writes a cleaned copy of each table with the same rows and the same totals, a names list, and a run report.

**Status:** Prototype for Odisha's activities table (`clean_view.py`, with `cleaning.yaml` and `name_map.yaml`). It also ran on a made-up table with other column names and no code edit. The other three Odisha tables have no blanks and need no rules yet.

### 1.1 A name map: code suggests, a person validates

- **What it fixes:** a typo becomes the right name ("SARAPNCH" becomes Sarpanch). Junk ("12", "S") and a value in the wrong column (a GP name as a sanctioning authority) become blank. A value sent to blank then follows its column's blank rule (1.3).
- **How code finds suggestions:** a value is suggested when it is rare (at most 5 rows, or at most 0.2% of its column) and is one of:
  - at least 75% alike a common value in the same column (a typo of it);
  - exactly a common value of another column (wrong column);
  - only digits, or at most 3 letters, and at most 5 rows (junk).
  Values that look like codes ("Code 1526") are never suggested.
- **Only entries a person has validated are applied.** An unvalidated value stays as it is in the data and is listed in the run report. Once validated, an entry applies on every later run, so only new values go back to the person.
- **Why code must not merge look-alikes by itself:** SC-majority and ST-majority, Solid and Liquid Waste Management, Code 105 and Code 106 all look alike and are different things.
- **Odisha:** the code found 11 values and nothing else, and the operator validated all 11: three typos of Sarpanch; "GRAMPANCHAYATKS"; junk "12", "14", "15", "S", "sar"; "KALYANSINGHPUR" (a GP name) as a sanctioning authority; "Buildings" (an asset type) as a status.
- **One setting needed tuning.** With "rare" at 0.5%, "Plastic Waste Management" (62 rows) was flagged as a typo of "Solid Waste Management". At 0.2% it is not. Check it again at full scale.
- **Codes with no label** stay as they are and are flagged "unlabelled" in the names list (Odisha: Code 101 to 110 for output type, two scheme codes, two fund-component codes). Labels should come from the source's lookup tables. Not done.
- **Status:** Agreed. Prototype.

### 1.2 Places are known by code, not by name

- **What:** where the source has official codes for places, the code is the place's identity. The name is for display and search only. The run checks that every GP code sits under exactly one block, every block under one district, and each code has one name. If two codes share a name, the label gets its parent in brackets so the two stay apart.
- **Why:** at 8,000 GPs, tables from different systems may spell one GP two ways, and different GPs share names.
- **Odisha:** 9 district, 16 block and 20 GP codes; no clash.
- **Status:** Agreed. Prototype.

### 1.3 What a blank means: one rule per column

| Kind | Meaning | What code does | Example |
|---|---|---|---|
| 1. Means a value | the blank stands for something definite | fill it with that value | blank abandoned amount = 0 |
| 2. Does not apply | the field does not apply to this row | leave the cell blank for that column only; never zero | trainees on works that are not trainings |
| 3. Missing, worth mining | the gap is information | a named group with its own plain label, mined like any other group | "No sanction record" |

Rules:
- Labels that stand for "nothing recorded" ("Unknown", "Uncategorised") count as blanks first. So do values the name map sends to blank.
- **Every used column with blanks must have a rule.** A column without one stops the run.
- **Columns that go blank together are one family with one label.** The label applies when every column of the family is blank on the row.
- **A family also lists the measures that exist only where it has a record.** In Odisha these are the sanctioned amounts and the two approval flags. On rows with no sanction record they stay blank, never zero. The family's blank group then drops out of every split of those measures. Without this the mining reports "No sanction record has the lowest sanctioned amount", which is true by construction.
- **Each kind-3 group has its own plain label**, never a bare "not recorded".

Why it matters (Odisha): the engine drops blank cells at every split, so no finding can speak about them. Activities with no sanction record are 83.5% of rows. They hold Rs 48.4 crore of planned cost, only Rs 1.5 crore of spending, and Rs 46.9 crore of the Rs 52.0 crore gap below plan.

Watch for: a kind-3 group can be the largest group almost everywhere. "No sanction record" is the largest by count of activities in 94 of 96 single slices, and by spending in only 4. The exceptions are the news.

Odisha's activities table:

| Column(s) | How the blank shows | Rows | Kind |
|---|---|---|---|
| Sanction family: tied/untied, sanctioning authority, scheme, fund component | blank | 10,603 | 3, "No sanction record" |
| Sanctioning authority, blank after the name map | junk and wrong-column values | 11 | 3, "Authority not recorded" |
| Asset category | "Uncategorised" | 8,439 | 3, "Asset type not recorded" |
| Theme | "Unmapped theme" | 986 | 3, "Theme not mapped" |
| Work type | "Unknown" | 346 | 3, "Work type not recorded" |
| Status, blank after the name map | "Buildings" | 13 | 3, "Status not recorded" |
| Planned cost, planned tied and untied money | blank on costless works | 7,074 | 1, zero |
| Abandoned amount | blank | 12,265 | 1, zero |
| Sanctioned amounts, approval flags | blank where there is no sanction record | 10,603 | 2, stays blank |
| Trainees | blank | 11,670 | 2, applies to trainings only |
| Expected beneficiaries | blank | 11,941 | 2, applies to community service only |

**Status:** the three kinds are Agreed. In the Odisha table, the operator confirmed the asset row; the other rows are Default.

### 1.4 The names list

One row per name after cleaning: its column, plain label, number of rows, parent, official code for places, and flags for "not recorded" groups and unlabelled codes. Odisha: 182 names. The next run compares against it and lists new values.

### 1.5 The run checks itself

- **Stops before mining when:** a used column has blanks or a "nothing recorded" label and no rule; a place code sits under two parents; the cleaned table's row count, or the total of any measure, differs from the source.
- **Listed in the report, no stop:** unvalidated suggestions, unlabelled codes, values not in the last names list.
- **Status:** Default.

### 1.6 Order matters

Do not mine a cleaned table with an engine that still adds blank cells up as zero. It would report "No sanction record has the lowest sanctioned amount" and "the fewest approvals", which is exactly what the cleaning is meant to prevent. Change 2.4 comes first.

---

## Part 2 — Mining

**Status:** not built, except where said. The Odisha build brief is `handoffs/WPD21_clean_mine_describe.md`, Step 2. It makes one engine change at a time. After each it re-mines the small tables and a subset of the large one, compares the findings as sets, and stops if any difference falls outside the kinds that change is expected to cause.

### 2.1 Keep every finding

- **What:** the miner writes its full list. Nothing is dropped by score.
- **Why (Odisha):** the run found 116,662 findings and kept 5,000. The score is multiplied by the size of the slice, so all 5,000 sat in slices holding 64% or more of the table. Findings inside a sector: 8,322 found, 0 kept. Inside a scheme: 3,514, 0 kept. Inside a year: 8,603, 0 kept. Inside a place: 14,286, 0 kept. 66 of 187 names had no finding at all.
- **Where:** `RANKING_PREFILTER_CAP` and `TopKStore` in `phase2_engine.py`; in the older copies, `prefilter_candidates` in `phase5_ranking.py`. The command-line switch is `--top-k`.
- **Where the full list lives:** on the local machine only, never in git. This is the operator's standing instruction for Odisha. Follow it on other deployments until the operator says otherwise.
- **Status:** Tested (the full run). Keeping the full list in the live system waits for the rebuild.

### 2.2 Negative numbers: six tests

Some tests compare numbers by dividing one by another. That only means what the test intends when every number is zero or above. Odisha's two gap measures (spent minus planned, spent minus sanctioned) are negative almost everywhere.

| Test | Today | Change |
|---|---|---|
| "Spread evenly" | spread ÷ average passes whenever the average is negative | mixed signs are never even; all zero or below is judged on sizes; all zero or above is unchanged |
| "Holds most of it" | fires on mixed signs, with shares over 100% | not tested when any value is negative |
| "Top one" | the gap check against the runner-up is skipped when the runner-up is zero or below | fail when top − runner-up is under (1/ratio − 1) × the runner-up's size |
| "Bottom one" | the same skip | fail when runner-up − bottom is under (1 − ratio) × the runner-up's size |
| "Top two" | the same skip | fail when the second minus the third is under 0.3 × the third's size |
| "Bottom two" | the same skip | fail when the third-lowest minus the second-lowest is under 0.23 × the third-lowest's size |

- **Decide by the numbers in the split,** not by a list of measures. A deployment cannot forget to list one.
- **No change where nothing is negative.** The rewritten checks are the same rule rearranged. On 10,000 random splits with no negative value, old and new gave no differences.
- **A total can cancel to zero with mixed signs,** so "nothing recorded" must mean "every value is zero", not "the sum is zero".
- **At load, name each measure that has negative values.**
- **Size (Odisha):** every split of the gap measures was called "spread evenly": 34 of 34 whole-table splits, against 0 of 34 when judged on sizes. That is about 14,300 findings in the full list, and 1,166 of the 4,404 records in the live search store today.
- **The shared engine** has a list of signed measures in each pack. It uses the list only to re-word the sentence ("a shortfall spread evenly"), never to fix the test.
- **On another deployment:** if no measure goes below zero the fault is asleep. Fix the tests anyway.
- **Status:** the fix is designed and tried on made-up numbers. Two choices in it are Default: "holds most of it" is skipped when any value is negative, and "spread evenly" on all-negative values is judged on sizes.

### 2.3 Compare only what is in the slice

- **The fault:** to compare places inside a slice, the engine lists the places from the whole table, not from the slice (`extend_subspace` in `phase2_engine.py`, in both ways of extending). A place with no rows in the slice comes back as "no clear leader", is listed as an odd one out, and still counts in the "more than half" rule.
- **Example (Odisha):** tied grants, top two sectors, GP by GP, inside "Near GPs". The finding says 14 of 20 with 6 odd ones out. Only 14 GPs are Near. The truth is 14 of 14.
- **It also hides findings.** Inside "Far GPs" (6 GPs, Rs 4.6 crore of tied grants) there is no finding at all, because 6 of 20 is under half. All 6 follow the rule.
- **Size (Odisha):** 2,202 findings carry 6,483 such place "exceptions", about 13% of all exceptions in comparisons of places. The same happens in other compared groups: the test's clean-up removed 4,671 for places and 4,173 for other columns.
- **Fix:** take the members to compare from the rows of the slice.
- **The ranking will move,** because a finding's score depends on how many odd ones out it has.
- **At full scale it grows:** comparing the GPs of a block inside slices like "remote GPs" would hit it constantly.
- **Status:** Agreed. Not built.

### 2.4 Blank cells stay blank; a member with nothing recorded is set aside

1. **Sums.** The engine sums with defaults that turn a group whose cells are all blank into 0. Sum so that such a group stays blank. The two places that sum must change together.
2. **A member with nothing recorded.** A member of a compared group is one slice or one measure. If its split is empty or all zero, it has nothing recorded. Such a member:
   - is not counted in the group size or in the "more than half" rule;
   - is not an odd one out;
   - is listed on the finding, so the report can still say "nothing recorded".
3. **The early exit in `evaluate_hdp`** must count only members with data, or it throws away groups that now pass.

- **Examples (Odisha):** Chikilli GP has 640 activities and no sanction record at all. It appeared as "the exception" on sanction measures in finding after finding. Trainees are recorded on about 1,000 of 12,704 activities, so "except trainees: no clear leader" turns up almost everywhere. Odd ones out of this kind, a measure with nothing recorded in the slice, appeared about 105,000 times, on 27,937 of the 29,520 findings that compare across measures.
- **Status:** Default. The alternative is to keep such a member in the comparison, labelled "has none recorded".

### 2.5 Size floor: a count, not a share, for single slices of chosen kinds

- **What:** today a slice is used only if it holds 1% of the rows or 1% of the main money measure. For single slices of chosen kinds, use a minimum count of rows. Two-filter slices keep the 1% rule.
- **Why:** a share does not grow with more data. In the sample the floor cuts 12 of 30 sectors, 3 of 5 schemes and 5 of 8 fund components. At state scale each GP is about 0.01% of the state, so every GP and every block would be cut.
- **Odisha:** GP, block, scheme, sector and fund component; 30 rows. In the sample this adds only 4 sectors; the rest have fewer than 30 activities.
- **Cost at state scale (an estimate):** about 3.8 million look-ups for 8,000 GPs, roughly twice the whole sample run.
- **Status:** Default (the kinds and the count). The operator asked for the floor to come off for these kinds.

### 2.6 "Holds most of it" on a split into two groups

- **The gap:** every test refuses a split with fewer than 3 groups. In Odisha, 4 of the 7 themes hold only 2 sectors, so "which sector leads inside this theme" can never be found. Public Works against Beneficiary-oriented always has exactly 2 values.
- **What:** in the "holds most of it" test only, a view setting lowers the minimum from 3 groups to 2. Its two thresholds stay: more than half the total, and at least twice the next group. With two groups that means two-thirds or more. No other test changes.
- **What it would find (checked on the data, not mined):** inside Theme 4, Drinking water holds most of it on 20 of 21 measures. The one exception is expected beneficiaries, where Water Conservation holds 69.5%.
- **Side effects:** "Public Works holds most of it" will be true in almost every slice. Splits that are true by construction (Costed against Costless on money) must stay switched off.
- **Needs a full re-mine.** A finding compares a whole set of similar slices, so one changed member can change the whole set.
- **Status:** Agreed. Not built. Plain facts already give the two-group shares (Part 3); the mined finding adds the rule across measures and its exception. Whether it is still needed is Open.

### 2.7 Tidy the list after mining (code only)

1. **Disguised repeats.** A two-filter slice where one filter adds nothing: "GP Kalimela and block Kalimela" is just GP Kalimela. Build an "implies" table once (for each name of one kind, do all its rows carry one value of another kind?). If the same finding exists under the one filter, drop the copy; otherwise keep it rewritten with one filter. Odisha: 3,085 of 21,618 two-filter findings are copies of 982 originals.
2. **Twins.** Findings that say the same thing, whose slices hold exactly the same rows, become one. Found by comparing rows on every refresh, not from a fixed list. The lead name has the fewest filters and is the plain word (Maintenance works, not Code 105). Every other name is kept as an alias so search still finds it.
3. **Same rows but a different result:** keep both and count them.

- **Which twins stay at full scale:** the same thing in two columns (output type Code 105 = Maintenance; fund component "Tied Grant" = "Tied"); a name with one child (Theme 3 holds one sector); a column family that goes blank together.
- **Which go away:** a place that is the only one of its kind in a sample (Chikilli GP = Khallikote block).
- **Which appear:** chance matches in small slices.
- **Do not stop the miner from visiting these slices.** A two-filter slice is also a member of compared groups, and skipping it can lose findings.
- **Status:** Agreed. Tested as a clean-up (12,604 findings merged away).

### 2.8 A check after every mining run that fails the run

A separate script that recomputes from the table and does not call the engine's own tests. It fails when any finding has:
1. a follower or an odd one out with no rows in the finding's slice;
2. an odd one out with nothing recorded for the measure;
3. "spread evenly" on a split with mixed signs, or one that fails on sizes;
4. "holds most of it" on a split with a negative value;
5. counts that do not add up.

Run it on the old list too: it must find the known faults in their thousands.

What a fixed Odisha list must show: "Near GPs: 14 of 14"; a "Far GPs: 6 of 6" finding; Chikilli never an odd one out on a sanction measure; "No sanction record" as a slice with findings of its own; no "spread evenly" on a gap unless it passes on sizes; no finding naming "SARAPNCH" or status "Buildings".

**Status:** Default. Specified, not built.

### 2.9 What the mining is not for

- **One-off facts.** The mining states a rule that holds across most of a set of similar slices, with its exceptions. It works out "who leads this slice" millions of times and never saves it. "Bandhpali has the most Drinking-water activities" (214 against 166) fails the clear-winner bar of 1.49 times. A winner that passes is kept only if the same winner holds in more than half the similar slices. These tests stay as they are. Plain facts carry such facts (Part 3).
- **Findings that compare across measures** stay in. Most of their noise was blank measures named as the odd one out, which 2.4 removes.

### 2.10 Notes for whoever runs it

- Odisha's full run took 2 h 18 min on 6 workers and about 4 GB. It was short of free memory, not time: close other programs first. The run on the cleaned table with the fixed engine will take longer; how much is not measured.
- The "dropped" number in the run log counts some findings more than once. Odisha's log said 156,595; the real figure was 111,662.
- Compare two findings files as sets, never byte for byte. Scores are rounded on save and filter order is not fixed.
- Only 6 of the 11 tests run on a table with no time column set up. The other 5 are for time series.
- Before the re-mine, repeat the audit for measure-and-split pairs that are true by construction. The new "not recorded" groups can create new ones.

### 2.11 State scale

Not designed. The points below are the PM's proposal; none is ruled.

- Today every slice is compared across every GP. At 8,000 GPs, "holds in 7,412 of 8,000 GPs, except these 588" is useless to a reader and costly to mine.
- **Compare with neighbours:** a GP with the other GPs of its block, a block with the blocks of its district, a district with the districts of the state.
- **Mine each GP's rows on their own** (about 600 activities), with the count floor. Mine sectors, schemes and years statewide. On a refresh, re-mine only the GPs whose data changed.
- **The sample cannot test this.** Its 20 GPs come from 16 blocks. A test needs two or three whole blocks.
- 73% of "one GP and one sector" slices in the sample have fewer than 30 activities.

---

## Part 3 — Plain facts

**Status:** Prototype (`describe_view.py`, with `describe.yaml`). Odisha's activities table, single names only: 22,520 facts in 183 sheets (182 names and the whole table), 12.6 MB, built in under a minute. It also ran on a made-up hospital-claims table with no code edit.

### 3.1 Why

- A report checked against the data made 17 claims. 15 were plain description: totals, shares, who is largest, how many are ongoing, how many rows are blank. All were correct. None had been mined.
- The mining's tests fire only when something stands out and most similar slices agree. Run through those tests, 2 of the 15 would pass.
- The InsightPilot paper (`handoffs/InsightPilot.pdf`, page 3) names the two kinds: basic insights, "directly derived from data", and compound insights, which build on others. This engine keeps only the second kind.
- In the search test, the points that made today's answers better were plain facts about the gap (Part 6).

### 3.2 Every column gets a role (set per deployment)

About half is already in each view's mining settings. Five things are new.

| Role | Already set? | Odisha (activities) | A hospital-claims deployment |
|---|---|---|---|
| Groupings | Yes | 23 columns | 13 columns |
| Time | Yes | fiscal year | month, quarter, year |
| Measures, and how each adds up | Yes | all sums | some averages: length of stay |
| Units and money basis | Yes, in the wording file | rupees, planned basis | to be written |
| **Ladders** (parent to child) | No | district, block, GP; theme, sector | division, district |
| **Stages, in order** | No | under approval, approved, ongoing, completed, abandoned | two stage columns |
| **Measure kind** | No | count, money, people, gap, yes/no | count, money, yes/no, average |
| **Money chain** | No | planned, sanctioned, spent | claimed, approved, paid |
| **Main measures** | Partly | activities, planned cost, spending | case count, … |

Ladders give every name a parent and siblings. Drinking water's parent is Theme 4; its siblings are the other sectors. A name on no ladder has the whole table as its parent.

Code can suggest part of this for a person to confirm: a column of 0s and 1s is yes/no; a column with negatives is a gap; a district that sits under exactly one division is a ladder. A person must set the stage order, the order of the money chain, and what one row means.

### 3.3 Nine kinds of fact, worked out for every name

| # | Kind | What it works out | Odisha example |
|---|---|---|---|
| 1 | Size | rows, the money chain's totals, and how many members of each ladder level are present | Drinking water: 1,381 activities, Rs 17.40 crore planned, Rs 6.71 crore spent |
| 2 | Share and standing | share of the parent on every measure that adds up; rank among siblings | 87.7% of Theme 4's activities |
| 3 | Make-up | for each other column, on each main measure: the top 3 groups and the smallest, with values and shares | by GP, planned cost: Kalimela Rs 3.74 crore, Boipariguda Rs 1.65 crore |
| 4 | Largest and smallest member | one level down the name's ladder | Theme 4: Drinking water top, Water Conservation bottom |
| 5 | Over time | each period's value, the largest, first against last | six years; 2024-2025 largest at Rs 1.33 crore |
| 6 | Stages | counts and totals by stage, in the declared order | 546 ongoing, 2 completed |
| 7 | Gaps | from the money chain: the total gap and, for every grouping, the members that add most to it, by sign | Rs 10.69 crore below plan; Kalimela Rs 3.13 crore below |
| 8 | Blanks | for each "not recorded" group: rows, and its share of each main measure and each gap | 841 rows with no sanction record hold Rs 9.35 crore of the gap, 87.5% |
| 9 | Mismatch | measures where the name's share of the parent is furthest from its share of the count | Water Conservation: 12.3% of Theme 4's activities, 69.5% of its expected beneficiaries |

Rules:
- **This is description.** No "stands out" test and no minimum number of groups.
- **Every share says what it is out of:** the numerator, the denominator, and how many rows of the parent have a figure. Water Conservation's 69.5% rests on the 36 of Theme 4's 1,575 activities that have a figure.
- **Gaps carry their direction as a word** ("below", "above") with the size as a positive number. Never "spread evenly".
- **Gaps are worked out from the money chain,** not read from a stored column. A deployment that stores no gap column still gets them. In Odisha they equal the stored columns on every name.
- **Nothing recorded is "no figure", not zero.** Real zeros are stated ("0 completed").
- **A measure marked as an average never gets a share.**
- **Facts 3, 4 and 9 need a minimum number of rows** in the name's slice (Odisha: 30), set in the settings. The others are always worked out.
- **A kind with no matching role is skipped.** No ladder below the name: no fact 4.
- **Two builds on the same input give the same bytes.**

**Status of the choices:** worked out in the same run as the mining, and the model picks which facts to use: Agreed. Fact 9 built; single names only; make-up on the main measures only: Default.

### 3.4 Basic-insight tags

A fact whose split also passes one of the engine's existing tests carries that test's name. No new test is written. One computation serves two uses: the overview of a name uses plain facts; "what stands out" uses the tagged ones together with the mined findings.

In the prototype 44% of facts carry a tag, and 3,871 of them are "spread evenly" on a gap. That is the negative-number fault. The tags are unreliable until 2.2 is built.

### 3.5 What the prototype showed

- All 12 reference figures taken from the checked report came out right.
- 412 of 414 figures match today's place sheets. The 2 that differ are Chikilli GP and Khallikote block, which have no sanction record: the sheet says "0 sanctioned", the plain fact says "no figure". A writer reading both would see two answers. Needs a ruling before plain facts replace the sheets.
- Every make-up fact adds up to its name's total.
- A name has about 137 facts (largest 147).

### 3.6 Limits found in the search test

- **Make-up covers 3 measures.** A point like "Attabira holds 94.1% of the theme's expected beneficiaries with 6.7% of its activities" needs make-up on more measures (sanctioned money, expected beneficiaries, abandoned money).
- **A name's sheet holds only its own facts.** What other names' sheets say about it (the example above sits in the theme's sheet) is not fetched.
- **One table.** The cashbook and payment tables have no plain facts yet.
- **Facts are stored as figures, not sentences.** The step that writes the sentence must keep what each number is out of. "It covers 2 of 4 GPs" lost that the 4 were the district's sampled GPs, and two answers then said something false that the number check could not see.

### 3.7 The place sheets

Today's place sheets cover places only, and their builder has Odisha's column names written into the code (`phase5g_profile_sheets.py`), so no other deployment can use it. Plain facts replace it. When is Open; the prototype does not touch it.

### 3.8 Traps when moving to another deployment

1. **Averages cannot be shares.** "Length of stay is 12% of the division's" means nothing.
2. **What one row means.** In an activities table a row is an activity. In a monthly table a row is a place-month, so "count" is months, not works. Set the count measure per view.
3. **More than one time grain.** Pick one for the opening (suggested: year).
4. **Sample-sized settings.** A floor of 30 rows suits 20 GPs, not a whole state.
5. **Names with stray spaces.** One Odisha theme name ends in a space. Nothing trims non-place names yet.

---

## Part 4 — Fact lines and the name index

Built once per data refresh, after the mining and the tidy.

### 4.1 Fact lines

- **What:** for every name (every value of every grouping column, every measure, and the whole table), its findings grouped by what they say about that name. One plain sentence per line, with how widely it holds.

  > Output type: in most places the top two are Code 101 and Code 105; in Kalimela, Code 101 and Code 104. Holds on 14 measures, in 22 slices, including all work.

- **Three kinds of line, by the name's role:**

| Kind | The name is | Findings join one line when they share |
|---|---|---|
| Inside | the slice | the split, the compared group, the rule's leaders, top or bottom |
| Leads | a leader of the rule, or what another member does instead | the split, the compared group, top or bottom |
| Differs | a real odd one out | the split, the compared group, the rule's leaders, and what the name does instead |

  Which measure, which slice and which kind of pattern are ignored in the grouping and kept on the line.
- **Each line keeps:** the ids of its findings; its measures; every slice it was found in, with that slice's rows and its "n of m"; and its broadest slice.
- **Never filed:** "one of the many that follow the rule" (Kalimela: 7,183 findings that say nothing about it), and anything the tidy or the check removed.
- **Checked by code:** every finding in which a name plays a role sits in exactly one of that name's lines for that role (392,066 cases, 0 failures).
- **A fact about two names sits in both lists,** worded from each side.
- **Sizes (Odisha):** 210 names, 24,473 lines, built in 3 seconds. Kalimela with its twins has 2,579 findings, which are 249 lines: about 10,000 tokens against about 511,000 as stored records. A GP has about 75 to 100 lines.
- **Why lines and not story cards.** A card groups one story across all places ("who leads on tied grants, GP by GP"). A place then has to be dug out of hundreds of cards, and one card can run to thousands of lines. A line keeps only the named name's part of each story.
- **Status:** Tested.

### 4.2 The name index

Four tables in DuckDB:

| Table | One row per | Holds |
|---|---|---|
| `names` | name | its kind (the column it comes from), exact value, parents |
| `aliases` | word a person might type | the name it points to: plain words, codes, validated typos, phrases, merged twins |
| lines | fact line | its sentence, kind, score, and its findings |
| `mentions` | name in a line | which name, which line, its role, and what it does instead |

- **A name's kind is the column it comes from.** "Kalimela" is in the GP column and the block column, so it is both. Nobody decides it; it follows the data.
- **`mentions` is stored sorted by name,** so a question reads only the rows of the names it asks about.
- **Per deployment, a short setup file:** which columns are names, and the plain word for each kind; words for kinds ("panchayat" means GP); phrases for values nobody types ("GPs with a CSC" for has-a-CSC = Yes; "remote GPs" for remoteness = Far). Odisha needs about 25 columns and 30 phrases. Not written yet.
- **Sizes:** on Odisha's full list, built in under 10 seconds, 20 to 46 MB; one question took 16 ms. At 8,000 GPs (an estimate): about 8,600 names, perhaps 20 million mentions, 1 to 2 GB. A question still reads only its own names' rows. No search engine or vector store is needed.
- **Status:** Agreed. Tested.

### 4.3 The breakdown store

Already live in Odisha (`phase5f_decompose.py`): for every measure that adds up, split by every grouping, for the whole table and every single name above the 1% floor, how the total divides, with every group's value and share. 66,779 records, 5,717 of them splits of the gap. It is arithmetic, not mining, and its handling of negative numbers is sound. Every record has a score of 0, so today only wording search orders it.

It overlaps with plain facts:

| | Plain facts | Breakdown store |
|---|---|---|
| Kinds of description | nine | one: split a total |
| Measures split | 3 main measures, plus the gaps | all of them (24 in the activities table) |
| Tables | activities | all |
| Members listed | top 3, the smallest, biggest contributors | every one |
| Names covered | every name | names above the 1% floor |
| Data | cleaned | raw labels; "0" where plain facts say "no figure" |

Its future is Open:
- **Widen the plain facts and retire it** (the PM's pick for the long run): make-up on more measures, the other tables, and a name's mentions in other names' sheets where it stands out. One clean source.
- **Keep it and fetch by name:** the named name's own breakdowns first; then those where it is a listed group and stands out (top 3, or a share far above its share of activities); within that, concentrated splits before spread ones, larger slices first; then the model picks. Brings a second store with the same figure written two ways.

### 4.4 Storage at full scale

Lines and facts are text, fetched by name. At 8,000 GPs, about 800,000 lines for GPs. They need no fingerprints.

---

## Part 5 — Question time

### 5.1 Read the names

- **The model only pulls the words out of the question.** Code turns them into exact names through the aliases, so the model cannot invent a name.
- **An exact match wins.** "Drinking water" is exactly a sector, so the two asset types that contain the words are not offered. Only when nothing matches exactly do partial matches become choices.
- **A real clash gets a follow-up question to the user:** "Kalimela: the GP or the block?" A clash is real only when the two names cover different rows. Twins are already merged and wrong-column values already cleaned, so nobody is asked "Kalyansinghpur: the GP or the sanctioning authority?"
- **At full scale two GPs can share a name.** The follow-up then offers the parents: "Kalimela in Kalimela block, or in X block?"
- **A measure or a kind counts as a name.** "Where is spending lowest?" and "Which schemes…?" are looked up like any other.
- **Status:** Agreed. Not tested with a model: the search test used a fixed table of names for its 24 questions.

### 5.2 Fetch the names' lines and clean them

Code fetches every line of each named name, with its twins, then:
- merges copies: the same fact arriving from twins or from different compared groups becomes one line;
- drops "differs" lines whose only content is "no clear leader";
- drops lines where the name has fewer than 30 activities in the line's broadest slice.

On the 24 test questions this took 4,363 lines to 2,204. **Status:** Tested. The floor of 30 is Default.

### 5.3 Score each line with the engine's own score

- **What:** `conciseness × impact`, as the engine already scores every finding. Conciseness is how cleanly the rule holds; impact is the share of the data the slice covers. A line's score is the best of its findings'.
- **Conciseness is recomputed after the clean-up.** Fake odd ones out make a finding look messier than it is.
- **No new score.** A home-made "how unusual" score agreed with the engine's on the top lines and added nothing. On Kalimela the engine's score puts the two real headlines first (the water theme instead of Theme 6; output type 101 and 104 instead of 101 and 105). "Inside" lines fall down the list by themselves, because a GP is about 7% of the data.
- **Status:** Agreed. Tested.

### 5.4 Choose 60

Modelled on InsightPilot's ranking (section 5.3 of the paper), without its embedding step:
1. **Two names:** lines that rest on a finding mentioning both names come first. When a line of each name rests on the same findings, keep the side where the name differs or leads.
2. **A measure named:** lines in that measure's family come first.
3. **Then the rest, greedily:** take the line with the highest score minus its overlap with the lines already taken (the engine's existing ranking), so one topic cannot fill the list.
4. Stop at 60. 13 of the 24 test questions had 60 or fewer lines and lost nothing.

- **No embedding step.** Tested: embedding relevance followed theme wording whatever the question asked, and put Kalimela's top line 95th of 118.
- **A top 60 by score alone keeps the headlines:** 201 of the 210 broadest "does X instead" lines. What it cuts is mostly "inside" lines, which plain facts carry with figures (make-up, fact 3).
- **The overlap step costs headlines.** With it, 161 of the 210 made the 60. Kalimela's type-of-work headline was cut because it overlaps the output-type line. Whether to keep it, use score alone, or take the broadest "does X instead" lines first is Open.
- **Status:** Agreed (60 by the engine's score; the model picks 25). Tested.

### 5.5 Add the plain facts

- **What:** the whole sheet of each named name goes along, not a selection.
- **Why:** the plain facts carry the overview, the make-up and the gap splits. Sector, scheme and fund questions have nothing else to open on.
- **Cost:** 120 to 140 facts a name, 9,000 to 12,000 tokens. Sent to both the picker and the writer, this is what doubles the cost per answer. Sending them to the writer only, or only the kinds the answers used (gaps, blanks, size, shares, over time), would cut it. Open.
- **Status:** Agreed (the whole sheet). Tested.

### 5.6 The model picks 25

- The model gets the question, the 60 lines and the plain facts as background. It returns 25 line ids, most important first.
- Code checks every id is a real line of that question and drops any that is not.
- How the picker should prioritise is left for a later stage. The prompt is short and has no ranking rules.
- **Status:** Agreed. Tested.

### 5.7 Code adds detail and figures to the picked lines

For each picked line:
- **its 5 broadest findings,** as plain sentences;
- **rupee figures worked out by code from the table.** For a "differs" or "inside" line: the named name's split on the line's lead measure, top 3 with value and share, beside the same split for the whole compared group. For a "leads" line: the name's value and share, and the next-largest member's.
- **Every figures block opens with a plain label** saying what it is: "Planned cost by output type, all work, Kalimela GP". Without it a writer can put a group's total on one place.
- **Negative figures carry their direction in words:** "Rs 10.69 crore below plan", not "Rs -10.69 crore".
- **Detail and figures go to the writer only.** The picker reads lines.
- **The gap is not among the lead measures** in the test code (planned, spent, sanctioned, then counts). Gap figures reached the writer through the plain facts.
- **Status:** Agreed. Tested.

### 5.8 The writer

- Writes from the 25 lines with their detail, and the plain facts. It opens with an overview of the name, then what stands out.
- **For comparisons, a calculator tool.** The model chooses what to compare; code does the arithmetic. Operations: difference, ratio, percentage of, percentage change, sum. Each number it works on must be a figure in a record handed to the writer, given with that record's id; code refuses any other. The result gets its own id, and the number check accepts it when the sentence cites it. Example: "Kalimela budgeted Rs 2.53 crore more for drinking water than Bheden."
- **Status:** Agreed. Tested: today's model used the calculator once on each comparison question and was never refused. Whether to keep it is Open.

### 5.9 Checks

- **Numbers, as today:** a figure passes only if it is in the record cited beside it. The check must accept a cited line's findings and figure blocks, the plain facts, and calculator results.
- **The writer, the number check and the verifier must see the same figures** with the same labels.
- **What the number check cannot catch:**
  - a figure put on the wrong group ("Bheden had Rs 8.39 crore", where the figure is all 20 GPs together);
  - a wrong word: "WORK ONGOING also holds the largest share (25.1%), against Activity Approved (71.4%)";
  - a number that lost what it is out of ("2 of its 4 GPs").
  The verifier and the labels are the guard for these.
- **A slice check is needed and not yet right.** A report once quoted "18 of 20 GPs", which was true only for uncategorised assets; across all work it was 20 of 20. The first version of the check (every sentence must name its line's slice) failed nearly every sentence on both searches. Open.

### 5.10 When too little is found, and when nothing is named

- **Widen in steps:** inside the place about any sector; the same sector in the place's block; the sector statewide. The report uses the wider findings quietly, with no "nothing specific was found" line. Each sentence still names the slice it is about. Agreed. Not tested.
- **A question that truly names nothing** ("What should I know?") gets Discover's top 20 findings. Agreed. Not tested.
  - **Condition:** the top 20 must be rebuilt from cleaned findings. Odisha's list today has 4 known-false "spread evenly" findings in its top 20, including number 1.

### 5.11 What goes away

- The fingerprint search over findings and breakdowns.
- The shared pool of 100 candidates, the two score thresholds and the boosts.
- The judge call, replaced by the picker.

Whether loose words ("toilets") need a fingerprint match against the list of names, or the aliases and the model are enough, is not tested.

### 5.12 Service settings the new flow needs (Odisha)

- The service hands the writer at most 8 records when a place sheet goes along. The new flow hands 25.
- The limit on what is sent to the model is 16,000 tokens. The new writer prompt can pass that before plain facts are added (about 17,000 by one model's count); the test raised the limit to 32,000.
- The writer's budget of 9,000 tokens was enough for today's model and too small for one that thinks at length.
- Today's model refuses tools on the endpoint the service calls while it is reasoning, so calculator turns need the other endpoint.

---

## Part 6 — What the search test showed

24 held questions that name something: 18 about one place, 3 comparisons, 3 about a scheme, a sector or a fund. One run per question. The mining fixes were not built, so the test removed the faults from the old list after the fact, which also removed every mined finding about the gap.

| Run | Model | Today's search: kept, detail | New search: kept, detail |
|---|---|---|---|
| Model picks 20 from all lines | Claude Sonnet 5.5 | 2 of 24, 25 | 2 of 24, 228 |
| 60 by score, model picks 25, tuned prompt | Claude Haiku 5.5 | 16 of 24, 23 | 12 of 24, 132 |
| The same, live prompt | gpt-6.2-sol | 24 of 24, 32 | 24 of 24, 167 |
| Matched: same number of records, whole sheets, calculator on both | gpt-6.2-sol | 24 of 24, 68 | 23 of 24, 138 |
| Matched, plus plain facts | gpt-6.2-sol | (as above) | 24 of 24, 92 |

"Kept" is answers that passed the number check and were not replaced by the fall-back. "Detail" is the count of odd-one-out points about the named places that reached the answer.

**Which answers were better** (one reader, the matched runs):

| | Today's better | New better | About equal |
|---|---|---|---|
| New search without plain facts | 10 | 6 | 8 |
| New search with plain facts | 2 | 10 | 12 |

Both of today's 2 wins in the second row came from the test's own sentence-writing fault (3.6).

What it taught:
1. **The two searches find different things.** Today's finds where the money gap sits, through the breakdown store. The new one finds how a place differs, through the mined findings. The best answer needs both; plain facts supplied the first.
2. **The count of detail is not answer quality.** The new search kept twice the odd-one-out points and still lost 6 to 10 until it had the gap facts. With plain facts the count fell and the answers got better.
3. **About half of the first gap came from set-up, not search.** Lifting the limit of 8 records, sending whole sheets and offering the calculator took today's search from 32 to 68. Which of the three mattered most was not measured.
4. **Sending everything does not work.** Whole story cards for 24 questions were 32.6 million tokens. A short list chosen by code, then picked from by the model, kept the headlines.
5. **Left alone with all the lines, the picker skipped headlines:** 128 of the 212 broadest "does X instead" lines. Many were the same fact arriving three times from twin names. Merging copies and scoring by the engine fixed most of it.
6. **Some odd-one-out sentences add little or read badly:** "upgrades are among the two largest categories of abandoned works"; "Code 103 ranked ahead of maintenance works…". Unlabelled codes and narrow slices are the cause.
7. **Single runs are noisy.** Two questions with identical inputs scored 0 and 32.

Cost per answer, today's model, counted like for like:

| | Picking call | Writer | Total (USD) |
|---|---|---|---|
| Today's search (judge call estimated from service logs) | about 0.030 | 0.013 to 0.017 | about 0.045 |
| New search, 25 lines | 0.017 | 0.035 | 0.052 |
| New search with plain facts to picker and writer | – | – | 0.094 |

---

## Part 7 — Models

- **The writer prompt is tuned to its model.** The live prompt was tuned on gpt-6.2-sol, which kept 119 of its 120 answers across the test runs.
- **Sonnet 5.5 with that prompt** lost 44 of 48 answers, all on one rule: a figure with no record tag in its sentence, mostly in bullet lists.
- **Haiku 5.5 with a prompt tuned for it** kept 10 of 10 on the tuning questions and 7 of 14 on questions held back. It also needed twice the writer budget.
- **As picker,** gpt-6.2-sol made no id errors. Haiku failed on 3 of 24 questions (it dropped the id prefix, or picked sheet ids).
- **Answer length differs by model.** gpt-6.2-sol writes about 250 words and 28 figures; the other two wrote 480 to 635 words and 60 to 85 figures. Fewer figures means fewer chances to fail the check. Whether 250 words is right for the officer is Open.
- **A decision model as the picker** was considered and left out.
- **For another deployment:** changing the model means tuning the prompt on one set of questions and checking it on another. Models that think before answering need a reasoning setting and a larger budget.
- **The design keeps the model's jobs small:** code finds the names, groups, scores, chooses 60 and works out every figure. The model picks ids and writes.

Earlier model trials are in `handoffs/MODEL_TRIAL_2026-11-25/` and `handoffs/MODEL_TRIAL_2026-12-09/`.

---

## Part 8 — Around DiscoverChat: the orchestrator

**Status:** the operator's design, drawn in `readme_overview_ideal.html`. Not built, and not specified beyond this.

- The officer sees two things: the Discover page, and one chat button.
- The chat button sends each question to an orchestrator, which directs it to one of three: DiscoverChat for reports, Ask for figures and tables, or a search over policy documents and procedures (a placeholder).
- The orchestrator's jobs:
  1. see whether a question has more than one part, and break it down;
  2. send each part to the right service;
  3. for a later part, wait for the earlier answer and put it into the question ("there" becomes the block that part 1 found);
  4. own the follow-up logic and the session memory, which sit in Ask today. Every follow-up goes through it.
- **What changes for DiscoverChat:** its own question-sorting step and its session memory move out. Its rule that sends number questions to Ask becomes a duplicate.
- **Open:** whether DiscoverChat keeps its own follow-up walk ("show the exception"), since only it knows the findings; which steps are code and which a model; a test set of questions with the right split and route; whether a mid-size model can run it.

---

## Part 9 — Today's live system until the rebuild (Odisha)

1. **False findings are live.** 1,166 of the 4,404 records in the search store are "spread evenly" on a gap, and 4 are in the Discover page's top 20, including number 1. Clean them out now or wait for the rebuild: Open.
2. **The limit of 8 records to the writer.** Lifting it is a one-line setting (Part 6, point 3). Open.
3. **Stored figures never reach the writer.** Each finding in the store carries a block of figures (the slice's total, its top 5 and bottom 2 groups), but the writer is sent only the id and the sentence. Agreed, not built: send the block with a plain label; let the number check and the verifier see the same; write negative figures with their direction in words; add figures for the 195 findings that compare across measures. Section 5.7 replaces this once the new search is built.

---

## Decided against

| Idea | Why not |
|---|---|
| Keep the best N findings per name by score | In Odisha 52% to 90% of each name's top 10 were the negative-number fault. Lines are small enough to keep whole. |
| A second "how unusual" score | The engine's own score already carries it. No second analysis. |
| Embedding relevance to rank lines | Tested: it followed theme wording whatever the question asked. |
| Story cards as what the model reads | A place is buried inside them; one card can run to thousands of lines. |
| Sending every line or card, with no cap | Millions of tokens. The agreed size is 60, then 25. |
| Code merging look-alike names by itself | It would merge SC-majority with ST-majority. A person validates. |
| A 12th pattern for two-group splits | The existing "holds most of it" test with a lower minimum does it. |
| Lowering the other tests' minimum of 3 groups | "Top one", "top two" and "spread evenly" mean nothing with two groups. |
| A partial re-mine after an engine change | Needs new code to pick out and merge back whole sets of slices. A full re-mine is simpler. |
| Stopping the miner from visiting disguised slices | They are also members of compared groups; skipping them can lose findings. |
| Changing the "more than half" rule | Its trouble was tiny sectors and schemes in the sample. Full data fixes it. |
| Three-filter slices | About 16 million look-ups and 20 hours in Odisha. |
| The model doing arithmetic | Code computes; the model calls the calculator. |
| A "nothing specific was found" line when search widens | The wider findings are used quietly. |
| A "not found in" line, or "follows the usual pattern N times" | Mostly noise in the worked example. Left out. |
| Figures for time-pattern findings | A different shape (month by month). Not now. |
| A decision model as the picker | A tiny saving; left out. |

## What each deployment must set for itself

1. **The name map:** validated entries, and the "rare" thresholds (1.1).
2. **A blank rule for every used column:** kind 1 with its value, kind 2, or kind 3 with its plain label; the column families; the measures that exist only where a family has a record (1.3).
3. **Place codes and ladders** (1.2, 3.2).
4. **Mining settings:** columns and measures; which slice kinds get the count floor, and the count (2.5); the minimum groups for "holds most of it" (2.6); the measure-and-split pairs that are true by construction.
5. **Column roles for plain facts:** count measure, main measures, ladders, time, stages in order, money chain, measure kinds, minimum rows (3.2).
6. **Families of measures,** and the order of lead measures for figures (5.2, 5.7).
7. **The name-matching setup:** which columns are names, the plain word for each kind, words for kinds, phrases for values nobody types (4.2).
8. **Units, money basis and the wording of figure labels** (5.7).
9. **List sizes and floors:** 60 and 25; the 30-activity floor for a line (5.2 to 5.6).
10. **The model, and a writer prompt tuned to it** (Part 7).
11. **Where the local-only outputs are kept** (2.1).

## Checks to run on a deployment before changing anything

All are read-only counts.

1. **The cut.** How many findings does the mining find, and how many are kept? What is the smallest slice among the kept ones?
2. **Negative totals.** Does any measure go below zero? How many "spread evenly" findings sit on such measures, in the mined file and in any live store?
3. **Members with no rows.** How many findings name a member with no rows in the slice as an odd one out?
4. **Members with nothing recorded.** How many odd ones out are a place or a measure with nothing recorded?
5. **Blanks and messy names.** For each column: how many blanks, which labels mean "nothing recorded", which columns go blank together, which values the suggestion rule flags, which columns hold only codes.
6. **The floor.** For each slice kind, how many names fall under 1%?
7. **Repeats.** Build the "implies" table. Which slices are twins?
8. **Two-group splits.** Which splits have only two groups?
9. **Column roles.** Which ladders, stage columns, averages and money chains does each view have? Is any gap stored, or must it come from the chain?
10. **Lines per name.** For a few names of each kind, how many findings and how many lines?
11. **The chat, if there is one.** What does it send its writer, and what limits does it set?

The Odisha brief for check 1 is `handoffs/WPD19_full_mine.md`. It applies as written only to the newer engine layout (`Odisha_PRDW`, `Decision_Aid_Master`).

## Open decisions

**Cleaning**
1. Labels for the unlabelled codes, from the source's lookup tables.
2. The 13 sectors with no theme: keep "Theme not mapped" (Default) or add the lookup.
3. The Odisha blank rules other than the asset row, for the operator's check.
4. A rule to trim stray spaces in names.

**Mining**
5. A member with nothing recorded: set aside and listed (Default), or kept and labelled "has none recorded".
6. The count for the floor, and which kinds get it (Default: 30; GP, block, scheme, sector, fund component).
7. "Holds most of it" on all-negative values: skipped (Default), or judged on sizes so it can say "Chikilli accounts for most of the shortfall".
8. Whether the two-group change is still needed once plain facts give the shares.
9. When the engine fixes and the re-mine run, and which engine copies get them.
10. State scale: what a GP is compared with, and a sample of whole blocks to test it (2.11).

**Plain facts**
11. Fact 9, mismatch: keep (Default) or drop.
12. The stage order for Odisha, which the operator has not checked.
13. "0 sanctioned" or "no figure" where nothing is recorded.
14. Make-up on more measures, and a name's mentions in other names' sheets (3.6).
15. Plain facts for pairs of names, and for the other tables.
16. Which plain facts go to the model, and to which step (5.5).
17. When plain facts replace the place sheets.

**Search and writing**
18. The overlap step when choosing the 60 (5.4).
19. The breakdown store: widen plain facts and retire it, or fetch it by name (4.3).
20. How the picker prioritises (5.6).
21. The slice check (5.9).
22. The calculator: keep or drop (5.8).
23. Answer length (Part 7).
24. Opening the whole-table sheet when a question names only a measure, and a fixed overview paragraph. In Odisha these touch earlier rulings R16 and R19.
25. Which tab answers "rank all the GPs" questions, since Ask already does rankings.
26. Name reading by a model, widening, and questions that name nothing: none is tested yet.
27. Repeat runs per question, to measure noise before any go-live decision.

**Today's system and around it**
28. Clean the false findings out of Odisha's live store and top 20 now, or wait (Part 9).
29. Lift the limit of 8 records in today's service (Part 9).
30. The orchestrator's open points (Part 8).
31. Checks for data problems (repeated spending rows, totals that do not add up). Not designed.

## Where things are (Odisha)

| What | Where | In the repo? |
|---|---|---|
| Readable search text for today's wording search | commits `4abb078..cc69020` | Built, pushed |
| Full mining run: brief, report, counts | `handoffs/WPD19_full_mine.md`, `WPD19_REPORT.md`, `WPD19_full_mine/` | yes |
| The full list of findings | `C:\dev\odisha-d19\local_only\` | no, local only |
| Search test: brief, report, scripts, counts | `handoffs/WPD20_new_search_test.md`, `WPD20_REPORT.md`, `WPD20_new_search_test/` | yes |
| Search test: lines, index, answers, the side-by-side pages | `C:\dev\odisha-d19\local_only\wpd20\` | no, local only |
| Build brief for cleaning, mining and plain facts | `handoffs/WPD21_clean_mine_describe.md` | yes |
| Cleaning and plain-facts report, names list, suggestions | `handoffs/WPD21_REPORT.md`, `WPD21_clean_mine_describe/` | yes |
| Cleaning and plain-facts code and settings | `C:\dev\odisha-d21` (two local commits) | no, not yet brought into the repo |
| Cleaned tables and the plain-fact file | `C:\dev\odisha-d21\local_only\` | no, local only |
| The two papers | `handoffs/InsightPilot.pdf`, `handoffs/MetaInsight.pdf` | yes |
| Held questions and today's picks | `DiscoverChat/experiments/judge_picks.json` | yes |
| The drawn design with the orchestrator | `readme_overview_ideal.html` | yes |

"In the repo" means committed in Odisha's working copy; not all of it is pushed.

Earlier briefs and reports cite this document by older section labels. They map as follows: Part 0 is Part 1 here; A1 to A10 are Part 2; Part E is Part 3; Part B is Part 4; Part C is Part 5; Part D is 5.7, 5.9 and Part 9.
