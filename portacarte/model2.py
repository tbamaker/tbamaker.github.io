import numpy as np, manifold3d as m3d, trimesh
from model import box, tm, rotx, CARDC
M=m3d.Manifold
def rbox(x0,y0,z0,x1,y1,z1,R,r,seg=16):
    # box with front-view (xz) corner radius R and all-edge radius r
    r=min(r,(y1-y0)/2-1e-3); R=max(R,r)
    sph=M.sphere(r,12)
    pts=[]
    for cx,cz,a0 in [(x0+R,z0+R,180),(x1-R,z0+R,270),(x1-R,z1-R,0),(x0+R,z1-R,90)]:
        for a in np.radians(np.linspace(a0,a0+90,seg//4+1)):
            for y in (y0+r,y1-r):
                pts.append(sph.translate([cx+(R-r)*np.cos(a),y,cz+(R-r)*np.sin(a)]))
    return M.batch_hull(pts)
def fliptop(W,D,H,t,cut_front,slope,collar_top,R,r,card_landscape,lid_ang=-120):
    shell=rbox(0,0,0,W,D,H,R,r)-rbox(t,t,t,W-t,D-t,H-t,max(R-t,0.5),max(r-t,0.3))
    ang=np.degrees(np.arctan(slope))
    above=rotx(box(-50,-50,0,250,150,200),ang,0,0).translate([0,0,cut_front+0.2])
    below=rotx(box(-50,-50,-200,250,150,0),ang,0,0).translate([0,0,cut_front-0.2])
    lid=shell^above; body=shell^below
    inner=rbox(t,t,t,W-t,D-t,H-t,max(R-t,0.5),max(r-t,0.3))
    col=(inner^box(0,0,cut_front-12,W,D,collar_top))-box(t+0.9,t+0.9,0,W-t-0.9,D+1,H)
    col=col-M.cylinder(5,10,10,64).rotate([-90,0,0]).translate([W/2,-1,collar_top])
    body=body+col
    hz=cut_front+slope*D
    return body,lid,hz
def cards2(landscape,x0,y0,z0,fan=1.5):
    out=[]; w,h=(85.6,54) if landscape else (54,85.6)
    for i in range(6):
        y=y0+i*0.95; dz=(i%3)*fan
        out.append(tm(box(x0,y,z0+dz,x0+w,y+0.76,z0+h+dz),CARDC[i]))
    return out
def designA2(open_=False):
    W,D,H,t=93,10,62,1.2
    body,lid,hz=fliptop(W,D,H,t,cut_front=40,slope=0.9,collar_top=47,R=7,r=3,card_landscape=True)
    if open_: lid=rotx(lid,-115,D,hz)
    p=[tm(body,(235,120,50,255)),tm(lid,(215,100,35,255))]
    if open_: p+=cards2(True,(W-85.6)/2,t+1.2,t+0.3)
    return p
def designB2(open_=False):
    W,D,H,t=60,10,90,1.2
    body,lid,hz=fliptop(W,D,H,t,cut_front=66,slope=0.9,collar_top=74,R=6,r=3,card_landscape=False)
    if open_: lid=rotx(lid,-120,D,hz)
    p=[tm(body,(40,170,165,255)),tm(lid,(30,150,145,255))]
    if open_: p+=cards2(False,(W-54)/2,t+1.2,t+0.3)
    return p
