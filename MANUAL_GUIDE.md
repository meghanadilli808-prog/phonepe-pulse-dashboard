# Do the whole project manually

## 1. Install
Python 3.10+ (tick "Add to PATH"), Git, VS Code, Power BI Desktop (Windows only; on Mac use Tableau Public).

## 2. Set up (in a terminal, inside this project folder)
    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt

## 3. Get the raw data (outside the project folder)
    git clone --depth 1 https://github.com/PhonePe/pulse.git ../pulse

## 4. Merge and clean
    python scripts/etl.py ../pulse
Creates three files in `data/`:
- state_summary.csv: one row per state and quarter (transactions, value, users, merchants)
- category.csv: transactions by category
- district.csv: district transactions, value, users

To write it yourself: loop over state folders, then year folders, then quarter JSON files; pick the fields; append to a list; save with pandas. `scripts/etl.py` does exactly this.

If your course requires the Google Drive dataset, use those files instead. Their column names may differ, so rename them to match the ones above.

## 5. Check the data
Total 2025 transactions in Excel: about 12,854 crore. Value: about 155.38 lakh crore rupees.

## 6. Build in Power BI
Follow `powerbi/BUILD_GUIDE.md` in order, copying measures from `powerbi/measures.dax` one at a time. Save as `powerbi/PhonePe.pbix`.
- Test each measure in a table visual before using it in a chart.
- Check you have at least 10 dropdown slicers.
- Format: purple theme (#5F259F), title on each page, View > Sync slicers for Year, Quarter, State.

## 7. Write insights
`python scripts/report.py` regenerates the Word report (it overwrites your edits). Add screenshots of your own dashboard pages afterwards.

## 8. Optional: rebuild the HTML dashboard
    python scripts/build_html.py
