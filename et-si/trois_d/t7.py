import sys,time,os;import bpy,math;bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import acteur as A,decor;from mathutils import Vector
decor.salon();decor.lumieres();print('decor',time.time()-t0);sc=A.rendu(432,768,20);sc.render.threads_mode='FIXED';sc.render.threads=2
q=A.camera((.27,-2.6,1.4),(.04,0,1.33),70);q.data.dof.use_dof=False;sc.render.filepath=sys.argv[1]+'0.png';bpy.ops.render.render(write_still=True);print('fini',time.time()-t0)
