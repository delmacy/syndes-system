#!/usr/bin/env python3
"""Generate focused FO-06 manuals from the same versioned records."""
import argparse, csv, hashlib, json, re, subprocess
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, PageBreak, Spacer
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.pdfbase import pdfmetrics
from render_fo06_review import ROOT, VOLUMES, ACCENTS, NORMAL, BOLD, styles, p, table, fiche, flow, display_value, visual_layout

def read(root, name):
    return json.loads((root/name).read_text(encoding="utf-8"))

def graph(modules, focus=None):
    """Conceptual collaborations from FO-06 v0.4 p.20; not code imports."""
    d=Drawing(490,238)
    positions={1:(10,170),4:(180,170),5:(350,170),2:(10,112),3:(180,112),8:(350,112),6:(10,54),7:(180,54),9:(350,54)}
    names={i+1:m["name"].title() for i,m in enumerate(modules)}
    a=colors.HexColor("#1f4864"); grey=colors.HexColor("#aeb7bf")
    # Provider → consumer, logical collaboration only.
    edges=[(1,2),(4,2),(2,3),(4,3),(5,4),(3,8),(3,7),(3,6),(8,9),(3,9),(7,9)]
    for src,dst in edges:
        x,y=positions[src]; xx,yy=positions[dst]
        sx,sy=x+65,y+17; ex,ey=xx+65,yy+17
        if abs(ex-sx)>abs(ey-sy):
            sx=x+(130 if ex>sx else 0); ex=xx+(0 if ex>x+65 else 130)
        else:
            sy=y+(34 if ey>sy else 0); ey=yy+(0 if ey>y+17 else 34)
        col=a if focus is None or focus in (src,dst) else grey
        d.add(Line(sx,sy,ex,ey,strokeColor=col,strokeWidth=1.0))
    for i,(x,y) in positions.items():
        active=focus is None or i==focus
        d.add(Rect(x,y,130,34,rx=5,ry=5,fillColor=colors.HexColor("#dce9f1" if active else "#f4f5f5"),strokeColor=a if active else grey,strokeWidth=1.8 if focus==i else .7))
        d.add(String(x+8,y+20,f"{i:02}  {names[i]}",fontName=BOLD,fontSize=9,fillColor=colors.black))
        d.add(String(x+8,y+7,"Módulo focal" if focus==i else "FO-06",fontName=NORMAL,fontSize=6.5,fillColor=colors.black))
    d.add(Rect(10,7,470,29,rx=4,ry=4,fillColor=colors.HexColor("#edf0f2"),strokeColor=grey))
    d.add(String(20,18,"CORE / IAM / UoW / relógio / outbox / portas externas",fontName=BOLD,fontSize=9,fillColor=colors.black))
    return d

def highlight(view, reg, mid):
    # Full screen geometry remains visible; mixed regions have explicit ownership in legend.
    d=Drawing(490,215); index={c["id"]:c for c in reg["components"]}
    d.add(Rect(1,1,488,213,rx=5,ry=5,fillColor=colors.white,strokeColor=colors.HexColor("#b8c0c8")))
    d.add(Rect(1,192,488,22,fillColor=colors.HexColor("#e7ebee"),strokeColor=None))
    d.add(String(10,200,"SYNDES | "+view["name"],fontName=BOLD,fontSize=9,fillColor=colors.black))
    cols,rows=view["grid"]; dx,dy=476/cols,180/rows
    for r in view["regions"]:
        x,y,w,h=r["rect"]; hit=any(index[c]["moduleId"]==mid for c in r["componentIds"])
        x0=7+x*dx; y0=187-(y+h)*dy
        d.add(Rect(x0,y0,w*dx-3,h*dy-3,rx=3,ry=3,fillColor=colors.HexColor("#e9deef" if hit else "#f5f5f5"),strokeColor=colors.HexColor("#725283" if hit else "#c3c8ce"),strokeWidth=1.8 if hit else .6))
        words=r["label"].split(); lines=[]; line=""
        for word in words:
            nxt=(line+" "+word).strip()
            if line and pdfmetrics.stringWidth(nxt,BOLD,7)>w*dx-13:
                lines.append(line);line=word
            else:line=nxt
        if line:lines.append(line)
        for n,line in enumerate([r["regionId"]]+lines):
            d.add(String(x0+5,y0+h*dy-13-n*9,line,fontName=BOLD if n==0 else NORMAL,fontSize=7,fillColor=colors.black))
    return d

def cards(rows, title, idfield, fields, st, accent):
    out=[p(title,st["head"])]
    if not rows:return out+[p("Nenhum registro aplicável declarado nesta revisão.",st["body"])]
    for x in rows:
        name=x.get("symbol",x.get("name",x.get("operation",x.get("title",""))))
        out+=fiche(x[idfield]+" — "+name,[(label,x.get(key)) for key,label in fields],st,accent)
    return out

PF=[("name","Nome"),("proposedPath","Caminho candidato"),("proposedPublicExports","Exports"),("packageDependencies","Dependências locais"),("externalDependencies","Dependências externas"),("consumer","Consumidores"),("state","Estado")]
CF=[("moduleId","Módulo"),("packageId","Pacote"),("proposedSource","Caminho candidato"),("responsibility","Responsabilidade"),("interfaceCandidate","Interface"),("statesOrInvariant","Estados / invariantes"),("requirementIds","Requisitos"),("contractIds","Contratos"),("testIds","Testes"),("viewIds","Vistas"),("state","Estado")]
RF=[("title","Requisito"),("acceptance","Aceite"),("moduleIds","Módulos"),("sourcePage","Origem"),("allocationStatus","Alocação")]
CTR=[("operation","Operação"),("authorityModuleId","Autoridade"),("contractPackageId","Pacote"),("requirementIds","Requisitos"),("testIds","Testes"),("sourcePage","Origem"),("allocationStatus","Alocação")]
TST=[("title","Cenário"),("oracle","Oráculo"),("moduleIds","Módulos"),("requirementIds","Requisitos"),("taskIds","Tarefas"),("profile","Perfil"),("executionStatus","Execução"),("sourcePage","Origem")]
CLS=[("symbol","Símbolo"),("methodNames","Métodos"),("moduleIds","Módulos"),("componentIds","Componentes"),("resolution","Resolução")]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output-dir",type=Path,required=True)
    ap.add_argument("--block",type=Path,default=ROOT/"docs/engineering-baseline/blocks/FO-06")
    args=ap.parse_args(); root=args.block; dest=args.output_dir; dest.mkdir(parents=True,exist_ok=True)
    commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    reg=read(root,"MODULAR-REGISTRY-v0.5.json"); detail=read(root,"DETALHAMENTO-COMPONENTES-v0.5.json")
    plan=read(root,"IMPLEMENTACAO-PACOTES-v0.5.json"); rt=read(root,"RASTREABILIDADE-RF-TST-v0.5.json")
    cc=read(root,"RASTREABILIDADE-CTR-CLS-v0.5.json"); task=read(root,"RASTREABILIDADE-TASKS-v0.5.json")
    design=read(root,"DESIGN-REGIOES-v0.5.json")
    with (root/"MATRIZ-METAS-FO-06-v0.2.csv").open(encoding="utf-8-sig",newline="") as f: original={x["id"]:x for x in csv.DictReader(f)}
    text=(root/"FICHAS-MODULARES-v0.5.md").read_text(encoding="utf-8")
    blocks={b.split(" — ",1)[0]:b for b in re.split(r"(?m)^## (?=MOD-FO-06-)",text)[1:]}
    pindex={x["id"]:x for x in reg["packages"]}; cindex={x["id"]:x for x in reg["components"]}
    modules=reg["modules"]; revision=reg["revision"]; st=styles()
    files=[]
    def filename(m=None):
        return f"SYNDES_{m['id']+'_'+m['name'].upper() if m else 'FO-06_OVERVIEW'}_v{revision}.pdf"
    def cover(title,sub):
        return [Spacer(1,24*mm),p("SYNDES / FRONT OFFICE / FO-06",st["sub"]),p(title,st["title"]),p(sub,st["head"]),
          p("As-Designed candidato • G00 pendente • não comprova implementação",st["body"]),
          p("Revisão Git: "+commit,st["small"]),p("Edição documental: "+revision,st["small"]),
          Spacer(1,9*mm),p("Coleção modular",st["head"]),
          p("Overview e nove manuais. O repositório é a fonte canônica; estes PDFs são representações derivadas. A edição histórica v0.4 permanece referência visual e de reconciliação; seus desenhos editáveis não foram recuperados.",st["body"]),
          table([["Seção","Assunto"]]+[[str(i+1).zfill(2),v] for i,v in enumerate(VOLUMES)],st,ACCENTS[2])]
    def section(i):
        return [PageBreak(),p(f"{i:02} / {VOLUMES[i-1]}",st["title"]),
          table([["Perspectiva",VOLUMES[i-1]]],st,ACCENTS[i-1]),Spacer(1,7)]
    def tasks(rows,accent):
        return [p("Tarefas — escopos de impacto, não atribuição exclusiva",st["head"]),
          p(task["rule"],st["body"]),
          table([["ID / gate","Atividade","Dependências","Papel"]]+[[r["taskId"]+" / "+original[r["taskId"]]["gate"],original[r["taskId"]]["atividade"],original[r["taskId"]]["dependencias"] or "—",original[r["taskId"]]["papel"]] for r in rows],st,accent)]
    def save(story,m,coverage):
        path=dest/filename(m)
        doc=SimpleDocTemplate(str(path),pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=19*mm,bottomMargin=18*mm,title=(m["id"]+" "+m["name"] if m else "FO-06 Overview"),author="Syndes")
        def frame(c,d):
            w,h=A4;c.setFillColor(colors.HexColor("#1f5f44"));c.rect(0,h-8*mm,w,8*mm,fill=1,stroke=0)
            c.setFillColor(colors.white);c.setFont(BOLD,8);c.drawString(16*mm,h-5*mm,"SYNDES / "+(m["id"] if m else "FO-06 OVERVIEW"))
            c.setFillColor(colors.black);c.setFont(NORMAL,7);c.drawString(16*mm,10*mm,"v"+revision+" | "+commit[:10]+" | proposta");c.drawRightString(w-16*mm,10*mm,str(d.page))
        doc.build(story,onFirstPage=frame,onLaterPages=frame)
        files.append({"file":path.name,"moduleId":m["id"] if m else None,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"coverage":coverage})
    # Overview retains global composition and all shared package/component owners.
    story=cover("FO-06 — Overview","Central de Agendamento | visão integrada")
    story+=[p("Manuais da coleção",st["head"]),table([["Módulo","Responsabilidade / arquivo"]]+[[m["id"],m["responsibility"]+"\n"+filename(m)] for m in modules],st,ACCENTS[0])]
    overview= (root/"COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md").read_text(encoding="utf-8")
    for i in range(1,8):
        a=ACCENTS[i-1];story+=section(i)
        match=re.search(rf"(?ms)^## {i:02} — .*?\n(.*?)(?=^## |\Z)",overview)
        if match:story+=flow(match.group(1),st,a)
        if i==1:story+=[p("Inventário da revisão",st["head"]),table([["Elemento","Quantidade"]]+[[k,str(len(v))] for k,v in [("Módulos",modules),("Pacotes",reg["packages"]),("Componentes",detail["components"]),("Requisitos",rt["requirements"]),("Testes",rt["tests"]),("Tarefas",task["tasks"]),("Vistas",design["views"])]],st,a)]
        if i==2:story+=[graph(modules),p("Colaborações lógicas da composição v0.4, p.20; não são imports nem topologia de deploy.",st["small"])]
        if i==3:
            story+=cards([x for x in plan["packages"] if pindex[x["packageId"]]["moduleId"] is None],"Pacotes compartilhados","packageId",PF,st,a)
            story+=cards([x for x in detail["components"] if x["moduleId"] is None],"Componentes de composição","componentId",CF,st,a)
            story+=flow((root/"CONTRATOS-DADOS-MIGRACOES-v0.5.md").read_text(encoding="utf-8"),st,a)
        if i==4:
            for v in design["views"]:
                story += [p(v["viewId"]+" — "+v["name"],st["sub"]),visual_layout(v,reg),Spacer(1,5)]
            story+=flow((root/"DESIGN-MAPAS-FO-06-v0.5.md").read_text(encoding="utf-8"),st,a)
        if i==5:
            story+=flow((root/"PLANEJAMENTO-ORIENTADO-A-METAS-FO-06-v0.2.md").read_text(encoding="utf-8"),st,a)
            story+=tasks(task["tasks"],a)
        if i==6:
            story+=fiche("Auditoria estrutural",list(read(root,"AUDITORIA-ESTRUTURAL-v0.5.json").items()),st,a)
        if i==7:story+=flow((root/"RELEASES-COMPATIBILIDADE-v0.5.md").read_text(encoding="utf-8"),st,a)
    story+=[PageBreak(),p("Limitações e fontes",st["head"]),p(reg["canonicalRule"],st["body"])]
    for x in reg["pending"]:story.append(p(x,st["body"]))
    save(story,None,{"sharedPackages":[x["id"] for x in reg["packages"] if x["moduleId"] is None],"sharedComponents":[x["componentId"] for x in detail["components"] if x["moduleId"] is None],"tasks":list(original),"views":[v["viewId"] for v in design["views"]]})
    for m in modules:
        mid=m["id"]; n=int(mid[-2:]); own=[x for x in detail["components"] if x["moduleId"]==mid]
        ps=[x for x in plan["packages"] if pindex[x["packageId"]]["moduleId"]==mid]
        rfids={r["id"] for r in rt["requirements"] if mid in r["moduleIds"]}|{r for x in own for r in x["requirementIds"]}
        ctrids={c["id"] for c in cc["contracts"] if c["authorityModuleId"]==mid}|{c for x in own for c in x["contractIds"]}
        testids={t["id"] for t in rt["tests"] if mid in t["moduleIds"]}|{t for x in own for t in x["testIds"]}
        ts=[x for x in task["tasks"] if mid in x["moduleIds"]]
        viewids={v for x in own for v in x["viewIds"]}
        story=cover(mid+" — "+m["name"].title(),m["responsibility"])
        story+=[p("Posição no bloco",st["head"]),graph(modules,n),p("Destaque do módulo focal. Consultar "+filename()+" para composição, regras transversais e operação integrada.",st["small"])]
        for i in range(1,8):
            a=ACCENTS[i-1];story+=section(i)
            match=re.search(rf"(?ms)^### V{i:02} — .*?\n(.*?)(?=^### V\d\d — |^## |\Z)",blocks[mid])
            if match:story+=flow(match.group(1),st,a)
            if i==1:story+=cards([r for r in rt["requirements"] if r["id"] in rfids],"Requisitos pertinentes","id",RF,st,a)
            if i==2:story+=[graph(modules,n),p("Relações lógicas de contexto; as portas e a autoridade de dados estão na ficha acima.",st["small"])]
            if i==3:
                story+=cards(ps,"Pacotes próprios","packageId",PF,st,a)
                story+=cards([x for x in own if not x["componentId"].startswith("UI-")],"Componentes de processamento","componentId",CF,st,a)
                story+=cards([x for x in detail["classes"] if mid in x["moduleIds"]],"Classes históricas","classId",CLS,st,a)
                story+=cards([c for c in cc["contracts"] if c["id"] in ctrids],"Contratos próprios e relacionados","id",CTR,st,a)
                story+=[p("Entradas, falhas, UoW e migrações compartilhadas: Overview, seção Engenharia. A autoridade de cada CTR permanece no proprietário indicado.",st["body"])]
            if i==4:
                story+=cards([x for x in own if x["componentId"].startswith("UI-")],"Componentes visuais próprios","componentId",CF,st,a)
                for v in design["views"]:
                    if v["viewId"] not in viewids:continue
                    story += [PageBreak(),p(v["viewId"]+" — "+v["name"],st["head"]),p("Tela integral — visão de usuário",st["sub"]),visual_layout(v,reg),p("Destaque do módulo na composição",st["sub"]),highlight(v,reg,mid)]
                    rr=[r for r in v["regions"] if any(cindex[c]["moduleId"]==mid for c in r["componentIds"])]
                    story += [table([["Região","Componentes focais / demais proprietários"]]+[[r["regionId"],"; ".join(cindex[c]["symbol"]+" ("+(cindex[c]["moduleId"] or "composição")+")" for c in r["componentIds"])] for r in rr],st,a)]
            if i==5:story+=tasks(ts,a)
            if i==6:story+=cards([t for t in rt["tests"] if t["id"] in testids],"Testes pertinentes — não executados","id",TST,st,a)
            if i==7:story+=[p("Release independente e composição fixada: ver Overview, seção Operação. Não há versões publicadas, compatibilidade real ou As-Built demonstrado nesta revisão.",st["body"])]
        story+=[PageBreak(),p("Fontes e lacunas",st["head"]),p("Os IDs e vínculos deste manual são projeções dos registros do repositório; nenhuma decisão exclusiva do PDF. A revisão semântica, desenhos definitivos, contratos internos e provas de runtime continuam pendentes.",st["body"])]
        save(story,m,{"packages":[x["packageId"] for x in ps],"components":[x["componentId"] for x in own],"requirements":sorted(rfids),"contracts":sorted(ctrids),"tests":sorted(testids),"tasks":[x["taskId"] for x in ts],"views":sorted(viewids)})
    union=lambda key:set().union(*(set(f["coverage"].get(key,[])) for f in files))
    assert len(files)==len(modules)+1
    assert union("packages")|union("sharedPackages")==set(pindex)
    assert union("components")|union("sharedComponents")==set(cindex)
    assert union("requirements")=={r["id"] for r in rt["requirements"]}
    assert union("tests")=={t["id"] for t in rt["tests"]}
    assert union("tasks")==set(original)
    (dest/"MANIFESTO.json").write_text(json.dumps({"block":reg["blockId"],"revision":revision,"commit":commit,"status":"candidate-not-homologated","files":files},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Generated",len(files),"PDFs; coverage assertions passed")
if __name__=="__main__":main()
