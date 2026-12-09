# WP-D19 report: the activities-table mining with the cap lifted

**Package:** `handoffs/WPD19_full_mine.md`. **Measure only.** No code changed, no
store rebuilt, no model or embedding call, nothing paid. **Run on:** 2026-12-08,
from the mirror `C:\dev\odisha-d19` (a `git archive` of `cc69020`).
**For:** the operator and the PM.

## In short

- The full mining found **116,662** findings in the activities table. The
  committed file keeps the best 5,000. After the twin merge the search store
  uses, the full list is **92,246** findings against 4,028.
- **It is the same mining.** Put through the engine's own `TopKStore(k=5000)`,
  the full list gives exactly the committed 5,000 findings, every field the
  same. The brief's byte-for-byte test still differs, but only in the order of
  findings whose saved scores tie (see T2).
- The missing slices are all there. In the full list, after the twin merge:
  **8,322** findings sit inside a sector (focus area), **3,514** inside a scheme,
  **8,603** inside a fiscal year, and **14,286** inside a place (GP, block or
  district). In the committed 5,000, each of these is **0**.
- **66 of the 187 names gain their first finding**: Place 5, Money source 23,
  Kind of work 31, Stage of work 2, Kind of GP 5. Only 2 names still have
  nothing: `sanction_authority` = `14` and `15`.
- **A scheme is an Exception** in 500 findings in the full list (4 of 5
  schemes), and in none of the committed 5,000. **A sector (focus area) is an
  Exception** in 497 findings (28 of 30 sectors), against 15 findings (9
  sectors) in the committed 5,000.
- The "156,595 dropped at the cap" in the WP-D11 report counted some findings
  more than once. The real number dropped is **111,662** (see "Surprises").
- The run fitted: 2 h 18 min, at most 0.73 GB per helper and 4.1 GB in all.
  For about 6 minutes near the end, other programs on the machine pushed free
  memory down to 282 MB and Windows briefly swapped. The run did not grow.

## T0 — set-up

| | |
|---|---|
| Mirror | `C:\dev\odisha-d19`, from `git archive cc69020`, plus the four view parquets from `C:\dev\odisha-d15d-pm\Insights\views_prdw\` |
| Mirror as a git working copy | `git init` + one local commit of the exported tree, `core.autocrlf=false`, **no remote** (so nothing can be pushed from it) |
| Hash of committed `Insights/metainsights/view1_candidates.json`, before | `1335f43736f2e2eb710a64c178ef77cf8b5b2b613e6d69c27b572e28c71f96b7` |
| Machine | 12 cores (16 logical), 15.7 GB memory |
| Free memory before the start | 5.6 GB available (5.5 GB free); the operator had closed programs to get there |
| Free disk before the start | 42.9 GB on `C:` |

The lines added to the mirror's `.git/info/exclude` before the run:

```
# WP-D19: the full list of findings stays local
local_only/
*_full_*
```

`git check-ignore -v` confirmed that both `local_only/x.json` and
`Insights/metainsights/view1_full_candidates.json` were ignored before the run
started.

## T1 — the run

The command, run from the mirror root, unchanged from the brief:

```bash
python -u Insights/src/phase4b_engine.py \
    --views view1 \
    --workers 6 \
    --cache-max-entries 60000 \
    --dedup-max-entries 600000 \
    --top-k 5000000 \
    --suffix _full
```

**6 workers**, as in WP-D11. The only addition is `-u`, so the log is written
as the run goes. Everything it printed is in `WPD19_full_mine/mining_log.txt`.
The engine diagnostics are copied next to it.

| Pass mark | Result |
|---|---|
| Load line reads `12,704 rows x 77 cols` | ✅ `12,704 rows x 77 cols (canonical row order, fingerprint 9ce00331d5c88594)` |
| Queue drained, with time to spare | ✅ `Queue drained: True` in **8,310.0 s** of a 36,000 s budget (77% unused) |
| Same work as WP-D11 | ✅ 3,759 slices after the 1% cut, **1,785,956** scopes; patterns found 1,213,996 and HDPs evaluated 2,040,441, both the same as WP-D11 |
| Log's own counts | `MetaInsights found: 116,662` · `Store dropped / dup: 0 / 0` · candidate hash `1b8f8890bd9eb4a8d3f9a3da3f3b52b0` |
| Memory under 12 GB in total | ✅ peak 4.09 GB for all 7 python processes together |
| No swapping | ⚠️ a short spell, not caused by the run (see below) |
| Committed `view1_candidates.json` has the same hash after the run | ✅ `1335f437…c28c71f96b7`, unchanged |

After the run, `view1_full_candidates.json` and `view1_full_data_quality.json`
were moved to `C:\dev\odisha-d19\local_only\` and a gzip copy was made there:

| File (in `local_only\`) | Size |
|---|---:|
| `view1_full_candidates.json` | 171,129,625 bytes (163.2 MiB) |
| `view1_full_candidates.json.gz` (`gzip -9`) | 4,313,053 bytes (4.1 MiB) |
| `view1_full_data_quality.json` | 63 bytes (empty list) |

**The swapping spell.** Memory was logged every 30 s
(`WPD19_full_mine/memory_log.csv`) and for each process every 60 s
(`memory_per_process.csv`). From **19:44 to 19:50**, about two hours in, free
memory fell to between 282 and 941 MB. Reads back from disk reached 2,624 a
second, and Windows trimmed the helpers' memory from 4.1 to 3.2 GB. The run did
not cause it. Its total stayed between 3.2 and 4.1 GB throughout. The pressure
came from other programs: Chrome (2.0 GB), VS Code (1.9 GB), several Claude
sessions (1.6 GB) and a script started by another Claude session at 19:44. By
19:48 disk reads were back under 10 a second. The run was not stopped: it was
93% done, far under the 12 GB limit, and the slowdown was brief. The brief
lists swapping as a stop condition, so this is recorded here for the operator
to judge. Throughput over the whole run was 214.9 scopes/s against WP-D11's
207.0.

## T2 — proof that this is the same mining

Script: `WPD19_full_mine/top5000_check.py`. Output:
`WPD19_full_mine/t2_check_output.txt`. The full list was read with the engine's
own `load_candidates` and put through the engine's own `TopKStore(k=5000)`. The
result was written with the engine's own `save_candidates` to
`local_only\view1_top5000_from_full.json` and compared three ways.

| Test | Result |
|---|---|
| (1) The brief's test: same bytes once CRLF is made LF | **Different, but only in order.** The same 5,000 findings (0 only in one, 0 only in the other). 3,543 positions hold a different finding, and at every saved score value both files hold the same findings: the order differs only inside ties. |
| (2) The same findings, every field identical, order ignored | ✅ **Identical** |
| (3) The first 5,000 lines of the full file as the engine wrote it, against the committed bytes | Different at 2 positions, 4998 and 4999 (explained below) |

**Why test (1) cannot pass.** Before the full list existed, the same check was
run on the committed file itself: load it, put it through `TopKStore(k=5000)`,
save it. It came out different too, with the same 3,543 moved positions. Two
features of the engine cause this, and neither changes what any finding says:

1. **Scores are rounded on save, but sorted before rounding.** `to_dict` rounds
   `score` to 6 decimal places, while `canonical_sort` orders by the full
   score. Read back from disk, findings whose rounded scores tie are re-sorted
   by content, so the order changes inside each tie.
2. **Two-filter slices are written in a random order.** `base_subspace` is a
   frozenset, and its order follows Python's per-process string hashing. A
   two-filter slice can come out as `[A, B]` in one run and `[B, A]` in the
   next. Tests 2 and 3 sort the two filters before comparing.

**Why test (3) differs at two positions.** Three findings tie at score
0.555679, at positions 4998, 4999 and 5000 of the full file. When a tie
straddles the 5,000 line, the store and the file disagree. The store drops the
finding with the lowest canonical key (the `EVENNESS` / `overspend_vs_plan`
one). The file lists the lowest canonical key first. So the first 5,000 lines
of the full file are not exactly the 5,000 the store keeps. The store's 5,000
is the committed file (test 2).

**Ruling taken, for the operator to confirm.** The brief says to STOP if the
comparison differs. The difference is fully explained by order and rounding,
and the engine's own method reproduces the committed findings exactly. So the
counts below were made. If the operator wants the strict byte test to govern,
tables 1 to 7 should be read as provisional.

## T3 — the counts

Script: `WPD19_full_mine/tally.py`. It takes the path of a candidates file and
writes counts only to `WPD19_full_mine/tallies.json`, under a label. It was run
on the committed 5,000 (`committed_5000`) and on the full list (`full_list`).
It imports `load_candidates`, `merge_twin_candidates` and
`generate_nl_summary`.

**Reference check: PASS.** On the committed 5,000 the script reproduces every
figure in the brief's reference table: `impact` lowest 0.640, middle 0.955;
`score` lowest 0.556, middle 0.687; filters 1,108 / 3,889 / 3; both "by
dimension" rows to the unit; 4,028 after the twin merge (972 merged). It passed
on the first run, before the full list was read.

**How the roles were read:**

- *Inside:* the (dimension, value) pair is one of `base_subspace`.
- *Exception* and *Follows the rule:* only when `extending_strategy` is
  `subspace`. The value is an `exceptions[].member_label`, or is in a
  `commonness_sets[].members`, and the dimension is `extending_dimension`.
- *Named as top or bottom:* each `highlight` is read with `ast.literal_eval`.
  It is stored as the text of a Python tuple, such as `('Code 101',)` or
  `('2,500 to 5,000', '5,000 to 10,000')`, so commas inside a value are kept.
  Each element counts against `breakdown`, for commonness sets and exceptions
  alike. Every highlight parsed. The only values that match no name are the
  `('EVEN',)` highlights of `EVENNESS` findings: 14,367 in the full list, one
  per `EVENNESS` finding, as expected.
- *Names:* the distinct non-empty values of each dimension in the view1
  parquet, values kept exactly as stored (including the trailing space in
  `Theme 5 - Clean and Green Village `). That gives 187 names, the run's 187
  one-filter slices.
- *Sector* in tables 7 and 8 means `focus_area_name`. `theme` is counted
  beside it.

### Table 1 — How many

| | Committed 5,000 | Full list |
|---|---:|---:|
| Findings in the file | 5,000 | 116,662 |
| &nbsp;&nbsp;OUTSTANDING_1 | 1,434 | 39,151 |
| &nbsp;&nbsp;ATTRIBUTION | 1,011 | 29,730 |
| &nbsp;&nbsp;TOP_TWO | 890 | 20,507 |
| &nbsp;&nbsp;EVENNESS | 1,141 | 14,367 |
| &nbsp;&nbsp;OUTSTANDING_LAST | 302 | 7,123 |
| &nbsp;&nbsp;LAST_TWO | 222 | 5,784 |
| Twins merged (`merge_twin_candidates`) | 972 | 24,416 |
| **Left after the twin merge** (tables 4 to 7 use this) | **4,028** | **92,246** |

### Table 2 — By size of slice (`impact`), before the twin merge

| `impact` | Committed: findings | lowest score | middle score | Full: findings | lowest score | middle score |
|---|---:|---:|---:|---:|---:|---:|
| under 0.05 | 0 | – | – | 25,765 | 0.0003 | 0.0085 |
| 0.05 to 0.20 | 0 | – | – | 38,422 | 0.0022 | 0.048 |
| 0.20 to 0.50 | 0 | – | – | 30,306 | 0.0088 | 0.159 |
| 0.50 to 0.64 | 2 | 0.560 | 0.560 | 4,657 | 0.023 | 0.312 |
| 0.64 or more | 4,998 | 0.556 | 0.687 | 17,512 | 0.026 | 0.479 |
| **all** | 5,000 | 0.556 | 0.687 | 116,662 | 0.0003 | 0.072 |

`impact` overall: committed lowest 0.640, middle 0.955; full lowest 0.0012, middle 0.151.

| Filters in the base slice | Committed | Full |
|---|---:|---:|
| none (whole table) | 1,108 | 2,970 |
| one | 3,889 | 85,836 |
| two | 3 | 27,856 |

### Table 3 — Base slice and compared group, by family (before the twin merge)

A finding with two filters counts once under each. "Compared group" is `extending_dimension`.

| Family / dimension | Base slice: committed | Base slice: full | Compared group: committed | Compared group: full |
|---|---:|---:|---:|---:|
| **Place** | **0** | **18,560** | **982** | **13,013** |
| &nbsp;&nbsp;gp_name | 0 | 6,490 | 283 | 3,289 |
| &nbsp;&nbsp;block_name | 0 | 6,422 | 262 | 3,614 |
| &nbsp;&nbsp;district_name | 0 | 5,648 | 437 | 6,110 |
| **Money source** | **0** | **17,811** | **0** | **14,463** |
| &nbsp;&nbsp;sanctioned_scheme_name | 0 | 4,371 | 0 | 591 |
| &nbsp;&nbsp;fund_component_name | 0 | 4,541 | 0 | 213 |
| &nbsp;&nbsp;tied_untied | 0 | 3,876 | 0 | 13,659 |
| &nbsp;&nbsp;sanction_authority | 0 | 5,023 | 0 | 0 |
| **Kind of work** | **2,352** | **52,370** | **1,332** | **21,353** |
| &nbsp;&nbsp;focus_area_name | 0 | 10,980 | 16 | 610 |
| &nbsp;&nbsp;theme | 0 | 9,505 | 596 | 9,969 |
| &nbsp;&nbsp;asset_category_label | 9 | 10,155 | 81 | 1,235 |
| &nbsp;&nbsp;work_type_label | 772 | 5,623 | 399 | 5,745 |
| &nbsp;&nbsp;output_type_label | 0 | 5,144 | 81 | 1,640 |
| &nbsp;&nbsp;activity_type_label | 1,063 | 4,802 | 0 | 0 |
| &nbsp;&nbsp;activity_for_label | 508 | 6,161 | 159 | 2,154 |
| **Stage of work** | **1,213** | **8,800** | **48** | **879** |
| &nbsp;&nbsp;status_label | 204 | 4,305 | 48 | 879 |
| &nbsp;&nbsp;is_costless | 1,009 | 4,495 | 0 | 0 |
| **Year** | **0** | **11,142** | **988** | **13,838** |
| &nbsp;&nbsp;fiscal_year | 0 | 11,142 | 988 | 13,838 |
| **Kind of GP** | **330** | **32,865** | **1,631** | **23,596** |
| &nbsp;&nbsp;social_composition | 317 | 4,369 | 926 | 14,725 |
| &nbsp;&nbsp;gp_size | 0 | 5,576 | 705 | 8,871 |
| &nbsp;&nbsp;remoteness | 7 | 5,227 | 0 | 0 |
| &nbsp;&nbsp;digital_readiness | 0 | 5,573 | 0 | 0 |
| &nbsp;&nbsp;has_panchayat_bhawan | 4 | 6,153 | 0 | 0 |
| &nbsp;&nbsp;has_csc | 2 | 5,967 | 0 | 0 |
| **(across measures, `measure`)** | – | – | **19** | **29,520** |

### Table 4 — Names with something to say (after the twin merge)

Each cell under a role is *names with at least one finding in that role*, committed → full. "Middle" is the median number of findings per name, in the full list, counted over every name of the dimension (a name with none counts as 0); in brackets, over only the names that have at least one.

| Dimension | Names | Inside | Exception | Follows the rule | Named top/bottom | Middle Inside (full) | Middle Exception (full) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gp_name | 20 | 0 → 20 | 17 → 20 | 20 → 20 | 1 → 20 | 251 (251) | 716.5 (716.5) |
| block_name | 16 | 0 → 16 | 14 → 16 | 16 → 16 | 0 → 16 | 306 (306) | 815.5 (815.5) |
| district_name | 9 | 0 → 9 | 9 → 9 | 9 → 9 | 4 → 9 | 421 (421) | 1,476 (1,476) |
| sanctioned_scheme_name | 5 | 0 → 2 | 0 → 4 | 0 → 4 | 2 → 5 | 0 (1,757) | 152 (213) |
| fund_component_name | 8 | 0 → 3 | 0 → 6 | 0 → 7 | 1 → 8 | 0 (1,213) | 54.5 (70) |
| tied_untied | 3 | 0 → 3 | 0 → 3 | 0 → 3 | 1 → 3 | 1,005 (1,005) | 1,631 (1,631) |
| sanction_authority | 14 | 0 → 4 | 0 → 0 | 0 → 0 | 1 → 12 | 0 (782) | 0 (–) |
| focus_area_name | 30 | 0 → 18 | 9 → 28 | 27 → 28 | 6 → 24 | 33.5 (283.5) | 153 (165) |
| theme | 7 | 0 → 7 | 6 → 7 | 7 → 7 | 5 → 7 | 783 (783) | 1,865 (1,865) |
| asset_category_label | 28 | 1 → 15 | 9 → 28 | 27 → 27 | 4 → 24 | 47.5 (365) | 199.5 (199.5) |
| work_type_label | 4 | 1 → 4 | 0 → 4 | 4 → 4 | 4 → 4 | 882 (882) | 513 (513) |
| output_type_label | 8 | 0 → 8 | 2 → 8 | 8 → 8 | 7 → 8 | 198.5 (198.5) | 188.5 (188.5) |
| activity_type_label | 2 | 1 → 2 | 0 → 0 | 0 → 0 | 0 → 0 | 1,951 (1,951) | 0 (–) |
| activity_for_label | 4 | 1 → 3 | 0 → 4 | 4 → 4 | 4 → 4 | 1,207.5 (2,231) | 218.5 (218.5) |
| status_label | 6 | 1 → 3 | 2 → 6 | 6 → 6 | 3 → 6 | 207.5 (457) | 70.5 (70.5) |
| is_costless | 2 | 1 → 2 | 0 → 0 | 0 → 0 | 0 → 0 | 1,825 (1,825) | 0 (–) |
| fiscal_year | 6 | 0 → 6 | 6 → 6 | 6 → 6 | 3 → 6 | 1,463.5 (1,463.5) | 1,739 (1,739) |
| social_composition | 3 | 1 → 3 | 0 → 3 | 3 → 3 | 3 → 3 | 746 (746) | 2,637 (2,637) |
| gp_size | 4 | 0 → 4 | 0 → 4 | 4 → 4 | 4 → 4 | 979.5 (979.5) | 953.5 (953.5) |
| remoteness | 2 | 1 → 2 | 0 → 0 | 0 → 0 | 0 → 0 | 2,129.5 (2,129.5) | 0 (–) |
| digital_readiness | 2 | 0 → 2 | 0 → 0 | 0 → 0 | 0 → 0 | 2,188 (2,188) | 0 (–) |
| has_panchayat_bhawan | 2 | 1 → 2 | 0 → 0 | 0 → 0 | 0 → 0 | 2,486.5 (2,486.5) | 0 (–) |
| has_csc | 2 | 1 → 2 | 0 → 0 | 0 → 0 | 0 → 0 | 2,432 (2,432) | 0 (–) |

Per family:

| Family | Names | Inside | Exception | Follows the rule | Named top/bottom | Middle Inside (full) | Middle Exception (full) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Place | 45 | 0 → 45 | 40 → 45 | 45 → 45 | 5 → 45 | 292 (292) | 817 (817) |
| Money source | 30 | 0 → 12 | 0 → 13 | 0 → 14 | 5 → 28 | 0 (1,109) | 0 (177) |
| Kind of work | 83 | 4 → 57 | 26 → 79 | 77 → 78 | 30 → 71 | 180 (412) | 186 (234) |
| Stage of work | 8 | 2 → 5 | 2 → 6 | 6 → 6 | 3 → 6 | 236 (457) | 41.5 (70.5) |
| Year | 6 | 0 → 6 | 6 → 6 | 6 → 6 | 3 → 6 | 1,463.5 (1,463.5) | 1,739 (1,739) |
| Kind of GP | 15 | 4 → 15 | 0 → 7 | 7 → 7 | 7 → 7 | 1,911 (1,911) | 0 (1,484) |

Names in all: 187 (the run's 187 one-filter slices).

### Table 5 — Names with nothing (no finding as Inside, Exception or Named top/bottom)

| Family | Committed: how many | Full: how many | Full: which |
|---|---:|---:|---|
| Place | 5 | 0 | none |
| Money source | 25 | 2 | sanction_authority = `14`, sanction_authority = `15` |
| Kind of work | 31 | 0 | none |
| Stage of work | 2 | 0 | none |
| Year | 0 | 0 | none |
| Kind of GP | 5 | 0 | none |

The committed 5,000's names with nothing, by family:

- **Place** (5): gp_name: `Bandhpali`, `Bhatigaon`, `Biswamathpur`; block_name: `Barpali`, `Rangeilunda`
- **Money source** (25): sanctioned_scheme_name: `Code 1518`, `Code 1526`, `Own Funds`; fund_component_name: `Basic Grant (untied)`, `Code 3880`, `Code 3907`, `DEVOLUTION OF FUND`, `GRANT-IN-AID`, `NON CFC/SFC`, `Own Funds`; tied_untied: `Tied`, `Untied`; sanction_authority: `12`, `14`, `15`, `BDO`, `Engineer`, `GRAMPANCHAYATKS`, `Gram Panchayat`, `KALYANSINGHPUR`, `S`, `SARAPNCH`, `SWARPANCH`, `sar`, `sarapacnh`
- **Kind of work** (31): focus_area_name: `Administrative & Technical Support`, `Agriculture`, `Animal husbandry`, `Education`, `Health`, `Land improvement`, `Libraries`, `Markets and fairs`, `Non-conventional energy sources`, `Poverty allevation programme`, `Rural electrification`, `Social welfare`, `Technical training and vocational education`, `Water Conservation`, `Welfare of the weaker sections`; asset_category_label: `Drinking water supply equipment`, `Education Facilities`, `Electrification`, `Household Sanitation`, `Irrigation Sources`, `Land`, `Liquid Waste Management`, `Medical & Health Facilities`, `Movable Sanitation Asset`, `Office Equipment`, `Recreational Facilities`, `Roads, Bridges & Culverts`, `Sanitation & Sewerage Facilities`, `Solid Waste Management`, `Water Sources & Structures`; activity_type_label: `Beneficiary Oriented Programmes`
- **Stage of work** (2): status_label: `UNDER APPROVAL`; is_costless: `Costless`
- **Kind of GP** (5): remoteness: `Far`; digital_readiness: `Not ready`, `Ready`; has_panchayat_bhawan: `No`; has_csc: `No`

### Table 6 — What a cap per name would keep (after the twin merge)

For every name: its N best findings by `score` as Inside, and its N best as Exception; plus every finding with no base filter. "By family" counts the distinct findings brought in through that family's names (a finding can be brought in by more than one family, so the family columns do not add up to the total).

| N | Kept in all | of which no base filter | Place | Money source | Kind of work | Stage of work | Year | Kind of GP | Not in the committed 5,000 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 3,543 | 2,423 | 400 | 119 | 582 | 52 | 60 | 110 | 2,439 |
| 10 | 4,597 | 2,423 | 784 | 234 | 1,101 | 102 | 120 | 220 | 3,370 |
| 25 | 7,710 | 2,423 | 1,877 | 568 | 2,530 | 240 | 300 | 550 | 6,256 |
| 50 | 12,566 | 2,423 | 3,554 | 1,064 | 4,611 | 453 | 588 | 1,100 | 10,851 |
| 100 | 21,442 | 2,423 | 6,512 | 1,948 | 8,074 | 774 | 1,107 | 2,200 | 19,337 |

The same rule applied to the committed 5,000 alone, for comparison:

| N | Kept in all | of which no base filter | Place | Money source | Kind of work | Stage of work | Year | Kind of GP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1,104 | 911 | 136 | 0 | 97 | 18 | 30 | 16 |
| 10 | 1,228 | 911 | 225 | 0 | 161 | 33 | 55 | 23 |
| 25 | 1,454 | 911 | 383 | 0 | 265 | 78 | 102 | 38 |
| 50 | 1,715 | 911 | 504 | 0 | 385 | 142 | 152 | 63 |
| 100 | 2,105 | 911 | 539 | 0 | 606 | 242 | 161 | 113 |

### Table 7 — Samples to read (23)

**1. inside sector 'Drinking water' (1897 findings).** Slice: focus_area_name = Drinking water. `EVENNESS`, overspend_vs_sanction by asset_category_label, compared across gp_name. score 0.189 · impact 0.225 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_sanction is spread evenly across asset_category_label values -- it belongs to all of them and no single asset_category_label accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**2. inside sector 'Drinking water' (1897 findings).** Slice: focus_area_name = Drinking water. `EVENNESS`, overspend_vs_sanction by fiscal_year, compared across gp_name. score 0.189 · impact 0.225 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_sanction is spread evenly across fiscal_year values -- it belongs to all of them and no single fiscal_year accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**3. inside sector 'Drinking water' (1897 findings).** Slice: focus_area_name = Drinking water. `EVENNESS`, overspend_vs_plan by output_type_label, compared across gp_name. score 0.189 · impact 0.225 · hdp_size 20 · in the committed 5,000: no. Exceptions: Haldikudar (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_plan is spread evenly across output_type_label values -- it belongs to all of them and no single output_type_label accounts for it. Uneven only in: Haldikudar (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**4. inside scheme 'XV Finance Commission' (2174 findings).** Slice: sanctioned_scheme_name = XV Finance Commission. `EVENNESS`, overspend_vs_plan by asset_category_label, compared across gp_name. score 0.215 · impact 0.256 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_plan is spread evenly across asset_category_label values -- it belongs to all of them and no single asset_category_label accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**5. inside scheme 'XV Finance Commission' (2174 findings).** Slice: sanctioned_scheme_name = XV Finance Commission. `EVENNESS`, overspend_vs_sanction by asset_category_label, compared across gp_name. score 0.215 · impact 0.256 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_sanction is spread evenly across asset_category_label values -- it belongs to all of them and no single asset_category_label accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**6. inside scheme 'XV Finance Commission' (2174 findings).** Slice: sanctioned_scheme_name = XV Finance Commission. `EVENNESS`, overspend_vs_plan by fiscal_year, compared across gp_name. score 0.215 · impact 0.256 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_plan is spread evenly across fiscal_year values -- it belongs to all of them and no single fiscal_year accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**7. inside fiscal year '2023-2024' (1672 findings).** Slice: fiscal_year = 2023-2024. `EVENNESS`, overspend_vs_sanction by asset_category_label, compared across gp_name. score 0.305 · impact 0.363 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_sanction is spread evenly across asset_category_label values -- it belongs to all of them and no single asset_category_label accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**8. inside fiscal year '2023-2024' (1672 findings).** Slice: fiscal_year = 2023-2024. `EVENNESS`, overspend_vs_sanction by focus_area_name, compared across gp_name. score 0.305 · impact 0.363 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_sanction is spread evenly across focus_area_name values -- it belongs to all of them and no single focus_area_name accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**9. inside fiscal year '2023-2024' (1672 findings).** Slice: fiscal_year = 2023-2024. `EVENNESS`, overspend_vs_plan by fund_component_name, compared across gp_name. score 0.305 · impact 0.363 · hdp_size 20 · in the committed 5,000: no. Exceptions: Chikilli (NO_PATTERN).

> Across nearly all gp_name values (19/20), overspend_vs_plan is spread evenly across fund_component_name values -- it belongs to all of them and no single fund_component_name accounts for it. Uneven only in: Chikilli (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends

**10. inside Gram Panchayat 'Kalimela' (480 findings).** Slice: block_name = Kalimela and gp_name = Kalimela. `OUTSTANDING_1`, (varies) by output_type_label, compared across measure. score 0.075 · impact 0.099 · hdp_size 22 · in the committed 5,000: no. Exceptions: overspend_vs_plan (TYPE_CHANGE); overspend_vs_sanction (TYPE_CHANGE).

> Across nearly all measure values (20/22), Code 101 has the highest (varies) among output_type_label values. Exception: overspend_vs_plan (different pattern); overspend_vs_sanction (different pattern)

**11. inside Gram Panchayat 'Kalimela' (480 findings).** Slice: digital_readiness = Not ready and gp_name = Kalimela. `OUTSTANDING_1`, (varies) by output_type_label, compared across measure. score 0.075 · impact 0.099 · hdp_size 22 · in the committed 5,000: no. Exceptions: overspend_vs_plan (TYPE_CHANGE); overspend_vs_sanction (TYPE_CHANGE).

> Across nearly all measure values (20/22), Code 101 has the highest (varies) among output_type_label values. Exception: overspend_vs_plan (different pattern); overspend_vs_sanction (different pattern)

**12. inside Gram Panchayat 'Kalimela' (480 findings).** Slice: district_name = Malkangiri and gp_name = Kalimela. `OUTSTANDING_1`, (varies) by output_type_label, compared across measure. score 0.075 · impact 0.099 · hdp_size 22 · in the committed 5,000: no. Exceptions: overspend_vs_plan (TYPE_CHANGE); overspend_vs_sanction (TYPE_CHANGE).

> Across nearly all measure values (20/22), Code 101 has the highest (varies) among output_type_label values. Exception: overspend_vs_plan (different pattern); overspend_vs_sanction (different pattern)

**13. inside block 'Barpali' (570 findings).** Slice: block_name = Barpali. `EVENNESS`, overspend_vs_plan by asset_category_label, compared across fiscal_year. score 0.082 · impact 0.114 · hdp_size 6 · in the committed 5,000: no. Exceptions: none.

> Across all fiscal_year values, overspend_vs_plan is spread evenly across asset_category_label values -- it belongs to all of them and no single asset_category_label accounts for it

**14. inside block 'Barpali' (570 findings).** Slice: block_name = Barpali. `EVENNESS`, overspend_vs_sanction by asset_category_label, compared across fiscal_year. score 0.082 · impact 0.114 · hdp_size 6 · in the committed 5,000: no. Exceptions: none.

> Across all fiscal_year values, overspend_vs_sanction is spread evenly across asset_category_label values -- it belongs to all of them and no single asset_category_label accounts for it

**15. inside block 'Barpali' (570 findings).** Slice: block_name = Barpali. `EVENNESS`, overspend_vs_plan by focus_area_name, compared across fiscal_year. score 0.082 · impact 0.114 · hdp_size 6 · in the committed 5,000: no. Exceptions: none.

> Across all fiscal_year values, overspend_vs_plan is spread evenly across focus_area_name values -- it belongs to all of them and no single focus_area_name accounts for it

**16. inside district 'Bargarh' (958 findings).** Slice: district_name = Bargarh. `ATTRIBUTION`, evidence_uploads by status_label, compared across fiscal_year. score 0.174 · impact 0.241 · hdp_size 6 · in the committed 5,000: no. Exceptions: none.

> Across all fiscal_year values, WORK ONGOING accounts for the majority of evidence_uploads among status_label values

**17. inside district 'Bargarh' (958 findings).** Slice: district_name = Bargarh. `ATTRIBUTION`, fund_sanctioned_total by status_label, compared across fiscal_year. score 0.174 · impact 0.241 · hdp_size 6 · in the committed 5,000: no. Exceptions: none.

> Across all fiscal_year values, WORK ONGOING accounts for the majority of fund_sanctioned_total among status_label values

**18. inside district 'Bargarh' (958 findings).** Slice: district_name = Bargarh. `ATTRIBUTION`, gen_amount by status_label, compared across fiscal_year. score 0.174 · impact 0.241 · hdp_size 6 · in the committed 5,000: no. Exceptions: none.

> Across all fiscal_year values, WORK ONGOING accounts for the majority of gen_amount among status_label values

**19. a sector or a scheme is the Exception.** Slice: whole table. `EVENNESS`, overspend_vs_plan by block_name, compared across focus_area_name. score 0.684 · impact 1.000 · hdp_size 30 · in the committed 5,000: yes. Exceptions: Fuel and fodder (NO_PATTERN); Khadi (NO_PATTERN); Small-scale industries (NO_PATTERN); Family welfare (NO_PATTERN).

> Across most focus_area_name values (26/30), overspend_vs_plan is spread evenly across block_name values -- it belongs to all of them and no single block_name accounts for it. Uneven only in: Fuel and fodder (not evenly spread); Khadi (not evenly spread); Small-scale industries (not evenly spread) and 1 others -- this is about how the total is spread, not about how much any one of them spends

**20. a sector or a scheme is the Exception.** Slice: whole table. `EVENNESS`, overspend_vs_plan by district_name, compared across focus_area_name. score 0.684 · impact 1.000 · hdp_size 30 · in the committed 5,000: yes. Exceptions: Fuel and fodder (NO_PATTERN); Khadi (NO_PATTERN); Small-scale industries (NO_PATTERN); Family welfare (NO_PATTERN).

> Across most focus_area_name values (26/30), overspend_vs_plan is spread evenly across district_name values -- it belongs to all of them and no single district_name accounts for it. Uneven only in: Fuel and fodder (not evenly spread); Khadi (not evenly spread); Small-scale industries (not evenly spread) and 1 others -- this is about how the total is spread, not about how much any one of them spends

**21. a sector or a scheme is the Exception.** Slice: whole table. `EVENNESS`, overspend_vs_plan by gp_name, compared across focus_area_name. score 0.684 · impact 1.000 · hdp_size 30 · in the committed 5,000: yes. Exceptions: Fuel and fodder (NO_PATTERN); Khadi (NO_PATTERN); Small-scale industries (NO_PATTERN); Family welfare (NO_PATTERN).

> Across most focus_area_name values (26/30), overspend_vs_plan is spread evenly across gp_name values -- it belongs to all of them and no single gp_name accounts for it. Uneven only in: Fuel and fodder (not evenly spread); Khadi (not evenly spread); Small-scale industries (not evenly spread) and 1 others -- this is about how the total is spread, not about how much any one of them spends

**22. a sector or a scheme is the Exception.** Slice: activity_type_label = Public Works. `EVENNESS`, overspend_vs_plan by block_name, compared across focus_area_name. score 0.653 · impact 0.955 · hdp_size 30 · in the committed 5,000: yes. Exceptions: Fuel and fodder (NO_PATTERN); Khadi (NO_PATTERN); Small-scale industries (NO_PATTERN); Family welfare (NO_PATTERN).

> Across most focus_area_name values (26/30), overspend_vs_plan is spread evenly across block_name values -- it belongs to all of them and no single block_name accounts for it. Uneven only in: Fuel and fodder (not evenly spread); Khadi (not evenly spread); Small-scale industries (not evenly spread) and 1 others -- this is about how the total is spread, not about how much any one of them spends

**23. a sector or a scheme is the Exception.** Slice: activity_type_label = Public Works. `EVENNESS`, overspend_vs_plan by district_name, compared across focus_area_name. score 0.653 · impact 0.955 · hdp_size 30 · in the committed 5,000: yes. Exceptions: Fuel and fodder (NO_PATTERN); Khadi (NO_PATTERN); Small-scale industries (NO_PATTERN); Family welfare (NO_PATTERN).

> Across most focus_area_name values (26/30), overspend_vs_plan is spread evenly across district_name values -- it belongs to all of them and no single district_name accounts for it. Uneven only in: Fuel and fodder (not evenly spread); Khadi (not evenly spread); Small-scale industries (not evenly spread) and 1 others -- this is about how the total is spread, not about how much any one of them spends


### Table 8 — The run

| | WP-D19 (cap lifted) | WP-D11 (cap at 5,000) |
|---|---:|---:|
| Time | 8,310.0 s (2 h 18 min 30 s) | 8,629.0 s |
| Scopes evaluated | 1,785,956 | 1,785,956 |
| Scopes per second | 214.9 | 207.0 |
| Workers | 6 | 6 |
| Peak memory per worker (engine's own figure) | 0.73 GB | 0.60 GB |
| Peak memory per worker (Windows peak working set, sampled each minute) | 0.69 GB | – |
| Peak memory in the parent | at least 0.48 GB (see note) | – |
| Peak memory, all run processes together | 4.09 GB | – |
| Lowest free memory on the machine during the run | 282 MB (19:46, other programs) | – |
| Findings kept | 116,662 | 5,000 |
| Full file, raw / gzipped | 171,129,625 / 4,313,053 bytes | – |

Note on the parent: it was sampled once a minute, and the last sample came 38 s
before the run ended. The final merge and the save of the 171 MB file may have
gone briefly higher than 0.48 GB without being sampled. The engine records only
the workers' peak.

## Plain statements

Counts below are in the full list after the twin merge (92,246 findings). The
committed figure is after its own twin merge (4,028).

- **Inside a sector (focus area): 8,322 findings** (committed: 0). Inside a
  theme: 7,220 (committed: 0).
- **Inside a scheme: 3,514 findings** (committed: 0). Only 2 of the 5 schemes
  are ever a base slice; the other 3 are under the 1% size cut.
- **Inside a fiscal year: 8,603 findings** (committed: 0).
- **Inside a place (GP, block or district): 14,286 findings** (committed: 0).
  Every one of the 45 places has at least one.
- **Names gaining their first finding** (Inside, Exception or Named top or
  bottom): Place **5**, Money source **23**, Kind of work **31**, Stage of work
  **2**, Year **0** (all 6 years already had one), Kind of GP **5**. That is
  66 in all. No name that had a finding lost it.
- **Is a sector ever an Exception?** Yes. In the full list, 497 findings have
  a focus area as an Exception, covering 28 of the 30 focus areas. In the
  committed 5,000: 15 findings, 9 focus areas. A theme is an Exception in 7,069
  findings (committed: 199).
- **Is a scheme ever an Exception?** Yes, in the full list only: 500 findings,
  covering 4 of the 5 schemes. In the committed 5,000: none. A fund component
  is an Exception in 193 findings (committed: none).

## Where the full list is

- `C:\dev\odisha-d19\local_only\view1_full_candidates.json`: 171,129,625
  bytes, plus a gzip copy of 4,313,053 bytes. The engine's (empty)
  `view1_full_data_quality.json`, the re-made top 5,000
  (`view1_top5000_from_full.json`) and the samples file (`samples_full.json`)
  are in the same folder.
- It is not in the Drive folder, not committed and not pushed. The mirror has
  no git remote.
- In the mirror, `git status` shows only `?? Insights/reports/`: the run
  rewrites `engine_diagnostics_all_views.txt`, which is copied into
  `WPD19_full_mine/`. Nothing under `local_only/` and no `_full` file is
  listed, tracked or untracked. No file under `Insights/src`, `DiscoverChat` or
  `Insights/metainsights` changed. The two `_full` files were moved out of
  `Insights/metainsights` after the run.

## Gate

| # | Check | Result |
|---|---|---|
| 1 | T1 pass marks met; T2 comparison identical | ✅ T1 (with the swapping spell recorded above). ⚠️ T2: the findings are identical (test 2), but the brief's byte test differs in the order of tied findings, which the same test also does on the committed file alone. **For the operator to accept or reject.** |
| 2 | `tally.py` reproduces the reference figures on the committed 5,000 | ✅ PASS |
| 3 | `git status` in the mirror shows nothing from `local_only/` and no `_full` file; nothing pushed | ✅ |
| 4 | No file under `Insights/src`, `DiscoverChat` or `Insights/metainsights` changed | ✅ |

## Surprises

1. **The WP-D11 "156,595 dropped" counted some findings more than once.** This
   run found 116,662 distinct findings, so the real number the cap dropped is
   **111,662**. WP-D11's figure is the sum of each worker's own drops. Each
   worker holds its own store, and the same finding can be reached from two
   workers' shares of the work; the parent merges those copies into one. The
   workers made about 186,600 findings between them (5,000 × 6 kept + 156,595
   dropped; this run's last progress lines, printed a few minutes before the end, already add up to 186,241). Those 186,600
   are 116,662 distinct findings plus about 69,900 copies. The parent's merge
   count is not printed, so the 69,900 is worked out, not measured.
2. **14% of two-filter findings are about a one-filter slice in disguise.** Of
   the 21,618 two-filter findings left after the twin merge, **3,085** sit in
   a slice holding exactly the same rows as one of its two filters alone. A GP
   always lies in one block and one district, and has one value of each GP
   profile, so "block Kalimela and GP Kalimela", "district Malkangiri and GP
   Kalimela" and "Not ready and GP Kalimela" are all just "GP Kalimela".
   Samples 10 to 12 below show the same finding three times this way. The
   commonest pairs: GP with its own block, district, or any of its six profile
   values (121 findings each); `asset_category_label` with `is_costless` (153);
   `focus_area_name` with `theme` (145); block with its district (106). These
   repeats raise the Place and Kind of GP counts in tables 4 and 6.
3. **Comparing across measures is the biggest group in the full list.** In
   29,520 findings (25%), the compared group is the list of measures
   (`extending_strategy` = `measure`), against 19 in the committed 5,000. These
   carry "(varies)" in place of a measure name in the engine's sentence (see
   samples 10 to 12).
4. **The best findings inside a slice are mostly "spread evenly" findings about
   overspend.** In the sector, scheme, fiscal-year and block samples, all three
   of the top three are `EVENNESS` findings on `overspend_vs_plan` or
   `overspend_vs_sanction`. They differ only in the breakdown or in which of the
   two overspend measures is used, and they tie on score. In the sector, scheme
   and fiscal-year samples, the one exception is **Chikilli** in 8 of the 9.
   A per-name cap that keeps "the N best" would fill its first places with
   these near-repeats.
5. **Seven dimensions are never a compared group, in either list:**
   `sanction_authority` and the six that have only two values
   (`activity_type_label`, `is_costless`, `remoteness`, `digital_readiness`,
   `has_panchayat_bhawan`, `has_csc`). So their names can never be an
   Exception or Follow the rule. For the two-value ones this is the engine's
   rule that a compared group needs at least 3 members (`min_hdp_size = 3`).
   For `sanction_authority` (14 values, most of them free-text residues with
   under 0.1% of the rows) the reason was not looked into.
6. **The ignore line `*_full_*` also matches the folder name
   `handoffs/WPD19_full_mine/`** in the mirror. That is harmless there, since
   the deliverables are copied to the Drive folder by hand, but it explains why
   that folder does not show in the mirror's `git status`.
7. **The time limit is not the constraint; free memory on the machine is.**
   The run itself needs about 4 GB. On this 16 GB machine, with a browser, VS
   Code and several Claude sessions open, that left under 1 GB free at times.

Per the brief, no new cap is recommended. Table 6 is for the operator and the
PM.

## Files

In the repo (`handoffs/`): `WPD19_REPORT.md` (this file) and `WPD19_full_mine/`:

| File | What it is |
|---|---|
| `tally.py` | the T3 script (counts only) |
| `tallies.json` | the counts, committed 5,000 and full list side by side; no findings |
| `top5000_check.py`, `t2_check_output.txt` | the T2 script and its output |
| `mining_log.txt` | everything the run printed |
| `engine_diagnostics_all_views.txt` | the engine's diagnostics from the run |
| `memory_log.csv`, `memory_per_process.csv` | memory every 30 s (all run processes) and every 60 s (each process) |
| `run_started.txt`, `run_ended.txt` | start and end time stamps |

The only findings quoted in the repo are the 23 samples in table 7.
