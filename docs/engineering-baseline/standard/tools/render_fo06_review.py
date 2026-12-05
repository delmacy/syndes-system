#!/usr/bin/env python3
"""Draft PDF from versioned FO-06 sources; not an integrated or homologated edition."""
import argparse, html, json, re, subprocess
from datetime import datetime, timezone
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, LongTable, TableStyle, KeepTogether
from reportlab.graphics.shapes import Drawing, Rect, String, Line

ROOT = Path(__file__).resolve().parents[4]
VOLUMES = ["Negócio e Produto", "Arquitetura", "Engenharia", "Design", "Gerenciamento", "Qualidade", "Operação e Sustentação"]
ACCENTS = ["#725d48","#1f4864","#1f5f44","#725283","#967437","#39747c","#535d66"]
RANGES = [(7,12),(13,20),(21,49),(50,64),(65,131),(132,148),(149,157)]
FONTDIR = Path("/usr/share/fonts/truetype/dejavu")
NORMAL, BOLD = "Helvetica", "Helvetica-Bold"
if (FONTDIR/"DejaVuSans.ttf").exists():
    pdfmetrics.registerFont(TTFont("ReviewSans", str(FONTDIR/"DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("ReviewBold", str(FONTDIR/"DejaVuSans-Bold.ttf")))
    NORMAL, BOLD = "ReviewSans", "ReviewBold"

def clean(x):
    return str(x).replace("\ufffe","-").replace("\uffff","").replace("\u00a0"," ").replace("\u200b","")

def styles():
    return {key: ParagraphStyle(key,fontName=font,fontSize=size,leading=leading,
                textColor=colors.black,spaceBefore=before,spaceAfter=after,
                keepWithNext=(key in ("head","sub")))
            for key,font,size,leading,before,after in [
                ("title",BOLD,26,32,0,14),("head",BOLD,16,21,8,7),
                ("sub",BOLD,10.5,15,6,4),("body",NORMAL,9,13,0,5),
                ("small",NORMAL,7.5,10.5,0,3)]}

def p(x, style):
    return Paragraph(html.escape(clean(x)).replace("\n","<br/>"),style)

def table(rows, st, accent):
    if not rows: return Spacer(1,1)
    n=len(rows[0])
    t=LongTable([[p(x,st["small"]) for x in row] for row in rows],
                colWidths=[490/n]*n,repeatRows=1,hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e6e9ed")),
        ("LINEABOVE",(0,0),(-1,0),1.4,colors.HexColor(accent)),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f6f7f9")]),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    return t

def ownership_map(labels,accent):
    # This is an ownership index, not a reproduction of a screen or a graph.
    h=12+len(labels)*34
    d=Drawing(490,h)
    a=colors.HexColor(accent)
    for i,label in enumerate(labels):
        y=h-30-i*34
        d.add(Rect(5,y,480,26,rx=3,ry=3,fillColor=colors.HexColor("#f5f6f8"),strokeColor=a))
        d.add(Rect(5,y,5,26,fillColor=a,strokeColor=a))
        d.add(String(17,y+9,clean(label)[:96],fontName=NORMAL,fontSize=7.7,fillColor=colors.black))
    return d

def flow(text,st,accent):
    result=[]; lines=text.splitlines(); i=0; fence=chr(96)*3
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1;continue
        if line.startswith(fence):
            block=[];lang=line[3:];i+=1
            while i<len(lines) and not lines[i].strip().startswith(fence):
                block.append(lines[i]);i+=1
            if lang=="mermaid":
                labels=re.findall(r'\["([^"]+)"\]',"\n".join(block))
                if labels and len(labels)<18:
                    result.append(ownership_map(labels,accent))
                result.append(p("Fonte do diagrama: "+" | ".join(block),st["small"]))
            else: result.append(p("\n".join(block),st["small"]))
        elif line.startswith("|"):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                row=[x.strip() for x in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"[:\-\s]+",x) for x in row): rows.append(row)
                i+=1
            if rows and all(len(row)==len(rows[0]) for row in rows):
                result.append(table(rows,st,accent));result.append(Spacer(1,5))
            else:
                for row in rows: result.append(p(" | ".join(row),st["small"]))
            continue
        elif line.startswith("#"):
            result.append(p(line.lstrip("# ").strip(),st["head"] if line.startswith("## ") else st["sub"]))
        else: result.append(p(line,st["body"]))
        i+=1
    return result

def visual_layout(view, registry, technical=False):
    """Two representations of the same source geometry, not a final UI mockup."""
    width,height=485,224
    d=Drawing(width,height)
    d.add(Rect(1,1,width-2,height-2,rx=5,ry=5,fillColor=colors.white,strokeColor=colors.HexColor("#94a3b8")))
    d.add(Rect(1,height-22,width-2,21,fillColor=colors.HexColor("#e2e8f0"),strokeColor=None))
    d.add(String(8,height-15,"SYNDES   |   "+view["name"],fontName=BOLD,fontSize=8,fillColor=colors.black))
    d.add(Rect(1,1,65,height-23,fillColor=colors.HexColor("#f1f5f9"),strokeColor=None))
    for i,label in enumerate(["Início","Atendimento","Agenda","Clientes","Configuração"]):
        d.add(String(7,height-39-i*16,label,fontName=NORMAL,fontSize=6.6,fillColor=colors.black))
    cmap={c["id"]:c for c in registry["components"]}
    cols,rows=view["grid"]
    dx,dy= (width-75)/cols,(height-30)/rows
    palette=["#15803d","#0f766e","#2563eb","#9333ea","#a16207","#64748b","#b45309","#be185d","#0891b2"]
    def wrap_label(label, maxw, font, size):
        lines=[]; line=""
        for word in label.split():
            nextline=(line+" "+word).strip()
            if line and pdfmetrics.stringWidth(nextline,font,size)>maxw:
                lines.append(line);line=word
            else: line=nextline
        if line:lines.append(line)
        return lines
    for region in view["regions"]:
        x,y,w,h=region["rect"]
        x0=70+x*dx+2;y0=height-25-(y+h)*dy+2
        rw,rh=w*dx-4,h*dy-4
        owners={cmap[cid].get("moduleId") for cid in region["componentIds"]}
        color="#64748b"
        if len(owners)==1 and None not in owners:
            color=palette[int(next(iter(owners)).split("-")[-1])-1]
        edge=colors.HexColor(color if technical else "#94a3b8")
        fill=colors.Color(edge.red*.12+.88,edge.green*.12+.88,edge.blue*.12+.88) if technical else colors.HexColor("#f8fafc")
        d.add(Rect(x0,y0,rw,rh,rx=3,ry=3,fillColor=fill,strokeColor=edge,strokeWidth=.8))
        label=region["label"]
        if technical:label=region["regionId"]+" "+label
        ls=wrap_label(label,rw-10,BOLD,7.2)
        for k,line in enumerate(ls):
            d.add(String(x0+5,y0+rh-11-9*k,line,fontName=BOLD,fontSize=7.2,fillColor=colors.black))
        if not technical and rh>38:
            for k in range(min(3,int((rh-21)/11))):
                d.add(Line(x0+6,y0+8+k*9,x0+rw-6,y0+8+k*9,strokeColor=colors.HexColor("#cbd5e1"),strokeWidth=.5))
    return d

def divider(index, name, accent):
    d=Drawing(490,690)
    c=colors.HexColor(accent)
    d.add(Rect(2,2,486,686,rx=12,ry=12,fillColor=c,strokeColor=None))
    d.add(String(24,645,"SYNDES",fontName=BOLD,fontSize=15,fillColor=colors.white))
    d.add(String(24,435,f"{index:02}",fontName=BOLD,fontSize=96,fillColor=colors.white))
    d.add(String(24,382,name,fontName=BOLD,fontSize=22,fillColor=colors.white))
    d.add(String(24,349,"FO-06 | Central de Agendamento",fontName=NORMAL,fontSize=12,fillColor=colors.white))
    d.add(Line(24,72,466,72,strokeColor=colors.white,strokeWidth=.6))
    d.add(String(24,49,"DOCUMENTAÇÃO MODULAR • V0.5",fontName=NORMAL,fontSize=9,fillColor=colors.white))
    return d

def display_value(value):
    if value is None: return "Pendente ou não aplicável conforme registro"
    if isinstance(value,list): return "; ".join(display_value(x) for x in value) if value else "Nenhum vínculo declarado"
    if isinstance(value,dict): return "; ".join(f"{k}: {display_value(v)}" for k,v in value.items())
    return str(value)

def fiche(title,fields,st,accent):
    rows=[["Campo","Especificação"]]+[[k,display_value(v)] for k,v in fields]
    if len(rows)==1: return [p(title,st["sub"])]
    t=LongTable([[p(x,st["small"]) for x in row] for row in rows],colWidths=[125,365],repeatRows=1,hAlign="LEFT")
    a=colors.HexColor(accent)
    tint=colors.Color(.87+.13*a.red,.87+.13*a.green,.87+.13*a.blue)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),tint),("LINEABOVE",(0,0),(-1,0),1.2,a),
       ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f5f6f5")]),
       ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
    return [KeepTogether([p(title,st["sub"]),t,Spacer(1,8)])]

def typed_records(title, data, key, primary, labels, st, accent):
    out=[p(title,st["head"])]
    for row in data[key]:
        out+=fiche(str(row[primary])+" — "+str(row.get("symbol",row.get("name",row.get("title",row.get("operation",""))))),
            [(label,row.get(field)) for field,label in labels],st,accent)
    return out

def modular_cards(root, registry, design, index, st, accent):
    load=lambda filename:json.loads((root/filename).read_text(encoding="utf-8"))
    detail=load("DETALHAMENTO-COMPONENTES-v0.5.json")
    plan=load("IMPLEMENTACAO-PACOTES-v0.5.json")
    rt=load("RASTREABILIDADE-RF-TST-v0.5.json")
    cc=load("RASTREABILIDADE-CTR-CLS-v0.5.json")
    tasks=load("RASTREABILIDADE-TASKS-v0.5.json")
    result=[]
    if index==1:
        result+=typed_records("Inventário de módulos",registry,"modules","id",[("name","Módulo"),("responsibility","Responsabilidade"),("ui","Interface"),("uiJustification","Justificativa"),("state","Estado")],st,accent)
    if index==2:
        result += [p("Grafo de dependências de pacotes — matriz dirigida",st["head"]),table([["Pacote","Dependências declaradas"]]+[[x["name"],display_value(x["packageDependencies"])] for x in plan["packages"]],st,accent)]
    if index==3:
        result+=typed_records("Fichas de implementação dos pacotes",plan,"packages","packageId",[("name","Nome"),("proposedPath","Caminho"),("proposedPublicExports","Exports"),("packageDependencies","Dependências locais"),("externalDependencies","Dependências externas"),("consumer","Consumidor"),("state","Estado")],st,accent)
        result+=typed_records("Fichas técnicas dos componentes",detail,"components","componentId",[("moduleId","Proprietário"),("packageId","Pacote"),("proposedSource","Caminho"),("responsibility","Responsabilidade"),("interfaceCandidate","Interface candidata"),("statesOrInvariant","Estados e invariantes"),("requirementIds","Requisitos"),("contractIds","Contratos"),("testIds","Testes"),("viewIds","Vistas"),("state","Estado")],st,accent)
        result+=typed_records("Classes históricas",detail,"classes","classId",[("symbol","Símbolo"),("methodNames","Métodos"),("moduleIds","Módulos"),("componentIds","Componentes"),("resolution","Resolução")],st,accent)
        result+=typed_records("Requisitos funcionais",rt,"requirements","id",[("title","Obrigação"),("acceptance","Aceite"),("moduleIds","Módulos"),("sourcePage","Página de origem"),("allocationStatus","Alocação")],st,accent)
        result+=typed_records("Contratos públicos",cc,"contracts","id",[("operation","Operação"),("authorityModuleId","Autoridade"),("contractPackageId","Pacote"),("requirementIds","Requisitos"),("testIds","Testes"),("sourcePage","Página de origem"),("allocationStatus","Alocação")],st,accent)
        result+=flow((root/"CONTRATOS-DADOS-MIGRACOES-v0.5.md").read_text(encoding="utf-8"),st,accent)
    if index==4:
        ui={"components":[x for x in detail["components"] if x["componentId"].startswith("UI-")]}
        result+=typed_records("Fichas dos componentes visuais",ui,"components","componentId",[("moduleId","Proprietário"),("packageId","Pacote"),("responsibility","Responsabilidade"),("interfaceCandidate","Props e ações"),("statesOrInvariant","Estados"),("viewIds","Vistas"),("testIds","Testes")],st,accent)
    if index==5:
        groups={}
        for x in tasks["tasks"]:
            key=(x["scope"],tuple(x["moduleIds"]),tuple(x["packageIds"]))
            groups.setdefault(key,[]).append(x["taskId"])
        result+=[p("Escopos de impacto das tarefas",st["head"]),p(tasks["rule"],st["body"])]
        for n,((scope,modules,packages),ids) in enumerate(groups.items(),1):
            result+=fiche(f"Escopo {n:02}",[("Natureza",scope),("Módulos",list(modules)),("Pacotes",list(packages)),("Tarefas",ids)],st,accent)
    if index==6:
        result+=typed_records("Fichas dos 36 cenários de teste",rt,"tests","id",[("title","Cenário"),("oracle","Oráculo"),("moduleIds","Módulos"),("requirementIds","Requisitos"),("taskIds","Tarefas"),("profile","Perfil"),("executionStatus","Execução"),("sourcePage","Página de origem"),("allocationStatus","Alocação")],st,accent)
        audit=load("AUDITORIA-ESTRUTURAL-v0.5.json")
        result+=fiche("Auditoria estrutural",list(audit.items()),st,accent)
    if index==7:
        result+=flow((root/"RELEASES-COMPATIBILIDADE-v0.5.md").read_text(encoding="utf-8"),st,accent)
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--block",type=Path,default=ROOT/"docs/engineering-baseline/blocks/FO-06")
    args=ap.parse_args();root=args.block
    commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    branch=subprocess.check_output(["git","rev-parse","--abbrev-ref","HEAD"],cwd=ROOT,text=True).strip()
    st=styles();story=[Spacer(1,22*mm),p("SYNDES SYSTEM / FRONT OFFICE",st["sub"]),
        p("FO-06 — Central de Agendamento",st["title"]),p("Caderno de revisão modular v0.5",st["head"]),
        p("AS-DESIGNED CANDIDATO • NÃO INTEGRAL • NÃO HOMOLOGADO",st["sub"]),
        p("Representação derivada do checkout Git identificado. Não substitui as fontes do repositório. A camada histórica recuperada não inclui os gráficos originais ou as fontes editáveis; a consolidação semântica permanece pendente.",st["body"]),
        p("Commit: "+commit,st["small"]),p("Branch: "+branch,st["small"]),
        p("Geração UTC: "+datetime.now(timezone.utc).isoformat(timespec="seconds"),st["small"]),
        Spacer(1,9*mm),p("Índice de volumes",st["head"])]
    for i,v in enumerate(VOLUMES): story.append(p(f"{i+1:02} — {v}",st["body"]))
    story.append(p("Apêndice técnico: normas, registros e rastreabilidade",st["body"]))
    fichas=(root/"FICHAS-MODULARES-v0.5.md").read_text(encoding="utf-8")
    blocks=re.split(r"(?m)^## (?=MOD-FO-06-)",fichas)[1:]
    registry=json.loads((root/"MODULAR-REGISTRY-v0.5.json").read_text(encoding="utf-8"))
    design=json.loads((root/"DESIGN-REGIOES-v0.5.json").read_text(encoding="utf-8"))
    archive={}
    for f in sorted((root/"historical-v04").glob("P*.txt")):
        parts=re.split(r"<PARSED TEXT FOR PAGE:\s*(\d+)\s*/\s*157>",f.read_text(encoding="utf-8"))
        for k in range(1,len(parts)-1,2):archive[int(parts[k])]=parts[k+1].strip()
    for i,(name,accent,span) in enumerate(zip(VOLUMES,ACCENTS,RANGES),1):
        story+=[PageBreak(),divider(i,name,accent),PageBreak(),p(name,st["title"]),p("Visão por módulo — revisão v0.5",st["head"])]
        for b in blocks:
            match=re.search(rf"(?ms)^### V{i:02} — .*?\n(.*?)(?=^### V\d\d — |\Z)",b)
            if match:
                story.append(p(b.splitlines()[0],st["sub"]))
                story+=flow(match.group(1),st,accent)
        if i==4:
            story+=[PageBreak(),p("Mapas de propriedade das dez vistas",st["head"])]
            for view in design["views"]:
                story+=[PageBreak(),p(view["viewId"]+" — "+view["name"],st["head"]),
                        p("Visão de usuário — wireframe candidato",st["sub"]),visual_layout(view,registry),
                        Spacer(1,8),p("Visão de engenharia — propriedade das regiões",st["sub"]),
                        visual_layout(view,registry,True),p("A geometria é compartilhada; cores e IDs identificam regiões, não autoridade de dados. Regiões com múltiplos módulos têm legenda no inventário.",st["small"])]
            story+=[PageBreak(),p("Inventário de propriedade e composição",st["head"])]
            story+=flow((root/"DESIGN-MAPAS-FO-06-v0.5.md").read_text(encoding="utf-8"),st,accent)
        story+=[PageBreak()]
        story+=modular_cards(root,registry,design,i,st,accent)
    story+=[PageBreak(),p("Normas e referências",st["title"])]
    for f in [root.parent.parent/"standard/V00-STD-003.md",root.parent.parent/"standard/PADRAO-EDITORIAL-PDF.md",root/"COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md"]:
        story+=[p(f.name,st["head"])];story+=flow(f.read_text(encoding="utf-8"),st,ACCENTS[-1])
    story+=[PageBreak(),p("Arquivo histórico — limitação explícita",st["title"]),
        p("A edição v0.4 visual não foi incorporada ao checkout como fonte editável. O texto recuperado de 150 páginas permanece em historical-v04, com paginação de origem, para auditoria; esta renderização não reproduz os desenhos históricos. A representação visual integral depende da recuperação das fontes editáveis. Não substituir a edição histórica por um dump de extração.",st["body"]),
        table([["Volume","Faixa de origem v0.4"]]+[[name,f"{lo}–{hi}"] for name,(lo,hi) in zip(VOLUMES,RANGES)],st,ACCENTS[-1])]
    args.output.parent.mkdir(parents=True,exist_ok=True)
    doc=SimpleDocTemplate(str(args.output),pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=18*mm,bottomMargin=18*mm,title="Syndes FO-06 — Caderno de revisão modular",author="Syndes")
    def footer(c,d):
        w,h=A4;c.setStrokeColor(colors.HexColor("#cbd5e1"));c.line(16*mm,14*mm,w-16*mm,14*mm)
        c.setFillColor(colors.black);c.setFont(NORMAL,7)
        c.drawString(16*mm,10*mm,"SYNDES | FO-06 | revisão "+commit[:10]+" | proposta")
        c.drawRightString(w-16*mm,10*mm,str(d.page))
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(args.output)
if __name__=="__main__":main()
