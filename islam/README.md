# Page Facebook : apprendre l'islam pas à pas

Une page tenue comme une classe : un professeur, des élèves, une leçon par jour. Islam sunnite, école malikite, pour les curieux, les convertis et les musulmans qui veulent reprendre les bases.

- [`PLAN_120_EPISODES.md`](PLAN_120_EPISODES.md) : le programme complet, leçon par leçon
- [`LEXIQUE.md`](LEXIQUE.md) : tous les mots arabes du parcours
- [`calendrier.csv`](calendrier.csv) : les dates de publication (s'ouvre dans Excel)
- [`episodes/`](episodes/) : les textes écrits, avec leurs sources. Contrôle : `python3 outils/verifier_textes.py`
- `programme.txt` : la source. On modifie ce fichier, puis on lance `python3 outils/generer_plan.py`, qui vérifie tout et réécrit les trois autres. La date de départ est en haut du script.

## La page

**Noms possibles** (disponibilité à vérifier sur Facebook) : « La classe d'islam », « L'islam pas à pas », « Mon professeur d'islam ».

**Présentation :**
> Apprendre l'islam depuis le début, une leçon par jour. Théorie et pratique, islam sunnite, école malikite. Curieux, convertis, musulmans : bienvenue en classe. Commencez par l'épisode 1.

**Publication épinglée :** le sommaire des dix modules et le lien vers l'épisode 1.
**Rangement :** une playlist par module.

## Une leçon (environ 90 secondes, vertical)

1. **Salut et rappel** (5 s) : le numéro de la leçon et ce qu'on a vu hier.
2. **La question du jour** (5 s).
3. **L'explication** (30 à 50 s) : une seule idée, des mots simples, un exemple. En pratique : le geste au ralenti, puis en vitesse réelle.
4. **Le mot arabe** (10 s) : dit deux fois, avec un silence pour que l'élève répète.
5. **L'exercice** (5 s), puis l'annonce de la leçon suivante.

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
