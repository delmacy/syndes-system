#!/usr/bin/env python3
"""Generate focused FO-06 manuals from the same versioned records."""
import argparse, csv, hashlib, html, json, re, subprocess
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, PageBreak, Spacer, Paragraph, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.pdfbase import pdfmetrics
from render_fo06_review import ROOT, VOLUMES, ACCENTS, NORMAL, BOLD, styles as base_styles, p, table as base_table, fiche, flow as base_flow, display_value, visual_layout

def read(root, name):
    return json.loads((root/name).read_text(encoding="utf-8"))

def graph(modules, architecture_text, focus=None):
    """Parse the actual candidate collaboration diagram, not a second hardcoded edge list."""
    mermaid=re.search(r"(?ms)^```mermaid\s*\n(.*?)^```",architecture_text)
    if not mermaid: raise ValueError("Missing canonical architecture diagram")
    raw=mermaid.group(1)
    labels={k:v for k,v in re.findall(r"(\w+)\[([^\]]+)\]",raw)}
    edges=re.findall(r"(?m)^\s*(\w+)(?:\[[^\]]+\])?\s*-->\s*(\w+)(?:\[[^\]]+\])?",raw)
    positions={1:(10,215),4:(180,215),5:(350,215),2:(10,155),3:(180,155),8:(350,155),6:(10,95),7:(180,95),9:(350,95),"O":(180,45),"U":(180,2)}
    ids={}
    for k,v in labels.items():
        num=re.match(r"^(\d{2})\s+",v)
        ids[k]=int(num.group(1)) if num else k
    if set(ids.values())!=set(positions): raise ValueError("Architecture topology changed: update geometry, not edges")
    d=Drawing(490,263); a=colors.HexColor("#1f4864"); grey=colors.HexColor("#aeb7bf")
    import math
    for left,right in edges:
        src,dst=ids[left],ids[right]
        x,y=positions[src];xx,yy=positions[dst];dx,dy=xx-x,yy-y
        # Intersect rectangle edges along the center-to-center ray.
        scale=min(65/abs(dx) if dx else float("inf"),17/abs(dy) if dy else float("inf"))
        sx,sy=x+65+dx*scale,y+17+dy*scale
        ex,ey=xx+65-dx*scale,yy+17-dy*scale
        col=a if focus is None or focus in (src,dst) else grey
        d.add(Line(sx,sy,ex,ey,strokeColor=col,strokeWidth=1.05))
        ang=math.atan2(ey-sy,ex-sx)
        d.add(Polygon([ex,ey,ex-6*math.cos(ang-.42),ey-6*math.sin(ang-.42),ex-6*math.cos(ang+.42),ey-6*math.sin(ang+.42)],fillColor=col,strokeColor=col))
    names={i+1:m["name"].title() for i,m in enumerate(modules)}
    for i,(x,y) in positions.items():
        active=focus is None or i==focus
        d.add(Rect(x,y,130,34,rx=4,ry=4,fillColor=colors.HexColor("#dce9f1" if active else "#f4f5f5"),strokeColor=a if active else grey,strokeWidth=1.8 if focus==i else .7))
        label=f"{i:02} {names[i]}" if isinstance(i,int) else {"O":"Composição autorizada","U":"UoW / portas / outbox"}[i]
        d.add(String(x+7,y+20,label,fontName=BOLD,fontSize=8.2,fillColor=colors.black))
        d.add(String(x+7,y+7,"Módulo focal" if focus==i else "FO-06" if isinstance(i,int) else "Fronteira compartilhada",fontName=NORMAL,fontSize=6.5,fillColor=colors.black))
    return d

def highlight(view, reg, mid):
    # Use exactly the same drawing and shell as the user view; only region fill/stroke and IDs change.
    d=visual_layout(view,reg,False)
    index={c["id"]:c for c in reg["components"]}
    width,height=485,224
    cols,rows=view["grid"]; dx,dy=(width-75)/cols,(height-30)/rows
    for r in view["regions"]:
        x,y,w,h=r["rect"]; x0=70+x*dx+2; y0=height-25-(y+h)*dy+2
        rw,rh=w*dx-4,h*dy-4
        hit=any(index[c]["moduleId"]==mid for c in r["componentIds"])
        edge=colors.HexColor("#725283" if hit else "#c3c8ce")
        d.add(Rect(x0,y0,rw,rh,rx=3,ry=3,fillColor=colors.HexColor("#e9deef" if hit else "#f5f5f5"),strokeColor=edge,strokeWidth=1.8 if hit else .6))
        label=r["regionId"]+" "+r["label"]
        line=""; lines=[]
        for word in label.split():
            nxt=(line+" "+word).strip()
            if line and pdfmetrics.stringWidth(nxt,BOLD,7.2)>rw-10:lines.append(line);line=word
            else:line=nxt
        if line:lines.append(line)
        for j,line in enumerate(lines):
            d.add(String(x0+5,y0+rh-11-9*j,line,fontName=BOLD if hit else NORMAL,fontSize=7.2,fillColor=colors.black))
    return d

class NavigableDoc(SimpleDocTemplate):
    def afterPage(self):
        if getattr(self,'page_frame',None):
            self.page_frame(self.canv,self)
    def afterFlowable(self, item):
        if getattr(item,"nav_key",None):
            self.canv.bookmarkPage(item.nav_key)
            self.canv.addOutlineEntry(item.nav_title,item.nav_key,level=item.nav_level,closed=item.nav_level==0)
            self.part_label=item.nav_part
            self.section_label=item.nav_title if item.nav_level==1 else ""
            self.accent=item.nav_accent

def nav(item,key,title,level,part,accent):
    # ReportLab Drawing enforces an attribute map; metadata is not a graphic property.
    for attr,val in (("nav_key",key),("nav_title",title),("nav_level",level),("nav_part",part),("nav_accent",accent)):
        object.__setattr__(item,attr,val)
    return item

def tinted(accent,amount=.08):
    a=colors.HexColor(accent)
    return colors.Color(1-amount+amount*a.red,1-amount+amount*a.green,1-amount+amount*a.blue)

def styles():
    st=base_styles()
    for key,size,lead,after in [("title",27,33,14),("head",17,22,9),("sub",12,16,6),("body",10.3,15.1,8),("small",8.3,11.6,5)]:
        st[key].fontSize=size;st[key].leading=lead;st[key].spaceAfter=after
    return st

def table(rows,st,accent):
    # Prefer a book-style table: no heavy grid; meaningful column widths.
    n=len(rows[0])
    weights=[.25,.75] if n==2 else [.23,.47,.30] if n==3 else [.19,.40,.27,.14] if n==4 else [1/n]*n
    head=ParagraphStyle("TableHead",fontName=BOLD,fontSize=8.8,leading=12,textColor=colors.black)
    body=ParagraphStyle("TableBody",fontName=NORMAL,fontSize=8.7,leading=12.2,textColor=colors.black,splitLongWords=True)
    t=Table([[p(display_value(x),head if i==0 else body) for x in row] for i,row in enumerate(rows)],colWidths=[490*w for w in weights],repeatRows=1,hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),tinted(accent,.14)),("LINEABOVE",(0,0),(-1,0),1.2,colors.HexColor(accent)),
        ("LINEBELOW",(0,0),(-1,0),.65,colors.HexColor(accent)),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f7f8f7")]),
        ("LINEBELOW",(0,1),(-1,-1),.25,colors.HexColor("#d9dedb")),("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7)]))
    return t

def flow(text,st,accent):
    """Render canonical Markdown into paragraphs, structured lists and tables."""
    result=[]; lines=text.splitlines(); i=0
    code_style=ParagraphStyle("TechnicalText",fontName="Courier",fontSize=8.2,leading=11.5,textColor=colors.black,spaceAfter=4,splitLongWords=True)
    bullet_style=ParagraphStyle("BulletText",parent=st["body"],leftIndent=12,firstLineIndent=-9,spaceAfter=5)
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line.startswith(chr(96)*3):
            lang=line[3:];i+=1;block=[]
            while i<len(lines) and not lines[i].strip().startswith(chr(96)*3):
                block.append(lines[i]);i+=1
            result.append(p("Referência técnica"+(" • "+lang if lang else ""),st["sub"]))
            for ln in block:result.append(p(ln,code_style))
        elif line.startswith("|"):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                row=[x.strip() for x in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"[:\-\s]+",x) for x in row):rows.append(row)
                i+=1
            if rows and all(len(row)==len(rows[0]) for row in rows):
                result+=[table(rows,st,accent),Spacer(1,9)]
            else:
                for row in rows:result.append(p(" | ".join(row),st["body"]))
            continue
        elif line.startswith("#"):
            result.append(p(line.lstrip("# ").strip(),st["head"] if line.startswith("## ") else st["sub"]))
        elif re.match(r"^[-*] ",line):
            result.append(p("• "+line[2:],bullet_style))
        else:
            result.append(p(line,st["body"]))
        i+=1
    return result

def editorial_card(title,fields,st,accent):
    """Editorial anatomy: identity, behavior, implementation, traceability."""
    label=ParagraphStyle("Field",fontName=BOLD,fontSize=7.8,leading=10,textColor=colors.black,spaceAfter=3)
    value=ParagraphStyle("Value",fontName=NORMAL,fontSize=9.4,leading=13.6,textColor=colors.black,spaceAfter=2,splitLongWords=True)
    heading=ParagraphStyle("Record",fontName=BOLD,fontSize=14,leading=18,textColor=colors.black,spaceAfter=5,splitLongWords=True)
    identity,symbol=(title.split(" — ",1)+[""])[:2] if " — " in title else (title,"")
    items=[p(identity,label),p(symbol or identity,heading)]
    primary={"Responsabilidade","Requisito","Aceite","Cenário","Oráculo","Interface","Estados / invariantes","Operação","Resolução"}
    refs={"Requisitos","Contratos","Testes","Vistas","Tarefas","Componentes","Origem","Alocação"}
    def field(k,v):
        return [p(k,label),p(display_value(v),value)]
    def band(title):
        q=ParagraphStyle("Group",fontName=BOLD,fontSize=8.5,leading=12,textColor=colors.black,spaceBefore=4,spaceAfter=5)
        return p(title,q)
    for k,v in fields:
        if k in primary:items.extend(field(k,v))
    for caption,group in [("IMPLEMENTAÇÃO E CONTEXTO",[(k,v) for k,v in fields if k not in primary|refs]),("RASTREABILIDADE",[(k,v) for k,v in fields if k in refs])]:
        if not group:continue
        items.append(band(caption))
        rows=[]
        for k,v in group:
            rows.append([p(k,label),p(display_value(v),value)])
        t=Table(rows,colWidths=[104,352],hAlign="LEFT")
        t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),6),
          ("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),4),("LINEBELOW",(0,0),(-1,-1),.25,colors.HexColor("#e1e5e2"))]))
        items.append(t)
    t=Table([[items]],colWidths=[490],hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),colors.white),("LINEABOVE",(0,0),(-1,-1),2,colors.HexColor(accent)),
        ("LINEBELOW",(0,0),(-1,-1),.65,colors.HexColor("#c9d2ce")),("LEFTPADDING",(0,0),(-1,-1),16),("RIGHTPADDING",(0,0),(-1,-1),16),("TOPPADDING",(0,0),(-1,-1),13),("BOTTOMPADDING",(0,0),(-1,-1),13)]))
    return KeepTogether([t,Spacer(1,16)])

def cards(rows,title,idfield,fields,st,accent):
    out=[p(title,st["head"])]
    if not rows:return out+[p("Nenhum registro aplicável declarado nesta revisão.",st["body"])]
    for x in rows:
        name=x.get("symbol",x.get("name",x.get("operation",x.get("title",""))))
        out.append(editorial_card(x[idfield]+" — "+name,[(label,x.get(key)) for key,label in fields],st,accent))
    return out

def part_panel(number,title,subtitle,accent):
    d=Drawing(490,262)
    col=colors.HexColor(accent); pale=tinted(accent,.075)
    d.add(Rect(0,0,490,262,fillColor=pale,strokeColor=None))
    d.add(Rect(0,254,490,8,fillColor=col,strokeColor=None))
    d.add(String(24,226,"SYNDES   /   FRONT OFFICE",fontName=BOLD,fontSize=11,fillColor=colors.black))
    d.add(String(24,144,number,fontName=BOLD,fontSize=69,fillColor=col))
    d.add(Line(24,125,466,125,strokeColor=col,strokeWidth=.85))
    # Split technical identity from human-readable heading.
    if " — " in title:
        code,name=title.split(" — ",1)
        d.add(String(24,103,code,fontName=BOLD,fontSize=10,fillColor=colors.black))
    else:
        name=title
    d.add(String(24,68,name,fontName=BOLD,fontSize=28,fillColor=colors.black))
    d.add(String(24,37,subtitle,fontName=NORMAL,fontSize=10.3,fillColor=colors.black))
    d.add(String(24,13,"MANUAL DE ENGENHARIA  /  AS-DESIGNED",fontName=BOLD,fontSize=7.5,fillColor=colors.black))
    return d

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
    combined=[]
    current_part="overview"
    current_label="FO-06 — Overview"
    architecture_text=(root/"COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md").read_text(encoding="utf-8")
    def filename(m=None):
        return m["id"] if m else "FO-06 Overview"
    def cover(title,sub):
        number="00" if current_part=="overview" else current_part[-2:]
        panel=part_panel(number,title,sub,ACCENTS[1] if current_part=="overview" else ACCENTS[2])
        nav(panel,"part-"+current_part,title,0,current_label,ACCENTS[1])
        return [panel,Spacer(1,12),p("As-Designed candidato • G00 pendente • não comprova implementação",st["small"]),
          p("Nesta parte",st["head"])]+[Paragraph(f'<link href="#{current_part}-chapter-{i+1:02}" color="#000000"><b>{i+1:02}</b>   {html.escape(v)}</link>',st["body"]) for i,v in enumerate(VOLUMES)]
    def section(i):
        title=f"{i:02} / {VOLUMES[i-1]}"
        heading=nav(p(title,st["title"]),f"{current_part}-chapter-{i:02}",title,1,current_label,ACCENTS[i-1])
        band=Drawing(490,24);band.add(Rect(0,0,490,24,fillColor=tinted(ACCENTS[i-1],.11),strokeColor=None));band.add(Rect(0,0,5,24,fillColor=colors.HexColor(ACCENTS[i-1]),strokeColor=None));band.add(String(12,8,"PERSPECTIVA  "+str(i).zfill(2)+"  /  "+current_label,fontName=BOLD,fontSize=8.3,fillColor=colors.black))
        return [PageBreak(),band,Spacer(1,8),heading,Spacer(1,8)]
    def tasks(rows,accent):
        return [p("Tarefas — escopos de impacto, não atribuição exclusiva",st["head"]),
          p(task["rule"],st["body"]),
          table([["ID / gate","Atividade","Dependências","Papel"]]+[[r["taskId"]+" / "+original[r["taskId"]]["gate"],original[r["taskId"]]["atividade"],original[r["taskId"]]["dependencias"] or "—",original[r["taskId"]]["papel"]] for r in rows],st,accent)]
    def save(story,m,coverage):
        if combined: combined.append(PageBreak())
        combined.extend(story)
        files.append({"moduleId":m["id"] if m else None,"coverage":coverage})
    def render():
        path=dest/f"SYNDES_FO-06_MANUAL_INTEGRADO_v{revision}.pdf"
        intro=[Spacer(1,26*mm),part_panel("FO-06","Central de Agendamento","Manual integrado • Overview + 9 módulos",ACCENTS[2]),
            Spacer(1,16),p("Engenharia, produto e sustentação",st["head"]),
            p("As-Designed candidato • G00 pendente",st["body"]),p("Revisão Git: "+commit,st["small"]),
            p("Edição documental: "+revision,st["small"]),
            p("O repositório é a fonte canônica. A edição histórica v0.4 permanece como referência visual e de reconciliação; as fontes editáveis originais ainda não foram recuperadas.",st["body"]),
            PageBreak(),p("Mapa de leitura",st["title"]),p("Selecione o Overview ou o módulo. Cada parte contém as sete perspectivas e links internos.",st["body"])]
        for part,label,desc in [("overview","00 — Overview","Visão integrada do bloco")]+[(m["id"],m["id"]+" — "+m["name"].title(),m["responsibility"]) for m in modules]:
            intro.append(Paragraph(f'<link href="#part-{part}" color="#000000"><b>{html.escape(label)}</b></link>',st["sub"]))
            intro.append(p(desc,st["body"]))
        doc=NavigableDoc(str(path),pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=19*mm,bottomMargin=18*mm,title="FO-06 — Manual integrado",author="Syndes")
        def frame(c,d):
            w,h=A4; accent=colors.HexColor(getattr(d,"accent",ACCENTS[2]))
            c.setFillColor(accent);c.rect(16*mm,h-11*mm,2*mm,5*mm,fill=1,stroke=0)
            c.setFillColor(colors.black);c.setFont(BOLD,8.2)
            c.drawString(20*mm,h-9*mm,"SYNDES / "+getattr(d,"part_label","FO-06"))
            c.setStrokeColor(colors.HexColor("#d5dad7"));c.line(16*mm,h-13*mm,w-16*mm,h-13*mm)
            c.line(16*mm,14*mm,w-16*mm,14*mm)
            c.setFillColor(colors.black);c.setFont(NORMAL,7)
            c.drawString(16*mm,10*mm,"v"+revision+" | "+commit[:10]+" | proposta")
            c.drawRightString(w-16*mm,10*mm,str(d.page))
        doc.page_frame=frame
        doc.build(intro+[PageBreak()]+combined)
        return path
    # Overview retains global composition and all shared package/component owners.
    story=cover("FO-06 — Overview","Central de Agendamento | visão integrada")
    story+=[p("Módulos do bloco",st["head"]),table([["Módulo","Responsabilidade"]]+[[m["id"],m["responsibility"]] for m in modules],st,ACCENTS[0])]
    overview= (root/"COMPONENTIZACAO-TRANSVERSAL-FO-06-v0.5.md").read_text(encoding="utf-8")
    for i in range(1,8):
        a=ACCENTS[i-1];story+=section(i)
        match=re.search(rf"(?ms)^## {i:02} — .*?\n(.*?)(?=^## |\Z)",overview)
        if match:story+=flow(match.group(1),st,a)
        if i==1:story+=[p("Inventário da revisão",st["head"]),table([["Elemento","Quantidade"]]+[[k,str(len(v))] for k,v in [("Módulos",modules),("Pacotes",reg["packages"]),("Componentes",detail["components"]),("Requisitos",rt["requirements"]),("Testes",rt["tests"]),("Tarefas",task["tasks"]),("Vistas",design["views"])]],st,a)]
        if i==2:story+=[graph(modules,architecture_text),p("Colaborações candidatas do diagrama Mermaid da seção 02 de COMPONENTIZACAO-TRANSVERSAL; não são imports nem topologia de deploy.",st["small"])]
        if i==3:
            story+=cards([x for x in plan["packages"] if pindex[x["packageId"]]["moduleId"] is None],"Pacotes compartilhados","packageId",PF,st,a)
            story+=cards([x for x in detail["components"] if x["moduleId"] is None],"Componentes de composição","componentId",CF,st,a)
            story+=flow((root/"CONTRATOS-DADOS-MIGRACOES-v0.5.md").read_text(encoding="utf-8"),st,a)
        if i==4:
            for v in design["views"]:
                story += [PageBreak(),p(v["viewId"]+" — "+v["name"],st["sub"]),visual_layout(v,reg),p("Mapa de propriedade",st["sub"]),visual_layout(v,reg,True),Spacer(1,5)]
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
        mid=m["id"]; current_part=mid; current_label=mid+" — "+m["name"].title(); n=int(mid[-2:]); own=[x for x in detail["components"] if x["moduleId"]==mid]
        ps=[x for x in plan["packages"] if pindex[x["packageId"]]["moduleId"]==mid]
        rfids={r["id"] for r in rt["requirements"] if mid in r["moduleIds"]}|{r for x in own for r in x["requirementIds"]}
        ctrids={c["id"] for c in cc["contracts"] if c["authorityModuleId"]==mid}|{c for x in own for c in x["contractIds"]}
        testids={t["id"] for t in rt["tests"] if mid in t["moduleIds"]}|{t for x in own for t in x["testIds"]}
        ts=[x for x in task["tasks"] if mid in x["moduleIds"]]
        viewids={v for x in own for v in x["viewIds"]}
        story=cover(mid+" — "+m["name"].title(),m["responsibility"])
        story+=[PageBreak(),p("Posição no bloco",st["head"]),graph(modules,architecture_text,n),p("Destaque do módulo focal. Consultar "+filename()+" para composição, regras transversais e operação integrada.",st["small"])]
        for i in range(1,8):
            a=ACCENTS[i-1];story+=section(i)
            match=re.search(rf"(?ms)^### V{i:02} — .*?\n(.*?)(?=^### V\d\d — |^## |\Z)",blocks[mid])
            if match:story+=flow(match.group(1),st,a)
            if i==1:story+=cards([r for r in rt["requirements"] if r["id"] in rfids],"Requisitos pertinentes","id",RF,st,a)
            if i==2:story+=[graph(modules,architecture_text,n),p("Relações lógicas de contexto; as portas e a autoridade de dados estão na ficha acima.",st["small"])]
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
        save(story,m,{"classes":[x["classId"] for x in detail["classes"] if mid in x["moduleIds"]],"packages":[x["packageId"] for x in ps],"components":[x["componentId"] for x in own],"requirements":sorted(rfids),"contracts":sorted(ctrids),"tests":sorted(testids),"tasks":[x["taskId"] for x in ts],"views":sorted(viewids)})
    union=lambda key:set().union(*(set(f["coverage"].get(key,[])) for f in files))
    assert len(files)==len(modules)+1
    assert union("packages")|union("sharedPackages")==set(pindex)
    assert union("components")|union("sharedComponents")==set(cindex)
    assert union("requirements")=={r["id"] for r in rt["requirements"]}
    assert union("tests")=={t["id"] for t in rt["tests"]}
    assert union("contracts")=={c["id"] for c in cc["contracts"]}
    assert union("classes")=={c["classId"] for c in detail["classes"]}
    assert union("views")=={v["viewId"] for v in design["views"]}
    assert union("tasks")==set(original)
    path=render()
    (dest/"MANIFESTO.json").write_text(json.dumps({"block":reg["blockId"],"revision":revision,"commit":commit,"status":"candidate-not-homologated","file":path.name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"parts":files},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Generated integrated PDF with",len(files),"parts; coverage assertions passed")
if __name__=="__main__":main()
