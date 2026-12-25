import sys,math,numpy as np,bpy
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates
rng=np.random.default_rng(4)
V=lambda *a:np.array(a,np.float32)
# ---------- champs de distance
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def ssub(a,b,k):return -smin(-a,b,k)
def ell(P,c,r):
    q=[(P[i]-c[i])/r[i] for i in range(3)];k0=np.sqrt(sum(x*x for x in q))+1e-9
    k1=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)))+1e-9;return k0*(k0-1)/k1
def cap(P,a,b,ra,rb=None):
    rb=ra if rb is None else rb;d=b-a;L=float(d@d)+1e-12
    h=np.clip(sum((P[i]-a[i])*d[i] for i in range(3))/L,0,1)
    return np.sqrt(sum((P[i]-a[i]-h*d[i])**2 for i in range(3)))-(ra+(rb-ra)*h)
def chaine(P,pts,rs,k=.008):
    d=None
    for i in range(len(pts)-1):
        e=cap(P,pts[i],pts[i+1],rs[i],rs[i+1]);d=e if d is None else smin(d,e,k)
    return d
def grille(lo,hi,h):
    ax=[np.arange(lo[i],hi[i]+h,h,dtype=np.float32) for i in range(3)];return ax,np.meshgrid(*ax,indexing='ij')
def maillage(nom,D,ax,h,mat,coul=None,loc=(0,0,0)):
    v,f,n,_=marching_cubes(D,0,spacing=(h,)*3);v=v+np.array([a[0] for a in ax])
    m=bpy.data.meshes.new(nom);m.from_pydata(v.tolist(),[],f[:,::-1].tolist());m.update()
    if coul is not None:
        c=coul(v.astype(np.float32));at=m.color_attributes.new('Col','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
    m.shade_smooth();o=bpy.data.objects.new(nom,m);bpy.context.collection.objects.link(o);o.location=loc
    m.materials.append(mat);mo=o.modifiers.new('s','SMOOTH');mo.iterations=4;mo.factor=.5
    return o,v,n
# ---------- matières
def srgb(h):h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mat(nom,col,rough=.5,**k):
    m=bpy.data.materials.new(nom);m.use_nodes=True;b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*srgb(col),1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items():b.inputs[a].default_value=v
    return m,b,m.node_tree
def bosse(nt,b,ech,force,dist=.002,typ='ShaderNodeTexNoise',det=4,sc=None):
    t=nt.nodes.new(typ);t.inputs['Scale'].default_value=ech
    if typ=='ShaderNodeTexNoise':t.inputs['Detail'].default_value=det
    g=nt.nodes.new('ShaderNodeTexCoord');src=g.outputs['Object']
    if sc:
        mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;nt.links.new(src,mp.inputs[0]);src=mp.outputs[0]
    nt.links.new(src,t.inputs['Vector']);u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=force;u.inputs['Distance'].default_value=dist
    nt.links.new(t.outputs[0],u.inputs['Height'])
    old=b.inputs['Normal'].links
    if old:nt.links.new(old[0].from_socket,u.inputs['Normal'])
    nt.links.new(u.outputs[0],b.inputs['Normal'])
def peau():
    m,b,nt=mat('peau','#c98a62',.52,**{'Subsurface Weight':.18,'Subsurface Scale':.02,'Subsurface Radius':(1,.35,.2),'Specular IOR Level':.4,'Coat Weight':.0})
    a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';nt.links.new(a.outputs[0],b.inputs['Base Color']);bosse(nt,b,420,.10,.0006);return m
def tissu(nom,col):
    m,b,nt=mat(nom,col,.85,**{'Sheen Weight':.35,'Sheen Roughness':.4,'Specular IOR Level':.2});bosse(nt,b,11,.7,.022,det=2.5,sc=(1,1,.5));bosse(nt,b,700,.6,.0012);return m
PEAU,LEV,JOUE=srgb('#c4855c'),srgb('#a9543f'),srgb('#cd6f50')
# ---------- tête (repère : centre de la tête)
YE=V(.0525,-.086,.018);RE=.0385
def base_tete(P):
    d=ell(P,(0,.015,.045),(.128,.135,.128));d=smin(d,ell(P,(0,-.02,-.055),(.099,.1,.102)),.05)
    d=smin(d,ell(P,(0,-.074,-.122),(.036,.03,.028)),.04)
    ax=[np.abs(P[0]),P[1],P[2]]
    d=smin(d,ell(ax,(.056,-.07,-.042),(.044,.04,.036)),.035)
    d=smin(d,ell(ax,(.05,-.103,.066),(.04,.018,.014)),.025)
    return d,ax
def nez(P,ax,d):
    d=smin(d,cap(P,V(0,-.118,.022),V(0,-.141,-.026),.0075,.0115),.026);d=smin(d,ell(P,(0,-.150,-.031),(.0170,.0145,.0140)),.012)
    d=smin(d,ell(ax,(.0165,-.136,-.035),(.0105,.012,.0095)),.009);return ssub(d,ell(ax,(.0085,-.146,-.0475),(.0045,.0065,.005)),.004)
def tete(ouv=.6,sour=1.,m_peau=None,larg=1.):
    h=.0021;ax,P=grille((-.165,-.185,-.28),(.165,.17,.195),h);d,A=base_tete(P)
    # profondeur de la face pour poser les lèvres
    D0=d.copy()
    def yface(x,z):
        ix=(np.asarray(x)-ax[0][0])/h;iz=(np.asarray(z)-ax[2][0])/h;ys=np.arange(-.18,-.02,h/2)
        val=np.stack([map_coordinates(D0,[ix,np.full_like(ix,(y-ax[1][0])/h),iz],order=1) for y in ys]);return ys[np.argmax(val<0,axis=0)]
    d=nez(P,A,d)
    d=ssub(d,ell(A,YE,(RE*1.02,)*3),.010)
    # oreilles
    o=ell(A,(.130,.018,.0),(.013,.026,.036));o=ssub(o,ell(A,(.142,.010,.004),(.010,.015,.022)),.008);d=smin(d,o,.012)
    d=smin(d,cap(P,V(0,.018,-.09),V(0,.035,-.28),.054,.060),.03)
    # bouche
    w=(.040+.006*sour)*larg;zc=-.083
    zu=lambda x:zc+.004+(.004+.013*sour)*(x/w)**2-.0025*np.exp(-(x/.008)**2)
    e=.0015+.026*ouv;zl=lambda x:zu(x)-e*(1-np.clip(np.abs(x)/w,0,1)**2.4)
    X=np.linspace(-w,w,29);fin=lambda x:.35+.65*np.sqrt(np.clip(1-(x/w)**2,0,1))
    cu=np.c_[X,yface(X,zu(X))+.0015,zu(X)+.0035*fin(X)].astype(np.float32);cl=np.c_[X,yface(X,zl(X))+.0010,zl(X)-.0045*fin(X)].astype(np.float32)
    sl=[slice(None),slice(0,int((.02)/h)+60),slice(int((.28-.15)/h),int((.28-.04)/h))];Q=[p[tuple(sl)] for p in P];s=d[tuple(sl)]
    L=np.full(s.shape,9.,np.float32)
    for c,r in((cu,.0052),(cl,.0068)):
        for i in range(len(X)-1):L=np.minimum(L,cap(Q,c[i],c[i+1],r*fin(X[i]),r*fin(X[i+1])))
    s=smin(s,L,.006)
    cav=np.maximum(np.maximum(Q[2]-zu(Q[0]),zl(Q[0])-Q[2]),np.maximum(np.abs(Q[0])-w,Q[1]+.045));s=ssub(s,cav,.0025);d[tuple(sl)]=s
    kd=cKDTree(np.r_[cu,cl]);
    def coul(v):
        c=np.tile(PEAU,(len(v),1));avx=np.c_[np.abs(v[:,0]),v[:,1:]]
        j=np.exp(-(((avx-np.array([.072,-.09,-.045]))/np.array([.03,.05,.024]))**2).sum(1))*.55;c=c+(JOUE-c)*j[:,None]
        j=np.exp(-(((v-np.array([0,-.155,-.03]))/.02)**2).sum(1))*.35;c=c+(JOUE-c)*j[:,None]
        j=np.exp(-(((avx-np.array([.135,.01,0]))/.03)**2).sum(1))*.4;c=c+(JOUE-c)*j[:,None]
        q=kd.query(v)[0];j=np.clip((.0092-q)/.003,0,1)*(np.abs(v[:,0])<w+.002);c=c+(LEV-c)*j[:,None]*.85
        ded=(v[:,1]>yface(v[:,0],np.clip(v[:,2],-.2,.1))+.009)&(np.abs(v[:,0])<w)&(v[:,2]<zu(v[:,0])+.003)&(v[:,2]>zl(v[:,0])-.003)&(v[:,1]<-.03);c[ded]=srgb('#4a1418')
        return c
    ob,v,n=maillage('tete',d,ax,h,m_peau,coul)
    obs=[ob]
    # dents et langue
    if ouv>.12:
        Xd=np.linspace(-w*.93,w*.93,40);yd=yface(Xd,np.full_like(Xd,zc))+.0095+.004*(Xd/w)**2;hd=min(.0125,e*.62)
        vs=[];
        for x,y in zip(Xd,yd):
            top=zu(x)+.004;ba=zu(x)-hd*(1-.75*abs(x/w)**4);vs+=[(x,y,top),(x,y-.0008,(top+ba)/2),(x,y,ba),(x,y+.004,ba+.0006),(x,y+.006,top)]
        fs=[(i*5+k,i*5+k+1,i*5+k+6,i*5+k+5) for i in range(39) for k in range(4)]
        me=bpy.data.meshes.new('dents');me.from_pydata([tuple(map(float,q)) for q in vs],[],fs);me.shade_smooth();me.materials.append(MD);do=bpy.data.objects.new('dents',me);bpy.context.collection.objects.link(do);obs.append(do)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=(0,-.082,zu(0)-e*.98));t=bpy.context.object;t.scale=(w*.62,.026,.0095);t.data.shade_smooth();t.data.materials.append(ML);obs.append(t)
    return obs,v,n,yface,D0,ax,h
MD=ML=None
def matieres():
    global MD,ML
    MD=mat('dents','#f6f1e8',.18,**{'Coat Weight':.4})[0];ML=mat('langue','#b8505a',.35)[0]
# ---------- yeux
def oeil(cote,regard=(0,0),ouverture=.62,m_lid=None,iris='#5a3218'):
    m=bpy.data.materials.new('oeil');m.use_nodes=True;nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');b.inputs['Roughness'].default_value=.08;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02
    g=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(g.outputs['Object'],sp.inputs[0])
    r=nt.nodes.new('ShaderNodeValToRGB');cr=r.color_ramp;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-RE;mr.inputs['From Max'].default_value=0;nt.links.new(sp.outputs[1],mr.inputs[0]);nt.links.new(mr.outputs[0],r.inputs[0])
    # position le long de l'axe : 0 = centre de la pupille
    st=[(0,'#050304'),(.045,'#050304'),(.055,iris),(.13,'#8a5128'),(.175,iris),(.20,'#1c0e08'),(.222,'#f3efe9'),(1,'#efe6de')]
    while len(cr.elements)<len(st):cr.elements.new(.5)
    for e,(p,c) in zip(cr.elements,st):e.position=p;e.color=(*srgb(c),1)
    nt.links.new(r.outputs[0],b.inputs['Base Color'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=RE);o=bpy.context.object;o.data.shade_smooth();o.data.materials.append(m)
    o.location=(cote*YE[0],YE[1],YE[2]);o.rotation_euler=(regard[1],0,regard[0]);obs=[o]
    def paupiere(e0,e1,R,sens):
        vs=[];fs=[];N,M=44,14
        for j in range(M+1):
            for i in range(N+1):
                a=math.radians(-98+196*i/N);t=e0+(e1-e0)*j/M;t=t*(1 if j else (1-.55*(abs(a)/1.71)**2.2)) if True else t
                p=math.radians(t);vs.append((R*math.sin(a)*math.cos(p*.0+p)if False else R*math.sin(a)*math.cos(p),-R*math.cos(a)*math.cos(p),R*math.sin(p)))
        for j in range(M):
            for i in range(N):q=j*(N+1)+i;fs.append((q,q+1,q+N+2,q+N+1))
        me=bpy.data.meshes.new('pau');me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(m_lid);u=bpy.data.objects.new('pau',me);bpy.context.collection.objects.link(u);u.location=o.location
        at=me.color_attributes.new('Col','FLOAT_COLOR','POINT');c=PEAU*.93;at.data.foreach_set('color',np.tile([*c,1],(len(vs),1)).astype(np.float32).ravel())
        s=u.modifiers.new('e','SOLIDIFY');s.thickness=.0032;s.offset=1;z=u.modifiers.new('b','BEVEL');z.width=.0012;z.segments=3;obs.append(u);return u,vs[:N+1]
    haut=-30+ouverture*92;bas=-36-12*ouverture
    u,bd=paupiere(haut,96,RE*1.012,1);paupiere(max(-60,min(bas,haut-3)),-96,RE*1.012,-1)
    # cils : bord sombre
    cu=bpy.data.curves.new('cil','CURVE');cu.dimensions='3D';cu.bevel_depth=.0017;cu.materials.append(MCIL);sp=cu.splines.new('POLY');pts=bd[5:-5];sp.points.add(len(pts)-1)
    for i,p in enumerate(pts):q=np.array(p)*1.075;sp.points[i].co=(*map(float,q),1);sp.points[i].radius=.45+.9*math.sin(math.pi*i/(len(pts)-1))
    k=bpy.data.objects.new('cil',cu);bpy.context.collection.objects.link(k);k.location=o.location;obs.append(k);return obs
MCIL=None
# ---------- cheveux
def meches(nom,pts,rad,m):
    n,k=pts.shape[:2];h=bpy.data.hair_curves.new(nom);h.add_curves([k]*n);h.points.foreach_set('position',pts.astype(np.float32).ravel())
    h.points.foreach_set('radius',np.tile(rad,n).astype(np.float32));h.materials.append(m);o=bpy.data.objects.new(nom,h);bpy.context.collection.objects.link(o);return o
def racine_ok(v):
    x,y,z=np.abs(v[:,0]),v[:,1],v[:,2]
    lim=np.where(y<-.02,.098-.35*np.clip(x-.055,0,.07)-.012*np.cos(x*60),.0)
    av=(y<-.02)&(z>lim)&((y>-.075)|(z>.092));tempe=(y>=-.075)&(y<.0)&(x>.095)&(z>.005)
    ar=(y>=.0)&(z>np.where(y>.045,-.075,.030));return av|tempe|ar
def cheveux(v,n,m,N=42000):
    ok=racine_ok(v)&(np.linalg.norm(v-np.array([0,.015,.03]),axis=1)>.09);iv=np.where(ok)[0];r=v[rng.choice(iv,N)]+rng.normal(0,.0011,(N,3))
    kd=cKDTree(v[iv]);nr=n[iv][kd.query(r)[1]];nr/=np.linalg.norm(nr,axis=1)[:,None];c=np.array([0,.015,.03]);nr=np.where(((r-c)*nr).sum(1)[:,None]<0,-nr,nr)
    G=620;gi=rng.choice(N,G,replace=False);gk=cKDTree(r[gi]);_,g=gk.query(r)
    haut=np.clip((r[:,2]-.03)/.12,0,1);L=(.010+.024*haut)*(.75+.5*rng.random(G)[g])
    peigne=np.c_[np.sign(r[:,0]+.03)*.35*np.ones(N),np.where(r[:,1]<.02,-.75,.35),np.where(haut>.5,.15,-.7)]
    dg=(nr*.75+peigne*.75);dg=dg[gi][g]*.8+dg*.2+rng.normal(0,.06,(N,3));dg/=np.linalg.norm(dg,axis=1)[:,None]
    ph=rng.random(G)[g]*6.28;K=9;t=np.linspace(0,1,K)[None,:,None];side=np.cross(dg,nr);side/=np.linalg.norm(side,axis=1)[:,None]+1e-6
    gr=r[gi][g];rr=r[:,None]*(1-.62*t)+(gr[:,None]*.62*t)+0
    p=rr+dg[:,None]*L[:,None,None]*t+nr[:,None]*(L*.55)[:,None,None]*np.sin(t*2.2)*.8
    amp=(.0085*haut+.0015)[:,None,None]*t;p=p+side[:,None]*amp*np.sin(t*5.5+ph[:,None,None])+nr[:,None]*amp*np.cos(t*5.5+ph[:,None,None])
    p=p+rng.normal(0,.0005,p.shape)*t
    return meches('cheveux',p,np.linspace(.00055,.00018,K),m)
def sourcils(yface,m,inq=0.,lev=0.):
    P=[]
    for c in(-1,1):
        n=1300;s=rng.random(n);x=.020+.062*s;arc=.012*np.sin(np.pi*np.clip(s*.8+.1,0,1));ep=.0062*(1-.65*s**1.6)
        z=.068+lev+arc-.006*s+inq*(.016*(1-s)-.008*s)+rng.uniform(-1,1,n)*ep;y=yface(c*x,z)-.0005
        d=np.c_[c*(.9+0*s),0*s+.12*s,.55*(1-s)-.35*s]+rng.normal(0,.12,(n,3));t=np.linspace(0,1,5)[None,:,None];b=np.c_[c*x,y,z]
        q=b[:,None]+d[:,None]*.0125*t;q[:,:,1]=np.minimum(q[:,:,1],b[:,1][:,None])-.0045*np.sin(t[:,:,0]*2.6);P.append(q)
    return meches('sourcils',np.concatenate(P),np.linspace(.0007,.0002,5),m)
# ---------- corps
def corps(ms):
    h=.0042;ax,P=grille((-.36,-.19,.74),(.36,.26,1.47),h);A=[np.abs(P[0]),P[1],P[2]]
    d=ell(P,(0,.03,1.19),(.178,.122,.17));d=smin(d,ell(P,(0,.022,1.0),(.178,.132,.22)),.09)
    d=smin(d,cap(A,V(.05,.035,1.325),V(.16,.035,1.285),.058,.060),.06)
    d=np.maximum(d,.845-P[2]) if True else d
    # bord-côte du bas
    q=np.sqrt((P[0]/.163)**2+((P[1]-.022)/.118)**2);b=np.maximum(np.abs(q-1)*.13-.012,np.abs(P[2]-.848)-.030);cot=.0016*np.sin(np.arctan2(P[1]-.022,P[0]*.75)*70);d=smin(d,b+cot,.012)
    # plis
    pl=.0075*np.sin(P[2]*62+P[0]*24+3*np.sin(P[0]*13))*np.exp(-((P[2]-.965)/.05)**2)+.0055*np.sin((A[0]*.8-P[2])*70)*np.exp(-(((A[0]-.15)/.05)**2+((P[2]-1.19)/.09)**2));d=d+pl
    # poche
    zz=np.clip((P[2]-.90)/.13,0,1);lar=.118-.045*np.clip((zz-.35)/.65,0,1);po=np.maximum(np.abs(P[0])-lar,np.abs(P[2]-.965)-.065);d=np.where(P[1]<0,d-.0065*np.clip(-po/.004,0,1),d)
    # capuche
    a=np.linspace(0,2*np.pi,37);R=np.c_[.092*np.sin(a),.040-.098*np.cos(a),1.372-.040*np.cos(a)-.006*np.cos(2*a)].astype(np.float32);ra=.026+.017*(1-np.cos(a))/2
    H=np.full(d.shape,9.,np.float32)
    for i in range(36):H=np.minimum(H,cap(P,R[i],R[i+1],ra[i],ra[i+1]))
    H=smin(H,ell(P,(0,.145,1.33),(.115,.062,.085)),.05);d=smin(d,H,.010);d=ssub(d,cap(P,V(0,.03,1.30),V(0,.03,1.6),.062,.066),.008)
    o,v,n=maillage('sweat',d,ax,h,ms)
    # cordons
    md=mat('cordon','#f4efe6',.7)[0]
    for c in(-1,1):
        zs=np.linspace(1.338,1.165,26);xs=c*(.034+.006*np.sin((zs-1.1)*18));ys=[]
        for x,z in zip(xs,zs):
            i=int(round((x-ax[0][0])/h));k=int(round((z-ax[2][0])/h));ys.append(ax[1][np.argmax(d[i,:,k]<0)]-.004)
        ys=np.convolve(np.pad(ys,3,'edge'),np.ones(7)/7,'valid');cu=bpy.data.curves.new('cordon','CURVE');cu.dimensions='3D';cu.bevel_depth=.0042;cu.bevel_resolution=4;cu.use_fill_caps=True;s=cu.splines.new('NURBS');s.points.add(25)
        for i in range(26):s.points[i].co=(xs[i],ys[i],zs[i],1);s.points[i].radius=1 if i<22 else 1.35
        s.use_endpoint_u=True;cu.materials.append(md);bpy.context.collection.objects.link(bpy.data.objects.new('cordon',cu))
def nu(v):return v/np.linalg.norm(v)
def poignet(P,a,b,r):  # bord-côte
    ax=nu(b-a);d=cap(P,a,b,r,r*.97);u=nu(np.cross(ax,V(0,1,.1)));w=np.cross(ax,u);an=np.arctan2(sum((P[i]-a[i])*w[i] for i in range(3)),sum((P[i]-a[i])*u[i] for i in range(3)));return d+.0014*np.sin(an*26)
AR=[]
def bras(ep,co,po,ms,mp,main,f,u,n):
    pts=np.array([ep,co,po]);h=.0036;ax,P=grille(pts.min(0)-.085,pts.max(0)+.085,h)
    d=smin(cap(P,ep,co,.060,.053),cap(P,co,po,.054,.044),.022)
    t=sum((P[i]-co[i])*nu(po-ep)[i] for i in range(3));d=d+.0052*np.sin(t*115)*np.exp(-(t/.075)**2)
    t2=sum((P[i]-po[i])*nu(po-co)[i] for i in range(3));d=d-.0062*np.sin(t2*95+1)*np.exp(-((t2+.045)/.035)**2)
    di=nu(po-co);d=smin(d,poignet(P,po,po+di*.028,.0375),.007);o1=maillage('manche',d,ax,h,ms)[0]
    # main
    w=po+di*.040;h=.0019;F=lambda a,b,c:w+f*a+u*b+n*c
    ax,P=grille(w-.135,w+.135,h);L=[sum((P[i]-w[i])*e[i] for i in range(3)) for e in(f,u,n)]
    q=[np.abs(L[0]-.052)-.024,np.abs(L[1]-.001)-.026,np.abs(L[2]-.002)-.004];d=np.sqrt(sum(np.maximum(x,0)**2 for x in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-.0165
    d=smin(d,cap(P,F(-.05,0,0),F(.03,0,0),.0265,.025),.022);on=[]
    for i in range(4):
        b=.0315-i*.0212;r=[.0118,.0122,.0118,.0104][i];k=[1,1.06,1.0,.86][i]
        if main=='pouce':c=[F(.080,b,-.004),F(.091,b,.030*k),F(.058,b,.0445*k),F(.040,b,.026)]
        else:c=[F(.078,b,0),F(.078+.034*k,b*1.03,.010),F(.078+.054*k,b*1.0,.027),F(.078+.062*k,b*.98,.045)]
        e=chaine(P,np.array(c,np.float32),[r,r,r*.97,r*.88],.006);d=smin(d,e,.0065 if main!='pouce' else .0035)
    if main=='pouce':c=[F(.018,.018,.012),F(.038,.048,.018),F(.043,.084,.015),F(.034,.114,.008)]
    else:c=[F(.015,.020,.012),F(.040,.044,.022),F(.066,.050,.030),F(.086,.046,.036)]
    d=smin(d,chaine(P,np.array(c,np.float32),[.018,.0150,.0132,.0112],.012),.012);bout=c[3]
    def coul(v):
        c=np.tile(PEAU,(len(v),1));j=np.exp(-(np.linalg.norm(v-bout,axis=1)/.022)**2)*.4;c=c+(JOUE-c)*j[:,None];return c
    return [o1,maillage('main',d,ax,h,mp,coul)[0]]
def personnage(ouv=.6,sour=1.,regard=(0,0),paup=.62,inq=0.,lev=0.,geste='pouce',tourne=(0,0,0)):
    global MCIL
    matieres();MCIL=mat('cil','#140c0a',.5)[0];mp=peau();ms=tissu('sweat','#ea6a0c')
    mh=bpy.data.materials.new('chev');mh.use_nodes=True;nt=mh.node_tree;nt.nodes.clear();ou=nt.nodes.new('ShaderNodeOutputMaterial');hb=nt.nodes.new('ShaderNodeBsdfHairPrincipled');hb.parametrization='COLOR';hb.inputs['Color'].default_value=(.030,.017,.012,1);hb.inputs['Roughness'].default_value=.38;hb.inputs['Radial Roughness'].default_value=.4;nt.links.new(hb.outputs[0],ou.inputs[0])
    obs,v,n,yf,_,_,_=tete(ouv,sour,mp)
    # cuir chevelu sombre
    me=obs[0].data;at=me.color_attributes['Col'];c=np.zeros(len(v)*4,np.float32);at.data.foreach_get('color',c);c=c.reshape(-1,4);k=racine_ok(v)&(np.linalg.norm(v-np.array([0,.015,.03]),axis=1)>.09);c[k,:3]=srgb('#24140e');at.data.foreach_set('color',c.ravel())
    for s in(-1,1):obs+=oeil(s,regard,paup,mp)
    obs+=[cheveux(v,n,mh),sourcils(yf,mh,inq,lev)]
    e=bpy.data.objects.new('TETE',None);bpy.context.collection.objects.link(e)
    for o in obs:o.parent=e
    e.location=(0,0,1.575);e.rotation_euler=tourne
    corps(ms)
    f=nu(V(.05,-.64,.40));fm=nu(V(-.12,-.9,.16));
    if geste=='pouce':
        ep,co=V(.185,.035,1.275),V(.262,.055,1.055);po=co+f*.175;u=nu(V(.06,0,1)-fm*float(V(.06,0,1)@fm));nn=nu(np.cross(fm,u));nn=-nn if nn[0]>0 else nn;AR.extend(bras(ep,co,po,ms,mp,'pouce',fm,u,nn))
    else:bras(V(.185,.035,1.275),V(.236,.05,1.05),V(.238,.005,.865),ms,mp,'repos',nu(V(0,-.12,-1)),nu(V(0,-1,.12)),V(-1,0,0))
    bras(V(-.185,.035,1.275),V(-.236,.05,1.05),V(-.238,.005,.865),ms,mp,'repos',nu(V(0,-.12,-1)),nu(V(0,-1,.12)),V(1,0,0))
    mj=tissu('jean','#26365c')
    h=.006;ax,P=grille((-.2,-.16,.3),(.2,.2,.88),h);A=[np.abs(P[0]),P[1],P[2]];d=smin(ell(P,(0,.022,.80),(.155,.112,.12)),cap(A,V(.078,.025,.76),V(.088,.03,.2),.078,.062),.03);maillage('jean',d,ax,h,mj)
