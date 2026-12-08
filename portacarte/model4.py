"""Portacarte flip-top in TPU - modello parametrico (v4)."""
import numpy as np, manifold3d as m3d, trimesh
from model import box, tm, rotx, CARDC
from model2 import rbox, cards2
M=m3d.Manifold
STEEL=(185,188,195,255); MAG=(120,122,130,255)
def cyl_y(x,z,d,y0,y1,seg=48): return M.cylinder(y1-y0,d/2,d/2,seg).rotate([-90,0,0]).translate([x,y0,z])

P=dict(
  card_space=6.5,   # spazio carte (6 carte + banconota)
  ts=1.2,           # pareti laterali
  skin=0.45,        # parete che copre il magnete (1 linea con ugello 0.4)
  mag_d=5.0, mag_h=2.0, mag_fit_d=0.1, mag_fit_h=0.05,   # magnete 5x2 (per 4x2 -> mag_d=4.0)
  clr=0.4,          # gioco coperchio/colletto (TPU: non scendere sotto 0.35)
  cut_gap=0.4,      # fessura di separazione coperchio
  hinge_t=1.0,      # spessore cerniera
  slope=0.75,       # pendenza del taglio sui fianchi
)
def fliptop4(W,H,cut_front,collar_top,R,r,tb,ring=None,ring_z=None,p=P):
    pk_h=p['mag_h']+p['mag_fit_h']; pk_d=p['mag_d']+p['mag_fit_d']
    tf=pk_h+p['skin']; tc=pk_h+p['skin']; ts=p['ts']; clr=p['clr']
    D=tf+clr+tc+p['card_space']+tb
    inner=lambda e=0: rbox(ts+e,tf+e,1.2,W-ts-e,D-tb,H-1.2,max(R-ts,0.5),max(r-1.2,0.3))
    shell=rbox(0,0,0,W,D,H,R,r)-inner()
    ang=np.degrees(np.arctan(p['slope'])); g=p['cut_gap']/2
    above=rotx(box(-50,-50,0,250,150,200),ang,0,0).translate([0,0,cut_front+g])
    below=rotx(box(-50,-50,-200,250,150,0),ang,0,0).translate([0,0,cut_front-g])
    lid=shell^above; body=shell^below
    hz=cut_front+p['slope']*D
    # cerniera: parete posteriore continua attraverso il taglio
    hinge=shell^box(-1,D-tb-0.01,hz-3,W+1,D+1,hz+3)
    one=body+lid+hinge
    # assottiglia la cerniera (scanalatura interna) a hinge_t
    one=one-box(ts,D-tb-1,hz-2.0,W-ts,D-p['hinge_t'],hz+2.0)
    # colletto
    hole=box(ts+0.9,tf+clr+tc,0,W-ts-0.9,D+1,H)
    col=((inner()^box(0,0,cut_front-12,W,D,cut_front-1)) + (inner(clr)^box(0,0,cut_front-1.01,W,D,collar_top)))
    col=col-hole
    col=col-M.cylinder(12,10,10,64).rotate([-90,0,0]).translate([W/2,-1,collar_top])
    mz=(cut_front+collar_top)/2+0.3; mx_list=(11,W-11)
    mags=[]
    for mx in mx_list:
        one=one-cyl_y(mx,mz,pk_d,tf-pk_h,tf+0.01)              # sede nel coperchio, aperta verso l'interno
        col=col-cyl_y(mx,mz,pk_d,tf+clr-0.01,tf+clr+pk_h)      # sede nel colletto, aperta verso il coperchio
        mags+=[("lid",cyl_y(mx,mz,p['mag_d'],tf-p['mag_h'],tf)),("body",cyl_y(mx,mz,p['mag_d'],tf+clr,tf+clr+p['mag_h']))]
    one=one+col
    ringm=None
    if ring:
        od,idd,dep=ring
        # incasso a disco pieno: accetta qualsiasi anello con diametro esterno <= od e qualsiasi diametro interno
        one=one-cyl_y(W/2,ring_z,od,D-dep,D+1,128)
        ringm=cyl_y(W/2,ring_z,54.1,D-0.8,D,128)-cyl_y(W/2,ring_z,46,D-2,D+1,128)   # anello tipico (render)
    info=dict(W=W,D=D,H=H,tf=tf,hz=hz,cut_front=cut_front,mz=mz)
    return one,mags,ringm,info
def make(kind):
    if kind=="B":   # verticale + MagSafe
        return fliptop4(63,90,66,74,6,3,tb=2.0,ring=(56.6,0,1.0),ring_z=36)
    else:           # orizzontale, niente MagSafe
        return fliptop4(93,62,40,47,7,3,tb=1.2)
def split_open(one,info,ang):
    """per il render: separa coperchio (sopra al taglio) e lo ruota attorno alla cerniera"""
    D,hz,cf=info['D'],info['hz'],info['cut_front']
    a=np.degrees(np.arctan(P['slope']))
    above=rotx(box(-50,-50,0,250,D-P['hinge_t']-0.3,200),a,0,0).translate([0,0,cf])
    lid=one^above; body=one-above
    return body,rotx(lid,ang,D,hz)
