import sys,time,os;import bpy,math;bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import acteur as A,pose,persos;from mathutils import Vector
persos.MALIK['cheveux']['n']=3000
a=A.Acteur('MALIK',1.,False);pose.debout(a.P)
if sys.argv[2]=='pouce':pose.pouce_leve(a.P)
a.p.maj();w=a.p.A.pose.bones['finger3-1.L'].head;A.studio(w.z+.1);sc=A.rendu(420,480,14);sc.render.threads_mode='FIXED';sc.render.threads=2
for i,v in enumerate(sys.argv[3:]):
    az,dh,fo=map(float,v.split(','));az=math.radians(az);A.camera(w+Vector((.8*math.sin(az),-.8*math.cos(az),dh)),w+Vector((0,0,-.02 if sys.argv[2]!='pouce' else .02)),fo);sc.render.filepath=f'{sys.argv[1]}{i}.png';bpy.ops.render.render(write_still=True)
print('fini',time.time()-t0)
