#!/usr/bin/env python3
"""Regenerate CATALOG.json/CATALOG.md from the sealed snapshots in the parent repo."""
import os, json, glob, re, datetime
ROOT=os.environ.get("CAIN_ROOT","/root/cain-studio-platform")
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows={}
for p in glob.glob(f"{ROOT}/artifacts/**/*snapshot*.json",recursive=True)+glob.glob(f"{ROOT}/platform-gateway/frontend/*snapshot*.json"):
    try: d=json.load(open(p))
    except Exception: continue
    if not isinstance(d,dict): continue
    v=str(d.get("verdict") or d.get("status") or "")
    if not v: continue
    seal=str(d.get("seal") or d.get("seal_number") or d.get("omega_seal") or "")
    m=re.search(r"(?:^|/)(e\d{2,4}[a-z]?|ksr\d+[a-z]?|sia\d+[a-z]?|csp\d?|oel\d?|dg7|frd|lev\w*|qmr|smf|prs\d*|meta|org\d?)",p,re.I)
    sid=(m.group(1).upper() if m else os.path.basename(os.path.dirname(p)))
    rel=os.path.relpath(p,ROOT); key=seal or p
    if key not in rows or len(rel)<len(rows[key]["path"]):
        rows[key]={"id":sid,"verdict":v,"seal":seal,"path":rel}
cat=sorted(rows.values(),key=lambda r:(r["id"],r["seal"]))
json.dump({"schema":"cain42.rsi.catalog.v1","generated_at":datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00","Z"),"count":len(cat),"studies":cat},open(f"{OUT}/CATALOG.json","w"),indent=1)
print("catalog",len(cat))
