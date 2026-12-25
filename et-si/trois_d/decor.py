"""salon réaliste, mêmes couleurs que la série (terracotta, sarcelle, moutarde)"""
import bpy,bmesh,math,numpy as np
import noeuds as M
from salon import lampe
from mathutils import Vector
def etoffe(nom,col,fil=420.,rug=.95,var=.25,trans=0.):
    p=M.N(nom);r=p.n('TexCoord',{},'Object');c0=M.srgb(col);s=p.t.nodes.new('ShaderNodeSeparateXYZ');p.t.links.new(r,s.inputs[0]);x,y,z=s.outputs;f=2*math.pi*fil
    a=p.math('SINE',p.math('MULTIPLY',p.math('ADD',x,p.math('MULTIPLY',y,.7)),f));b=p.math('SINE',p.math('MULTIPLY',p.math('ADD',z,p.math('MULTIPLY',y,.7)),f));h=p.math('MAXIMUM',a,b);g=p.bruit(r,fil*.9,3,.7)
    c=p.mix(p.etale(p.bruit(r,3.5,4,.6),.3,.7),tuple(c0*(1-var*.5)),tuple(c0*(1+var*.25)));c=p.mix(p.math('MULTIPLY',p.etale(g,.45,.75),.4),c,tuple(np.clip(c0*1.45+.03,0,1)));n=p.bosse(p.bruit(r,9,4),.25,.012);n=p.bosse(h,.35,.0009,n);n=p.bosse(g,.3,.0009,n)
    p.bsdf(Base_Color=c,Roughness=rug,Normal=n,Specular_IOR_Level=.15,Sheen_Weight=.35,Sheen_Roughness=.5,**({'Transmission_Weight':trans} if trans else {}));return p.m
def bois(nom,c1,c2,axe=(1,.06,1),ech=26,rug=.42,lames=0):
    p=M.N(nom);r=p.n('TexCoord',{},'Object');v=p.ech(r,axe);g=p.bruit(v,ech,6,.62,1.2);w=p.bruit(v,ech*6,3,.6);c=p.mix(p.etale(g,.35,.68),c1,c2);c=p.mix(p.math('MULTIPLY',p.etale(w,.5,.75),.35),c,tuple(M.srgb(c2)*.55));n=p.bosse(w,.12,.0008)
    if lames:
        i=p.t.nodes.new('ShaderNodeObjectInfo');c=p.mix(p.math('MULTIPLY',i.outputs['Random'],.55),c,tuple(M.srgb(c2)*.75))
    p.bsdf(Base_Color=c,Roughness=p.math('ADD',rug,p.math('MULTIPLY',w,.12)),Normal=n,Coat_Weight=.12,Coat_Roughness=.25);return p.m
def pave(c,t,m,arr=.01,seg=4,rot=(0,0,0),gonfle=0.,coins=0.):
    """bloc aux bords arrondis ; gonfle : coussin bombé"""
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.scale=t;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if gonfle:
        b=bmesh.new();b.from_mesh(o.data);bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=9,use_grid_fill=True);T=np.array(t)/2;k=int(np.argmin(T));i,j=[q for q in range(3) if q!=k]
        for v in b.verts:
            u,w=v.co[i]/T[i],v.co[j]/T[j];q=max(0,(1-u**4)*(1-w**4))**.5;v.co[k]=v.co[k]*(1-coins*(1-q))*(1)+math.copysign(gonfle*q,v.co[k])+.004*math.sin(9*u+5*w+c[0]*7)*q
            if coins:v.co[i]*=1-.10*(1-w*w);v.co[j]*=1-.10*(1-u*u)
        b.to_mesh(o.data);b.free()
    d=o.modifiers.new('b','BEVEL');d.width=arr;d.segments=seg
    if gonfle:d.limit_method='ANGLE';s=o.modifiers.new('s','SUBSURF');s.levels=1;s.render_levels=2
    o.data.materials.append(m);o.data.shade_smooth();return o
def feuille(b,o,d,l,w,k):
    d=Vector(d).normalized();c=d.cross(Vector((0,0,1))).normalized();n=8;L=[]
    for i in range(n+1):
        t=i/n;p=Vector(o)+d*l*t+Vector((0,0,-l*.55*t*t+l*.25*t));e=w*math.sin(math.pi*min(1,t*.93+.06))**.8*.5;L.append([b.verts.new(p-c*e+Vector((0,0,e*.45))),b.verts.new(p),b.verts.new(p+c*e+Vector((0,0,e*.45)))])
    for i in range(n):
        for j in(0,1):f=b.faces.new((L[i][j],L[i][j+1],L[i+1][j+1],L[i+1][j]));f.smooth=True
def maille(nom,fn,m):
    b=bmesh.new();fn(b);me=bpy.data.meshes.new(nom);b.to_mesh(me);b.free();o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
def feuillage(nom,c1,c2,lum=.0):
    p=M.N(nom);r=p.n('TexCoord',{},'Object');p.bsdf(Base_Color=p.mix(p.etale(p.bruit(r,6,3),.3,.7),c1,c2),Roughness=.42,Subsurface_Weight=.25,Subsurface_Scale=.004,Emission_Color=tuple(M.srgb(c2)),Emission_Strength=lum);return p.m
def tour(prof,m,c,seg=64):
    vs=[];fs=[];n=len(prof)
    for r,z in prof:
        for i in range(seg):a=2*math.pi*i/seg;vs.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(n-1):
        for i in range(seg):fs.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    me=bpy.data.meshes.new('t');me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(m);o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);o.location=c;return o
def salon():
    R=np.random.default_rng(3);Y=2.7
    p=M.N('mur');r=p.n('TexCoord',{},'Object');c0=M.srgb('#e2b08c');n=p.bosse(p.bruit(r,160,4,.6),.18,.0012);n=p.bosse(p.bruit(r,7,3),.15,.004,n);p.bsdf(Base_Color=p.mix(p.etale(p.bruit(r,1.6,4),.3,.7),tuple(c0*.95),tuple(c0*1.03)),Roughness=.88,Normal=n);mur=p.m
    bl=M.simple('peinture','#efe8dc',.38);par=bois('parquet','#a87a4e','#7c5230',(1,.05,1),30,.34,1)
    for i in range(26):
        x=-2.6+i*.2;y=-2.2-R.random()*1.1
        while y<Y:l=1.25;pave((x,y+l/2,-.01),(.1985,l-.0015,.02),par,.0012,2);y+=l
    # mur percé d'une fenêtre x -0.95..1.35, z 0.95..2.35
    x0,x1,z0,z1=-.95,1.35,.98,2.38
    for a,b,c,d in((-3,x0,0,2.9),(x1,3,0,2.9),(x0,x1,0,z0),(x0,x1,z1,2.9)):pave(((a+b)/2,Y+.06,(c+d)/2),(b-a,.12,d-c),mur,.0005,1)
    pave((0,Y-.008,.06),(6,.016,.12),bl,.004);pave(((x0+x1)/2,Y-.03,z0-.012),(x1-x0+.12,.16,.028),bl,.006)
    for a,b,c,d in((x0,x0+.055,z0,z1),(x1-.055,x1,z0,z1),(x0,x1,z0,z0+.055),(x0,x1,z1-.055,z1),((x0+x1)/2-.035,(x0+x1)/2+.035,z0,z1)):pave(((a+b)/2,Y+.03,(c+d)/2),(b-a,.06 if b-a<.1 else .054,d-c),bl,.005)
    # jardin : ciel + feuillage (flou par la profondeur de champ)
    p=M.N('ciel');r=p.n('TexCoord',{},'Object');s=p.t.nodes.new('ShaderNodeSeparateXYZ');p.t.links.new(r,s.inputs[0]);nu=p.etale(p.bruit(p.ech(r,(.5,1,1.3)),.9,5,.6),.48,.68);p.n('Emission') ;e=p.t.nodes.new('ShaderNodeEmission');p.met(e.inputs[0],p.mix(nu,p.mix(p.etale(s.outputs[2],-2,3),'#cfe6f2','#7db6de'),'#ffffff'));e.inputs[1].default_value=1.9;out=[n for n in p.t.nodes if n.type=='OUTPUT_MATERIAL'][0];p.t.links.new(e.outputs[0],out.inputs[0]);bpy.ops.mesh.primitive_plane_add(size=1,location=(0,12,3),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(22,12,1);o.data.materials.append(p.m);o.rotation_euler=(math.pi/2,0,0)
    f1=feuillage('f1','#3f7d34','#8fbf50',.35);f2=feuillage('f2','#2f6b3c','#6fa84c',.30)
    for (cx,cy,cz,ra,m) in((-1.7,6.2,1.0,1.1,f1),(.3,7.0,.75,1.0,f2),(1.9,6.0,1.25,1.15,f1),(3.2,7.2,2.0,1.4,f2),(-3.4,7.4,2.2,1.5,f2)):
        def arb(b,cx=cx,cy=cy,cz=cz,ra=ra):
            for _ in range(1500):
                d=R.normal(size=3);d/=np.linalg.norm(d);q=np.array([cx,cy,cz])+d*ra*(R.uniform(.55,1.)+.12*math.sin(5*d[0]+7*d[2]));feuille(b,q,d+R.normal(0,.5,3),.17,.10,0)
        maille('arbre',arb,m)
    # rideaux de lin
    li=etoffe('lin','#c8603c',260,.95,.2)
    for cx,w in((-1.33,.72),(1.72,.66)):
        nx,nz=220,60;vs=[];fs=[]
        for j in range(nz+1):
            t=j/nz;z=2.62-2.58*t
            for i in range(nx+1):
                u=i/nx;ph=u*2*math.pi*7.5;am=.030+.014*math.sin(u*9+cx);vs.append((cx+(u-.5)*w*(1+.05*t*math.sin(u*6))+.012*math.sin(ph*2+t*2)*t,Y-.13+am*math.sin(ph+.5*math.sin(t*3+u*8))*(1+.25*t),z))
        for j in range(nz):
            for i in range(nx):q=j*(nx+1)+i;fs.append((q,q+1,q+nx+2,q+nx+1))
        me=bpy.data.meshes.new('rideau');me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(li);o=bpy.data.objects.new('rideau',me);bpy.context.collection.objects.link(o)
    lt=M.simple('laiton','#b08a4a',.28,Metallic=1.);bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=4.2,location=(.2,Y-.13,2.65),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(lt);bpy.context.object.data.shade_smooth()
    # canapé
    ca=etoffe('canape','#1f7f78',330,.95,.28);cy=Y-.62;pd=bois('pieds','#8a5a34','#5e3a1e',(1,1,.1),40)
    pave((.15,cy,.26),(2.30,.88,.22),ca,.04,5);pave((.15,cy+.36,.52),(2.30,.20,.62),ca,.07,6)
    for sx in(-1,1):pave((.15+sx*1.13,cy-.02,.40),(.20,.90,.50),ca,.07,6)
    for i,x in enumerate((-.53,.15,.83)):pave((x,cy-.10,.435),(.672,.70,.15),ca,.03,4,(0,0,0),.022);pave((x,cy+.20,.70),(.665,.17,.44),ca,.03,4,(math.radians(-10),0,0),.035)
    for x in(-.9,1.2):
        for y in(cy-.36,cy+.36):bpy.ops.mesh.primitive_cone_add(radius1=.016,radius2=.025,depth=.16,location=(x,y,.08));bpy.context.object.data.materials.append(pd);bpy.context.object.data.shade_smooth()
    pave((-.70,cy-.02,.70),(.44,.11,.44),etoffe('cous1','#d79a2f',300),.012,3,(math.radians(-20),math.radians(9),math.radians(10)),.055,.72);pave((1.02,cy-.03,.69),(.42,.11,.42),etoffe('cous2','#cf6f52',300),.012,3,(math.radians(-22),math.radians(-13),math.radians(-14)),.055,.72);pave((.72,cy-.10,.66),(.34,.10,.34),etoffe('cous3','#ece2cf',220),.012,3,(math.radians(-26),math.radians(8),math.radians(-4)),.05,.72)
    # guéridon, plante, lampadaire, cadre
    tb=bois('table','#a06a3c','#6e4323');tour([(0,.52),(.21,.52),(.215,.53),(.215,.545),(.21,.55),(0,.55)],tb,(-1.45,Y-.75,0));tour([(.02,.0),(.02,.52)],tb,(-1.45,Y-.75,0));tour([(0,0),(.15,0),(.15,.015),(.02,.03)],tb,(-1.45,Y-.75,0))
    ce=M.N('ceramique');r=ce.n('TexCoord',{},'Object');ce.bsdf(Base_Color='#e9e0d2',Roughness=.35,Normal=ce.bosse(ce.bruit(r,60,3),.12,.001));tour([(0,0),(.055,0),(.075,.03),(.085,.10),(.078,.15),(.070,.15),(.072,.10),(0,.09)],ce.m,(-1.45,Y-.75,.55))
    def pl(b):
        for i in range(34):a=i*2.4;e=.25+.75*(i/34);feuille(b,(-1.45+.02*math.cos(a),Y-.75+.02*math.sin(a),.66),(math.cos(a)*(1.1-e*.8),math.sin(a)*(1.1-e*.8),.5+e*1.2),.22+.16*e,.055,0)
    maille('plante',pl,feuillage('pl','#2c6a3a','#5f9a4c'))
    ab=M.N('abat');ab.bsdf(Base_Color='#f3e2c0',Roughness=.9,Emission_Color=tuple(M.srgb('#ffdca0')),Emission_Strength=.9);tour([(.125,0),(.175,-.24)],ab.m,(1.95,Y-.45,1.72));tour([(.009,0),(.009,1.6)],lt,(1.95,Y-.45,0));tour([(0,0),(.14,0),(.14,.02),(.01,.03)],lt,(1.95,Y-.45,0))
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0];b.inputs[0].default_value=(.62,.72,.85,1);b.inputs[1].default_value=.32
def reflet(z,objets):
    """petit reflet dans les yeux : lampe qui n'éclaire que les cornées"""
    o=lampe((-.62,-1.95,z+.62),(0,-.1,z),.20,.20,16,(1,.98,.95));c=bpy.data.collections.new('cornees')
    for q in objets:c.objects.link(q)
    o.light_linking.receiver_collection=c;return o
def lumieres(z=1.62):
    lampe((.2,2.35,1.75),(0,0,1.2),2.2,1.3,34,(.86,.93,1.));lampe((-1.5,-1.9,z+.65),(0,0,z-.2),1.1,1.1,60,(1,.93,.84));lampe((1.9,-1.5,z-.1),(0,0,z-.2),1.4,1.4,11,(.9,.95,1));lampe((1.3,1.0,z+.55),(0,0,z-.05),.35,.9,26,(1,.90,.76));lampe((0,1.0,2.85),(0,2.2,.6),2.5,1.,26,(1,.94,.86))
