# mv.sh "plan liste;plan liste" : planche de mouvement
IFS=';'; for x in $1; do IFS=' ' read p l <<< "$x"; echo "$p $l"; done | xargs -P 2 -L1 bash -c 'rm -rf nt/mv_$0; QUALITE=film ECHELLE=.32 DENS=.25 SPP=3 REFAIRE=1 OMP_NUM_THREADS=2 ../v/bin/python monique_nature.py nt/mv_$0 $0 tout $1 2>&1 | grep "Error\|line [0-9]" | grep -v "CUEW"'
unset IFS; ../v/bin/python - "$1" <<'P'
import sys,glob
from PIL import Image,ImageDraw
for x in sys.argv[1].split(';'):
    p=x.split()[0]; I=sorted(glob.glob(f'nt/mv_{p}/*.png')); 
    if not I: print('vide',p); continue
    w,h=Image.open(I[0]).size; c=5; P=Image.new('RGB',(c*w,-(-len(I)//c)*h))
    for i,f in enumerate(I): m=Image.open(f).convert('RGB'); ImageDraw.Draw(m).text((4,4),p+' '+f[-8:-4],fill='red'); P.paste(m,(i%c*w,i//c*h))
    P.save(f'nt/m_{p}.png')
P
