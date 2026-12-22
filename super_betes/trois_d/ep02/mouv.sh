# essai de mouvement de tous les animaux : 2 s chacun, demi-définition -> mouv.mp4
cl() { mkdir -p mv/$2_$3; ECHELLE=.75 DENS=.45 SPP=6 ../v/bin/python $1 mv/$2_$3 $3 tout $4 2>&1 | grep "Error" | grep -v CUEW; echo "CLIP $2 $3 $(ls mv/$2_$3/*.png | wc -l) $(date +%T)"; }
( cl gilbert.py 1 marche 12-59; cl dede.py 2 suri 0-47; cl dede.py 3 vol 0-35 ) &
( cl jessica.py 5 frappe 6-47; cl vanessa.py 4 pose 0-35; cl mireille.py 8 rascasse 6-47 ) &
( cl jeanmichel.py 6 vol 0-35; cl jeanmichel.py 7 nid 12-47; cl mireille.py 9 pose 0-47 ) & wait
rm -f mv/l.txt; for d in $(ls -d mv/*_* | sort); do s=$(ls $d | head -1); ffmpeg -v error -y -framerate 24 -start_number $((10#${s%.png})) -i $d/%04d.png -vf "scale=1280:720:flags=lanczos,eq=contrast=1.08:saturation=1.12:brightness=.03,format=yuv420p" -c:v libx264 -crf 17 $d.mp4; echo "file '$(basename $d).mp4'" >> mv/l.txt; done; ffmpeg -v error -y -f concat -i mv/l.txt -c copy mouv.mp4; echo MOUV_FINI
