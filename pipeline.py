"""Prepare validated NDJSON for BigQuery; local SQLite-style aggregate preview."""
import argparse,csv,json
from collections import defaultdict
from datetime import date
from pathlib import Path
ROOT=Path(__file__).parent
FIELDS=("order_id","order_date","region","amount_cents")
REGIONS={"North","Northeast","Central-West","Southeast","South"}
def transform(path):
    seen=set();accepted=[];rejected=[]
    with open(path,newline="",encoding="utf-8") as file:
        reader=csv.DictReader(file)
        if tuple(reader.fieldnames or ())!=FIELDS:raise ValueError("Unexpected CSV schema")
        for line,row in enumerate(reader,2):
            try:
                oid=row["order_id"].strip();when=date.fromisoformat(row["order_date"]);region=row["region"].strip();amount=int(row["amount_cents"])
                if not oid or oid in seen or region not in REGIONS or not 0<amount<=10**10:raise ValueError("Invalid/duplicate record")
                seen.add(oid);accepted.append({"order_id":oid,"order_date":when.isoformat(),"region":region,"amount_cents":amount})
            except (ValueError,AttributeError,TypeError):rejected.append({"line":line,"reason":"validation or duplicate key"})
    return accepted,rejected
def aggregate(records):
    summary=defaultdict(lambda:[0,0])
    for r in records:
        row=summary[(r["order_date"][:7],r["region"])];row[0]+=1;row[1]+=r["amount_cents"]
    return [{"month":m,"region":reg,"orders":v[0],"revenue_cents":v[1]} for (m,reg),v in sorted(summary.items())]
def run(path,out):
    rows,bad=transform(path);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/"orders.ndjson").write_text("".join(json.dumps(r)+"\n" for r in rows))
    (out/"quality.json").write_text(json.dumps({"accepted":len(rows),"rejected":bad,"monthly":aggregate(rows)},indent=2)+"\n")
    return len(rows),len(bad)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--source",default=str(ROOT/"data/orders.csv"));p.add_argument("--output",default=str(ROOT/"output"));a=p.parse_args()
    print("Accepted/rejected:",run(a.source,a.output))
