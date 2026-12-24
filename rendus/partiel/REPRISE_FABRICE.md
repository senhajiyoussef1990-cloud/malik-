# Fabrice (épisode 3) : reprise après la pause du 24 décembre, 21 h 50 UTC
1. `bash super_betes/trois_d/machine_animal.sh ep03` puis, dans `/tmp/b3d/a`, extraire dans `rv_n/` : tous les `rendus/f_*.tar` (recoller les morceaux `.tar.*` s'il y en a) et les partiels `cat rendus/partiel/f_colonne.tar.* | tar x -C rv_n` et de même `f_cou.tar.*`. Les plans finis retirés du dossier local restent dans la branche.
2. Reste à calculer : fin de f_colonne et f_cou, puis f_insecte et f_feuille : `SEULS=f_colonne,f_cou,f_insecte,f_feuille bash calcule.sh plan_fabrice_n fabrice_nature rendu-temp-fabrice`
3. f_dome, f_gros, f_rencontre, f_suspend : confiés à Sandrine, à prendre dans `rendus/` de la branche rendu-temp-sandrine.
4. Son : relancer `son_fabrice.py` si `son_fabrice.wav` manque. Montage : `bash film.sh fabrice fabrice Ep03_n5_Fabrice_3D`, puis contrôles (106,5 s, -15 LUFS) et livraison dans `rendus/films/`.
