# Leçon 10. Tout vient du livre, avec la page. L'appel complet : vrai muezzin, remis dans la forme exacte du livre (outils/adhan.py). Dessins : cours/dessins.js.
NUMERO, TITRE = 10, "L'appel à la prière"
PLAN = ["Rappel", "À quoi ça sert ?", "Les phrases", "Écouter l'appel", "Le second appel"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C9 = "رِسَالَة, chapitre 9, p. 32. " + B
TA, S1, S2, HS, HF, LA = "اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ", "أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ", "أَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللَّهِ", "حَيَّ عَلَى الصَّلَاةِ", "حَيَّ عَلَى الفَلَاحِ", "لَا إِلَٰهَ إِلَّا اللَّهُ"
KH, QA = "الصَّلَاةُ خَيْرٌ مِنَ النَّوْمِ", "قَدْ قَامَتِ الصَّلَاةُ"
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la dixième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue dans cette dixième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 10", x="L'appel à la prière", s="Lecture guidée de la رِسَالَة, chapitre 9")], d=[
 ("Tu as peut-être déjà entendu une belle voix s'élever d'une mosquée. C'est l'appel à la prière.", .5),
 ("Aujourd'hui, tu vas comprendre chacune de ses phrases.", .9)]),

dict(p=1, h="Rappel de la leçon 9", e=[
 dict(t="qu", q=1, r=2, x="Comment s'appelle la prière de l'aube ?", y="الصُّبْح"),
 dict(t="qu", q=3, r=4, x="Et celle du coucher du soleil ?", y="المَغْرِب")],
 s="رِسَالَة, chapitre 8, p. 31", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Comment s'appelle la prière de l'aube ?", 4.0), ("C'est الصُّبْح.", .8),
 ("Et celle du coucher du soleil ?", 4.0), ("C'est المَغْرِب.", .9)]),

dict(p=2, h="Le mot à retenir", g=[["minaret", 0]], e=[
 dict(t="mot", q=0, a="الأَذَان", f="l'appel à la prière"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 9", d=[
 ("Deuxième partie. Le mot de cette leçon est الأَذَان. C'est l'appel à la prière. Il annonce que l'heure de la prière est arrivée.", .8),
 ("Écoute, puis répète : الأَذَان.", 3.0), ("Encore une fois : الأَذَان.", 3.0)]),
dict(p=2, h="Qui le fait ?", e=[
 dict(t="cit", q=1, a="وَالأَذَانُ وَاجِبٌ فِي المَسَاجِدِ", f="Il a « un caractère obligatoire dans les mosquées et les réunions régulières et périodiques. »"),
 dict(t="pt", q=4, x="« L'homme qui prie seul et pour son compte personnel agira louablement » en le faisant")],
 s=C9, d=[
 ("Qui doit faire cet appel ? Je te lis les mots du livre, puis je te les explique.", .5),
 ("وَالأَذَانُ وَاجِبٌ فِي المَسَاجِدِ.", .8),
 ("Il a « un caractère obligatoire dans les mosquées et les réunions régulières et périodiques. »", .7),
 ("Les réunions régulières, ce sont les groupes qui se retrouvent souvent pour prier.", .7),
 ("« L'homme qui prie seul et pour son compte personnel agira louablement » en le faisant. Louablement, c'est-à-dire que c'est bien.", .7),
 ("Il y a aussi un second appel, plus court, juste avant la prière. Nous le verrons à la fin.", .9)]),
dict(p=2, h="À quel moment ?", e=[
 dict(t="cit", q=1, a="وَلَا يُؤَذَّنُ لِصَلَاةٍ قَبْلَ وَقْتِهَا إِلَّا الصُّبْحَ", f="On ne le fait pas « avant le temps de cette prière », sauf pour la prière de l'aube."),
 dict(t="cit", q=3, a="فِي السُّدُسِ الأَخِيرِ مِنَ اللَّيْلِ", f="dans le dernier sixième de la nuit")],
 s="رِسَالَة, chapitre 9, p. 32. Texte arabe : « dernier sixième ». La traduction Bercher écrit : « dernier tiers de la nuit »", d=[
 ("Peut-on appeler en avance ?", .5),
 ("وَلَا يُؤَذَّنُ لِصَلَاةٍ قَبْلَ وَقْتِهَا إِلَّا الصُّبْحَ.", .8),
 ("Non : on ne le fait pas « avant le temps de cette prière. » Il y a une seule exception : la prière de l'aube. Pour elle, le livre permet d'appeler plus tôt.", .6),
 ("فِي السُّدُسِ الأَخِيرِ مِنَ اللَّيْلِ.", .8),
 ("C'est le dernier sixième de la nuit. On coupe la nuit en six parts, et on prend la dernière, juste avant l'aube.", .9)]),

dict(p=3, h="1. Dieu est le plus grand", e=[
 dict(t="mot", q=1, a=TA, f="« Dieu est [le] plus Grand ! Dieu est [le] plus Grand ! »"), dict(t="rep", q=3)],
 s=C9, d=[
 ("Troisième partie : les phrases, une par une. La voix que tu vas entendre est celle d'un vrai muezzin. Le muezzin, c'est celui qui appelle à la prière.", .6),
 (TA + ".", .9),
 ("Cela veut dire : « Dieu est le plus Grand. » On le dit deux fois.", .7),
 ("À toi. " + TA + ".", 5.0)]),
dict(p=3, h="2. Les deux témoignages", e=[
 dict(t="cit", q=1, a=S1, f="« Je témoigne qu'il n'y a d'autre Divinité que Dieu ! »"),
 dict(t="cit", q=3, a=S2, f="« Je témoigne que Muhammad est le Messager de Dieu ! »")],
 s=C9, d=[
 ("Ensuite viennent deux phrases que tu connais déjà. C'est l'attestation de foi, de la leçon deux.", .5),
 (S1 + ".", .8), ("« Je témoigne qu'il n'y a d'autre Divinité que Dieu. »", .7),
 (S2 + ".", .8), ("« Je témoigne que مُحَمَّد est le Messager de Dieu. »", .7),
 ("On dit chaque phrase deux fois.", .9)]),
dict(p=3, h="3. À voix basse, puis à voix haute", e=[
 dict(t="cit", q=1, a="ثُمَّ تُرَجِّعُ بِأَرْفَعَ مِنْ صَوْتِكَ أَوَّلَ مَرَّةٍ", f="« Puis on répète [ce double témoignage] en haussant la voix »"),
 dict(t="pt", q=4, x="Dans l'appel, on entend donc chaque témoignage deux fois")],
 s=C9, d=[
 ("Ici, le livre ajoute une chose.", .5),
 ("ثُمَّ تُرَجِّعُ بِأَرْفَعَ مِنْ صَوْتِكَ أَوَّلَ مَرَّةٍ.", .8),
 ("« Puis on répète ce double témoignage en haussant la voix. » C'est-à-dire qu'on reprend les deux témoignages, plus fort que la première fois.", .7),
 ("La première fois, le muezzin dit ces deux témoignages à voix basse. Puis il les reprend à voix haute.", .7),
 ("C'est pourquoi, dans l'appel, tu entends chaque témoignage deux fois.", .9)]),
dict(p=3, h="4. L'invitation", e=[
 dict(t="cit", q=1, a=HS, f="« Venez à la prière ! »"),
 dict(t="cit", q=3, a=HF, f="« Venez au succès ! »")],
 s=C9, d=[
 ("Maintenant, on invite les gens.", .5),
 (HS + ".", .8), ("« Venez à la prière ! » On le dit deux fois.", .7),
 (HF + ".", .8), ("« Venez au succès ! » On le dit aussi deux fois.", .9)]),
dict(p=3, h="Seulement pour la prière de l'aube", e=[
 dict(t="mot", q=1, a=KH, f="« La prière vaut mieux que le sommeil. »")],
 s=C9, d=[
 ("Pour la prière de l'aube, on ajoute ici ces mots, deux fois.", .5),
 (KH + ".", .8), ("« La prière vaut mieux que le sommeil. »", .7),
 ("Le livre précise : « il ne faut pas le dire pour une autre prière. »", .7),
 ("Notre muezzin ne dit donc pas cette phrase dans son appel.", .9)]),
dict(p=3, h="5. La fin", e=[
 dict(t="cit", q=1, a=TA, f="« Dieu est [le] plus Grand ! Dieu est [le] plus Grand ! »"),
 dict(t="cit", q=3, a=LA, f="« Il n'y a d'autre divinité que Dieu. »")],
 s=C9, d=[
 ("L'appel se termine comme il a commencé.", .5),
 (TA + ".", .8), ("Puis vient la dernière phrase.", .5),
 (LA + ".", .8), ("« Il n'y a d'autre divinité que Dieu. »", .7), ("Le livre ajoute : « Cette dernière proposition n'est dite qu'une fois seulement. » Une proposition, ici, c'est une phrase.", .9)]),

dict(p=4, h="L'appel en entier", e=[
 dict(t="appel", q=0, m=[[TA, 0, ""], [S1, 1, "2 fois"], [S2, 2, "2 fois"], [HS, 3, "2 fois"], [HF, 4, "2 fois"], [TA + " " + LA, 5, ""]])],
 s="رِسَالَة, chapitre 9, p. 32. Voix d'un muezzin de Casablanca. Ce que l'on entend à voix haute", d=[
 ("Quatrième partie. Voici maintenant l'appel complet, avec la voix de notre muezzin. Installe-toi bien, et suis les phrases à l'écran.", .8),
 ("@adhan", 1.2)]),

dict(p=5, h="Juste avant de prier", e=[
 dict(t="mot", q=0, a="الإِقَامَة", f="le second appel, juste avant la prière"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 9", d=[
 ("Cinquième partie. Quand on est prêt à prier, on fait le second appel. Il s'appelle الإِقَامَة.", .8),
 ("Écoute, puis répète : الإِقَامَة.", 3.0)]),
dict(p=5, h="Pour qui ?", e=[
 dict(t="pt", q=0, x="L'homme, même seul : « c'est pour lui une obligation »"),
 dict(t="pt", q=1, x="La femme : si elle le fait, « cela est louable »"),
 dict(t="pt", q=2, x="« sinon, elle n'encourt aucune responsabilité »")],
 s=C9, d=[
 ("L'homme doit le faire, même quand il prie seul. « C'est pour lui une obligation. »", .7),
 ("Pour la femme, si elle le fait, « cela est louable. » C'est-à-dire que c'est bien.", .7),
 ("« Sinon, elle n'encourt aucune responsabilité. » C'est-à-dire qu'on ne lui reproche rien.", .9)]),
dict(p=5, h="Chaque phrase une seule fois", e=[
 dict(t="appel", q=0, m=[[TA, "i", ""], [S1, "i", "1 fois"], [S2, "i", "1 fois"], [HS, "i", "1 fois"], [HF, "i", "1 fois"], [QA, "i", "1 fois : la phrase nouvelle"], [TA, "i", ""], [LA, "i", "1 fois"]])],
 s="رِسَالَة, chapitre 9, p. 32. Lecteur : Baihaqie Al-Arief, dans la forme du livre", d=[
 ("Dans ce second appel, « il n'y a pas redoublement des formules. » C'est-à-dire que l'on dit chaque phrase une seule fois. Il n'y a que « Dieu est le plus Grand » que l'on dit deux fois, au début et à la fin. Écoute.", .7),
 ("@iqama", 1.0)]),
dict(p=5, h="La phrase nouvelle", e=[
 dict(t="mot", q=1, a=QA, f="« Le temps de la prière est venu. »"), dict(t="rep", q=3)],
 s=C9, d=[
 ("As-tu remarqué la phrase nouvelle ?", .5),
 (QA + ".", .8), ("« Le temps de la prière est venu. » C'est le signal : la prière va commencer.", .7),
 ("À toi. " + QA + ".", 4.0)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الأَذَان ?", y="L'appel à la prière"),
 dict(t="qu", q=3, r=4, x="Combien de fois prononce-t-on la toute dernière phrase ?", y="Une seule fois"),
 dict(t="qu", q=5, r=6, x="Quelle prière a une phrase en plus dans son appel ?", y="Celle de l'aube")],
 s="Réponses : رِسَالَة, chapitre 9, p. 32", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Que veut dire le mot الأَذَان ?", 4.0), ("L'appel à la prière.", .8),
 ("Deuxième question. Combien de fois prononce-t-on la toute dernière phrase ?", 4.0), ("Une seule fois.", .8),
 ("Troisième question. Quelle prière a une phrase en plus dans son appel ?", 4.0), ("Celle de l'aube.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Réécouter l'appel en entier, en suivant les phrases"),
 dict(t="pt", q=2, x="Apprendre par cœur le second appel"),
 dict(t="suite", q=3, n="Leçon 11", x="Chapitre 10 : comment prier")],
 s="رِسَالَة, chapitres 9 et 10, p. 32-33. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Réécoute l'appel en entier, en suivant les phrases.", .5),
 ("Et apprends par cœur le second appel, petit à petit.", .6),
 ("Dans la leçon onze, nous commencerons enfin la prière elle-même.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = f'''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 9**
> وَالأَذَانُ وَاجِبٌ فِي المَسَاجِدِ
> وَلَا يُؤَذَّنُ لِصَلَاةٍ قَبْلَ وَقْتِهَا إِلَّا الصُّبْحَ
> فِي السُّدُسِ الأَخِيرِ مِنَ اللَّيْلِ
> ثُمَّ تُرَجِّعُ بِأَرْفَعَ مِنْ صَوْتِكَ أَوَّلَ مَرَّةٍ
> {TA} {S1} {S1} {S2} {S2}
> {S1} {S1} {S2} {S2} {HS} {HS} {HF} {HF}
> {KH} {KH}
> {TA} {LA} مَرَّةً وَاحِدَةً
> {TA} {S1} {S2} {HS} {HF} {QA} {TA} {LA}'''
RELECTEUR = '''- **À vérifier en priorité** : la forme de l'appel. Le livre donne chaque témoignage deux fois, puis une reprise plus forte (تَرْجِيع). La leçon explique que la première fois se dit à voix basse et la reprise à voix haute, donc qu'on entend chaque témoignage deux fois. Le livre dit seulement « plus fort que la première fois » : les mots « à voix basse » ne viennent pas de lui, mais de résumés trouvés en ligne. Est-ce juste ?
- Le début suit le livre : deux « اللَّهُ أَكْبَرُ ». Le muezzin en dit quatre dans son enregistrement ; deux sont retirés. Faut-il prévenir l'élève ?
- Les droits de l'enregistrement du muezzin ne sont pas connus (archive.org, sans licence) : à régler avant publication.
- L'explication de l'appel est faite avec le même muezzin (demande du propriétaire). Seule la phrase de l'aube, absente de son appel, reste dite par la voix arabe de synthèse.
- Le second appel vient d'un seul lecteur (Baihaqie Al-Arief, archive.org, sans licence connue : droits à régler). Il dit « قد قامت الصلاة » deux fois ; une des deux est retirée, comme dans le livre. Est-ce acceptable ?
- L'appel de l'aube avant l'heure : le texte arabe dit « le dernier sixième de la nuit » (السُّدُسِ الأَخِيرِ), la traduction écrit « le dernier tiers ». La leçon suit l'arabe, et l'écran signale la différence.
- **Règle du propriétaire** : les mots exacts du livre d'abord, l'explication simple ensuite.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
