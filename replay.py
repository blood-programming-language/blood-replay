"""Verify and compare harness trace schema v2 offline; no re-execution."""
import argparse,hashlib,hmac,json
from pathlib import Path
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
def verify(t,head=None):
    try:
        if set(t)!={"schema_version","policy","entries","stop_reason","final_hash"} or t["schema_version"]!=2:return False
        p=t["policy"]; rows=t["entries"];reason=t["stop_reason"]
        if set(p)!={"allow","steps","compiler"} or type(p["steps"]) is not int or not 1<=p["steps"]<=100:return False
        if not isinstance(rows,list) or len(rows)>p["steps"] or reason not in {"done","budget","invalid_planner"} or (reason=="budget")!=(len(rows)==p["steps"]):return False
        if p["allow"]!=sorted(set(p["allow"])) or not set(p["allow"])<={"read","write","check","test"} or not isinstance(p["compiler"],str):return False
        previous=digest({"schema_version":2,"policy":p})
        fields={"read":{"tool","path"},"write":{"tool","path","text"},"check":{"tool"},"test":{"tool"}}
        for i,row in enumerate(rows):
            if set(row)!={"seq","action","result","prev_hash","hash"} or row["seq"]!=i or row["prev_hash"]!=previous:return False
            a=row["action"]
            if set(a)!=fields[a["tool"]] or any(type(v) is not str for v in a.values()):return False
            previous=digest({k:v for k,v in row.items() if k!="hash"})
            if not hmac.compare_digest(previous,row["hash"]):return False
        result=digest({"last":previous,"count":len(rows),"stop_reason":reason})
        return hmac.compare_digest(result,t["final_hash"]) and (head is None or hmac.compare_digest(result,head))
    except (TypeError,ValueError,KeyError,AttributeError):return False
def compare(a,b):
    if not verify(a) or not verify(b):raise ValueError("invalid trace")
    changes=[]
    if a["policy"]!=b["policy"]:changes.append({"kind":"policy"})
    if a["stop_reason"]!=b["stop_reason"]:changes.append({"kind":"stop_reason"})
    for i in range(max(len(a["entries"]),len(b["entries"]))):
        if i>=len(a["entries"]) or i>=len(b["entries"]):changes.append({"kind":"length","seq":i});continue
        for key in ("action","result"):
            if a["entries"][i][key]!=b["entries"][i][key]:changes.append({"kind":key,"seq":i})
    return {"equal":not changes,"differences":changes}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("trace");p.add_argument("--expected-head");p.add_argument("--compare");a=p.parse_args()
    read=lambda path:json.loads(Path(path).read_text())
    t=read(a.trace)
    if not verify(t,a.expected_head):raise SystemExit("invalid trace")
    if a.compare:
        report=compare(t,read(a.compare));print(json.dumps(report,indent=2));raise SystemExit(not report["equal"])
    print(t["final_hash"])
if __name__=="__main__":main()
