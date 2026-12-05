#!/usr/bin/env python3
"""Validate editorial semantic aliases and decomposition, not runtime implementation."""
import csv,json,re,sys
from pathlib import Path
from xml.etree import ElementTree as ET

def main():
    root=Path(sys.argv[1]).resolve()
    read=lambda name:json.loads((root/name).read_text(encoding="utf-8"))
    reg=read("MODULAR-REGISTRY-v0.5.json")
    detail=read("DETALHAMENTO-COMPONENTES-v0.5.json")
    plan=read("IMPLEMENTACAO-PACOTES-v0.5.json")
    design=read("DESIGN-REGIOES-v0.5.json")
    rt=read("RASTREABILIDADE-RF-TST-v0.5.json")
    cc=read("RASTREABILIDADE-CTR-CLS-v0.5.json")
    tasks=read("RASTREABILIDADE-TASKS-v0.5.json")
    cat=read("CATALOGO-IDENTIFICADORES-v0.5.json")
    comp=read("COMPOSICAO-INTERNA-v0.5.json")
    figures=read("assets/svg/CATALOGO.json")["figures"]
    aliases={a["id"]:a for a in cat["aliases"]}
    assert len(aliases)==len(cat["aliases"])
    assert len({a["displayId"] for a in aliases.values()})==len(aliases)
    modules={m["id"] for m in reg["modules"]}
    components={x["componentId"]:x for x in detail["components"]}
    packages={x["packageId"]:x for x in plan["packages"]}
    classes={x["classId"]:x for x in detail["classes"]}
    views={v["viewId"]:v for v in design["views"]}
    expected={reg["blockId"]}|modules|set(components)|set(packages)|set(classes)|set(views)
    expected|={x["id"] for x in rt["requirements"]+rt["tests"]+cc["contracts"]}
    expected|={v["viewId"]+"/"+r["regionId"] for v in views.values() for r in v["regions"]}
    expected|={"TASK-"+t["taskId"] for t in tasks["tasks"]}|{"EAP-"+t["workPackageId"] for t in tasks["tasks"]}
    expected|={f["id"] for f in figures}
    expected|={s["slotId"] for u in comp["ui"] for s in u["children"]}
    shell=read("BLOCK-SHELL-v0.5.json")
    expected|={shell["shellId"],shell["manifestId"]}|{x["id"] for x in shell["contexts"]+shell["ports"]}
    assert {m["moduleId"] for m in shell["modules"]}==modules
    assert all(set(m["portIds"])<={p["id"] for p in shell["ports"]} for m in shell["modules"])
    ui_spec=read("ESPECIFICACAO-VIEWS-ELEMENTOS-v0.5.json")
    elements={e["id"]:e for e in ui_spec["elements"]}
    expected|=set(elements)
    expected|={v["root"]["id"] for v in ui_spec["views"]}
    assert all(v["root"]["id"]==v["viewId"]+"/ROOT" for v in ui_spec["views"])
    expected|={o["id"] for v in ui_spec["views"] for r in v["regions"] for o in r["occurrences"]}
    assert {v["viewId"] for v in ui_spec["views"]}==set(views)
    for v in ui_spec["views"]:
        assert {r["regionId"]:r["componentIds"] for r in v["regions"]}=={r["regionId"]:r["componentIds"] for r in views[v["viewId"]]["regions"]}
        for r in v["regions"]:
            assert all(o["elementId"] in elements and elements[o["elementId"]]["componentId"] in r["componentIds"] for o in r["occurrences"])
    assert all(e["componentId"] in components and e["componentId"].startswith("UI-") for e in elements.values())
    assert set(aliases)==expected, (expected-set(aliases),set(aliases)-expected)
    for a in aliases.values():
        assert a["displayId"].startswith(a["id"]+":")
        assert a["label"] and a["tags"] and isinstance(a["flags"],list)
        assert set(a["moduleIds"])<=modules
        assert a["moduleRelation"] in {"identity","owner","allocated","authority","related","composed","visual-participation","impact-scope","focus","parent-owner","planning","none"}
    assert {u["componentId"] for u in comp["ui"]}=={i for i in components if i.startswith("UI-")}
    repo=root.parents[3]
    public=(repo/"packages/front-shared/src/index.ts").read_text(encoding="utf-8")
    slots=set()
    for u in comp["ui"]:
        c=components[u["componentId"]]
        assert (u["ownerModuleId"],u["packageId"])==(c["moduleId"],c["packageId"])
        assert u["children"]
        for s in u["children"]:
            assert s["slotId"].startswith(u["componentId"]+"/S") and s["slotId"] not in slots
            slots.add(s["slotId"])
            if s["origin"]=="domain-component": assert s["ref"] in components and s["ref"].startswith("UI-")
            elif s["origin"]=="front-shared-public-export":
                assert re.search(r"\b"+re.escape(s["ref"])+r"\b",public),s["ref"]
            else: assert s["origin"]=="structural-slot-unresolved-adapter" and s["ref"].startswith("native:")
    # Reject recursive component nesting; slots are candidate roles, not imports.
    edges={u["componentId"]:[s["ref"] for s in u["children"] if s["origin"]=="domain-component"] for u in comp["ui"]}
    def visit(n,stack):
        assert n not in stack,("recursive UI composition",stack,n)
        for d in edges[n]:visit(d,stack|{n})
    for n in edges:visit(n,set())
    assert {l["packageId"] for l in comp["libraries"]}==set(packages)
    seen=set()
    for l in comp["libraries"]:
        p=packages[l["packageId"]]
        assert set(l["componentIds"])=={i for i,c in components.items() if c["packageId"]==l["packageId"]}
        assert {d["ref"] for d in l["dependencies"]}==set(p["packageDependencies"]+p["externalDependencies"])
        for c in l["classes"]:
            original=classes[c["classId"]]
            assert c["symbol"]==original["symbol"]
            assert set(c["componentIds"])==set(original["componentIds"])&set(l["componentIds"])
            seen.add(c["classId"])
    assert seen==set(classes)
    assert {v["viewId"] for v in comp["views"]}==set(views)
    for v in comp["views"]:
        original=views[v["viewId"]]
        assert v["compositionComponentId"]==original["compositionComponentId"]
        assert {r["regionId"]:r["componentIds"] for r in v["regions"]}=={r["regionId"]:r["componentIds"] for r in original["regions"]}
    assert len({f["asset"] for f in figures})==len(figures)
    for f in figures:
        asset=(root/f["asset"]).resolve()
        assert asset.is_relative_to(root) and asset.is_file()
        node=ET.parse(asset).getroot()
        assert node.tag.endswith("}svg")
        assert all(not x.tag.endswith(("}script","}image","}foreignObject")) for x in node.iter())
    narratives=read("NARRATIVAS-TECNICAS-v0.5.json")
    assert [v["volume"] for v in narratives["volumes"]]==[f"{i:02d}" for i in range(10)]
    assert all([s["section"] for s in v["sections"]]==list(range(1,8)) and all(s["text"] for s in v["sections"]) for v in narratives["volumes"])
    sprint_plan=read("PLANO-SPRINTS-v0.5.json")
    with (root/"MATRIZ-METAS-FO-06-v0.2.csv").open(encoding="utf-8",newline="") as fh:
        matrix={t["id"]:t for t in csv.DictReader(fh)}
    recurring=sprint_plan["recurring"]["taskId"]
    done=set()
    assigned=[]
    gates=[]
    for sprint in sprint_plan["sprints"]:
        assert sprint["state"]=="PLANNED"
        assert sprint["recurringTaskId"]==recurring
        for tid in sprint["taskIds"]:
            assert tid in matrix and tid not in done and tid!=recurring
            for dep in matrix[tid]["dependencias"].split(";"):
                if dep==recurring:
                    assert "1.1.3-01" in done
                else:
                    assert not dep or dep in done,(tid,dep)
            done.add(tid)
            assigned.append(tid)
        if sprint["gateTarget"]:
            gates.append(sprint["gateTarget"])
            done.add(sprint["gateTarget"])
    assert len(assigned)==97 and set(assigned)|{recurring}==set(matrix)
    assert gates==[f"G{i:02d}" for i in range(7)]
    assert sprint_plan["sprints"][-1]["gateTarget"]=="G06"
    assert "1.1.3-03" in sprint_plan["sprints"][-1]["taskIds"]
    print("Narratives: 70 sections; sprint plan: 97 discrete tasks + 1 recurring, dependencies and gates validated.")
    print(f"Semantic composition: {len(aliases)} aliases, {len(slots)} slots, {len(packages)} packages, {len(figures)} SVGs; candidate metadata validated.")
if __name__=="__main__":main()
