import numpy as np, manifold3d as m3d, trimesh
from model import box, tm, rotx, CARDC
from model2 import rbox, cards2
M=m3d.Manifold
STEEL=(185,188,195,255); MAG=(120,122,130,255)
def cyl_y(x,z,d,y0,y1,seg=48): return M.cylinder(y1-y0,d/2,d/2,seg).rotate([-90,0,0]).translate([x,y0,z])
def fliptop3(W,D,H,cut_front,slope,collar_top,R,r,
             ts=1.2,tf=1.6,tb=2.0,tc_side=0.9,tc_front=1.6,clr=0.3,
             mag_d=6.2,mag_h=1.05,mag_x=12,ring=(54,46,0.8),ring_z=None):
    inner=lambda e=0: rbox(ts+e,tf+e,1.2,W-ts-e,D-tb,H-1.2,max(R-ts,0.5),max(r-1.2,0.3))
    shell=rbox(0,0,0,W,D,H,R,r)-inner()
    ang=np.degrees(np.arctan(slope))
    above=rotx(box(-50,-50,0,250,150,200),ang,0,0).translate([0,0,cut_front+0.2])
    below=rotx(box(-50,-50,-200,250,150,0),ang,0,0).translate([0,0,cut_front-0.2])
    lid=shell^above; body=shell^below
    # collar: fused below cut, clearance 'clr' to lid walls above cut
    hole=box(ts+tc_side,tf+tc_front,0,W-ts-tc_side,D+1,H)
    col=((inner()^box(0,0,cut_front-12,W,D,cut_front-1)) + (inner(clr)^box(0,0,cut_front-1.01,W,D,collar_top)))-hole
    col=col-M.cylinder(12,10,10,64).rotate([-90,0,0]).translate([W/2,-1,collar_top])
    mz=(cut_front+collar_top)/2+0.5
    mags=[]
    for mx in (mag_x,W-mag_x):
        lid=lid-cyl_y(mx,mz,mag_d,tf-mag_h,tf+0.01)                      # pocket open toward inside of lid
        col=col-cyl_y(mx,mz,mag_d,tf+clr-0.01,tf+clr+mag_h)              # pocket open toward lid
        mags+=[cyl_y(mx,mz,6,tf-1.0,tf),cyl_y(mx,mz,6,tf+clr,tf+clr+1.0)]
    body=body+col
    ringm=None
    if ring:
        od,idd,dep=ring; rz=ring_z
        groove=cyl_y(W/2,rz,od+0.3,D-dep,D+1,96)-cyl_y(W/2,rz,idd-0.3,D-dep-1,D+2,96)
        body=body-groove
        ringm=cyl_y(W/2,rz,od,D-dep,D,96)-cyl_y(W/2,rz,idd,D-dep-1,D+1,96)
    hz=cut_front+slope*D
    return body,lid,hz,mags,ringm
def build(kind,open_=False,show_mag=True):
    if kind=="B":
        W,D,H=62,12,90; body,lid,hz,mags,ring=fliptop3(W,D,H,66,0.75,74,6,3,ring=(54,46,0.8),ring_z=36)
        c1,c2=(40,170,165,255),(30,150,145,255); land=False
    else:
        W,D,H=93,12,62; body,lid,hz,mags,ring=fliptop3(W,D,H,40,0.75,47,7,3,ring=None)
        c1,c2=(235,120,50,255),(215,100,35,255); land=True
    lidm=[mags[0],mags[2]]; bodym=[mags[1],mags[3]]
    if open_:
        lid=rotx(lid,-118,D,hz); lidm=[rotx(m,-118,D,hz) for m in lidm]
    p=[tm(body,c1),tm(lid,c2)]
    if show_mag: p+=[tm(m,MAG) for m in lidm+bodym]
    if ring: p.append(tm(ring,STEEL))
    if open_: p+=cards2(land,(W-(85.6 if land else 54))/2,1.6+1.6+0.6,1.5)
    return p,(W,D,H),body,lid
