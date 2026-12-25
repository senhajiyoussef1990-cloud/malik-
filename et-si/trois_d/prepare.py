import sys,time;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,json,numpy as np,math;bpy.ops.wm.read_factory_settings(use_empty=True)
import jouer as J,acteur as A,poils,habits
ep='../n/EP065/';n,K,E,caps=J.bouche(ep,'s10.wav',-4,53.75,59.3);P=J.partition(n,K,E);print(n,[' '.join(k['w'] for k in c['toks']) for c in caps])
a=A.Acteur('MALIK',.15);A_=a.p.A;N=J.N0+n;sc=bpy.context.scene;sc.frame_end=N;a.h.m.point_cache.frame_end=N
an=[];H=[];OS=[]
cach=[q for q in bpy.data.objects if q.type!='ARMATURE']
for q in cach:q.hide_viewport=True
print('construit',round(time.time()-t0,1),flush=True)
a.P.raz();a.cle(1)
for i in range(n):
    J.poser(a.P,P[i]);b=a.P.controle();assert not b,(i,b);an.append(dict(a.P.r));OS.append([np.array(q.matrix_basis) for q in A_.pose.bones]);H.append([list(A_.pose.bones[q].head) for q in('wrist.L','wrist.R','lowerarm01.L','head','finger1-3.L')])
    if i==0:a.cle(J.N0-3);a.cle(J.N0)
    a.cle(J.N0+1+i)
print('poses',round(time.time()-t0,1),flush=True)
# contrôle des vitesses : pas d'à-coup
for k in an[0]:
    v=np.array([q[k] for q in an]);d=np.abs(np.diff(v)).max()*J.F;lim=700 if k[:3] in('mcp','ipp','ipd') else 420
    if d>lim:print('VITESSE',k,round(d))
H=np.array(H);v=np.linalg.norm(np.diff(H,axis=0),axis=2)*J.F;ac=np.linalg.norm(np.diff(H,2,axis=0),axis=2)*J.F**2;print('vitesse max m/s',v.max(0).round(2),'accél max',ac.max(0).round(1))
print('sauts par image',(np.linalg.norm(np.diff(H,3,axis=0),axis=2).max(1)*1000).round(1).tolist()[28:66])
L={k:(round(min(q[k] for q in an)),round(max(q[k] for q in an))) for k in an[0] if k[0] in 'cpe'};print(L)
if len(sys.argv)>1:sys.exit()
sc.frame_set(2);sc.frame_set(1);bpy.context.view_layer.update()
for q in cach:q.hide_viewport=q not in(a.p.o,a.h.o)
o=a.h.o;post=[m for m in o.modifiers if m.name not in('os','tissu')]
for m in post:m.show_viewport=False
T=[];SK=[];mt=o.modifiers['tissu']
for k in range(1,N+1):
    sc.frame_set(k)
    if k%40==0:print(k,round(time.time()-t0,1),flush=True)
    if k>J.N0:
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;c=np.zeros(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',c);T.append(c.reshape(-1,3))

T=np.array(T);w=np.linalg.norm(np.diff(T,2,axis=0),axis=2);print('tissu : secousse max mm',round(w.max()*1000,2),'moy',round(w.mean()*1000,3))

from scipy.ndimage import gaussian_filter1d
E_=np.array([e.vertices for e in o.data.edges]);l0=np.linalg.norm(a.h.v0[E_[:,0]]-a.h.v0[E_[:,1]],axis=1);l=np.linalg.norm(T[:,E_[:,0]]-T[:,E_[:,1]],axis=2)/l0;print('étirement tissu 1%-99%',np.percentile(l,[1,50,99]).round(2),'max',l.max().round(2))
mt.show_viewport=False
for k in range(J.N0+1,N+1):
    sc.frame_set(k);e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;c=np.zeros(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',c);SK.append(c.reshape(-1,3))
SK=np.array(SK);D=T-SK;n_=np.linalg.norm(D,axis=2);print('écart au vêtement de base mm : 50/99/max',(np.percentile(n_,[50,99,100])*1000).round(1),'images au-dessus de 30 mm',int((n_.max(1)>.03).sum()))
D*=(np.tanh(n_/.03)*.03/(n_+1e-9))[...,None];D=gaussian_filter1d(D,1.6,axis=0,mode='nearest')
# un sommet isolé ne peut pas partir seul : lissage léger entre voisins
cn=np.bincount(E_.ravel(),minlength=D.shape[1])[:,None]+1e-9
for i in range(len(D)):
    q=D[i];m=np.zeros_like(q);np.add.at(m,E_[:,0],q[E_[:,1]]);np.add.at(m,E_[:,1],q[E_[:,0]]);D[i]=.6*q+.4*m/cn
T=(SK+D).astype(np.float32);w=np.linalg.norm(np.diff(T,2,axis=0),axis=2);print('après lissage max mm',round(w.max()*1000,2),'moy',round(w.mean()*1000,3));np.save('tissu.npy',T);np.save('os.npy',np.array(OS,np.float32));np.save('tissu0.npy',a.h.v0);json.dump(P,open('jeu.json','w'));print('fini',round(time.time()-t0,1))
