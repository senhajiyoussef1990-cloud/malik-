# Leçon 5. Mêmes règles : tout vient du livre, avec la page. Verset : Saad Al-Ghamidi. Formules : lecteurs humains (outils/formules.py).
NUMERO, TITRE = 5, "La foi, en paroles et en actes"
PLAN = ["Rappel", "Qu'est-ce que la foi ?", "L'intention", "Ce que croit le musulman", "Pratique : chaque jour"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C1 = "رِسَالَة, chapitre 1, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la cinquième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("Nous voici à la cinquième leçon. Chaque petit pas compte, et tu en as déjà fait beaucoup.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 5", x="La foi,<br>en paroles et en actes", s="Lecture guidée de la رِسَالَة, fin du chapitre 1")], d=[
 ("Avec cette leçon, nous terminons le premier chapitre de notre livre.", .5),
 ("À la fin, tu sauras ce qu'est la foi, et tu connaîtras trois formules à dire chaque jour.", .9)]),

dict(p=1, h="Rappel de la leçon 4", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot التَّوْبَة ?", y="Le repentir"),
 dict(t="qu", q=3, r=4, x="Que pèseront les balances, au Jour Dernier ?", y="Les actions des hommes")],
 s="رِسَالَة, chapitre 41, p. 126, et chapitre 1, p. 19", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot التَّوْبَة ?", 4.0), ("Le repentir.", .8),
 ("Et que pèseront les balances, au Jour Dernier ?", 4.0), ("Les actions des hommes.", .9)]),

dict(p=2, h="Trois parties", e=[
 dict(t="tri", q=1, m=[("قَوْلٌ بِاللِّسَانِ", "« en paroles »", 3), ("إِخْلَاصٌ بِالقَلْبِ", "« en dévotion<br>du cœur »", 4), ("عَمَلٌ بِالجَوَارِحِ", "« en actes<br>des membres »", 5)])],
 s=C1 % 20, d=[
 ("Deuxième partie : qu'est-ce que la foi ? La réponse du livre tient en une ligne.", .5),
 ("وَأَنَّ الإِيمَانَ قَوْلٌ بِاللِّسَانِ وَإِخْلَاصٌ بِالقَلْبِ وَعَمَلٌ بِالجَوَارِحِ.", .8),
 ("La foi consiste, dit le livre, en trois choses.", .5),
 ("« En paroles. » C'est ce que dit la langue.", .5),
 ("« En dévotion du cœur. » C'est la sincérité : on croit pour de vrai.", .5),
 ("« En actes des membres. » C'est ce que fait le corps.", .7),
 ("Tu reconnais ces trois mots : la langue, le cœur, les membres. C'était déjà le plan de la leçon un.", .9)]),
dict(p=2, h="Elle augmente, elle diminue", e=[
 dict(t="cit", q=1, a="يَزِيدُ بِزِيَادَةِ الأَعْمَالِ<br>وَيَنْقُصُ بِنَقْصِهَا", f="« elle augmente ou diminue en proportion des œuvres »")],
 s=C1 % 20, d=[
 ("La foi reste-t-elle toujours la même ? Non.", .4),
 ("يَزِيدُ بِزِيَادَةِ الأَعْمَالِ وَيَنْقُصُ بِنَقْصِهَا.", .8),
 ("« Elle augmente ou diminue en proportion des œuvres. »", .7),
 ("Quand on fait le bien, la foi grandit. Quand on le fait moins, elle baisse. Ne t'étonne donc pas de la sentir changer.", .9)]),

dict(p=3, h="Pas d'acte sans intention", e=[
 dict(t="cit", q=1, a="وَلَا قَوْلٌ وَعَمَلٌ إِلَّا بِنِيَّةٍ", f="« aucune parole et aucun acte ne valent que par l'intention »")],
 s=C1 % 20, d=[
 ("Troisième partie : l'intention. Voici une règle que nous retrouverons partout.", .5),
 ("وَلَا قَوْلٌ وَعَمَلٌ إِلَّا بِنِيَّةٍ.", .8),
 ("« Aucune parole et aucun acte ne valent que par l'intention. »", .7),
 ("L'intention, c'est ce que l'on veut vraiment, au fond de soi.", .9)]),
dict(p=3, h="Une parole du Prophète", e=[
 dict(t="cit", q=1, a="", f="« Les actions ne valent que par les intentions qui les motivent. Chacun ne sera rétribué que selon son intention. »")],
 s="Hadith rapporté par al-Boukhari et Mouslim, cité en note, رِسَالَة, p. 20", d=[
 ("La note du livre rappelle ici une parole célèbre du Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ.", .5),
 ("« Les actions ne valent que par les intentions qui les motivent. Chacun ne sera rétribué que selon son intention. »", .8),
 ("Être rétribué, c'est recevoir ce que l'on mérite. Deux personnes font le même geste. L'une le fait pour Dieu, l'autre pour être vue. Leur acte n'a pas la même valeur.", .9)]),
dict(p=3, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="نِيَّة", f="l'intention"), dict(t="rep", q=1)],
 s="Mot tiré du passage lu, رِسَالَة, chapitre 1", d=[
 ("Le mot de cette leçon est نِيَّة. C'est l'intention.", .8),
 ("Écoute, puis répète : نِيَّة.", 3.0), ("Encore une fois : نِيَّة.", 3.0)]),

dict(p=4, h="La faute n'efface pas la foi", e=[
 dict(t="cit", q=1, a="وَأَنَّهُ لَا يَكْفُرُ أَحَدٌ بِذَنْبٍ<br>مِنْ أَهْلِ القِبْلَةِ", f="« le péché ne suffit point à rendre les Musulmans infidèles »")],
 s=C1 % 20, d=[
 ("Quatrième partie : quelques points auxquels croit le musulman. Commençons par celui qui rassure beaucoup de monde.", .5),
 ("وَأَنَّهُ لَا يَكْفُرُ أَحَدٌ بِذَنْبٍ مِنْ أَهْلِ القِبْلَةِ.", .8),
 ("« Le péché ne suffit point à rendre les Musulmans infidèles. »", .7),
 ("Un péché, c'est une faute. Le musulman qui en commet une reste donc musulman. Il lui reste à se repentir, comme nous l'avons vu dans la leçon quatre.", .9)]),
dict(p=4, h="La parole ferme", e=[
 dict(t="cit", q=0, a="يُثَبِّتُ ٱللَّهُ ٱلَّذِينَ ءَامَنُواْ بِٱلۡقَوۡلِ ٱلثَّابِتِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا وَفِي ٱلۡأٓخِرَةِۖ وَيُضِلُّ ٱللَّهُ ٱلظَّـٰلِمِينَۚ وَيَفۡعَلُ ٱللَّهُ مَا يَشَآءُ ۝٢٧", f="« Allah affermit les croyants par une parole ferme, dans la vie présente et dans l'au-delà. Tandis qu'Il égare les injustes. Et Allah fait ce qu'Il veut. »", qf=1)],
 s="Coran, sourate 14, verset 27. Trad. M. Hamidullah. Cité dans la رِسَالَة, p. 20-21", d=[
 ("Le livre cite ensuite un verset de la sourate quatorze. Écoute.", .9),
 ("@014027", 1.2),
 ("En voici le sens : « اللَّه affermit les croyants par une parole ferme, dans la vie présente et dans l'au-delà. »", .6),
 ("Affermir, c'est rendre solide. Et quelle est cette parole ferme ? La note du livre répond : لَا إِلَٰهَ إِلَّا اللَّهُ. Tu la connais déjà.", .9)]),
dict(p=4, h="Les anges qui écrivent", e=[
 dict(t="cit", q=1, a="وَأَنَّ عَلَى العِبَادِ حَفَظَةً<br>يَكْتُبُونَ أَعْمَالَهُمْ", f="« toutes créatures ont des gardiens qui enregistrent leurs actions »")],
 s=C1 % 21, d=[
 ("Le croyant sait aussi qu'il n'est jamais seul.", .4),
 ("وَأَنَّ عَلَى العِبَادِ حَفَظَةً يَكْتُبُونَ أَعْمَالَهُمْ.", .8),
 ("« Toutes créatures ont des gardiens qui enregistrent leurs actions. »", .7),
 ("Ces gardiens sont des anges. Ce qu'ils écrivent, c'est le livre que chacun recevra au Jour Dernier.", .9)]),
dict(p=4, h="Les compagnons du Prophète", e=[
 dict(t="lig", q=1, a="أَبُو بَكْرٍ", f="Le premier calife", s=""),
 dict(t="lig", q=2, a="عُمَرُ", f="Le deuxième calife", s=""),
 dict(t="lig", q=3, a="عُثْمَانُ", f="Le troisième calife", s=""),
 dict(t="lig", q=4, a="عَلِيٌّ", f="Le quatrième calife", s="")],
 s=C1 % 21, d=[
 ("Enfin, le livre parle des compagnons : ceux qui ont vu le Prophète et ont cru en lui. Il cite les quatre meilleurs, dans cet ordre.", .5),
 ("أَبُو بَكْرٍ.", .5), ("ثُمَّ عُمَرُ.", .5), ("ثُمَّ عُثْمَانُ.", .5), ("ثُمَّ عَلِيٌّ.", .7),
 ("Ce sont les quatre premiers califes : ceux qui ont dirigé les musulmans après le Prophète. Le livre ajoute pour eux cette prière : « que Dieu les garde tous. »", .5),
 ("Des compagnons, dit le livre, on ne parle que « très élogieusement » : en bien, et avec respect.", .7),
 ("Le premier chapitre est terminé. Tu as maintenant les bases de la foi.", .9)]),

dict(p=5, h="Avant de manger ou de boire", e=[
 dict(t="mot", q=1, a="بِسْمِ اللَّهِ", f="« au nom de Dieu »"), dict(t="rep", q=2)],
 s="رِسَالَة, chapitre 42, p. 129. " + B + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Cinquième partie : la pratique. La foi se dit avec la langue. Voici donc trois formules de tous les jours.", .5),
 ("Avant de manger ou de boire, dit le livre, tu dois prononcer ces mots : بِسْمِ اللَّهِ. « Au nom de Dieu. »", .8),
 ("À toi. Répète : بِسْمِ اللَّهِ.", 3.5), ("Encore une fois : بِسْمِ اللَّهِ.", 3.5),
 ("Et l'on prend la nourriture « avec la main droite. »", .9)]),
dict(p=5, h="Après avoir mangé", e=[
 dict(t="mot", q=1, a="الحَمْدُ لِلَّهِ", f="« Louange à Dieu »"), dict(t="rep", q=2)],
 s="رِسَالَة, chapitre 42, p. 129. " + B, d=[
 ("Quand tu as fini, tu remercies Dieu.", .4),
 ("Tu dis : الحَمْدُ لِلَّهِ. « Louange à Dieu. »", .8),
 ("À toi. Répète : الحَمْدُ لِلَّهِ.", 3.5), ("Encore une fois : الحَمْدُ لِلَّهِ.", 3.5)]),
dict(p=5, h="Quand quelqu'un éternue", e=[
 dict(t="lig", q=0, a="الحَمْدُ لِلَّهِ", f="« Louange à Dieu »", s="Dit par celui qui éternue"),
 dict(t="lig", q=1, a="يَرْحَمُكَ اللَّهُ", f="« Dieu te fasse miséricorde ! »", s="Répondu par celui qui l'entend"),
 dict(t="rep", q=2)],
 s="رِسَالَة, chapitre 45, p. 135. " + B + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Ces mots servent aussi après un éternuement. Celui qui éternue dit : الحَمْدُ لِلَّهِ.", .8),
 ("Et celui qui l'entend lui répond : يَرْحَمُكَ اللَّهُ. « Dieu te fasse miséricorde ! » C'est-à-dire : que Dieu soit bon avec toi.", .8),
 ("À toi. Répète la réponse : يَرْحَمُكَ اللَّهُ.", 3.5), ("Encore une fois : يَرْحَمُكَ اللَّهُ.", 3.5)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Quelles sont les trois parties de la foi ?", y="La parole, le cœur, les actes"),
 dict(t="qu", q=3, r=4, x="Que veut dire le mot نِيَّة ?", y="L'intention"),
 dict(t="qu", q=5, r=6, x="Que dit-on avant de manger ?", y="بِسْمِ اللَّهِ")],
 s="Réponses : رِسَالَة, chapitre 1, p. 20, et chapitre 42, p. 129", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Quelles sont les trois parties de la foi ?", 5.0), ("La parole, le cœur et les actes.", .8),
 ("Deuxième question. Que veut dire le mot نِيَّة ?", 4.0), ("L'intention.", .8),
 ("Troisième question. Que dit-on avant de manger ?", 4.0), ("بِسْمِ اللَّهِ.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Dire بِسْمِ اللَّهِ avant chaque repas, et الحَمْدُ لِلَّهِ après"),
 dict(t="pt", q=2, x="Retenir le mot نِيَّة"),
 dict(t="suite", q=3, n="Leçon 6", x="Chapitres 2 à 4 : les ablutions")],
 s="رِسَالَة, chapitres 2 à 4, p. 22-28. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("À chaque repas, utilise les deux formules : une avant, une après.", .5),
 ("Et retiens le mot نِيَّة.", .6),
 ("Dans la leçon six, nous passons à la pratique : les ablutions, geste par geste.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Coran 14:27**
> يُثَبِّتُ ٱللَّهُ ٱلَّذِينَ ءَامَنُواْ بِٱلۡقَوۡلِ ٱلثَّابِتِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا وَفِي ٱلۡأٓخِرَةِۖ وَيُضِلُّ ٱللَّهُ ٱلظَّـٰلِمِينَۚ وَيَفۡعَلُ ٱللَّهُ مَا يَشَآءُ

**Risâla, chapitre 1**
> وَأَنَّ الإِيمَانَ قَوْلٌ بِاللِّسَانِ وَإِخْلَاصٌ بِالقَلْبِ وَعَمَلٌ بِالجَوَارِحِ
> يَزِيدُ بِزِيَادَةِ الأَعْمَالِ وَيَنْقُصُ بِنَقْصِهَا
> وَلَا قَوْلٌ وَعَمَلٌ إِلَّا بِنِيَّةٍ
> وَأَنَّهُ لَا يَكْفُرُ أَحَدٌ بِذَنْبٍ مِنْ أَهْلِ القِبْلَةِ
> وَأَنَّ عَلَى العِبَادِ حَفَظَةً يَكْتُبُونَ أَعْمَالَهُمْ
> أَبُو بَكْرٍ ثُمَّ عُمَرُ ثُمَّ عُثْمَانُ ثُمَّ عَلِيٌّ

**Risâla, chapitres 42 et 45**
> بِسْمِ اللَّهِ
> الحَمْدُ لِلَّهِ
> يَرْحَمُكَ اللَّهُ'''
RELECTEUR = '''- وَلَا قَوْلٌ وَعَمَلٌ إِلَّا بِنِيَّةٍ : nous avons mis les voyelles en pensant au verbe sous-entendu (« ne sont complets »). Est-ce la bonne lecture ?
- « La faute n'efface pas la foi » : la leçon ne parle pas du péché que l'on tient pour permis, ni de l'association (chirk). Faut-il le préciser ?
- Points du livre laissés de côté : le bassin, les martyrs, l'épreuve de la tombe, l'ange de la mort, l'obéissance aux chefs, les innovations. Convient-il d'en parler plus tard ?
- « La parole ferme » expliquée par لَا إِلَٰهَ إِلَّا اللَّهُ vient de la note 2 de la page 21. « Ce qu'ils écrivent, c'est le livre que chacun recevra » vient de la note 2 de la page 19.
- Le livre dit que بِسْمِ اللَّهِ avant de manger est une obligation (فَوَاجِبٌ عَلَيْكَ). Beaucoup de malikites la disent recommandée. Faut-il nuancer ?
- La réponse de celui qui a éternué (« Dieu vous dirige dans la voie droite… ») n'est pas donnée. Faut-il l'ajouter ?
- لَا يَكْفُرُ : nous avons suivi la traduction (« rendre infidèles »). Faut-il lire لَا يُكَفَّرُ (« n'est déclaré mécréant ») ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
