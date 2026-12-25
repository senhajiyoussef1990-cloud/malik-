"""fond fixe propre + personnage, contrôle des images, voix, vidéo 1080x1920"""
import os,sys,json,subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,binary_dilation,binary_opening
D='clip';L=sorted(f for f in os.listdir(D) if f.endswith('.png') and len(f)==8);A=np.stack([np.asarray(Image.open(f'{D}/{f}').convert('RGB')) for f in L]).astype(np.float32);print(len(L),A.shape)
F=np.median(A,axis=0);P=np.asarray(Image.open('fond.png').convert('RGB')).astype(np.float32)
os.makedirs('mont',exist_ok=True);pr=None
for i in range(len(A)):
    m=np.abs(A[i]-P).max(2)>16;m=binary_opening(m,iterations=2);m=binary_dilation(m,iterations=16);w=gaussian_filter(m.astype(np.float32),5)[...,None];q=A[i]*w+P*(1-w);Image.fromarray(np.clip(q,0,255).astype(np.uint8)).save(f'mont/{i:04d}.png')
d=np.abs(np.diff(A,axis=0)).mean((1,2,3));print('écart moyen entre images',d.round(2).tolist());print('images suspectes',np.where(d>4*np.median(d))[0].tolist())
t=json.load(open('../n/EP065/timing.json'));
import wave;w=wave.open('../n/EP065/voix/s10.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16);on=np.argmax(np.abs(x)>.02*32768)/w.getframerate();dec=t['captions'][-4]['s']-53.75-on;print('décalage voix',round(dec,3))
af=f'adelay={int(dec*1000)}|{int(dec*1000)}' if dec>=0 else f'atrim=start={-dec},asetpts=PTS-STARTPTS'
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','24','-i','mont/%04d.png','-i','../n/EP065/voix/s10.wav','-filter_complex',f'[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,format=yuv420p[v];[1:a]{af},apad[a]','-map','[v]','-map','[a]','-t',str(len(L)/24),'-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart','essai_3d.mp4'],check=True)
