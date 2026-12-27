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
 dict(t="lig", q=1, a="الصُّبْح", f="À l'aube"), dict(t="lig", q=2, a="الظُّهْر", f="Au début de l'après-midi"),
 dict(t="lig", q=3, a="العَصْر", f="Au milieu de l'après-midi"), dict(t="lig", q=4, a="المَغْرِب", f="Au coucher du soleil"), dict(t="lig", q=5, a="العِشَاء", f="La nuit")],
 s=C8, d=[
 ("Voici leurs noms, dans l'ordre de la journée. Écoute, puis répète après moi.", .6),
 ("À l'aube, c'est الصُّبْح.", 3.0), ("Au début de l'après-midi, c'est الظُّهْر.", 3.0), ("Au milieu de l'après-midi, c'est العَصْر.", 3.0),
 ("Au coucher du soleil, c'est المَغْرِب.", 3.0), ("Et la nuit, c'est العِشَاء.", 3.0)]),

dict(p=3, h="1. La prière de l'aube", g=[["aube", 1], ["aubeFin", 3]], e=[
 dict(t="geste", q=1, a="فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ", f="Elle commence quand la lumière de l'aube apparaît."),
 dict(t="pt", q=3, x="Elle finit quand il fait bien clair, juste avant le soleil")],
 s=C8, d=[
 ("Troisième partie : les prières du jour. On commence par الصُّبْح.", .5),
 ("فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ.", .8),
 ("Son heure commence quand une lumière apparaît à l'est. Elle s'étale sur l'horizon, c'est-à-dire là où le ciel touche la terre.", 1.2),
 ("Elle finit quand il fait bien clair, juste avant que le soleil se montre.", 1.2),
 ("Entre les deux, tu as du temps. Mais « il est plus méritoire de choisir le début pour prier. » C'est-à-dire que c'est mieux.", .9)]),
dict(p=3, h="Une astuce : regarder l'ombre", g=[["midi", 1], ["ombre1", 3]], e=[
 dict(t="pt", q=1, x="Plante un bâton dans le sol : il fait une ombre"),
 dict(t="pt", q=2, x="À midi, quand le soleil est tout en haut, l'ombre est très courte"),
 dict(t="pt", q=3, x="Puis le soleil descend, et l'ombre grandit")],
 s="L'ombre sert de repère dans la رِسَالَة, chapitre 8, p. 31", d=[
 ("Pour les deux prières suivantes, le livre regarde l'ombre. C'est très simple.", .5),
 ("Imagine un bâton planté dans le sol. Avec le soleil, il fait une ombre.", .7),
 ("Au milieu de la journée, le soleil est tout en haut. L'ombre est alors très courte.", .7),
 ("Ensuite, le soleil descend, et l'ombre grandit.", 2.4)]),
dict(p=3, h="2. Le début de l'après-midi", g=[["midi", 0], ["ombre1", 3]], e=[
 dict(t="geste", q=1, a="إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ", f="Elle commence quand le soleil quitte le milieu du ciel."),
 dict(t="pt", q=3, x="Elle finit quand l'ombre a grandi d'une fois la taille du bâton")],
 s=C8, d=[
 ("La deuxième prière est الظُّهْر.", .5),
 ("إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ.", .8),
 ("Son heure commence quand le soleil quitte le milieu du ciel, et que l'ombre commence à grandir.", 1.0),
 ("Elle finit quand l'ombre a grandi d'une fois la taille du bâton. On compte à partir de l'ombre de midi.", 2.0)]),
dict(p=3, h="Et en été ?", g=[["midi", 0]], e=[
 dict(t="pt", q=1, x="Il est recommandé de la retarder un peu, jusqu'à ce que l'ombre grandisse d'un quart"),
 dict(t="pt", q=3, x="Le livre cite aussi d'autres avis")],
 s=C8, d=[
 ("En été, il fait très chaud à cette heure.", .5),
 ("Le livre recommande donc d'attendre un peu, jusqu'à ce que l'ombre grandisse d'un quart.", .7),
 ("Un quart, c'est un petit morceau : quatre quarts font un bâton entier.", .7),
 ("Le livre cite aussi d'autres avis sur ce point.", .9)]),
dict(p=3, h="3. Le milieu de l'après-midi", g=[["ombre1", 0], ["ombre2", 3]], e=[
 dict(t="geste", q=1, a="وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ", f="Elle commence quand l'heure de la prière précédente finit."),
 dict(t="pt", q=3, x="Elle finit quand l'ombre a grandi de deux fois la taille du bâton"),
 dict(t="pt", q=4, x="Un autre avis : tant que le soleil n'est pas devenu pâle")],
 s=C8, d=[
 ("La troisième prière est العَصْر.", .5),
 ("وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ.", .8),
 ("Son heure commence juste quand l'heure de la prière précédente finit. Il n'y a pas de trou entre les deux.", .8),
 ("Elle finit quand l'ombre a grandi de deux fois la taille du bâton.", 2.2),
 ("Le livre cite aussi d'autres avis. Selon l'imam Malik, son heure dure tant que le soleil n'est pas devenu pâle.", .9)]),

dict(p=4, h="4. Le coucher du soleil", g=[["couchant", 2]], e=[
 dict(t="geste", q=1, a="فَوَقْتُهَا غُرُوبُ الشَّمْسِ", f="Son heure, « c'est le coucher du soleil »."),
 dict(t="pt", q=3, x="On ne la retarde pas : elle n'a qu'un seul moment")],
 s=C8, d=[
 ("Quatrième partie : les prières du soir. La quatrième prière est المَغْرِب.", .5),
 ("فَوَقْتُهَا غُرُوبُ الشَّمْسِ.", .8),
 ("Son heure, « c'est le coucher du soleil. » Dès que le soleil a disparu, on prie.", 1.4),
 ("Attention : celle-ci, on ne la retarde pas. Le livre dit qu'elle n'a qu'un seul moment.", .9)]),
dict(p=4, h="5. La nuit", g=[["rouge", 0], ["nuit", 3]], e=[
 dict(t="geste", q=1, a="غَيْبُوبَةُ الشَّفَقِ", f="Elle commence quand la lueur rouge a disparu."),
 dict(t="pt", q=4, x="Avec une occupation ou une excuse, on peut attendre jusqu'à la fin du premier tiers de la nuit"),
 dict(t="pt", q=5, x="Mais il vaut mieux la faire au début")],
 s=C82, d=[
 ("La cinquième prière est العِشَاء.", .5),
 ("غَيْبُوبَةُ الشَّفَقِ.", .8),
 ("Après le coucher du soleil, il reste une lueur rouge dans le ciel.", .8),
 ("Quand cette lueur a disparu, l'heure de la prière commence.", 1.6),
 ("Si l'on a une occupation, ou une excuse, on peut attendre jusqu'à la fin du premier tiers de la nuit. C'est la nuit coupée en trois parts : on prend la première.", .7),
 ("Mais il vaut mieux prier dès le début.", .9)]),
dict(p=4, h="Deux conseils pour le soir", e=[
 dict(t="pt", q=1, x="Avant la prière de la nuit : éviter de dormir"),
 dict(t="pt", q=2, x="Après : éviter de discuter sans raison sérieuse")],
 s="رِسَالَة, chapitre 8, p. 32. " + B, d=[
 ("Le livre ajoute deux conseils pour la prière de la nuit.", .5),
 ("Avant de la faire, on évite de dormir.", .7),
 ("Et après l'avoir faite, on évite de discuter longtemps, sans raison sérieuse.", .9)]),

dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["aube", 1, 0, "L'aube"], ["midi", 2, 0, "Après midi"], ["ombre1", 3, 0, "L'ombre grandit"], ["couchant", 4, 0, "Soleil couché"], ["nuit", 5, 0, "La nuit"]])],
 s="رِسَالَة, chapitre 8, p. 31-32. Dessins de la chaîne", d=[
 ("Cinquième partie. Reprenons la journée, du matin au soir. Répète chaque nom avec moi.", .8),
 ("La lumière de l'aube apparaît : الصُّبْح.", 3.0), ("Le soleil commence à descendre : الظُّهْر.", 3.0), ("L'ombre a grandi : العَصْر.", 3.0),
 ("Le soleil est couché : المَغْرِب.", 3.0), ("La lueur rouge a disparu : العِشَاء.", 3.0)]),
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
 dict(t="qu", q=5, r=6, x="Quelle prière fait-on dès que le soleil est couché ?", y="المَغْرِب")],
 s="Réponses : رِسَالَة, chapitre 8, p. 31, et chapitre 40, p. 120", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Combien y a-t-il de prières obligatoires par jour ?", 4.0), ("Cinq.", .8),
 ("Deuxième question. Comment s'appelle la prière de l'aube ?", 4.0), ("C'est الصُّبْح.", .8),
 ("Troisième question. Quelle prière fait-on dès que le soleil est couché ?", 4.0), ("C'est المَغْرِب.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Apprendre les cinq noms, dans l'ordre"),
 dict(t="pt", q=2, x="Regarder le ciel à l'aube, à midi et au coucher du soleil"),
 dict(t="suite", q=3, n="Leçon 10", x="Chapitre 9 : l'appel à la prière")],
 s="رِسَالَة, chapitres 8 et 9, p. 31-32. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Apprends les cinq noms, dans l'ordre.", .5),
 ("Et regarde le ciel à l'aube, à midi, et au coucher du soleil.", .6),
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
- L'ombre : la leçon dit « l'ombre a grandi d'une fois, puis de deux fois, la taille du bâton, à partir de l'ombre de midi » (مِثْلَهُ, مِثْلَيْهِ بَعْدَ ظِلِّ نِصْفِ النَّهَارِ). Est-ce assez clair ?
- En été : le livre dit que l'ombre augmente « d'un quart » de chaque chose, dans le texte arabe ; la traduction dit un quart de l'ombre de midi. La leçon suit l'arabe (un quart du bâton).
- Pour العَصْر, un autre avis du livre (regarder le soleil debout, sans baisser la tête) n'est pas détaillé.
- « Prière du milieu » : le livre dit que c'est celle de l'aube pour les gens de Médine. La leçon ne le dit pas. Faut-il l'ajouter ?
- Dans les mosquées, le livre permet de retarder un peu la prière de la nuit pour attendre les gens. La leçon ne le dit pas.
- « Que Dieu les demande à chaque musulman » : le livre fixe ailleurs l'âge et les conditions. Faut-il préciser ?
- Le tableau « Dans la vie de tous les jours » est de nous, et il est signalé comme tel à l'écran.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
