# raccord.py dossier image : colle l'animal sur le décor -> nt/comp.png, écart au bord
import sys, subprocess, numpy as np; from PIL import Image
R,i=sys.argv[1],int(sys.argv[2]); z=list(map(float,open(f'{R}/animal/{i:04d}.txt').read().split())); A=Image.open(f'{R}/animal/{i:04d}'+('.png' if __import__('os').path.exists(f'{R}/animal/{i:04d}.png') else '.webp')+f'').convert('RGB')
subprocess.run(f'ffmpeg -v error -y -i {R}/decor/0040.png -pix_fmt rgb24 nt/d8.png',shell=True); D=Image.open('nt/d8.png').convert('RGB'); X,Y=D.size; x,y=round(z[0]*X),round((1-z[3])*Y); C=D.copy(); C.paste(A,(x,y)); C.save('nt/comp.png')
a=np.asarray(A,float); d=np.asarray(D,float)[y:y+a.shape[0],x:x+a.shape[1]]; e=np.abs(a-d).mean(2); s=a-d
print(R,i,A.size,*('%s moy %.1f max(60px) %.1f'%(n,np.abs(l).mean(),max(np.abs(np.convolve(l[:,c],np.ones(60)/60,'valid')).max() for c in range(3)))+' |' for n,l,ok in (('g',s[:,:4].mean(1),x>0),('d',s[:,-4:].mean(1),x+a.shape[1]<X),('h',s[:4].mean(0),y>0),('b',s[-4:].mean(0),y+a.shape[0]<Y)) if ok))
