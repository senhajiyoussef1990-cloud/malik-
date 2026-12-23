#!/bin/bash
# monte.sh NN [rendu] : netteté, bouches, rendu vidéo (3 morceaux en parallèle) et son ; « rendu » = bouches déjà prêtes
cd /home/user/malik-/manga/anime/local; e=$1; read E N < <(python3 serie.py $e); T=../ep$e/travail; mkdir -p $T; O=../ep$e/$N.mp4
/tmp/claude-0/venv-img/bin/python nettete.py ep$e || exit 1
[ "$2" = rendu ] || HF_HUB_DISABLE_XET=1 /tmp/claude-0/venv-img/bin/python levres.py ep$e 2>&1 | grep -v Warn
[ -s ../ep$e/bouches/pistes.json ] || { echo "BOUCHES RATÉES $e"; exit 1; }
/tmp/claude-0/venv-img/bin/python ../musique/mixe.py $e || { echo "SON RATÉ $e"; exit 1; }
D=$(python3 -c "import json;print(json.load(open('$E/travail/episode.json'))['duree'])"); read A B < <(python3 -c "print(int($D/3), int(2*$D/3))")
rm -f $T/[abc].mp4 $O   # jamais d'anciens morceaux si le rendu échoue
r() { node ../../outils/rendu.js $E --anime ../ep$e --sortie $T/$1.mp4 "${@:2}"; }
r a --de 0 --a $A & p=$!; r b --de $A --a $B & q=$!; r c --de $B & s=$!
wait $p && wait $q && wait $s || { echo "RENDU RATÉ $e"; exit 1; }
printf "file a.mp4\nfile b.mp4\nfile c.mp4\n" > $T/l.txt
ffmpeg -y -loglevel error -f concat -i $T/l.txt -i $T/son.wav -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.70:level=false" -c:a aac -b:a 256k -aac_tns 0 -aac_pns 0 -shortest -movflags +faststart $O && rm -f $T/[abc].mp4 && echo "PRET $(basename $O) $(stat -c %s $O) $(ffprobe -v error -show_entries stream=duration -of csv=p=0 $O | tr '\n' ' ')"
