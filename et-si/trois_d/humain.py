"""Humain anatomique : maillage MakeHuman/MPFB2 (CC0), mimiques Face Units (CC0), squelette. Unités : mètres, x droite de l'image, -y vers la caméra, z haut."""
import json,gzip,math,os,numpy as np,bpy
from mathutils import Vector,Matrix,Quaternion
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'don');MP=D+'/mpfb2'
def lire_cible(p):
    o=(gzip.open(p,'rt') if p.endswith('.gz') else open(p));i=[];v=[]
    for l in o:
        s=l.split()
        if len(s)==4 and not l.startswith('#'):i.append(int(s[0]));v.append(tuple(map(float,s[1:])))
    return np.array(i,int),np.array(v,float).reshape(-1,3)
def lire_obj():
    v=[];t=[];f=[];g='';G=[]
    for l in open(MP+'/3dobjs/base.obj'):
        s=l.split()
        if not s:continue
        if s[0]=='v':v.append(tuple(map(float,s[1:4])))
        elif s[0]=='vt':t.append(tuple(map(float,s[1:3])))
        elif s[0]=='g':g=s[1]
        elif s[0]=='f':f.append([tuple(int(k) for k in c.split('/')[:2]) for c in s[1:]]);G.append(g)
    return np.array(v),np.array(t),f,G
MIR=None
def macro(V,genre,age,ethnie,muscle=.5,poids=.5,taille=0.,prop=.6):
    """age : 'child','young','old' ou mélange {..}. ethnie : poids caucasian/african/asian."""
    M=MP+'/targets/macrodetails/';ages=age if isinstance(age,dict) else {age:1.}
    gs=genre if isinstance(genre,dict) else {genre:1.}
    def add(p,w):
        if w<=0:return
        if os.path.exists(p):i,d=lire_cible(p);V[i]+=d*w
        else:print('absent',p)
    mu={'minmuscle':max(0,1-2*muscle),'averagemuscle':1-abs(2*muscle-1),'maxmuscle':max(0,2*muscle-1)};po={'minweight':max(0,1-2*poids),'averageweight':1-abs(2*poids-1),'maxweight':max(0,2*poids-1)}
    for g,wg in gs.items():
        for a,wa in ages.items():
            for e,we in ethnie.items():add(f'{M}{e}-{g}-{a}.target.gz',wg*wa*we)
            for m,wm in mu.items():
                for p,wp in po.items():
                    w=wg*wa*wm*wp;add(f'{M}universal-{g}-{a}-{m}-{p}.target.gz',w)
                    if taille:add(f'{M}height/{g}-{a}-{m}-{p}-{"max" if taille>0 else "min"}height.target.gz',w*abs(taille))
                    if prop:add(f'{M}proportions/{g}-{a}-{m}-{p}-{"ideal" if prop>0 else "uncommon"}proportions.target.gz',w*abs(prop))
def detail(V,noms):
    """noms : {'nose/nose-hump-decr':.3, 'eyes/*-eye-scale-incr':.2} ; l'étoile applique gauche et droite avec la même valeur."""
    for n,w in noms.items():
        for k in((n.replace('*','l'),n.replace('*','r')) if '*' in n else (n,)):
            i,d=lire_cible(f'{MP}/targets/{k}.target.gz');V[i]+=d*w
def symetrise(V):
    """force x -> -x exact entre points miroirs"""
    from scipy.spatial import cKDTree
    B=np.array(lire_obj()[0]);d,j=cKDTree(B).query(B*np.array([-1,1,1]));ok=d<2e-3;M=V[j]*np.array([-1,1,1]);avant=np.abs(V-M)[ok].max();V[ok]=(V[ok]+M[ok])/2;return avant,(~ok).sum(),j,ok
def bl(v):v=np.asarray(v);return np.stack([v[...,0],-v[...,2],v[...,1]],-1)*.1
FU=sorted(f[:-7] for f in os.listdir(D+'/faceunits01/targets/faceunits'))
def creer(nom,macros,details,garder=('body','helper-l-eye','helper-r-eye','helper-upper-teeth','helper-lower-teeth','helper-tongue','helper-l-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-1','helper-r-eyelashes-2')):
    V,T,F,G=lire_obj();macro(V,**macros);detail(V,details);asy=symetrise(V);sol=V[13606:14598,1].min() if False else V[:13380,1].min();V[:,1]-=sol
    # lisse le torse (caché sous les vêtements)
    f4=[[c[0]-1 for c in q] for q,g in zip(F,G) if g=='body'];E=np.array([(q[i],q[(i+1)%len(q)]) for q in f4 for i in range(len(q))]);nb=np.bincount(E.ravel(),minlength=len(V))[:,None]+1e-9;y0_=V[:13380,1].min();zz=(V[:,1]-y0_)/(V[:13380,1].max()-y0_);mk=((zz>.63)&(zz<.79)&(np.abs(V[:,0])<1.62)&(V[:,2]>.35)&(np.arange(len(V))<13380))[:,None]
    for _ in range(500):
        a=np.zeros_like(V);np.add.at(a,E[:,0],V[E[:,1]]);np.add.at(a,E[:,1],V[E[:,0]]);V=np.where(mk,.5*V+.5*a/nb,V)
    # pointes de la poitrine : remplacées par la surface moyenne autour (sinon elles marquent le tissu)
    cn=V[8452].copy();H_=V[:13380,1].max();cd=np.where((np.arange(len(V))<13380)&(np.abs(V[:,0])<.12)&(V[:,2]>.2)&(V[:,1]>.52*H_)&(V[:,1]<.66*H_))[0];nb_=[(np.abs(V[cd,1]-V[j,1])<.12).sum() for j in cd];nv=V[cd[int(np.argmax(nb_))]].copy()
    for q in(np.array([cn[0],cn[1]]),np.array([-cn[0],cn[1]]),np.array([0.,nv[1]])):
        q=np.array(q);b_=np.arange(len(V))<13380;dd=np.hypot(V[:,0]-q[0],V[:,1]-q[1]);z_=b_&(V[:,2]>.15)&(dd<.75);an_=z_&(dd>.30);X=lambda m:np.c_[np.ones(m.sum()),V[m,0]-q[0],V[m,1]-q[1],(V[m,0]-q[0])**2,(V[m,1]-q[1])**2,(V[m,0]-q[0])*(V[m,1]-q[1])];kk=np.linalg.lstsq(X(an_),V[an_,2],rcond=None)[0];w_=np.clip((.55-dd[z_])/.22,0,1);w_=w_*w_*(3-2*w_);V[z_,2]=V[z_,2]*(1-w_)+(X(z_)@kk)*w_
    co=bl(V);me=bpy.data.meshes.new(nom);idx=[k for k,g in enumerate(G) if g in garder]
    fs=[[c[0]-1 for c in F[k]] for k in idx];me.from_pydata(co.tolist(),[],fs);uv=me.uv_layers.new(name='UV');uv.data.foreach_set('uv',np.array([T[c[1]-1] for k in idx for c in F[k]],np.float32).ravel())
    noms=sorted(set(garder));mats={n:i for i,n in enumerate(garder)};me.polygons.foreach_set('material_index',np.array([mats[G[k]] for k in idx],np.int32));me.shade_smooth()
    o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);o['groupes']=list(garder)
    o.shape_key_add(name='Base',from_mix=False);dec=np.array([sol*0,0,0])
    DM={}
    for n in FU:q=np.zeros_like(co);i,d=lire_cible(f'{D}/faceunits01/targets/faceunits/{n}.target');q[i]=bl(d);DM[n]=q
    mj,mok=asy[2],asy[3];mir=lambda q:np.where(mok[:,None],q[mj]*np.array([-1,1,1]),q)
    for n in FU:
        # mimiques exactement symétriques : moyenne avec le miroir (droite <-> gauche)
        if n in('jawLeft','jawRight','mouthLeft','mouthRight'):continue
        p=n[:-4]+'Right' if n.endswith('Left') else n
        if n.endswith('Right'):continue
        q=(DM[n]+mir(DM[p]))/2;DM[n]=q
        DM[p]=mir(q) if p!=n else q
    for n in FU:
        k=o.shape_key_add(name=n,from_mix=False);c=co+DM[n];k.data.foreach_set('co',c.astype(np.float32).ravel());k.slider_max=1.5;k.value=0
    return o,co,V,asy
def squelette(o,co):
    R=json.load(open(MP+'/rigs/standard/rig.default.json'));W=json.load(open(MP+'/rigs/standard/weights.default.json'))['weights'];gr=json.load(open(MP+'/mesh_metadata/basemesh_vertex_groups.json'))
    def pt(h):
        if h['strategy']=='CUBE':a,b=gr[h['cube_name']][0];return co[a:b+1].mean(0)
        if h['strategy']=='MEAN':return co[h['vertex_indices']].mean(0)
        if h['strategy']=='VERTEX':return co[h['vertex_index']]
        raise SystemExit(h)
    a=bpy.data.armatures.new(o.name+'_os');A=bpy.data.objects.new(o.name+'_os',a);bpy.context.collection.objects.link(A);bpy.context.view_layer.objects.active=A;bpy.ops.object.mode_set(mode='EDIT')
    for n,b in R.items():e=a.edit_bones.new(n);e.head=pt(b['head']);e.tail=pt(b['tail']);e.roll=b['roll']
    for n,b in R.items():
        if b['parent']:a.edit_bones[n].parent=a.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT')
    for n,l in W.items():
        if n not in R:continue
        g=o.vertex_groups.new(name=n)
        for i,w in l:g.add([i],w,'REPLACE')
    m=o.modifiers.new('os','ARMATURE');m.object=A;o.parent=A;return A
def tourne(A,os_,axe,deg):
    """tourne un os autour d'un axe exprimé dans le repère du monde (à partir de sa pose actuelle)"""
    bpy.context.view_layer.update();p=A.pose.bones[os_];M=p.matrix.copy();h=M.translation.copy();r=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,Vector(axe))@Matrix.Translation(-h);p.matrix=r@M;bpy.context.view_layer.update()
def mimique(o,**k):
    for n,v in k.items():
        for m in((n+'Left',n+'Right') if n+'Left' in o.data.shape_keys.key_blocks else (n,)):o.data.shape_keys.key_blocks[m].value=v
