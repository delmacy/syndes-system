#!/usr/bin/env python3
"""Validate modular documentary records (structure only, no runtime evidence)."""
import argparse
import csv
import json
from pathlib import Path

def validate(root):
    def read(name):
        return json.loads((root / name).read_text(encoding="utf-8"))
    reg = read("MODULAR-REGISTRY-v0.5.json")
    rt = read("RASTREABILIDADE-RF-TST-v0.5.json")
    ta = read("RASTREABILIDADE-TASKS-v0.5.json")
    cc = read("RASTREABILIDADE-CTR-CLS-v0.5.json")
    plan = read("IMPLEMENTACAO-PACOTES-v0.5.json")
    sets = {k: reg[k] for k in ("modules", "packages", "components", "views")}
    sets.update(requirements=rt["requirements"], tests=rt["tests"], tasks=ta["tasks"],
                contracts=cc["contracts"], classes=cc["classes"])
    ids = {k: {r.get("id", r.get("taskId")) for r in rows} for k, rows in sets.items()}
    errors = []
    for k, rows in sets.items():
        if None in ids[k] or len(ids[k]) != len(rows):
            errors.append(f"Duplicate or missing ID: {k}")
    def verify(rows, field, target):
        for row in rows:
            values = row.get(field)
            if values is None:
                continue
            for v in values if isinstance(values, list) else [values]:
                if v not in ids[target]:
                    errors.append(f"{row.get('id', row.get('taskId'))}: {field} -> {v}")
    for key, field, target in (
        ("packages","moduleId","modules"), ("components","moduleId","modules"),
        ("components","packageId","packages"), ("components","consumers","views"),
        ("views","componentIds","components"), ("requirements","moduleIds","modules"),
        ("tests","moduleIds","modules"), ("tests","requirementIds","requirements"),
        ("tests","taskIds","tasks"), ("tasks","moduleIds","modules"), ("tasks","packageIds","packages"),
        ("contracts","authorityModuleId","modules"), ("contracts","contractPackageId","packages"),
        ("contracts","requirementIds","requirements"), ("contracts","testIds","tests"),
        ("classes","moduleIds","modules"), ("classes","packageIds","packages"),
        ("classes","contractIds","contracts"), ("classes","candidateComponentIds","components")):
        verify(sets[key], field, target)
    packages = {p["id"]: p for p in reg["packages"]}
    views = {v["id"]: v for v in reg["views"]}
    components = {c["id"]: c for c in reg["components"]}
    for c in reg["components"]:
        if packages.get(c["packageId"], {}).get("moduleId") != c["moduleId"]:
            errors.append("ownership: " + c["id"])
        for v in c.get("consumers", []):
            if c["id"] not in views.get(v, {}).get("componentIds", []):
                errors.append("view reverse link: " + c["id"])
    for v in reg["views"]:
        for c in v["componentIds"]:
            if v["id"] not in components.get(c, {}).get("consumers", []):
                errors.append("component reverse link: " + v["id"])
    coverage = {x for t in rt["tests"] for x in t["requirementIds"]}
    if ids["requirements"] != coverage:
        errors.append("requirement coverage differs")
    with (root / "MATRIZ-METAS-FO-06-v0.2.csv").open(encoding="utf-8-sig", newline="") as f:
        original = {r["id"] for r in csv.DictReader(f)}
    if original != ids["tasks"]:
        errors.append("task set differs from planning source")
    dep = {p["packageId"]: p["packageDependencies"] for p in plan["packages"]}
    if set(dep) != ids["packages"]:
        errors.append("package implementation plan does not cover registry")
    visiting, visited = set(), set()
    def visit(n):
        if n in visiting:
            errors.append("dependency cycle: " + n)
            return
        if n in visited:
            return
        if n not in dep:
            errors.append("unknown dependency: " + n)
            return
        visiting.add(n)
        for d in dep[n]:
            if packages.get(n, {}).get("type") in ("ui", "client", "contracts") and packages.get(d, {}).get("type") == "server":
                errors.append("server dependency in browser-safe package: " + n)
            visit(d)
        visiting.remove(n)
        visited.add(n)
    for n in dep:
        visit(n)
    counts = {k: len(rows) for k, rows in sets.items()}
    counts["workPackages"] = len({r["workPackageId"] for r in ta["tasks"]})
    counts["requirementsWithTests"] = len(coverage)
    if reg["blockId"] == "FO-06":
        expected = {"modules":9,"packages":20,"components":47,"views":10,"requirements":23,
                    "tests":36,"tasks":98,"contracts":18,"classes":28,"workPackages":29}
        for k, n in expected.items():
            if counts[k] != n:
                errors.append(f"{k}: expected {n}, got {counts[k]}; revise baseline explicitly if intentional")
    return {"status": "FAIL" if errors else "PASS_STRUCTURAL_ONLY", "counts": counts, "errors": errors,
            "limitations": "Does not prove semantic coverage, valid runtime imports, visual completeness, compatibility or homologation."}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("block", type=Path)
    result = validate(parser.parse_args().block)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(bool(result["errors"]))
