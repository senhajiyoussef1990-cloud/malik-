# Reprise de Didier (castor, épisode 4, n° 6) — en pause depuis le 25/12 à 23 h 15 UTC

**État : 1 154 images calculées sur 1 242.** Branche `rendu-temp-bernard`.

## Plans finis et contrôlés à l'image (`rendus/<plan>.tar`, 18)
d_sat, d_arbre, d_nage, d_ronge, d_entree, d_pose, d_dents, d_barrage, d_lac, d_queue, d_plonge, d_traine, d_hutte, d_fuite, d_ecoute (contrôlé sur 55 images)
Finis mais **pas encore regardés** : d_gros, d_final, d_sous.

## Plans restants (88 images, environ 1 h à 1 h 30 à 2 voies)
| Plan | Fait | Reste |
|---|---|---|
| d_chambre | 49 sur 52 (`rendus/partiels/d_chambre.tar.aa`, `.ab`) | 3 |
| d_canards | 2 sur 46 (`rendus/partiels/d_canards.tar`) | 44 |
| d_grenouille | 0 | 40 |
| d_bouchee | 0 | 1 |

## Reprendre
Sur une machine neuve, depuis le dépôt sur la branche `rendu-temp-bernard` (`machine_animal.sh ep04` s'arrête sur les sous-dossiers de ep02, d'où la copie à la main) :

```bash
D=/home/user/malik-; T=$D/super_betes/trois_d; mkdir -p /tmp/b3d/a/films /tmp/b3d/a/rv_n
[ -x /tmp/b3d/v/bin/python ] || { python3.13 -m venv /tmp/b3d/v; /tmp/b3d/v/bin/pip install -q bpy==5.3.1 numpy==2.5.5 scipy==1.18.1 scikit-image==0.26.0 opencv-python-headless==5.1.0.95 pillow==13.0.0; }
for e in ep02 ep04; do find $T/$e -maxdepth 1 \( -name '*.py' -o -name '*.sh' \) -exec cp -L {} /tmp/b3d/a/ \; ; done
bash $D/super_betes/outils/telecharger_musiques.sh
cd /tmp/b3d/a/rv_n
for f in $D/rendus/d_*.tar; do p=$(basename $f .tar); tar xf $f; echo ok > $p/envoye; done
cat $D/rendus/partiels/d_chambre.tar.* | tar xf -; tar xf $D/rendus/partiels/d_canards.tar
```

Si la machine de départ existe encore, `/tmp/b3d/a` est déjà complet : passer directement au calcul.

**Commande exacte du calcul** (saute tout ce qui est fait ; à relancer si elle s'arrête) :

```bash
cd /tmp/b3d/a; bash calcule.sh plan_didier_n didier_nature rendu-temp-bernard
```

Elle doit afficher « reste 4 plans, 88 images » puis finir par « TOUT FINI ».

## Étapes suivantes
1. `bash suivi.sh d_gros d_final d_sous d_chambre d_canards d_grenouille` : regarder début, milieu, fin de ces plans (planche `v.jpg`), et d_bouchee.
2. Son : `../v/bin/python son_didier.py d_son.wav` (134,3 s ; mesuré à −14,6 LUFS, jamais écouté à l'oreille).
3. Montage par morceaux : `bash film_didier.sh a:0-12 b:13-24 c:25-37 d:38-49` (50 séquences, 0 à 49), puis assemblage et ajout du son sur le modèle de `assemble_rocky.sh`.
4. Contrôles : `verifie_film.py`, images noires, images figées, volume, durée 134,3 s ; regarder le raccord sur la terre dans d_queue.
5. Livrer `rendus/films/Ep04_n6_Didier_3D.mp4` découpé en morceaux de 80 Mo, avec les 3 moments où un coin d'image est libre.
6. Ensuite seulement : nadine, puis thierry.

## À savoir pour la suite
- Un objet créé à la première pose (queue, pieds) doit figurer dans `ACTEURS`, sinon il reste imprimé dans le décor (corrigé dans `didier_nature.py`).
- `studio_zones.py` : `studio.py` avec l'option `ZONES=1`, qui affiche les zones recalculées sans rien calculer ; `perime.py` en déduit les images à refaire. `verifie_archives.py` compare les archives poussées aux images locales.
