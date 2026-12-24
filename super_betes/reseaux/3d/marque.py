import sys; sys.path.insert(0,'../ep2')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from fiches import police, OR
def ouvre(n): return Image.open(f'b_{n}.png').convert('RGB')
def vif(m,s=1.12,c=1.08,l=1.08): return ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(m).enhance(s)).enhance(c)).enhance(l)
# --- profil : suricate, cadré pour le rond
m=ouvre('s'); a=np.asarray(m); h=170; a=np.concatenate([a[1:h+1][::-1],a]); u=np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(26))).astype(float); k=np.clip((h+36-np.arange(len(a)))/60,0,1)[:,None,None]; dist=np.clip((np.hypot(np.arange(a.shape[1])[None]-950,np.arange(len(a))[:,None]-(290+h))-262)/30,0,1)[...,None]; k=k*dist; m=Image.fromarray((a*(1-k)+u*k).astype(np.uint8))
CX,CY,R=int(sys.argv[1]),int(sys.argv[2])+h,int(sys.argv[3]); p=vif(m.crop((CX-R,CY-R,CX+R,CY+R)).resize((1024,1024),Image.LANCZOS))
y,x=np.mgrid[0:1024,0:1024]; r=np.hypot(x-512,y-512)/512; q=np.asarray(p).astype(float)*(1-.38*np.clip((r-.62)/.4,0,1)**1.5)[...,None]; p=Image.fromarray(q.astype(np.uint8)); p.save('photo_profil_3D.png')
s=Image.new('RGB',(900,520),(24,24,24))
for t,px in ((400,20),(176,450),(88,650),(40,760)):
    k=p.resize((t,t),Image.LANCZOS); ma=Image.new('L',(t*4,t*4)); ImageDraw.Draw(ma).ellipse((0,0,t*4,t*4),fill=255); s.paste(k,(px,60),ma.resize((t,t)))
s.save('profil_test.png')
# --- bannière 2560 x 1440 ; bande visible sur ordinateur y 508-931 ; zone sûre x 507-2053
W,H=2560,1440
P=[('m',950,500,.80,235,700),('g',1130,480,.74,745,360),('c',1010,270,.80,1830,330),('j',640,480,.86,2290,700)]   # image, centre source, échelle, centre x, largeur
P=[('g',1130,520,.80,600,640),('c',1010,330,.60,1885,400),('j',760,560,.60,2320,520)]
acc=np.zeros((H,W,3)); w=np.zeros((H,W,1)); fo=np.zeros((H,W,3)); fw=np.zeros((H,W,1)); X=np.arange(W)[None,:,None]; Y=np.arange(H)[:,None,None]
B=[('m',230),('g',760),('c',1800),('j',2330)]
for (n,sx,sy,e,cx,l) in P:
    im=vif(ouvre(n)); a=np.asarray(im.resize((int(1920*e),int(1080*e)),Image.LANCZOS)).astype(float); ox,oy=int(cx-sx*e),int(720-sy*e)
    L=np.zeros((H,W,3)); K=np.zeros((H,W,1)); x0,x1,y0,y1=max(0,ox),min(W,ox+a.shape[1]),max(0,oy),min(H,oy+a.shape[0]); L[y0:y1,x0:x1]=a[y0-oy:y1-oy,x0-ox:x1-ox]
    f=np.clip((l/2+70-abs(X-cx))/140,0,1); f=f*f*(3-2*f)
    if n=='g': f=np.where(X<cx,1,f)
    if cx>2100: f=np.where(X>cx,1,f)
    v=np.clip((Y-y0)/(14 if n=='c' else 170),0,1)*np.clip((y1-Y)/170,0,1); inn=((X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)); acc+=L*f*v*inn; w+=f*v*inn
    bl=np.asarray(im.filter(ImageFilter.GaussianBlur(60)).resize((W,H))).astype(float); g=np.exp(-((X-cx)/330)**2)+1e-6; fo+=bl*g; fw+=g
fond=fo/fw; k=np.clip(w,0,1); im=acc/np.maximum(w,1e-6)*k+fond*(1-k)
c=np.exp(-(np.abs(X-1285)/430)**6)*.82; im=im*(1-c)+np.array([13,22,18])*c                  # centre sombre pour le titre
v=np.clip((abs(Y-720)-330)/390,0,1); im*=1-.45*v
b=Image.fromarray(im.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(b)
def titre(d,cx,cy,q=1):
    f=police('Black',int(118*q)); f2=police('SemiBold',int(35*q)); f3=police('Black',int(25*q))
    d.text((cx,cy-26*q),'SUPER-BÊTES',font=f,fill=(255,255,255),anchor='mm'); u=d.textlength('SUPER-BÊTES',font=f)/2
    d.rounded_rectangle((cx-60*q,cy+50*q,cx+60*q,cy+57*q),4,fill=OR); d.text((cx,cy+94*q),'Les vrais super-pouvoirs des animaux',font=f2,fill=(232,236,230),anchor='mm'); d.text((cx,cy+142*q),'UN ÉPISODE CHAQUE DIMANCHE',font=f3,fill=OR,anchor='mm')
fond_sans=b.copy(); titre(d,1268,700); b.save('banniere_youtube_3D.png'); b.convert('RGB').save('banniere_youtube_3D.jpg',quality=94)
f=fond_sans.crop((160,268,2400,268+853)).resize((1640,624),Image.LANCZOS); f=fond_sans.crop((92,275,2448,275+896)).resize((1640,624),Image.LANCZOS); titre(ImageDraw.Draw(f),(1268-92)*1640/2356,300,.72); f.save('couverture_facebook_3D.png')
t=b.convert('RGB').resize((1280,720)); e=ImageDraw.Draw(t); e.rectangle((0,254,1279,465),outline='red'); e.rectangle((253,254,1026,465),outline='yellow'); t.save('ban_test.png')
