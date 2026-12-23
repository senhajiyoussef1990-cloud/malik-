# film.py : essai Mireille, vraies photos (de la bonne espèce) + vraies vidéos ; chaque plan est calé sur le mot prononcé
import cv2,numpy as np,subprocess,json,sys,os
from PIL import Image,ImageDraw,ImageFont
SB='/home/user/malik-/super_betes/';VX=SB+'ep02_les_arnaqueurs/voix/';W,H,FPS=1920,1080,24;PRED=os.environ.get('PRED','11402642')
D={k:json.load(open(VX+'repliques.json'))[k]['duree'] for k in ('s1_00','s1_01','s1_02','s1_03')}
O={};t=.8
for k in D: O[k]=t;t+=D[k]+.55
FIN=t+.6
# (réplique, début dans la réplique, source, option) ; photo : (cx,cy,zoom) début -> fin ; vidéo : seconde de départ, (cx,cy,zoom)
P=[('s1_00',-.8,'1472082',0,(.5,.5,1)),('s1_00',3.9,'1472082',5,(.56,.5,2.3)),('s1_00',6.2,'3064752',3,(.5,.5,1)),
('s1_00',10.0,'06',(.5,.53,1.0),(.5,.5,1.5)),('s1_00',14.3,'09',(.45,.55,1.0),(.42,.3,1.7)),('s1_00',18.5,'1472082',9,(.5,.5,1.25)),
('s1_00',22.4,'08',(.5,.5,1.0),(.5,.4,1.25)),('s1_00',25.2,'02',(.5,.5,1.0),(.5,.45,1.2)),('s1_00',28.0,'00',(.5,.5,1.35),(.45,.5,1.0)),('s1_00',31.7,'05',(.5,.5,1.05),(.5,.42,1.4)),
('s1_01',-.2,'01',(.5,.5,1.3),(.5,.5,1.0)),('s1_01',3.5,'04',(.5,.45,1.0),(.5,.7,1.0)),('s1_01',8.3,'07',(.5,.5,1.0),(.52,.4,1.4)),('s1_01',12.6,PRED,2,(.5,.5,1)),('s1_01',14.9,'03',(.45,.5,1.0),(.42,.35,1.4)),('s1_01',17.5,'02',(.45,.45,1.6),(.6,.55,1.3)),('s1_01',21.7,'09',(.42,.33,1.9),(.45,.4,1.4)),
('s1_02',-.2,'03',(.45,.3,1.7),(.45,.4,1.3)),('s1_02',1.8,PRED,6,(.5,.5,1)),('s1_02',3.5,'05',(.5,.5,1.5),(.5,.5,1.0)),('s1_02',6.4,'3765025',1,(.5,.5,1.15)),('s1_02',9.2,'3765024',0,(.5,.42,1.5)),('s1_02',12.2,'3064752',6,(.5,.5,1.1)),('s1_02',14.2,'1494266',4,(.6,.7,1.4)),('s1_02',16.9,'07',(.5,.3,1.7),(.5,.45,1.2)),('s1_02',18.6,'09',(.42,.35,1.4),(.42,.28,2.0)),
('s1_03',-.2,'08',(.4,.3,1.5),(.5,.5,1.05)),('s1_03',2.0,'17841948',4.6,(.5,.5,1)),('s1_03',8.0,'06',(.5,.5,1.5),(.5,.53,1.1)),('s1_03',9.8,'00',(.25,.3,1.9),(.75,.3,1.9)),('s1_03',12.2,'13548382',4,(.5,.5,1)),('s1_03',15.0,'13548382',14,(.5,.5,1.2))]
T=[(('s1_00',22.7),2.6,'MIREILLE','Pieuvre mimétique  ·  Indonésie'),(('s1_00',28.2),3.0,'1998','l’année de sa découverte'),(('s1_02',7.4),3.0,'RASCASSE VOLANTE','épines venimeuses'),(('s1_02',18.9),2.0,'C’EST DU BLUFF',''),(('s1_03',5.4),2.3,'FAÇON POISSON PLAT','bras collés, corps aplati'),(('s1_03',13.0),3.2,'SERPENT DE MER','rayé, et très venimeux')]
S=[max(0,O[k]+a) for k,a,*_ in P]+[FIN]
def pol(v,s): f=ImageFont.truetype(SB+'anim/fonts/Montserrat.ttf',s);f.set_variation_by_axes([v]);return f
def calque(a,b):
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);d.rectangle((120,872,125,968 if b else 940),fill=(233,178,74,255))
    for u,x in ((3,(0,0,0,150)),(0,(255,255,255,255))): d.text((148+u,866+u),a,font=pol(900,58),fill=x);d.text((150+u,934+u),b,font=pol(600,30),fill=x)
    return np.array(im).astype(np.float32)
L=[(O[k]+a,O[k]+a+d,calque(x,y)) for (k,a),d,x,y in T];LO=Image.new('RGBA',(W,H));ImageDraw.Draw(LO).text((1640,58),'SUPER-BÊTES',font=pol(900,26),fill=(255,255,255,170));LO=np.array(LO).astype(np.float32)
def pose(im,c,a): m=c[...,3:]/255*a;return im*(1-m)+c[...,2::-1]*m
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);R=np.random.default_rng(4);PX=R.random((110,4))
def cadre(c,h,w):
    cw=min(w,h*W/H)/c[2];ch=cw*H/W;x=min(max(c[0]*w-cw/2,0),w-cw);y=min(max(c[1]*h-ch/2,0),h-ch);return x,y,cw/W
def photo(f,n):
    I=cv2.imread(f'photos/hd/{f}.jpg')
    def g(i,c0,c1,t):
        k=i/max(1,n-1);k=.5*k+.5*k*k*(3-2*k);x,y,e=cadre([u*(1-k)+v*k for u,v in zip(c0,c1)],*I.shape[:2]);U=(XX-W/2)/W;V=(YY-H/2)/H;r=np.clip(np.hypot(U,V)*1.7,0,1)   # houle : les bras ondulent, le centre bouge peu
        dx=(2+9*r)*np.sin(t*1.5+V*7+U*3);dy=(1.5+7*r)*np.sin(t*1.25+U*8+1);return cv2.remap(I,(x+(XX+dx)*e).astype(np.float32),(y+(YY+dy)*e).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    return g
def particules(im,t):
    c=np.zeros((H//2,W//2),np.float32)
    for a,b,z,q in PX: cv2.circle(c,(int(((a*W+18*t*(z+.3)+15*np.sin(t*.7+q*6))%W)/2),int(((b*H+7*t*(z+.2)+10*np.sin(t*.5+q*9))%H)/2)),1+int(z*2),float(.10+.14*(1-z)),-1,cv2.LINE_AA)
    c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.3),(W,H))[...,None];l=1+.05*np.sin(XX/170+t*.8+np.sin(YY/140+t*.6)*1.5)[...,None];return im*l+c*np.array([215,225,205],np.float32)
def main(ks,out):
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','veryfast','-threads','2','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for k in ks:
        _,_,f,a,b=P[k];i0,i1=round(S[k]*FPS),round(S[k+1]*FPS);n=i1-i0;ph=len(f)==2
        if ph: g=photo(f,n)
        else: v=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(a),'-i',f'clips/{f}.mp4','-vf',f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}','-frames:v',str(n),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
        for i in range(n):
            t=(i0+i)/FPS
            if ph: im=particules(g(i,a,b,t),t)
            else:
                q=v.stdout.read(W*H*3);z=np.frombuffer(q,np.uint8).reshape(H,W,3) if len(q)==W*H*3 else z;x,y,e=cadre((b[0],b[1],b[2]*(1+.04*i/n)),H,W);im=cv2.warpAffine(z,np.array([[e,0,x],[0,e,y]],np.float32),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP).astype(np.float32)
            for a_,b_,c in L:
                if a_<=t<=b_: im=pose(im,c,min(1,(t-a_)/.35,(b_-t)/.35))
            im=pose(im,LO,1)*min(1,t/.7)*min(1,max(0,(FIN-t)/.9));ff.stdin.write(np.clip(im,0,255).astype(np.uint8).tobytes())
    ff.stdin.close();ff.wait()
def son():
    e=[];c=['ffmpeg','-v','error','-y'];F=''
    for i,k in enumerate(D): c+=['-i',VX+k+'.mp3'];F+=f'[{i}:a]aresample=48000,adelay={int(O[k]*1000)}:all=1[a{i}];';e.append(f'[a{i}]')
    c+=['-stream_loop','-1','-i',SB+'musique_libre/Sneaky Adventure.mp3','-f','lavfi','-i','anoisesrc=color=brown:amplitude=0.25:sample_rate=48000'];F+=f'[4:a]aresample=48000,volume=-21dB,afade=t=out:st={FIN-2}:d=2[m];[5:a]lowpass=f=380,tremolo=f=0.15:d=0.5,volume=-17dB[u];'+''.join(e)+f'[m][u]amix=inputs=6:normalize=0:duration=longest,atrim=0:{FIN},loudnorm=I=-16:TP=-1.5,aresample=48000[o]'
    subprocess.run(c+['-filter_complex',F,'-map','[o]','-t',str(FIN),'son.wav'],check=True)
if __name__=='__main__':
    if sys.argv[1]=='son': son()
    else: main(range(int(sys.argv[1]),int(sys.argv[2])),sys.argv[3])
