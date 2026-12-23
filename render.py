"""Build both preprints from the Markdown manuscripts and the computed SVG.

Needs ReportLab and DejaVu Sans / Serif (regular, bold). Set DEJAVU_DIR
to the folder containing the TTF files if automatic lookup fails.
"""
from pathlib import Path
import os
import re
from html import escape
from xml.etree import ElementTree as ET

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

home = Path.home()
dirs = [Path(os.environ.get("DEJAVU_DIR", ".")), Path("/usr/share/fonts/truetype/dejavu"),
        home / "Library/Fonts", Path("/Library/Fonts")]
dirs.extend((home/".cache/codex-runtimes").glob("*/dependencies/native/libreoffice-headless/libreoffice/*.app/Contents/Resources/fonts/truetype"))
fonts = next(d for d in dirs if (d/"DejaVuSerif.ttf").is_file())
for name, filename in (("Serif", "DejaVuSerif"), ("Sans", "DejaVuSans")):
    for ext in ("", "-Bold"):
        pdfmetrics.registerFont(TTFont(name+ext, str(fonts / (filename+ext+".ttf"))))
    pdfmetrics.registerFontFamily(name, normal=name, bold=name+"-Bold")

ink, accent, muted = "#172D42", "#00695E", "#526776"
W,H = A4
L = 48
width = W-2*L
out = Path("output/pdf")
out.mkdir(parents=True, exist_ok=True)


def inline(raw):
    s = escape(raw, quote=False)
    s = re.sub(r'\[([^]]+)\]\((https://[^)]+)\)', r'<link href="\2" color="#00695E"><u>\1</u></link>', s)
    s = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', s)
    return s.replace("^(1/3)", "<super>1/3</super>").replace("^(2m)", "<super>2m</super>")


def maths(expr):
    for k,v in [(r"\lceil","⌈"), (r"\rceil","⌉"), (r"\lfloor","⌊"), (r"\rfloor","⌋"),
                (r"\qquad","    "), (r"\quad","  "), (r"\ge","≥"), (r"\le","≤"),
                (r"^\circ","°"), ("^2","²"), ("_0","₀"), ("-", "−"), ("&","")]:
        expr=expr.replace(k,v)
    expr=expr.replace(r"\big", "").replace(r"\|", "‖")
    return " ".join(expr.split())


def clean(s):
    return re.sub(r"\$([^$]*)\$", lambda m: maths(m[1]), s)


def blocks(source):
    display = False
    table = []
    for line in source.splitlines()+[""]:
        if line.startswith("|"):
            if not line.startswith("|---") and not line.startswith("| ---"):
                table.append([clean(c.strip()) for c in line.strip("|").split("|")])
            continue
        if table:
            yield ("table",table)
            table = []
        if not line or line.startswith("!["):
            continue
        if line == "$$":
            display = not display
            continue
        if display:
            if "aligned" not in line:
                yield "eq", maths(line.rstrip("\\"))
        elif line.startswith("> "):
            yield "callout",line[2:]
        elif line.startswith("## "):
            yield "section", line[3:]
        elif line.startswith("# "):
            yield "title", line[2:]
        elif line.startswith("Tony "):
            yield "author",line
        elif re.match(r'^\[\d+\]',line):
            yield "ref",line
        else:
            yield "text",clean(line)


def pstyle(font, sz, color=ink, ratio=1.38, align=0):
    return ParagraphStyle("block",fontName=font,fontSize=sz,leading=sz*ratio,
                          textColor=HexColor(color),alignment=align,splitLongWords=False)


def diagram(c, top):
    scale=width/1180
    c.saveState()
    c.translate(L, top-750*scale)
    c.scale(scale,scale)
    for el in ET.parse("f1.svg").iter():
        if el.tag.endswith("polygon"):
            path=c.beginPath()
            for i,xy in enumerate(el.get("points").split()):
                x,y=map(float,xy.split(","))
                (path.lineTo if i else path.moveTo)(x,750-y)
            path.close()
            fill=el.get("fill")
            c.setStrokeColor(HexColor(el.get("stroke")))
            c.setLineWidth(float(el.get("stroke-width")))
            c.setLineJoin(1)
            if fill!="none":
                c.setFillColor(HexColor(fill))
            c.drawPath(path,stroke=1,fill=fill!="none")
        elif el.tag.endswith("text"):
            c.setFillColor(HexColor(el.get("fill")))
            c.setFont("Sans-Bold" if el.get("font-weight")=="700" else "Sans",float(el.get("font-size")))
            c.drawString(float(el.get("x")),750-float(el.get("y")),el.text)
    c.restoreState()
    return top-750*scale


def compose(c, group, y, size, draw):
    def put(s, st, x=L, w=width, after=7):
        nonlocal y
        para=Paragraph(inline(s),st)
        _,ph=para.wrap(w,1000)
        y-=ph
        if draw:
            para.drawOn(c,x,y)
        y-=after
    def box(x,b,w,h,col):
        if draw:
            c.setFillColor(HexColor(col))
            c.rect(x,b,w,h,stroke=0,fill=1)
    for kind,s in group:
        if kind=="title":
            put(s,pstyle("Serif-Bold",22,ink,1.15),after=8)
        elif kind=="author":
            put(s,pstyle("Sans",10,accent),after=17)
        elif kind=="section":
            if y < H-68: y-=5
            put(s,pstyle("Sans-Bold",14.5,accent),after=9)
        elif kind=="callout":
            orig=y
            put(s,pstyle("Serif",size,accent),L+14,width-24,9)
            box(L, y+9, 2.4, orig-y-9,accent)
        elif kind=="ref":
            put(s,pstyle("Sans",size-.9,ink,1.28),after=8)
        elif kind=="table":
            ratios = ([.46,.21,.21,.12] if len(s[0])==4 else
                      [.21,.22,.57] if s[0][0]=="Piece" else [.26,.37,.37])
            for i,row in enumerate(s):
                height=size*1.35+6
                box(L,y-height,width,height,ink if not i else ("#E4F2EF" if i%2 else "#F3F7F9"))
                x=L
                for cell,rat in zip(row,ratios):
                    style=pstyle("Sans" if i else "Sans-Bold",size-.9,ink if i else "#FFFFFF")
                    para=Paragraph(inline(cell),style)
                    _,hh=para.wrap(width*rat-10,100)
                    if draw:
                        if hh>height: raise ValueError(cell)
                        para.drawOn(c,x+6,y-(height+hh)/2)
                    x+=rat*width
                y-=height
            y-=10
        elif kind=="eq":
            put(s,pstyle("Serif",size,accent,1.25,1),after=3.5)
        elif kind=="graphic":
            y=diagram(c,y) if draw else y-750*width/1180
        else:
            put(s,pstyle("Serif",size))
    return y


def build(name,source,starts,short):
    items=list(blocks(Path(source).read_text()))
    pages=[[]]
    for kind,s in items:
        if isinstance(s,str) and any(s.startswith(word) for word in starts):
            pages.append([])
        pages[-1].append((kind,s))
    if name=="f1":
        pages[-1].insert(-1,("graphic",""))
    c=Canvas(str(out/(name+".pdf")),pagesize=A4,invariant=1)
    c.setTitle(items[0][1])
    c.setAuthor("Tony Montero Canete")
    for page,group in enumerate(pages,1):
        header="ERDŐS  634     /     "+short
        c.setFont("Sans-Bold",8.5)
        c.setFillColor(HexColor(accent))
        c.drawString(L,H-35,header)
        c.setFont("Sans",8.5)
        c.setFillColor(HexColor(muted))
        c.drawRightString(W-L,H-35,"PREPRINT     ·     23 DEC 2026")
        c.setStrokeColor(HexColor("#BDD0D3"))
        c.setLineWidth(.65)
        for y in (H-44,42): c.line(L,y,W-L,y)
        c.drawString(L,26,"Tony Montero Canete     /     Partial results on congruent triangle dissections")
        c.drawRightString(W-L,26,f"{page}   /   {len(pages)}")
        size=10.65
        while compose(c,group,H-60,size,False)<48 and size>8:
            size-=.05
        y=compose(c,group,H-60,size,True)
        print(name,page,group[0][1][:34],round(size,2),round(y))
        if y<45: raise ValueError("page overflow")
        c.showPage()
    c.save()


if __name__=="__main__":
    build("powerful","paper.md",["2. Geometric","3. The arithmetic","**Lemma 5.",
        "4. Construction","6. An obstruction","References and verification"],"POWERFUL NUMBERS")
    build("f1","f1.md",["Seed at scale","Grid subdivision and coverage","Extension and the other counts"],"120° TILINGS")
