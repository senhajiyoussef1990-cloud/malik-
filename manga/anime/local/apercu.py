# apercu.py EP SORTIE.jpg [debut fin] : images d'un épisode avec leur nom
import sys,json,os
from PIL import Image,ImageDraw
ep=sys.argv[1]; J=[j for j in json.load(open(f'../{ep}/images.json')) if os.path.exists(f"../{ep}/images/{j['cle']}.jpg")]
if len(sys.argv)>3: J=J[int(sys.argv[3]):int(sys.argv[4])]
n=9; w,h=200,350; c=Image.new('RGB',(n*w,-(-len(J)//n)*h)); d=ImageDraw.Draw(c)
for i,j in enumerate(J):
    im=Image.open(f"../{ep}/images/{j['cle']}.jpg"); im.thumbnail((w,h)); c.paste(im,(i%n*w,i//n*h)); d.rectangle((i%n*w,i//n*h,i%n*w+70,i//n*h+13),fill='black'); d.text((i%n*w+2,i//n*h+1),j['cle'],fill='yellow')
c.save(sys.argv[2],quality=88)
