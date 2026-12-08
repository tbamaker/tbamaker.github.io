from model2 import *; from render import render
from PIL import Image, ImageDraw, ImageFont
fnt=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
views=[("A – Orizzontale","chiuso",designA2(False),(170,-170,120),(46,5,31),(760,600)),
       ("A – Orizzontale","aperto",designA2(True),(180,-170,150),(46,5,38),(760,600)),
       ("B – Verticale","chiuso",designB2(False),(150,-150,140),(30,5,45),(560,600)),
       ("B – Verticale","aperto",designB2(True),(170,-150,130),(30,5,58),(560,600))]
tiles=[]
for title,st,parts,eye,tgt,sz in views:
    im=render(parts,eye,tgt,size=sz,fov=0.62)
    d=ImageDraw.Draw(im); d.text((20,16),title,fill=(40,40,40),font=fnt(24)); d.text((20,48),st,fill=(110,110,110),font=fnt(20))
    tiles.append(im)
out=Image.new("RGB",(sum(t.width for t in tiles),600),(245,243,238)); x=0
for t in tiles: out.paste(t,(x,0)); x+=t.width
out.save("render_v2.png"); print("done")
