# images.py sortie debut fin pas echelle spp | fond
import sys,os,time,json;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np,math;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,decor,jouer as J,humain as H;from mathutils import Vector,Matrix
out=sys.argv[1];deb,fin,pas=map(int,sys.argv[2:5]);ech=float(sys.argv[5]);spp=int(sys.argv[6]);fond=deb<0
sc=A.rendu(int(1080*ech/2)*2,int(1920*ech/2)*2,spp,.03);sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','2'));sc.view_settings.exposure=.3
Z=1.655 if 'Z' not in os.environ else float(os.environ['Z'])
decor.salon();decor.lumieres(Z)
q=A.camera((.07,-2.42,Z-.17),(.022,0,Z-.235),92);d=q.data.dof;d.use_dof=True;d.aperture_fstop=2.2;d.focus_distance=2.33
if fond:sc.render.filepath=out;bpy.ops.render.render(write_still=True);print('fond',time.time()-t0);sys.exit()
# le personnage seul, net ; le décor l'éclaire et se reflète mais n'est pas filmé (il vient du fond fixe)
for o in bpy.data.objects:
    if o.type!='CAMERA':o.visible_camera=False
d.use_dof=False;sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
P=json.load(open('jeu.json'));OS=np.load('os.npy');T=np.load('tissu.npy',mmap_mode='r');a=A.Acteur('MALIK');print('Z yeux',a.p.cg[2])
o=a.h.o;assert np.abs(np.load('tissu0.npy')-a.h.v0).max()<1e-5,'tissu renuméroté'
for n in('os','tissu'):o.modifiers.remove(o.modifiers[n])
decor.reflet(a.p.cg[2],[k for g,k,p,r in a.p.oe])
def etat(i):
    k=P[i]
    for b,M_ in zip(a.p.A.pose.bones,OS[i]):b.matrix_basis=Matrix(M_.tolist())
    for b in a.p.o.data.shape_keys.key_blocks[1:]:b.value=0
    a.p.regard(k['rg'][0]-k['tour']*.6,k['rg'][1]+k['hoche']*.5);m=dict(k['m']);H.mimique(a.p.o,**m);o.data.vertices.foreach_set('co',np.array(T[i]).ravel());o.data.update();a.p.maj();a.h.maj()
from bpy_extras.object_utils import world_to_camera_view as wcv
from PIL import Image;from scipy.ndimage import gaussian_filter
VIS=int(os.environ.get('VIS','40'))
def rend(f):
    """corps, puis visage recalculé plus finement et fondu dans l'image"""
    r=sc.render;W,Hh=r.resolution_x,r.resolution_y;r.use_border=False;sc.cycles.samples=spp;sc.cycles.adaptive_threshold=.05;r.filepath=f+'.tmp.png';bpy.ops.render.render(write_still=True)
    c=wcv(sc,q,a.p._tete()@Vector((0,a.p.cg[1]+.05,a.p.cg[2])));x0,x1=int(c.x*W)-int(.215*W),int(c.x*W)+int(.215*W);y0,y1=int(c.y*Hh)-int(.150*Hh),int(c.y*Hh)+int(.165*Hh)
    r.use_border=True;r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/W,x1/W,y0/Hh,y1/Hh;sc.cycles.samples=VIS;sc.cycles.adaptive_threshold=.012;r.filepath=f+'.vis.png';bpy.ops.render.render(write_still=True);r.use_border=False
    A_=np.asarray(Image.open(f+'.tmp.png')).astype(np.float32);v=np.asarray(Image.open(f+'.vis.png')).astype(np.float32);h,w=v.shape[:2];w0=np.zeros((h,w),np.float32);w0[22:-22,22:-22]=1;w0=gaussian_filter(w0,7)[...,None];t=Hh-y0-h;B=A_.copy();B[t:t+h,x0:x0+w]=v*w0+A_[t:t+h,x0:x0+w]*(1-w0);Image.fromarray(B.round().astype(np.uint8)).save(f+'.fin.png');os.replace(f+'.fin.png',f);os.remove(f+'.tmp.png');os.remove(f+'.vis.png')
os.makedirs(out,exist_ok=True)
for i in range(deb,min(fin,len(P)),pas):
    f=f'{out}/{i:04d}.png'
    if os.path.exists(f):continue
    t=time.time();etat(i);t1=time.time();rend(f);print('IMG',i,round(t1-t,1),round(time.time()-t1,1),flush=True)
