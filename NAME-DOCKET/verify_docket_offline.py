#!/usr/bin/env python3
"""Standalone verifier for the NAME DOCKET. Stdlib only.
It does NOT prove the name; it checks that the docket's measured numbers match the
sealed benchmark artifacts, and that no term is ranked above its evidence."""
import json,hashlib,sys,os
def main(root="."):
    root=os.path.abspath(root); checks=[]; fail=[]
    def ck(n,ok,d=""):
        checks.append({"check":n,"ok":bool(ok),"detail":str(d)[:140]})
        if not ok: fail.append(n)
    d=json.load(open(os.path.join(root,"DOCKET.json")))
    cl=json.load(open(os.path.join(root,"cladder-summary.json")))
    e280=json.load(open(os.path.join(root,"e280-run-report.json")))
    ck("docket verdict",d["verdict"]=="NOT_PROVEN_UNQUALIFIED",d["verdict"])
    ck("cladder n",cl["n"]==10560,cl["n"])
    ck("cladder cain",cl["cain_solved"]==9934,cl["cain_solved"])
    ck("cladder obs",cl["obs_solved"]==6645,cl["obs_solved"])
    h2=e280["hypotheses"]["H02_official_arc_agi_2_1120_object_dsl"]
    ck("arc train",h2["train_solved"]==47,h2["train_solved"])
    ck("arc public",h2["eval_solved"]==0,h2["eval_solved"])
    comp={c["term"]:c["status"] for c in d["components"]}
    ck("AGI status",comp.get("AGI")=="NOT_ESTABLISHED",comp.get("AGI"))
    ck("RSI status",comp.get("RSI")=="EXPERIMENTAL",comp.get("RSI"))
    ck("superorganism scope",comp.get("superorganism")=="SCOPED_ONLY",comp.get("superorganism"))
    ck("status line","AGI: NOT ESTABLISHED" in d["status_line"] and "RSI: EXPERIMENTAL" in d["status_line"])
    for f in ["NAME-CLAIM.md","FALSIFIER.md"]:
        ck("file "+f,os.path.isfile(os.path.join(root,f)))
    print(json.dumps({"schema":"cain42.name.docket.verify.v1","ok":not fail,"checks":len(checks),
      "passed":sum(1 for c in checks if c["ok"]),"failed":fail,
      "verdict":d["verdict"],"note":"The docket proves the scoped sentence, not the unqualified name."},indent=1))
    return 0 if not fail else 1
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
