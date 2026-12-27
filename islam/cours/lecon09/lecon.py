# Leçon 9. Tout vient du livre, avec la page. Choix du propriétaire : premier avis du livre, puis signaler l'autre. Dessins : cours/dessins.js.
NUMERO, TITRE = 9, "Les cinq prières et leurs heures"
PLAN = ["Rappel", "Les cinq noms", "Le jour", "Le soir", "Pratique et révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C8 = "رِسَالَة, chapitre 8, p. 31. " + B
C82 = "رِسَالَة, chapitre 8, p. 31-32. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la neuvième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu es content de revenir.", .5),
 ("Bienvenue dans cette neuvième leçon. Prends ton temps, nous irons doucement.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 9", x="Les cinq prières et leurs heures", s="Lecture guidée de la رِسَالَة, chapitre 8")], d=[
 ("Tu sais maintenant te purifier. Il est temps de parler de la prière.", .5),
 ("Aujourd'hui, tu vas apprendre le nom des cinq prières, et l'heure de chacune.", .9)]),

dict(p=1, h="Rappel de la leçon 8", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot التَّيَمُّم ?", y="Se purifier avec la terre, sans eau"),
 dict(t="qu", q=3, r=4, x="Combien de fois pose-t-on les mains sur la terre ?", y="Deux fois")],
 s="رِسَالَة, chapitre 6, p. 29", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot التَّيَمُّم ?", 4.0), ("Se purifier avec la terre, sans eau.", .8),
 ("Et combien de fois pose-t-on les mains sur la terre ?", 4.0), ("Deux fois.", .9)]),

dict(p=2, h="Cinq prières, chaque jour", e=[
 dict(t="cit", q=1, a="وَالصَّلَوَاتُ الخَمْسُ فَرِيضَةٌ", f="« Les cinq prières sont d'obligation divine. »")],
 s="رِسَالَة, chapitre 40, p. 120. " + B, d=[
 ("Deuxième partie. Combien y a-t-il de prières dans une journée ? Cinq. Et voici ce qu'en dit le livre, au chapitre quarante.", .5),
 ("وَالصَّلَوَاتُ الخَمْسُ فَرِيضَةٌ.", .8),
 ("« Les cinq prières sont d'obligation divine. » C'est-à-dire que Dieu les demande à chaque musulman.", .9)]),
dict(p=2, h="Chaque prière a son heure", e=[
 dict(t="mot", q=0, a="فَإِذَا قَضَيۡتُمُ ٱلصَّلَوٰةَ فَٱذۡكُرُواْ ٱللَّهَ قِيَٰمٗا وَقُعُودٗا وَعَلَىٰ جُنُوبِكُمۡۚ فَإِذَا ٱطۡمَأۡنَنتُمۡ فَأَقِيمُواْ ٱلصَّلَوٰةَۚ إِنَّ ٱلصَّلَوٰةَ كَانَتۡ عَلَى ٱلۡمُؤۡمِنِينَ كِتَٰبٗا مَّوۡقُوتٗا", f="« … la Salât demeure, pour les croyants, une prescription, à des temps déterminés. »")],
 s="Coran, sourate 4, verset 103. Récitation : Saad Al-Ghamidi. Trad. M. Hamidullah", d=[
 ("Dans le Coran, Dieu dit que chaque prière a son heure. Écoute ce verset en entier.", .7),
 ("@004103", 1.0),
 ("À la fin de ce verset, Dieu dit que la prière est « une prescription, à des temps déterminés. »", .6),
 ("En mots simples : elle est obligatoire, et chaque prière se fait à son heure.", .9)]),
dict(p=2, h="Les cinq noms", e=[
 dict(t="lig", q=1, a="الصُّبْح", f="À l'aube"), dict(t="lig", q=2, a="الظُّهْر", f="Au milieu du jour"),
 dict(t="lig", q=3, a="العَصْر", f="L'après-midi"), dict(t="lig", q=4, a="المَغْرِب", f="Au coucher du soleil"), dict(t="lig", q=5, a="العِشَاء", f="La nuit")],
 s=C8, d=[
 ("Voici leurs noms, dans l'ordre de la journée. Écoute, puis répète après moi.", .6),
 ("À l'aube, c'est الصُّبْح.", 3.0), ("Au milieu du jour, c'est الظُّهْر.", 3.0), ("L'après-midi, c'est العَصْر.", 3.0),
 ("Au coucher du soleil, c'est المَغْرِب.", 3.0), ("Et la nuit, c'est العِشَاء.", 3.0)]),

dict(p=3, h="1. La prière de l'aube", g=[["aube", 1], ["aubeFin", 4]], e=[
 dict(t="geste", q=1, a="فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ", f="Début : « quand l'aurore fend [les ténèbres] en répandant de la lumière à l'extrême Est »"),
 dict(t="pt", q=4, x="Fin : « la clarté brillante qui … accompagne l'apparition du bord du disque solaire »")],
 s=C8, d=[
 ("Troisième partie : les prières du jour. Je te lis les mots du livre, puis je te les explique. La première est الصُّبْح.", .5),
 ("فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ.", .8),
 ("Son temps commence « quand l'aurore fend les ténèbres, en répandant de la lumière à l'extrême Est. »", .7),
 ("Les ténèbres, c'est le noir de la nuit. L'aurore, c'est la première lumière du matin.", .8),
 ("La fin de son temps, c'est « la clarté brillante » qui « accompagne l'apparition du bord du disque solaire. »", .7),
 ("Le disque solaire, c'est le soleil, tout rond. Il fait donc bien clair, et le bord du soleil va se montrer.", .8),
 ("Et le livre ajoute : « il est plus méritoire de choisir le début pour prier. » Plus méritoire, c'est-à-dire que c'est mieux.", .9)]),
dict(p=3, h="Une astuce : regarder l'ombre", g=[["midi", 1], ["ombre1", 3]], e=[
 dict(t="pt", q=1, x="Plante un bâton dans le sol : il fait une ombre"),
 dict(t="pt", q=2, x="Au milieu du jour, l'ombre est très courte"),
 dict(t="pt", q=3, x="Puis le soleil descend, et l'ombre grandit")],
 s="Exemple de la chaîne, pour comprendre l'ombre dont parle la رِسَالَة, chapitre 8, p. 31", d=[
 ("Pour les deux prières suivantes, le livre parle de l'ombre. Voici un exemple, pour bien comprendre.", .5),
 ("Imagine un bâton planté dans le sol. Avec le soleil, il fait une ombre.", .7),
 ("Au milieu du jour, le soleil est tout en haut. L'ombre est alors très courte.", .7),
 ("Ensuite, le soleil descend, et l'ombre grandit.", 2.4)]),
dict(p=3, h="2. La prière du milieu du jour", g=[["midi", 0], ["ombre1", 4]], e=[
 dict(t="geste", q=1, a="إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ", f="Début : « le moment où le soleil décline du milieu du ciel et où l'ombre commence à augmenter »"),
 dict(t="pt", q=4, x="Fin : « le moment où l'ombre de chaque objet devient égale à cet objet »")],
 s=C8, d=[
 ("La deuxième prière est الظُّهْر. Le livre l'appelle « la prière du milieu du jour. »", .5),
 ("إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ.", .8),
 ("Son temps commence au « moment où le soleil décline du milieu du ciel et où l'ombre commence à augmenter. »", .7),
 ("Décliner, c'est descendre. Le soleil était tout en haut, et il commence à descendre.", .8),
 ("La fin de son temps, c'est « le moment où l'ombre de chaque objet devient égale à cet objet. »", 1.6),
 ("Pour un bâton, l'ombre a grandi d'une fois sa taille. On ne compte pas la petite ombre du milieu du jour.", .9)]),
dict(p=3, h="Et en été ?", g=[["midi", 0]], e=[
 dict(t="cit", q=1, f="« En été, il est recommandé de retarder cette prière jusqu'au moment où l'ombre de chaque chose a augmenté d'un quart »"),
 dict(t="pt", q=3, x="Le livre cite aussi d'autres avis")],
 s=C8, d=[
 ("Que fait-on en été ? Le livre répond.", .5),
 ("« En été, il est recommandé de retarder cette prière jusqu'au moment où l'ombre de chaque chose a augmenté d'un quart. »", .7),
 ("Un quart, c'est un petit morceau : quatre quarts font un bâton entier.", .7),
 ("Le livre cite aussi d'autres avis sur ce point.", .9)]),
dict(p=3, h="3. La prière de l'après-midi", g=[["ombre1", 0], ["ombre2", 3]], e=[
 dict(t="geste", q=1, a="وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ", f="Début : la fin du temps de la prière précédente"),
 dict(t="pt", q=3, x="Fin : « le moment où l'ombre de chaque objet devient égale à deux fois celui-ci »"),
 dict(t="pt", q=5, x="Un autre avis, celui de Malik : « tant que le soleil ne pâlit pas »")],
 s=C8, d=[
 ("La troisième prière est العَصْر, la prière de l'après-midi.", .5),
 ("وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ.", .8),
 ("Le début de son temps, c'est la fin du temps de la prière précédente. L'une finit, et l'autre commence.", .8),
 ("La fin de son temps, c'est « le moment où l'ombre de chaque objet devient égale à deux fois celui-ci. »", 1.6),
 ("Pour un bâton, l'ombre a grandi de deux fois sa taille.", .7),
 ("Le livre cite aussi d'autres avis. Selon Malik, ce temps dure « tant que le soleil ne pâlit pas. » Pâlir, c'est devenir moins vif, moins brillant.", .9)]),

dict(p=4, h="4. La prière du coucher du soleil", g=[["couchant", 2]], e=[
 dict(t="geste", q=1, a="فَوَقْتُهَا غُرُوبُ الشَّمْسِ", f="« … son temps, c'est le coucher du soleil. »"),
 dict(t="pt", q=3, x="« Quand donc le soleil se cache derrière le voile [de la nuit tombante] cette prière est obligatoire et on ne peut la retarder. »")],
 s=C8, d=[
 ("Quatrième partie : les prières du soir. La quatrième prière est المَغْرِب.", .5),
 ("فَوَقْتُهَا غُرُوبُ الشَّمْسِ.", .8),
 ("« Son temps, c'est le coucher du soleil. »", 1.8),
 ("« Quand donc le soleil se cache derrière le voile de la nuit tombante, cette prière est obligatoire et on ne peut la retarder. »", .8),
 ("Le livre ajoute : « Elle n'a qu'un seul moment. » On la fait donc tout de suite.", .9)]),
dict(p=4, h="5. La prière de la nuit", g=[["rouge", 0], ["nuit", 2]], e=[
 dict(t="geste", q=1, a="غَيْبُوبَةُ الشَّفَقِ", f="Début : quand « disparaît la lueur crépusculaire du soir »"),
 dict(t="pt", q=4, x="Jusqu'au « premier tiers de la nuit pour ceux qui veulent la différer en raison d'une occupation ou d'une excuse »"),
 dict(t="pt", q=6, x="« Mais il vaut mieux faire cette prière tout au début de son temps. »")],
 s=C82, d=[
 ("La cinquième prière est العِشَاء.", .5),
 ("غَيْبُوبَةُ الشَّفَقِ.", .8),
 ("Son temps commence quand « disparaît la lueur crépusculaire du soir. »", 1.6),
 ("Cette lueur, « c'est la lueur rouge qui subsiste au couchant, produite par les derniers rayons du soleil. » On attend donc que le rouge ait disparu du ciel.", .8),
 ("Ce temps dure jusqu'à la fin du « premier tiers de la nuit pour ceux qui veulent la différer en raison d'une occupation ou d'une excuse. »", .7),
 ("Différer, c'est faire plus tard. Le premier tiers, c'est la nuit coupée en trois parts : on prend la première.", .7),
 ("« Mais il vaut mieux faire cette prière tout au début de son temps. »", .9)]),
dict(p=4, h="Avant et après cette prière", e=[
 dict(t="cit", q=1, f="« Il est réprouvable de dormir avant et, après, de s'entretenir de choses qui n'ont point un caractère d'occupation [sérieuse]. »")],
 s="رِسَالَة, chapitre 8, p. 32. " + B, d=[
 ("Le livre donne encore une règle pour la prière de la nuit.", .5),
 ("« Il est réprouvable de dormir avant et, après, de s'entretenir de choses qui n'ont point un caractère d'occupation sérieuse. »", .7),
 ("Réprouvable, c'est-à-dire que ce n'est pas bien vu. S'entretenir, c'est discuter.", .7),
 ("Donc, on ne dort pas avant de prier. Et après, on ne discute pas sans raison sérieuse.", .9)]),

dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["aube", 1, 0, "L'aube"], ["midi", 2, 0, "Milieu du jour"], ["ombre1", 3, 0, "L'après-midi"], ["couchant", 4, 0, "Coucher du soleil"], ["nuit", 5, 0, "La nuit"]])],
 s="رِسَالَة, chapitre 8, p. 31-32. Dessins de la chaîne", d=[
 ("Cinquième partie. Reprenons la journée, du matin au soir. Répète chaque nom avec moi.", .8),
 ("C'est l'aube : الصُّبْح.", 3.0), ("C'est le milieu du jour : الظُّهْر.", 3.0), ("C'est l'après-midi : العَصْر.", 3.0),
 ("C'est le coucher du soleil : المَغْرِب.", 3.0), ("C'est la nuit : العِشَاء.", 3.0)]),
dict(p=5, h="Dans la vie de tous les jours", e=[
 dict(t="pt", q=1, x="Beaucoup de mosquées donnent un calendrier avec les heures de prière"),
 dict(t="pt", q=2, x="Les heures changent un peu chaque jour, car elles suivent le soleil")],
 s="Conseil pratique de la chaîne, qui ne vient pas du livre", d=[
 ("Dois-tu planter un bâton dans ton jardin ? Non, rassure-toi.", .5),
 ("Beaucoup de mosquées donnent un calendrier, avec les heures de prière de ta ville.", .7),
 ("Ces heures changent un peu chaque jour, car elles suivent le soleil. Maintenant, tu sais pourquoi.", .9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Combien y a-t-il de prières obligatoires par jour ?", y="Cinq"),
 dict(t="qu", q=3, r=4, x="Comment s'appelle la prière de l'aube ?", y="الصُّبْح"),
 dict(t="qu", q=5, r=6, x="Quelle prière fait-on au coucher du soleil ?", y="المَغْرِب")],
 s="Réponses : رِسَالَة, chapitre 8, p. 31, et chapitre 40, p. 120", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Combien y a-t-il de prières obligatoires par jour ?", 4.0), ("Cinq.", .8),
 ("Deuxième question. Comment s'appelle la prière de l'aube ?", 4.0), ("C'est الصُّبْح.", .8),
 ("Troisième question. Quelle prière fait-on au coucher du soleil ?", 4.0), ("C'est المَغْرِب.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Apprendre les cinq noms, dans l'ordre"),
 dict(t="pt", q=2, x="Regarder le ciel à l'aube, au milieu du jour et au coucher du soleil"),
 dict(t="suite", q=3, n="Leçon 10", x="Chapitre 9 : l'appel à la prière")],
 s="رِسَالَة, chapitres 8 et 9, p. 31-32. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Apprends les cinq noms, dans l'ordre.", .5),
 ("Et regarde le ciel à l'aube, au milieu du jour, et au coucher du soleil.", .6),
 ("Dans la leçon dix, tu apprendras l'appel à la prière.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 8**
> فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ
> إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ
> وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ
> فَوَقْتُهَا غُرُوبُ الشَّمْسِ
> غَيْبُوبَةُ الشَّفَقِ

**Risâla, chapitre 40**
> وَالصَّلَوَاتُ الخَمْسُ فَرِيضَةٌ

**Coran 4:103** (traduction Hamidullah ; récitation entière du verset)
> فَإِذَا قَضَيۡتُمُ ٱلصَّلَوٰةَ فَٱذۡكُرُواْ ٱللَّهَ قِيَٰمٗا وَقُعُودٗا وَعَلَىٰ جُنُوبِكُمۡۚ فَإِذَا ٱطۡمَأۡنَنتُمۡ فَأَقِيمُواْ ٱلصَّلَوٰةَۚ إِنَّ ٱلصَّلَوٰةَ كَانَتۡ عَلَى ٱلۡمُؤۡمِنِينَ كِتَٰبٗا مَّوۡقُوتٗا'''
RELECTEUR = '''- **À vérifier en priorité** : le début et la fin de chaque heure. La leçon donne l'heure « de choix » que décrit le chapitre ; elle ne parle pas de l'heure « de nécessité » (ضَرُورِي), qui n'est pas dans ce chapitre. Faut-il l'ajouter ?
- **Règle du propriétaire** : les mots exacts du livre d'abord, l'explication ensuite. « La prière de l'après-midi » pour العَصْر est de nous : la traduction garde le mot arabe.
- L'ombre : la leçon dit « l'ombre a grandi d'une fois, puis de deux fois, la taille du bâton, à partir de l'ombre de midi » (مِثْلَهُ, مِثْلَيْهِ بَعْدَ ظِلِّ نِصْفِ النَّهَارِ). Est-ce assez clair ?
- En été : le livre dit que l'ombre augmente « d'un quart » de chaque chose, dans le texte arabe ; la traduction dit un quart de l'ombre de midi. La leçon suit l'arabe (un quart du bâton).
- Pour العَصْر, un autre avis du livre (regarder le soleil debout, sans baisser la tête) n'est pas détaillé.
- « Prière du milieu » : le livre dit que c'est celle de l'aube pour les gens de Médine. La leçon ne le dit pas. Faut-il l'ajouter ?
- Dans les mosquées, le livre permet de retarder un peu la prière de la nuit pour attendre les gens. La leçon ne le dit pas.
- « Que Dieu les demande à chaque musulman » : le livre fixe ailleurs l'âge et les conditions. Faut-il préciser ?
- Le tableau « Dans la vie de tous les jours » est de nous, et il est signalé comme tel à l'écran.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
