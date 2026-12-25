"""plan.py quoi sortie [w spp] : un décor ou un objet de l'épisode"""
import sys,time,os,json;t0=time.time();sys.path[:0]=['.','../3d'];import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np,math;bpy.ops.wm.read_factory_settings(use_empty=True)
import acteur as A,decor,decors2 as D2,objets;from mathutils import Vector,Euler
quoi,out=sys.argv[1:3];w=int(sys.argv[3]) if len(sys.argv)>3 else 1080;spp=int(sys.argv[4]) if len(sys.argv)>4 else 40;sc=A.rendu(w,w*16//9,spp,.04);sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','4'));sc.view_settings.exposure=.3;Z=1.674
def dof(q,f,n):d=q.data.dof;d.use_dof=True;d.aperture_fstop=n;d.focus_distance=f
def quad(r):
    from bpy_extras.object_utils import world_to_camera_view as W;bpy.context.view_layer.update();return [[round(v[0]*1080,2),round((1-v[1])*1920,2)] for v in(W(sc,sc.camera,Vector(c)) for c in objets.coins(r))]
if quoi=='cuisine':D2.cuisine();q=A.camera((.07,-2.42,Z-.17),(.022,0,Z-.235),92);dof(q,2.33,2.6)
if quoi=='mairie':D2.mairie();sc.view_settings.exposure=-.1;q=A.camera((-2.6,-19.5,1.7),(0.25,0,5.55),34)
if quoi=='radio':
    decor.salon();decor.lumieres(1.1);tb=decor.bois('tablep','#a4703f','#74492a',(.05,1,1),26,.34);decor.pave((0,.05,.735),(1.5,.8,.04),tb,.008,4);D2.radio((-.085,.05,.755));r=objets.telephone(force=1.1);r.location=(.128,.005,.755+.0705);r.rotation_euler=Euler((math.radians(90-17),0,math.radians(-7)));ce=D2.M.simple('support','#e8dfcf',.35)
    decor.pave((.128,.045,.80),(.05,.012,.10),ce,.004,3,(math.radians(-17),0,math.radians(-7)));decor.pave((.128,.02,.759),(.075,.075,.008),ce,.003,3,(0,0,math.radians(-7)));A.L.lampe((-.7,-.9,1.7),(0,0,.85),.7,.7,16,(1,.93,.84));A.L.lampe((.9,-.6,1.2),(0,0,.85),.7,.7,5,(.9,.95,1));q=A.camera((.0,-1.30,1.02),(-.018,.02,.872),54);dof(q,1.31,2.8);json.dump(quad(r),open(out[:-4]+'.json','w'))
if quoi in('carte','tel'):
    A.studio(0);sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
    if quoi=='carte':r=D2.carte();r.rotation_euler=Euler((math.radians(90),math.radians(5),math.radians(14)));q=A.camera((0,-.46,.015),(0,0,0),82)
    else:r=objets.telephone(force=1.);r.rotation_euler=Euler((math.radians(86),0,math.radians(11)));q=A.camera((0,-.70,0),(0,0,0),82);json.dump(quad(r),open(out[:-4]+'.json','w'))
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.visible_camera=False
sc.render.filepath=os.path.abspath(out);bpy.ops.render.render(write_still=True);print('fini',quoi,round(time.time()-t0,1))
