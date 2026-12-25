"""EP077 en 3D : ep77.py [t1 t2 …] images de contrôle ; sans argument : vidéo complète"""
import os
for _v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ.setdefault(_v,'1')
import sys,json,math,time,subprocess,numpy as np,cv2,compose as C
FPS=30
cv2.setNumThreads(1);W,H=1080,1920;EP='../n/EP077/';HAB='ep77/hab';tm=json.load(open(EP+'timing.json'));S=[s['start'] for s in tm['scenes']];Q=tm['cues'];N=round(tm['duration']*FPS)
cl=lambda x:min(1.,max(0.,x));eo=lambda x:1-(1-cl(x))**3
def ra(t,a,b):x=cl((t-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
bosse=lambda t,c,d:math.exp(-((t-c)/d)**2)
def lire(f):return C.lire(f)
def aff(s,x,y,rot=0,cx=0,cy=0):
    """échelle s et rotation autour de (cx,cy), qui arrive en (x,y)"""
    a=math.radians(rot);c,q=s*math.cos(a),s*math.sin(a);return np.array([[c,-q,x-c*cx+q*cy],[q,c,y-q*cx-c*cy]],np.float32)
def pose(D,L,M,inter=cv2.INTER_LINEAR):
    """pose un calque prémultiplié sur l'image D"""
    o=cv2.warpAffine(L,M,(W,H),flags=inter,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0));o=np.clip(o,0,255);return D*(1-o[...,3:]/255)+o[...,:3]
def ombre(D,A,M,dx,dy,k):
    """ombre portée douce : alpha flou, à basse résolution"""
    m=M.copy()*.25;m[0,2]+=dx*.25;m[1,2]+=dy*.25;a=cv2.warpAffine(A,m,(W//4,H//4));return D*(1-k*cv2.resize(a,(W,H))[...,None])
class Plans:
    def __init__(s):
        s.b=C.Biblio(larges=('tel','pouce'));s.bp=C.Biblio('MALIK_penche',larges=('tel',),corps='MALIK');s.fo={}
        for n,f in(('salon','fond2.png'),('cuisine','ep77/cuisine.png')):
            im=cv2.imread(f).astype(np.float32);s.fo[n]=im;p=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);s.fo[n+'_flou']=cv2.resize(cv2.GaussianBlur(p,(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC)
        for n in('mairie','radio'):s.fo[n]=cv2.imread(f'ep77/{n}.png').astype(np.float32)
        s.main=lire('bib/MALIK/pov0.png');s.doigt=lire('bib/MALIK/pov1.png');s.qm=np.array(json.load(open('bib/MALIK/pov.json')),np.float32);s.tel=lire('ep77/tel.png');s.qt=np.array(json.load(open('ep77/tel.json')),np.float32);s.carte=lire('ep77/carte.png');s.qr=np.array(json.load(open('ep77/radio.json')),np.float32)
        s.telm=s.tel[:,::-1].copy();q=s.qt.copy();q[:,0]=W-q[:,0];s.qtm=q[[1,0,3,2]]
        fl=lambda L:cv2.GaussianBlur(cv2.resize(L[...,3]/255,(270,480),interpolation=cv2.INTER_AREA),(0,0),6);pl=lambda a:cv2.resize(a,(W,H))
        s.om={k:pl(fl(getattr(s,k))) for k in('doigt','tel','telm','carte')};m=np.zeros((1360,640),np.uint8);r=82
        cv2.rectangle(m,(r,0),(640-r,1360),255,-1);cv2.rectangle(m,(0,r),(640,1360-r),255,-1);[cv2.circle(m,c,r,255,-1) for c in((r,r),(639-r,r),(r,1359-r),(639-r,1359-r))];s.me=m;s.ec={};s.cache={}
        # reflet léger en diagonale sur la vitre
        x,y=np.meshgrid(np.linspace(0,1,640),np.linspace(0,1,1360));s.refl=(9*np.exp(-((x+y*.55-.42)/.16)**2)+5*np.exp(-((x+y*.55-.80)/.05)**2)).astype(np.float32)[...,None]
    def ecran(s,L,q,nom,cle):
        """plaque un écran dans le quadrilatère q du calque L"""
        k=(cle,nom)
        if k in s.cache:return s.cache[k]
        im=cv2.imread(f'ep77/ecr/e{nom}.png').astype(np.float32)*.965;im=np.clip(im+s.refl,0,255);t=np.dstack([im,np.full((1360,640),255,np.float32)])*(s.me[...,None]/255.)
        M=cv2.getPerspectiveTransform(np.array([[0,0],[640,0],[640,1360],[0,1360]],np.float32),q);x0,y0=np.floor(q.min(0)).astype(int)-2;x1,y1=np.ceil(q.max(0)).astype(int)+2;M=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M
        # réduction propre : on descend d'abord à la taille utile
        o=cv2.warpPerspective(t,M@np.diag([2.,2.,1.]) if 0 else M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR);R=L.copy();d=R[y0:y1,x0:x1];n=o.shape[2]
        a=o[...,3:]/255;d[...,:3]=d[...,:3]*(1-a)+o[...,:3];
        if d.shape[2]==4:d[...,3:]=d[...,3:]*(1-a)+o[...,3:]
        if len(s.cache)>14:s.cache.pop(next(iter(s.cache)))
        s.cache[k]=R;return R
    def fond(s,n,t,z=1.12,dx=0,dy=0,v=.010):return cv2.warpAffine(s.fo[n],aff(z+v*t,W/2+dx,H/2+dy,0,W/2,H/2),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def pov(s,T,t,nom,doigt=None,bas=0):
        """par ses yeux : téléphone en main, léger tremblement naturel"""
        L=s.ecran(s.main,s.qm,nom,'m');z=1.045+.012*t;x=5*math.sin(T*1.1)+3*math.sin(T*2.3+1);y=5*math.sin(T*.9+2);M=aff(z,W/2+x,H+26+bas+y*.8,.35*math.sin(T*.8),W/2,H);D=pose(s.fond('salon_flou',t,1.25,0,-60),L,M)
        if doigt is not None:
            e=1-ra(t,doigt,doigt+.42);ta=0 # l'index arrive d'en bas à gauche et s'arrête juste avant le lien
            h=10*math.sin(T*2.1);m=M.copy();m[0,2]+=-430*e+h*.5;m[1,2]+=520*e+h
            D=ombre(D,s.om['doigt'],m,26+30*e,34+30*e,.38);D=pose(D,s.doigt,m)
        return D
    def tels(s,T,t,L,Y=905):
        """téléphones posés dans l'air : (écran, x, échelle, rotation, miroir, départ, glisse depuis)"""
        D=s.fond('salon_flou',t,1.25,0,-60)
        for nom,x,z,r,mi,t0,gx in L:
            e=1-eo((t-t0)/.5)
            if t<t0:continue
            A=s.ecran(s.telm if mi else s.tel,s.qtm if mi else s.qt,nom,'tm' if mi else 't');fl=8*math.sin(T*1.7+(2 if mi else 0));M=aff(z*(1+.010*t),x+gx*e,Y+fl,r+.6*math.sin(T*1.3+x),W/2,H/2);D=ombre(D,s.om['telm' if mi else 'tel'],M,0,46,.34);D=pose(D,A,M)
        return D
    def carteb(s,T,t):
        D=s.fond('cuisine_flou',t,1.2);e=1-eo(t/.45);M=aff(1.02+.018*t,W/2,960+e*420+8*math.sin(T*1.8),-4+1.6*math.sin(T*1.4)+e*8,W/2,H/2);return pose(ombre(D,s.om['carte'],M,0,60,.40),s.carte,M)
    def plaque(s,n,T,t,z0,vz,cx=540,cy=960):
        F=s.fo[n]
        if n=='radio':F=s.ecran(F,s.qr,'alerte','r')
        if n=='mairie':
            # le drapeau ondule : calque détouré, fond reconstitué derrière, la hampe ne bouge pas
            if not hasattr(s,'dr'):
                x0,y0,x1,y1=715,830,860,1010;C_=F[y0:y1,x0:x1].astype(np.uint8);m=np.full(C_.shape[:2],cv2.GC_BGD,np.uint8);P=np.array([[743,862],[768,866],[798,864],[831,905],[784,986],[752,952],[694,949]],np.int32)-[x0,y0]
                cv2.fillPoly(m,[P],cv2.GC_PR_FGD);k=np.ones((3,3),np.uint8);dd=cv2.dilate((m==3).astype(np.uint8),k,iterations=5);ee=cv2.erode((m==3).astype(np.uint8),k,iterations=7);m[(dd>0)&(m!=3)]=cv2.GC_PR_BGD;m[ee>0]=cv2.GC_FGD
                cv2.grabCut(C_,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);A=((m==1)|(m==3)).astype(np.uint8);A=cv2.morphologyEx(A,cv2.MORPH_OPEN,k);B=cv2.inpaint(C_,cv2.dilate(A,k,iterations=3),5,cv2.INPAINT_TELEA).astype(np.float32);al=cv2.GaussianBlur(A.astype(np.float32),(0,0),.8)[...,None];s.dr=(x0,y0,x1,y1,np.dstack([C_*al,al*255]).astype(np.float32),B)
            x0,y0,x1,y1,L,B=s.dr;gx,gy=np.meshgrid(np.arange(x1-x0,dtype=np.float32),np.arange(y1-y0,dtype=np.float32));u=np.clip((gx-30+(gy-20)*.35)/90,0,1);o=cv2.remap(L,gx+1.6*u*np.sin(u*6-T*5.5+1),gy+4.5*u*np.sin(u*6-T*5.5),cv2.INTER_LINEAR);F=F.copy();F[y0:y1,x0:x1]=B*(1-o[...,3:]/255)+o[...,:3]
        return cv2.warpAffine(F,aff(z0+vz*t,540,960,0,cx,cy),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    def malik(s,T,t,fond,geste,gl,m,pose_,cadre,clins=()):
        """pose_ : tour, pen, hoche, rg ; cadre : échelle, haut (y du sommet du crâne)"""
        b=max([(1-abs(t-c)/.075 if t<c else 1-(t-c)/.15) for c in clins if -.075<t-c<.15]+[0]);m={k:round(v,2) for k,v in m.items() if abs(v)>.004}
        if m.get('_bas'):m.update(eyeBlink=min(1,b*1.15),eyeLookDown=.536) # tête penchée vers le téléphone : bibliothèque à part
        else:m['eyeBlink']=min(1,b*1.15)
        q=dict(m=m,g=gl,gl=gl,geste=geste,resp=.9*math.sin(2*math.pi*T/3.6),tour=1.3*math.sin(T*.95+.4)+pose_.get('tour',0),pen=1.0*math.sin(T*.8+1.2)+pose_.get('pen',0),hoche=.7*math.sin(T*1.3)+pose_.get('hoche',0),torse=1.4*math.sin(T*.7),pt=.9*math.sin(T*.6+.6));rg=pose_.get('rg',(0,0))
        if not m.get('_bas'):q['rg']=[round(rg[0]-q['tour']*.8,1),round(rg[1]+q['hoche']*.8,1)]
        o=(s.bp if m.get('_bas') else s.b).image(q);z,y=cadre;D=s.fond(fond,t,1.10,dy=30);return pose(D,o,aff(z*(1+.010*t),540,y,0,705,110),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
INQ=dict(browInnerUp=.55,mouthFrown=.28,mouthPress=.10)
def plan(p,T,t,i):
    """image 3D à l'instant t de la scène i ; renvoie aussi le début du plan (petit coup de zoom à chaque coupe)"""
    d=lambda n,e:Q[n]+e
    if i==0:
        if t<2.2:g=.35+.65*ra(t,-.25,1.05);k=ra(t,.9,1.5);return p.malik(T,t,'salon','tel',g,dict({a:v*k for a,v in INQ.items()},_bas=1),dict(hoche=-2+2*ra(t,.0,1.0),tour=-1),(.80,640),(.45,1.75)),0
        return p.pov(T,t-2.2,'faux',bas=165),2.2
    if i==1:
        c=d('comment2',-.15)
        if t<2.0:k=ra(t,.5,1.2);return p.malik(T,t,'salon','tel',1.,dict(INQ,browInnerUp=.45+.15*k,_bas=1),dict(tour=-1,pen=1.6*k),(.92,560),(.70,)),0
        if t<c:return p.pov(T,t-1.2,'faux'),2.0
        return p.tels(T,t-c,[('faux',286,.94,-3,0,0,-520),('vrai',794,.94,3,1,0,520)]),c
    if i==2:
        c=d('numeros3',-.1);u=d('1789',1.0)
        if t<c:return p.pov(T,t,f'nom{round(T*FPS)}' if t>Q['nom']-.35 else 'vrai'),0
        # le premier glisse à gauche quand le second arrive
        k=eo((t-u)/.45);return p.tels(T,t-c,[('n1',540-254*k,.94,-2.5*k,0,0,0),('n2',794,.94,2.5,1,u-c,560)]),c
    if i==3:
        c=d('elle4',-.1)
        if t<c:k=ra(t,.75,1.1);return p.malik(T,t,'cuisine','tel',1.,dict(mouthSmile=.10+.24*k,cheekSquint=.18*k,browOuterUp=.12*k,_bas=1),dict(hoche=2.6*bosse(t,1.32,.16)+1.6*bosse(t,1.75,.16),tour=-1),(.86,600),(.82,)),0
        return p.carteb(T,t-c),c
    if i==4:
        c=d('obtenir5',-.2)
        return (p.plaque('mairie',T,t,1.0,.028,540,1000),0) if t<c else (p.plaque('radio',T,t-c,1.0,.022,540,1000),c)
    if i==5:
        c=d('recevoir6',-.3)
        if t<c:return p.pov(T,t,f'adr{round(T*FPS)}'),0
        t-=c;return p.malik(T,t,'salon','tel',1.,dict(mouthSmile=.34,cheekSquint=.24,browOuterUp=.12,browInnerUp=.08),dict(tour=-1.+3.5*bosse(t,1.0,.5),pen=1.5,hoche=2.4*bosse(t,1.7,.18)),(.84,640),(.55,2.3)),c
    if i==6:
        a,b=d('b1',-.15),d('b2',-.1)
        if t<a:return p.malik(T,t,'salon','tel',1.,dict(INQ,_bas=1),dict(pen=1.8*ra(t,.1,.8),tour=-1.5+3*bosse(t,.75,.3)),(.92,560),(.8,)),0
        if t<b:return p.pov(T,t-a,'faux',.12),a
        return p.pov(T,t-b,'inconnu'),b
    if i==7:return p.tels(T,t+1,[('faux',540,.74,0,0,0,0)],1085),0
    if i==8:
        tp=Q['partage'];k=ra(t,tp-.5,tp+.05);g=ra(t,tp-.35,tp+.75);s=.10+.28*k
        return p.malik(T,t,'salon','pouce',g,dict(mouthSmile=.16+.20*k,cheekSquint=.08+.18*k,eyeSquint=.03+.05*k,browOuterUp=.10*bosse(t,tp+.6,.5)),dict(tour=-1.2*k,pen=1.6*k,hoche=2.4*bosse(t,tp+.85,.24)+1.4*bosse(t,tp+1.5,.24)),(.74+.06*k,980-400*k),(.9,2.6,4.6,6.9,8.4)),0
def image(p,k):
    T=k/FPS;i=max(j for j,s in enumerate(S) if s<=T+1e-6);t=T-S[i];D,t0=plan(p,T,t,i);q=t-t0
    if q<.2 and k>3:D=cv2.warpAffine(D.astype(np.float32),aff(1+.04*(1-q/.2)**2,W/2,H/2,0,W/2,H/2),(W,H),borderMode=cv2.BORDER_REPLICATE)
    h=cv2.imread(f'{HAB}/h{k:05d}.png',cv2.IMREAD_UNCHANGED);a=h[...,3:].astype(np.float32)/255;return np.clip(D*(1-a)+h[...,:3]*a+.5,0,255).astype(np.uint8)
_p=None
def bloc(a):
    d,f,o=a;
    for z in(_p.b,_p.bp):z.dic['bouche'].update(prec=None,suite=False);z.dic['yeux']['prec']=None
    x=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for k in range(d,f):x.stdin.write(image(_p,k).tobytes())
    x.stdin.close();assert x.wait()==0;return o
if __name__=='__main__':
    t0=time.time();_p=Plans()
    if sys.argv[1:]:
        for x in sys.argv[1:]:cv2.imwrite(f'ep77/v/{float(x):05.2f}.jpg',image(_p,round(float(x)*FPS)),[1,92])
        print('ok',round(time.time()-t0,1));sys.exit()
    from multiprocessing import get_context
    B=[(d,min(N,d+45),f'ep77/b/{d:05d}.mp4') for d in range(0,N,45)];os.makedirs('ep77/b',exist_ok=True)
    with get_context('fork').Pool(4) as P:R=P.map(bloc,B,chunksize=1)
    open('ep77/b/l.txt','w').write(''.join(f"file '{os.path.abspath(r)}'\n" for r in R));os.makedirs('ep77/out',exist_ok=True);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','ep77/b/l.txt','-c','copy','ep77/out/video.mp4'],check=True);print(N,'images montées en',round(time.time()-t0,1),'s')
