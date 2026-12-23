from cases import w, PY, Y
A = """Q1: How many Gram Panchayats in Koraput have an approved GPDP in 2023-24?
Answer to Q1 (the last table shown): one row. Columns: gps_approved, gps_total"""
B = A + """
Q2: Which schemes had the highest planned cost in 2023-24?
Answer to Q2 (the last table shown): 10 rows. Columns: scheme_name, planned_cost, activities
Rows: [ROW 1] MGNREGS, [ROW 2] Fifteenth Finance Commission, [ROW 3] SBM-G ... [ROW 10] BASUDHA"""
NONE="(no earlier questions)"
READ_CASES=[
 (NONE,"Total sanctioned amount for drinking water in Nayagarh, Angul and Boudh",[("NEW","-")]),
 (NONE,"GPs without a GPDP in Bolangir and the amount unspent there in 2024-25",[("NEW","-"),("NEW|FOLLOW_UP","-|PART 1")]),
 (NONE,"Which GP has the most abandoned works and what is its total expenditure?",[("NEW","-"),("FOLLOW_UP","PART 1")]),
 (NONE,"namaskar",[("OTHER","-")]),
 (A,"Kalahandi?",[("FOLLOW_UP","Q1")]),
 (A,"2024-25 re kete?",[("FOLLOW_UP","Q1")]),
 (A,"and not approved?",[("FOLLOW_UP","Q1")]),
 (A,"What is the total expenditure on roads in 2024-25?",[("NEW","-")]),
 (A,"how many are pending and how much money was sanctioned?",[("FOLLOW_UP","Q1"),("FOLLOW_UP","Q1")]),
 (B,"add them all up",[("TABLE","Q2")]),
 (B,"sort by number of activities",[("TABLE","Q2")]),
 (B,"how much was actually spent under the first one?",[("FOLLOW_UP","Q2")]),
 (B,"show me the Koraput answer again",[("GO_BACK","Q1")]),
 (B,"what is the reason MGNREGS is so high",[("WHY","Q2")]),
 (B,"How many works were abandoned in Cuttack?",[("NEW","-")]),
]
WRITE_CASES=[
 (w("How many Gram Panchayats in Koraput have an approved GPDP in 2023-24?","one figure",PY,"and not approved?"),["not","approved","[place]","[year]"],["koraput","2023"]),
 (w("What is the expenditure on drinking water in Angul in 2024-25?","one figure",PY,"what about sanitation?"),["sanitation","expenditure","[place]","[year]"],["drinking","angul"]),
 (w("How many works are abandoned in 2024-25?","one figure",Y,"and ongoing?"),["ongoing","[year]"],["abandoned"]),
 (w("Which district has the highest sanctioned amount in 2024-25?","[ROW 1] Ganjam, [ROW 2] Cuttack",Y,"spent ka batao"),["spent|expenditure","district","[year]"],["sanctioned"]),
 (w("What is the planned cost of tied fund activities in Cuttack in 2024-25?","one figure",PY,"and untied"),["untied","planned cost","[place]","[year]"],["cuttack"," tied"]),
 (w("Which schemes had the highest planned cost in 2023-24?","[ROW 1] MGNREGS, [ROW 2] Fifteenth Finance Commission",Y,"how much was actually spent under the first one?"),["[row 1]","spent","[year]"],["planned","mgnregs"]),
 (w("How many assets were created in Boudh in 2024-25?","one figure",PY,"block wise"),["block","assets","[place]","[year]"],["boudh"]),
 (w("What is the average cost per activity in Puri in 2024-25?","one figure",PY,"and for roads only"),["average","road","[place]","[year]"],["puri"]),
 (w("How many Gram Panchayats uploaded their GPDP in 2024-25?","one figure",Y,"which ones did not?"),["which","not","[year]"],["how many"]),
 (w("How many toilets were planned in Khordha in 2024-25?","one figure",PY,"kete sarichi?"),["toilet","complet","[place]","[year]"],["khordha","planned"]),
]
COL="Columns: scheme_name (name), planned_cost (number), activities (number)\nRows: 10\nOfficer's words: "
TABLE_CASES=[
 (COL+"add them all up",["sum | -","sum | planned_cost"]),(COL+"sort by number of activities",["sort | activities"]),
 (COL+"only the ones with more than 20 activities",["keep | activities | > 20"]),(COL+"bottom 4",["bottom | - | 4","bottom | planned_cost | 4"]),
 (COL+"which has the lowest planned cost",["lowest | planned_cost"]),(COL+"which one spent the most?",["not in table"]),
 (COL+"what percent is SBM-G of the total",["share | - | sbm-g","share | planned_cost | sbm-g"]),(COL+"how many schemes are there",["count"]),
]
