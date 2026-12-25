import sys,time;sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np;bpy.ops.wm.read_factory_settings(use_empty=True)
import humain as H,persos,pose,salon as L;from mathutils import Vector
class X:pass
f=persos.MALIK;p=X();p.o,p.co,_,_=H.creer('x',f['macros'],f['details'],('body',));p.A=H.squelette(p.o,p.co);m=bpy.data.materials.new('a');p.o.data.materials.append(m);p.o.modifiers.new('s','SUBSURF').render_levels=1
P=pose.Pose(p);pose.debout(P);print('repos',P.controle(),{k:round(v) for k,v in P.r.items() if 'L' in k and k[0] in 'cpe'})
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=8;sc.cycles.use_denoising=True;sc.render.resolution_x=360;sc.render.resolution_y=520
L.lampe((-1.5,-2,2.4),(0,0,1.2),1,1,90,(1,1,1));L.lampe((2,-1,1.4),(0,0,1.2),1,1,40,(1,1,1));w=bpy.data.worlds.new('w');sc.world=w;w.color=(.3,.3,.35)
i=0
for nom,F in(('repos',lambda:pose.debout(P)),('pouce',lambda:(pose.debout(P),pose.pouce_leve(P)))):
    F();print(nom,P.controle(),{k:round(v) for k,v in P.r.items() if '.L' in k and k[0] in 'cpe'})
    for loc,ci,fo in((((0,-3.4,1.25),(0,0,1.2),85),((2.6,-1.6,1.3),(0,-.1,1.2),85)) if nom=='repos' else (((0,-3.4,1.25),(0,0,1.2),85),((2.6,-1.6,1.3),(0,-.1,1.2),85),((.25,-1.9,1.2),(.24,-.2,1.13),150),((1.8,-.6,1.2),(.24,-.2,1.13),150))):
        c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);sc.collection.objects.link(q);q.location=loc;q.rotation_euler=(Vector(ci)-q.location).to_track_quat('-Z','Y').to_euler();c.lens=fo;sc.camera=q;sc.render.filepath=f'{sys.argv[1]}{i}.png';bpy.ops.render.render(write_still=True);i+=1
