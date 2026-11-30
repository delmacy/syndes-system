#!/usr/bin/env python3
"""Structural and bounded semantic validation; not a runtime test."""
import json, itertools, re, sys
from pathlib import Path
from jsonschema import Draft202012Validator
root = Path(__file__).resolve().parents[1]
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def validate(bundle):
    errors=[]
    schemas={p.name.split(".")[0]:load(p) for p in (root/"models").glob("*.schema.json")}
    for s in schemas.values(): Draft202012Validator.check_schema(s)
    ext=[x["id"] for x in bundle.get("externalRefs",[])]
    rows=[]
    for f, records in bundle["records"].items():
        if f not in schemas: errors.append("unknown family "+f); continue
        errors.extend(f"{f}: {e.json_path}: {e.message}" for e in Draft202012Validator(schemas[f]).iter_errors(records))
        rows.extend(records)
    if errors: return errors
    ids=[r["id"] for r in rows]+ext
    if len(ids)!=len(set(ids)): errors.append("duplicate ID")
    known=set(ids)
    byid={r["id"]:r for r in rows}
    def walk(x):
        if isinstance(x,dict):
            for k,v in x.items():
                if k=="refs" or k=="openQuestions" or k.endswith("Refs") or k in {"stages","terminals","reads","writes","dependencies","supersedes"}:
                    if isinstance(v,list):
                        for a in v:
                            if isinstance(a,str) and a not in known: errors.append("unresolved "+a)
                elif k.endswith("Ref") and isinstance(v,str) and v not in known: errors.append("unresolved "+v)
                walk(v)
        elif isinstance(x,list):
            for a in x: walk(a)
    for r in rows:
        walk(r)
        if r["status"]=="aprovado" and any(byid.get(q,{}).get("blocking",True) for q in r["openQuestions"]): errors.append("approved with blocking QST "+r["id"])
        if r["kind"]=="LINK" and (r["from"] not in known or r["to"] not in known): errors.append("unresolved LINK "+r["id"])
        if r["kind"] in ("UC","SM"):
            u=r["kind"]=="UC"
            nodes=set(r["stages"] if u else [x["id"] for x in r["states"]])
            entry=r["entry" if u else "initial"]
            ends=set(r["terminals"] if u else [x["id"] for x in r["states"] if x["terminal"]])
            edges=[(x["from"],x["to"]) for x in r["transitions"]]
            if entry not in nodes or not ends<=nodes or any(a not in nodes or b not in nodes for a,b in edges): errors.append("invalid graph endpoints "+r["id"])
            if any(a in ends for a,b in edges): errors.append("outgoing terminal "+r["id"])
            visited={entry}
            while True:
                nxt=visited|{b for a,b in edges if a in visited}
                if nxt==visited: break
                visited=nxt
            if nodes-visited: errors.append("unreachable "+r["id"]+": "+str(nodes-visited))
            if u:
                if any(byid.get(s,{}).get("journeyRef")!=r["id"] for s in nodes): errors.append("stage ownership "+r["id"])
                if r["parallelism"]=="none" and r["joins"]: errors.append("unexpected joins "+r["id"])
                for join in r["joins"]:
                    if join["at"] not in nodes or not set(join["branches"])<=nodes: errors.append("invalid join "+r["id"])
                    if join["policy"]=="quorum" and not 1<=join["quorum"]<=len(join["branches"]): errors.append("invalid quorum "+r["id"])
        if r["kind"]=="DEC":
            domains={x["name"]:x["values"] for x in r["inputs"]}
            if len(domains)!=len(r["inputs"]) or any(not a or len(a)!=len(set(a)) for a in domains.values()): errors.append("invalid decision domain "+r["id"]); continue
            if any(k not in domains or not v or not set(v)<=set(domains[k]) for rule in r["rules"] for k,v in rule["when"].items()): errors.append("invalid decision condition "+r["id"]); continue
            combinations=1
            for v in domains.values(): combinations*=len(v)
            if combinations>100000: errors.append("decision domain exceeds bounded check "+r["id"]); continue
            for values in itertools.product(*domains.values()):
                ctx=dict(zip(domains,values))
                matches=[rule for rule in r["rules"] if all(ctx[k] in v for k,v in rule["when"].items())]
                if not matches or (r["hitPolicy"]=="unique" and len(matches)!=1): errors.append("decision gap/overlap "+r["id"]+" "+str(ctx))
    return errors
if __name__=="__main__":
    p=Path(sys.argv[1]) if len(sys.argv)>1 else root/"examples/FO-06.json"
    catalog=load(root/"model-catalog.json")
    known={m["kind"] for m in catalog["models"]}
    criteria=catalog["criteriaMapping"]
    errors=[] if len(criteria)==len({c["criterion"] for c in criteria})==72 and all(set(c["models"])<=known for c in criteria) else ["invalid criteria mapping"]
    errors+=validate(load(p))
    print("\n".join(errors) if errors else "PASS: structural and bounded semantic checks only")
    sys.exit(bool(errors))
