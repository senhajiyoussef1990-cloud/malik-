#!/bin/bash
# avant_premiere.sh NN : épisode sans voix (musiques, bruitages, sous-titres), avant l'enregistrement des voix
cd /home/user/malik-/manga/anime/local; e=$1; E=../../le_manipulateur/ep$e; T=../ep$e/travail; O=../ep$e/LE_MANIPULATEUR_EP${e}_SANS_VOIX.mp4; mkdir -p $T
python3 ../../outils/preparer.py $E --sans-voix; D=$(python3 -c "import json;print(json.load(open('$E/travail/episode.json'))['duree'])"); M=$(python3 -c "print(int($D/2))")
/tmp/claude-0/venv-img/bin/python ../musique/mixe.py $e --sans-voix || exit 1
rm -f $T/a.mp4 $T/b.mp4
node ../../outils/rendu.js $E --anime ../ep$e --sortie $T/a.mp4 --de 0 --a $M & p=$!; node ../../outils/rendu.js $E --anime ../ep$e --sortie $T/b.mp4 --de $M & q=$!
wait $p && wait $q || { echo "RENDU RATÉ $e"; exit 1; }
printf "file a.mp4\nfile b.mp4\n" > $T/l.txt
ffmpeg -y -v error -f concat -i $T/l.txt -i $T/son.wav -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.70:level=false" -c:a aac -b:a 256k -aac_tns 0 -aac_pns 0 -shortest -movflags +faststart $O && echo "PRET $(stat -c %s $O) $(ffprobe -v error -show_entries stream=duration -of csv=p=0 $O | tr '\n' ' ')"
