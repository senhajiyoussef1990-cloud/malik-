# Chaîne de bruits blancs : mode d'emploi

## Fabriquer une vidéo

**Depuis le téléphone ou le navigateur** (dès que ce dossier est sur la branche `main`) :
GitHub → onglet **Actions** → « Fabriquer une vidéo de bruit blanc » → **Run workflow** → choisir la vidéo.
À la fin, télécharger le ZIP en bas de la page. Il est gardé 5 jours.

**Depuis un ordinateur** (ffmpeg, Python, `pip install numpy pillow`) :

    python bruits/fabriquer.py lune-bebe              # 8 h
    python bruits/fabriquer.py lune-bebe --duree 2m   # extrait
    python bruits/fabriquer.py lune-bebe --duree 10h --noir 30m

Vous obtenez la vidéo (`.mp4`), la miniature (`.jpg`) et le titre, la description et les tags (`.txt`).
Les textes parlent de 8 heures : adaptez-les si vous changez la durée.
Pour créer d'autres vidéos, copiez un bloc de `catalogue.json` et changez le son, le décor, les couleurs et les textes.

- Sons : `blanc`, `blanc-doux`, `rose`, `brun`, `pluie`, `vagues`, `ventilateur`, `cocon`
- Décors : `lune`, `mer`, `pluie`, `halo`, `ventilateur`

## Avant la première mise en ligne

1. Créer la chaîne, puis valider son numéro sur youtube.com/verify. Sans cela, YouTube refuse les vidéos de plus de 15 minutes. La limite est ensuite de 12 heures.
2. Écouter la vidéo sur un téléphone et sur une enceinte.
3. Mettre en ligne en « non répertorié », attendre la fin du traitement (long pour 8 h), vérifier, puis passer en public.

## Ordre de publication conseillé

Deux vidéos par semaine pendant quatre semaines, en alternant les publics :

| Semaine | Vidéo 1 | Vidéo 2 |
|---|---|---|
| 1 | lune-bebe | brun-adulte |
| 2 | pluie-adulte | cocon-bebe |
| 3 | vagues-adulte | sèche-cheveux (à créer) |
| 4 | ventilateur | rose-nuit |

Faire quatre listes de lecture : « Bébé », « Dormir », « Nature », « Maison ».
Ensuite, regarder dans YouTube Studio la durée moyenne de visionnage et les recherches qui amènent du monde, et développer les deux sons qui marchent le mieux.

## Trois points à surveiller

**La monétisation n'est pas acquise.** YouTube exclut les contenus répétitifs ou produits en série avec peu de différences d'une vidéo à l'autre, et cela peut toucher toute la chaîne. Des bruits blancs générés sont exposés à ce risque. Pour le réduire : peu de vidéos, vraiment différentes, et une part personnelle (sons enregistrés vous-même, images filmées, explications en voix ou en description). Ne publiez pas dix variantes du même bruit.

**« Conçu pour les enfants ».** YouTube demande de le déclarer pour chaque vidéo. Une vidéo destinée aux parents n'est pas forcément « pour enfants », mais la décision et la responsabilité vous reviennent : lisez la page d'aide « Définir l'audience ». Si vous cochez oui, les publicités personnalisées et les commentaires sont coupés.

**La sécurité des bébés.** Gardez la consigne de volume et de distance dans la description des vidéos bébé. N'écrivez jamais qu'une vidéo soigne les coliques, l'insomnie ou les acouphènes.
