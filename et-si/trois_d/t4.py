# t4.py sortie pose larg haut spp mimique vues...
import sys,json,time,os;import bpy,math;bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import acteur as A,pose,humain as H
from mathutils import Vector
out,po,w,h,spp,mi=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]),json.loads(sys.argv[6]);a=A.Acteur('MALIK');print('construit',round(time.time()-t0,1),flush=True)
def f(P):
    pose.debout(P)
    if po=='pouce':pose.pouce_leve(P)
a.joue([(18,f)],26);print(a.P.controle())
for k in range(1,26):bpy.context.scene.frame_set(k)
g=mi.pop('regard',[0,0]);a.p.regard(*g);H.mimique(a.p.o,**mi);a.image(26);print('simulé',round(time.time()-t0,1),flush=True)
z=a.p.cg[2]
if os.environ.get('SALON'):
    import decor;decor.salon();decor.lumieres(z)
else:A.studio(z)
sc=A.rendu(w,h,spp);sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','4'))
for i,v in enumerate(sys.argv[7:]):
    az,dh,d,fo,cx,cy,cz=map(float,v.split(','));ci=Vector((cx,cy,z+cz));az=math.radians(az);cq=A.camera(ci+Vector((d*math.sin(az),-d*math.cos(az),dh)),ci,fo);dd=cq.data.dof;dd.use_dof=bool(os.environ.get('SALON'));dd.aperture_fstop=2.2;dd.focus_distance=d-.09;sc.render.filepath=f'{out}{i}.png';bpy.ops.render.render(write_still=True);print(i,round(time.time()-t0,1),flush=True)
