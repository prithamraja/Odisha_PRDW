# WP-D19 brief — re-run the activities-table mining with the cap lifted

**Workstream:** Discover. **Nature: MEASURE ONLY.** One mining run and a set of
counts. No code change, no store rebuild, no model call, no embedding call, no
paid call of any kind. **Authored:** 2026-12-08, from a chat with the operator.
**For:** the operator-controlled implementation agent. **Comes after:** WP-D18.
Nothing else is running on these files.

## Why

The mining of the activities table (`view1`) keeps only its best 5,000 findings
(`RANKING_PREFILTER_CAP`, `Insights/src/phase2_engine.py:1769`). The last full
run (WP-D11, `handoffs/WPD11_REPORT.md` §4) found far more:

| | |
|---|---|
| Findings kept | 5,000 |
| Findings dropped at the cap | 156,595 |
| Data scopes evaluated | 1,785,956 |
| Run time, 6 workers | 8,629 s (2 h 24 min) |

The dropped findings were never written to disk. The score multiplies by the
share of the data a slice covers, so what survived sits only in very big
slices. Measured on the committed file `Insights/metainsights/view1_candidates.json`:

- every one of the 5,000 has `impact` of 0.640 or more;
- their base slices are only: Public Works, Costed, New/Fresh, General public,
  Mixed (social make-up), Activity Approved, and the whole table;
- **no** finding sits inside a sector, a scheme, a fiscal year, a Gram
  Panchayat, a block or a district.

DiscoverChat now reads the full set of findings, not just the top list, so the
cap is no longer harmless. Before anything is changed, the operator wants to
see what the 156,595 hold. This package gets them back and counts them.

## The operator's rule for this package: the full list stays local

1. The full list of findings is **never committed, never pushed, and never
   copied into the Drive repo folder** (`I:\My Drive\...\Odisha_PRDW`).
2. It lives in one place only: `C:\dev\odisha-d19\local_only\`.
3. What may come back to the repo, all small: the report
   (`handoffs/WPD19_REPORT.md`) and the folder `handoffs/WPD19_full_mine/`
   holding the tally script, the run log and one file of counts. The report
   may quote at most 40 sample findings. No file listing findings one by one
   beyond those samples.
4. Before the run, make it impossible to stage the full list by mistake: add
   `local_only/` and `*_full_*` to the mirror's local ignore list
   (`.git/info/exclude` if the mirror is a git working copy). Show the lines
   in the report.

## T0 — set up

1. Make a fresh mirror: export the committed tree (`git archive HEAD`) to
   `C:\dev\odisha-d19`, and copy in the four view parquets from
   `C:\dev\odisha-d15d-pm\Insights\views_prdw\`. **Run from the mirror, never
   from the Drive folder** (`handoffs/WPD11_calibration/README.md` says why).
2. Record the hash of the committed
   `Insights/metainsights/view1_candidates.json` in the mirror. It must be the
   same after the run.
3. Record free memory and free disk before starting. This machine has 12
   cores and 16 GB of memory.

## T1 — the run

```bash
python Insights/src/phase4b_engine.py \
    --views view1 \
    --workers 6 \
    --cache-max-entries 60000 \
    --dedup-max-entries 600000 \
    --top-k 5000000 \
    --suffix _full
```

Send everything it prints to `handoffs/WPD19_full_mine/mining_log.txt`.

- `--top-k 5000000` lifts the cap. The option takes a whole number, so a
  number far above anything the run can find is used. **No code is edited.**
- `--suffix _full` makes the run write `view1_full_candidates.json` and
  `view1_full_data_quality.json`, so the committed 5,000 file is not touched.
- **The two cache flags are not optional.** Without them the run is about six
  times slower and uses several GB per worker; this has already cost one work
  package a false alarm (WP-D11 report §4).
- Leave the time budget at its default for `view1` (36,000 s). Leave the depth
  and the list of dimensions exactly as committed.
- The run also rewrites `Insights/reports/engine_diagnostics_all_views.txt` in
  the mirror. Copy it next to the log.
- You may use more or fewer workers if memory needs it; the work reports show
  the result does not depend on the number of workers. Say what you used.

When it finishes, move both `_full` files to `C:\dev\odisha-d19\local_only\`.
Make a gzip copy of the findings file there and note both sizes.

**What is new in this run, and what to watch.** Lifting the cap adds no work:
the same 1,785,956 scopes are evaluated. What changes is memory. Each worker
now holds every finding it makes, and the parent holds all of them when the
workers' lists are merged. About 160,000 findings are expected. Last time each
worker peaked at 0.60 GB with the cap on.

**STOP and report, changing nothing, if:**

- the run's memory in total passes 12 GB, or the machine starts swapping;
- the run ends at its time budget (the queue was not drained);
- the load line does not read `12,704 rows x 77 cols`.

Do not lower the depth, drop a dimension, or put a smaller cap back to make it
fit. A run that does not fit is a result for the operator, not a thing to work
around.

**Pass marks for T1:** queue drained with time to spare; the log's own counts
of findings kept, dropped and duplicate are quoted in the report; the
committed `view1_candidates.json` has the hash it had before.

## T2 — proof that this is the same mining

The best 5,000 of the full list must be the committed file.

1. Read the full list with the engine's own loader (the one
   `phase5_ranking.py` uses to read a candidates file).
2. Put every finding through the engine's own `TopKStore(k=5000)`
   (`phase2_engine.py`). Import it; do not write your own ordering.
3. Save the result with the engine's own `save_candidates` into `local_only\`.
4. Compare it with the committed `view1_candidates.json`: the same bytes once
   line endings are made the same (the repo has `core.autocrlf=true`).

If they differ, **STOP** and report what differs (how many findings, which
fields). The counts below would then not describe the system that is running.

## T3 — the counts

Write one script, `handoffs/WPD19_full_mine/tally.py`. It takes the path of a
candidates file and writes the tables below. Run it twice: on the committed
5,000 and on the full list. Every table in the report shows the two side by
side. Save the numbers to `handoffs/WPD19_full_mine/tallies.json` (counts
only, no findings).

**First, the script must reproduce these figures on the committed 5,000**
(measured by the PM on 2026-12-08). If it does not, fix the script before
reading the full list.

| | |
|---|---|
| `impact` | lowest 0.640, middle 0.955 |
| `score` | lowest 0.556, middle 0.687 |
| Filters in the base slice | none: 1,108 · one: 3,889 · two: 3 |
| Base slice, by dimension | activity_type_label 1,063 · is_costless 1,009 · work_type_label 772 · activity_for_label 508 · social_composition 317 · status_label 204 · asset_category_label 9 · remoteness 7 · has_panchayat_bhawan 4 · has_csc 2 |
| Compared group (`extending_dimension`) | fiscal_year 988 · social_composition 926 · gp_size 705 · theme 596 · district_name 437 · work_type_label 399 · gp_name 283 · block_name 262 · activity_for_label 159 · asset_category_label 81 · output_type_label 81 · status_label 48 · measure 19 · focus_area_name 16 |
| After merging twins | 4,028 (972 merged), as `retrieval_corpus_stamp.json` records |

**The six families**, used in tables 3 to 6:

| Family | Dimensions |
|---|---|
| Place | gp_name, block_name, district_name |
| Money source | sanctioned_scheme_name, fund_component_name, tied_untied, sanction_authority |
| Kind of work | focus_area_name, theme, asset_category_label, work_type_label, output_type_label, activity_type_label, activity_for_label |
| Stage of work | status_label, is_costless |
| Year | fiscal_year |
| Kind of GP | social_composition, gp_size, remoteness, digital_readiness, has_panchayat_bhawan, has_csc |

**The names.** For each of those dimensions, the distinct values in the
`view1` parquet (empty values left out). One (dimension, value) pair is one
"name".

**The four roles a name can have in a finding:**

| Role | Test |
|---|---|
| Inside | the pair is one of the finding's `base_subspace` filters |
| Exception | `extending_strategy` is `subspace`, `extending_dimension` is the name's dimension, and the value is a `member_label` in `exceptions` |
| Follows the rule | the same, but the value is in a `commonness_sets[].members` list |
| Named as top or bottom | `breakdown` is the name's dimension and the value is in a `highlight` (of a commonness set or of an exception). Highlights are stored as text such as `('Code 101',)`; say in the report how you read them |

**The tables:**

1. **How many.** Findings in the file; by `pattern_type`; and the number left
   after the twin merge the search store uses (`merge_twin_candidates`,
   `Insights/src/phase5_ranking.py:263`; import it). Tables 4 to 7 are made on
   the merged list.
2. **By size of slice.** Number of findings, and lowest and middle `score`,
   for `impact` under 0.05, 0.05 to 0.20, 0.20 to 0.50, 0.50 to 0.64, and 0.64
   or more.
3. **Base slice and compared group.** The two "by dimension" rows of the
   reference table above, for the full list, grouped by family.
4. **Names with something to say.** For each dimension: number of names; how
   many have at least one finding in each of the four roles; the middle number
   of findings per name in the Inside role and in the Exception role. Then the
   same per family.
5. **The names with nothing.** Every name that has no finding as Inside,
   Exception or Named as top or bottom, listed by family.
6. **What a cap per name would keep.** For N = 5, 10, 25, 50, 100: keep, for
   every name, its N best findings by `score` in the Inside role and its N
   best in the Exception role; keep every finding with no base filter. Report
   how many different findings that keeps in all, how many per family, and how
   many of them are not in the committed 5,000.
7. **Samples to read** (at most 40 in all). The three highest-scoring findings
   inside one sector, one scheme, one fiscal year, one Gram Panchayat, one
   block and one district (take the name with the most findings in each); and
   up to five findings where a sector or a scheme is the Exception, if any
   exist. For each: the engine's own sentence (`generate_nl_summary`), `score`,
   `impact`, `hdp_size`, and the exceptions.
8. **The run.** Time, scopes, scopes per second, peak memory per worker and in
   the parent, size of the full file raw and gzipped.

## Gate — green as one set

1. T1 pass marks met; T2 comparison identical.
2. `tally.py` reproduces the reference figures on the committed 5,000.
3. `git status` in the mirror shows nothing from `local_only/` and no `_full`
   file, tracked or untracked-and-listed. Nothing is pushed.
4. No file under `Insights/src`, `DiscoverChat` or `Insights/metainsights` is
   changed.

## Report — `handoffs/WPD19_REPORT.md`

- The command as run, the number of workers, and the T1 and T2 results.
- Tables 1 to 8, the committed 5,000 beside the full list.
- Plain statements, each with its number: how many findings sit inside a
  sector, a scheme, a fiscal year, a place; how many names in each family gain
  their first finding; whether any sector or scheme is ever an Exception.
- Where the full list is, its size, and the ignore lines that keep it out of
  git.
- Anything that surprised you. Do not recommend a new cap; the operator and
  the PM decide that from table 6.

## Not this package

- Changing `RANKING_PREFILTER_CAP`, the score, or any engine code.
- Rebuilding the search store, the breakdowns or the profile sheets; any
  embedding.
- Any change to DiscoverChat, Ask or the front end.
- Mining `view2`, `view3` or `view4` again (their runs dropped nothing).
- Committing, copying to the Drive folder, or pushing the full list.
