# nettete.py EP : agrandit et raffermit le trait (images/ -> nettes/)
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
if __name__=='__main__':
    os.makedirs(f'{R}/nettes',exist_ok=True)
    with Pool(4) as p: p.map(image,glob.glob(f'{R}/images/*.jpg'))
