# finit.sh fichier animal "t1 t2 t3 t4" : fiches, encodage, contrôles, quatre images témoins
cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep3b; F=$1.mp4
../v/bin/python fiches.py films/$F $2 films/fiches/$F || { rm -f films/fiches/$F; echo ECHEC $2; exit 1; }; ls -la films/fiches/$F; ffprobe -v error -show_entries stream=codec_type,duration -of csv films/fiches/$F
(ffmpeg -hide_banner -nostats -i films/fiches/$F -vn -af loudnorm=print_format=json -f null - 2>&1 | grep -E "input_(i|tp)") & (ffmpeg -hide_banner -nostats -i films/fiches/$F -an -vf "scale=320:-1,blackdetect=d=0.3,freezedetect=n=0.0003:d=1.5" -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)") & wait
i=0; for t in $3; do ffmpeg -v error -y -ss $t -i films/fiches/$F -frames:v 1 -vf scale=960:-1 k/t_$2_$i.png; i=$((i+1)); done
../v/bin/python -c "
from PIL import Image
P=Image.new('RGB',(1920,1080))
for i in range(4): P.paste(Image.open(f'k/t_$2_{i}.png'),(i%2*960,i//2*540))
P.save('k/ab_$2.jpg')"; rm k/t_$2_*.png; echo PRET $2
