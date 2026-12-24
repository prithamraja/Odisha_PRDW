C1 = """Q1: How much was spent in Khordha in 2024-25?
Answer to Q1: one row. Columns: planned_cost, actual_expenditure"""
C2 = C1 + """
Q2: Which district spent the most in 2024-25?
Answer to Q2 (the last table shown): 9 rows. Columns: district_name, actual_expenditure, works
Rows: [ROW 1] Ganjam, [ROW 2] Bargarh, [ROW 3] Khordha, [ROW 4] Koraput, [ROW 5] Puri ... [ROW 9] Sundargarh"""
NONE = "(no earlier questions)"
# memory, message, expected [(label, leans)]
READ_CASES = [
 (NONE, "How much was spent in Khordha in 2024-25?", [("NEW","-")]),
 (NONE, "Spending on water and sanitation in Khordha and Ganjam for 2023-24 and 2024-25", [("NEW","-")]),
 (NONE, "How many works are completed in Khordha in 2024-25 and how many GPs have uploaded their GPDP?", [("NEW","-"),("NEW","-")]),
 (NONE, "Which district spent the most in 2024-25, and how many works did it complete?", [("NEW","-"),("FOLLOW_UP","PART 1")]),
 (C1, "and in Ganjam?", [("FOLLOW_UP","Q1")]),
 (C1, "what about last year?", [("FOLLOW_UP","Q1")]),
 (C1, "And the unspent amount? Also, how many works are completed?", [("FOLLOW_UP","Q1"),("FOLLOW_UP","Q1")]),
 (C1, "compare with Ganjam", [("FOLLOW_UP","Q1")]),
 (C1, "aur sanction kitna hua?", [("FOLLOW_UP","Q1")]),
 (C1, "How many Gram Panchayats have uploaded their GPDP?", [("NEW","-")]),
 (C1, "How many community soak pits were planned in Puri in 2023-24?", [("NEW","-")]),
 (C1, "why is it so low?", [("WHY","Q1")]),
 (C1, "thank you", [("OTHER","-")]),
 (C2, "how many works did it complete?", [("FOLLOW_UP","Q2")]),
 (C2, "what is the total?", [("TABLE","Q2")]),
 (C2, "which one has the fewest works?", [("TABLE","Q2")]),
 (C2, "show only the ones above 50 works", [("TABLE","Q2")]),
 (C2, "how many Gram Panchayats does the second one have?", [("FOLLOW_UP","Q2")]),
 (C2, "go back to the Khordha one", [("GO_BACK","Q1")]),
 (C2, "in the Khordha question, what was sanctioned?", [("FOLLOW_UP","Q1")]),
 (C2, "total and also which blocks in Ganjam spent the least", [("TABLE","Q2"),("FOLLOW_UP|NEW","Q2|-")]),
]
import re
NAMES="Khordha district|Bhubaneswar block|Khordha|Koraput|Angul|Cuttack|Boudh|Puri|Ganjam"
def w(q, rows, det, words):
    q=re.sub(r"20\d\d-\d\d","[YEAR]",q)
    if "[PLACE]" in det: q=re.sub(NAMES,"[PLACE]",q)
    return f"Earlier question: {q}\nIts answer listed: {rows}\nOfficer's new words: {words}"
PY="[PLACE] and [YEAR] are known"; Y="[YEAR] is known, no place"
# input, must contain (all, lower), must not contain
WRITE_CASES = [
 (w("What percentage of the planned expenditure has been utilised in 2024-25?","one figure",Y,"and the unspent amount?"), ["unspent","[year]"], ["[place]","2024","percentage","utilised"]),
 (w("How many community soak pits have been planned in 2024-25?","one figure",Y,"and household ones?"), ["household","soak pit","planned","[year]"], ["community","2024"]),
 (w("How many activities in Bhubaneswar block are ongoing in 2024-25?","one figure",PY,"and completed ones?"), ["completed","[place]","[year]"], ["ongoing","2024"]),
 (w("Which Gram Panchayats have the highest number of planned activities in 2024-25?","[ROW 1] Andhrua, [ROW 2] Naugaon",Y,"aur sabse kam?"), ["planned","[year]"], ["highest","2024"]),
 (w("Which block has the highest budget allocation in 2024-25?","[ROW 1] Bhubaneswar, [ROW 2] Laxmipur",Y,"and the lowest?"), ["lowest","budget","[year]"], ["highest","2024"]),
 (w("How much was spent on sanitation in Khordha in 2024-25?","one figure",PY,"aur sanction kitna hua?"), ["sanction","sanitation","[place]","[year]"], ["spent","khordha","2024"]),
 (w("Which district spent the most in 2024-25?","[ROW 1] Ganjam, [ROW 2] Bargarh, [ROW 3] Khordha",Y,"how many works did it complete?"), ["[row 1]","works","complet","[year]"], ["ganjam","2024"]),
 (w("Which district spent the most in 2024-25?","[ROW 1] Ganjam, [ROW 2] Bargarh, [ROW 3] Khordha",Y,"how many Gram Panchayats does the second one have?"), ["[row 2]","gram panchayat"], ["bargarh"]),
 (w("How much was spent in Khordha in 2024-25?","one figure",PY,"how many works are completed?"), ["works","completed","[place]","[year]"], ["spent","khordha","2024"]),
 (w("What is the total asset count in Khordha district in 2024-25?","one figure",PY,"Bhubaneswar block ru?"), ["asset","[place]","[year]"], ["khordha","2024"]),
 (w("How much was spent in Khordha in 2024-25?","one figure",PY,"what about the other thing"), ["unclear"], []),
]
COL="Columns: district_name (name), actual_expenditure (number), works (number)\nRows: 9\nOfficer's words: "
TABLE_CASES = [
 (COL+"what is the total?", ["sum | actual_expenditure","sum | -"]), (COL+"which one has the fewest works?", ["lowest | works"]),
 (COL+"show only the ones above 50 works", ["keep | works | > 50"]), (COL+"top 3", ["top | actual_expenditure | 3","top | - | 3"]),
 (COL+"what share is Ganjam?", ["share | actual_expenditure | ganjam","share | - | ganjam"]), (COL+"average works per district", ["average | works"]),
 (COL+"sort by works, smallest first", ["sort | works | asc"]), (COL+"which one has the most toilets?", ["not in table"]),
 (COL+"kaun sabse zyada kharch kiya", ["highest | actual_expenditure"]),
]
