"""Usage: python etl.py <path to cloned PhonePe/pulse>   -> writes ../data/*.csv"""
import json, sys, glob, os
import pandas as pd
R = sys.argv[1] + "/data"
OUT = os.path.join(os.path.dirname(__file__), "..", "data")
# approximate state centroids (lat, lon)
GEO = dict(zip("""andaman-&-nicobar-islands andhra-pradesh arunachal-pradesh assam bihar chandigarh chhattisgarh dadra-&-nagar-haveli-&-daman-&-diu delhi goa gujarat haryana himachal-pradesh jammu-&-kashmir jharkhand karnataka kerala ladakh lakshadweep madhya-pradesh maharashtra manipur meghalaya mizoram nagaland odisha puducherry punjab rajasthan sikkim tamil-nadu telangana tripura uttar-pradesh uttarakhand west-bengal""".split(),
 [(11.7,92.7),(15.9,79.7),(28.2,94.7),(26.2,92.9),(25.1,85.3),(30.7,76.8),(21.3,81.9),(20.3,73.0),(28.7,77.1),(15.3,74.1),(22.3,71.2),(29.1,76.1),(31.9,77.2),(33.8,75.3),(23.6,85.3),(15.3,75.7),(10.5,76.3),(34.2,77.6),(10.6,72.6),(23.5,78.5),(19.7,75.7),(24.7,93.9),(25.5,91.4),(23.2,92.9),(26.2,94.6),(20.9,84.8),(11.9,79.8),(31.1,75.3),(27.0,74.2),(27.5,88.5),(11.1,78.7),(17.9,79.2),(23.9,92.0),(27.0,80.9),(30.1,79.3),(23.0,87.9)]))
def files(kind, slug):
    for f in glob.glob(f"{R}/{kind}/country/india/state/{slug}/*/*.json"):
        y = int(f.split(os.sep)[-2]); q = int(os.path.basename(f)[:-5])
        yield y, q, json.load(open(f))["data"]
S, C, D = {}, [], {}
for slug,(lat,lon) in GEO.items():
    st = slug.replace("-"," ").title()
    row = lambda y,q: S.setdefault((st,y,q), dict(state=st,lat=lat,lon=lon,year=y,quarter=q,period=f"{y}-Q{q}",qidx=y*4+q,transactions=0,amount=0.0,users=None,merchants=None))
    drow = lambda y,q,n: D.setdefault((st,n,y,q), dict(state=st,district=n.replace(" district","").title(),year=y,quarter=q,qidx=y*4+q,transactions=0,amount=0.0,users=None))
    for y,q,d in files("aggregated/transaction", slug):
        for t in d["transactionData"]:
            name = "Business" if t["name"]=="Retail" else t["name"]
            C.append(dict(state=st,year=y,quarter=q,qidx=y*4+q,category=name,transactions=sum(i["count"] for i in t["paymentInstruments"])))
    for y,q,d in files("map/transaction/hover", slug):
        for h in d["hoverDataList"]:
            m = h["metric"][0]; r=row(y,q); x=drow(y,q,h["name"])
            for t in (r,x): t["transactions"]+=m["count"]; t["amount"]+=m["amount"]
    for y,q,d in files("map/user/hover", slug):
        for n,v in d["hoverData"].items(): drow(y,q,n)["users"]=v["registeredCount"]
    for kind,col in (("user","users"),("merchant","merchants")):
        for y,q,d in files("aggregated/"+kind, slug): row(y,q)[col]=d["aggregated"]["registeredCount"]
for name,rows in (("state_summary",list(S.values())),("category",C),("district",list(D.values()))):
    df = pd.DataFrame(rows).sort_values(["qidx","state"]); df.to_csv(f"{OUT}/{name}.csv",index=False); print(name,len(df))
