# essai de mouvement de tous les animaux : environ 2 s chacun, décor fixe + zone de l'animal -> mouv.mp4
export ECHELLE=.75 DENS=.45 SPP=6 SPPD=16 OMP_NUM_THREADS=1
cl() { d=mv/$2_$3; ../v/bin/python $1 $d/decor $3 decor 40 2>&1 | grep "Error" | grep -v CUEW; ../v/bin/python $1 $d/animal $3 animal $4 2>&1 | grep "Error\|IMAGE" | grep -v CUEW > $d.log; echo "CLIP $2 $3 $(ls $d/animal/*.png | wc -l) $(date +%T)"; }
mkdir -p mv
( cl gilbert.py 1 marche 12-59; cl dede.py 2 suri 0-47; cl dede.py 3 vol 0-35 ) &
( cl jessica.py 5 frappe 6-47; cl vanessa.py 4 pose 0-35; cl mireille.py 8 rascasse 6-47 ) &
( cl jeanmichel.py 6 vol 0-35; cl jeanmichel.py 7 nid 12-47; cl mireille.py 9 pose 0-47 ) & wait
../v/bin/python - <<'P'
import cv2, glob, os
for d in sorted(glob.glob('mv/*/')):
    B = cv2.imread(d + 'decor/0040.png'); H, W = B.shape[:2]; os.makedirs(d + 'f', exist_ok=True)
    for i, f in enumerate(sorted(glob.glob(d + 'animal/*.png'))):
        x0, x1, y0, y1 = map(float, open(f[:-3] + 'txt').read().split()); A = cv2.imread(f); I = B.copy(); X, Y = round(x0 * W), round((1 - y1) * H); I[Y:Y + A.shape[0], X:X + A.shape[1]] = A[:H - Y, :W - X]; cv2.imwrite(f'{d}f/{i:04d}.png', I)
P
rm -f mv/l.txt; for d in $(ls -d mv/*/ | sort); do n=$(basename $d); ffmpeg -v error -y -framerate 24 -i $d/f/%04d.png -vf "scale=1280:720:flags=lanczos,eq=contrast=1.08:saturation=1.12:brightness=.03,format=yuv420p" -c:v libx264 -crf 17 mv/$n.mp4; echo "file '$n.mp4'" >> mv/l.txt; done; ffmpeg -v error -y -f concat -i mv/l.txt -c copy mouv.mp4; echo MOUV_FINI
