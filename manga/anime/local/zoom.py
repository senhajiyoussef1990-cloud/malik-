import json,sys
from PIL import Image
e,o,cs=sys.argv[1:4];R=f'../ep{e}';B=json.load(open(f'{R}/bouches/bouches.json'));c=360;L=cs.split(',');S=Image.new('RGB',(5*c,len(L)*c))
for j,q in enumerate(L):
    k=q;im=Image.open(f'{R}/nettes/{k}.jpg').convert('RGB');W,H=im.size;x,y,w,h,b=B[k];X,Y,w,h=round(x*W),round(y*H),round(w*W),round(h*H)
    for i,s in enumerate(['-']+[t for t in 'fmeou' if t!=b]):
        z=im.copy()
        if s!='-':r=Image.open(f'{R}/bouches_n/{k}_{s}.png');z.paste(r,(X,Y),r)
        S.paste(z.crop((X+w//8,Y+h//8,X+w-w//8,Y+h-h//8)).resize((c,c),Image.LANCZOS),(i*c,j*c))
S.save(o,quality=92)
