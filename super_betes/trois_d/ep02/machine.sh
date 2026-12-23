#!/bin/bash
# machine.sh branche "séquences" : machine de calcul auxiliaire de l'épisode 2 en 3D. Relançable : reprend où elle s'est arrêtée.
# ex. : bash super_betes/trois_d/ep02/machine.sh rendu-temp-1 "dede,tz"
set -e
B=$1; Q=$2; D=$(git rev-parse --show-toplevel); W=${W:-/tmp/b3d}; mkdir -p $W/ep2 $W/ep3; cp -u $D/super_betes/trois_d/ep02/* $W/ep2/; cp -u $D/super_betes/trois_d/ep03/* $W/ep3/
if ! $W/v/bin/python -c "import bpy, cv2, skimage, scipy" 2>/dev/null; then python3.13 -m venv $W/v; $W/v/bin/pip install -q bpy==5.3.1 numpy==2.5.5 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless==5.1.0.95 pillow==13.0.0; fi
cd $W/ep2; export DEPOT=$D BRANCHE=$B SUPER_BETES=$D/super_betes QUALITE=film ECHELLE=${ECHELLE:-1.5} SPP=${SPP:-4} SPPD=${SPPD:-32} SEUIL=.05 DENS=${DENS:-1} PYTHONUNBUFFERED=1
exec $W/v/bin/python chaine.py $W/rendus 2 "$Q" 2>&1 | tee -a $W/chaine.log
