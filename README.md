# PhonePe Pulse project
- `dashboard/PhonePe_Dashboard.html`: open in a browser. Works offline, 11 dropdowns, map, KPIs, growth.
- `data/`: merged CSVs for Power BI/Tableau.
- `powerbi/`: DAX measures and build guide. No .pbix is included; build it in Power BI Desktop.
- `report/`: project report and insights.
- `scripts/`: rebuild with `python etl.py <pulse clone>`, then `build_html.py` and `report.py` (needs pandas, python-docx).

Start with `MANUAL_GUIDE.md`, then `GITHUB_GUIDE.md`.

Data: PhonePe Pulse (https://github.com/PhonePe/pulse), CDLA-Permissive-2.0.
