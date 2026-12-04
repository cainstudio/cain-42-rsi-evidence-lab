#!/usr/bin/env python3
import json,hashlib,sys,os
def main(root="."):
    root=os.path.abspath(root); checks=[]; fail=[]
    def ck(n,ok,d=""):
        checks.append({"check":n,"ok":bool(ok),"detail":str(d)[:120]})
        if not ok: fail.append(n)
    rows=[json.loads(l) for l in open(os.path.join(root,"ROWS.jsonl"))]
    p=json.load(open(os.path.join(root,"PROVENANCE.json")))
    mf=json.load(open(os.path.join(root,"MANIFEST.json")))
    ev=[r for r in rows if r["split"]=="evaluation"]; tr=[r for r in rows if r["split"]=="training"]
    ck("rows",len(rows)==1120,len(rows))
    ck("eval total",len(ev)==120,len(ev))
    ck("train total",len(tr)==1000,len(tr))
    ck("eval solved",sum(r["solved"] for r in ev)==p["evaluation"]["solved"])
    ck("train solved",sum(r["solved"] for r in tr)==p["training"]["solved"])
    ck("eval zero",p["evaluation"]["solved"]==0)
    if os.path.isfile(os.path.join(root,"arc_agi_2_main.zip")):
        ck("dataset sha256",hashlib.sha256(open(os.path.join(root,"arc_agi_2_main.zip"),"rb").read()).hexdigest()==p["dataset_sha256"])
    for f,h in mf["files"].items():
        ck("manifest "+f,hashlib.sha256(open(os.path.join(root,f),"rb").read()).hexdigest()==h)
    leaves=[hashlib.sha256((f+":"+h).encode()).hexdigest() for f,h in sorted(mf["files"].items())]
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[hashlib.sha256((leaves[i]+leaves[i+1]).encode()).hexdigest() for i in range(0,len(leaves),2)]
    ck("merkle",leaves[0]==open(os.path.join(root,"MERKLE_ROOT.txt")).read().strip())
    print(json.dumps({"schema":"cain42.frontier.arc2.verify.v1","ok":not fail,"checks":len(checks),
      "passed":sum(1 for c in checks if c["ok"]),"failed":fail,"evaluation":p["evaluation"],"training":p["training"]},indent=1))
    return 0 if not fail else 1
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
