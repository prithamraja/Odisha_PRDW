# WP-D26 brief: how much detail should the picker see? (offline test)

**DROPPED on 23 December 2026. Never run. The judge is handled in `WPD26_scoring_judge.md`.**

**Written:** 23 December 2026 by the PM, from decisions made with the operator that day.
**For:** the implementation agent.
**Builds on:** WP-D22 (the picker, `handoffs/WPD22_small_model_picker.md` and `WPD22_REPORT.md`), WP-D23 (the list) and WP-D25. Read the WP-D22 pair first. Where they differ from this brief, this brief wins.
**Start only when WP-D25 is finished and merged.** It works in the same clone.

## Goal

The picker reads a list of facts and insights and chooses 8 lines in order, plus 17 in support. Today each line is one sentence. Facts carry amounts; insights do not, so an insight about Rs 5 lakh reads the same as one about Rs 4 crore.

Test the same questions three ways:

| Version | Each fact | Each insight |
|---|---|---|
| **A. Lines only** | its line | its line |
| **B. With figures** | its line | its line, then the figures for the place and for all GPs together |
| **C. All the detail** | its line, then all its attached detail | its line, then all its attached detail (supporting findings and both sets of figures) |

Kalimela's list is about 2,900 tokens in A, 7,600 in B and 18,600 in C.

## The operator's decisions

1. **If C does at least as well as the others, we use C.** It is also the simpler design: picker and writer read the same material. If C does worse, we use B, unless A beats it.
2. A good pick is judged on **order**, not only on what is chosen (keys below).
3. Insights are expected only where they help. Never penalise a pick for choosing few insights.
4. The model is Gemma 4 31B without reasoning. Other models are a later question.
5. The writer still gets the full detail for the 8, and one line each for the 17, in every version.

## Out of scope

The reading step (use the perfect reading: the names and topics in the keys), opening a part (Call 3), the writer, the live service, the mining, and changing what is on the list.

## Rules for the package

1. **Nothing live changes.** Work only in `DiscoverChat/picker/`, `Insights/domain_pack_prdw/picker.yaml`, `picker_keys.yaml` and `handoffs/WPD26_REPORT.md`.
2. **Work in the clone** `C:\dev\odisha-d23`, branch `report_tests`, never in the Drive folder. Leave its untracked reports alone.
3. **Data and raw model logs stay in** `local_only\`, never committed. Name new run files `d26_...`; overwrite nothing. Check `git status` and `git diff --cached --stat` before every commit.
4. **Commit on `report_tests`. Never push. Never touch `master`.** Bring commits to the Drive repository by fetching from the clone and merging with `--ff-only`. If that fails, stop and report; do not force, reset, stash or clean. The Drive folder holds other sessions' untracked files: do not add, move, change or delete them.
5. **Money.** Hard limit **USD 0.30** in total (108 calls, expected about 0.15). Fresh log folder, stop limit 0.30. Check the OpenRouter balance first and stop if it is under USD 1.50. Pilot 3 calls, one for each version, before the full run. Same key, host and settings as before; never print, log or commit the key. No personal details in requests.
6. **Nothing about Odisha in code or templates.**
7. **Small choices** not covered here: take the simplest option and list it in the report. Anything that would change a decision above: stop and report.
8. End each commit message with `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.

---

## Part 1: the three versions

A setting chooses the version. Detail goes on indented lines under its numbered line, as the writer's hand-over already does. Only the numbered lines can be chosen.

In B, an insight gets at most two indented lines: the place's own figures, then all GPs together. Insights without such figures (mostly "on most measures" ones) stay as they are. When two places are compared, use the figures of the place the insight is about.

### The prompt

The same in all three versions, so that only the list differs. Change the paragraph after "support" to:

```
Facts and Insights count equally. Prefer a line that says something particular about {names} over one that would be true of most {peer_noun}. Where amounts are shown, prefer a line about a large part of the money or the work over one about a small part. Do not choose two lines that say the same thing.
```

"Patterns" becomes "Insights" everywhere in the picker's prompts. When no name is in the question, the second sentence is left out, as now. In C, add after the first sentence of the instruction: `Indented lines are detail about the line above them. Choose by number only.` In B, add the same sentence. In A there are none, so leave it out.

## Part 2: the keys

One entry is one **line** that a good pick needs. Several lines joined by "or" bring the same point: any one of them counts. The numbers are line numbers in the list with a perfect reading, at commit 080f012. Store **addresses**, as WP-D22's keys do, never numbers or figures. Check that each address finds the line meant here; if the list has moved, go by the description.

**First** = should be among picks 1 to 3. **Also** = should be among picks 1 to 8. "(i)" marks an insight.

| Question | First | Also |
|---|---|---|
| K01 Is Laxmipur behind on anything? | Shortfall (1) · Missing records (3) · Sanctioned money (8) | Works with a photo (4) · Stage of work (2) |
| K02 What should I know about Kalimela? | Shortfall (3) · water leads the plan (i: 45 or 46) or Planned cost (1) | Missing records (5) · Stage of work (4) or Works completed by GP (i: 16) · buildings mostly not started (i: 59) |
| K03 Where is money planned but not spent? | Shortfall (1) · Missing records, no sanction record (4) or Approved, not started (7) · Shortfall by GP (9) or by block (17) | Shortfall by sector (13) · Abandoned (11) · Sanctioned money (2) |
| K04 Is drinking water getting its share of the money? | Planned cost (1) · Spending (2) · Shortfall (4) | Planned tied grants (3) or tied grants by sector (i: 21) · Shortfall by GP (11) · Number of activities (7) |
| K05 How is Khordha district doing overall? | Shortfall (3) · Stage of work (4) or planned cost by stage (i: 36) · roads lead its spending (i: 17) or Spending (2) | Sanctioned money (7) · Missing records (5) · Photos uploaded (13) |
| K06 What stands out in Boipariguda? | Shortfall (3) · rural housing outside the themes (i: 32 or 16) · Planned cost (1) | Missing records (5) · Works with a photo (12) |
| K07 How is Biswamathpur performing on spending? | Shortfall (2) · Planned cost (5) · Missing records (6) or planned cost by stage (i: 23) | Sanctioned money (3) · Spending (1) · its clean and green works mostly not started (i: 24) |
| K08 Is Lahunipara block an exception to anything? | Good Governance has the most activities (i: 17) · grey water works (i: 24 or 29) · more of its untied money is under way (i: 18) | Number of activities (6) · Works with a photo (12) · Planned cost (1) · Sanctioned money (7) |
| K09 Compare Khordha and Cuttack districts | Shortfall (3) · Stage of work (4) · Sanctioned money (7) | roads lead spending in both (i: 18 or 19) · Missing records (5) · Works with a photo (12) · Cuttack's abandoned works are household sanitation (i: 59) |
| K10 Compare Kalimela and Bheden | Shortfall (3) · Planned cost (1) or water leads Kalimela's plan (i: 74) · Stage of work (4) | Missing records (5) · Sanctioned money (7) · Bheden's plan is mostly recent (i: 68) · Works with a photo (12) |
| K11 How are untied funds being used? | Spending (2) or Sanctioned money (6) or Shortfall (4) · Spending by sector (7) · infrastructure leads (i: 22 or 33) | share spent by GP (9 or 11) · buildings and roads (i: 28) or by asset type (13, 15, 16 or 17) · Planned untied grants (3) |
| K12 What does the analysis say about photo evidence? | Works with a photo (1) · Works with a photo by GP (10) or by block (13) · Photos uploaded (2) | half of all photos come from one block (i: 64) · Works with a photo by sector (19) · Works with a photo by fund component (16) |

Keep WP-D22's `must` keys as they are; add these beside them.

**A tiny insight**, worked out by code from whatever data is loaded: in the place's own figures behind the insight, the total is under 1% of the place's planned cost (for amounts) or under 30 (for counts of activities, works, trainees and so on). Example: tied grants for maintenance works in Kalimela, Rs 6.3 lakh against a plan of Rs 7.65 crore. With no place named, use the whole table.

## Part 3: the runs and the scores

12 questions, three versions, 3 runs each: 108 calls. Add a free fourth row, **code order** (the first 8 lines and the next 17, no model).

| Score | What it counts |
|---|---|
| 1. Leads right | "First" lines found among picks 1 to 3 |
| 2. In the 8 | "First" and "Also" lines found among picks 1 to 8 |
| 3. In the 25 | the same, among all 25 |
| 4. Tiny insights in the 8, and in the 25 | fewer is better |
| 5. Same thing twice | pairs in the 8 that share the measure, the split and the place |
| 6. Also report | insights in the 8 and in the 25; the key insights found; how far the 3 runs agree on the 8 and on the order; replies that needed repair; WP-D22's old score, for comparison; tokens, seconds and cost |

**The decision.** Add scores 1 and 2 and average the 3 runs. C is "at least as well" if it is not below the best other version by more than the gap between that version's own best and worst run. Say which version wins by this rule, and say so plainly if the differences are too small to mean anything.

Do not tune the prompt after seeing results.

### Checks

Gates and existing tests as in WP-D25. Tests for the three versions on the made-up table; no sample words in code or templates; no list over 60 insights or 20 facts.

## Report

Write `handoffs/WPD26_REPORT.md`, copy it to the Drive folder and leave it uncommitted. **For the operator, who does not write code:** plain English, results first, at most two pages before any appendix.

1. In short: which version wins, by how much, and whether Gemma beats code order.
2. The score table for A, B, C and code order, in total; then leads right and in the 8 for each question.
3. Three worked questions (K01, K02 and K08): the 8 picks in order for each version, in short words, with the key lines marked.
4. What each version got wrong most often.
5. Where a key looks wrong or unfair now that you have seen the picks. Score as written.
6. Your choices, the cost and the time.
