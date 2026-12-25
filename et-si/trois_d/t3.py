import sys,time;sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np,math;bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time()
import humain as H,persos,pose,habits as B,noeuds as M,salon as L;from mathutils import Vector
class X:pass
f=persos.MALIK;p=X();p.o,p.co,_,_=H.creer('x',f['macros'],f['details'],('body',));p.A=H.squelette(p.o,p.co);p.o.data.materials.append(M.simple('p','#b07b55'));p.o.modifiers.new('s','SUBSURF').render_levels=1;p.h={b.name:np.array(b.head_local) for b in p.A.data.bones}
P=pose.Pose(p);B.reference(p);sw=B.Sweat(p,'#e8640e');je=B.Jean(p);B.collision(p);B.masque(p,np.where(sw.cache|je.cache)[0]);sw.details();print('coupé',len(sw.o.data.vertices),round(time.time()-t0,1),flush=True)
sc=bpy.context.scene;sc.frame_start=1;N=int(sys.argv[2]);sc.frame_end=N;sw.m.point_cache.frame_end=N
T=22
def cle(fr):
    for q in p.A.pose.bones:q.rotation_mode='QUATERNION';q.keyframe_insert('rotation_quaternion',frame=fr);q.keyframe_insert('location',frame=fr)
P.raz();cle(1);pose.debout(P);
if len(sys.argv)>3:pose.pouce_leve(P)
cle(T)
for k in range(1,N+1):
    sc.frame_set(k)
    if k%10==0:print(k,round(time.time()-t0,1),flush=True)
sw.maj();print('simulé',round(time.time()-t0,1),flush=True)
sc.render.engine='CYCLES';sc.cycles.samples=14;sc.cycles.use_denoising=True;sc.render.resolution_x=460;sc.render.resolution_y=620;sc.view_settings.view_transform='AgX'
L.lampe((-1.5,-2,2.2),(0,0,1.2),1,1,75,(1,.95,.9));L.lampe((2,-1,1.4),(0,0,1.2),1,1,18,(.9,.95,1));L.lampe((1,1.2,2.1),(0,0,1.3),.5,1,50,(1,.9,.8));w=bpy.data.worlds.new('w');sc.world=w;w.color=(.12,.12,.14)
for i,(loc,ci,fo) in enumerate((((0,-3.,1.2),(0,0,1.2),120),((2.1,-1.9,1.3),(.05,0,1.17),105),((-.9,2.6,1.3),(0,0,1.2),120))):
    c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);sc.collection.objects.link(q);q.location=loc;q.rotation_euler=(Vector(ci)-q.location).to_track_quat('-Z','Y').to_euler();c.lens=fo;sc.camera=q;sc.render.filepath=f'{sys.argv[1]}{i}.png';bpy.ops.render.render(write_still=True)
print('fini',round(time.time()-t0,1))
