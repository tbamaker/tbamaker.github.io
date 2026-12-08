import sys; sys.path.insert(0,'.')
from model4 import *
def tmesh(man):
    me=man.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts))
ORIENTS={"in piedi (Z)":np.eye(3),
         "sul fianco (X in alto)":np.array([[0,0,1],[0,1,0],[-1,0,0]]).T,
         "sdraiato sul retro":np.array([[1,0,0],[0,0,1],[0,-1,0]]).T}
for k in "AB":
    one,mags,ring,info=make(k); t=tmesh(one)
    for name,Rm in ORIENTS.items():
        v=t.vertices@Rm.T; v-=v.min(0); m=trimesh.Trimesh(v,t.faces)
        n=m.face_normals; c=m.triangles_center; a=m.area_faces
        down=n[:,2]<-1e-6; onbed=c[:,2]<0.05
        ang=np.degrees(np.arccos(np.clip(-n[:,2],-1,1)))   # 0 = faccia orizzontale verso il basso
        crit=down&~onbed&(ang<40)    # >50 deg di sbalzo dalla verticale
        hz=down&~onbed&(ang<5)       # ponti / soffitti piani
        ext=v.max(0)
        # massimo ponte: per soffitti piani, estensione minima del loro bbox per isola
        sub=m.submesh([np.where(hz)[0]],append=True) if hz.any() else None
        br=[]
        if sub is not None:
            for s in sub.split(only_watertight=False):
                e=s.bounds[1]-s.bounds[0]; br.append(min(e[0],e[1]))
        print(f"{k} | {name:24s} | ingombro {ext[0]:.1f}x{ext[1]:.1f}x{ext[2]:.1f} | base {(m.area_faces[onbed&down]).sum():6.0f} mm2 | sbalzi critici {a[crit].sum():6.0f} mm2 | soffitti piani {a[hz].sum():6.0f} mm2 | ponte max {max(br) if br else 0:.1f} mm | rapporto H/base_min {ext[2]/min(ext[0],ext[1]):.1f}")
    vol=one.volume(); print(f"{k}: volume {vol/1000:.1f} cm3  massa TPU(1.21 g/cm3) ~{vol/1000*1.21:.0f} g")
