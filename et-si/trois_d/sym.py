import sys;sys.path[:0]=['.','../3d'];import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import humain as H,persos;from scipy.spatial import cKDTree
f=persos.MALIK;o,co,_,asy=H.creer('x',f['macros'],f['details'],('body',));c=co[:13380];d,j=cKDTree(c).query(c*[-1,1,1]);print('écart de symétrie max (mm)',(d.max()*1000).round(4))
t=c[c[:,2]>c[:,2].max()-.24];h=c[:,2].max();A=H.squelette(o,co);b={q.name:np.array(q.head_local) for q in A.data.bones};L=lambda a,b_:np.linalg.norm(b[a]-b[b_])
print('taille',round(h,3));[print(n,round(L(p+'.L',q+'.L'),4),round(L(p+'.R',q+'.R'),4)) for n,p,q in(('bras','upperarm01','lowerarm01'),('avant-bras','lowerarm01','wrist'),('main','wrist','finger3-1'),('cuisse','upperleg01','lowerleg01'),('tibia','lowerleg01','foot'))]
for k in o.data.shape_keys.key_blocks:
    if not k.name.endswith(('Left','Right')):
        v=np.zeros(len(co)*3,np.float32);k.data.foreach_get('co',v);v=v.reshape(-1,3)[:13380];print(k.name,'asymétrie mm',(cKDTree(v).query(v*[-1,1,1])[0].max()*1000).round(3))
print('envergure bras/taille',round((2*(L('upperarm01.L','lowerarm01.L')+L('lowerarm01.L','wrist.L'))+2*.19+2*abs(b['upperarm01.L'][0]))/h,2))
