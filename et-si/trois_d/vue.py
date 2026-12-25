# vue.py perso sortie largeur hauteur spp "mimique json" vues...  (vue = az,haut,dist,focale,cible_dz[,cx])
import sys,json,math,time;sys.path[:0]=['.','../3d']
import bpy,numpy as np
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time()
import warnings;warnings.filterwarnings('ignore')
import persos,perso3d as P3,humain as H,salon as L
p=P3.Perso('x',getattr(persos,sys.argv[1]));out,w,h,spp=sys.argv[2],*map(int,sys.argv[3:6]);sc=bpy.context.scene;z=p.cg[2]
L.lampe((-1.1,-1.5,z+.75),(0,0,z),.8,.8,40,(1,.94,.86));L.lampe((1.7,-1.1,z+.1),(0,0,z),1.5,1.5,13,(.85,.92,1));L.lampe((.9,1.1,z+.6),(0,0,z),.4,1,42,(1,.88,.72));L.lampe((-1.,1.,z+.4),(0,0,z),.4,1,22,(.8,.9,1))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;bg=[n for n in wd.node_tree.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.42,.46,.52,1);bg.inputs[1].default_value=.45
sc.render.engine='CYCLES';c_=sc.cycles;c_.samples=spp;c_.use_denoising=True;c_.max_bounces=5;c_.transmission_bounces=4;c_.use_adaptive_sampling=True;c_.adaptive_threshold=.05;sc.render.resolution_x=w;sc.render.resolution_y=h;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.use_persistent_data=True;sc.render.threads_mode='FIXED';sc.render.threads=int(__import__('os').environ.get('TH','4'))
mi=json.loads(sys.argv[6]);g=mi.pop('regard',[0,0]);p.regard(*g);H.mimique(p.o,**mi);p.maj();print('construit',round(time.time()-t0,1),flush=True)
for i,a in enumerate(sys.argv[7:]):
    v=list(map(float,a.split(',')));c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);sc.collection.objects.link(q);ci=Vector((v[5] if len(v)>5 else 0,p.cg[1]+.03,z+v[4]));az=math.radians(v[0]);q.location=ci+Vector((v[2]*math.sin(az),-v[2]*math.cos(az),v[1]));q.rotation_euler=(ci-q.location).to_track_quat('-Z','Y').to_euler();c.lens=v[3];c.clip_start=.01;sc.camera=q;sc.render.filepath=f'{out}{i}.png';bpy.ops.render.render(write_still=True)
print('fini',round(time.time()-t0,1))
