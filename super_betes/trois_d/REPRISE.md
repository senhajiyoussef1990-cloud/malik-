# État du travail (épisode 4 calculé dans la session principale depuis le 31 décembre 2026 au soir, 1,7 fois plus rapide)

**Fini et envoyé :** épisodes 1, 2 et 3 en 3D (films, Shorts, miniatures, sous-titres, textes, calendriers).

**En cours : épisode 4 « Les bâtisseurs »** (publication prévue le dimanche 17 janvier 2027). Consigne : faire seulement l'épisode 4, puis tout arrêter.

| Animal | Où | État à la pause |
|---|---|---|
| n°6 didier | session Bernard, branche `rendu-temp-bernard` | 22 plans finis (`rendus/d_*.tar`), session archivée ; il faut des vues en plus pour ne rien répéter, puis son et montage ici (voir `ep04/atelier/REPRISE_didier.md`) |
| n°5 monique | session principale, `/tmp/b3d/a` (lien vers `b3d/ep4a`) | calcul en cours : `bash /tmp/b3d/a/calcule.sh plan_monique_n monique_nature rendu-temp-aide-gerard` ; anciens plans sur `rendu-temp-kevin`, nouveaux sur `rendu-temp-aide-gerard` |
| n°4 nadine, n°3 paulette, n°2 thierry, n°1 herve | `ep04/*.py` | scènes, découpages et sons écrits (`*_nature.py`, `plan_*_n.py`, `son_*.py`), rien de calculé ; essayer les vues, puis ajouter des vues pour ne rien répéter (méthode : dictionnaire `AUTRES` de `monique_nature.py`) ; `studio.py` de ces scènes : `ep04/atelier/studio_bernard.py` |

Commande de reprise de chaque machine : `rendus/REPRISE_<animal>.md` sur sa branche.

**Après les six films :** fiches et fenêtres (`ep03/fiches/`), ouverture et fin (`ep03/ouverture_fin/`), miniature, épisode complet (`ep03/publie_3d.py`, `ep03/final.sh`), Shorts (`ep03/vertical_3d.py`, `ep03/textes.py`), calendriers.

**Aussi en pause :** voix des Shorts des épisodes 10 (Simone) et 11 (les six), à faire après le retour des crédits ElevenLabs le 2 janvier (rappel désactivé, pas supprimé).

**Ne pas supprimer les branches `rendu-temp-*`** avant la fin de l'épisode 4.

**Atelier de la session principale :** disque limité (environ 2 Go) ; `ep04/atelier/envoi_leger.py` pousse chaque plan depuis un dépôt jetable et passe les images locales en webp ; `miroir.sh` recrée le miroir léger des branches.

**Règles ajoutées le 31 décembre (utilisateur) :** aucune image montrée deux fois (`controle_repetition.py` doit dire OK, avant calcul et avant livraison) ; numéro de l'animal dit une seule fois dans les Shorts. Monique : 44 prises, 44 vues, 3 342 images (`ep04/plan_monique_n.py`). Didier : à redécouper de la même façon ici, la session Bernard ne le monte pas.

**1er janvier :** Monique finie et envoyée à l'utilisateur (images sur `rendu-temp-aide-gerard`, film local `b3d/ep4a/films/fiches/`). Didier en calcul dans `b3d/ep4d` : `calcule.sh plan_didier_n didier_nature rendu-temp-aide-gerard` (à relancer toutes les 2 h), son déjà fait (`son_didier.wav`), puis prises, `finit.sh`, fiches à écrire. Piège : `from … import *` peut écraser PLAN ou NV dans une scène à plusieurs prises. Garder au moins 2 Go libres.
