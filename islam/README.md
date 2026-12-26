# Chaîne YouTube : apprendre l'islam pas à pas

Une chaîne tenue comme une classe, une leçon par jour. Le professeur est une voix chaleureuse, jamais visible : à l'écran, on voit le cours, dans un style sobre et académique. Islam sunnite, école malikite, pour les curieux, les convertis et les musulmans qui veulent reprendre les bases.

- [`PLAN_120_EPISODES.md`](PLAN_120_EPISODES.md) : le programme complet, leçon par leçon
- [`LEXIQUE.md`](LEXIQUE.md) : tous les mots arabes du parcours
- [`calendrier.csv`](calendrier.csv) : les dates de publication (s'ouvre dans Excel)
- [`episodes/`](episodes/) : les textes écrits, avec leurs sources. Contrôle : `python3 outils/verifier_textes.py`
- `programme.txt` : la source. On modifie ce fichier, puis on lance `python3 outils/generer_plan.py`, qui vérifie tout et réécrit les trois autres. La date de départ est en haut du script.

## La chaîne

**Noms possibles** (disponibilité à vérifier sur YouTube) : « La classe d'islam », « L'islam pas à pas », « Mon professeur d'islam ».

**Présentation :**
> Apprendre l'islam depuis le début, une leçon par jour. Théorie et pratique, islam sunnite, école malikite. Curieux, convertis, musulmans : bienvenue en classe. Commencez par l'épisode 1.

**Commentaire épinglé :** le sommaire des dix modules et le lien vers l'épisode 1.
**Rangement :** une playlist par module.

## Une leçon (Short vertical, 2 min 30 au plus)

1. **Une vraie question** pour commencer, posée calmement.
2. **La source** : qui rapporte le récit, dans quel recueil.
3. **Le raisonnement**, étape par étape, avec les mots arabes.
4. **La réponse** à la question du début.
5. **À retenir** : les mots arabes, avec un silence pour les répéter.

**Ton :** posé, précis, bienveillant. **Style :** fond vert sombre, texte clair, traits dorés, mouvements lents, source affichée. Ni musique, ni bruitages, ni gadgets, ni personnage dessiné. À la fin de chaque module, une vidéo longue réunit les leçons.

## Fabriquer une vidéo

1. Écrire `video/epNN/segments.json` (les phrases de la voix) et `video/epNN/anim.html` (l'animation).
2. Pousser sur la branche : GitHub fabrique la voix et la range dans `video/epNN/voix`.
3. `python3 outils/monter.py epNN video/epNN/voix sortie/EpisodeNN.mp4` assemble la vidéo.

Voix provisoire gratuite : `en-AU-WilliamMultilingualNeural`. Ne pas prendre `fr-FR-RemyMultilingualNeural` : elle saute les mots arabes sans prévenir.

## Les mots arabes

1. Tout mot arabe est **écrit en arabe avec ses voyelles dans le texte donné à la voix** : اللَّه, مُحَمَّد, صَلَاة. Jamais « Allah » ou « salat ». Le script de contrôle refuse les mots phonétiques les plus courants.
2. À l'écran : le mot en arabe et son sens en français, sans phonétique.
3. Le symbole ﷺ se remplace, dans le texte de la voix, par la formule entière : صَلَّى اللَّهُ عَلَيْهِ وَسَلَّم.
4. La voix choisie doit bien parler français **et** arabe. Test à faire avant toute production : اللَّه, مُحَمَّد, الحَمْدُ لِلَّه, الصِّرَاط, العَصْر, الظُّهْر, الوُضُوء, غُسْل, قَلْب. Une personne arabophone valide à l'oreille.
5. Un mot raté se corrige en l'enregistrant seul, puis en le plaçant au montage.
6. **Le القُرْآن n'est jamais récité par une voix de synthèse** : on utilise un vrai récitateur, avec son autorisation, de préférence en lecture وَرْش. La voix du professeur n'en donne que le sens.

## Le sérieux du contenu

- **Relecture obligatoire** : chaque texte est validé par un imam ou un professeur formé au droit malikite avant publication. Ce programme a été préparé avec une IA, qui peut se tromper ; les sources indiquées sont à vérifier dans les livres.
- Textes de base : la *Risâla* d'Ibn Abî Zayd al-Qayrawânî, *al-Murchid al-Mu'în* d'Ibn 'Âchir, le *Muwatta'* de l'imam Mâlik.
- On enseigne l'avis le plus connu de l'école, et on signale les divergences sans attaquer les autres.
- Pas d'avis religieux personnel en commentaire : les cas particuliers (divorce, héritage, santé, argent) sont renvoyés vers un savant, et vers un médecin pour la santé.
- Pas d'image du Prophète ﷺ, des autres prophètes ni des anges : lieux, calligraphies, cartes, objets.
- Pas de politique, pas de moquerie envers une autre religion.
