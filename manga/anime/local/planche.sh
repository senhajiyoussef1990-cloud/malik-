#!/bin/bash
# planche.sh NN OUT [PAS] : vraies images de la vidéo, une toutes les PAS s
V=/home/user/malik-/manga/anime/ep$1/LE_MANIPULATEUR_ANIME_EP$1.mp4; T=$(mktemp -d); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
seq 1.2 ${3:-3} $D | awk '{printf "%03d %s\n",NR,$1}' | xargs -P 3 -L 1 bash -c 'ffmpeg -y -loglevel error -ss $1 -i '$V' -frames:v 1 -vf scale=190:-1 -q:v 3 '$T'/$0.jpg'
ffmpeg -y -loglevel error -i $T/%03d.jpg -vf tile=13x4 -frames:v 1 -q:v 3 $2; ls $T | wc -l
