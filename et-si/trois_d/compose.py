"""assemble un plan à partir de la bibliothèque : quelques dixièmes de seconde par image au lieu de 35 s"""
import os
for _v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ.setdefault(_v,'1') # sinon les processus se gênent (5 fois plus lent)
import os,json,math,sys,time,subprocess,numpy as np,cv2
from scipy.spatial import Delaunay
from scipy.interpolate import LinearNDInterpolator
cv2.setNumThreads(1)
def lire(f):a=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a # prémultiplié
def fondu(h,w,b=(26,26,26,26)):
    x=np.arange(w);y=np.arange(h);s=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1));m=np.minimum(s(x/b[0]),s((w-1-x)/b[1]))[None]*np.minimum(s(y/b[2]),s((h-1-y)/b[3]))[:,None];return m.astype(np.float32)[...,None]
class Biblio:
    def __init__(s,qui='MALIK',geste='pouce',base='bib',larges=None,corps=None):
        D=f'{base}/{qui}/';s.J=json.load(open(D+'bib.json'));g=np.load(D+'geo.npz');s.P=g['P'];s.w=g['w'];s.M=g['M'];s.n=[str(x) for x in g['noms']];s.K=g['K'].astype(float);s.piv=g['pivot'];s.W,s.H=s.J['W'],s.J['H'];s.W0=s.W;s.off=0
        if larges:s.W=1520;s.off=(1520-s.W0)/2;s.J['boites']={k:[int(v[0]+s.off),v[1],int(v[2]+s.off),v[3]] for k,v in s.J['boites'].items()};s.J['iris']=[[[c[0]+s.off,c[1]],r] for c,r in s.J['iris']]
        for v in s.J['yeux'].values():
            if 'regard' in v:v['eyeLookDown']=-v.pop('regard')[1]/28
        s.ch=g['cheveux'];s.ti=g['tissu'].astype(float)
        # tissu : seulement la face avant, sinon le dos (qui bouge autrement) fait onduler l'image
        q=(s.proj(s.ti)/45).round().astype(int);k=q[:,0]*1000+q[:,1];s.ti=s.ti[[j for j in range(len(k)) if s.ti[j,1]<s.ti[np.abs(q-q[j]).max(1)<=1,1].min()+.035]]
        s.p2=s.proj(s.P);s.d2=np.array([s.proj(s.P+k)-s.p2 for k in s.K]);B=s.J['boites'];s.B=B
        x0,y0,x1,y1=B['tete'];t=lire(D+'tete.png');s.corps=[];s.gestes={};m=None
        for ge in larges or ():
            L_=[];i=0
            while os.path.exists(f'{base}/{corps or qui}/l_{ge}_{i:02d}.png'):
                c=lire(f'{base}/{corps or qui}/l_{ge}_{i:02d}.png');m=fondu(y1-y0,x1-x0,(4,4,4,60)) if m is None else m;c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-m)+t*m;L_.append(np.clip(c,0,255).round().astype(np.uint8));i+=1
            s.gestes[ge]=L_
        i=0
        while not larges and os.path.exists(D+f'{geste}_{i:02d}.png'):
            c=lire(D+f'{geste}_{i:02d}.png');m=fondu(y1-y0,x1-x0,(4,4,4,60));c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-m)+t*m;s.corps.append(np.clip(c,0,255).round().astype(np.uint8));i+=1
        s.dic={}
        # ouverture de la bouche : deux points voisins au milieu, un sur chaque lèvre
        dj=s.d2[s.n.index('jawOpen')];c=np.where((np.abs(s.P[:,0])<.005)&(s.p2[:,1]>s.B['bouche'][1]+60)&(s.p2[:,1]<s.B['bouche'][1]+230))[0];c=c[np.argsort(s.p2[c,1])];j=int(np.argmax(np.diff(dj[c,1])));s.lev=(c[j],c[j+1])
        s.pxm=s.J['iris'][0][1]/.0061
        for z,pre,L in(('bouche','b_',s.J['bouches']),('yeux','y_',s.J['yeux'])):
            x0,y0,x1,y1=B[z];sel=np.where((s.p2[:,0]>x0-20)&(s.p2[:,0]<x1+20)&(s.p2[:,1]>y0-20)&(s.p2[:,1]<y1+20))[0]
            s.ouv=lambda p:p[s.lev[1],1]-p[s.lev[0],1];bord=np.array([[x,y] for x in np.linspace(x0-30,x1+30,9) for y in(y0-30,y1+30)]+[[x,y] for y in np.linspace(y0,y1,7) for x in(x0-30,x1+30)]);E=[]
            for nom,m in L.items():
                f=D+pre+nom+'.png'
                if os.path.exists(f):E.append((nom,s.pose2(m)[sel],lire(f),s.ouv(s.pose2(m))))
            c=s.p2[sel];cible=np.abs(s.vec(dict(jawOpen=1,mouthPucker=1,mouthStretch=1)) if z=='bouche' else s.vec(dict(eyeBlink=1)))[sel].sum(1);s.dic[z]=dict(sel=sel,bord=bord,E=E,poids=cible/cible.sum(),prec=None,box=(x0,y0,x1,y1),m=fondu(y1-y0,x1-x0,(24,24,52,30) if z=='bouche' else (24,24,30,52)))
        gx,gy=np.meshgrid(np.arange(-6,s.W+7,6),np.arange(-6,s.H+7,6));s.gx,s.gy=gx,gy;s.mx,s.my=np.meshgrid(np.arange(s.W,dtype=np.float32),np.arange(s.H,dtype=np.float32))
        R=np.concatenate([s.P[::3],s.ch,s.ti]);wt=np.concatenate([s.w[::3],np.ones(len(s.ch)),np.zeros(len(s.ti))]);q=s.proj(R);ok=(q[:,0]>-80)&(q[:,0]<s.W+80)&(q[:,1]>-80)&(q[:,1]<s.H+120);s.R,s.wt=R[ok],wt[ok]
        # halo autour de la tête : suit la tête pour ne pas couper les cheveux
        c=s.R[s.wt>.99].mean(0);a=np.linspace(-.15,math.pi+.15,26);h=np.stack([c[0]+.17*np.cos(a),np.full(26,c[1]),c[2]+.05+.19*np.sin(a)],1);s.R=np.r_[s.R,h];s.wt=np.r_[s.wt,np.ones(26)]
        s.r2=s.proj(s.R);_,u=np.unique((s.r2/5).round().astype(int),axis=0,return_index=True);s.R,s.wt,s.r2=s.R[u],s.wt[u],s.r2[u];s.bord=np.array([[x,y] for x in np.linspace(-200,s.W+200,8) for y in(-200,s.H+200)]+[[x,y] for y in np.linspace(-200,s.H+200,10) for x in(-200,s.W+200)],float)
    def proj(s,P):h=np.c_[P,np.ones(len(P))]@s.M.T;return np.stack([(h[:,0]/h[:,3]+1)/2*s.W0+s.off,(1-h[:,1]/h[:,3])/2*s.H],1)
    def vec(s,m):
        v=np.zeros((len(s.P),2))
        for k,x in m.items():
            if k[0]=='_':continue
            for n in((k+'Left',k+'Right') if k+'Left' in s.n else (k,)):
                if x:v+=s.d2[s.n.index(n)]*x
        return v
    def pose2(s,m):return s.p2+s.vec(m)
    def patch(s,z,m,regard=None):
        # même expression que juste avant : on garde l'image déjà faite
        c=(tuple(sorted((k,round(float(v),3)) for k,v in m.items() if k.startswith(('mouth','jaw','cheek') if z=='bouche' else ('eye','brow','cheek','_bas')))),regard and tuple(np.round(regard['d'],1)));d=s.dic[z];M=d.setdefault('memo',{})
        if c not in M:
            if len(M)>60:M.clear()
            M[c]=s._patch(z,m,regard)
        return M[c]
    def _patch(s,z,m,regard=None):
        """image de la zone à la forme exacte demandée, à partir des deux images de base les plus proches"""
        d=s.dic[z];x0,y0,x1,y1=d['box'];T=s.pose2(m)[d['sel']];e=np.array([math.sqrt((((T-p)**2).sum(1)*d['poids']).sum()) for _,p,*_ in d['E']]);
        if z=='bouche':o=s.ouv(s.pose2(m));e=e+np.abs(np.array([x[3] for x in d['E']])-o)*.35
        bas=z=='yeux' and bool(m.get('_bas'))
        if z=='yeux':e=e+np.array([0 if n=='ferme' or n.startswith('bas')==bas else 99 for n,*_ in d['E']])
        w=np.exp(-e/.9)/(e+.3);k=np.argsort(-w)[:2];q=np.zeros(len(e));q[k]=np.maximum(w[k]-np.sort(w)[-3]*.98,1e-6);q/=q.sum()
        # pas de saut d'une image de base à l'autre
        cl=m.get('eyeBlink',0) if z=='yeux' else 0
        if cl>.12 or bas: # clignement : une seule image de base à la fois, sinon l'œil se dédouble
            q[:]=0;q[int(np.argmin([abs(cl-s.J['yeux'][n].get('eyeBlink',0))+(9 if n in('grand','plisse') or n!='ferme' and n.startswith('bas')!=bas else 0) for n,*_ in d['E']]))]=1;regard=None
        elif d['prec'] is not None and not (z=='yeux' and d.get('cl',0)>.12):q=.55*q+.45*d['prec']
        d['cl']=cl
        d['prec']=q.copy();k=[i for i in np.argsort(-q)[:3] if q[i]>.03];seul=None
        if z=='bouche': # lèvres et dents : une seule image de base (la plus proche), sinon les dents s'étirent et se dédoublent
            seul=int(np.argmin(e));a=d.get('seul') if d.get('suite') else None
            if a is not None and e[a]<e[seul]*1.12+.05:seul=a
            d['seul']=seul;d['suite']=True
            if seul not in k:k.append(seul);q[seul]=max(q[seul],.03)
        q=q[k]/q[k].sum();pa=2;gx,gy=np.meshgrid(np.arange(x0,x1+pa,pa),np.arange(y0,y1+pa,pa));A=np.r_[T,d['bord']]
        add=[];src=[]
        if regard is not None:
            for c,rr in regard['yeux']:
                for dx in(-1,0,1):src.append([c[0]+dx*rr,c[1]]);add.append([c[0]+dx*rr+regard['d'][0],c[1]+regard['d'][1]])
            A=np.r_[A,add]
        tri=Delaunay(A);out=0;net=None;g=np.stack([gx.ravel(),gy.ravel()],1)
        for i,p in zip(k,q):
            S=np.r_[d['E'][i][1],d['bord']]
            if add:S=np.r_[S,src]
            F=LinearNDInterpolator(tri,S-A)(g).reshape(*gx.shape,2);F=np.nan_to_num(F).astype(np.float32);F=cv2.GaussianBlur(F,(0,0),.8);F=cv2.resize(F,(gx.shape[1]*pa,gx.shape[0]*pa),interpolation=cv2.INTER_LINEAR)[:y1-y0,:x1-x0]
            yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32);u=cv2.remap(d['E'][i][2],xx+F[...,0],yy+F[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);out=out+p*u;net=u if i==seul else net
        if net is not None:
            r=np.hypot((xx-202)/78,(yy-134)/62);r=np.clip((1.45-r)/.45,0,1);r=(r*r*(3-2*r))[...,None];out=out*(1-r)+net*r
        return np.clip(out,0,255)
    def bouge(s,q):
        """tête (3 rotations autour de la nuque), balancement et respiration ; renvoie les points déplacés"""
        R=s.R;w=s.wt[:,None];ax=[math.radians(x) for x in(q['hoche'],q['pen'],q['tour'])];cx,sx,cy,sy,cz,sz=[f(a) for a in ax for f in(math.cos,math.sin)]
        r=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);d=R-s.piv;X=R+(d@r.T-d)*w
        b=.90;h=np.clip((R[:,2]-b)/.6,0,1.3)[:,None];a=math.radians(q.get('pt',0));t=math.radians(q.get('torse',0));dz=R[:,2:3]-b;X=X+np.c_[np.sin(a)*dz*h,0*dz,0*dz]
        X=X+np.c_[-(R[:,1:2])*math.sin(t)*h*.8,R[:,:1]*math.sin(t)*h*.8,0*dz];z=np.exp(-((R[:,2:3]-1.36)/.16)**2);X=X+q.get('resp',0)*np.c_[R[:,:1]*.006*z,0*z,.0022*np.clip((R[:,2:3]-1.2)/.2,0,1)];return X
    def image(s,q,fond=None,zoom=None):
        CO=s.gestes[q['geste']] if q.get('geste') else s.corps;g=q.get('gl',q['g'])*(len(CO)-1);i=int(round(g));C=CO[i].astype(np.float32);m=q['m']
        for z in('bouche','yeux'):
            x0,y0,x1,y1=s.dic[z]['box'];r=None
            if z=='yeux' and 'rg' in q:e=[math.radians(v) for v in q['rg']];r=dict(yeux=s.J['iris'],d=(math.sin(e[0])*s.J['oeil']*s.pxm,-math.sin(e[1])*s.J['oeil']*s.pxm))
            p=s.patch(z,m,r);f=s.dic[z]['m'];C[y0:y1,x0:x1]=C[y0:y1,x0:x1]*(1-f)+p*f
        T=s.proj(s.bouge(q));A=np.r_[T,s.bord];F=LinearNDInterpolator(Delaunay(A),np.r_[s.r2,s.bord]-A)(np.stack([s.gx.ravel(),s.gy.ravel()],1)).reshape(*s.gx.shape,2).astype(np.float32);F=cv2.GaussianBlur(np.nan_to_num(F),(0,0),2.2);F=cv2.resize(F,(s.gx.shape[1]*6,s.gx.shape[0]*6),interpolation=cv2.INTER_LINEAR)[8:8+s.H,8:8+s.W]
        o=np.clip(cv2.remap(C,s.mx+F[...,0],s.my+F[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
        if fond is None:return o
        return np.clip(o[...,:3]+fond*(1-o[...,3:]/255),0,255).astype(np.uint8)
_b=_f=None
def _bloc(a):
    """un morceau de vidéo par processus, écrit directement (rien ne transite par la mémoire commune)"""
    t=time.time();t1=time.process_time();qs,deb,f,F=a;_b.dic['bouche']['prec']=_b.dic['yeux']['prec']=None;_b.dic['bouche']['suite']=False;p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(F),'-i','-','-c:v','libx264','-threads','1','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
    for k,q in enumerate(qs):
        im=_b.image(q,_f)
        if k>=deb:p.stdin.write(im.tobytes())
    p.stdin.close();assert p.wait()==0;print(f[-10:],len(qs),'img',round(time.time()-t,1),'s, cpu',round(time.process_time()-t1,1),flush=True);return f
def video(jeu,fond,wav,dec,sortie,F=24,N=4,pas=48,qui='MALIK'):
    global _b,_f
    import tempfile,multiprocessing as mp
    t=time.time();_b=Biblio(qui);_f=cv2.imread(fond).astype(np.float32)
    with tempfile.TemporaryDirectory(dir='.') as D:
        L=[(jeu[max(0,i-4):i+pas],min(4,i),f'{D}/{i:06d}.mp4',F) for i in range(0,len(jeu),pas)]
        with mp.get_context('fork').Pool(N) as P:R=P.map(_bloc,L,chunksize=1)
        open(f'{D}/l.txt','w').write(''.join(f"file '{os.path.abspath(r)}'\n" for r in R));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{D}/l.txt','-i',wav,'-filter_complex',f'[1:a]adelay={int(max(0,dec)*1000)}:all=1,atrim=start={max(0,-dec)},asetpts=PTS-STARTPTS,loudnorm=I=-14.5:TP=-1.5,aresample=48000,apad[a]','-map','0:v','-map','[a]','-t',str(len(jeu)/F),'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',sortie],check=True)
    print(len(jeu),'images en',round(time.time()-t,1),'s')
