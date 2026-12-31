# mouv1.sh plan début-pas-fin [taille] : planche de mouvement rapide -> nt/m_plan.png
p=$1; rm -rf nt/mv_$p; LEGER=1 ECHELLE=${EC:-.26} DENS=.12 SPP=2 REFAIRE=1 OMP_NUM_THREADS=1 timeout 580 nice -n 12 ../v/bin/python ${SC:-gilbert}.py nt/mv_$p $p tout $2 2>&1 | grep "Error\|line [0-9]" | grep -v "CUEW\|line 84"
../v/bin/python - $p <<'P'
import sys,glob,math
from PIL import Image
p=sys.argv[1]; I=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'nt/mv_{p}/*.png'))]; w,h=I[0].size; c=5; P=Image.new('RGB',(c*w,math.ceil(len(I)/c)*h))
for i,m in enumerate(I): P.paste(m,(i%c*w,i//c*h))
P.save(f'nt/m_{p}.png'); print(p,len(I),P.size)
P
