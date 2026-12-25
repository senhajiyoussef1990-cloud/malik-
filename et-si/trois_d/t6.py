# visages : plusieurs mimiques, un seul montage
import sys,time,os,json;import bpy,math;bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import acteur as A,humain as H;from mathutils import Vector
a=A.Acteur(os.environ.get('QUI','MALIK'),.8,False);z=a.p.cg[2];A.studio(z);sc=A.rendu(380,440,12);sc.render.threads_mode='FIXED';sc.render.threads=2;A.camera((float(os.environ.get('CX','0')),-1.1,z-.03+float(os.environ.get('CZ','0'))),(0,0,z-.035-float(os.environ.get('BZ','0'))),float(os.environ.get('FO','150')))
for i,m in enumerate(json.loads(sys.argv[2])):
    for k in a.p.o.data.shape_keys.key_blocks[1:]:k.value=0
    g=m.pop('regard',[0,0]);a.p.regard(*g);H.mimique(a.p.o,**m);a.p.maj();sc.render.filepath=f'{sys.argv[1]}{i}.png';bpy.ops.render.render(write_still=True)
print('fini',time.time()-t0)
