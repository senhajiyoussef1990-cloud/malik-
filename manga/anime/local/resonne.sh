#!/bin/bash
# resonne.sh NN … : refait seulement la bande-son d'épisodes déjà montés ; l'image n'est ni recalculée ni recompressée
cd "$(dirname "$0")"; PY=${PY:-/tmp/claude-0/venv-img/bin/python}
for e in "$@"; do read E N < <(python3 serie.py $e); T=../ep$e/travail; O=../ep$e/$N.mp4; S=$T/neuf.mp4
[ -s $O ] || { echo "$e PAS DE VIDÉO"; continue; }
$PY ../musique/mixe.py $e || { echo "SON RATÉ $e"; continue; }
ffmpeg -y -loglevel error -i $O -i $T/son.wav -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.70:level=false" -c:a aac -b:a 256k -aac_tns 0 -aac_pns 0 -shortest -movflags +faststart $S || { echo "MONTAGE RATÉ $e"; rm -f $S; continue; }
a=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $O); b=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $S)
[ $((a - b)) -le 2 ] && mv $S $O && rm -f $T/son.wav && echo "PRET $(basename $O) images $a/$b durées $(ffprobe -v error -show_entries stream=duration -of csv=p=0 $O | tr '\n' ' ')" || { echo "IMAGES PERDUES $e $a/$b"; rm -f $S; }; done
