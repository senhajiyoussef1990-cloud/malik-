import sys;sys.path[:0]=['.','../3d'];import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import humain as H,persos
f=persos.MALIK;o,co,_,_=H.creer('x',f['macros'],f['details'],('body',));me=o.data;n=13380
E=np.array([e.vertices for e in me.edges]);h=co[:n,2].max()
m=(co[:n,1]<-.03)&(np.abs(co[:n,0]-.1)<.05)&(co[:n,2]>.68*h)&(co[:n,2]<.76*h);i=np.where(m)[0];c=co[i];A=np.c_[np.ones(len(c)),c[:,0],c[:,2],c[:,0]**2,c[:,2]**2,c[:,0]*c[:,2]];k=np.linalg.lstsq(A,c[:,1],rcond=None)[0];r=c[:,1]-A@k;q=np.argsort(r)[:8];print(h,len(i),[(int(i[a]),c[a].round(4).tolist(),round(r[a]*1000,1)) for a in q])
