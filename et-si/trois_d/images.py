# images.py sortie debut fin pas echelle spp | fond
import sys,os,time,json;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np,math;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,decor,jouer as J,humain as H;from mathutils import Vector,Matrix
out=sys.argv[1];deb,fin,pas=map(int,sys.argv[2:5]);ech=float(sys.argv[5]);spp=int(sys.argv[6]);fond=deb<0
sc=A.rendu(int(1080*ech/2)*2,int(1920*ech/2)*2,spp,.04);sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','2'));sc.view_settings.exposure=.3
Z=1.655 if 'Z' not in os.environ else float(os.environ['Z'])
decor.salon();decor.lumieres(Z)
q=A.camera((.10,-2.42,Z-.20),(.035,0,Z-.265),84);d=q.data.dof;d.use_dof=True;d.aperture_fstop=1.6;d.focus_distance=2.33
if fond:sc.render.filepath=out;bpy.ops.render.render(write_still=True);print('fond',time.time()-t0);sys.exit()
P=json.load(open('jeu.json'));OS=np.load('os.npy');T=np.load('tissu.npy',mmap_mode='r');a=A.Acteur('MALIK');print('Z yeux',a.p.cg[2])
o=a.h.o;assert np.abs(np.load('tissu0.npy')-a.h.v0).max()<1e-5,'tissu renuméroté'
for n in('os','tissu'):o.modifiers.remove(o.modifiers[n])
def etat(i):
    k=P[i]
    for b,M_ in zip(a.p.A.pose.bones,OS[i]):b.matrix_basis=Matrix(M_.tolist())
    for b in a.p.o.data.shape_keys.key_blocks[1:]:b.value=0
    a.p.regard(k['rg'][0]-k['tour']*.6,k['rg'][1]+k['hoche']*.5);m=dict(k['m']);H.mimique(a.p.o,**m);o.data.vertices.foreach_set('co',np.array(T[i]).ravel());o.data.update();a.p.maj();a.h.maj()
os.makedirs(out,exist_ok=True)
for i in range(deb,min(fin,len(P)),pas):
    f=f'{out}/{i:04d}.png'
    if os.path.exists(f):continue
    t=time.time();etat(i);t1=time.time();sc.render.filepath=f+'.tmp.png';bpy.ops.render.render(write_still=True);os.replace(f+'.tmp.png',f);print('IMG',i,round(t1-t,1),round(time.time()-t1,1),flush=True)
