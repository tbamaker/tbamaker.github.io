from model3 import *; from render import render
from PIL import Image, ImageDraw, ImageFont
fnt=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
def tile(title,st,parts,eye,tgt,sz):
    im=render(parts,eye,tgt,size=sz,fov=0.62); d=ImageDraw.Draw(im)
    d.text((20,16),title,fill=(40,40,40),font=fnt(24)); d.text((20,48),st,fill=(110,110,110),font=fnt(20)); return im
rows=[]
for k,name,c in [("B","B – Verticale",(31,6,45)),("A","A – Orizzontale",(46,6,31))]:
    pc,dims,_,_=build(k,False); po,_,_,_=build(k,True)
    W,D,H=dims
    t=[tile(name,"chiuso",pc,(c[0]+130,-140,c[2]+90),c,(620,620)),
       tile(name,"aperto · magneti di chiusura",po,(c[0]+110,-150,c[2]+120),(c[0],6,c[2]+12),(620,620)),
       tile(name,"retro · anello MagSafe" if k=="B" else "retro · MagSafe non ci sta",pc,(c[0]-120,D+170,c[2]+60),c,(620,620))]
    r=Image.new("RGB",(1860,620),(245,243,238))
    for i,x in enumerate(t): r.paste(x,(i*620,0))
    rows.append(r)
out=Image.new("RGB",(1860,1240)); out.paste(rows[0],(0,0)); out.paste(rows[1],(0,620)); out.save("render_v3.png"); print("ok")
