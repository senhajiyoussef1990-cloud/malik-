# essv.sh "plan:image …" : essais légers + planche k_v.jpg
cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep4d;  mkdir -p nt/ev; for x in $1; do echo "${x%:*} ${x#*:}"; done | xargs -P 2 -L1 bash -c 'REFAIRE=1 QUALITE=film ECHELLE=.4 SPP=5 DENS=.5 OMP_NUM_THREADS=2 timeout 250 ../v/bin/python didier_nature.py nt/ev/$0 $0 tout $1 2>&1 | grep -E "Error|line [0-9]+, in" | tail -3 | sed "s/^/$0 /"'
../v/bin/python -c "
import sys,glob;from PIL import Image,ImageDraw
L=[x.split(':') for x in sys.argv[1].split()];P=Image.new('RGB',(4*480,-(-len(L)//4)*270));D=ImageDraw.Draw(P)
for i,(p,n) in enumerate(L):
    f=f'nt/ev/{p}/{int(n):04d}.png'
    try: P.paste(Image.open(f).convert('RGB').resize((480,270)),(i%4*480,i//4*270))
    except Exception as e: pass
    D.text((i%4*480+6,i//4*270+4),p+':'+n,fill=(255,255,0))
P.save('$2')" "$1"
