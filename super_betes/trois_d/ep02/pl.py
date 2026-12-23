# pl.py plan:image … : planche des brouillons nt/ -> nt/p.png
import sys, math
from PIL import Image
I=[Image.open(f"nt/{a.split(':')[0]}/{int(a.split(':')[1]):04d}.png").convert('RGB') for a in sys.argv[1:]]; w,h=I[0].size; c=2 if len(I)<7 else 3
P=Image.new('RGB',(c*w,math.ceil(len(I)/c)*h))
for i,m in enumerate(I): P.paste(m,(i%c*w,i//c*h))
P.save('nt/p.png')
