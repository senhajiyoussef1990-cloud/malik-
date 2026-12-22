#!/bin/bash
# monte.sh NN [rendu] : netteté, bouches, rendu vidéo (2 moitiés en parallèle) et son d'origine ; « rendu » = bouches déjà prêtes
cd /home/user/malik-/manga/anime/local; e=$1; E=../../le_manipulateur/ep$e; T=../ep$e/travail; mkdir -p $T
/tmp/claude-0/venv-img/bin/python nettete.py ep$e
[ "$2" = rendu ] || HF_HUB_DISABLE_XET=1 /tmp/claude-0/venv-img/bin/python levres.py ep$e 2>&1 | grep -v Warn || exit 1
D=$(python3 -c "import json;print(json.load(open('$E/travail/episode.json'))['duree'])"); M=$(python3 -c "print(int($D/2))")
/tmp/claude-0/venv-img/bin/python ../musique/mixe.py $e
rm -f $T/a.mp4 $T/b.mp4   # jamais d'anciens morceaux si le rendu échoue
node ../../outils/rendu.js $E --anime ../ep$e --sortie $T/a.mp4 --de 0 --a $M & p=$!; node ../../outils/rendu.js $E --anime ../ep$e --sortie $T/b.mp4 --de $M & q=$!
wait $p && wait $q || { echo "RENDU RATÉ $e"; exit 1; }
printf "file a.mp4\nfile b.mp4\n" > $T/l.txt
ffmpeg -y -loglevel error -f concat -i $T/l.txt -i $T/son.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -aac_tns 0 -shortest ../ep$e/LE_MANIPULATEUR_ANIME_EP$e.mp4 && ls -la ../ep$e/*.mp4 && ffprobe -v error -show_entries format=duration -of csv=p=0 ../ep$e/LE_MANIPULATEUR_ANIME_EP$e.mp4
