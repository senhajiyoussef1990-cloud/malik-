import bpy,math,numpy as np
from perso import mat,tissu,srgb
def bloc(c,t,m,bev=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.scale=t;bpy.ops.object.transform_apply(location=False,rotation=False);b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=5;o.data.shade_smooth();o.data.materials.append(m);return o
def lampe(loc,vis,w,h,p,col):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=p;l.color=col;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc
    from mathutils import Vector;o.rotation_euler=(Vector(vis)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def salon():
    Y=2.3;mur=mat('mur','#f3b48c',.9)[0];bl=mat('blanc','#f6f1ea',.5)[0];sol,b,nt=mat('sol','#9a5f3c',.35)
    bloc((0,1,-.05),(7,7,.1),sol,.001)
    for i in range(24):bloc((-2.9+i*.25,1,.002),(.004,7,.004),mat('j','#5e361f',.8)[0],.0005)
    # mur percé
    for c,t in(((-2.02,Y,1.5),(2.7,.1,3)),((2.02,Y,1.5),(2.7,.1,3)),((0,Y,.5),(1.35,.1,1)),((0,Y,2.75),(1.35,.1,.5))):bloc(c,t,mur,.001)
    for c,t in(((-.66,Y-.03,1.75),(.07,.12,1.56)),((.66,Y-.03,1.75),(.07,.12,1.56)),((0,Y-.03,1.0),(1.4,.16,.07)),((0,Y-.03,2.5),(1.4,.12,.07)),((0,Y,1.75),(.05,.06,1.5)),((0,Y,2.05),(1.3,.05,.04))):bloc(c,t,bl,.008)
    bloc((0,Y-.06,.06),(7,.04,.12),bl,.008)
    # dehors
    ciel=bpy.data.materials.new('ciel');ciel.use_nodes=True;n=ciel.node_tree;n.nodes.clear();ou=n.nodes.new('ShaderNodeOutputMaterial');em=n.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*srgb('#8cc8f2'),1);em.inputs[1].default_value=1.7;n.links.new(em.outputs[0],ou.inputs[0]);bloc((0,9,3),(16,.1,10),ciel,.001)
    ve=mat('feuil','#5fae4a',.8)[0]
    for i in range(16):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=.55+.2*math.sin(i*5),location=(-4+i*.55,7+.4*math.sin(i*3),.75+.2*math.sin(i*2.1)));bpy.context.object.data.shade_smooth();bpy.context.object.data.materials.append(ve)
    # rideaux
    ri=tissu('rideau','#ee7a45')
    for c in(-1,1):
        vs=[];N=90
        for z in(.35,2.68):
            for i in range(N):x=c*(.62+.42*i/N);vs.append((x,Y-.16+.032*math.sin(i*.75),z))
        me=bpy.data.meshes.new('r');me.from_pydata(vs,[],[(i,i+1,N+i+1,N+i) for i in range(N-1)]);me.shade_smooth();me.materials.append(ri);bpy.context.collection.objects.link(bpy.data.objects.new('r',me))
    # canapé
    ca=tissu('canape','#1f9a8c');y=1.75
    bloc((0,y,.28),(1.9,.8,.3),ca,.06);bloc((0,y+.33,.62),(1.9,.24,.62),ca,.1)
    for c in(-1,1):bloc((c*1.0,y,.42),(.24,.84,.5),ca,.1);bloc((c*.44,y-.05,.48),(.86,.7,.18),ca,.07)
    bloc((-.58,y+.05,.74),(.36,.14,.36),tissu('c1','#f2bb3c'),.06,(-.25,.2,0));bloc((.6,y+.05,.74),(.36,.14,.36),tissu('c2','#ef6a5c'),.06,(-.25,-.25,0))
    # plante
    po=mat('pot','#d9744a',.7)[0];bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=.13,radius2=.18,depth=.34,location=(.98,1.0,.5));bpy.context.object.data.shade_smooth();bpy.context.object.data.materials.append(po);bloc((.98,1.0,.17),(.4,.4,.34),mat('bois','#8a5636',.5)[0],.015)
    fe,b,nt=mat('plante','#2f9a57',.35);b.inputs['Transmission Weight'].default_value=.05;r=np.random.default_rng(3)
    for i in range(17):
        a=i*2.4;L=.42+.22*r.random();el=.55+.75*r.random();vs=[];fs=[]
        for j in range(13):
            t=j/12;w=.075*math.sin(math.pi*min(1,t*.95+.04))**.8;R=L*t;x=R*math.cos(el*(1-.6*t));z=R*math.sin(el)*(1-.35*t*t)*1.25
            for s in(-1,0,1):p=(x,s*w,z+abs(s)*.018);vs.append((.98+p[0]*math.cos(a)-p[1]*math.sin(a),1.0+p[0]*math.sin(a)+p[1]*math.cos(a),.66+p[2]))
        for j in range(12):
            for s in(0,1):q=j*3+s;fs.append((q,q+1,q+4,q+3))
        me=bpy.data.meshes.new('f');me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(fe);o=bpy.data.objects.new('f',me);bpy.context.collection.objects.link(o);o.modifiers.new('s','SUBSURF').render_levels=2
    # cadres
    for c,k in((-1.42,'#2f8f9a'),(1.42,'#f0b23c')):bloc((c,Y-.07,1.85),(.5,.04,.62),bl,.008);bloc((c,Y-.095,1.85),(.4,.02,.52),mat('t','%s'%k,.8)[0],.002);bpy.ops.mesh.primitive_cylinder_add(radius=.12,depth=.01,location=(c,Y-.11,1.88),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat('t2','#ee6a45',.8)[0])
def lumieres():
    lampe((-1.5,-1.7,2.5),(0,0,1.45),1.1,1.1,62,(1,.93,.84));lampe((1.9,-1.4,1.6),(0,0,1.3),1.6,1.6,17,(.82,.9,1))
    lampe((1.1,1.3,2.35),(0,0,1.45),.5,1.0,60,(1,.86,.68));lampe((-1.2,1.2,2.2),(0,0,1.5),.4,1.0,38,(.75,.88,1))
    lampe((0,1.0,2.9),(0,2,.8),2.5,1.2,55,(1,.94,.86))
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.75,.85,1,1);bg.inputs[1].default_value=.28
