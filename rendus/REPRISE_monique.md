# Reprise de Monique (épisode 4, n° 5) — en pause le 25 décembre 2026

Branche : `rendu-temp-kevin`. Film prévu : 133,7 s, 46 prises, 20 plans, 1 865 images. Reste **653 images**, environ 4 à 6 h de calcul.

## État
- **Finis et contrôlés (10)** : m_sol, t_trous, f_voisin, n_bas, m_voisins, f_pose, m_toit, c_jour, f_gros, m_gros : archives `rendus/<plan>.tar`.
- **Commencés (2)**, images PNG d'origine dans `rendus/partiels/` : t_tete 86/98, m_profil 54/91.
- **À recalculer en entier (1)** : t_brin 0/105. Le bas de l'oiseau était coupé ; corrigé dans `studio.py`. `rendus/partiels/t_brin.tar` contient seulement son décor (bon). **Ne pas utiliser `rendus/t_brin.tar`** (ancienne version ratée ; sera remplacée au prochain calcul).
- **Pas commencés (7)** : m_perche 91, n_vie 89, n_soir 89, m_vol 88, n_soleil 87, c_nuit 54, n_nuit 1.

## Reprendre (à copier tel quel)
```bash
cd /home/user/malik- && git fetch origin rendu-temp-kevin && git checkout rendu-temp-kevin
# 1. outils (machine neuve ; le script peut s'arrêter avant la fin à cause des sous-dossiers : les cp suivants complètent)
bash super_betes/trois_d/machine_animal.sh ep04 || true
A=/tmp/b3d/a; mkdir -p $A/rv_n $A/nt $A/films/p
cp -L super_betes/trois_d/ep02/* $A/ 2>/dev/null; cp -L super_betes/trois_d/ep04/* $A/ 2>/dev/null
cp rendus/monique_poste/* $A/        # EN DERNIER : versions exactes de Monique
[ -x /tmp/b3d/v/bin/python ] || { python3.13 -m venv /tmp/b3d/v; /tmp/b3d/v/bin/pip install -q bpy==5.3.1 numpy==2.5.5 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless==5.1.0.95 pillow==13.0.0; }
bash super_betes/outils/telecharger_musiques.sh
# 2. images déjà calculées (sauter ce bloc si /tmp/b3d/a/rv_n est encore là)
for p in m_sol t_trous f_voisin n_bas m_voisins f_pose m_toit c_jour f_gros m_gros; do git show HEAD:rendus/$p.tar | tar -x -C $A/rv_n && echo ok > $A/rv_n/$p/envoye; done
for p in m_profil t_tete t_brin; do cat $(ls rendus/partiels/$p.tar* | grep -v sha256) | tar -x -C $A/rv_n; done
# 3. calcul (2 h au plus par lancement en arrière-plan ; relancer la même ligne jusqu'à « TOUT FINI »)
bash $A/calcule.sh plan_monique_n monique_nature rendu-temp-kevin
```

## Étapes suivantes
1. Contrôler chaque plan fini : `bash /tmp/b3d/a/ctl.sh <plan>` → `nt/ctl.png`.
2. Son : `cd /tmp/b3d/a && ../v/bin/python son_monique.py son_monique.wav` (−14,9 LUFS mesuré ; wav hors git).
3. Montage et contrôles : `bash /tmp/b3d/a/finir_monique.sh` → `films/Ep04_n5_Monique_3D.mp4` (jamais essayé en entier).
4. Regarder toutes les prises, puis livrer : `split -b 90M` dans `rendus/films/`, vérifier le sha256 après l'envoi.
5. Coins d'image libres à confirmer : 21,9–25,3 s (haut droite), 111,5–115,0 s (haut droite), gros plans du fauconnet (haut droite).
6. Ensuite : paulette (n° 3), puis herve (n° 1).

`plumes.py` (plumes à barbes) a besoin des versions `base1.py`, `oiseaux.py` et `studio.py` de `rendus/monique_poste/` (copies aussi dans `ep04/*_plumes.py`). Les fichiers communs du dépôt ne sont pas modifiés.
