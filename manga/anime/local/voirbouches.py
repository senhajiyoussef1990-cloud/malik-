"""voirbouches.py NN OUT : original | fermée | entrouverte | ouverte"""
import json,sys
from PIL import Image
e,o=sys.argv[1:3];B=json.load(open(f'../ep{e}/bouches/bouches.json'));L=[k for k in B if B[k]];n=3;c=165;R=-(-len(L)//n);S=Image.new('RGB',(n*(4*c+8),c*R))
from PIL import ImageDraw
for j,k in enumerate(L):
    im=Image.open(f'../ep{e}/images/{k}.jpg').convert('RGB');x,y,w,h,base=B[k];x*=im.width;w*=im.width;y*=im.height;h*=im.height;z=im.crop((int(x),int(y),int(x+w),int(y+h))).resize((640,640));X=(j%n)*(4*c+8);Y=j//n*c
    S.paste(z.resize((c,c)),(X,Y));ImageDraw.Draw(S).text((X+3,Y+2),k,fill='yellow')
    for i,s in enumerate('fmo'):
      q=z.copy()
      if s!=base: r=Image.open(f'../ep{e}/bouches/{k}_{s}.png');q.paste(r,(0,0),r);S.paste(q.resize((c,c)),(X+c*(i+1),Y))
S.save(o)
