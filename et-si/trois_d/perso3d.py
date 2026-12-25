import bpy,math,numpy as np
from mathutils import Matrix,Vector
from scipy.spatial import cKDTree
import humain as H,noeuds as M,poils as Q
from poils import u
OG,OD=(14598,14670),(14670,14742)
HAUT=[14763,14762,14761,14760,14743,14742,14744,14745,14746,14747];BAS=[14759,14758,14757,14756,14755,14754,14753,14752,14751]
def interp(P,n):
    P=np.asarray(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=np.linspace(0,d[-1],n);return np.stack([np.interp(t,d,P[:,i]) for i in range(3)],1)
def coller(ev,P):
    """triangle de peau le plus proche + coordonnées"""
    v,t,k,nn=ev;ok=np.where(k==0)[0];c=v[t[ok]].mean(1);_,j=cKDTree(c).query(P,k=12);best=np.full(len(P),1e9);T=np.zeros(len(P),int);B=np.zeros((len(P),3))
    for q in range(12):
        tr=ok[j[:,q]];a,b,d=v[t[tr,0]],v[t[tr,1]],v[t[tr,2]];e0,e1,e2=b-a,d-a,P-a;d00=(e0*e0).sum(1);d01=(e0*e1).sum(1);d11=(e1*e1).sum(1);d20=(e2*e0).sum(1);d21=(e2*e1).sum(1);den=d00*d11-d01**2+1e-20
        y=(d11*d20-d01*d21)/den;z=(d00*d21-d01*d20)/den;ba=np.clip(np.stack([1-y-z,y,z],1),0,1);ba/=ba.sum(1,keepdims=True);p=(np.stack([a,b,d],1)*ba[:,:,None]).sum(1);r=np.linalg.norm(p-P,axis=1);m=r<best;best[m]=r[m];T[m]=tr[m];B[m]=ba[m]
    return T,B
class Perso:
    def __init__(s,nom,f,leger=1.):
        s.nom=nom;s.f=f;s.rng=np.random.default_rng(f.get('graine',7));s.leger=leger;s.o,s.co,_,s.asy=H.creer(nom,f['macros'],f['details'],('body','helper-tongue'));co=s.co
        s.yz=co[OG[0]:OG[1]].mean(0);s.cg=(co[OG[0]:OG[1]].max(0)+co[OG[0]:OG[1]].min(0))/2;s.re=np.ptp(co[OG[0]:OG[1],0])/2;s.cg[1]=co[OG[0]:OG[1],1].min()+s.re
        s.sommet=co[:13380,2].max();s.menton=s._menton();s.zones();s.A=H.squelette(s.o,co);s.h={b.name:np.array(b.head_local) for b in s.A.data.bones}
        mb=M.peau(**f['peau']);inv=M.simple('inv','#000000')
        for g in s.o['groupes']:s.o.data.materials.append(mb if g=='body' else M.simple('langue','#a8494c',.32,Subsurface_Weight=.4,Subsurface_Scale=.003) if g=='helper-tongue' else inv)
        # on retire dents, yeux et cils simplifiés : remplacés plus bas
        m=s.o.modifiers.new('s','SUBSURF');m.render_levels=2;m.levels=2;s.o.modifiers.move(1,1)
        s.ev=Q.evalue(s.o);s.yeux();s.dents();s.P=[]
        s.cils();s.sourcils();s.cheveux()
        if f.get('barbe'):s.barbe()
        s.duvet()
    def _menton(s):
        c=s.co[:13380];m=(np.abs(c[:,0])<.004)&(c[:,1]<s.cg[1]);return c[m&(c[:,2]>s.cg[2]-.16)&(c[:,1]<s.cg[1]+.01)]
    def garde_faces(s):
        me=s.o.data;g=list(s.o['groupes']);ok={g.index('body'),g.index('helper-tongue')}
        import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.delete(b,geom=[f for f in b.faces if f.material_index not in ok],context='FACES_ONLY');b.to_mesh(me);b.free()
    def zones(s):
        """couleurs par sommet : rouge = joues/nez/oreilles/articulations, vert = cernes, bleu = barbe ; + position de repos"""
        c=s.co;n=len(c);e=s.cg;x=np.abs(c[:,0]);y=c[:,1];z=c[:,2]-e[2];R=np.zeros(n);g=lambda *a:np.exp(-(((x-a[0])/a[1])**2+((z-a[2])/a[3])**2))*(y<e[1]+.045)
        nez=s.co[:13380][(np.abs(c[:13380,0])<.012)&(np.abs(z[:13380]+.035)<.03)];s.nez=nez[nez[:,1].argmin()];zn=s.nez[2]-e[2]
        R=np.maximum(.42*g(.042,.022,zn+.006,.020),.45*g(.0,.014,zn+.002,.012));or_=np.exp(-((x-.078)/.016)**2-((z+.012)/.035)**2)*(y>e[1]+.03);R=np.maximum(R,.55*or_)
        R=np.maximum(R,.35*g(0,.02,-.112,.014));J=H.json.load(open(H.MP+'/mesh_metadata/basemesh_vertex_groups.json'))
        for d in range(1,6):
            for k in(2,3):
                for l in 'lr':
                    a,b=J[f'joint-{l}-finger-{d}-{k}'][0];p=c[a:b+1].mean(0);R=np.maximum(R,.55*np.exp(-(((c-p)**2).sum(1))/.011**2))
        # mains : distance signée à l'articulation la plus proche, le long du doigt (plis de peau)
        DJ=np.full(n,9.);MA=np.zeros(n);jp=lambda l,d,k:c[J[f'joint-{l}-finger-{d}-{k}'][0][0]:J[f'joint-{l}-finger-{d}-{k}'][0][1]+1].mean(0)
        for l in 'lr':
            for d in range(1,6):
                pts=[jp(l,d,k) for k in(1,2,3,4)];best=np.full(n,9.)
                for k in(0,1,2):
                    a_,b_=pts[k],pts[k+1];ax_=(b_-a_)/np.linalg.norm(b_-a_)
                    for q_ in((a_,b_) if k<2 else (a_,)):
                        u_=(c-q_)@ax_;pr=np.linalg.norm(c-q_-u_[:,None]*ax_,axis=1);ok=(pr<.016)&(np.abs(u_)<np.abs(best));best=np.where(ok,u_,best)
                ne=np.abs(best)<np.abs(DJ);DJ=np.where(ne,best,DJ)
            w_=c[J[f'joint-{l}-hand'][0][0]:J[f'joint-{l}-hand'][0][1]+1].mean(0);m_=jp(l,3,1);t_=(c-w_)@(m_-w_)/((m_-w_)@(m_-w_));MA=np.maximum(MA,np.clip((t_+.05)/.2,0,1)*(np.linalg.norm(c-m_,axis=1)<.16))
        # creux (narines, conduit de l'oreille) : part du ciel cachée autour de chaque point
        from mathutils.bvhtree import BVHTree
        me_=s.o.data;bv=BVHTree.FromPolygons([tuple(q) for q in c],[tuple(f_.vertices) for f_ in me_.polygons if f_.material_index==0]);CR=np.zeros(n);me_.update();no=np.zeros(n*3,np.float32);me_.vertices.foreach_get('normal',no);no=no.reshape(-1,3)
        pres=np.where((np.arange(n)<13380)&(((np.linalg.norm(c-(s.nez+np.array([0,.014,-.004])),axis=1)<.030))|((x>.060)&(np.abs(z+.01)<.04)&(y>e[1]+.03)&(y<e[1]+.12))))[0];g_=np.random.default_rng(1).normal(size=(48,3));g_/=np.linalg.norm(g_,axis=1,keepdims=True)
        for i in pres:
            d_=np.where((g_@no[i])[:,None]<0,-g_,g_);o_=c[i]+no[i]*.0004;CR[i]=np.mean([bv.ray_cast(Vector(o_),Vector(q_),.03)[0] is not None for q_ in d_])
        CR=.5*(CR+CR[s.mir]) if hasattr(s,'mir') else CR;s.creux=np.clip((CR-.62)/.30,0,1)
        s.plis=np.stack([MA,np.clip(DJ/.02,-1,1)*.5+.5,s.creux,np.ones(n)],1)
        C=np.exp(-(((x-e[0]+.004)/.020)**2+((z+.0165)/.0075)**2))*(y<e[1]+.02);C=np.maximum(C,.5*np.exp(-(((x-e[0])/.02)**2+((z-.013)/.007)**2))*(y<e[1]+.02))
        bz=np.interp(x,[0,.02,.045,.062,.072],[zn-.012,zn-.012,zn-.030,zn-.026,zn+.012]);B=np.clip((bz-z)/.012,0,1)*np.clip((z+.150)/.02,0,1)*np.clip((e[1]+.095-y)/.02,0,1);B*=1-.9*np.exp(-((x/.028)**2+((z-(zn-.036))/.011)**2)**2)
        s.zB=B;me=s.o.data;a=me.color_attributes.new('zones','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.stack([R,C,B,np.ones(n)],1).astype(np.float32).ravel());a=me.color_attributes.new('mains','FLOAT_COLOR','POINT');a.data.foreach_set('color',s.plis.astype(np.float32).ravel());a=me.attributes.new('repos','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',c.astype(np.float32).ravel())
    def yeux(s):
        f=s.f;r=s.re*.985;mi=M.iris(*f['iris']);mc=M.cornee();ml=M.simple('larme',(1,1,1),0.,Transmission_Weight=1.,IOR=1.33);s.oe=[]
        def sph(nm,seg,fn,mat):
            vs=[];fs=[];n=seg;m=seg//2
            for j in range(m+1):
                t=math.pi*j/m
                for i in range(n):a=2*math.pi*i/n;vs.append(fn(t,a))
            for j in range(m):
                for i in range(n):fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
            me=bpy.data.meshes.new(nm);me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(mat);o=bpy.data.objects.new(nm,me);bpy.context.collection.objects.link(o);return o
        # t=0 : pupille (axe -Y). iris creux, cornée bombée
        ti=math.asin(.485)
        def globe(t,a):
            q=1.;y=-math.cos(t);rr=math.sin(t)
            if t<ti:w=t/ti;y=-(math.cos(ti)-.045*(1-w*w)*0-.02-.05*(1-w));y=-(math.cos(ti)+(-.055)*(1-w**6)+.0*(1-w));rr=math.sin(ti)*w
            return (rr*math.cos(a),y,rr*math.sin(a))
        def corn(t,a):
            y=-math.cos(t);b=.115*math.exp(-(t/ (ti*.86))**4) if t<1.6 else 0;return ((1.012)*math.sin(t)*math.cos(a),1.012*y-b*math.cos(t),1.012*math.sin(t)*math.sin(a))
        for c in(1,-1):
            g=sph('globe',96,globe,mi);k=sph('cornee',96,corn,mc);p=np.array([c*s.cg[0],s.cg[1],s.cg[2]]);s.oe.append((g,k,p,r))
        s.regard(0,0)
    def regard(s,h=0.,v=0.,conv=1.6):
        """h>0 : vers la droite de l'image, v>0 : vers le haut (degrés) ; les paupières suivent"""
        s.gz=(h,v);k=s.o.data.shape_keys.key_blocks;q=lambda n,w:setattr(k[n],'value',max(0,w))
        a=h/32;b=v/28
        for n in('In','Out','Up','Down'):
            for l in('Left','Right'):k['eyeLook'+n+l].value=0
        q('eyeLookOutLeft',a);q('eyeLookInRight',a);q('eyeLookInLeft',-a);q('eyeLookOutRight',-a)
        for l in('Left','Right'):q('eyeLookUp'+l,b);q('eyeLookDown'+l,-b)
        s.conv=conv
    def _tete(s):
        b=s.A.pose.bones['head'];return s.A.matrix_world@b.matrix@s.A.data.bones['head'].matrix_local.inverted()
    def dents(s):
        """14 dents par arcade, posées le long de l'arcade du modèle"""
        md=M.dent();mg=M.simple('gencive','#b4585a',.3,Subsurface_Weight=.4,Subsurface_Scale=.003);s.de=[]
        L=[8.6,6.6,7.8,7.0,7.0,9.5,9.0];Lb=[5.4,6.0,7.0,7.0,7.2,10.,9.5];Hh=[10.2,8.8,10.,8.2,7.6,7.,6.8];Hb=[8.6,8.8,9.8,8.4,8.,7.4,7.]
        for nom,(a,b),la,ha,sg in(('haut',(15060,15128),L,Hh,-1),('bas',(14992,15060),Lb,Hb,1)):
            P=s.co[a:b];ob=[];xm=np.abs(P[:,0]).max();ya=P[:,1].min();yb=P[:,1].max();ze=(P[:,2].min()-.0030 if sg<0 else P[:,2].max()-.0052)
            A_=xm*.90-(.0015 if sg>0 else 0);yv=ya+(.0010 if sg<0 else .0040);Bp=(yb-yv)
            t=np.linspace(0,1.25,400);cx=A_*np.sin(t);cy=yv+Bp*(1-np.cos(t))*.98;d=np.r_[0,np.cumsum(np.hypot(np.diff(cx),np.diff(cy)))];tot=sum(la)*.001;ech=min(1.,d[-1]*.98/tot);pos=0;vs=[];fs=[]
            for i,(l,h) in enumerate(zip(la,ha)):
                l*=.001*ech;h*=.001;m=pos+l/2;pos+=l;X=np.interp(m,d,cx);Y=np.interp(m,d,cy);tx=np.interp(m+1e-4,d,cx)-np.interp(m-1e-4,d,cx);ty=np.interp(m+1e-4,d,cy)-np.interp(m-1e-4,d,cy);an=math.atan2(ty,tx);ep=[.0062,.006,.0072,.0078,.008,.0095,.0095][i]*.5
                for c in(1,-1):
                    o0=len(vs);nu_,nv=16,12
                    for j in range(nv+1):
                        w=j/nv;zz=-1+2*w
                        for k in range(nu_):
                            th=2*math.pi*k/nu_;e=.62 if i<3 else .5;cx_=math.copysign(abs(math.cos(th))**e,math.cos(th));sy_=math.copysign(abs(math.sin(th))**e,math.sin(th));co_=(1-abs(zz)**(9 if zz>0 else 5))**.35 if abs(zz)<1 else 0
                            la_=(.80+.20*min(1,(w)*1.6))*co_ ;epz=(1.-.62*max(0,w-.35)/.65 if i<3 else 1.-.18*w)*co_
                            x_=cx_*l*.4965*la_;y_=sy_*ep*epz+(-.0006*math.sin(math.pi*w));z_=sg*(w-1)*h*-1 if False else (w)*h
                            if i==2:z_-=abs(cx_)*.0012*max(0,w-.6)/.4
                            q=(X+x_*math.cos(an)-y_*math.sin(an),Y+x_*math.sin(an)+y_*math.cos(an),z_);z0=ze-sg*0
                            zz_=z0+(-sg)*( -1)*0+ (ze-(-1 if sg<0 else 1)*0)*0
                            Z=(ze+h-z_+(-.0004 if i==1 else 0)*sg) if sg<0 else (ze-h+z_)
                            vs.append((c*q[0],q[1],Z))
                    for j in range(nv):
                        for k in range(nu_):
                            f=(o0+j*nu_+k,o0+j*nu_+(k+1)%nu_,o0+(j+1)*nu_+(k+1)%nu_,o0+(j+1)*nu_+k);fs.append(f if c>0 else f[::-1])
            me=bpy.data.meshes.new('dents_'+nom);me.from_pydata(vs,[],fs);me.shade_smooth();me.materials.append(md);o=bpy.data.objects.new('dents_'+nom,me);bpy.context.collection.objects.link(o)
            cu=bpy.data.curves.new('gencive','CURVE');cu.dimensions='3D';cu.bevel_depth=.0052;cu.bevel_resolution=5;sp=cu.splines.new('POLY');k=np.linspace(0,min(d[-1],pos),24);X=np.r_[-np.interp(k[::-1],d,cx),np.interp(k[1:],d,cx)];Y=np.r_[np.interp(k[::-1],d,cy),np.interp(k[1:],d,cy)];sp.points.add(len(X)-1)
            for i,(x_,y_) in enumerate(zip(X,Y)):sp.points[i].co=(x_,y_+.0008,ze+(-sg)*(.0118 if sg<0 else .0108),1)
            cu.materials.append(mg);g=bpy.data.objects.new('gencive',cu);bpy.context.collection.objects.link(g);g.scale=(1,1,1);s.de.append((o,g,slice(a,b)))
    def cils(s):
        r=s.rng;m=M.simple('cil','#0c0705',.45);tr=[];ba=[];pt=[];ra=[];K=7;t=np.linspace(0,1,K)
        for c in(1,-1):
            r=np.random.default_rng(s.f.get('graine',7)+11) # même implantation des deux côtés
            for ids,n,L,sg in((HAUT,int(150*s.f.get('cils',1)),.0088*s.f.get('cils',1)**.6,1),(BAS,64,.0046,-1)):
                P=interp(s.co[ids]*np.array([c,1,1]),n);P=P+r.normal(0,.00022,P.shape);T,B=coller(s.ev,P);w=np.linspace(0,1,n);X=np.repeat(P[:,None],K,1);prof=.55+.45*np.sin(np.pi*np.clip(w*.85+.18,0,1));l=L*prof*r.uniform(.72,1.06,n)
                lat=c*(w-.38)*1.15+r.normal(0,.10,n);dv=np.stack([lat,-np.ones(n),np.full(n,-.10*sg)],1);dv=u(dv);up=np.array([0,0,1.])*sg
                for j in range(K):X[:,j]+=dv*(l*(t[j]-.28*t[j]**2.6))[:,None]+up*(l*(.62 if sg>0 else .30)*t[j]**2.1)[:,None]
                tr.append(T);ba.append(B);pt.append(X);ra.append(np.outer(np.full(n,.00012 if sg>0 else .000075),1-t**1.6*.92))
        s.P.append(Q.Poils('cils',s.o,s.ev,np.concatenate(tr),np.concatenate(ba),np.concatenate(pt),np.concatenate(ra),m))
    def sourcils(s):
        f=s.f['sourcils'];r=s.rng;v=s.ev[0];n=int(f.get('n',620));e=s.cg;K=7;t=np.linspace(0,1,K);X=[];T=[];B=[]
        for c in(1,-1):
            r=np.random.default_rng(s.f.get('graine',7)+11) # même implantation des deux côtés
            w=r.beta(1.45,1.25,n);x=.0135+f.get('long',.043)*w;ep=f.get('ep',.0046)*np.interp(w,[0,.06,.20,.45,1],[.30,.62,1,.85,.22]);h=f.get('haut',.0185)+f.get('arc',.0055)*np.sin(np.pi*np.clip(w*.72,0,1))-.0035*w**2;o=r.uniform(-1,1,n);z=e[2]+h+o*ep
            P=np.stack([c*x,np.zeros(n),z],1);k=s.ev[2]==0;vis=np.unique(s.ev[1][k]);vv=v[vis];vv=vv[(vv[:,1]<e[1]+.02)];kd=cKDTree(vv[:,[0,2]]);P[:,1]=vv[kd.query(P[:,[0,2]],k=3)[1],1].mean(1);tr,ba=coller(s.ev,P);p0=(v[s.ev[1][tr]]*ba[:,:,None]).sum(1);nn=u((s.ev[3][s.ev[1][tr]]*ba[:,:,None]).sum(1))
            a=np.interp(w,[0,.18,.5,1],[78,48,18,-14])-o*np.interp(w,[0,.4,1],[6,22,12])+r.normal(0,7,n);a=np.radians(a);dv=np.stack([c*np.cos(a),0*a,np.sin(a)],1);dv=u(dv-(dv*nn).sum(1,keepdims=True)*nn);l=np.interp(w,[0,.08,.3,1],[.0040,.0058,.0085,.0058])*r.uniform(.7,1.1,n)*f.get('l',1)
            q=p0[:,None]+dv[:,None]*(l[:,None]*t)[:,:,None]+nn[:,None]*(l[:,None]*(.22*t-.20*t**2+.03))[:,:,None];cv=np.stack([c*np.ones(n),0*a,-.8*np.ones(n)],1);q=q+cv[:,None]*(l[:,None]*.16*t**2)[:,:,None];X.append(q);T.append(tr);B.append(ba)
        q=np.concatenate(X);s.P.append(Q.Poils('sourcils',s.o,s.ev,np.concatenate(T),np.concatenate(B),q,np.outer(r.uniform(.8,1.15,len(q))*f.get('r',.00007),1-.85*t**1.8),M.poil('sourcil',f.get('mel',.9),f.get('roux',.3),.42,f.get('gris',0))))
    def crane(s,v):
        """1 sur le cuir chevelu, 0 ailleurs, bord progressif ; renvoie aussi la hauteur relative"""
        f=s.f['cheveux'];e=s.cg;cy=e[1]+.082;x=np.abs(v[:,0]);az=np.degrees(np.arctan2(x,-(v[:,1]-cy)));z=v[:,2]-e[2]
        lim=.0022*np.sin(v[:,0]*310+1)+.0018*np.sin(v[:,0]*720)+np.interp(az,[0,18,34,46,56,64,74,84,92,112,122,140,180],f.get('ligne',[.058,.060,.064,.063,.052,.034,.004,-.018,-.004,.008,-.030,-.052,-.066]));return np.clip((z-lim)/f.get('fondu',.011)+.0,0,1),z,az
    def cheveux(s):
        f=s.f['cheveux'];r=s.rng;v=s.ev[0];ma,z,az=s.crane(v)
        # l'oreille n'a pas de cheveux
        x=np.abs(v[:,0]);hm=np.interp(z,[-.05,0,.05],[.070,.073,.073]);ma=ma*np.where((az>84)&(az<126)&(z<.012)&(x>np.interp(z,[-.06,-.02,.02],[.062,.071,.077])),0,1)
        globals()['STYLES'][f['style']](s,f,ma,r)
    def duvet(s):
        r=s.rng;v=s.ev[0];e=s.cg;z=v[:,2]-e[2];ma=((z>-.13)&(z<.075)&(v[:,1]<e[1]+.09)).astype(float);ma*=np.where((np.abs(v[:,0])<.03)&(np.abs(z-(s.nez[2]-e[2]-.034))<.012),0,1);n=int(5200*s.leger);tr,ba=Q.seme(s.ev,ma,n,r);p=(v[s.ev[1][tr]]*ba[:,:,None]).sum(1);nn=u((s.ev[3][s.ev[1][tr]]*ba[:,:,None]).sum(1));d=np.array([0,.25,-1.])[None]+np.sign(p[:,:1])*np.array([[.5,0,0]]);d=u(d-(d*nn).sum(1,keepdims=True)*nn);t=np.linspace(0,1,4);l=r.uniform(.0012,.0026,n)
        q=p[:,None]+d[:,None]*(l[:,None]*t)[:,:,None]+nn[:,None]*(l[:,None]*(.55*t-.3*t*t))[:,:,None];s.P.append(Q.Poils('duvet',s.o,s.ev,tr,ba,q,np.outer(np.full(n,.000012),1-.8*t),M.poil('duvet',.12,.4,.5)))
    def barbe(s):
        f=s.f['barbe'];r=s.rng;v=s.ev[0];c=s.co
        B=Q.evalue;at=s.o.data.color_attributes['zones'];kd=cKDTree(c[:13380]);dd,j=kd.query(v,k=4);w=1/(dd+1e-4);mb=(s.zB[j]*w).sum(1)/w.sum(1);n=int(f['n']*s.leger);tr,ba=Q.seme(s.ev,np.clip(mb*1.5-.35,0,1),n,r);p=(v[s.ev[1][tr]]*ba[:,:,None]).sum(1);nn=u((s.ev[3][s.ev[1][tr]]*ba[:,:,None]).sum(1));d=np.array([0,-.15,-1.])[None]+np.sign(p[:,:1])*np.array([[.12,0,0]])+r.normal(0,.28,(n,3));d=u(d);K=7;t=np.linspace(0,1,K);l=f['l']*r.uniform(.5,1.1,n);ph=r.uniform(0,6.28,n);sd=u(np.cross(d,nn))
        q=p[:,None]+u(nn*.75+d*.6)[:,None]*(l[:,None]*t)[:,:,None]+d[:,None]*(l[:,None]*.55*t**2)[:,:,None]+sd[:,None]*(l[:,None]*f.get('boucle',.12)*np.sin(t*5+ph[:,None])*t)[:,:,None];s.P.append(Q.Poils('barbe',s.o,s.ev,tr,ba,q,np.outer(np.full(n,.00006),1-.7*t**2),M.poil('barbe',f['mel'],f['roux'],.38,f.get('gris',0))))
    def maj(s):
        """remet yeux, dents et poils sur la pose courante"""
        bpy.context.view_layer.update();s.ev=Q.evalue(s.o)
        for p in s.P:p.suit(s.ev)
        T=s._tete();h,v=s.gz;c0=(1,-1)
        for (g,k,p,r),c in zip(s.oe,c0):
            R=Matrix.Rotation(math.radians(h-c*s.conv),4,'Z')@Matrix.Rotation(math.radians(-v),4,'X')
            for o in(g,k):o.matrix_world=T@Matrix.Translation(Vector(p))@R@Matrix.Scale(r,4)
        ky=s.o.data.shape_keys.key_blocks;B=s.co;D=np.zeros_like(B)
        for q in ky[1:]:
            if abs(q.value)>1e-5 and q.name.startswith(('jaw','mouth')):
                a=np.zeros(len(B)*3,np.float32);q.data.foreach_get('co',a);D+=(a.reshape(-1,3)-B)*q.value
        for o,g,sl in s.de:
            P=B[sl];Z=P+D[sl];a=P.mean(0);b=Z.mean(0);U,_,Vt=np.linalg.svd((P-a).T@(Z-b));d=np.sign(np.linalg.det(Vt.T@U.T));R=Vt.T@np.diag([1,1,d])@U.T;X=Matrix.Identity(4)
            for i in range(3):
                for j in range(3):X[i][j]=R[i,j]
            m=T@Matrix.Translation(Vector(b))@X@Matrix.Translation(Vector(-a));o.matrix_world=m;g.matrix_world=m
STYLES={}
def style(f):STYLES[f.__name__]=f;return f
def racines(s,ma,n,r):
    v=s.ev[0];tr,ba=Q.seme(s.ev,ma,n,r);T=s.ev[1][tr];p=(v[T]*ba[:,:,None]).sum(1);nn=u((s.ev[3][T]*ba[:,:,None]).sum(1));return tr,ba,p,nn
@style
def boucles_courtes(s,f,ma,r):
    """court dégradé sur les côtés, boucles sur le dessus"""
    ma=ma*(1.+1.6*np.clip((.05-(s.ev[0][:,2]-s.cg[2]))/.03,0,1));n=int(f.get('n',64000)*s.leger);tr,ba,p,nn=racines(s,ma,n,r);e=s.cg;z=p[:,2]-e[2];ht=np.clip((z-f.get('z0',.030))/.055,0,1);ht=ht*ht*(3-2*ht)
    G=int(f.get('meches',1500));gi=r.choice(n,G,replace=False);g=cKDTree(p[gi]).query(p)[1];bord=np.zeros(n);L=(f['cote']+(f['dessus']-f['cote'])*ht)*(r.uniform(.72,1.12,G)[g])*r.uniform(.86,1.04,n)
    pe=np.stack([np.sign(p[:,0])*.25+.10,np.where(p[:,1]<e[1]+.05,-.62,.25),np.where(ht>.5,.10,-.85)],1);sens=u(nn*(.55+.45*ht)[:,None]+pe*(.75-.15*ht)[:,None]);d=u(sens[gi][g]*.8+sens*.2+r.normal(0,.05,(n,3)));K=14;t=np.linspace(0,1,K)
    sd=u(np.cross(d,nn+.01));w=np.cross(sd,d);ph=r.uniform(0,6.28,G)[g]+r.normal(0,.22,n);am=(f.get('boucle',.0058)*ht+.0004)*r.uniform(.7,1.25,G)[g];tours=f.get('tours',1.55)*r.uniform(.8,1.2,G)[g]*2*np.pi;ec=p-p[gi][g]
    A=am[:,None]*np.clip(t*2.2,0,1);q=p[:,None]+d[:,None]*(L[:,None]*t)[:,:,None]-ec[:,None]*(.72*ht[:,None]*np.clip(t*1.5,0,1))[:,:,None]+sd[:,None]*(A*(np.cos(t*tours[:,None]+ph[:,None])-np.cos(ph)[:,None]*(1-t)))[:,:,None]+w[:,None]*(A*(np.sin(t*tours[:,None]+ph[:,None])-np.sin(ph)[:,None]*(1-t)))[:,:,None]
    q[:,:,2]-=(L[:,None]*.16*ht[:,None]*t**2);q+=r.normal(0,.00022,q.shape)*t[None,:,None]
    # mèches folles
    fo=r.random(n)<.035;q[fo]+=r.normal(0,.0035,(fo.sum(),1,3))*t[None,:,None]
    s.P.append(Q.Poils('cheveux',s.o,s.ev,tr,ba,q,np.outer(r.uniform(.8,1.15,n)*f.get('r',.000085),1-.65*t**2.5),M.poil('cheveu',f['mel'],f['roux'],f.get('rug',.30),f.get('gris',0))))
