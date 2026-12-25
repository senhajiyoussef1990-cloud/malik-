import sys; sys.path.insert(0,'.'); import subprocess, os, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
from fiches import *
import fenetres; fenetres.M=fenetres.masque()
import glob; F={a:glob.glob(f'films/Ep01_n{n}_*.mp4')[0][6:-4] for n,a in enumerate('josiane gerard jeanclaude bernard kevin sandrine'.split(),1) if glob.glob(f'films/Ep01_n{n}_*.mp4')}; G=sys.argv[1]; J=[]   # apercu.py animal : 6 instants par fiche
for a,L in FICHES.items():
    for x in L if a==G else []:
        if x[4]=='fenetre' and x[7][:5]=='photo' and not os.path.exists('photos/'+x[7][6:]): print('photo absente',x[7]); continue
        C=carte(x); J+=[(a,x,C,x[0]+.4+(x[1]-x[0]-.8)*u/5) for u in range(6)]
def un(q):
    a,x,C,t=q; b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f'films/{F[a]}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    im=np.frombuffer(b,np.uint8).reshape(1080,1920,3).astype(np.float32); pose(im,x,C,t-x[0]); return Image.fromarray(im.clip(0,255).astype(np.uint8)).resize((400,225))
with ThreadPoolExecutor(4) as E: I=list(E.map(un,J))
P=Image.new('RGB',(2400,225*(len(I)//6)))
for i,m in enumerate(I): P.paste(m,(i%6*400,i//6*225))
P.save(f'k/fiches_{G}.jpg',quality=88)
