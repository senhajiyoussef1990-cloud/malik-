# Montage « motion manga » : images-clés + caméra + effets, sur l'audio d'origine.
# montage.py seq.json DOSSIER_CLES episode.json son.wav SORTIE.mp4
import json, sys, subprocess, math, random
import numpy as np
from PIL import Image, ImageFilter
seq=json.load(open(sys.argv[1])); D=sys.argv[2]; ep=json.load(open(sys.argv[3])); son=sys.argv[4]; out=sys.argv[5]
W,H,FPS=1080,1920,30
T={p['id']:p for p in ep['plans']}
t0=T[seq[0]['id']]['debut']; fin=T[seq[-1]['id']]['debut']+T[seq[-1]['id']]['duree']
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-ss',str(t0),'-t',str(fin-t0),'-i',son,'-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W]; vign=(1-0.35*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2).clip(0,1)**1.5)[...,None]
def ease(u): return u*u*(3-2*u)
for p in seq:
    d=T[p['id']]['duree']; n=round(d*FPS)
    im=Image.open(f"{D}/{p['id']}_{p.get('choix',0)}.png").convert('RGB')
    base=im.resize((int(W*1.0),int(W*im.height/im.width)),Image.LANCZOS)
    if base.height<H: base=im.resize((int(H*im.width/im.height),H),Image.LANCZOS)
    bw,bh=base.size
    z0,z1=p.get('zoom',[1.0,1.12]); (x0,y0),(x1,y1)=p.get('pan',[[.5,.5],[.5,.5]])
    for f in range(n):
        u=ease(f/max(1,n-1)); z=z0+(z1-z0)*u
        cw,ch=W/z,H/z; cx=(x0+(x1-x0)*u)*bw; cy=(y0+(y1-y0)*u)*bh
        if p.get('tremble'): cx+=random.uniform(-1,1)*p['tremble']; cy+=random.uniform(-1,1)*p['tremble']
        cx=min(max(cx,cw/2),bw-cw/2); cy=min(max(cy,ch/2),bh-ch/2)
        fr=base.transform((W,H),Image.EXTENT,(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2),Image.BICUBIC)
        a=np.asarray(fr).astype(np.float32)
        if p.get('flash') and f<6: a=a+(255-a)*(1-f/6)
        if f<3 and p is not seq[0] and p.get('coupe','net')=='blanc': a=a+(255-a)*(1-f/3)
        a=a*vign; a+=np.random.normal(0,3,a.shape[:2])[...,None]
        ff.stdin.write(a.clip(0,255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print('ok',out,round(fin-t0,2))
