"""poses : on donne des directions, le module en déduit les rotations d'articulations et vérifie les limites humaines"""
import math,numpy as np,bpy
from mathutils import Matrix,Vector,Quaternion
V=lambda *a:Vector(a).normalized()
def rep(x,y):x=x.normalized();y=(y-x*x.dot(y)).normalized();z=x.cross(y);return Matrix((x,y,z)).transposed()
LIM=dict(coude=(0,146),pronation=(-88,88),poignet_flex=(-62,70),poignet_lat=(-22,34),mcp=(-15,92),ipp=(0,108),ipd=(0,78),cou_tourne=(-62,62),cou_penche=(-32,32),cou_hoche=(-45,42),epaule_leve=(-5,165))
class Pose:
    def __init__(s,perso):
        s.p=perso;s.A=perso.A;b=s.A.data.bones;s.R={n.name:n.matrix_local.copy() for n in b};s.r={}
        s.h={n.name:n.head_local.copy() for n in b};s.info={}
        for c in'LR':
            S,E,W=(s.h[f'{n}.{c}'] for n in('upperarm01','lowerarm01','wrist'));k=[s.h[f'finger{i}-1.{c}'] for i in range(1,6)]
            d=(E-S).normalized();fo=Vector((0,-1,0));f=(k[2]-W).normalized();tr=(k[1]-k[4]);n=f.cross(tr).normalized();n=n if n.z<0 or abs(n.z)<.2 and n.y>0 else -n
            s.info[c]=dict(S=S,E=E,W=W,d=d,g=(W-E).normalized(),av=(fo-d*fo.dot(d)).normalized(),f=f,n=n,lu=(E-S).length,lf=(W-E).length)
    def raz(s):
        for q in s.A.pose.bones:q.matrix_basis=Matrix()
        s.r={};s.G={}
        bpy.context.view_layer.update()
    def glob(s,n,rot,tete=None):
        """impose la rotation monde (delta par rapport au repos) d'un os, tête à sa place"""
        q=s.A.pose.bones[n];h=q.matrix.translation.copy() if tete is None else tete;M=rot.to_4x4()@s.R[n];M.translation=h;q.matrix=M;s.G[n]=rot.copy();bpy.context.view_layer.update()
    def delta(s,n):return (s.A.pose.bones[n].matrix.to_3x3()@s.R[n].to_3x3().inverted())
    def torse(s,penche=0,tourne=0,hoche=0,respire=0):
        for n,w in(('spine04',.3),('spine03',.3),('spine02',.25),('spine01',.15)):
            r=Matrix.Rotation(math.radians(tourne*w),3,'Z')@Matrix.Rotation(math.radians(penche*w),3,'Y')@Matrix.Rotation(math.radians(hoche*w-respire*w),3,'X');s.glob(n,r@s.delta(n))
    def tete(s,tourne=0,penche=0,hoche=0):
        """tourne>0 : vers la droite de l'image ; penche>0 : vers la droite de l'image ; hoche>0 : baisse la tête"""
        s.r.update(cou_tourne=tourne,cou_penche=penche,cou_hoche=hoche)
        for n,w in(('neck01',.18),('neck02',.18),('neck03',.2),('head',.44)):
            r=Matrix.Rotation(math.radians(tourne*w),3,'Z')@Matrix.Rotation(math.radians(penche*w),3,'Y')@Matrix.Rotation(math.radians(hoche*w),3,'X');s.glob(n,r@s.delta(n))
    def bras(s,c,haut,avant,doigts,paume):
        """haut : épaule vers coude ; avant : coude vers poignet ; doigts : sens de la main ; paume : direction vers laquelle regarde la paume"""
        I=s.info[c];u=Vector(haut).normalized();g=Vector(avant).normalized();T=s.delta('spine01');sg=1 if c=='L' else -1
        lev=math.degrees(math.acos(max(-1,min(1,-u.z))));m=max(0,lev-25)*.22;s.glob(f'clavicle.{c}',Matrix.Rotation(math.radians(-sg*m),3,'Y')@T)
        s.glob(f'shoulder01.{c}',s.delta(f'clavicle.{c}'))
        pl=g-u*g.dot(u);pl=pl.normalized() if pl.length>.10 else (Vector((0,-1,0))-u*(-u.y)).normalized()
        R=rep(u,pl)@rep(I['d'],I['av']).inverted();s.glob(f'upperarm01.{c}',R);s.glob(f'upperarm02.{c}',R)
        g0=(R@I['g']).normalized();ax=u.cross(pl);fl=math.degrees(math.acos(max(-1,min(1,u.dot(g)))))
        RF=rep(g,ax)@rep(I['g'],I['d'].cross(I['av'])).inverted()
        f=Vector(doigts).normalized();n=Vector(paume);n=(n-f*n.dot(f)).normalized();RH=rep(f,n)@rep(I['f'],I['n']).inverted()
        # torsion de l'avant-bras : part de la rotation de la main autour de l'axe de l'avant-bras
        Q=(RF.inverted()@RH).to_quaternion();a0=I['g'];w=Q.w;pr=Vector((Q.x,Q.y,Q.z)).dot(a0);tw=2*math.atan2(pr,w);tw=(tw+math.pi)%(2*math.pi)-math.pi
        s.glob(f'lowerarm01.{c}',RF@Matrix.Rotation(tw*.35,3,a0));RT=RF@Matrix.Rotation(tw*.85,3,a0);s.glob(f'lowerarm02.{c}',RT);s.glob(f'wrist.{c}',RH)
        RT=RF@Matrix.Rotation(tw,3,a0);lf=(RT.inverted()@f);k=I['f'].cross(I['n']).normalized();nn=I['n']
        flex=math.degrees(math.atan2(lf.dot(nn),lf.dot(I['f'])));lat=math.degrees(math.asin(max(-1,min(1,lf.dot(k)))));pouce=(s.h[f'finger1-2.{c}']-s.h[f'wrist.{c}']).dot(k);lat=-lat if pouce>0 else lat
        s.r.update({f'coude.{c}':fl,f'pronation.{c}':math.degrees(tw),f'poignet_flex.{c}':flex,f'poignet_lat.{c}':lat,f'epaule_leve.{c}':lev})
        s.main_={**getattr(s,'main_',{}),c:(f,n)}
    def doigts(s,c,flex,ecart=0,pouce=None):
        """flex : 4 triplets (index..auriculaire) d'angles ; pouce : (direction méta, direction 1re, direction 2e phalange) dans le repère (doigts, paume, côté pouce)"""
        f,n=s.main_[c];I=s.info[c];RH=s.G[f'wrist.{c}'];k=f.cross(n);t=(RH@(s.h[f'finger2-1.{c}']-s.h[f'finger5-1.{c}'])).dot(k);k=k if t>0 else -k
        for i,(a,b,d) in enumerate(flex):
            s.r.update({f'mcp{i+2}.{c}':a,f'ipp{i+2}.{c}':b,f'ipd{i+2}.{c}':d});tot=0
            s.glob(f'metacarpal{i+1}.{c}',RH)
            d0=(RH@((s.h[f'finger{i+2}-2.{c}']-s.h[f'finger{i+2}-1.{c}']))).normalized();a0=math.degrees(math.atan2(d0.dot(n),d0.dot(f)));lat0=math.degrees(math.atan2(d0.dot(k),d0.dot(f)))
            ec=(1.5-i)*ecart*1.0-lat0*(.35+.65*min(1,max(0,(a-20)/50)));ax=(f.cross(n)).normalized()
            for j,q in enumerate((a-a0,b,d)):
                h0=(RH@(s.h.get(f'finger{i+2}-{j+2}.{c}',s.A.data.bones[f'finger{i+2}-{j+1}.{c}'].tail_local)-s.h[f'finger{i+2}-{j+1}.{c}'])).normalized();tot+=q
                s.glob(f'finger{i+2}-{j+1}.{c}',Matrix.Rotation(math.radians(tot),3,ax)@Matrix.Rotation(math.radians(ec)*(1 if k.dot(n.cross(f))<0 else -1)*-1,3,n)@RH)
        if pouce:
            for j,(q,D) in enumerate(zip((1,2,3),pouce)):
                h=s.A.data.bones[f'finger1-{q}.{c}'];d0=(RH@(h.tail_local-h.head_local)).normalized();D=(f*D[0]+n*D[1]+k*D[2]).normalized();s.glob(f'finger1-{q}.{c}',d0.rotation_difference(D).to_matrix()@RH)
        else:
            for q in(1,2,3):s.glob(f'finger1-{q}.{c}',RH)
    def controle(s):
        bad=[]
        for k,v in s.r.items():
            l=LIM.get(k.split('.')[0].rstrip('2345'))
            if l and not(l[0]-.5<=v<=l[1]+.5):bad.append((k,round(v)))
        return bad
REPOS=[(10,16,9),(13,20,10),(16,23,11),(19,26,12)];POING=[(82,98,62),(85,101,64),(86,101,64),(86,98,62)]
P_REPOS=((.72,.42,.56),(.86,.42,.28),(.92,.38,.08))
def jambes(P):
    for c,x in(('L',1),('R',-1)):
        for n in('upperleg01','upperleg02','lowerleg01','lowerleg02'):P.glob(f'{n}.{c}',Matrix.Rotation(math.radians(x*7.5),3,'Y'))
        P.glob(f'foot.{c}',Matrix.Identity(3))
def bras_repos(P,c,b=0.):
    x=1 if c=='L' else -1;P.bras(c,(x*.20+.008*b,.05-.022*b,-1),(x*.045+.01*b,-.20-.030*b,-1),(.01*b,-.22-.045*b,-1),(-x*1,.12,0));P.doigts(c,REPOS,2,P_REPOS)
def debout(P,resp=0.):
    P.raz();P.torse(respire=resp);jambes(P);bras_repos(P,'L');bras_repos(P,'R');P.tete()
def _geste_pouce(x,e):
    u=Vector((x*.20,.05+.05*e,-1)).normalized();h=Vector((-x*.13,-.90,0)).normalized();b=math.radians(11+(112-11)*e);g=Vector((0,0,-1))*math.cos(b)+h*math.sin(b)
    return u,g,(g+Vector((-x*.08*e,0,-.16*e))).normalized(),Vector((-x,.12,0)).lerp(Vector((-x*.96,-.18,.0)),e).normalized()
def pouce_leve(P,c='L',monte=1.,bal=0.):
    """coude près du corps, avant-bras vers l'avant, pouce en l'air ; part exactement de la pose de repos"""
    x=1 if c=='L' else -1;e=monte;m=lambda a,b:tuple(p+(q-p)*e for p,q in zip(a,b))
    R0=((x*.20+.008*bal,.05-.022*bal,-1),(x*.045+.01*bal,-.20-.030*bal,-1),(.01*bal,-.22-.045*bal,-1),(-x*1,.12,0))
    V4=[(q+(Vector(r).normalized()-z)*(1-e)).normalized() for q,z,r in zip(_geste_pouce(x,e),_geste_pouce(x,0.),R0)];P.bras(c,*V4)
    P.doigts(c,[m(p,q) for p,q in zip(REPOS,POING)],2*(1-e),[m(p,q) for p,q in zip(P_REPOS,((.62,.40,.68),(.20,.16,.97),(-.02,.04,1.)))])
# ---- téléphone tenu devant la poitrine, écran vers le visage (main droite : côté gauche de l'image)
TEL=dict(haut=(-.13,-.30,-1),avant=(.36,-.72,.60),doigts=(.16,-.42,.90),paume=(.20,.88,.42),flex=[(12,34,22),(14,38,24),(16,42,26),(20,46,28)],pouce=((.66,.60,.45),(.86,.50,.10),(.92,.36,-.18)))
def _suit(P,c,T,e,bal=0.):
    """bras de la pose de repos vers la pose T (rotations continues) ; la prise des doigts est gardée tout du long"""
    x=1 if c=='L' else -1;R0=((x*.20+.008*bal,.05-.022*bal,-1),(x*.045+.01*bal,-.20-.030*bal,-1),(.01*bal,-.22-.045*bal,-1),(-x*1,.12,0));K=[T['haut'],T['avant'],T['doigts'],T['paume']]
    def tourne(a,b,k):a,b=Vector(a).normalized(),Vector(b).normalized();return (Quaternion().slerp(a.rotation_difference(b),k))@a
    # la main suit l'avant-bras : on interpole son orientation relative
    u,g=(tourne(R0[i],K[i],e) for i in(0,1));f0,n0=(Vector(R0[i]).normalized() for i in(2,3));f1,n1=(Vector(K[i]).normalized() for i in(2,3));M0=rep(f0,n0);M1=rep(f1,n1);A=lambda q,v:rep(q,v)
    v0=Vector((0,-1,0));b0=A(Vector(R0[1]),v0);b1=A(Vector(K[1]),Vector((-x,0,0)));q0=(b0.inverted()@M0).to_quaternion();q1=(b1.inverted()@M1).to_quaternion();bq=b0.to_quaternion().slerp(b1.to_quaternion(),e);H=(bq@q0.slerp(q1,e)).to_matrix();P.bras(c,u,bq@Vector((1,0,0)),H.col[0],H.col[1])
    P.doigts(c,T['flex'],T.get('ecart',1),T['pouce'])
def tel_leve(P,monte=1.,bal=0.,T=None):_suit(P,'R',T or TEL,monte,bal)
def doigt_ecran(P,monte=1.,bal=0.,T=None):_suit(P,'L',T or DOIGT,monte,bal)
import json as _j,os as _o
if _o.path.exists('prise.json'):TEL=_j.load(open('prise.json'))
DOIGT=dict(haut=(.12,-.45,-1),avant=(-.50,-.75,.45),doigts=(-.35,-.85,.25),paume=(-.55,.10,-.80),flex=[(14,12,6),(52,74,44),(60,80,48),(64,80,48)],pouce=((.60,.55,.60),(.70,.68,.25),(.72,.68,.0)),ecart=0)
if _o.path.exists('doigt.json'):DOIGT=_j.load(open('doigt.json'))
def repere_main(P,c='R'):
    """repère de la main posée : milieu de la paume, axe des doigts, normale de paume, côté pouce"""
    b=P.A.pose.bones;w=b[f'wrist.{c}'].matrix.translation;k2=b[f'finger2-1.{c}'].matrix.translation;k5=b[f'finger5-1.{c}'].matrix.translation;f,n=P.main_[c];k=(k2-k5);k=(k-f*k.dot(f)-n*k.dot(n)).normalized();return (w+k2+k5)/3,f,n,k
