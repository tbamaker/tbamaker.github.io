import sys, copy; sys.path.insert(0,'.')
import model4
from model4 import *
from render import render
from PIL import Image, ImageDraw, ImageFont
import os
OUT="/home/user/tbamaker.github.io/portacarte/stl"; os.makedirs(OUT,exist_ok=True)
Rx=np.array([[0,0,1],[0,1,0],[-1,0,0]]).T
def tmesh(man):
    me=man.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts))
for md in (5.0,4.0):
    model4.P['mag_d']=md
    for k,name in (("B","verticale_magsafe"),("A","orizzontale")):
        one,_,_,info=make(k); t=tmesh(one); v=t.vertices@Rx.T; v-=v.min(0); v[:,:2]+=0
        trimesh.Trimesh(v,t.faces).export(f"{OUT}/portacarte_{name}_magneti{int(md)}x2_sul_fianco.stl")
model4.P['mag_d']=5.0
fnt=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
def tile(title,st,parts,eye,tgt,sz=(620,620)):
    im=render(parts,eye,tgt,size=sz,fov=0.62); d=ImageDraw.Draw(im)
    d.text((20,16),title,fill=(40,40,40),font=fnt(24)); d.text((20,48),st,fill=(110,110,110),font=fnt(20)); return im
tiles=[]
for k,lbl,c1,c2,tgt in (("B","B – Verticale + MagSafe",(40,170,165,255),(30,150,145,255),(31,7,45)),("A","A – Orizzontale",(235,120,50,255),(215,100,35,255),(46,7,31))):
    one,mags,ring,info=make(k); W,D,H=info['W'],info['D'],info['H']
    body,lid=split_open(one,info,-118)
    lm=[rotx(m,-118,D,info['hz']) for s,m in mags if s=="lid"]; bm=[m for s,m in mags if s=="body"]
    po=[tm(body,c1),tm(lid,c2)]+[tm(m,MAG) for m in lm+bm]+cards2(k=="A",(W-(85.6 if k=="A" else 54))/2,info['tf']+0.4+2.5+0.3,1.5)
    tiles.append(tile(lbl,"aperto · sedi magneti 5×2 a filo",po,(tgt[0]+110,-150,tgt[2]+120),(tgt[0],6,tgt[2]+12)))
    # print orientation on bed
    t=tmesh(one); v=t.vertices@Rx.T; v-=v.min(0); pm=trimesh.Trimesh(v,t.faces); pm.visual.face_colors=c1
    bed=trimesh.creation.box([180,180,1]); bed.apply_translation([v[:,0].max()/2,v[:,1].max()/2,-0.5]); bed.visual.face_colors=(60,60,66,255)
    ex=v.max(0)
    tiles.append(tile(lbl,"orientamento di stampa: sul fianco",[bed,pm],(ex[0]/2+120,-150,ex[2]/2+90),(ex[0]/2,ex[1]/2,ex[2]/2-5)))
    if k=="B":
        pc=[tm(one,c1),tm(ring,STEEL)]
        tiles.append(tile(lbl,"retro · incasso anello MagSafe",pc,(tgt[0]-120,D+170,tgt[2]+60),tgt))
row=Image.new("RGB",(620*5,620),(245,243,238))
for i,t in enumerate(tiles): row.paste(t,(i*620,0))
row.save("/home/user/tbamaker.github.io/portacarte/render_v4_finale.png"); print("ok")
