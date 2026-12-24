#!/bin/bash
# calcule.sh plan_kevin_n kevin_nature rendu-temp-kevin : calcule tous les plans (qualité du film), pousse chaque plan fini. Relançable : reprend où il s'est arrêté.
export SEQ=$1:$2 BRANCHE=$3 DEPOT=${DEPOT:-/home/user/malik-} QUALITE=film ECHELLE=1.5 SPP=3 SPPD=${SPPD:-14} SEUIL=.05 DENS=1 PYTHONUNBUFFERED=1; export SUPER_BETES=$DEPOT/super_betes
cd /tmp/b3d/a; exec ../v/bin/python chaine.py rv_n 2 2>&1 | tee -a chaine.log
