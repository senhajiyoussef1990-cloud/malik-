#!/bin/sh
# doublons.sh : noms déclarés deux fois dans les scripts partagés (une fonction en double en remplace une autre sans erreur)
cd "$(dirname "$0")/.."; F="cine.js perso.js commun.js decors.js perso3.js style3.js outils3.js objets3.js route3.js bebe3.js moto3.js risque3.js"
for f in $F; do grep -oE "^(async )?(function|const|let|var) +[A-Za-z0-9_$]+" $f | awk -v f=$f '{print $NF, f}'; done | sort | awk '{n[$1]++; l[$1]=l[$1]" "$2} END{for(k in n)if(n[k]>1)print "DOUBLON",k,l[k]}'
