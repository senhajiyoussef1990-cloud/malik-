# nettete.py EP : agrandit et raffermit le trait (images/ -> nettes/, bouches/ -> bouches_n/)
import sys,glob,os,json
from multiprocessing import Pool
from PIL import Image,ImageFilter,ImageEnhance,ImageOps
ep=sys.argv[1]; R=f'../{ep}'
def net(im):
    im=im.resize((im.width*3//2,im.height*3//2),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(5,90,2)).filter(ImageFilter.UnsharpMask(1.6,110,2))
    im=Image.blend(im,ImageOps.autocontrast(im,cutoff=.4),.6); return ImageEnhance.Color(im).enhance(1.06)
def image(f):
    o=f.replace('/images/','/nettes/')
    if not(os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f)): net(Image.open(f)).save(o,quality=92)
def bouche(a):   # la bouche est posée sur l'image entière avant traitement : mêmes couleurs, aucun raccord visible
    k,s,b=a; im=Image.open(f'{R}/images/{k}.jpg').convert('RGB'); W,H=im.size; x,y,w,h=round(b[0]*W),round(b[1]*H),round(b[2]*W),round(b[3]*H)
    m=Image.open(f'{R}/bouches/{k}_{s}.png').resize((w,h),Image.LANCZOS); im.paste(m,(x,y),m); g=net(im); e=1.5
    z=g.crop((round(x*e),round(y*e),round((x+w)*e),round((y+h)*e))).convert('RGBA'); z.putalpha(m.getchannel('A').resize(z.size).point(lambda v:min(255,v*2))); z.save(f'{R}/bouches_n/{k}_{s}.png')
if __name__=='__main__':
    os.makedirs(f'{R}/nettes',exist_ok=True); B={}
    if os.path.exists(f'{R}/bouches/bouches.json'): os.makedirs(f'{R}/bouches_n',exist_ok=True); B=json.load(open(f'{R}/bouches/bouches.json'))
    with Pool(4) as p: p.map(image,glob.glob(f'{R}/images/*.jpg')); p.map(bouche,[(k,s,b) for k,b in B.items() if b for s in 'fmo' if s!=b[4]])
