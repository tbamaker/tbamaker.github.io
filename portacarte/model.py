import numpy as np, manifold3d as m3d, trimesh
M=m3d.Manifold
def box(x0,y0,z0,x1,y1,z1): return M.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def tm(man,color):
    me=man.to_mesh(); t=trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
    t.visual.face_colors=color; return t
def rotx(man,ang,cy,cz):
    return man.translate([0,-cy,-cz]).rotate([ang,0,0]).translate([0,cy,cz])
CARDC=[(220,60,60,255),(40,90,200,255),(240,180,30,255),(30,150,90,255),(120,60,170,255),(200,200,205,255)]
def cards(x0,y0,z0,dz=0):
    out=[]
    for i in range(6):
        y=y0+i*0.95
        out.append(tm(box(x0,y,z0+(i%3)*dz,x0+54,y+0.76,z0+85.6+(i%3)*dz),CARDC[i]))
    return out
# ---------- Design B: flip-top (cigarette pack) ----------
def designB(open_=False):
    W,D,H,t=60,10,89,1.2
    shell=box(0,0,0,W,D,H)-box(t,t,t,W-t,D-t,H-t)
    # cut plane z = 66 + 0.9*y (sloped sides), half-spaces via big rotated boxes
    ang=np.degrees(np.arctan(0.9))
    big=box(-50,-50,0,150,150,200)
    above=rotx(big.translate([0,0,0]),ang,0,0).translate([0,0,66.2])
    below=rotx(box(-50,-50,-200,150,150,0),ang,0,0).translate([0,0,65.8])
    lid=shell^above; body=shell^below
    # collar U (front+sides), fused to body inner walls, thumb notch on front
    col=box(t,t,52,W-t,D-t+0.0,74)-box(t+0.9,t+0.9,51,W-t-0.9,D+1,75)
    col=col-M.cylinder(5,9,9,64).rotate([-90,0,0]).translate([W/2,-1,74])
    body=body+col
    TPU=(40,170,165,255)
    parts=[tm(body,TPU)]
    hz=66+0.9*D
    if open_:
        lid=rotx(lid,-120,D,hz)
    parts.append(tm(lid,(30,150,145,255)))
    cs=cards(3,t+0.9+0.3,t,dz=1.5 if open_ else 0)
    if open_: parts+=cs
    return parts
# ---------- Design A: pressure cap ----------
def designA(open_=False):
    W,D=59,10.5; zs=62; zn=80; H=89
    body=box(0,0,0,W,D,zs)+box(1,1,zs-1,W-1,D-1,zn)
    body=body-box(2,2,1.5,W-2,D-2,zn+1)
    # detent ridge on neck
    body=body+(box(0.75,0.75,70,W-0.75,D-0.75,71.2)-box(1.5,1.5,69,W-1.5,D-1.5,73))
    cap=box(0,0,zs+0.3,W,D,H)-box(1,1,zs,W-1,D-1,H-1.2)
    lift=0
    if open_:
        lift=34
        cap=cap.translate([0,0,lift])
    TPU=(235,120,50,255)
    parts=[tm(body,TPU),tm(cap,(215,100,35,255))]
    # tether on back
    if open_:
        parts.append(tm(box(W/2-4,D,30,W/2+4,D+0.8,zs+lift+10),(200,90,30,255)))
        parts+=cards(2.5,2.3,1.5,dz=1.5)
    return parts
