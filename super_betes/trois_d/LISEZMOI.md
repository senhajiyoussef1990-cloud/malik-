# Super-Bêtes en 3D, façon reportage

Installation : `python3 -m venv v && v/bin/pip install bpy==5.3.1 scikit-image opencv-python-headless pillow`

1. Décor de chaque plan (une seule image) : `ECHELLE=1 v/bin/python reportage.py rep/large/decor large decor 40`
2. Animal, image par image : `ECHELLE=1 v/bin/python reportage.py rep/large/animal large animal 0-103`
   Plans : `marche` 0-120 et `large` 0-96 (ECHELLE=1), `moyen` 0-108 et `gros` 0-139 (ECHELLE=.75).
   Une image déjà faite n'est pas recalculée ; le .txt à côté donne sa place dans le décor.
3. Son : `python3 son_reportage.py rep.wav` ; montage : `v/bin/python montage_reportage.py rep image.mp4 [plan]`, puis assembler les deux avec ffmpeg.

Première version mesurée sur 4 cœurs sans carte graphique : 46 min pour 13,6 s (3 plans).
`panda3d.py` est le premier essai, plus « jouet », caméra mobile (30 s par image).

Version 2 (marche, fourrure fine) : 1 h 14 pour 19,2 s (4 plans).

## Séquence complète de Pascal (épisode 9, 88 s)
- `pascal3d.py` : 15 plans (`PLANS`), images de chaque plan ; même usage que `reportage.py`.
- `plan_montage.py` : découpage, heure du jour, cadrages, textes. `montage_pascal3d.py` et `son_pascal3d.py` le lisent.
- Les plans `jour`, `tas`, `mache`, `steak` sont des boucles de 104 images, réutilisées sous plusieurs lumières.
- Échelles utilisées : jour, tas, crottes, dos = 1 ; marche = 1.3 ; wc = 1.5 ; les autres = .75.

## Temps mesuré (séquence complète de Pascal)

87,6 s, 15 plans, 1 750 images calculées, sur 4 cœurs sans carte graphique : calcul des plans de 17 h à 21 h 39 UTC, puis montage et son en 9 min.

## Épisode 2 : les animaux d'abord (dossier `ep02/`)

Règle : on valide chaque animal sur une planche avant de calculer un épisode. Ils doivent ressembler au vrai animal, avec des poses et des mouvements naturels.

- `studio.py` : outils communs (sculpture, fourrure, lumière, rendu). `oiseaux.py` : plumes, ailes articulées, bec, serres.
- `gilbert.py` + `gilbert_scene.py` : opossum de Virginie et renard. `dede.py` + `suricate.py` : drongo brillant et suricates.
- `vanessa.py` : luciole Photuris et araignée. `jessica.py` : mante orchidée et abeille.
- `jeanmichel.py` : coucou gris, jeune coucou, rousserolle. `mireille.py` : pieuvre mimétique (rascasse, sole, serpent) et demoiselle.
- `bash essai.sh plan:image …` (brouillon, `SC=script.py`), `bash fiche.sh script.py planche.png plan:image x4` (planche propre), `bash mouv.sh` (essai de mouvement).
- `plan_gilbert.py`, `montage.py`, `lance.sh` : séquence complète de Gilbert, à reprendre après validation. Les plans assis datent de la première version et doivent être revus.

## Règle de style, valable pour TOUS les épisodes

Chaque animal est montré comme dans la séquence du panda Pascal : un vrai reportage dans son milieu naturel.

- **Milieu** (`ep02/nature.py`, à réutiliser partout) : plusieurs profondeurs de végétation (`rameau`, `fronde`, `arbre`, `buisson`, `fougere`, `herbes`), feuilles traversées par la lumière (`m_vegetal`), brume légère, premier plan flou (`cadre`). Jamais de fond vide.
- **Animal** : anatomie, pose et allure de l'espèce réelle.
- **Finition** (`ep02/montage.py`) : grain, vignettage, caméra portée, flou de mouvement, nom + espèce + lieu.
- **Ordre de travail** : les animaux d'abord (`plan_milieux.py` + `milieux.sh`), validation, et seulement ensuite l'épisode.

## Règle depuis le 23 décembre 2026 : qualité maximale, réalisme maximal

- Les 48 animaux de la saison 1 sont validés. Kévin reste brun-vert (sauvage), jamais rose.
- Uniquement des comportements réels de l'animal : pas de gestes humains (saluer, lire, hausser les épaules).
- `ep02/foret.py` : sous-bois réaliste (écorces sculptées, litière de chêne, d'érable et de hêtre, soleil filtré par la canopée ; `jour`, `matin`, `soir`, `nuit` ; lieu `bois` ou `route`).
- `ep02/gilbert_nature.py` : plans `n_…` de Gilbert. Le même corps marche, tombe, reste couché, se relève.
- `ep02/renard.py` : renard refait (coude, poignet, jarret, museau étroit).
- `QUALITE=max` : poils en volume, plus de rebonds de lumière, débruitage fin.
- `LEGER=1` : décor réduit, pour contrôler un mouvement en moins d'une minute (`mouv1.sh plan 0-6-90`).
- `plan_gilbert_n.py` (découpage), `montage_nature.py` (montage), `son_gilbert.py` (son).
