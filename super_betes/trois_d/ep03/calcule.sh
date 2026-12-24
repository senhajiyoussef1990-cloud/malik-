#!/bin/bash
# calcule.sh plan_kevin_n kevin_nature rendu-temp-kevin : calcule tous les plans (qualité du film), pousse chaque plan fini. Relançable : reprend où il s'est arrêté.
export SEQ=$1:$2 BRANCHE=$3 DEPOT=${DEPOT:-/home/user/malik-} QUALITE=film ECHELLE=1.5 SPP=4 SPPD=32 SEUIL=.05 DENS=1 PYTHONUNBUFFERED=1; export SUPER_BETES=$DEPOT/super_betes
cd "$(dirname "$0")"; sed -i "s/W\[:, 2\], 0, 1.2)/W[:, 2], 0, 3.)/" studio.py; exec ../v/bin/python chaine.py rv_n ${VOIES:-2} 2>&1 | tee -a chaine.log
