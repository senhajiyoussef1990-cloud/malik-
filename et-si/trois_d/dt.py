import sys,time;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,json,numpy as np,math;bpy.ops.wm.read_factory_settings(use_empty=True)
import jouer as J,acteur as A,pose
V=sys.argv[1];P=json.load(open('jeu.json'));a=A.Acteur('MALIK',.1);sc=bpy.context.scene;sc.frame_end=40;a.h.m.point_cache.frame_end=40;o=a.h.o
if V=='A':a.joue([(18,lambda P_:pose.debout(P_))],40)
else:
    a.P.raz();a.cle(1);J.poser(a.P,P[0]);a.cle(27)
if V in 'C':
    for q in bpy.data.objects:
        if q.type!='ARMATURE':q.hide_viewport=q not in(a.p.o,o)
post=[m for m in o.modifiers if m.name not in('os','tissu')]
if V!='A':
    for m in post:m.show_viewport=False
E=np.array([e.vertices for e in o.data.edges]);l0=np.linalg.norm(a.h.v0[E[:,0]]-a.h.v0[E[:,1]],axis=1)
for m in post:m.show_viewport=False
for k in range(1,31):
    sc.frame_set(k)
    if k in(1,2,3,5,8,12,18,24,30):
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;c=np.zeros(len(e.vertices)*3,np.float32);e.vertices.foreach_get('co',c);c=c.reshape(-1,3);l=np.linalg.norm(c[E[:,0]]-c[E[:,1]],axis=1)/l0;print(V,k,np.percentile(l,[1,50,99]).round(2),l.max().round(2),'z',c[:,2].min().round(2),c[:,2].max().round(2),'poignet',np.round(a.p.A.pose.bones['wrist.L'].head[:],2),round(time.time()-t0),flush=True)
