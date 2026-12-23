#!/bin/bash
# file30.sh J03 J04 … : dessine un lot d'épisodes de 30 JOURS, puis s'arrête (la finition se fait entre deux lots : la mémoire ne suffit pas aux deux)
cd /home/user/malik-/manga/anime/local
HF_HUB_OFFLINE=1 exec /tmp/claude-0/venv-img/bin/python dessine.py "$@"
