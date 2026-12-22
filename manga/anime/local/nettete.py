# nettete.py EP : agrandit et raffermit le trait (images/ -> nettes/)
import sys,glob,os
from PIL import Image,ImageFilter,ImageEnhance,ImageOps
ep=sys.argv[1]; os.makedirs(f'../{ep}/nettes',exist_ok=True)
for f in glob.glob(f'../{ep}/images/*.jpg'):
    o=f.replace('/images/','/nettes/')
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f): continue
    im=Image.open(f); im=im.resize((im.width*3//2,im.height*3//2),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(5,90,2)).filter(ImageFilter.UnsharpMask(1.6,110,2))
    im=Image.blend(im,ImageOps.autocontrast(im,cutoff=.4),.6); ImageEnhance.Color(im).enhance(1.06).save(o,quality=92)
