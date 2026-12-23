#!/bin/bash
# file30.sh : dessine à la suite tous les épisodes de 30 JOURS (attend la fin d'un dessin déjà en cours)
cd /home/user/malik-/manga/anime/local
while pgrep -f "python dessine.py J02$" >/dev/null; do sleep 2; done
HF_HUB_OFFLINE=1 exec /tmp/claude-0/venv-img/bin/python dessine.py $(printf 'J%02d ' $(seq 2 30)) > /tmp/claude-0/dessins30.log 2>&1
