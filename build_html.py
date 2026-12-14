import pandas as pd, json, os
B=os.path.join(os.path.dirname(__file__),"..")
r=lambda n,c: json.loads(pd.read_csv(f"{B}/data/{n}.csv")[c.split()].to_json(orient="values"))
d=dict(S=r("state_summary","state lat lon year quarter transactions amount users merchants"),
       C=r("category","state year quarter category transactions"),
       D=r("district","state district year quarter transactions amount users"))
t=open(f"{B}/scripts/template.html",encoding="utf-8").read().replace("__DATA__",json.dumps(d,separators=(",",":")))
open(f"{B}/dashboard/PhonePe_Dashboard.html","w",encoding="utf-8").write(t)
