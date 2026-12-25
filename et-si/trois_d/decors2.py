"""cuisine, maison communale, table avec radio : mêmes couleurs que la série, matières réalistes"""
import bpy,bmesh,math,numpy as np
import noeuds as M
from decor import etoffe,bois,pave,feuille,maille,feuillage,tour
from salon import lampe
from mathutils import Vector
def monde(col,f):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0];b.inputs[0].default_value=(*col,1);b.inputs[1].default_value=f;return w
def cyl(r,h,c,m,rot=(0,0,0),v=48,bis=0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=c,rotation=rot,vertices=v);o=bpy.context.object;o.data.materials.append(m);o.data.shade_smooth()
    d=o.modifiers.new('b','BEVEL');d.width=bis or min(r,h)*.08;d.segments=3;d.limit_method='ANGLE';return o
def cuisine():
    R=np.random.default_rng(5);Y=2.7
    p=M.N('mur');r=p.n('TexCoord',{},'Object');c0=M.srgb('#f0e2cc');p.bsdf(Base_Color=p.mix(p.etale(p.bruit(r,2,4),.3,.7),tuple(c0*.95),tuple(c0*1.02)),Roughness=.85,Normal=p.bosse(p.bruit(r,150,4),.15,.001));pave((0,Y+.06,1.4),(6,.12,2.9),p.m,.001,1)
    def laque(n,h):
        p=M.N(n);r=p.n('TexCoord',{},'Object');c=M.srgb(h);p.bsdf(Base_Color=p.mix(p.etale(p.bruit(r,5,4),.3,.7),tuple(c*.92),tuple(c*1.05)),Roughness=.36,Coat_Weight=.25,Coat_Roughness=.2,Normal=p.bosse(p.bruit(r,240,3),.05,.0006));return p.m
    te=laque('sarcelle','#1d7a72');te2=laque('fond','#14524d');lt=M.simple('laiton','#b98f49',.25,Metallic=1.);pl=bois('plan','#b07c48','#7f5228',(.05,1,1),30,.36);bl=M.simple('blanc','#efe9df',.3)
    # carreaux de faïence, chacun un peu différent
    for i in range(26):
        for j in range(6):
            q=M.N('car') if (i,j)==(0,0) else None
            if q:
                car=[]
                for k in range(5):
                    z=M.N(f'car{k}');rr=z.n('TexCoord',{},'Object');cc=M.srgb(['#efe7d6','#e8dfcb','#f3ecdd','#e4d8c0','#bcd6cc'][k]);z.bsdf(Base_Color=tuple(cc),Roughness=.12,Coat_Weight=.6,Coat_Roughness=.05,Normal=z.bosse(z.bruit(rr,14,3),.35,.003));car.append(z.m)
            pave((-1.27+i*.1015,Y-.004,.955+j*.0835+.04),(.0985,.012,.0805),car[4 if R.random()<.10 else R.integers(4)],.003,2,(R.normal(0,.006),0,R.normal(0,.006)))
    # meubles bas et hauts
    pave((0,Y-.31,.915),(3.4,.65,.04),pl,.006,3);pave((0,Y-.30,.44),(3.4,.58,.86),te2,.003,1)
    for i in range(6):
        x=-1.45+i*.58;pave((x,Y-.602,.355),(.566,.022,.66),te,.004,3);pave((x,Y-.615,.355),(.44,.006,.53),te,.004,2);pave((x,Y-.602,.80),(.566,.022,.19),te,.004,3);cyl(.006,.15,(x,Y-.645,.80),lt,(0,math.pi/2,0));cyl(.006,.15,(x+.22,Y-.645,.55),lt)
        for s in(-.055,.055):cyl(.004,.03,(x+s,Y-.628,.80),lt,(math.pi/2,0,0))
    for i in range(6):
        x=-1.45+i*.58
        if i==3:continue
        pave((x,Y-.17,1.86),(.574,.34,.76),te2,.003,1);pave((x,Y-.352,1.86),(.566,.022,.752),te,.004,3);pave((x,Y-.365,1.86),(.44,.006,.62),te,.004,2);cyl(.006,.15,(x+(.22 if i%2 else -.22),Y-.395,1.60),lt)
    # étagère ouverte au milieu
    for z in(1.50,1.86):pave((.29,Y-.15,z),(.57,.28,.028),pl,.004,3)
    ce=[M.simple(f'c{k}',c,.28,Coat_Weight=.4) for k,c in enumerate(('#e9dfcf','#d9803f','#2b8c84','#d7a53a'))]
    for k,(x,z) in enumerate(((.10,1.514),(.22,1.514),(.36,1.514),(.48,1.514),(.12,1.874),(.30,1.874),(.46,1.874))):
        s=.9+.2*R.random()
        if k in(0,1,4):tour([(0,0),(.036*s,0),(.042*s,.045),(.040*s,.085*s),(.036*s,.085*s),(.037*s,.045),(0,.012)],ce[k%4],(x,Y-.15,z))
        elif k in(2,5):tour([(0,0),(.05,0),(.075,.035),(.082,.06),(.077,.06),(.07,.035),(0,.01)],ce[(k+1)%4],(x,Y-.15,z))
        else:tour([(0,0),(.045,0),(.05,.02),(.05,.13),(.045,.145),(.047,.15),(.047,.17),(0,.175)],ce[(k+2)%4],(x,Y-.15,z))
    # plan de travail : bouilloire, pot à ustensiles, planche, plante, fruits
    tour([(0,0),(.082,0),(.088,.02),(.085,.10),(.066,.17),(.05,.185),(.014,.19),(.014,.205),(0,.21)],M.simple('email','#d2562f',.18,Coat_Weight=.8),(-.42,Y-.30,.935));bpy.ops.mesh.primitive_torus_add(major_radius=.06,minor_radius=.007,location=(-.42,Y-.30,1.125),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(pl);bpy.context.object.data.shade_smooth();cyl(.012,.10,(-.31,Y-.30,1.05),M.simple('email2','#d2562f',.18,Coat_Weight=.8),(0,math.radians(48),0))
    tour([(0,0),(.055,0),(.06,.01),(.058,.14),(.053,.14),(.054,.02),(0,.015)],ce[0],(.70,Y-.22,.935))
    for a,l in((-.18,.27),(.05,.30),(.22,.26),(-.05,.25)):cyl(.006,l,(.70+a*.14,Y-.22,.98+l/2),pl,(0,a,0));bpy.ops.mesh.primitive_uv_sphere_add(radius=.026,location=(.70+a*.14+math.sin(a)*l*.5,Y-.22,.98+l/2+l*.5*math.cos(a)));o=bpy.context.object;o.scale=(.9,.3,1.35);o.data.materials.append(pl);o.data.shade_smooth()
    o=pave((.22,Y-.055,1.09),(.24,.022,.32),bois('planche','#c08d57','#8f5f33',(1,1,.05),34),.02,5,(math.radians(-7),0,0));tour([(0,0),(.05,0),(.11,.045),(.125,.075),(.118,.075),(.10,.045),(0,.012)],ce[2],(.10,Y-.36,.935))
    for x,y,z,c in((.06,-.37,1.0,'#d98a1f'),(.14,-.35,1.0,'#c9402c'),(.10,-.40,1.0,'#e0a427'),(.105,-.35,1.045,'#8fae3a')):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.036,location=(x,Y+y,z),segments=40,ring_count=24);q=M.N('fruit');rr=q.n('TexCoord',{},'Object');q.bsdf(Base_Color=c,Roughness=.35,Subsurface_Weight=.1,Subsurface_Scale=.01,Normal=q.bosse(q.bruit(rr,90,3),.1,.001));bpy.context.object.data.materials.append(q.m);bpy.context.object.data.shade_smooth()
    tour([(0,0),(.05,0),(.062,.09),(.066,.11),(.058,.11),(.055,.09),(0,.085)],M.simple('terre','#b5623c',.8),(-.78,Y-.26,.935))
    def pl_(b):
        for i in range(70):a=i*2.4;e=.2+.8*(i/70);feuille(b,(-.78+.02*math.cos(a),Y-.26+.02*math.sin(a),1.04+.07*(i%5)/5),(math.cos(a)*(1.1-e*.7),math.sin(a)*(1.1-e*.7),.5+e*1.1),.07+.05*R.random(),.035,0)
    maille('basilic',pl_,feuillage('bas','#3d7f35','#79b04c',.05))
    lampe((0,Y-.2,1.46),(0,Y-.25,.9),2.6,.05,7,(1,.86,.66));lampe((0,1.2,2.85),(0,2.5,1.0),2.6,1.2,46,(1,.94,.86));lampe((-2.2,.6,1.9),(.2,2.6,1.3),1.2,1.4,60,(.95,.97,1.));monde((.70,.74,.82),.35)
def mairie():
    R=np.random.default_rng(9);sc=bpy.context.scene
    def briques(n,c1,c2,mo,ech=1.):
        p=M.N(n);r=p.n('TexCoord',{},'Object');s=p.t.nodes.new('ShaderNodeSeparateXYZ');p.t.links.new(r,s.inputs[0]);k=p.t.nodes.new('ShaderNodeCombineXYZ');p.t.links.new(p.math('ADD',s.outputs[0],s.outputs[1]),k.inputs[0]);p.t.links.new(s.outputs[2],k.inputs[1])
        b=p.t.nodes.new('ShaderNodeTexBrick');p.t.links.new(k.outputs[0],b.inputs['Vector']);b.inputs['Scale'].default_value=1.;b.inputs['Brick Width'].default_value=.23*ech;b.inputs['Row Height'].default_value=.075*ech;b.inputs['Mortar Size'].default_value=.008*ech;b.inputs['Mortar Smooth'].default_value=.3;b.inputs['Color1'].default_value=(*M.srgb(c1),1);b.inputs['Color2'].default_value=(*M.srgb(c2),1);b.inputs['Mortar'].default_value=(*M.srgb(mo),1)
        c=p.mix(p.math('MULTIPLY',p.etale(p.bruit(r,.8,5),.35,.7),.35),b.outputs['Color'],tuple(M.srgb(c1)*.6));p.bsdf(Base_Color=c,Roughness=.9,Normal=p.bosse(p.math('SUBTRACT',1.,b.outputs['Fac']),.5,.01,p.bosse(p.bruit(r,60,4),.2,.004)));return p.m
    br=briques('brique','#a5533a','#8c4330','#cdbfa8');p=M.N('pierre');r=p.n('TexCoord',{},'Object');c=M.srgb('#ded1b6');p.bsdf(Base_Color=p.mix(p.etale(p.bruit(r,3,5),.3,.7),tuple(c*.82),tuple(c*1.03)),Roughness=.8,Normal=p.bosse(p.bruit(r,40,5),.25,.006));pi=p.m
    ar=briques('ardoise','#4d5966','#3c4754','#2b333d',1.35);bl=M.simple('chassis','#f1ece0',.4);v=M.N('vitre');rr=v.n('TexCoord',{},'Object');v.bsdf(Base_Color=v.mix(v.etale(v.bruit(rr,1.3,3),.35,.65),'#31485a','#8fb4cc'),Roughness=.06,Metallic=.35);vi=v.m;po=bois('porte','#5b3420','#3c2113',(1,1,.05),18,.4);lt=M.simple('dore','#d3a53c',.25,Metallic=1.)
    nb=[0]
    def boite(x0,x1,y0,y1,z0,z1,m,a=.01):
        # façades jamais exactement dans le même plan (sinon carrés noirs)
        nb[0]+=1;y0-=(nb[0]%17)*.0011;return pave(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,a,2)
    # corps du bâtiment
    boite(-4.6,4.6,0,5,.45,6.6,br);boite(-4.75,4.75,-.12,5.1,0,.5,pi,.03)
    for z in(3.45,6.55):boite(-4.72,4.72,-.10,5.1,z,z+.20,pi,.03)
    for x in(-4.6,-1.62,1.62,4.6):boite(x-.18,x+.18,-.06,.2,.5,6.6,pi,.02)
    # toit d'ardoise à pans et lucarnes
    b=bmesh.new();V=[b.verts.new(q) for q in((-4.95,-.35,6.75),(4.95,-.35,6.75),(4.95,5.3,6.75),(-4.95,5.3,6.75),(-3.2,2.4,9.4),(3.2,2.4,9.4))]
    for f in((0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)):b.faces.new([V[i] for i in f])
    me=bpy.data.meshes.new('toit');b.to_mesh(me);b.free();o=bpy.data.objects.new('toit',me);bpy.context.collection.objects.link(o);me.materials.append(ar)
    def fen(x,z,w=.95,h=1.75,y=0,arc=True):
        boite(x-w/2-.14,x+w/2+.14,y-.07,y+.1,z-.18,z,pi,.02);boite(x-w/2,x+w/2,y-.015,y+.1,z,z+h,vi,.002)
        for a in(-w/2,w/2-.07,-.035):boite(x+a,x+a+.07,y-.05,y+.1,z,z+h,bl,.008)
        for a in(0,h*.62,h-.07):boite(x-w/2,x+w/2,y-.05,y+.1,z+a,z+a+.07,bl,.008)
        for a in(-w/2-.14,w/2):boite(x+a,x+a+.14,y-.06,y+.1,z,z+h,pi,.015)
        if arc:
            for i in range(9):a=math.pi*(i+.5)/9;o=pave((x+(w/2+.07)*math.cos(a),y+.004-.004*(i%2),z+h+(.32)*math.sin(a)),(.17,.16,.20),pi if i!=4 else pi,.015,2,(0,math.pi/2-a,0))
            boite(x-w/2,x+w/2,y-.022,y+.1,z+h,z+h+.27,br,.002)
        else:boite(x-w/2-.14,x+w/2+.14,y-.07,y+.1,z+h,z+h+.18,pi,.02)
    for x in(-3.75,-2.45,2.45,3.75):fen(x,1.15);fen(x,4.15,h=1.7)
    # avant-corps central et tour-horloge
    boite(-1.45,1.45,-.55,1,.45,7.2,br);boite(-1.55,1.55,-.65,1,6.95,7.25,pi,.03);boite(-1.55,1.55,-.62,1,3.45,3.65,pi,.03)
    for x in(-1.4,1.4):boite(x-.15,x+.15,-.62,0,.5,7.0,pi,.02)
    for x in(-.62,.62):fen(x,4.15,.85,1.75,-.55)
    boite(-1.05,1.05,-.35,1.75,7.2,9.7,br);boite(-1.16,1.16,-.46,1.86,9.6,9.85,pi,.03)
    for x in(-1.0,1.0):boite(x-.12,x+.12,-.41,0,7.25,9.6,pi,.02)
    cyl(.66,.10,(0,-.38,8.55),pi,(math.pi/2,0,0),64);cyl(.56,.04,(0,-.45,8.55),M.simple('cadran','#f7f2e4',.35),(math.pi/2,0,0),64)
    no=M.simple('noir','#1b1d24',.4)
    for i in range(12):a=i*math.pi/6;pave((.46*math.sin(a),-.478,8.55+.46*math.cos(a)),(.035,.012,.11),no,.002,1,(0,a,0))
    for a,l,w in((math.radians(305),.28,.05),(math.radians(60),.40,.035)):pave((l/2*math.sin(a),-.485,8.55+l/2*math.cos(a)),(w,.012,l),no,.003,1,(0,a,0))
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1.72,radius2=.0,depth=2.5,location=(0,.7,11.1),rotation=(0,0,math.pi/4));bpy.context.object.data.materials.append(ar);cyl(.03,.9,(0,.7,12.6),lt);bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(0,.7,12.4));bpy.context.object.data.materials.append(lt);bpy.context.object.data.shade_smooth()
    # porte, perron
    boite(-.72,.72,-.62,0,.5,3.05,pi,.02);boite(-.56,.56,-.66,0,.5,2.75,po,.01);boite(-.012,.012,-.68,0,.5,2.7,no,.002)
    for x in(-.30,.30):
        for z in(.95,1.75,2.4):pave((x,-.67,z),(.36,.03,.5 if z<2 else .3),po,.012,3)
        cyl(.025,.05,(x*.35,-.70,1.55),lt,(math.pi/2,0,0))
    for i in range(4):boite(-1.5-.12*i,1.5+.12*i,-1.15-.32*i,-.5,.375-.125*i,.5-.125*i,pi,.012)
    # drapeau belge : noir, jaune, rouge (bandes verticales, noir côté hampe)
    m0=Vector((1.18,-.60,4.6));d=Vector((.42,-.52,.80)).normalized();cyl(.022,2.3,m0+d*1.15,bl,d.to_track_quat('Z','Y').to_euler())
    fl=[M.simple('fn','#17181c',.75),M.simple('fj','#f6c21c',.75),M.simple('fr','#d7282f',.75)]
    for k in range(3):
        vs=[];fs=[];nu,nv=14,18
        for j in range(nv+1):
            for i in range(nu+1):
                u=(k+i/nu)/3;t=j/nv;q=m0+d*(2.25-1.05*t);vs.append(tuple(q+Vector((.95*u,-.10*u+.07*math.sin(u*9+t*2),-.42*u*u-.05*math.sin(u*7)))))
        for j in range(nv):
            for i in range(nu):a=j*(nu+1)+i;fs.append((a,a+1,a+nu+2,a+nu+1))
        me=bpy.data.meshes.new('fl');me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(fl[k]);o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o)
    # place pavée, arbres taillés, bacs fleuris
    pv=briques('paves','#8f8578','#776d62','#5a524a',.75);p=M.N('sol');r=p.n('TexCoord',{},'Object');b=p.t.nodes.new('ShaderNodeTexBrick');p.t.links.new(r,b.inputs['Vector']);b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=.19;b.inputs['Row Height'].default_value=.13;b.inputs['Mortar Size'].default_value=.010;b.inputs['Mortar Smooth'].default_value=.6;b.inputs['Color1'].default_value=(*M.srgb('#a0958a'),1);b.inputs['Color2'].default_value=(*M.srgb('#83796e'),1);b.inputs['Mortar'].default_value=(*M.srgb('#575048'),1);p.bsdf(Base_Color=p.mix(p.math('MULTIPLY',p.etale(p.bruit(r,.5,5),.35,.7),.4),b.outputs['Color'],'#5f574e'),Roughness=.75,Normal=p.bosse(p.math('SUBTRACT',1.,b.outputs['Fac']),.6,.02));bpy.ops.mesh.primitive_plane_add(size=80,location=(0,-10,0));bpy.context.object.data.materials.append(p.m)
    f1=feuillage('t1','#386f2c','#7fae45',.02);f2=feuillage('t2','#2f6330','#6d9f45',.02);tr=bois('tronc','#5d4632','#3d2c1e',(1,1,.2),14,.9)
    for cx,cy,cz,ra,m,n in((-5.9,-2.2,3.4,1.35,f1,5200),(6.1,-1.6,3.7,1.5,f2,5200),(-8,6,5,2.6,f2,4200),(8.2,7,5.2,2.8,f1,4200)):
        def arb(b,cx=cx,cy=cy,cz=cz,ra=ra,n=n):
            for _ in range(n):
                e=R.normal(size=3);e/=np.linalg.norm(e);q=np.array([cx,cy,cz])+e*ra*np.array([1,1,1.1])*(R.uniform(.72,1.)+.10*math.sin(6*e[0]+5*e[2]));feuille(b,q,e+R.normal(0,.5,3),.20,.12,0)
        maille('arbre',arb,m);cyl(.12,cz,(cx,cy,cz/2),tr)
    for x in(-2.4,2.4):
        boite(x-.55,x+.55,-1.55,-1.05,0,.45,pi,.02)
        def fle(b,x=x):
            for _ in range(420):feuille(b,(x+R.uniform(-.5,.5),-1.3+R.uniform(-.2,.2),.45+R.uniform(0,.16)),R.normal(0,.6,3)+np.array([0,0,1.1]),.12,.06,0)
        maille('bac',fle,f1);rg=M.simple('fleur','#d8413a',.6);jn=M.simple('fleur2','#f0b429',.6)
        for i in range(46):bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.035,location=(x+R.uniform(-.5,.5),-1.3+R.uniform(-.22,.18),.60+R.uniform(0,.10)));bpy.context.object.data.materials.append(rg if i%3 else jn)
    # ciel avec quelques nuages, soleil
    w=monde((.3,.5,.9),1.);t=w.node_tree;bg=[n for n in t.nodes if n.type=='BACKGROUND'][0];co=t.nodes.new('ShaderNodeTexCoord');se=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(co.outputs['Generated'],se.inputs[0]);ra=t.nodes.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].color=(.62,.80,.95,1);ra.color_ramp.elements[1].color=(.10,.32,.72,1);ra.color_ramp.elements[1].position=.65;t.links.new(se.outputs[2],ra.inputs[0]);mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,1.6,4.5);t.links.new(co.outputs['Generated'],mp.inputs[0]);no_=t.nodes.new('ShaderNodeTexNoise');no_.inputs['Scale'].default_value=1.9;no_.inputs['Detail'].default_value=9;no_.inputs['Roughness'].default_value=.55;t.links.new(mp.outputs[0],no_.inputs['Vector']);r2=t.nodes.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.50;r2.color_ramp.elements[1].position=.68;t.links.new(no_.outputs[0],r2.inputs[0]);mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';t.links.new(r2.outputs[0],mx.inputs[0]);t.links.new(ra.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1,1,1,1);t.links.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=1.0
    l=bpy.data.lights.new('soleil','SUN');l.energy=4.2;l.angle=.02;l.color=(1,.93,.82);o=bpy.data.objects.new('soleil',l);sc.collection.objects.link(o);o.rotation_euler=(math.radians(48),math.radians(-12),math.radians(-38))
def radio(c):
    """poste rétro rouge, posé en c (centre bas), face vers -y"""
    x,y,z=c;ro=M.N('rouge');r=ro.n('TexCoord',{},'Object');ro.bsdf(Base_Color='#c5332b',Roughness=.28,Coat_Weight=.6,Coat_Roughness=.1,Normal=ro.bosse(ro.bruit(r,300,3),.05,.0004));cr=M.simple('creme','#f0e6d0',.4);al=M.simple('chrome','#c9ccd1',.18,Metallic=1.);no=M.simple('noir','#17181c',.5);gr=M.N('grille');r=gr.n('TexCoord',{},'Object');s=gr.t.nodes.new('ShaderNodeSeparateXYZ');gr.t.links.new(r,s.inputs[0]);h=gr.math('MULTIPLY',gr.math('SINE',gr.math('MULTIPLY',s.outputs[0],1500)),gr.math('SINE',gr.math('MULTIPLY',s.outputs[2],1500)));gr.bsdf(Base_Color=gr.mix(gr.etale(h,-.3,.6),'#8d7a5e','#e3d3b2'),Roughness=.7,Normal=gr.bosse(h,.6,.0008))
    pave((x,y,z+.092),(.27,.105,.165),ro.m,.026,8);pave((x,y-.0525,z+.092),(.245,.006,.140),cr,.018,6)
    pave((x-.052,y-.0560,z+.092),(.125,.004,.118),gr.m,.012,5);pave((x+.070,y-.0565,z+.128),(.092,.005,.036),no,.004,3);pave((x+.070,y-.0585,z+.128),(.084,.003,.028),M.simple('cadranr','#f6d58a',.3,Emission_Color=(1,.62,.22,1),Emission_Strength=.9),.002,2)
    for i in range(11):pave((x+.034+i*.0072,y-.0602,z+.128+(.004 if i%2 else 0)),(.0009,.001,.012 if i%2==0 else .006),no,.0001,1)
    pave((x+.082,y-.0606,z+.128),(.0016,.0012,.026),ro.m,.0002,1)
    for dx in(.046,.096):cyl(.018,.016,(x+dx,y-.062,z+.066),al,(math.pi/2,0,0),64,.003);cyl(.0145,.004,(x+dx,y-.071,z+.066),ro.m,(math.pi/2,0,0),64,.001);pave((x+dx+.005,y-.0735,z+.074),(.002,.002,.009),cr,.0004,2,(0,.5,0))
    bpy.ops.mesh.primitive_torus_add(major_radius=.085,minor_radius=.007,location=(x,y+.01,z+.165),rotation=(math.pi/2,0,0),major_segments=80);o=bpy.context.object;o.scale=(1.15,.62,1.4);o.data.materials.append(cr);o.data.shade_smooth()
    d=Vector((.32,.10,1)).normalized();p=Vector((x+.105,y+.03,z+.17));cyl(.0022,.24,p+d*.12,al,d.to_track_quat('Z','Y').to_euler());cyl(.0032,.10,p+d*.05,al,d.to_track_quat('Z','Y').to_euler());bpy.ops.mesh.primitive_uv_sphere_add(radius=.0045,location=p+d*.242);bpy.context.object.data.materials.append(al)
    for dx in(-.10,.10):
        for dy in(-.03,.03):cyl(.010,.010,(x+dx,y+dy,z+.005),no)
def carte():
    from objets import rond
    p=M.N('carte');r=p.n('TexCoord',{},'Object');s=p.t.nodes.new('ShaderNodeSeparateXYZ');p.t.links.new(r,s.inputs[0]);w=p.math('SINE',p.math('ADD',p.math('MULTIPLY',s.outputs[0],70),p.math('MULTIPLY',p.bruit(r,14,2),6)));p.bsdf(Base_Color=p.mix(p.math('ADD',p.math('MULTIPLY',s.outputs[0],9),p.math('ADD',.5,p.math('MULTIPLY',w,.10))),'#16387c','#3f86de'),Roughness=.30,Coat_Weight=.7,Coat_Roughness=.08,Metallic=.15)
    R=bpy.data.objects.new('carte',None);bpy.context.collection.objects.link(R);L=[rond('c',.0856,.0540,.0010,.0036,p.m,.0002)];o=M.simple('puce','#e2b95a',.25,Metallic=1.);q=rond('puce',.0125,.0100,.0003,.0018,o,.0001);q.location=(-.0262,.0045,.0006);L.append(q);so=M.simple('sillon','#7a5a1c',.5)
    for x,y,a,b in((-.0262,.0045,.0125,.00025),(-.0262,.0076,.0125,.00025),(-.0262,.0014,.0125,.00025),(-.0288,.0045,.00025,.0100),(-.0236,.0045,.00025,.0100)):q=rond('s',a,b,.0002,.0001,so,0,2);q.location=(x,y,.00072);L.append(q)
    al=M.simple('relief','#e8eef8',.25,Metallic=.8)
    for i in range(4):
        for j in range(4):bpy.ops.mesh.primitive_cylinder_add(radius=.00125,depth=.0006,location=(-.0325+i*.0175+j*.0036,-.0085,.0006),vertices=24);L.append(bpy.context.object);bpy.context.object.data.materials.append(al)
    for w_,x,y in((.026,-.0215,-.0190),(.012,.029,-.0190)):q=rond('l',w_,.0022,.0002,.0010,M.simple('ligne','#b9d0f2',.4),0);q.location=(x,y,.00065);L.append(q)
    for i in range(4):
        cu=bpy.data.curves.new('onde','CURVE');cu.dimensions='3D';cu.bevel_depth=.00050;cu.bevel_resolution=3;cu.use_fill_caps=True;sp=cu.splines.new('POLY');n=20;sp.points.add(n);ra=.0030+i*.0026
        for j in range(n+1):t=math.radians(-42+84*j/n);sp.points[j].co=(.0215+ra*math.cos(t),.0045+ra*math.sin(t),.0007,1)
        k=bpy.data.objects.new('onde',cu);bpy.context.collection.objects.link(k);cu.materials.append(al);L.append(k)
    for q in L:q.parent=R
    return R
