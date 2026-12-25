"""personnage complet : corps + poils + yeux + dents + vêtements, prêt à jouer"""
import sys,time;sys.path[:0]=['.','../3d']
import bpy,numpy as np,math
from mathutils import Vector
import humain as H,persos,perso3d as P3,pose,habits as B,salon as L
class Acteur:
    def __init__(s,nom,leger=1.,habille=True):
        s.f=getattr(persos,nom);s.p=P3.Perso(nom,s.f,leger);p=s.p;s.P=pose.Pose(p);B.reference(p);s.h=None
        if habille:
            s.h=B.Sweat(p,s.f.get('haut','#e8640e'));s.j=B.Jean(p);B.collision(p);B.masque(p,np.where(s.h.cache|s.j.cache)[0]);s.h.details()
    def cle(s,fr):
        for q in s.p.A.pose.bones:q.rotation_mode='QUATERNION';q.keyframe_insert('rotation_quaternion',frame=fr);q.keyframe_insert('location',frame=fr)
    def joue(s,poses,fin):
        """poses : [(image, fonction de pose)] ; vérifie les articulations à chaque clé"""
        sc=bpy.context.scene;sc.frame_start=1;sc.frame_end=fin
        if s.h:s.h.m.point_cache.frame_end=fin
        s.P.raz();s.cle(1)
        for fr,f in poses:
            f(s.P);b=s.P.controle();assert not b,('articulation hors limites',fr,b);s.cle(fr)
    def image(s,k):
        bpy.context.scene.frame_set(k);s.p.maj()
        if s.h:s.h.maj()
def rendu(w,h,spp,seuil=.05):
    sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles;c.samples=spp;c.use_denoising=True;c.max_bounces=5;c.transmission_bounces=4;c.use_adaptive_sampling=True;c.adaptive_threshold=seuil;sc.render.resolution_x=w;sc.render.resolution_y=h;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.use_persistent_data=False;return sc
def studio(z):
    L.lampe((-1.2,-1.7,z+.8),(0,0,z-.1),.9,.9,56,(1,.94,.86));L.lampe((1.9,-1.3,z+.1),(0,0,z-.1),1.5,1.5,18,(.85,.92,1));L.lampe((.9,1.1,z+.6),(0,0,z-.1),.4,1,38,(1,.88,.72));L.lampe((-1.,1.,z+.4),(0,0,z-.1),.4,1,20,(.8,.9,1))
    wd=bpy.data.worlds.new('w');bpy.context.scene.world=wd;wd.use_nodes=True;bg=[n for n in wd.node_tree.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.42,.46,.52,1);bg.inputs[1].default_value=.45
def camera(loc,ci,fo):
    sc=bpy.context.scene;c=bpy.data.cameras.new('c');q=bpy.data.objects.new('c',c);sc.collection.objects.link(q);q.location=loc;q.rotation_euler=(Vector(ci)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=fo;c.clip_start=.01;sc.camera=q;return q
