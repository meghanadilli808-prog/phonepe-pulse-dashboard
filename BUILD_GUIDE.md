# Power BI build guide
## 1. Load and model
1. Get data > Text/CSV: load the three files in `data/`. Keep qidx, year, quarter as whole numbers.
2. Add the items in `measures.dax`.
3. Relationships (one-to-many, single direction): DimState[state] to state_summary, category, district; DimDate[qidx] to the same three.
4. Set lat/lon to Latitude/Longitude, "Don't summarize".

## 2. Dropdowns (Slicer > Style: Dropdown)
1 Year (DimDate) · 2 Quarter (DimDate) · 3 State (DimState) · 4 District · 5 Category
6 Metric: Modeling > New parameter > Fields (Transactions, Value, Avg Ticket, Users, Merchants, Txns per User)
7 District metric: field parameter (District Txns, District Value, District Users)
8 Top N: numeric parameter 5-36. Add measure `Show = IF(RANKX(ALLSELECTED(DimState[state]), [Transactions]) <= [Top N Value], 1)` and filter the bar chart to Show = 1
9 Growth: field parameter (Txn YoY %, Txn QoQ %)
10 Geo level: field parameter (DimState[state], district[district]) for table/bar drill-down

## 3. Pages
- **Overview:** KPI cards (six metrics, YoY, CAGR), Azure Maps/Map with lat, lon, bubble size = Metric, line by period.
- **Geography:** Top N bar, matrix State > District with drill-down (use District measures).
- **Growth:** YoY/QoQ columns by period, YoY by state with conditional colour.
- **Categories:** stacked column by period, donut (category filters only Transactions).

## 4. Check and publish
With Year=2025, Quarter=all: Transactions about 12,854 Cr, Value about 155.38 lakh Cr.
Publish to a workspace and share with named people. "Publish to web" makes it public to anyone with the link.
For a live refresh, rerun `etl.py` on an updated clone and refresh the dataset (files on OneDrive/SharePoint).
