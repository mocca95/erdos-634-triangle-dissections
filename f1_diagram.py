"""Write the two verified example dissections to f1.svg."""
from math import sqrt
from pathlib import Path
from f1_theorem import area, seed, verify, expand, mul, norm, add

COLORS = ("#90cabb","#ffb14d","#b8b2df","#78a6d9","#a4d5e0","#e59c9a",
          "#dfc58e","#b1c8b1","#aac6e9","#c5b6d6","#d79973","#86bdad",
          "#398f9e","#398f9e")


def render():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="750" viewBox="0 0 1180 750">',
           '<title>Two scale-two F1 dissections into congruent triangles</title>',
           '<rect width="1180" height="750" fill="#ffffff"/>',
           '<g font-family="Helvetica,Arial,sans-serif" fill="#132f46">']
    def label(x,y,value,size=17,weight=400,color="#132f46"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{value}</text>')
    label(42,43,"The F1 construction at scale 2",28,700)
    label(42,85,"Grid regions",21,700)
    label(620,85,"Individual tiles",21,700)
    label(42,116,"The dark teal region combines two grid orientations.")
    label(620,116,"The orange triangle BZC turns 180° when z changes sign.")
    for row,(a,b,c) in enumerate([(3,5,7),(7,8,13)]):
        total = verify(a,b,c,full=True)
        m, board, pieces = seed(a,b,c)
        y0 = 362+row*306
        width = 486
        factor = width/board[2][1]
        z = c - m*a
        for column,x0 in enumerate([52,630]):
            def points(poly):
                return " ".join(f"{x0+factor*(y+0.5*x):.3f},{y0-factor*x*sqrt(3)/2:.3f}" for x,y in poly)
            def paint(poly,fill,stroke,pen):
                svg.append(f'<polygon points="{points(poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{pen}" stroke-linejoin="round"/>')
            for color,(i,X,j,Y,poly,coords) in zip(COLORS,pieces):
                if not area(poly):
                    continue
                paint(poly,color,color,0.6)
                if column:
                    u,v = mul(i,X),mul(j,Y)
                    diag = 1 if c not in (i,j) and norm(add(u,v))==c**4 else -1
                    for tri in expand(poly,u,v,[(0,0)]+coords,diag):
                        paint(tri,"none","#173348",0.85)
            if not column:
                for _,_,_,_,poly,_ in pieces:
                    paint(poly,"none","#173348",1.3)
            paint(board,"none","#132f46",2)
            label(x0-17,y0+7,"O",16,700)
            label(x0+width+7,y0+7,"U",16,700)
            label(x0+factor*board[1][0]/2-6,y0-factor*board[1][0]*sqrt(3)/2-9,"H",16,700)
        label(52,y0+38,f"Target sides   {m*a*b}, {m*b*c}, {m*b*(a+b)}",18,700)
        label(630,y0+38,f"{total} tiles of sides {a}, {b}, {c}       z = {z:+d}",18,700)
    svg.extend(["</g>","</svg>"])
    return "\n".join(svg)+"\n"


if __name__ == "__main__":
    Path("f1.svg").write_text(render(),encoding="utf-8")
