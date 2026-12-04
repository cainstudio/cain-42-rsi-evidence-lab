#!/usr/bin/env python3
"""Standalone verifier for CLADDER-1 per-task rows. Stdlib only."""
import json,hashlib,sys,os
def main(root="."):
    root=os.path.abspath(root)
    rows=[json.loads(l) for l in open(os.path.join(root,"ROWS.jsonl"))]
    man=json.load(open(os.path.join(root,"PROVENANCE.json")))
    mf=json.load(open(os.path.join(root,"MANIFEST.json")))
    checks=[];fail=[]
    def ck(n,ok,d=""):
        checks.append({"check":n,"ok":bool(ok),"detail":str(d)[:120]})
        if not ok: fail.append(n)
    ck("row count",len(rows)==man["n"],len(rows))
    cain=sum(r["cain_correct"] for r in rows); obs=sum(r["obs_correct"] for r in rows)
    ck("cain total",cain==man["cain_solved"],cain)
    ck("obs total",obs==man["obs_solved"],obs)
    ck("cain accuracy",abs(round(cain/len(rows),4)-man["cain_accuracy"])<1e-9)
    ck("obs accuracy",abs(round(obs/len(rows),4)-man["obs_accuracy"])<1e-9)
    br={};bq={}
    for r in rows:
        k=f"rung{r['rung']}"; br.setdefault(k,{"cain":0,"obs":0,"n":0})
        br[k]["cain"]+=r["cain_correct"];br[k]["obs"]+=r["obs_correct"];br[k]["n"]+=1
        q=r["query_type"];bq.setdefault(q,{"cain":0,"obs":0,"n":0})
        bq[q]["cain"]+=r["cain_correct"];bq[q]["obs"]+=r["obs_correct"];bq[q]["n"]+=1
    ck("by rung",br==man["by_rung"])
    ck("by query type",bq==man["by_query_type"])
    if os.path.isfile(os.path.join(root,"cladder-v1-questions.json")):
        ck("dataset sha256",hashlib.sha256(open(os.path.join(root,"cladder-v1-questions.json"),"rb").read()).hexdigest()==man["dataset_sha256"])
    for f,h in mf["files"].items():
        ck("manifest "+f,hashlib.sha256(open(os.path.join(root,f),"rb").read()).hexdigest()==h)
    leaves=[hashlib.sha256((f+":"+h).encode()).hexdigest() for f,h in sorted(mf["files"].items())]
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[hashlib.sha256((leaves[i]+leaves[i+1]).encode()).hexdigest() for i in range(0,len(leaves),2)]
    ck("merkle",leaves[0]==open(os.path.join(root,"MERKLE_ROOT.txt")).read().strip())
    print(json.dumps({"schema":"cain42.frontier.cladder.verify.v1","ok":not fail,"checks":len(checks),
      "passed":sum(1 for c in checks if c["ok"]),"failed":fail,"cain":cain,"obs":obs},indent=1))
    return 0 if not fail else 1
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
