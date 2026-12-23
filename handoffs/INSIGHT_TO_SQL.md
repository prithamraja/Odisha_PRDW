# From a stored insight to its SQL

Each stored finding is turned into one SQL file. Running that file gives the summary table behind the insight. The same record and the same engine settings must always give the same file, byte for byte.

**One rule: show everything in the table.** That means every place or category, every amount and every time scale. The table is not narrowed to what the insight mentions.

Tested 2026-12-22 on every finding in both feeds. See **Check** below.

## Input

1. **Six fields of the finding record**, from one entry of `Insights/metainsights/global_feed.json` → `feed[]`:

   | Field | What it says | Example |
   |---|---|---|
   | `view` | which table | `view3` (GP Performance) |
   | `base_subspace` | the slice (filters; empty = whole table) | `[]` |
   | `measure` | the amount | `sanctioned_total` |
   | `breakdown` | the split | `fiscal_year` |
   | `extending_strategy` | the kind of comparison | `subspace` |
   | `extending_dimension` | what is compared across | `district_name` |

2. **The engine settings for that view**: `VIEW_CONFIGS[view]` in `Insights/src/phase5b_report.py`. These give:
   - the table file (`parquet_path`)
   - every amount (`measure_names`)
   - every time scale (`temporal_dimensions`)
   - for each amount, whether it is totalled or averaged (`get_agg`) and which column it reads (`get_column`)

Nothing else is read: no member lists, wording, scores or AI.

## Steps

1. **Table.** Use `views_prdw/` + the file name of `parquet_path`. The path is relative to `Insights/`, or to the folder `DISCOVER_VIEWS_DIR` names if that setting is used.
2. **Amount(m).** Write `AVG(col)` if `get_agg(m) == "avg"`, else `SUM(col)`, where `col = get_column(m)`. Example: `payment_amount_mean` → `AVG(payment_amount)`.
3. **Filters.**
   - Each `base_subspace` pair becomes `col = 'value'`, sorted by column name. Every filter column is text, so values are always quoted; double any `'` inside a value.
   - Always add `<split> IS NOT NULL`. When comparing across places or categories, also add `<extending_dimension> IS NOT NULL`.
4. **Shape.** Pick it from `extending_strategy`. The split always runs down the side.

   | `extending_strategy` | Rows (split) | Columns |
   |---|---|---|
   | `subspace` (compared across places or categories) | `breakdown` | every value of `extending_dimension`, A–Z, via `PIVOT … ON <extending_dimension> USING Amount(measure) GROUP BY <breakdown>` |
   | `measure` (compared across amounts) | `breakdown` | every amount in `measure_names`, in settings order: `Amount(m) AS "m"` |
   | `breakdown` (compared across time scales) | one statement per time scale in `temporal_dimensions`, in settings order; the time scale is the split | a single column, `Amount(measure)` |

5. **Order.** Every statement is ordered by the split: `ORDER BY <breakdown>` for the pivot, `GROUP BY 1 ORDER BY 1` for the others. Text order is time order for `fiscal_year` (`2020-2021`), `quarter` (`2020-Q2`) and `month` (`2020-04`).
6. **Column names** in the amounts and time-scale shapes are quoted, e.g. `"sanctioned_total"`; double any `"` inside a name.
7. **Header.** The file starts with one comment line: the finding id, view, slice, amount, split and what is compared across.
8. **File name and id.**
   - The file is `<view>_<id>.sql`.
   - The id is the first 12 hex characters of SHA-256 over the six fields as JSON, with `base_subspace` pairs sorted, keys sorted, separators `(",", ":")`, UTF-8 and no ASCII escaping.
   - The file is written in UTF-8 with `\n` line ends. If it is kept in git, mark `*.sql` as `eol=lf`, because this repo's autocrlf setting changes line ends.

## Example

Insight: *"Sanctioned amounts declined over the six-year period in five of the nine sample districts…"*

```sql
-- finding 0e551cb10c35 | view3 | slice: whole table | amount: sanctioned_total | split: fiscal_year | compared across: district_name

PIVOT (
  SELECT * FROM 'views_prdw/view3_gp_performance.parquet'
  WHERE fiscal_year IS NOT NULL
    AND district_name IS NOT NULL
)
ON district_name
USING SUM(sanctioned_total)
GROUP BY fiscal_year
ORDER BY fiscal_year;
```

The result has 6 rows (years) and all 9 districts as columns, A–Z. The numbers are raw rupees: turning them into lakh or crore is a display step, not part of the SQL.

## Where SQL and the engine differ

1. **A blank cell stays blank.** If every row behind a cell is blank, SQL gives `NULL`; the engine added the blanks up as `0`. Show these as "no record". Across both feeds this affects 209 cells in 5 findings, e.g. Chikilli, which has no sanction records at all. This is the "blank cells added up as zero" fault, change 2 in `DISCOVER_CHANGES_FOR_ALL_DEPLOYMENTS.md`.
2. **Rows with a blank split value are left out.** The engine leaves them out too. Example: page finding rank 21, where `tied_untied` is blank in some rows.
3. **A table can be wider than what the engine compared.** That happens when amounts are added to the settings after mining. One case: page finding rank 25 (GP Performance, compared across amounts) shows 28 amounts, while the engine compared 18. The 10 extra are averaged amounts added after 1 Sep. Their numbers are correct.

## Check

Every cell the engine compared was checked against `phase2_engine.query_data_scope`, run for the same slice, member and split. The check used the table files in `C:\dev\odisha-d21\Insights\views_prdw\`. It uses the record's member lists to know what the engine compared; the SQL never reads them.

| Feed | Findings | Cells | Wrong | Engine 0 / SQL blank | Tables wider than the engine's comparison |
|---|---|---|---|---|---|
| On the page (1 Sep 2026, commit 5f72f27) | 32 | 4,945 | 0 | 209 | 1 (rank 25) |
| Newer run (11 Sep 2026) | 46 | 5,536 | 0 | 209 | 0 |

Two runs over the page feed gave byte-identical files. No table was missing a column the engine compared. Any build of this step must repeat the same cell-by-cell check.
