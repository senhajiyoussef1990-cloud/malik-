"""vêtements coupés sur le corps puis simulés (vrai tissu)"""
import bpy,bmesh,math,numpy as np
from scipy.spatial import cKDTree
import humain as H,noeuds as M
from poils import u
def tissu(nom,col,motif='molleton',**k):
    p=M.N(nom);r=p.attr('repos','Vector');b=p.attr('bord','Color');s=p.t.nodes.new('ShaderNodeSeparateColor');p.t.links.new(b,s.inputs[0]);cote,cout,ang=s.outputs;c0=M.srgb(col)
    c=p.mix(p.etale(p.bruit(r,9,4,.6),.3,.7),tuple(c0*.86),tuple(c0*1.06));c=p.mix(p.math('MULTIPLY',p.etale(p.bruit(r,900,2),.45,.75),.35),c,tuple(np.clip(c0*1.25+.02,0,1)))
    sx=p.t.nodes.new('ShaderNodeSeparateXYZ');p.t.links.new(r,sx.inputs[0]);x,y,z=sx.outputs
    if motif=='jean':
        w=p.math('SINE',p.math('MULTIPLY',p.math('ADD',p.math('ADD',x,y),p.math('MULTIPLY',z,1.1)),5200.));h=w;c=p.mix(p.etale(w,-.2,.9),c,'#b9c4d6' if k.get('clair') else tuple(np.clip(c0*2.2+.03,0,1)));f=.25;dist=.0003
    else:
        a=p.math('SINE',p.math('MULTIPLY',p.math('ADD',x,y),3300.));q=p.math('SINE',p.math('ADD',p.math('MULTIPLY',z,3000.),p.math('MULTIPLY',p.math('ABSOLUTE',a),1.6)));h=p.math('ADD',p.math('MULTIPLY',a,.5),p.math('MULTIPLY',q,.5));f=.32;dist=.0004
    n=p.bosse(p.bruit(r,38,4,.55),.18,.004);n=p.bosse(h,f,dist,n);n=p.bosse(p.bruit(r,1500,2),.25,.0004,n)
    co=p.math('SINE',p.math('MULTIPLY',ang,2*math.pi*k.get('cotes',78)));n=p.bosse(co,p.math('MULTIPLY',cote,.9),.0022,n);c=p.mix(p.math('MULTIPLY',cote,p.etale(co,-1,.1,.26,0.)),c,tuple(c0*.45))
    n=p.bosse(p.etale(cout,.0,1.),.6,.0016,n);c=p.mix(p.math('MULTIPLY',cout,.25),c,tuple(c0*.55))
    p.bsdf(Base_Color=c,Roughness=.92,Normal=n,Specular_IOR_Level=.15,Sheen_Weight=.35 if motif!='jean' else .1,Sheen_Roughness=.45,Sheen_Tint=tuple(np.clip(c0*1.3+.1,0,1)));return p.m
def coupe(p,nom,garde,off,lisse,sub=1,zone=None):
    """copie les faces de peau choisies, les écarte et les lisse ; garde les pondérations"""
    src=p.o;me=bpy.data.meshes.new(nom);co=p.co;fs=[tuple(f.vertices) for f in src.data.polygons if f.material_index==0 and all(garde[i] for i in f.vertices)]
    ids=sorted({i for f in fs for i in f});mp={i:j for j,i in enumerate(ids)};me.from_pydata(co[ids].tolist(),[],[[mp[i] for i in f] for f in fs]);o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o)
    noms={g.index:g.name for g in src.vertex_groups};gr={}
    for i in ids:
        for g in src.data.vertices[i].groups:
            if g.weight>1e-4:gr.setdefault(noms[g.group],[]).append((mp[i],g.weight))
    for n,l in gr.items():
        G=o.vertex_groups.new(name=n)
        for i,w in l:G.add([i],w,'REPLACE')
    P=co[ids].copy();E=np.array([e.vertices for e in me.edges]);n=len(ids);cnt=np.bincount(E.ravel(),minlength=n)[:,None].astype(float);fe=np.zeros(n,bool)
    from collections import Counter;ec=Counter(tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in [[mp[i] for i in f] for f in fs] for i in range(len(f)))
    for (a,b),k in ec.items():
        if k==1:fe[a]=fe[b]=True
    def moy(Q):
        s=np.zeros_like(Q);np.add.at(s,E[:,0],Q[E[:,1]]);np.add.at(s,E[:,1],Q[E[:,0]]);return s/cnt
    for _ in range(lisse):
        Q=moy(P);P=np.where(fe[:,None],P,P*.5+Q*.5)
    if zone is not None:
        # répartit les mailles (le corps en a trop par endroits) puis repose le tissu sur le corps
        w=zone(co[ids]);base=P.copy()
        for _ in range(90):P=P*(1-.5*w[:,None])+moy(P)*.5*w[:,None]
        kd=cKDTree(np.concatenate([base,base[E].mean(1)]));d,j=kd.query(P,k=6);bb=np.concatenate([base,base[E].mean(1)]);wi=1/(d+.004)**2;P=np.where(w[:,None]>.01,np.c_[P[:,0],(bb[j][:,:,1]*wi).sum(1)/wi.sum(1),P[:,2]],P)
        for _ in range(8):P=P*(1-.5*w[:,None])+moy(P)*.5*w[:,None]
    me.vertices.foreach_set('co',P.astype(np.float32).ravel());me.update();nn=np.zeros(n*3,np.float32);me.vertices.foreach_get('normal',nn);nn=nn.reshape(-1,3);of=off(co[ids]);
    for _ in range(3):of=.5*of+.5*moy(of[:,None])[:,0]
    # jamais sous la peau
    P=P+nn*of[:,None];d,j=cKDTree(co[ids]).query(P);me.vertices.foreach_set('co',P.astype(np.float32).ravel())
    if sub:
        m=o.modifiers.new('x','SUBSURF');m.levels=sub;m.subdivision_type='CATMULL_CLARK';bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.modifier_apply(modifier='x');o.select_set(False)
    o.data.shade_smooth();return o
def coords(o):v=np.zeros(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);return v.reshape(-1,3).astype(float)
def groupe(o,nom,w):
    g=o.vertex_groups.new(name=nom)
    for i in np.where(w>1e-4)[0]:g.add([int(i)],float(w[i]),'REPLACE')
    return nom
def vatt(o,nom,v,typ='FLOAT_VECTOR'):
    if typ=='FLOAT_COLOR':a=o.data.color_attributes.new(nom,typ,'POINT');a.data.foreach_set('color',np.c_[v,np.ones(len(v))].astype(np.float32).ravel())
    else:a=o.data.attributes.new(nom,typ,'POINT');a.data.foreach_set('vector',v.astype(np.float32).ravel())
def simule(o,arm,pin,retr=None,qual=6,masse=.32,raide=18,flex=.35,grandir=(0,0)):
    a=o.modifiers.new('os','ARMATURE');a.object=arm;m=o.modifiers.new('tissu','CLOTH');s=m.settings;s.quality=qual;s.mass=masse;s.tension_stiffness=raide;s.compression_stiffness=raide;s.shear_stiffness=raide*.45;s.bending_stiffness=flex;s.tension_damping=8;s.compression_damping=8;s.air_damping=2.;s.vertex_group_mass=pin;s.pin_stiffness=1.
    if retr:s.vertex_group_shrink=retr;s.shrink_min,s.shrink_max=grandir
    c=m.collision_settings;c.use_collision=True;c.distance_min=.006;c.use_self_collision=False;c.self_distance_min=.004;c.collision_quality=2;return m
def coupe_plan(o,co,no,cond=None):
    """coupe nette du tissu : enlève ce qui dépasse du côté de la normale"""
    b=bmesh.new();b.from_mesh(o.data);f=[q for q in b.faces if cond is None or cond(q.calc_center_median())];e={x for q in f for x in q.edges};v={x for q in f for x in q.verts}
    bmesh.ops.bisect_plane(b,geom=[q for q in b.verts if q in v]+[q for q in b.edges if q in e]+f,dist=1e-5,plane_co=co,plane_no=no,clear_outer=True);bmesh.ops.dissolve_degenerate(b,dist=.0012,edges=b.edges);bmesh.ops.triangulate(b,faces=[q for q in b.faces if len(q.verts)>4]);b.to_mesh(o.data);b.free();o.data.shade_smooth()
def reference(p):
    """copie complète et invisible du corps : le tissu s'appuie dessus même là où la peau est cachée"""
    if not getattr(p,'ref',None):
        p.ref=p.o.copy();p.ref.name='reference';bpy.context.collection.objects.link(p.ref);p.ref.hide_render=True
        for m in p.ref.modifiers:
            if m.type=='SUBSURF':m.levels=1;m.render_levels=1
    return p.ref
def finition(o,p,ep,sub=2,marge=.0035,doux=None):
    """le tissu ne passe jamais sous la peau, puis épaisseur et lissage"""
    k=o.modifiers.new('dehors','SHRINKWRAP');k.target=reference(p);k.wrap_method='NEAREST_SURFACEPOINT';k.wrap_mode='OUTSIDE';k.offset=marge
    if doux:
        a=o.modifiers.new('poitrine','SMOOTH');a.iterations=40;a.factor=.5;a.vertex_group=doux
        while o.modifiers.find('poitrine')>o.modifiers.find('dehors'):o.modifiers.move(o.modifiers.find('poitrine'),o.modifiers.find('dehors'))
    l=o.modifiers.new('adoucit','SMOOTH');l.iterations=2;l.factor=.35
    so=o.modifiers.new('ep','SOLIDIFY');so.thickness=ep;so.offset=1.;so.use_rim=True;ss=o.modifiers.new('s','SUBSURF');ss.levels=0;ss.render_levels=sub
def masque(p,cache):
    """cache la peau couverte (évite tout passage à travers le tissu)"""
    w=np.ones(len(p.co));w[cache]=0;groupe(p.o,'visible',w);m=p.o.modifiers.new('cache','MASK');m.vertex_group='visible';m.show_viewport=False;return m
class Sweat:
    def __init__(s,p,col,mat=None,**k):
        s.p=p;co=p.co;P=s.P=p.h;x=np.abs(co[:,0]);z=co[:,2];sh,el,wr,nk=(np.array(P[n]) for n in('upperarm01.L','lowerarm01.L','wrist.L','neck01'));s.bas=P['pelvis.L'][2]-k.get('long',.045);d=(wr-el)/np.linalg.norm(wr-el)
        kc=np.array([0,nk[1],nk[2]]);tr=(np.abs(co[:,2]-nk[2]-.035)<.012)&(x<.09);cy=co[:13380][tr[:13380]];s.cou=dict(y=(cy[:,1].min()+cy[:,1].max())/2,rx=np.abs(cy[:,0]).max(),ry=np.ptp(cy[:,1])/2,z=nk[2]+.035)
        t=(np.c_[x,co[:,1:]]-wr)@d;g=(z>s.bas-.09)&~((x>sh[0]+.02)&(t>.06))&~((x<.085)&(z>nk[2]+.075))
        amp=k.get('ampleur',1.15);off=lambda c:amp*np.where((np.abs(c[:,0])>sh[0]+.02),np.interp((np.c_[np.abs(c[:,0]),c[:,1:]]-wr)@d,[-.5,-.25,-.06,0],[.010,.011,.009,.003]),np.interp(c[:,2],[s.bas,s.bas+.05,s.bas+.18,nk[2]-.12,nk[2]-.02],[.010,.020,.022,.014,.006]))
        o=s.o=coupe(p,'sweat',g,off,16,1,lambda c:np.clip((sh[0]-.015-np.abs(c[:,0]))/.03,0,1)*np.clip((nk[2]-.09-c[:,2])/.04,0,1)*np.clip((c[:,2]-s.bas-.12)/.05,0,1)*np.clip((-.015-c[:,1])/.03,0,1));coupe_plan(o,(0,0,s.bas),(0,0,-1),lambda c:abs(c[0])<sh[0]+.03 and c[2]<s.bas+.1)
        for sg in(1,-1):coupe_plan(o,(sg*(wr+d*.002)[0],wr[1],(wr+d*.002)[2]),(sg*d[0],d[1],d[2]),lambda c,sg=sg:c[0]*sg>sh[0]+.05)
        av=np.array([0,s.cou['y']-s.cou['ry'],nk[2]-.034]);ar=np.array([0,s.cou['y']+s.cou['ry'],nk[2]+.026]);q=ar-av;no=np.array([0,-q[2],q[1]]);coupe_plan(o,tuple(av),tuple(no/np.linalg.norm(no)),lambda c:abs(c[0])<.12 and c[2]>nk[2]-.12)
        v=coords(o);xv=np.abs(v[:,0]);Qv=np.c_[xv,v[:,1:]];br=xv>sh[0]+.03;tv=np.where(br,(Qv-wr)@d,-9.);s.v0=v
        dn=((v-av)@(no/np.linalg.norm(no)));pin=np.zeros(len(v));enc=(xv<.13)&(v[:,2]>nk[2]-.10);pin[enc]=np.clip((.040+dn[enc])/.03,0,1)*.95;pin[tv>-.035]=.93;pin=np.maximum(pin,np.where(~br&(v[:,2]<s.bas+.045),.45,0.))
        ep_=np.exp(-((xv-sh[0]-.01)/.075)**2-((v[:,2]-sh[2]-.02)/.075)**2);cd_=np.exp(-(np.linalg.norm(Qv-el,axis=1)/.07)**2);pin=np.maximum(pin,np.where(br,.22,.08)+.45*ep_+.25*cd_*br);pin=np.clip(pin,0,.95);lon=np.where(br,np.interp(tv,[-.55,-.4,-.08,-.04],[.15,1.,1.,0.]),np.interp(v[:,2],[s.bas+.04,s.bas+.10,s.bas+.3,nk[2]-.15],[0,1.,.6,.1]));s.m=simule(o,p.A,groupe(o,'pin',pin),groupe(o,'grandir',lon),grandir=(0.,-k.get('plis',.11)),flex=k.get('flex',2.5),masse=k.get('masse',.35))
        cot=np.maximum(np.clip((tv+.055)/.003,0,1),np.where(br,0,np.clip((s.bas+.055-v[:,2])/.003,0,1)));u1=np.cross(d,[0,1,0]);u1/=np.linalg.norm(u1);u2=np.cross(d,u1);an=np.where(br,np.arctan2((Qv-wr)@u2,(Qv-wr)@u1),np.arctan2(v[:,1]-.01,v[:,0]))/(2*np.pi)*np.where(br,.5,1.)+.5;s.br=br;s.tv=tv
        lig=lambda a,w=.0024:np.exp(-(a/w)**2);cou_=np.where(br,lig(tv+.057),lig(v[:,2]-s.bas-.057));vatt(o,'repos',v);vatt(o,'bord',np.stack([cot,cou_,an],1),'FLOAT_COLOR')
        s.mat=mat or tissu('sweat',col);o.data.materials.append(s.mat);po_=np.exp(-(((xv-.095)/.055)**2+((v[:,2]-(nk[2]-.20))/.055)**2)**2)*(v[:,1]<s.cou['y']);finition(o,p,.0032,doux=groupe(o,'poitrine',np.where(po_>.02,po_,0)));s.cache=(z>s.bas+.03)&~((x>sh[0]+.02)&(t>-.03))&~((x<.10)&(z>nk[2]-.045));s.k=k
    def details(s):
        """poche, capuche, cordons : ajoutés après la première simulation, recalculés à chaque image par maj()"""
        o=s.o;v=s.v0;b=s.bas;f=[tuple(q.vertices) for q in o.data.polygons];c=np.array([v[list(q)].mean(0) for q in f]);X=np.abs(c[:,0]);h=(c[:,2]-b-.068)/.165;lar=np.interp(h,[0,.38,1],[.128,.128,.078]);ok=(c[:,1]<s.cou['y'])&(h>0)&(h<1)&(X<lar);fs=[q for q,a in zip(f,ok) if a];ids=sorted({i for q in fs for i in q});mp={i:j for j,i in enumerate(ids)};s.pid=np.array(ids)
        me=bpy.data.meshes.new('poche');me.from_pydata(v[ids].tolist(),[],[[mp[i] for i in q] for q in fs]);s.poche=bpy.data.objects.new('poche',me);bpy.context.collection.objects.link(s.poche);w=v[ids]
        # bord net : les sommets proches du contour sont ramenés dessus
        H_=(w[:,2]-b-.068)/.165;L_=np.interp(H_,[0,.38,1],[.128,.128,.078]);s.dpo=np.zeros((len(ids),2));E=np.array([e.vertices for e in me.edges]);from collections import Counter;ec=Counter(tuple(sorted((q[i],q[(i+1)%len(q)]))) for q in [[mp[i] for i in q] for q in fs] for i in range(len(q)));bo=np.zeros(len(ids),bool)
        for (a,d),n in ec.items():
            if n==1:bo[a]=bo[d]=True
        s.pbo=bo;s.pc=np.zeros((len(ids),3))
        for i in np.where(bo)[0]:
            hh,xx=H_[i],w[i,0];sg=1 if xx>0 else -1;ha=np.clip(hh,0,1);dz=(ha-hh)*.165;dx=sg*L_[i]-xx;k1=min(abs(hh),abs(hh-1))*.165
            if k1<abs(dx):s.pc[i]=(0,0,(0-hh if abs(hh)<abs(hh-1) else 1-hh)*.165)
            else:s.pc[i]=(dx,0,0)
        vatt(s.poche,'repos',w+s.pc);d_=np.where(bo,1.,0);vatt(s.poche,'bord',np.stack([0*d_,d_*0,0*d_],1),'FLOAT_COLOR');me.materials.append(s.mat);me.shade_smooth();m=s.poche.modifiers.new('ep','SOLIDIFY');m.thickness=.0035;m.offset=1.;m=s.poche.modifiers.new('s','SUBSURF');m.levels=0;m.render_levels=2
        s.capuche();s.maj()
    def capuche(s):
        from skimage.measure import marching_cubes
        import perso as Z
        C=s.cou;V_=lambda *a:np.array(a,np.float32);rx,ry=C['rx']+.021,C['ry']+.021;y0,z0=C['y']+.006,C['z']-.026;h=.0032;ax,P=Z.grille((-.19,y0-ry-.07,z0-.21),(.19,y0+ry+.17,z0+.10),h);a=np.linspace(0,2*np.pi,61);av=(1+np.cos(a))/2
        R=np.c_[rx*np.sin(a)*(1+.05*(1-av)),y0-ry*np.cos(a),z0+.022-.056*av**1.5].astype(np.float32);ra=.0095+.0085*(1-av)
        d=np.full(P[0].shape,9.,np.float32)
        for i in range(60):d=np.minimum(d,Z.cap(P,R[i],R[i+1],ra[i],ra[i+1]))
        # deuxième épaisseur, retombée dans le dos
        R2=np.c_[(rx+.030)*np.sin(a),y0+.012-(ry+.020)*np.cos(a),z0-.012-.052*av**1.3].astype(np.float32);d2=np.full(P[0].shape,9.,np.float32)
        for i in range(60):
            if av[i]<.42:d2=np.minimum(d2,Z.cap(P,R2[i],R2[i+1],.015*(1-.9*av[i]),.015*(1-.9*av[i+1])))
        sac=Z.ell(P,(0,y0+ry+.034,z0-.062),(.108,.036,.085));sac=Z.smin(sac,Z.cap(P,V_(0,y0+ry+.030,z0-.09),V_(0,y0+ry+.022,z0-.150),.034,.016),.05);d2=Z.smin(d2,sac,.045);d=Z.smin(d,d2,.007)
        pl=.0016*np.sin(P[0]*38+5*np.sin(P[2]*19+1.)+P[1]*22)+.0024*np.sin(P[2]*62-np.abs(P[0])*48+1.2*np.sin(P[0]*31+.7));d=d+pl*np.clip((P[1]-y0+.02)/.05,.25,1)
        o,v,n=Z.maillage('capuche',d,ax,h,s.mat);o.modifiers.clear();m=o.modifiers.new('l','SMOOTH');m.iterations=8;m.factor=.5;vatt(o,'repos',v);vatt(o,'bord',np.zeros((len(v),3)),'FLOAT_COLOR');s.cap=o;s.capR=(R,ra)
        s.cord=[];md=M.N('cordon');md.bsdf(Base_Color='#efe9df',Roughness=.8,Sheen_Weight=.3,Normal=md.bosse(md.math('SINE',md.math('MULTIPLY',md.n('SeparateXYZ',{'Vector':md.n('TexCoord',{},'UV')},0),900.)),.6,.0006));mt=M.simple('metal','#b9b4a8',.25,Metallic=1.)
        for c in(1,-1):
            cu=bpy.data.curves.new('cordon','CURVE');cu.dimensions='3D';cu.bevel_depth=.0031;cu.bevel_resolution=4;cu.use_fill_caps=True;sp=cu.splines.new('POLY');sp.points.add(39);cu.materials.append(md.m);q=bpy.data.objects.new('cordon',cu);bpy.context.collection.objects.link(q)
            cb=bpy.data.curves.new('embout','CURVE');cb.dimensions='3D';cb.bevel_depth=.0036;cb.bevel_resolution=4;cb.use_fill_caps=True;s2=cb.splines.new('POLY');s2.points.add(3);cb.materials.append(mt);q2=bpy.data.objects.new('embout',cb);bpy.context.collection.objects.link(q2);bpy.ops.mesh.primitive_torus_add(major_radius=.0052,minor_radius=.0015,major_segments=32,minor_segments=12);oe=bpy.context.object;oe.data.materials.append(mt);oe.data.shade_smooth();s.cord.append((c,q,q2,oe))
    def maj(s,balance=0.):
        dg=bpy.context.evaluated_depsgraph_get();o=s.o;mods=[m for m in o.modifiers if m.name in('ep','s')]
        for m in mods:m.show_viewport=False
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=e.to_mesh();n=len(me.vertices);v=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',v);nn=v.copy();me.vertices.foreach_get('normal',nn);e.to_mesh_clear();v=v.reshape(-1,3).astype(float);nn=nn.reshape(-1,3).astype(float)
        for m in mods:m.show_viewport=True
        s.v=v;w=v[s.pid]+nn[s.pid]*.0052+s.pc;s.poche.data.vertices.foreach_set('co',w.astype(np.float32).ravel());s.poche.data.update()
        A=s.p.A;b=A.pose.bones['spine01'];T=A.matrix_world@b.matrix@A.data.bones['spine01'].matrix_local.inverted();s.cap.matrix_world=T
        from mathutils import Vector,Matrix
        av=v[(nn[:,1]<.15)&(v[:,1]<s.cou['y'])];kd=cKDTree(av[:,[0,2]]);R,ra=s.capR
        for c,q,q2,oe in s.cord:
            i=np.argmin(np.abs(R[:,0]-c*.034)+(R[:,1]>s.cou['y'])*9);p0=np.array(T@Vector(R[i]+np.array([0,-ra[i]*.93,-ra[i]*.30])));L=.200 if c>0 else .188;z=np.linspace(p0[2],p0[2]-L,40);t=np.linspace(0,1,40);x=p0[0]+c*(.012*t+.004*np.sin(t*5))+balance*t*t;dd,j=kd.query(np.c_[x,z],k=6);y=(av[j,1]/(dd+.003)).sum(1)/(1/(dd+.003)).sum(1)-.0068;y=np.convolve(np.pad(y,5,'edge'),np.ones(11)/11,'valid');y=np.minimum(y,np.interp(t,[0,.10,.2],[p0[1],9,9])) if False else y;b_=np.clip(t/.16,0,1);b_=b_*b_*(3-2*b_);y=p0[1]*(1-b_)+np.minimum(y,p0[1]+.02)*b_
            Q=np.c_[x,y,z]
            for i_,a_ in enumerate(Q):q.data.splines[0].points[i_].co=(*a_,1)
            for i_,a_ in enumerate(Q[-1]+np.array([[0,0,.004],[0,0,-.002],[0,0,-.010],[0,0,-.016]])):q2.data.splines[0].points[i_].co=(*a_,1)
            oe.matrix_world=Matrix.Translation(Vector(p0+np.array([0,-.0008,0])))@Matrix.Rotation(math.radians(62),4,'X')
class Jean:
    def __init__(s,p,col='#27375c',**k):
        s.p=p;co=p.co;P=p.h;x=np.abs(co[:,0]);z=co[:,2];b=P['pelvis.L'][2]+.03;an=P['foot.L'][2];pg=np.array(P['wrist.L']);g=(z<b+.04)&(z>an-.03)&~(x>pg[0]-.12)
        off=lambda c:np.interp(c[:,2],[an,an+.12,P['lowerleg01.L'][2],b-.25,b],[.022,.018,.013,.009,.006]);o=s.o=coupe(p,'jean',g,off,8,1);coupe_plan(o,(0,0,an+.005),(0,0,-1),lambda c:c[2]<an+.15);v=coords(o);vatt(o,'repos',v);xv=np.abs(v[:,0]);lig=lambda a:np.exp(-(a/.0022)**2);vatt(o,'bord',np.stack([0*xv,lig(v[:,0])*(v[:,1]<.02)*(v[:,2]>b-.22),0*xv],1),'FLOAT_COLOR')
        a=o.modifiers.new('os','ARMATURE');a.object=p.A;t=bpy.data.textures.new('plis','CLOUDS');t.noise_scale=.07;m=o.modifiers.new('plis','DISPLACE');m.texture=t;m.strength=.010;m.mid_level=.5;m.texture_coords='LOCAL';o.data.materials.append(tissu('jean',col,'jean'));finition(o,p,.002,1,.003);s.cache=(z<b-.02)&(z>an+.05)&~(x>pg[0]-.12)
def collision(p):
    o=p.o;m=o.modifiers.new('col','COLLISION');o.collision.thickness_outer=.004;o.collision.thickness_inner=.02;o.collision.cloth_friction=12;o.collision.damping=.6
    # la collision doit voir le corps posé mais pas la version ultra-lissée
    while o.modifiers.find('col')>o.modifiers.find('os')+1:o.modifiers.move(o.modifiers.find('col'),o.modifiers.find('col')-1)
