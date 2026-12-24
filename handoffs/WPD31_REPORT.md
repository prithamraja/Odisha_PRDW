# WP-D31 report: how the 60 insights are shared out

**24 December 2026.** Both parts are built and committed on `report_tests`, not pushed. Every check in the brief was run. No Gemma or other model was asked anything. The vectors cost USD 0.009.

## 1. What was built

- **Version 4 of the reading prompt is on** (commit `e30c682`, on its own, so it can be undone alone). It has never been run on a model. It asks for the subject, so closeness has something to work with; under `base` every match would go by score. `base` and v1 to v3 can still be chosen in the test bench, with the same prompts as before. No test relied on `base` being on. The checks below use the saved readings of version 3.
- **The matches** (commit `0e0c40e`). All the names together come first, then sets with fewer names, at most 5. The first match gives all it has. The others share the room left by counting down, and spare places are passed on.
- **The order inside a match.** Where the match does not hold the name the subject was read as, half the insight score and half closeness in meaning to the subject. Otherwise the score alone.
- **The vectors.** One for each of the 24,232 insight lines, made in 5 minutes, 99 MB, kept in `local_only/`. This step has to be run again after each data refresh. Vectors that belong to another set of insights, or to another model, are refused.

This works in the picker's code and test bench. Nothing live uses it yet.

| Check | Result |
|---|---|
| 1. New tests | Pass: 43 new tests, 217 picker tests in all |
| 2. The three questions (toilets and roads in Cuttack, drinking water in Laxmipur) | The first 27, 27 and 11 places hold **13 of 14** insights on the subject and **24 of the 24** strongest (the brief: 13 and 23) |
| 3. All 178 asked questions | Facts the same to the letter in all 178. No insight twice. No list over 80 |
| 4. The 12 scored questions | **No wanted line lost.** Found before and after: 65 of 68 with the right names given (`bench coverage`), 62 of 68 on the saved readings |
| 5. Older checks | 52 of 54 gates, with the same two known reds. All 341 older tests pass |

In check 2, "on the subject" means that the line names the sector, one of its asset types or its theme. That is my reading of the count in the brief.

**All 178 questions.** The lists hold 8,844 insights in all, against 8,829. 45 lists have other lines than before: 582 went out, 597 came in. 110 questions have one kind of name or none, and only one of those changed. Of the 65 with two kinds of name, 63 now hold insights on the second name everywhere, against 34 before.

**Time to build a list.** Middle 0.10 seconds and slowest 0.25, as before. 56 questions need the call: their middle is 0.7 seconds and the slowest took 2.1. The call never failed or passed the limit of 2 seconds.

## 2. Three questions, before and after

| Question | Match | Before | After |
|---|---|---|---|
| How are toilets doing in Cuttack? | Sanitation in Cuttack | 6 | 6 |
| | Cuttack | 54 | 36 |
| | Sanitation everywhere | 0 | 18 |
| How were untied funds used in Khordha in 2022-2023? | All three together | 0 | 0 |
| | Untied grants in Khordha | 0 | 8 |
| | 2022-2023 in Khordha | 0 | 9 |
| | Untied grants in 2022-2023 | 0 | 0 |
| | Khordha | 49 | 43 |
| How much was spent on roads in Kalimela? | Roads in Kalimela | 0 | 0 |
| | Kalimela | 60 | 54 |
| | Roads everywhere | 0 | 6 |

The first five insights of each match are in the appendix.

## 3. Where the new list looks worse

- **Subjects narrower than a sector.** For cow sheds in Dutimendi, 19 places now go to the Poverty alleviation programme everywhere. None of those lines is about cow sheds, because our insights know the sector and not the thing. Mosquito control in Kandhamal, ambulances in Bargarh, and playgrounds and waiting sheds in Ganjam are alike. What went out was mostly off the point too, such as trainees by year.
- **A few strong insights went out.** Of the eight strongest in each match that closeness has a say in, 443 of 456 are still on the list. The strongest line lost anywhere is "Trainees by sector", for mosquito control in Kandhamal and toilets in Dutimendi.
- **"Did the engineers clear the works in Bargarh?"** The subject was read as "works", which says nothing about the kind of work. Closeness to it is close to chance. 6 of 60 lines changed, all minor.
- **The same question can give a slightly different list.** The embedding service does not return exactly the same vector each time. In two runs, 171 of 178 lists held the same lines, and 7 differed by one or two.

## 4. My choices, cost and time

- **One finding can still give two different sentences,** one under the place and one under the sector, as today. The same sentence is never there twice. At most 10 findings a question are in both.
- **The leading name follows `match_order`,** like the ranking. The facts use the order of `kinds`, which has theme before sector. None of the 178 questions is affected.
- **No call is made** when there is no subject, when no name was found, or when every match holds the subject's name.
- **Lines that are never shown** ("a different kind of pattern") have a vector too, so that a change of settings needs no new vectors.
- **Notes under facts:** an insight that repeats a fact becomes a note under it, as today. In 5 of the 178 lists there are now more or fewer such notes. The facts themselves are the same.
- **Tests changed:** one, `test_patterns.py`, for the new form of a call.
- **Cost:** USD 0.009 of the 0.10 allowed. The pilot of 64 lines pointed to the same sum. The OpenRouter balance is USD 11.79; other sessions draw on it too.

## Appendix: the first five insights of each match, after the change

*(new)* marks a line that was not on the list before.

### How are toilets doing in Cuttack?

**Sanitation in Cuttack district** (6 on the list)

1. Works ongoing by sector, within new works: in most districts Drinking water and Sanitation are the top two; in Cuttack district, Roads and Sanitation instead.
2. Spending by sector: in most districts Drinking water and Sanitation are the top two; in Cuttack district, Drinking water and Roads instead.
3. Sanctioned money by sector, within Asset type not recorded: in most districts Administrative & Technical Support and Drinking water are the top two; in Cuttack district, Drinking water and Sanitation instead.
4. District, within Sanitation and GPs with a common service centre: on most measures Bargarh district and Ganjam district are the top two; Cuttack district instead in number of activities and works abandoned.
5. Planned tied grants by sector, in Cuttack district: in most years Drinking water and Sanitation are the top two.

**Cuttack district** (36 on the list)

1. Sanctioned money by theme, within Asset type not recorded: in most districts Theme 4 - Water Sufficient Village and Theme not mapped are the top two; in Cuttack district, Theme 4 - Water Sufficient Village and Theme 5 - Clean and Green Village instead.
2. Spending from the general component by theme, within Asset type not recorded: in most districts Theme 4 - Water Sufficient Village and Theme not mapped are the top two; in Cuttack district, Theme 4 - Water Sufficient Village and Theme 6 - Self-sufficient Infrastructure in Village instead.
3. Works abandoned by district: in most types of work Bargarh district and Ganjam district are the top two; Cuttack district instead in new works.
4. Expected beneficiaries by sector, within Theme 6 - Self-sufficient Infrastructure in Village: in most districts Health is largest; in Cuttack district, Land improvement instead.
5. Planned untied grants by theme, within output type Code 101: in most districts Theme 4 - Water Sufficient Village and Theme 6 - Self-sufficient Infrastructure in Village are the top two; in Cuttack district, Theme 6 - Self-sufficient Infrastructure in Village and Theme 8 - Village with Good Governance instead.

**Sanitation, all GPs** (18 on the list)

1. Works ongoing by sector: in most years Drinking water and Sanitation are the top two. *(new)*
2. Group the work is for, in Sanitation: on most measures work for everyone and work for the general category are the top two. *(new)*
3. Spending by stage, in Sanitation: in most GPs ongoing is largest. *(new)*
4. Number of activities by type of work, in Sanitation: in most districts new works is largest. *(new)*
5. Works ongoing by social make-up, in Sanitation: in most years Mixed GPs is largest. *(new)*

### How were untied funds used in Khordha in 2022-2023?

**untied grants in Khordha district** (8 on the list)

1. District, within GPs with no common service centre and untied grants: on most measures Khordha district is largest. *(new)*
2. District, within Far GPs and untied grants: on most measures Khordha district is smallest. *(new)*
3. Sector, in Khordha district, within untied grants: on most measures Roads is largest. *(new)*
4. Type of work, in Khordha district, within untied grants: on most measures maintenance works and new works are the top two. *(new)*
5. Asset type, in Khordha district, within untied grants: on most measures asset type Buildings and asset type Roads, Bridges & Culverts are the top two. *(new)*

**2022-2023 in Khordha district** (9 on the list)

1. Planned untied grants by sector, within Bhubaneswar block: in most years Roads is largest; in 2022-2023, Education instead. *(new)*
2. Photos uploaded by type of work, within Bhubaneswar block: in most years new works is largest; in 2022-2023, maintenance works instead. *(new)*
3. Number of activities by theme, within Bhubaneswar block: in most years Theme 6 - Self-sufficient Infrastructure in Village is largest; in 2022-2023, Theme 5 - Clean and Green Village instead. *(new)*
4. District, within 2022-2023 and GPs with no common service centre: on most measures Khordha district is largest. *(new)*
5. Stage, in Khordha district, within 2022-2023: on most measures ongoing is largest. *(new)*

**Khordha district** (43 on the list)

1. Spending by sector: in most districts Drinking water and Sanitation are the top two; in Khordha district, Drinking water and Roads instead.
2. Spending by district, within GPs of 5,000 to 10,000 people: in most years Khordha district is smallest.
3. Planned tied grants by district, within GPs with no common service centre: in most years Khordha district is largest.
4. Planned tied grants by type of work, within GPs with a panchayat bhawan: in most blocks new works is largest; in Khordha district, maintenance works instead.
5. Spending by sector, within new works: in most districts Drinking water and Sanitation are the top two; in Khordha district, Roads and Sanitation instead.

### How much was spent on roads in Kalimela?

**Kalimela GP** (54 on the list)

1. Planned cost by GP, within GPs with no panchayat bhawan: in most types of work Bheden GP and Kalimela GP are the top two.
2. Spending by theme, within 2023-2024: in most blocks Theme 6 - Self-sufficient Infrastructure in Village is largest; in Kalimela GP, Theme 4 - Water Sufficient Village instead.
3. Planned cost by theme, in Kalimela GP: in most groups the work is for Theme 4 - Water Sufficient Village is largest.
4. Sanctioned money by stage, in Kalimela GP: in most years ongoing is largest.
5. Planned cost by sector, in Kalimela GP: in most groups the work is for Drinking water is largest.

**Roads, all GPs** (6 on the list)

1. Spending by sector: in most districts Drinking water and Sanitation are the top two; Roads instead in Khordha district, Cuttack district and Sundargarh district. *(new)*
2. Sanctioned money by asset type, in Roads: in most GP sizes asset type Roads, Bridges & Culverts is largest. *(new)*
3. Sanctioned money by social make-up, in Roads: in most years Mixed GPs is largest. *(new)*
4. Sanctioned money by sanctioning authority, in Roads: in most years works sanctioned by Sarpanch is largest. *(new)*
5. Sanctioned money by stage, in Roads: in most GP sizes ongoing is largest. *(new)*
