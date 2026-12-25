# Ordres pour Grok

Grok anime les images, Claude fait les voix, les sous-titres et le montage. Tout ce qu'il faut est dans ce dossier. **Ne rien modifier en dehors de `Grok/`.**

## Ce que Grok doit faire
1. Suivre les épisodes dans l'ordre de la liste ci-dessous, et les plans dans l'ordre de leur numéro.
2. Ouvrir le dossier de l'épisode, puis son fichier `README.md`. Faire seulement les plans marqués **à faire**.
3. Prendre l'image indiquée comme **première image** de la vidéo (image vers vidéo).
4. Suivre la consigne du plan **telle quelle**. Les phrases en français sont dites en français.
5. Réglages : format vertical 9:16, meilleure qualité possible, durée indiquée, son activé, pas de musique.
6. Déposer la vidéo dans le dossier `videos` de l'épisode, sous le nom exact indiqué (par exemple `videos/plan_02.mp4`), sur la branche `claude/wonderful-sagan-3cr70a`.
7. Ne modifier ni les images, ni les consignes, ni les autres fichiers.

## Les personnages
Les images de référence sont dans `references/` : le renard et le mouton, de face et de dos. Ils doivent toujours leur ressembler. Elles servent de modèle, elles ne sont pas à animer.

## À vérifier avant de déposer une vidéo
- mêmes personnages, mêmes vêtements et même décor que sur l'image ;
- mains à cinq doigts, dans le bon sens ; chaque pied relié à sa jambe ;
- un seul plan, sans coupure, sans texte et sans personnage ajouté ;
- quand personne ne parle, les bouches restent fermées ;
- la fable (images en noir et blanc) reste en noir et blanc.

Si un point n'est pas bon, refaire la vidéo avant de la déposer.

## Épisodes, dans l'ordre
| Ordre | Épisode | À faire maintenant | Vidéos reçues | Images en cours |
|---|---|---|---|---|
| 1 | [Épisode 39 : « Coucou, j'ai changé de numéro »](episode_39/README.md) | 3 | 3 | 16 |
| 2 | [Épisode 34 : « Le colis bloqué »](episode_34/README.md) | 0 | 0 | 19 |
| 3 | [Épisode 35 : « L'IA qui te donne toujours raison »](episode_35/README.md) | 0 | 1 | 18 |
| 4 | [Épisode 36 : « La livraison offerte »](episode_36/README.md) | 0 | 0 | 20 |
| 5 | [Épisode 37 : « La salle de sport de janvier »](episode_37/README.md) | 0 | 1 | 18 |
| 6 | [Épisode 38 : « Le faux conseiller bancaire »](episode_38/README.md) | 0 | 0 | 20 |
| 7 | [Épisode 40 : « La montre qui note ton sommeil »](episode_40/README.md) | 0 | 1 | 19 |
| 8 | [Épisode 41 : « L'appli de rencontre »](episode_41/README.md) | 0 | 0 | 19 |

La même liste, faite pour être lue par un programme, est dans `ordres.json`.
