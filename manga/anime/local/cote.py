"""cote.py OUT ep:cle ... : visage entier + bouches f m e o u (rendu réel)"""
import json,sys
from PIL import Image,ImageDraw
L=sys.argv[2:];c=200;n=2;S=Image.new('RGB',(n*(5*c+8),-(-len(L)//n)*c))
for j,q in enumerate(L):
    e,k=q.split(':');R=f'../ep{e}';im=Image.open(f'{R}/nettes/{k}.jpg').convert('RGB');W,H=im.size;b=json.load(open(f'{R}/bouches/bouches.json'))[k]
    if not b: continue
    X,Y,w,h=round(b[0]*W),round(b[1]*H),round(b[2]*W),round(b[3]*H);i=0
    for s in '-meou':
        if s==b[4]: continue
        z=im.copy()
        if s!='-': r=Image.open(f'{R}/bouches_n/{k}_{s}.png');z.paste(r,(X,Y),r)
        S.paste(z.crop((X-w//8,Y-h//4,X+w+w//8,Y+h)).resize((c,c),Image.LANCZOS),((j%n)*(5*c+8)+i*c,j//n*c));i+=1
    ImageDraw.Draw(S).text(((j%n)*(5*c+8)+3,j//n*c+2),q,fill='magenta')
S.save(sys.argv[1],quality=92)
