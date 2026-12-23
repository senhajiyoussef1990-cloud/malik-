#!/bin/bash
# controle.sh NN DOSSIER : planche-contact, durées, volume, transcription du son final
cd /home/user/malik-/manga/anime/ep$1; read _ f < <(python3 ../local/serie.py $1); f=$f.mp4
ffprobe -v error -show_entries stream=codec_name,duration -of csv=p=0 $f
ffmpeg -y -loglevel error -i $f -vf "fps=1/3.6,scale=190:-1,tile=11x4" -frames:v 1 $2/v$1.jpg
ffmpeg -hide_banner -nostats -i $f -map 0:a -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"
/tmp/claude-0/venv-voix/bin/python $2/ecoute.py travail/son.wav
