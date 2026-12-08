### 1-00121 (OUTSTANDING_LAST)

**Before** (today; hash matches the stored one: yes)

```
Across all activity_for_label values, Activity Approved has the lowest overspend_vs_plan among status_label values
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by activity status -- Current recorded status. Heavily skewed: Activity Approved 10,108; WORK ONGOING 2,110; WORK ABANDONED 420; UNDER APPROVAL 36; WORK COMPLETED 17; 'Buildings' is a known mis-coding affecting 13 rows.
Compared across who the work is for -- Who the work is for: 4 values. 'Unknown' means the code has no decode on file.
Within activity type Public Works.
Named: Public Works, ALL/ General public, General, sc, st, Activity Approved.
```

**After** (arm C)

```
Across every activity purpose (kind of activity: Public Works), Activity Approved has the lowest spending against planned cost of any recorded work status.
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by activity status -- Current recorded status. Heavily skewed: Activity Approved 10,108; WORK ONGOING 2,110; WORK ABANDONED 420; UNDER APPROVAL 36; WORK COMPLETED 17; 'Buildings' is a known mis-coding affecting 13 rows.
Compared across who the work is for -- Who the work is for: 4 values. 'Unknown' means the code has no decode on file.
Within activity type Public Works.
Named: Public Works, ALL/ General public, General, sc, st, Activity Approved.
Highest: WORK COMPLETED, Buildings, UNDER APPROVAL. Lowest: Activity Approved, WORK ABANDONED.
```

**Stored `figures`** (not in the text; `what_this_is` omitted here)

```json
{
 "total": "Rs -48.59 crore",
 "measure_unit": "rupees",
 "how_aggregated": "totalled across rows - an absolute figure",
 "count_breakdown_values": 6,
 "top_values": {
  "WORK COMPLETED": {
   "value": "Rs 18,797"
  },
  "Buildings": {
   "value": "Rs -10.88 lakh"
  },
  "UNDER APPROVAL": {
   "value": "Rs -37.60 lakh"
  },
  "WORK ONGOING": {
   "value": "Rs -4.23 crore"
  },
  "WORK ABANDONED": {
   "value": "Rs -5.62 crore"
  }
 },
 "bottom_values": {
  "WORK ABANDONED": {
   "value": "Rs -5.62 crore"
  },
  "Activity Approved": {
   "value": "Rs -38.26 crore"
  }
 }
}
```

### 1-00135 (EVENNESS)

**Before** (today; hash matches the stored one: yes)

```
Across nearly all asset_category_label values (26/28), overspend_vs_plan is spread evenly across block_name values -- it belongs to all of them and no single block_name accounts for it. Uneven only in: Other Public/Social (not evenly spread); Banking Facilities (not evenly spread) -- this is about how the total is spread, not about how much any one of them spends
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by block -- The Block the Gram Panchayat sits in, from the LGD-coded government roster. 16 blocks in this sample. Always name the block; never use a code.
Compared across asset category -- The asset the work creates - 27 named categories reach this view (several codes share a description and 8 codes have none); 'Uncategorised' covers 8,439 activities: the two-thirds without asset data plus 21 whose code has no description.
Within who the work is for ALL/ General public.
Named: ALL/ General public, Uncategorised, Buildings, Recreational Facilities, Drinking water supply structure, Water Sources & Structures, Roads, Bridges & Culverts, Community Sanitation, Plastic Waste Management, Solid Waste Management, Sanitation & Sewerage Facilities, Liquid Waste Management, Household Sanitation, Movable Sanitation Asset, Faecal Sludge Management, Education Facilities, Office Equipment, Medical & Health Facilities, Land, Irrigation Sources, Computers and peripherals, Electrification, Drinking water supply equipment, Pond & Reservoir, Electrical Installation and Equipment, Medical Supplies, Grey water management, Other Public/Social, Banking Facilities.
```

**After** (arm C)

```
In 26 of the 28 asset categories (activity purpose: ALL/ General public), spending against planned cost is spread evenly across the blocks — it belongs to all of them and no single block accounts for it. Not evenly spread in: Other Public/Social; Banking Facilities. This is about how totals are spread, not about how much any one of them spends.
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by block -- The Block the Gram Panchayat sits in, from the LGD-coded government roster. 16 blocks in this sample. Always name the block; never use a code.
Compared across asset category -- The asset the work creates - 27 named categories reach this view (several codes share a description and 8 codes have none); 'Uncategorised' covers 8,439 activities: the two-thirds without asset data plus 21 whose code has no description.
Within who the work is for ALL/ General public.
Named: ALL/ General public, Uncategorised, Buildings, Recreational Facilities, Drinking water supply structure, Water Sources & Structures, Roads, Bridges & Culverts, Community Sanitation, Plastic Waste Management, Solid Waste Management, Sanitation & Sewerage Facilities, Liquid Waste Management, Household Sanitation, Movable Sanitation Asset, Faecal Sludge Management, Education Facilities, Office Equipment, Medical & Health Facilities, Land, Irrigation Sources, Computers and peripherals, Electrification, Drinking water supply equipment, Pond & Reservoir, Electrical Installation and Equipment, Medical Supplies, Grey water management, Other Public/Social, Banking Facilities.
Highest: Lahunipara, Kalyansingpur, Baranga. Lowest: Rangeilunda, Boipariguda.
```

**Stored `figures`** (not in the text; `what_this_is` omitted here)

```json
{
 "total": "Rs -36.57 crore",
 "measure_unit": "rupees",
 "how_aggregated": "totalled across rows - an absolute figure",
 "count_breakdown_values": 16,
 "top_values": {
  "Lahunipara": {
   "value": "Rs -38.63 lakh"
  },
  "Kalyansingpur": {
   "value": "Rs -51.17 lakh"
  },
  "Baranga": {
   "value": "Rs -60.74 lakh"
  },
  "Attabira": {
   "value": "Rs -75.76 lakh"
  },
  "Balisankara": {
   "value": "Rs -80.47 lakh"
  }
 },
 "bottom_values": {
  "Boipariguda": {
   "value": "Rs -4.10 crore"
  },
  "Rangeilunda": {
   "value": "Rs -7.69 crore"
  }
 }
}
```

### 1-03549 (LAST_TWO)

**Before** (today; hash matches the stored one: yes)

```
Across most theme values (6/7), Bargarh and Ganjam are lowest in overspend_vs_plan among district_name values. Exception: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest in overspend_vs_plan among district_name values)
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by district -- The District, from the LGD-coded government roster. 9 districts in this sample. Always name the district in full; never use a code.
Compared across LSDG theme -- The LSDG theme (6 themes; 'Unmapped theme' where the focus area has no mapping - 986 activities).
Within activity type Public Works.
Named: Public Works, Theme 1 - Poverty Free and Enhanced Livelihoods Village, Theme 3 - Child Friendly Village, Theme 5 - Clean and Green Village, Theme 6 - Self-sufficient Infrastructure in Village, Theme 8 - Village with Good Governance, Unmapped theme, Bargarh, Ganjam, Theme 4 - Water Sufficient Village, Malkangiri.
```

**After** (arm C)

```
In 6 of the 7 themes (kind of activity: Public Works), Bargarh and Ganjam are lowest on spending against planned cost among the districts. The exception is: Theme 4 - Water Sufficient Village (Ganjam and Malkangiri are lowest on spending against planned cost among the districts).
Activity Lifecycle - Every Planned Work and Its Money.
Measure: overspend vs plan -- rupees, totalled, signed (SPENT minus PLANNED). Positive = spending above plan; negative = unspent plan. The over/under-spend detector.
Grouped by district -- The District, from the LGD-coded government roster. 9 districts in this sample. Always name the district in full; never use a code.
Compared across LSDG theme -- The LSDG theme (6 themes; 'Unmapped theme' where the focus area has no mapping - 986 activities).
Within activity type Public Works.
Named: Public Works, Theme 1 - Poverty Free and Enhanced Livelihoods Village, Theme 3 - Child Friendly Village, Theme 5 - Clean and Green Village, Theme 6 - Self-sufficient Infrastructure in Village, Theme 8 - Village with Good Governance, Unmapped theme, Bargarh, Ganjam, Theme 4 - Water Sufficient Village, Malkangiri.
Highest: Rayagada, Sundargarh, Khordha. Lowest: Ganjam, Bargarh.
```

**Stored `figures`** (not in the text; `what_this_is` omitted here)

```json
{
 "total": "Rs -48.59 crore",
 "measure_unit": "rupees",
 "how_aggregated": "totalled across rows - an absolute figure",
 "count_breakdown_values": 9,
 "top_values": {
  "Rayagada": {
   "value": "Rs -1.24 crore"
  },
  "Sundargarh": {
   "value": "Rs -2.15 crore"
  },
  "Khordha": {
   "value": "Rs -2.49 crore"
  },
  "Kandhamal": {
   "value": "Rs -2.86 crore"
  },
  "Cuttack": {
   "value": "Rs -3.15 crore"
  }
 },
 "bottom_values": {
  "Bargarh": {
   "value": "Rs -9.22 crore"
  },
  "Ganjam": {
   "value": "Rs -17.51 crore"
  }
 }
}
```

### 2-00139 (OUTLIER)

**Before** (today; hash matches the stored one: yes)

```
Across most measure values (6/9), (varies) has an outlier at 2021-03 (above) in month. Exception: activity_linked_expenditure ((varies) has an outlier at 2025-07 (above) in month); sanctions_count ((varies) has outliers at 2021-05, 2022-05, 2023-07, 2024-07 in month); sanctioned_amount ((varies) has outliers at 2021-05, 2022-05, 2023-07, 2024-07 in month)
Monthly Money Flows by Gram Panchayat.
Measure: payment amount -- rupees, totalled. cashbook basis - all outflows in the month.
Measure: receipt amount -- rupees, totalled. cashbook basis - all inflows in the month.
Measure: payment count -- vouchers, counted - outflow vouchers.
Measure: receipt count -- vouchers, counted - inflow vouchers.
Grouped by calendar month -- Calendar month ('YYYY-MM'), April 2020 to March 2026.
Compared across measure.
Within block Laxmipur.
Named: Laxmipur, payment_amount, receipt_amount, payment_count, receipt_count, payment_amount_mean, receipt_amount_mean, 2021-03, activity_linked_expenditure, 2025-07, sanctions_count, 2021-05, 2022-05, 2023-07, 2024-07, sanctioned_amount.
```

**After** (arm C)

```
Across most measure values (6/9), (varies) has an outlier at 2021-03 (above) in month. Exception: activity_linked_expenditure ((varies) has an outlier at 2025-07 (above) in month); sanctions_count ((varies) has outliers at 2021-05, 2022-05, 2023-07, 2024-07 in month); sanctioned_amount ((varies) has outliers at 2021-05, 2022-05, 2023-07, 2024-07 in month)
Monthly Money Flows by Gram Panchayat.
Measure: payment amount -- rupees, totalled. cashbook basis - all outflows in the month.
Measure: receipt amount -- rupees, totalled. cashbook basis - all inflows in the month.
Measure: payment count -- vouchers, counted - outflow vouchers.
Measure: receipt count -- vouchers, counted - inflow vouchers.
Grouped by calendar month -- Calendar month ('YYYY-MM'), April 2020 to March 2026.
Compared across measure.
Within block Laxmipur.
Named: Laxmipur, payment_amount, receipt_amount, payment_count, receipt_count, payment_amount_mean, receipt_amount_mean, 2021-03, activity_linked_expenditure, 2025-07, sanctions_count, 2021-05, 2022-05, 2023-07, 2024-07, sanctioned_amount.
```

**Stored `figures`** (not in the text; `what_this_is` omitted here)

```json
{}
```
