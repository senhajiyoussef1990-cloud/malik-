#!/bin/bash
# machine_animal.sh ep01 : prépare le dossier de travail d'un animal (/tmp/b3d/a : outils de ep02 + fichiers de l'épisode, tout à plat). Relançable.
set -e
D=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); T=$D/super_betes/trois_d; W=/tmp/b3d; mkdir -p $W/a/films/v
for f in $T/ep02/*; do [ -d "$f" ] || cp -uL "$f" $W/a/; done; for f in $T/$1/*; do [ -L "$f" ] || [ -d "$f" ] || cp -u "$f" $W/a/; done
[ -x $W/v/bin/python ] && $W/v/bin/python -c "import bpy, cv2, skimage, scipy" 2>/dev/null || { python3.13 -m venv $W/v; $W/v/bin/pip install -q bpy==5.3.1 numpy==2.5.5 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless==5.1.0.95 pillow==13.0.0; }
bash $D/super_betes/outils/telecharger_musiques.sh || echo "musiques : téléchargement incomplet"
echo PRET $W/a
