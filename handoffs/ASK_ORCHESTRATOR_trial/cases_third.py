from cases import w, PY, Y
D="""Q1: How many toilets were planned in Khordha in 2023-24?
Q2: How much was sanctioned for roads in Ganjam in 2024-25?
Answer to Q2: one row. Columns: sanctioned_amount
Q3: Which blocks in Ganjam have the most ongoing works in 2024-25?
Answer to Q3 (the last table shown): 10 rows. Columns: block_name, ongoing_works
Rows: [ROW 1] Chhatrapur, [ROW 2] Hinjilicut, [ROW 3] Aska ... [ROW 10] Bhanjanagar"""
NONE="(no earlier questions)"
READ_CASES=[
 (D,"and in Puri?",[("FOLLOW_UP","Q3")]),(D,"ok. now how many GPs have not uploaded GPDP",[("NEW","-")]),(D,"what about completed?",[("FOLLOW_UP","Q3")]),
 (D,"take me back to the toilets question",[("GO_BACK","Q1")]),(D,"just the top 3",[("TABLE","Q3")]),(D,"how much money was spent in the third one?",[("FOLLOW_UP","Q3")]),
 (D,"what can you do?",[("OTHER","-")]),(D,"total ongoing works, and also how many Gram Panchayats are there in Cuttack?",[("TABLE","Q3"),("NEW","-")]),
 (D,"for the roads one, what was the amount in Puri?",[("FOLLOW_UP","Q2")]),
 (NONE,"Compare planned and actual expenditure in Cuttack for 2024-25",[("NEW","-")]),(NONE,"What percentage of the sanctioned amount was spent in Puri in 2023-24?",[("NEW","-")]),
 (NONE,"Toilets planned in Khordha, roads completed in Puri and the sanctioned amount for drinking water in Angul",[("NEW","-"),("NEW","-"),("NEW","-")]),
 (NONE,"Status of tied and untied funds in Bargarh and Sambalpur",[("NEW","-")]),
]
R3="[ROW 1] Chhatrapur, [ROW 2] Hinjilicut, [ROW 3] Aska"
WRITE_CASES=[
 (w("How much was sanctioned for roads in Ganjam in 2024-25?","one figure",PY,"drains"),["drain","sanctioned","[place]","[year]"],["road","spent"]),
 (w("Which blocks in Ganjam have the most ongoing works in 2024-25?",R3,PY,"what about completed?"),["completed","block","most|highest","[place]","[year]"],["ongoing"]),
 (w("Which blocks in Ganjam have the most ongoing works in 2024-25?",R3,PY,"how much money was spent in the third one?"),["[row 3]","spent"],["ongoing","aska"]),
 (w("How many Gram Panchayats have an approved GPDP in 2024-25?","one figure",Y,"list them"),["approved","[year]"],["how many"]),
 (w("What is the expenditure on SBM-G in Puri in 2023-24?","one figure",PY,"and planned?"),["planned","sbm-g","[place]","[year]"],["actual"]),
 (w("How many works are completed in Puri in 2024-25?","one figure",PY,"month wise"),["month","completed","[place]","[year]"],[]),
 (w("How many works are completed in Puri in 2024-25?","one figure",PY,"aau kete baki achhi?"),["remain|pending|not completed|incomplete|left|not yet","[place]","[year]"],[]),
 (w("What is the total expenditure in Cuttack in 2024-25?","one figure",PY,"same for tied funds"),["tied","expenditure|spent","[place]","[year]"],["untied"]),
]
COL="Columns: block_name (name), sanctioned_amount (number), works_ongoing (number)\nRows: 10\nOfficer's words: "
TABLE_CASES=[
 (COL+"which has the highest planned cost?",["not in table"]),(COL+"who spent the most",["not in table"]),(COL+"which block got the most money sanctioned",["highest | sanctioned_amount","top | sanctioned_amount | 1"]),
 (COL+"how many ongoing in total",["sum | works_ongoing"]),(COL+"hide those with zero ongoing works",["keep | works_ongoing | > 0","keep | works_ongoing | != 0"]),(COL+"median sanction",["median | sanctioned_amount"]),
 (COL+"sabse kam ongoing",["lowest | works_ongoing"]),(COL+"what is Aska's share of ongoing works",["share | works_ongoing | aska"]),(COL+"completed works in total",["not in table"]),
]
