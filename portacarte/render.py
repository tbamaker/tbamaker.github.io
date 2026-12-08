import numpy as np, trimesh, sys
from PIL import Image, ImageDraw, ImageFont
def look(eye,target,up=(0,0,1)):
    f=np.array(target,float)-eye; f/=np.linalg.norm(f)
    r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f); return r,u,f
def render(meshes,eye,target,size=(900,1100),fov=0.55,ss=2,bg=(245,243,238)):
    Wp,Hp=size[0]*ss,size[1]*ss
    eye=np.array(eye,float); r,u,f=look(eye,target)
    zb=np.full((Hp,Wp),np.inf); col=np.zeros((Hp,Wp,3)); nb=np.zeros((Hp,Wp,3)); idb=np.full((Hp,Wp),-1)
    col[:]=np.array(bg)/255
    L=np.array([-0.4,-0.7,0.8]); L/=np.linalg.norm(L)
    L2=np.array([0.7,0.3,0.3]); L2/=np.linalg.norm(L2)
    sc=min(Wp,Hp)/2/np.tan(fov/2)
    oid=0
    for m in meshes:
        V=m.vertices-eye; cam=np.stack([V@r,V@u,V@f],1)
        px=np.stack([Wp/2+sc*cam[:,0]/cam[:,2], Hp/2-sc*cam[:,1]/cam[:,2]],1)
        fc=np.array(m.visual.face_colors)[:,:3]/255; N=m.face_normals
        for fi,tri in enumerate(m.faces):
            n=N[fi]
            if np.dot(n,m.vertices[tri[0]]-eye)>0: continue
            p=px[tri]; z=cam[tri,2]
            x0,y0=np.floor(p.min(0)).astype(int); x1,y1=np.ceil(p.max(0)).astype(int)
            x0=max(x0,0);y0=max(y0,0);x1=min(x1,Wp-1);y1=min(y1,Hp-1)
            if x1<x0 or y1<y0: continue
            xs,ys=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
            a,b,c=p
            den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
            if abs(den)<1e-9: continue
            w0=((b[1]-c[1])*(xs-c[0])+(c[0]-b[0])*(ys-c[1]))/den
            w1=((c[1]-a[1])*(xs-c[0])+(a[0]-c[0])*(ys-c[1]))/den
            w2=1-w0-w1
            ins=(w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6)
            if not ins.any(): continue
            iz=w0/z[0]+w1/z[1]+w2/z[2]; d=1/iz
            sub=zb[y0:y1+1,x0:x1+1]; upd=ins&(d<sub)
            if not upd.any(): continue
            sub[upd]=d[upd]
            diff=max(np.dot(n,L),0)*0.65+max(np.dot(n,L2),0)*0.2+0.3
            h=(L-f); h/=np.linalg.norm(h); spec=max(np.dot(n,h),0)**30*0.25
            cc=np.clip(fc[fi]*diff+spec,0,1)
            col[y0:y1+1,x0:x1+1][upd]=cc
            nb[y0:y1+1,x0:x1+1][upd]=n
            idb[y0:y1+1,x0:x1+1][upd]=oid
        oid+=1
    # edges from normal/depth/object discontinuities
    e=np.zeros((Hp,Wp),bool)
    for ax in (0,1):
        dn=np.linalg.norm(np.diff(nb,axis=ax),axis=2)>0.3
        zz=np.where(np.isinf(zb),1e6,zb); dz=np.abs(np.diff(zz,axis=ax))>1.5
        di=np.diff(idb,axis=ax)!=0
        ed=dn|dz|di
        if ax==0: e[1:]|=ed; e[:-1]|=ed
        else: e[:,1:]|=ed; e[:,:-1]|=ed
    col[e]=col[e]*0.35
    img=Image.fromarray((col*255).astype(np.uint8)).resize(size,Image.LANCZOS)
    return img
