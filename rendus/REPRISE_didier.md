# Didier (castor, épisode 4, n° 6) : plans finis, à monter ailleurs

22 plans dans `rendus/d_*.tar` (décor + images d'animal en webp + zone en txt). Les remettre dans `rv_n/` :
`cd /tmp/b3d/a/rv_n; for f in <dépôt>/rendus/d_*.tar; do p=$(basename $f .tar); tar xf $f; echo ok > $p/envoye; done`
(si les fichiers n'apparaissent pas dans le dossier : `git show origin/rendu-temp-bernard:rendus/<plan>.tar | tar x`).

- Scripts (`super_betes/trois_d/ep04/`) : `didier_nature.py`, `castor.py`, `grenouille.py`, `plan_didier_n.py` (FIN 134,3 s), `son_didier.py`, `livre.sh`, `calcule.sh`, `calcule1.sh` (une seule voie). `studio.py` et `envoi.py` sont dans `ep02/`.
- Son : `python son_didier.py d_son.wav` (134,3 s ; -14,6 LUFS ; crête -1,5).
- Essai d'une image : `N=1 EC=.5 DE=1 bash essai_n.sh didier_nature "plan:image"`.
- Le film n'a pas été monté : consigne « aucune image réutilisée », vues supplémentaires à faire.
- `d_canards` a été refait le 31/12 (l'ancienne version avait des plumes noires derrière la tête et un trou sur la poitrine).
- À regarder : `d_queue`, légère marche de luminosité au bord du recadrage.
