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
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, LongTable, TableStyle
from reportlab.graphics.shapes import Drawing, Rect, String, Line

ROOT = Path(__file__).resolve().parents[4]
VOLUMES = ["Negócio e Produto", "Arquitetura", "Engenharia", "Design", "Gerenciamento", "Qualidade", "Operação e Sustentação"]
ACCENTS = ["#16803d","#2563eb","#9333ea","#be185d","#b45309","#0e7490","#475569"]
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
        story+=[PageBreak(),ownership_map([f"VOLUME {i:02} — {name}"],accent),p(name,st["title"]),p("Visão por módulo — revisão v0.5",st["head"])]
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
        story+=[PageBreak(),p("Referência histórica recuperada",st["head"]),
                p("Texto da edição v0.4, sem gráficos originais. Não altera a precedência das revisões.",st["body"])]
        for n in range(span[0],span[1]+1):
            story.append(p(f"Página de origem {n}",st["sub"]))
            for ln in archive.get(n,"Sem texto recuperado; verificar fonte visual/editável.").splitlines():
                if ln.strip():story.append(p(ln,st["small"]))
    story+=[PageBreak(),p("Apêndice técnico",st["title"]),p("Introdução histórica recuperada (p. 1–6)",st["head"])]
    for n in range(1,7):
        story.append(p(f"Página de origem {n}",st["sub"]))
        for ln in archive.get(n,"Sem texto recuperado.").splitlines():
            if ln.strip():story.append(p(ln,st["small"]))
    for f in [root.parent.parent/"standard/V00-STD-003.md",root/"COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md",root/"CONTRATOS-DADOS-MIGRACOES-v0.5.md",root/"RELEASES-COMPATIBILIDADE-v0.5.md"]:
        story+=[PageBreak(),p(f.name,st["head"])];story+=flow(f.read_text(encoding="utf-8"),st,ACCENTS[-1])
    for filename in ["MODULAR-REGISTRY-v0.5.json","IMPLEMENTACAO-PACOTES-v0.5.json","RASTREABILIDADE-RF-TST-v0.5.json","RASTREABILIDADE-CTR-CLS-v0.5.json","RASTREABILIDADE-TASKS-v0.5.json","DETALHAMENTO-COMPONENTES-v0.5.json","DESIGN-REGIOES-v0.5.json","AUDITORIA-ESTRUTURAL-v0.5.json"]:
        story+=[PageBreak(),p(filename,st["head"])]
        for key,value in json.loads((root/filename).read_text(encoding="utf-8")).items():
            if isinstance(value,list) and value and isinstance(value[0],dict):
                story.append(p(key,st["sub"]))
                for row in value:
                    story.append(p(row.get("id",row.get("taskId",row.get("packageId","Registro"))),st["sub"]))
                    for k,v in row.items():story.append(p(k+": "+json.dumps(v,ensure_ascii=False),st["small"]))
            else:story.append(p(key+": "+json.dumps(value,ensure_ascii=False),st["small"]))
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
