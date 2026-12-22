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

87,6 s, 15 plans, 1 640 images calculées environ, sur 4 cœurs sans carte graphique : calcul des plans de 17 h à 21 h 39 UTC, puis montage et son en 9 min.
