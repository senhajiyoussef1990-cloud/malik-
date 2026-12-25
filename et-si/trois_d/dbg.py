import sys;sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import humain as H,persos,perso3d as P3
V,T,F,G=H.lire_obj()
for n,w in persos.MALIK['details'].items():
    i,d=H.lire_cible(f"{H.MP}/targets/{n.replace('*','l')}.target.gz");print(n,len(i),np.abs(d).max(0)*w)
p=P3.Perso('x',persos.MALIK,.1)
k=p.o.data.shape_keys.key_blocks;print([(q.name,q.value) for q in k if q.value!=0][:60])
v=np.zeros(len(p.co)*3,np.float32);p.o.data.vertices.foreach_get('co',v);print('ecart base',np.abs(v.reshape(-1,3)-p.co).max());k[0].data.foreach_get('co',v);print(np.abs(v.reshape(-1,3)-p.co).max())
