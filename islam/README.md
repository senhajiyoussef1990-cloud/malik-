# Chaîne YouTube : apprendre l'islam pas à pas

Une chaîne tenue comme une classe : de vrais cours, pas des Shorts. Le professeur est une voix chaleureuse, jamais visible : à l'écran, on voit le cours, dans un style sobre et académique. Islam sunnite, école malikite, pour les curieux, les convertis et les musulmans qui veulent reprendre les bases.

- [`cours/`](cours/) : les leçons. Dans chaque dossier, `lecon.py` est la source et `LECON.md` la version à lire et à faire relire.
- L'ancien programme en épisodes courts (`PLAN_120_EPISODES.md`, `episodes/`, `calendrier.csv`, `video/ep05/`) est abandonné. Il est gardé comme réserve.

## Règle numéro un : rien d'inventé

Chaque leçon suit un vrai manuel, dans son ordre : la رِسَالَة d'Ibn Abî Zayd al-Qayrawânî (école malikite), traduction Léon Bercher revue par Mohammed Zawi ([texte](https://archive.org/details/AlQayrawaniLaRissala)). Le professeur lit, relie et fait répéter. Il n'ajoute ni avis, ni comparaison, ni règle de son cru.

- La source, avec la page, reste affichée à l'écran.
- `outils/verifier_sources.py` compare chaque citation, en arabe et en français, avec les livres. Une leçon avec un écart n'est pas fabriquée.
- Un imam ou un professeur malikite relit avant publication.

## La chaîne

**Noms possibles** (disponibilité à vérifier sur YouTube) : « La classe d'islam », « L'islam pas à pas », « Mon professeur d'islam ».

**Présentation :**
> Apprendre l'islam depuis le début. Théorie et pratique, islam sunnite, école malikite. Curieux, convertis, musulmans : bienvenue en classe. Commencez par la leçon 1.

**Commentaire épinglé :** le sommaire des leçons et le lien vers la leçon 1.
**Rangement :** une playlist par partie du livre.

## Une leçon (vidéo horizontale, 8 à 12 minutes)

1. Le plan, toujours visible à gauche.
2. La lecture du livre, passage par passage : l'arabe, la traduction, la source.
3. La pratique : on écoute, puis on répète pendant un silence.
4. Trois questions de révision, puis le travail pour la prochaine fois.

**Ton :** posé, précis, bienveillant. **Style :** fond vert sombre, texte clair, traits dorés. Ni musique, ni bruitages. Les gestes sont montrés par des dessins animés sobres, sans visage (`cours/dessins.js`).

**Langue :** compréhensible par n'importe qui, même un enfant qui découvre tout. Phrases courtes. Chaque citation du livre reste mot pour mot, puis elle est expliquée « en mots simples ». L'explication ne dit rien que le livre ne dise.

## Fabriquer une leçon

1. Écrire `cours/leconNN/lecon.py`, puis `python3 outils/preparer_cours.py leconNN`.
2. `python3 outils/verifier_sources.py leconNN …` : zéro écart exigé.
   `outils/verifier_langue.py` (lancé par GitHub à chaque changement) : orthographe, grammaire, typographie, en français et en arabe, de tout ce qui est dit ou affiché. Zéro faute exigée. Une fausse alerte s'accepte, après examen, dans `cours/langue_acceptee.json`.
   `outils/liaisons.py` : toutes les liaisons obligatoires s'entendent, et les facultatives quand la voix y arrive. `voix_naturelle.py` refait une phrase tant qu'il en manque.
3. Pousser sur la branche : GitHub fabrique la voix provisoire dans `cours/leconNN/voix`.
4. `python3 outils/monter_cours.py leconNN cours/leconNN/voix sortie/Lecon.mp4`.

**Voix (sans ElevenLabs) :** français par Qwen3-TTS (libre, Apache 2.0) sur le timbre « fabieng » de Kyutai (CC0), la « voix 9 » choisie par le propriétaire de la chaîne ; arabe par `ar-SA-HamedNeural` ; les **mots arabes isolés** reçoivent le timbre de la voix française (`outils/timbre_arabe.py`, choix du propriétaire), les phrases arabes entières gardent la voix d'avant ; اللَّه et les formules qui le contiennent par `ar-YE-SalehNeural`, dont le « â » est grave (`cours/sons/`). `outils/voix_naturelle.py`, lancé par GitHub quand `segments.json` change, ne refait que les phrases modifiées et réécoute chaque phrase.

## Les mots arabes

1. Tout mot arabe est **écrit en arabe avec ses voyelles dans le texte donné à la voix** : اللَّه, مُحَمَّد, صَلَاة. Jamais « Allah » ou « salat ». Le script de contrôle refuse les mots phonétiques les plus courants.
2. À l'écran : le mot en arabe, sa phonétique et son sens en français. À l'oreille : l'arabe est dit lentement, jusqu'à la dernière syllabe (`outils/arabe.py`, sons dans `cours/arabe/`).
3. Le symbole ﷺ se remplace, dans le texte de la voix, par la formule entière : صَلَّى اللَّهُ عَلَيْهِ وَسَلَّم.
4. La voix choisie doit bien parler français **et** arabe. Test à faire avant toute production : اللَّه, مُحَمَّد, الحَمْدُ لِلَّه, الصِّرَاط, العَصْر, الظُّهْر, الوُضُوء, غُسْل, قَلْب. Une personne arabophone valide à l'oreille.
5. Un mot raté se corrige en l'enregistrant seul, puis en le plaçant au montage.
6. **Le القُرْآن n'est jamais récité par une voix de synthèse** : les versets sont de vrais enregistrements de Saad Al-Ghamidi (choix du propriétaire de la chaîne, lecture حَفْص), placés avec `"@096001-096005"` dans `lecon.py`. `outils/recitation.py` ne coupe que dans un vrai silence et refuse un verset que le récitateur enchaîne au suivant. Les sons ne sont pas dans le dépôt. **Autorisation de diffusion à obtenir avant de publier.** La voix du professeur n'en donne que le sens.
   Même règle pour la shahada, لَا إِلَٰهَ إِلَّا اللَّهُ et les invocations : `outils/formules.py` met au montage des lectures humaines sans écho, prises sur archive.org (lecteurs non nommés, droits à vérifier avant publication). La shahada enseignée est la forme courte : « … وَأَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللَّهِ ». La forme longue (وَحْدَهُ لَا شَرِيكَ لَهُ … عَبْدُهُ وَرَسُولُهُ) est réservée au tachahhoud et aux ablutions.

## Le sérieux du contenu

**Marques de respect (choix du propriétaire).** La première fois que la voix nomme Dieu dans une leçon, elle dit « اللَّه, سُبْحَانَهُ وَتَعَالَى » ; ensuite elle dit « Dieu ». Après le nom « مُحَمَّد », et seulement après ce nom (jamais après « le Prophète »), elle ajoute « صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ ». Ces formules sont dites d'un trait, à vitesse naturelle, sans silence avant ni après. Jamais dans un verset, une citation, la shahada (ni son sens) ou l'appel à la prière. Ces formules sont expliquées au début de la leçon 1.

**Règle du propriétaire : on respecte scrupuleusement le livre.** Les mots exacts du livre, en arabe et en français, sont à l'écran, entre guillemets, avec la page. **La voix, elle, parle comme un professeur** : elle s'adresse à l'élève, pose des questions, prend des exemples de tous les jours et donne la règle avec des mots simples. Elle ne dit pas « le livre dit », « l'auteur dit » ni « je te lis » : l'écrivain, sa vie et le livre sont présentés une fois, dans la leçon 1. Le sens doit rester exactement celui du livre (« quand le soleil est couché » n'est pas « le coucher du soleil »), et rien n'y est ajouté. Exception choisie : quand le texte arabe dit سُنَّة, on dit « sunna » à la place de « traditionnel » de la traduction, hors des guillemets, et l'écran le signale. On ne remplace jamais une formule, une forme ou un ordre du livre par un autre. Si le livre donne plusieurs formes, ou si une phrase n'y est pas mot pour mot, on lui pose la question avant d'écrire la leçon.

- **Relecture obligatoire** : chaque texte est validé par un imam ou un professeur formé au droit malikite avant publication. Ce programme a été préparé avec une IA, qui peut se tromper ; les sources indiquées sont à vérifier dans les livres.
- Textes de base : la *Risâla* d'Ibn Abî Zayd al-Qayrawânî, *al-Murchid al-Mu'în* d'Ibn 'Âchir, le *Muwatta'* de l'imam Mâlik.
- On enseigne l'avis le plus connu de l'école, et on signale les divergences sans attaquer les autres.
- Pas d'avis religieux personnel en commentaire : les cas particuliers (divorce, héritage, santé, argent) sont renvoyés vers un savant, et vers un médecin pour la santé.
- Pas d'image du Prophète ﷺ, des autres prophètes ni des anges : lieux, calligraphies, cartes, objets.
- Pas de politique, pas de moquerie envers une autre religion.

## Crédits à recopier sous chaque vidéo

- Salut du début et de la fin : voix humaine, extrait de youtube.com/watch?v=FsNclDLvupu, licence CC BY (extrait coupé et mis au même volume).
- Appel à la prière (leçon 10) : voix d'un muezzin de Casablanca, prise sur archive.org sans licence connue ; accord à obtenir avant de publier. `outils/adhan.py` remet ses phrases dans l'ordre exact du livre. Le son reste hors du dépôt.
- Dessins des leçons 8 (sauf le visage), 9 et 10 : créations originales.
- Dessins des ablutions (leçon 6) : animation et composition originales. Formes de base : [Healthicons](https://healthicons.org) (MIT), [Font Awesome Free](https://fontawesome.com) (CC BY 4.0), [Game-icons.net](https://game-icons.net) (CC BY 3.0), recoloriées et animées.

## Publier

`python3 outils/publications.py DOSSIER` fabrique `publications.html` : titre, description, chapitres et mots-clés de chaque leçon, avec boutons « Copier ». `DOSSIER/fN/donnees.json` vient du montage. Pour une nouvelle leçon, compléter le dictionnaire `L`, puis la liste `M` de `outils/miniatures.js` (images dans `miniatures/`).
