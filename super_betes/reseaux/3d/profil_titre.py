import sys; sys.path.insert(0,'../ep2')
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from fiches import police, OR
src,out=sys.argv[1:3]; n=2048; k=2
m=Image.open(src).convert('RGB'); w=m.width; m=m.resize((n,n),Image.LANCZOS,(w*.018,w*.036,w*.982,w)); m=ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(m).enhance(1.3)).enhance(1.12)).enhance(1.2)
g=Image.new('L',(1,n)); [g.putpixel((0,y),int(200*min(1,max(0,(y-650*k)/(150*k))))) for y in range(n)]; m.paste((8,14,10),(0,0,n,n),g.resize((n,n)))   # bas assombri : le titre se lit
o=Image.new('RGBA',(n,n)); d=ImageDraw.Draw(o)
for t,y,s in (('SUPER',765,132),('BÊTES',898,132)): d.text((512*k,y*k),t,font=police('Black',s*k),fill=(255,255,255,255),anchor='mm')
d.rounded_rectangle((457*k,962*k,567*k,972*k),5*k,fill=OR[:3]+(255,))
om=Image.new('RGBA',(n,n),(0,0,0,0)); om.putalpha(o.getchannel('A').filter(ImageFilter.GaussianBlur(9*k)).point(lambda v:min(255,int(v*1.3)))); m.paste(om,(0,4*k),om); m.paste(o,(0,0),o)
ImageDraw.Draw(m).ellipse((0,0,n-1,n-1),outline=OR[:3],width=34*k); m.save(out)
P=Image.new('RGB',(760,420),(24,24,24))
for t,x,y in ((400,10,10),(160,440,20),(88,630,60),(48,650,200)):
    a=Image.new('L',(t*4,t*4)); ImageDraw.Draw(a).ellipse((0,0,t*4,t*4),fill=255); P.paste(m.resize((t,t),Image.LANCZOS),(x,y),a.resize((t,t)))
P.save('p.png')
