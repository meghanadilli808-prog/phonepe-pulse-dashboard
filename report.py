import pandas as pd, os
from docx import Document
B=os.path.join(os.path.dirname(__file__),"..")
s=pd.read_csv(f"{B}/data/state_summary.csv");c=pd.read_csv(f"{B}/data/category.csv")
y=s.groupby("year")[["transactions","amount"]].sum();q=s.qidx.max()
now=s[s.qidx==q].set_index("state");old=s[s.qidx==q-4].set_index("state")
g=lambda k:(now[k].sum()/old[k].sum()-1)*100
d=Document();d.add_heading("PhonePe Pulse Data Visualization and Exploration",0)
def sec(t,*p,style=None):
    d.add_heading(t,1)
    for x in p:d.add_paragraph(x,style=style)
sec("Objective and data","Explore PhonePe transaction, user and merchant trends by state and district. Source: github.com/PhonePe/pulse (CDLA-Permissive-2.0), 2018 Q1 to 2026 Q3, current restated release. 2026 has three quarters only.")
sec("Method","etl.py merges the JSON files into three CSV tables. National transaction counts were reconciled with state sums for 2018 Q1 and 2026 Q3. Transaction value comes from the map (district) files. Registrations are cumulative and are not summed across quarters.")
d.add_heading("Annual performance",1)
t=d.add_table(rows=1,cols=3);t.style="Light Grid Accent 1"
for i,h in enumerate(["Year","Transactions (crore)","Value (lakh crore ₹)"]):t.rows[0].cells[i].text=h
for yr,r in y.iterrows():
    for cell,v in zip(t.add_row().cells,[f"{yr}{' (Q1-Q3)' if yr==2026 else ''}",f"{r.transactions/1e7:,.0f}",f"{r.amount/1e12:,.2f}"]):cell.text=v
cg=lambda k:((y.loc[2025,k]/y.loc[2018,k])**(1/7)-1)*100
top=now.amount.nlargest(5);yoy=(now.amount/old.amount-1).sort_values()*100
mix=c[c.qidx==q].groupby("category").transactions.sum();mix=mix/mix.sum()*100
sec("Insights",
 f"Growth: from 2018 to 2025, transaction count grew at a {cg('transactions'):.1f}% CAGR and value at {cg('amount'):.1f}%.",
 f"2026 Q3 against 2025 Q3: transactions {g('transactions'):+.1f}%, value {g('amount'):+.1f}%, users {g('users'):+.1f}%, merchants {g('merchants'):+.1f}%. Value grows more slowly than count, so the average ticket is falling.",
 "Top states by value, 2026 Q3 (lakh crore ₹): "+", ".join(f"{n} {v/1e12:.2f}" for n,v in top.items())+".",
 f"Category share of count: Business {mix['Business']:.1f}%, P2P {mix['P2P']:.1f}%, Utility {mix['Utility']:.1f}%.",
 f"Value growth by state ranges from {yoy.iloc[0]:.1f}% ({yoy.index[0]}) to {yoy.iloc[-1]:.1f}% ({yoy.index[-1]}).",style="List Bullet")
sec("Recommendations","Deepen merchant acceptance and use cases in the large states, where volume is concentrated.","Investigate states with weak or negative value growth before acting; the data does not show the cause.","Track active usage separately: registrations do not measure engagement.",style="List Bullet")
sec("Limitations","PhonePe data only, not the whole UPI market. No revenue, demographics, app opens or device data in this release, so transaction value is payment volume, not company revenue.")
d.save(f"{B}/report/PhonePe_Project_Report.docx")
