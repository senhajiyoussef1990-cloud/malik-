#!/bin/bash
# rendu complet et dossier de livraison d'un épisode en dessin animé. usage : outils_commun/livre_da.sh ep35 miroir [fichier_pause]
# le fichier de pause retient la file des dessins et des voix (une seule tâche lourde à la fois)
set -e; EP=$1; DOS=$2; PAUSE=$3; R="$(cd "$(dirname "$0")/.." && pwd)"; PY=/root/venvs/img/bin/python; cd "$R/dessins"
[ -n "$PAUSE" ] && touch "$PAUSE" && trap 'rm -f "$PAUSE"' EXIT
echo "image $(date +%T)"; $PY montage.py $EP image 2>&1 | grep -v "^morceau" || true
NB=$(ls sortie/$EP/[0-9]*.mp4 | grep -vc _.mp4); echo "$NB morceaux $(date +%T)"
$PY montage.py $EP son srt couverture; echo "vidéo $(date +%T)"; $PY montage.py $EP video; [ -n "$PAUSE" ] && rm -f "$PAUSE"
echo "youtube $(date +%T)"; $PY montage.py $EP youtube
NOM=$($PY -c "import sys;sys.argv=['x'];import $EP;print($EP.EP['nom'])" | tail -1); cd "$R"; mkdir -p $DOS/sortie; python3 outils_commun/publications.py $DOS/publications.json >/dev/null; mkdir -p dessins/$NOM
cp dessins/sortie/$NOM.mp4 dessins/sortie/$NOM.srt dessins/sortie/${NOM}_YouTube.mp4 dessins/sortie/${NOM}_couverture.png dessins/sortie/${NOM}_story.png $DOS/sortie/${NOM}_publications.txt dessins/$NOM/
for f in dessins/$NOM/*.mp4; do echo "$(basename $f) $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $f)"; done
ffmpeg -hide_banner -nostats -i dessins/$NOM/$NOM.mp4 -vn -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Integrated|True)"
echo "fini $NOM $(date +%T)"
