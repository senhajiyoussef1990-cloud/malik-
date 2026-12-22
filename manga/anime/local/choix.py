"""choix.py OUT ep:cle ... : montre quelques images côte à côte"""
import sys
from PIL import Image, ImageDraw
L=[]
for a in sys.argv[2:]:
    e,k=a.split(':');i=Image.open(f'../ep{e}/images/{k}.jpg').convert('RGB');i.thumbnail((260,460));ImageDraw.Draw(i).text((4,4),a,fill='yellow');L.append(i)
n=7;R=(len(L)+n-1)//n;S=Image.new('RGB',(260*min(n,len(L)),460*R))
for j,i in enumerate(L): S.paste(i,(260*(j%n),460*(j//n)))
S.save(sys.argv[1])
