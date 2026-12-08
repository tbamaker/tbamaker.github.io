from model import *; from render import render
from PIL import Image, ImageDraw, ImageFont
import trimesh
fnt=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
views=[("A – Tappo a pressione","chiuso",designA(False),(150,-150,140),(29,5,45)),
       ("A – Tappo a pressione","aperto",designA(True),(170,-90,150),(29,5,62)),
       ("B – Pacchetto di sigarette","chiuso",designB(False),(150,-150,140),(30,5,45)),
       ("B – Pacchetto di sigarette","aperto",designB(True),(170,-150,130),(30,5,60))]
tiles=[]
for title,st,parts,eye,tgt in views:
    im=render(parts,eye,tgt,size=(600,760),fov=0.62)
    d=ImageDraw.Draw(im); d.text((20,16),title,fill=(40,40,40),font=fnt(24)); d.text((20,48),st,fill=(110,110,110),font=fnt(20))
    tiles.append(im)
W=600*4; out=Image.new("RGB",(W,760),(245,243,238))
for i,t in enumerate(tiles): out.paste(t,(i*600,0))
out.save("render_AB.png"); print("done")
