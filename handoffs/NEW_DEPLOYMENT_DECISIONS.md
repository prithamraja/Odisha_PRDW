# Decisions to make for each new ministry deployment

For the person setting up Discover for a new ministry. No coding needed: these are choices about what the data means and what matters to the people asking. An engineer then enters the answers as settings.

Odisha PR&DW is the worked example. Its answers are a starting point, not a rule for anyone else.

**Status of the Odisha answers:** *Agreed* = a person has decided. *Not checked* = filled in so the test could run, but nobody has confirmed it. *Open* = no answer yet.

Last updated: 23 December 2026. Add a row whenever a new choice turns out to depend on the ministry.

## A. What the data means

| # | Decision | Odisha's answer | Code can suggest it? | Odisha status |
|---|---|---|---|---|
| 1 | What is one row, and what do we call it? | One activity in a GP's plan: "activity" | No | Not checked |
| 2 | What does a blank mean in each column? | A blank sanction amount means "No sanction record", not zero | Partly: it lists the blanks | Not checked, except asset type |
| 3 | Which misspelt or junk values should be fixed? | 11 fixes, such as "SARAPNCH" to Sarpanch | Yes, a person approves each one | Agreed |
| 4 | What do unexplained codes stand for? | "Code 101" and similar have no label yet | No, needs the ministry's lookup table | Open |
| 5 | Which things sit inside which? | District, block, GP. Theme, sector | Yes, a person confirms | Not checked |
| 6 | What are the stages of work, in order? | Under approval, approved but not started, ongoing, completed, abandoned | No | Not checked |
| 7 | What are the steps money goes through, in order? | Planned, sanctioned, spent | No | Not checked |
| 8 | What kind of number is each measure? | Count, money, people, yes/no, or average | Partly | Not checked |

## B. The words people use

| # | Decision | Odisha's answer | Code can suggest it? | Odisha status |
|---|---|---|---|---|
| 9 | What is the plain name for each column and value? | "Activity Approved" is said as "approved, not started" | No | Not checked |
| 10 | Which kinds of thing can a question name? | 12 kinds, including GP, block, district, sector, theme, scheme, year and stage | No | Not checked |
| 11 | What is filed under each sector, in a few example words? | "Sanitation: toilets, drains, soak pits, compost, waste". The AI uses these to place everyday words and words in other languages. All 30 are in `WPD25_sector_hints_and_small_lines.md` | Yes: code finds the typical words in the names of the works, an AI drafts, a person confirms | Agreed, being tested |
| 12 | How are amounts written? | Rupees, in lakh and crore | No | Not checked |
| 26 | What should the AI know about the department and its records? | A short background text: who asks, how places nest, what one row is, what the records do not say. In `WPD24_reading_prompt.md` | No | Agreed, being tested |

## C. What matters

| # | Decision | Odisha's answer | Code can suggest it? | Odisha status |
|---|---|---|---|---|
| 13 | What topics do people ask about? | 13 topics, listed below | Yes, a first draft from the columns | Agreed for now |
| 14 | Which facts go with each topic, and in what order? | Listed below | No | Agreed for now |
| 15 | What does "falling behind" mean here? | Low spending against plan, work not started, missing records, few photos | No | Agreed for now |
| 16 | What is a place compared with? | Every place of the same kind, such as all GPs, not only those in its block | No | Not checked |
| 17 | How is each percentage worked out when records are missing? | "Share of sanctioned money spent" counts only works with a sanction record | No | Open |
| 18 | Which splits are true by definition, so never news? | Public works hold nearly all planned money | Yes, a person confirms | Not checked |
| 27 | What does each topic mean, in a few words? | "Shortfall: money planned but not yet spent" | Yes, a first draft | Agreed, being tested |
| 28 | What do the records count, and what might people think they count? | They count works, not things: "How many wells are there?" cannot be answered | No | Agreed, being tested |

## D. Sizes and limits

The defaults should suit most deployments. Change them only for a reason.

| # | Decision | Default | Odisha status |
|---|---|---|---|
| 19 | What is the smallest group worth an insight? | 30 rows | Not checked |
| 20 | How many lines go to the AI that picks? | Up to 60 insights and 20 facts | Agreed |
| 21 | How many lines go into an answer? | 8 main points and 17 supporting | Agreed |

## E. Testing and running it

| # | Decision | Odisha's answer | Odisha status |
|---|---|---|---|
| 22 | Which real questions do we test on, and what must each answer include? | 12 questions with 68 must-have facts | Agreed, but too light on insights: 60 of the 64 scored are plain facts |
| 23 | Which questions must it decline? | 30 the data cannot answer, such as "How many families have a toilet in Rayagada?" | Not checked |
| 24 | Which AI model is used, and where is it hosted? | DeepSeek V4.1 Flash looks best so far for reading the question and picking | Open |
| 25 | Where are the full results kept? | On a local machine only, never on GitHub | Agreed |

## Odisha's topics and their facts (decisions 13 to 15)

| Topic | Facts, in order |
|---|---|
| Number of activities | activities, stage of work, planned cost |
| Planned cost | planned cost, tied grants, untied grants, activities |
| Spending | spending, shortfall, sanctioned money, planned cost |
| Shortfall | shortfall, sanctioned money, stage of work, missing records |
| Sanctioned money | sanctioned money, spending, missing records, approvals |
| Stage of work | stage of work, activities, shortfall, missing records |
| Missing records | missing records, sanctioned money, shortfall |
| Grants and schemes | tied grants, untied grants, planned cost, spending |
| Approvals | approvals, missing records, sanctioned money |
| Photo evidence | works with a photo, photos uploaded, stage of work |
| Training and beneficiaries | trainees, beneficiaries, activities |
| Falling behind | shortfall, stage of work, missing records, works with a photo |
| General | planned cost, spending, shortfall, stage of work, missing records, activities |

The same list decides which insights count as being about a topic.

## Same for every deployment

These are part of the design, so nobody has to decide them again.

- One AI step reads the question. It corrects spellings, matches everyday words to names, and chooses topics. Code checks that each name exists.
- Insights are found by topic, subject and place together. If there are too few, the search widens to the place, then to the subject everywhere.
- Insights on the topic come first, then the place's other insights, up to the limit.
- An insight that only repeats a fact is merged into that fact. Other near-repeats stay separate.
- Unusual values in the data get no special treatment.

## For the engineer

The technical settings behind these choices are in `DISCOVER_CHANGES_FOR_ALL_DEPLOYMENTS.md`, under "What each deployment must set for itself". It also covers the mining settings, which are not repeated here.
