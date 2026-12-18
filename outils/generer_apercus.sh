#!/usr/bin/env bash
# Crée les images d'aperçu du site à partir des PDF (nécessite pdftoppm et ImageMagick).
# Usage : bash outils/generer_apercus.sh   (après python3 outils/generer_planners.py)
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=site/assets/apercus
TMP=$(mktemp -d)
rm -f "$OUT"/*.jpg
mkdir -p "$OUT"
# nom_de_fichier  pdf  page
while read -r nom pdf page; do
  pdftoppm -png -r 70 -f "$page" -l "$page" -singlefile "$pdf" "$TMP/$nom"
  convert "$TMP/$nom.png" -quality 82 "$OUT/$nom.jpg"
done <<'LISTE'
pack-couverture     produits/pdf/pack-complet.pdf       1
pack-sommaire       produits/pdf/pack-complet.pdf       2
budget-couverture   produits/pdf/planner-budget.pdf     1
budget-guide        produits/pdf/planner-budget.pdf     3
budget-exemple      produits/pdf/planner-budget.pdf     4
budget-defi52       produits/pdf/planner-budget.pdf     31
agenda-couverture   produits/pdf/agenda-2027.pdf        1
agenda-annee        produits/pdf/agenda-2027.pdf        4
agenda-mois         produits/pdf/agenda-2027.pdf        10
agenda-semaine      produits/pdf/agenda-2027.pdf        12
habitudes-couverture produits/pdf/planner-habitudes.pdf 1
habitudes-idees     produits/pdf/planner-habitudes.pdf  4
habitudes-roue      produits/pdf/planner-habitudes.pdf  5
habitudes-suivi     produits/pdf/planner-habitudes.pdf  10
repas-couverture    produits/pdf/planner-repas.pdf      1
repas-menus         produits/pdf/planner-repas.pdf      4
repas-saisons       produits/pdf/planner-repas.pdf      9
repas-recette       produits/pdf/planner-repas.pdf      16
tablette-agenda     produits/pdf/tablette/agenda-2027-tablette.pdf 12
tablette-recette    produits/pdf/tablette/planner-repas-tablette.pdf 16
echantillon-semaine site/gratuit/echantillon-gratuit.pdf 3
echantillon-menus   site/gratuit/echantillon-gratuit.pdf 5
LISTE
rm -rf "$TMP"
ls "$OUT"
