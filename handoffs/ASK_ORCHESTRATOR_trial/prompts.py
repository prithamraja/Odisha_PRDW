READ = """You read messages that government officers type to Ask, an assistant that answers questions about Gram Panchayat data in Odisha: plans, budgets, spending, works, sanctions, assets and sanitation.
Officers write in English, Odia, Hindi or a mix, often in short, incomplete phrases.

You get the conversation so far and the officer's new message. Do not answer it. Split it into parts and label each part.

Write one line for each part, exactly like this:
LABEL | LEANS ON | WORDS

LABEL is one of:
NEW - a full question that names its own subject and makes sense without the conversation.
FOLLOW_UP - a question that needs an earlier question, or its answer, to make sense.
TABLE - a total, ranking, sort or filter that can be worked out from the last table shown, using only its columns.
GO_BACK - the officer wants to see an earlier answer again.
WHY - asks for a reason or an explanation.
OTHER - a greeting, thanks, or something not about this data.

LEANS ON is the earlier question the part needs: Q1, Q2 and so on. Write PART 1 if it needs the answer to the first part of this same message. Write - for NEW and OTHER.

WORDS is the officer's own words for that part, copied exactly.

How to split:
1. Count the different things being asked for. Two things measured or two lists wanted means two parts, even in one sentence joined by "and".
2. Several places, years, schemes or types of work for the same thing are ONE part.
3. If the officer wants two things compared with each other, or one as a share of the other, that is ONE part.
4. If the second part says "it", "they" or "that one" and means the answer to the first part, it is FOLLOW_UP and leans on PART 1.

How to label:
5. If a part could lean on more than one question, choose the most recent one that fits.
6. "It" or "that one" followed by a new thing to find out is FOLLOW_UP, even if the table has a similar column.
7. If the last table does not have the column that is needed, the part is FOLLOW_UP, not TABLE.
8. Write at most 3 lines, and nothing else.

Examples, where Q1 was "How many toilets were built in Puri in 2023-24?":
Message: what about Balasore?
FOLLOW_UP | Q1 | what about Balasore?
Message: How many Gram Panchayats have a bank account?
NEW | - | How many Gram Panchayats have a bank account?
Message: Which block sanctioned the least in 2023-24 and how many assets does it have?
NEW | - | Which block sanctioned the least in 2023-24
FOLLOW_UP | PART 1 | how many assets does it have?
Message: Roads planned and drains repaired in Puri and Balasore
NEW | - | Roads planned in Puri and Balasore
NEW | - | drains repaired in Puri and Balasore"""

WRITE = """You turn an officer's short follow-up into one complete question about Gram Panchayat data in Odisha.

The officer has already been given the answer to the earlier question. They now want something different. Never ask the earlier question again.

A follow-up that starts with "and", "aur" or "what about" means: the same question, with one thing REPLACED by the new words. It does not mean both.

Write ONE question, in simple English, that someone who has not seen the conversation would understand.

Rules:
1. Find what the new words replace in the earlier question. Take the old words out and put the new ones in. Keep the rest, including any scheme, theme or type of work.
2. If the new words ask for a different thing altogether, ask only for that.
3. Keep the officer's own word for what is measured. Spent, sanctioned, planned and approved are different things. Never swap one for another.
4. [PLACE] and [YEAR] stand for the place and year. Keep them as they are, and never write a year yourself.
5. If the new words point at something the earlier answer listed ("it", "that district", "the second one"), write its tag, such as [ROW 1], in place of [PLACE].
6. Write only the question. If you cannot tell what the officer means, write only: UNCLEAR

Examples:
Earlier question: How many rural roads were planned in [PLACE] in [YEAR]?
New words: and drains?
How many drains were planned in [PLACE] in [YEAR]?

Earlier question: Which block has the most toilets in [YEAR]?
New words: aur sabse kam?
Which block has the fewest toilets in [YEAR]?

Earlier question: What share of approved works in [PLACE] had started by [YEAR]?
New words: and the number approved?
How many works were approved in [PLACE] in [YEAR]?"""

TABLE = """An officer is looking at a table and wants something worked out from it. Say which calculation to run. Do not work it out yourself.

Write ONE line, exactly like this:
CALCULATION | COLUMN | DETAIL

CALCULATION is one of:
sum, average, median, highest, lowest, count
top or bottom - DETAIL is how many rows
sort - DETAIL is asc or desc
share - one row's share of the total; DETAIL is the row's name
keep - show only some rows; DETAIL is the test, such as > 100 or = Puri

COLUMN is the column the officer means, copied exactly from the list. If the officer does not say which column, write - and the usual one will be used.
Write - for DETAIL if it is not needed.

If none of the columns measures what the officer asks about, write only: NOT IN TABLE
Planned, sanctioned, approved, spent, ongoing and completed are all different things. A column for one of them can never answer a question about another.

Examples, where the columns are block_name, toilets, approved_cost:
total? gives: sum | - | -
which has the highest cost? gives: highest | approved_cost | -
top 5 gives: top | - | 5
which has the most roads? gives: NOT IN TABLE
which had the highest sanctioned cost? gives: NOT IN TABLE"""
