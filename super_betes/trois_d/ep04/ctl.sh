# ctl.sh plan… : monte toutes les prises du plan et en tire 3 images chacune -> nt/ctl.png
cd /tmp/b3d/a; I=$(../v/bin/python - "$@" <<'P'
import sys, plan_monique_n as P
print('@', *[k for k,s in enumerate(P.S) if s[2] in sys.argv[1:]])
P
); I=$(echo "$I" | sed -n 's/^@ //p'); bash prises.sh "$I" | tail -1; rm -f nt/k_*.png
for i in $I; do n=$(printf %02d $i); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 films/p/$n.mp4); for k in 1 5 9; do ffmpeg -v error -y -ss $(awk "BEGIN{print $d*$k/10}") -i films/p/$n.mp4 -frames:v 1 -vf scale=640:-1 nt/k_${n}_$k.png; done; echo prise $n $d; done
montage nt/k_*.png -tile 3x -geometry +2+2 nt/ctl.png 2>/dev/null || ../v/bin/python -c "
from PIL import Image; import glob
F=sorted(glob.glob('nt/k_*.png')); P=Image.new('RGB',(1920,360*(len(F)//3)))
for i,f in enumerate(F): P.paste(Image.open(f),(i%3*640,i//3*360))
P.save('nt/ctl.png')"
