"""derive.py NN… : écart de couleur entre images/ et nettes/ pour chaque image (moyenne/90e centile, Lab). Au-dessus de 6 : passer recolore.py puis levres.py"""
import sys,glob,os,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'.')
def lab(f):
    i=Image.open(f);i.draft('RGB',(300,500));return np.asarray(i.convert('RGB').resize((36,63)).convert('LAB') if False else __import__('PIL.ImageCms',fromlist=['x']).profileToProfile(i.convert('RGB').resize((36,63),Image.BOX),S,L,outputMode='LAB')).astype(np.int16)
from PIL import ImageCms
S=ImageCms.createProfile('sRGB');L=ImageCms.createProfile('LAB')
def ecart(k):
    e,c=k; a,b=lab(f'../ep{e}/images/{c}.jpg'),lab(f'../ep{e}/nettes/{c}.jpg')
    # PIL LAB : a,b codés en int8 complément
    A=a[...,1:].astype(np.int8).astype(float);B=b[...,1:].astype(np.int8).astype(float); d=np.hypot(*(np.moveaxis(A-B,-1,0))); return round(float(d.mean()),1),round(float(np.percentile(d,90)),1),c
for e in sys.argv[1:]:
    K=[(e,os.path.basename(f)[:-4]) for f in sorted(glob.glob(f'../ep{e}/nettes/*.jpg')) if os.path.exists(f'../ep{e}/images/{os.path.basename(f)}')]
    with ThreadPoolExecutor(3) as T: R=sorted(T.map(ecart,K),reverse=True)
    print(e,'moyenne',round(np.mean([r[0] for r in R]),1),'| >6 :',sum(r[0]>6 for r in R),'/',len(R),' '.join(f'{c}:{m}/{p}' for m,p,c in R if m>5 or p>10))
