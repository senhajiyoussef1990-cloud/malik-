#!/bin/bash
# Rend les miniatures 16:9 des épisodes 4-8 et toutes les couvertures de Shorts dans anim/sortie/.
# Usage : bash anim/rendu_miniatures.sh
cd "$(dirname "$0")"; T=$(mktemp -d); mkdir -p sortie/miniatures_shorts
S=commun.js,mise_en_scene.js,gags.js,acteur.js,inserts.js,tardigrade.js,meduse.js,requin.js,ep2_animaux.js,ep3_animaux.js,ep4_animaux.js,ep5_animaux.js,ep6_animaux.js,ep7_animaux.js,ep8_animaux.js,miniatures_shorts.js,miniatures_saison.js
for i in 0 1 2 3 4; do echo "function frame(c) { MINIS16[$i](c); }" > $T/m$i.js; node apercu_dessin.js $S $T/m$i.js sortie/miniature_ep0$((i+4)).jpg & done; wait
i=0; for id in $(grep -ho "id: '[a-z_0-9]*'" miniatures_shorts.js miniatures_saison.js | cut -d"'" -f2); do
  echo "const QUEL=$i; function frame(c) { const m = MINIS[QUEL]; c.save(); m.f(c); c.restore(); badge(c); }" > $T/q$i.js
  TAILLE=1080x1920 node apercu_dessin.js $S $T/q$i.js sortie/miniatures_shorts/miniature_short_$id.jpg &
  i=$((i+1)); if (( i % 6 == 0 )); then wait; fi
done; wait; rm -rf $T
