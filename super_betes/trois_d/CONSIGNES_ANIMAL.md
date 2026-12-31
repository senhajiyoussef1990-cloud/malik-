# Une machine = un animal, du découpage au film fini

Chaîne YouTube française « Super-Bêtes ». Chaque animal est filmé comme dans un **vrai reportage animalier**. La voix existe déjà : on refait uniquement l'image et la bande-son, en 3D. Modèle à égaler ou dépasser : l'épisode 2 (`ep02/plan_jessica_n.py`, `ep02/jessica_nature.py`, `ep02/son_jessica.py`, et `gilbert_nature.py` pour un animal qui change d'état).

## Règles (non négociables)
1. **Réalisme maximal** : anatomie, poses, allure et vitesse de l'espèce réelle. Aucun geste humain, aucun accessoire, **aucun humain** à l'image.
2. **L'image montre ce que dit la voix, au moment où elle le dit.** Reprendre la transcription exacte dans `voix/repliques.json` (champ `mots` : [début, fin, mot]) et placer chaque plan phrase par phrase. Quand la voix parle d'une chose impossible à montrer (blague, comparaison humaine), rester sur l'animal dans une attitude qui va avec.
3. Le film commence par **3 à 4 s d'action de l'animal sans parole**, puis la voix.
4. **Son** : AUCUN bruit de pas, de marche, de grattement ni de creusement. Ambiance du milieu, quelques bruits discrets et justes (eau, insecte, souffle…), musique douce de `musique_libre/` (Kevin MacLeod, CC BY), et **musique d'action** quand il se passe quelque chose de fort (`action.py`, liste `ACTION` dans le plan). La musique reste nettement sous la voix. Jamais de musique ElevenLabs, jamais de nouvelle voix, aucun crédit ElevenLabs dépensé.
5. Textes à l'écran : `N° x`, puis PRÉNOM + « Espèce · lieu », puis 2 à 4 chiffres ou mots clés exacts et dits par la voix.
6. Jamais de 2D. Jamais d'image figée visible (un animal immobile respire ; un animal gelé ou desséché peut rester fixe si la caméra bouge). Pas deux fois le même cadrage à la suite.
7. **JAMAIS D'EFFET DE BOUCLE (demande ferme de l'utilisateur, 31 décembre 2026).** Aucune image montrée deux fois dans un film, aucun plan en boucle ni en aller-retour, aucune reprise d'un plan simplement recadré. Chaque phrase a sa propre prise. Un même point de vue revient au plus 2 fois, avec une autre partie de l'action, et jamais à moins de 30 s d'écart. L'animal ne refait pas le même geste au même rythme : varier l'action, l'angle et la distance. Contrôle obligatoire AVANT le calcul et avant de livrer : `python3 super_betes/trois_d/controle_repetition.py plan_<animal>_n.py` doit afficher OK.
8. **Shorts : le numéro et le prénom ne sont annoncés qu'UNE fois** (demande de l'utilisateur). L'accroche ne dit plus « Voici X, numéro N des … » : `ep03/vertical_3d.py` la coupe tout seul, `coupe_numero.py` corrige un Short déjà monté. Ne plus l'écrire dans les nouveaux textes. Les images de l'accroche ne doivent pas non plus revenir dans la suite du Short.

## Mise en route
`bash super_betes/trois_d/machine_animal.sh ep0X` prépare `/tmp/b3d/a` (tout à plat) et l'environnement Python `../v/bin/python`. Travailler dans `/tmp/b3d/a`, puis recopier les fichiers écrits dans `super_betes/trois_d/ep0X/` et les commiter.

## Ce qu'il faut écrire (dossier `ep0X/`)
- **`<animal>_nature.py`** : à partir du `<animal>.py` existant (animal et décor validés par le client : garder l'espèce, la couleur et le style, corriger les défauts visibles). Dictionnaire `PLANS` de **12 à 16 plans** : `cl` finesse (`gros`, `moyen`, `large`), `p` caméra, `c` point visé, `f` focale (largeur vue ≈ distance × 36 / f), `d` ouverture du diaphragme (flou), `fl` point net. Une fonction de mouvement par plan. Attention aux lignes du script d'origine qui testent `PLAN` ou font `dict(...)[PLAN]` (décor, premier plan flou) : prévoir une clé de décor pour les nouveaux plans.
  Varier : large, moyen, gros, macro, face, profil, dessus, dessous ; plusieurs vrais comportements.
- **`plan_<animal>_n.py`** : `DOSSIER`, `FIN`, `V` (voix, départ), `S` (début, fin, plan, 1re image, mode, vitesse, cadre début, cadre fin, options), `T` (textes), `MUSIQUES`, `ACTION`, `BOUCLE`, `besoin()`. Mode 0 = une fois, 1 = boucle (INTERDIT), (a, b) = (INTERDIT) aller-retour (seulement pour un animal posé, jamais pour une marche). Un couple de plans `('avant', 'apres')` fait un fondu entre deux plans de même cadrage : idéal pour geler, dégeler, sécher, repousser. Entre deux phrases 0,5 à 0,9 s ; 1,5 s à la fin. Plans de 2 à 5 s, un même plan revient avec un autre cadrage et d'autres images. Lancer le fichier affiche le total et la continuité.
- **`son_<animal>.py`** (`python son_<animal>.py son_<animal>.wav`).

Budget : **autant d'images que le film en montre** (environ 24 par seconde, soit 3 000 à 3 300 pour un animal), 35 à 45 plans différents. L'ancien budget de 1 000 images obligeait à répéter les plans : ne plus l'utiliser. Un plan vraiment immobile (gelé, desséché) peut n'avoir qu'une image, montrée une seule fois.

## Essayer avant de calculer
- Image d'essai : `EC=.4 bash essai_n.sh <animal>_nature "plan:image plan2:image"` → `nt/<plan>/` ; mouvement : `SC=<animal>_nature bash mouv1.sh plan 0-8-96` → `nt/m_plan.png` (penser à LEGER si le script le gère).
- **Regarder chaque plan** (outil Read) au début, au milieu et à la fin : animal bien cadré, net, rien qui traverse (pattes, sol, plantes devant l'œil), pattes au sol, lumière lisible, fond jamais vide, mouvement naturel. Corriger jusqu'à ce que ce soit beau, puis seulement lancer le calcul.
- 4 cœurs : pas plus de 2 rendus à la fois.

## Calculer, monter, vérifier
- `bash calcule.sh plan_<animal>_n <animal>_nature rendu-temp-<animal>` en arrière-plan (délai maximal 7200000 ms : la commande est coupée après 2 h, la relancer, elle reprend). Chaque plan fini est poussé sur la branche temporaire. Programmer un rappel (`send_later`) toutes les 2 h environ tant que ce n'est pas `TOUT FINI`.
- Dès qu'un plan est fini, regarder 3 images. Un défaut : corriger, effacer ce plan seulement (`rv_n/<plan>`), relancer.
- Film : `bash film.sh <animal> <animal> <Nom_du_film>` (lit `son_<animal>.wav`) → `films/<Nom>.mp4`. Nom : `Ep0X_nN_Prenom_3D`.
- Contrôle : `verifie_film.py films/<Nom>.mp4 <animal>` (une image par plan dans `films/v/`, à regarder toutes), `blackdetect`, `freezedetect`, niveau sonore autour de −15 LUFS, durée = `FIN`.
- Livraison : commiter le film découpé (`split -b 80M`) dans `rendus/films/` avec `git add -f`, pousser, puis écrire à la session principale.

## Git
Pousser **uniquement** sur la branche `rendu-temp-<animal>`. Pas de pull request, pas d'autre branche, pas de wav ni de musiques dans git. Ne jamais mettre d'adresse e-mail ni de nom de personne dans un fichier ou une requête. Commiter et pousser les scripts dès qu'ils marchent : la machine peut disparaître.

## Rendre compte
Écrire à la session principale (`send_message`, en français, court) à trois moments : scènes écrites et essayées (calcul lancé), blocage réel, film livré (nom du fichier, durée, défauts restants dits honnêtement). Aucune autre session ni aucun sous-agent à créer.

# Idées par animal

## Épisode 1 « Les immortels » (`ep01_les_immortels`)
- **sandrine** (n°6, voix s6_, grenouille des bois) : saut dans les feuilles mortes ; masque noir en gros plan ; elle se tasse sous trois feuilles et ferme les yeux ; elle GÈLE (fondu entre un plan d'automne et le même cadrage en décor gelé) ; plans gelés face, dessus, gros ; dégel par fondu inverse, le flanc se remet à battre, les yeux s'ouvrent ; elle repart en sautant. `s6_04` est coupée sur « Et au printemps- » : laisser 1,5 à 2 s de dégel sans parole avant `s6_05`.
- **kevin** (n°5, s5_, axolotl brun-vert SAUVAGE, jamais rose) : marche au fond du canal, sourire de face, nage, branchies en macro ; patte avant en moignon (sans sang) puis qui REPOUSSE en accéléré ; bout de queue qui repousse ; canal pollué, eau trouble, quand la voix parle de Mexico.
- **bernard** (n°4, s4_, rat-taupe nu) : creuse avec ses dents (terre qui tombe), dents en macro, peau fripée en macro, marche à reculons (il le fait vraiment), file d'ouvriers, tas de la colonie, immobile et souffle très lent quand il n'y a plus d'oxygène.
- **jeanclaude** (n°3, s3_, requin du Groenland) : très lent, surgit de l'obscurité ; œil avec son parasite en macro ; face, dessous, dessus, queue, cicatrices et fentes branchiales ; un jeune beaucoup plus petit à côté de lui (adolescence de 150 ans) ; banquise vue de dessous quand la voix parle du froid.
- **gerard** (n°2, s2_, tardigrade) : marche sur la mousse, griffes et bouche en macro ; se dessèche en tonnelet ; tonnelet dans la glace, sous la chaleur, puis dans l'ESPACE devant la Terre (le tonnelet seul, sans capsule ni appareil) ; l'eau revient, il se regonfle ; ses petits autour de lui. Prévoir aussi 2 plans larges pour l'ouverture de l'épisode, dont lui la voix s0_00 et s0_01 parlent.
- **josiane** (n°1, s1_, méduse Turritopsis) : plusieurs méduses au large, estomac rouge et tentacules en macro ; polypes ; petites méduses qui se détachent des polypes ; elle vieillit, coule, se roule en boule sur la roche, et de la boule repoussent des polypes ; elle remonte à la fin.

## Épisode 3 « Les costauds » (`ep03_les_costauds`)
- **ginette** (n°6, s6_, puce du chat) : saut soudain, marche entre les poils, corps plat vu de face ; elle s'accroupit, ressort armé, détente (ralenti puis vitesse réelle) ; vol ; arrivée sur un autre pelage.
- **fabrice** (n°5, s5_, fourmi des bois) : porte une graine, croise les collègues, colonne sur le dôme ; cou en macro (il porte tout) ; soulève plus gros que lui ; rentre avec sa graine. Pas de centrifugeuse ni de laboratoire à l'image.
- **bruno** (n°4, s4_, crocodile marin) : tronc qui flotte puis l'œil s'ouvre ; nage, berge de mangrove, gueule ouverte, dents en macro, gueule qui claque ; vue large de sa taille ; replonge. Ni capteur, ni ruban adhésif, ni voiture.
- **roger** (n°3, s3_, bousier taureau) : trouve la bouse, y grimpe, creuse, cornes en macro, duel dans le tunnel, le rival est éjecté, tire une charge énorme. Voix de l'ouverture `s0_01` aussi sur lui.
- **mimi** (n°2, s2_, acarien des mousses) : d'abord un très grand plan de mousse où elle est presque invisible ; puis approche ; huit pattes, griffes en macro ; s'agrippe dans le vent ; goutte d'eau énorme.
- **rocky** (n°1, s1_, crevette-mante paon) : sort de son terrier, yeux qui bougent séparément en macro, massues en macro, coup sur un coquillage (ralenti, bulle de cavitation, éclat), petit crabe qui s'enfuit, couleurs de face. Pas de vitre ni d'aquarium.

## Épisode 4 « Les bâtisseurs » (`ep04_les_batisseurs`)
Deux machines seulement, un animal après l'autre, sans se presser : la qualité passe avant la vitesse. Ordre : machine A didier, nadine, thierry ; machine B monique, paulette, herve.
- **didier** (n°6, castor du Canada) : ronge un tronc (copeaux), l'arbre tombe, traîne une branche dans l'eau, pose boue et branches sur le barrage, dents orange en macro, queue plate, écoute immobile l'eau qui coule, plonge vers l'entrée sous l'eau de la hutte, lac et barrage vus de loin et de haut. Ni enceinte, ni satellite, ni casque.
- **monique** (n°5, tisserin républicain) : nid géant dans l'acacia, large puis dessous (les trous), apporte un brin de paille, l'enfonce, entre et sort, voisins, soleil brûlant puis nuit froide (même cadrage, fondu), fauconnet d'Afrique posé à une entrée.
- **nadine** (n°4, araignée de Darwin) : discrète comme une écorce, lâche un fil dans le vent, fil au-dessus de la rivière, toile géante, tisse, insectes pris, fil en macro qui se tend et tient. Ni acier, ni gilet, ni autobus.
- **paulette** (n°3, termite champignonniste) : ouvrière pâle et aveugle, boulette de terre, milliers d'ouvrières, tour au lever du soleil, tunnels en coupe naturelle, jardin de champignons, reine énorme entourée d'ouvrières.
- **thierry** (n°2, jardinier satiné) : mâle bleu-noir à l'œil violet, tonnelle de brindilles, objets bleus naturels ou perdus, range, danse, femelle verte qui visite.
- **herve** (n°1, poisson-globe à taches blanches) : trace les sillons avec ses nageoires, rosace vue de dessus à plusieurs étapes, pose des morceaux de coquillage, femelle qui inspecte.

## Leçons de l'épisode 3
- Taches de lumière trop nettes dans le fond (ronds blancs) : `ep03/retouche_ronds.py rv_n/<plan>` les efface sans toucher à l'animal ; mieux, baisser les reflets avant le calcul.
- Garder un coin libre, sans animal, pendant 3 à 4 s à trois moments du film : on y pose ensuite la fiche d'identité (500×320), « Le saviez-vous ? » (500×150) et une fenêtre d'explication (520×396). Rien n'est à dessiner par la machine, mais indiquer ces trois moments dans le compte rendu.
- Sur certaines branches, des `.py` sont des liens : `cp -L`, et vérifier que `studio.py` et `nature.py` sont de vrais fichiers.
- Un décor flou précalculé peut faire disparaître une feuille au bord de l'animal : comparer un plan avec `PLEIN=1`.
- L'animal doit bouger un peu dans chaque gros plan (souffle, antennes, yeux) ; pas de saut visible entre deux morceaux du même plan.
