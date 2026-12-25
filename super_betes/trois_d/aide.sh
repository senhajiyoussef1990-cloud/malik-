#!/bin/bash
# aide.sh animal plan1,plan2 branche [spp] : calcule quelques plans d'un autre animal de l'épisode 1, dans un dossier à part (/tmp/b3d/x_<animal>), et les pousse sur sa propre branche.
# Relançable. Ne touche ni /tmp/b3d/a, ni la branche courante du dépôt. animal = bernard | sandrine | gerard | …
set -e
A=$1; P=$2; BR=$3; Z=${EP:-ep01}; D=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); W=${W:-/tmp/b3d}; X=$W/x_$A; C=$W/depot_$A
[ "$BR" != "rendu-temp-$A" ] || { echo "branche interdite"; exit 1; }
if [ ! -d $C ]; then git -C $D fetch -q origin rendu-temp-$A; git -C $D worktree add -q -B $BR $C FETCH_HEAD; fi
T=$C/super_betes/trois_d; mkdir -p $X; cp -uL $T/ep02/*.py $T/ep02/*.sh $X/; for f in $T/$Z/*; do [ -L "$f" ] || [ -d "$f" ] || cp "$f" $X/; done
for p in ${P//,/ }; do mkdir -p $X/rv_n/$p; [ -z "$4" ] || [ -e $X/rv_n/$p/spp.txt ] || printf $4 > $X/rv_n/$p/spp.txt; done
S=calcule.sh; [ -e $X/calcule_s.sh ] && S=calcule_s.sh; sed -i "s#cd /tmp/b3d/a;#cd $X;#; s#^cd /tmp/b3d/a#cd $X#" $X/$S
DEPOT=$C SEULS=$P bash $X/$S plan_${A}_n ${A}_nature $BR
