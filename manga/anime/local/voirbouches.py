"""voirbouches.py NN OUT [cles] : bas du visage tel que rendu : dessin | f | m | e | o | u (noir = position donnée par le dessin)"""
import json,sys
from PIL import Image,ImageDraw
e,o=sys.argv[1:3];R=f'../ep{e}';B=json.load(open(f'{R}/bouches/bouches.json'));L=[k for k in B if B[k] and (len(sys.argv)<4 or k in sys.argv[3].split(','))]
c=150;n=2;S=Image.new('RGB',(n*(6*c+10),-(-len(L)//n)*c))
for j,k in enumerate(L):
    im=Image.open(f'{R}/nettes/{k}.jpg').convert('RGB');W,H=im.size;x,y,w,h,b=B[k];X,Y=round(x*W),round(y*H)
    for i,s in enumerate('-fmeou'):
        q=im.copy()
        if s==b: continue
        if s!='-': r=Image.open(f'{R}/bouches_n/{k}_{s}.png');q.paste(r,(X,Y),r)
        w2=round(w*W);S.paste(q.crop((X,Y,X+w2,Y+round(h*H))).resize((c,c),Image.LANCZOS),((j%n)*(6*c+10)+i*c,j//n*c))
    ImageDraw.Draw(S).text(((j%n)*(6*c+10)+3,j//n*c+2),k,fill='magenta')
S.save(o,quality=92);print(S.size,len(L))
