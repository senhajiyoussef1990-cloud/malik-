# Leçon 6. Mêmes règles : tout vient du livre, avec la page. Formules : lecteurs humains (outils/formules.py). Gestes montrés par des dessins sans visage (cours/dessins.js).
NUMERO, TITRE = 6, "Les ablutions, geste par geste"
PLAN = ["Rappel", "Quand et pourquoi ?", "L'eau", "Les gestes", "Après les ablutions"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C4 = "رِسَالَة, chapitre 4, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la sixième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("Bienvenue dans cette sixième leçon. Elle est très pratique, et nous irons doucement.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 6", x="Les ablutions,<br>geste par geste", s="Lecture guidée de la رِسَالَة, chapitres 2 à 4")], d=[
 ("Aujourd'hui, tu vas apprendre à te laver avant la prière.", .5),
 ("Il y a sept gestes. Pour chaque geste, je te lis les mots du livre, je te les explique, et je te montre un dessin.", .9)]),

dict(p=1, h="Rappel de la leçon 5", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot نِيَّة ?", y="L'intention"),
 dict(t="qu", q=3, r=4, x="Que dit-on avant de manger ?", y="بِسْمِ اللَّهِ")],
 s="رِسَالَة, chapitre 1, p. 20, et chapitre 42, p. 129", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot نِيَّة ?", 4.0), ("L'intention.", .8),
 ("Et que dit-on avant de manger ?", 4.0), ("بِسْمِ اللَّهِ.", .9)]),

dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="الوُضُوء", f="l'ablution"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, chapitres 2 et 4", d=[
 ("Le mot de cette leçon est الوُضُوء. C'est l'ablution. Cela veut dire : se laver avec de l'eau, dans un ordre précis, avant de prier.", .8),
 ("Écoute, puis répète : الوُضُوء.", 3.0), ("Encore une fois : الوُضُوء.", 3.0)]),
dict(p=2, h="Pourquoi ?", e=[
 dict(t="cit", q=1, a="وَالمُصَلِّي يُنَاجِي رَبَّهُ", f="« Celui qui prie confie les secrets de son cœur à son Seigneur. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Pourquoi se laver avant de prier ? Écoute la réponse du livre.", .5),
 ("وَالمُصَلِّي يُنَاجِي رَبَّهُ.", .8),
 ("« Celui qui prie confie les secrets de son cœur à son Seigneur. »", .7),
 ("En mots simples : quand on prie, on parle à Dieu. Alors, avant, on se prépare.", .9)]),
dict(p=2, h="Quand faut-il les refaire ?", e=[
 dict(t="cit", q=2, a="الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ<br>مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ", f="On refait l'ablution après l'urine, après les selles, ou après un gaz.")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Quand faut-il refaire ses ablutions ? Nous allons voir trois groupes de causes.", .5),
 ("Premier groupe : ce qui sort du corps.", .5),
 ("الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ.", .8),
 ("En mots simples : après l'urine, après les selles, ou après un gaz, on refait l'ablution.", .9)]),
dict(p=2, h="D'autres choses qui sortent du corps", e=[
 dict(t="pt", q=0, x="Un liquide clair, à cause du désir : laver, puis refaire l'ablution"),
 dict(t="pt", q=1, x="Un liquide blanc et épais, après l'urine : comme pour l'urine"),
 dict(t="pt", q=2, x="Du sang en dehors des règles"),
 dict(t="pt", q=3, x="Si cela dure : « l'ablution est recommandée avant chaque prière »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Chez l'homme, un liquide clair peut sortir à cause du désir. Il lave toute cette partie du corps, puis il refait l'ablution.", .7),
 ("Un liquide blanc et épais peut aussi sortir juste après l'urine. La règle est la même que pour l'urine.", .7),
 ("Une femme peut avoir du sang en dehors de ses règles. Elle refait l'ablution.", .7),
 ("Et si ce sang continue, ou si une personne ne peut pas retenir son urine ? Le livre répond : « l'ablution est recommandée avant chaque prière. »", .9)]),
dict(p=2, h="Quand on perd conscience", e=[
 dict(t="cit", q=1, a="وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ<br>أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ", f="« Un sommeil profond », « un évanouissement », l'ivresse ou la folie.")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Deuxième groupe : quand on n'a plus toute sa raison.", .5),
 ("وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ.", .8),
 ("« Un sommeil profond » : on a vraiment dormi. « Un évanouissement » : on a perdu connaissance.", .6),
 ("L'ivresse, c'est quand l'alcool trouble l'esprit. Et la folie, c'est quand on perd la raison.", .9)]),
dict(p=2, h="Le contact", e=[
 dict(t="pt", q=1, x="Toucher ou embrasser quelqu'un avec désir"),
 dict(t="pt", q=2, x="L'homme qui touche son sexe"),
 dict(t="pt", q=3, x="La femme : les avis sont partagés")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Troisième groupe : le contact.", .5),
 ("Quand on touche ou qu'on embrasse quelqu'un avec désir, comme un mari et sa femme, on refait l'ablution.", .7),
 ("L'homme qui touche son sexe refait aussi l'ablution.", .6),
 ("Et pour la femme ? Le livre dit que les savants ne sont pas tous du même avis.", .9)]),
dict(p=2, h="Et si je ne suis plus sûr ?", e=[
 dict(t="cit", q=1, a="وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ ابْتَدَأَ الوُضُوءَ", f="On est sûr d'avoir fait l'ablution, mais on ne sait plus si on l'a perdue : on la refait.")],
 s="رِسَالَة, chapitre 12, p. 43. " + B, d=[
 ("Parfois, on ne sait plus. Le livre a aussi une réponse.", .5),
 ("وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ ابْتَدَأَ الوُضُوءَ.", .8),
 ("Tu es sûr d'avoir fait l'ablution, mais tu ne sais plus si tu l'as perdue ? Alors, tu la refais.", .7),
 ("Enfin, il y a des cas où l'ablution ne suffit pas : on lave alors tout le corps. Ce sera la leçon sept.", .9)]),

dict(p=3, h="Quelle eau ?", e=[
 dict(t="cit", q=1, a="وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ<br>وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ<br>طَيِّبٌ طَاهِرٌ مُطَهِّرٌ", f="« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Troisième partie : l'eau. Avec quelle eau peut-on se laver ?", .5),
 ("وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ طَيِّبٌ طَاهِرٌ مُطَهِّرٌ.", .8),
 ("« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »", .7),
 ("L'eau du ciel, c'est la pluie. Une eau purifiante, c'est une eau qui rend propre pour la prière.", .9)]),
dict(p=3, h="Sans gaspiller", e=[
 dict(t="cit", q=0, a="وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ", f="« Il est recommandé d'user de peu d'eau. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ.", .8),
 ("« Il est recommandé d'user de peu d'eau. » En mots simples : on ne gaspille pas l'eau, mais on se lave avec soin.", .9)]),

dict(p=4, h="Avant de commencer", e=[
 dict(t="cit", q=1, a="فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ", f="« la perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met »")],
 s=C4 % "26 et 28", d=[
 ("Quatrième partie : les gestes. Avant de commencer, il y a l'intention. Elle est dans le cœur.", .5),
 ("فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ.", .8),
 ("« La perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met. »", .6),
 ("En mots simples : pour bien faire une chose, il faut la vouloir vraiment. Ici, on se lave pour Dieu.", .6),
 ("Certains savants demandent aussi de dire le nom de Dieu : بِسْمِ اللَّهِ. D'autres ne le demandent pas. Le livre donne les deux avis.", .9)]),
dict(p=4, h="1. Les mains", g=[["mains", 0]], e=[
 dict(t="geste", q=1, a="فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا", f="On se lave les mains trois fois, avant de les mettre dans le récipient.")],
 s=C4 % 26, d=[
 ("Premier geste : les mains. Écoute les mots du livre.", .5),
 ("فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا.", .8),
 ("On se lave les mains trois fois. On le fait avant de les mettre dans le récipient où se trouve l'eau.", 1.6)]),
dict(p=4, h="2. La bouche, puis le nez", g=[["bouche", 0], ["nez", 3]], e=[
 dict(t="geste", q=1, a="فَيُمَضْمِضُ فَاهُ ثَلَاثًا", f="On se rince la bouche trois fois."),
 dict(t="geste", q=3, a="ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا", f="On aspire l'eau par le nez, puis on souffle, trois fois.")],
 s=C4 % 26, d=[
 ("Deuxième geste : la bouche.", .5),
 ("فَيُمَضْمِضُ فَاهُ ثَلَاثًا.", .8),
 ("On prend de l'eau dans la bouche, on la rince, et on rejette l'eau. Trois fois. Ensuite, le nez.", .9),
 ("ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا.", .8),
 ("On fait entrer un peu d'eau dans le nez en aspirant. Puis on souffle pour la faire sortir, avec la main sur le nez, comme quand on se mouche. Trois fois aussi.", 1.4)]),
dict(p=4, h="3. Le visage", g=[["visage", 0]], e=[
 dict(t="geste", q=1, a="يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا", f="On se lave le visage trois fois."),
 dict(t="pt", q=2, x="De haut en bas : « à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton »"),
 dict(t="pt", q=3, x="Sur les côtés : jusqu'aux tempes")],
 s=C4 % 26, d=[
 ("Troisième geste : le visage.", .5),
 ("يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا.", .8),
 ("On se lave le visage trois fois, avec les deux mains. On commence en haut du front, là où les cheveux poussent, et l'on descend jusqu'au bout du menton.", .6),
 ("Sur les côtés, on va jusqu'aux tempes. Les tempes sont entre les yeux et les oreilles.", 1.4)]),
dict(p=4, h="4. Les bras", g=[["brasD", 0], ["brasG", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ", f="Le côté droit d'abord, trois fois ou deux fois."),
 dict(t="geste", q=3, a="ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ", f="Puis le côté gauche, de la même façon, « jusqu'aux coudes inclus ».")],
 s=C4 % 26, d=[
 ("Quatrième geste : la main et le bras. On commence par la droite.", .5),
 ("ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ.", .8),
 ("On verse de l'eau sur la main droite, et l'on frotte avec la main gauche. Trois fois, ou deux fois. On passe aussi les doigts entre les doigts. Ensuite, le côté gauche.", .8),
 ("ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ.", .8),
 ("On fait la même chose à gauche. Et jusqu'où va-t-on ? « Jusqu'aux coudes inclus. » Le coude aussi est donc lavé.", 1.4)]),
dict(p=4, h="5. La tête", g=[["tete0", 0], ["teteA", 3], ["teteR", 4]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ", f="On passe les deux mains mouillées sur la tête."),
 dict(t="pt", q=3, x="Du front vers la nuque"),
 dict(t="pt", q=4, x="Puis de la nuque vers le front")],
 s=C4 % "26-27", d=[
 ("Cinquième geste : la tête.", .5),
 ("ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ.", .8),
 ("Attention, ici, on ne lave pas. On mouille ses deux mains, et on les passe sur la tête.", .6),
 ("On part du front, là où les cheveux poussent. On va jusqu'à la nuque, à l'arrière du cou.", .5),
 ("Puis on ramène les mains là où l'on a commencé.", 2.0)]),
dict(p=4, h="6. Les oreilles", g=[["oreilles", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا", f="On passe les doigts mouillés sur les oreilles, à l'extérieur et à l'intérieur.")],
 s=C4 % 27, d=[
 ("Sixième geste : les oreilles.", .5),
 ("ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا.", .8),
 ("On se mouille les index et les pouces. Puis on les passe sur les oreilles : à l'extérieur, et à l'intérieur.", 1.6)]),
dict(p=4, h="7. Les pieds", g=[["piedD", 0], ["piedG", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ رِجْلَيْهِ", f="On se lave les pieds, trois fois : le droit, puis le gauche."),
 dict(t="pt", q=4, x="Sans oublier les talons")],
 s=C4 % 27, d=[
 ("Septième et dernier geste : les pieds.", .5),
 ("ثُمَّ يَغْسِلُ رِجْلَيْهِ.", .8),
 ("D'abord, le pied droit. La main droite verse l'eau, et la main gauche frotte tout le pied. Trois fois.", .8),
 ("Ensuite, on fait la même chose pour le pied gauche.", .6),
 ("Et l'on frotte bien les talons, à l'arrière du pied. Le livre insiste sur ce point.", 1.2)]),
dict(p=4, h="Deux sortes de gestes", e=[
 dict(t="pt", q=1, x="Obligation divine : le visage, les bras, la tête, les pieds"),
 dict(t="pt", q=2, x="Tradition du Prophète : les mains au début, la bouche, le nez, les oreilles"),
 dict(t="pt", q=3, x="Trois fois, c'est le maximum")],
 s=C4 % "25-27", d=[
 ("Le livre range ces gestes en deux groupes.", .5),
 ("Il y a ceux que Dieu a rendus obligatoires : le visage, les bras, la tête et les pieds.", .5),
 ("Et il y a ceux qui viennent de l'exemple du Prophète : les mains au début, la bouche, le nez et les oreilles.", .6),
 ("Et trois fois, c'est le maximum. Moins de trois fois, c'est valable aussi, si l'on a bien tout lavé.", .9)]),

dict(p=5, h="La parole d'après", e=[
 dict(t="mot", q=1, a="أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ<br>وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", f="« Je témoigne qu'il n'y a d'autre divinité que Dieu seul<br>et qu'il n'a point d'associé ; je témoigne que Muhammad<br>est son serviteur et son Envoyé »")],
 s=C4 % 27 + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Cinquième partie. Que dit-on quand on a fini ? C'est la شَهَادَة, dans une forme plus longue. Écoute, puis répète.", .6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 10.0),
 ("Dieu « n'a point d'associé » : cela veut dire que personne n'est Dieu avec lui. Et le Prophète est « son serviteur et son Envoyé. »", .6),
 ("Pour celui qui fait bien ses ablutions et dit ces mots, le Prophète annonce que s'ouvrent « les huit portes du Paradis. »", .9)]),
dict(p=5, h="Une demande à Dieu", e=[
 dict(t="mot", q=1, a="اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ<br>وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ", f="« fais que je sois du nombre des repentants et des purifiés »")],
 s=C4 % "27-28" + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Certains savants recommandent aussi cette demande.", .5),
 ("اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ.", .9),
 ("Mon Dieu, « fais que je sois du nombre des repentants et des purifiés. »", .6),
 ("Les repentants, ce sont ceux qui regrettent leurs fautes et reviennent vers Dieu. Tu reconnais التَّوْبَة, le mot de la leçon quatre.", .9)]),
dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["mains", 1, 0], ["bouche", 2, 0], ["nez", 2, 1.2], ["visage", 3, 0], ["bras", 4, 0], ["tete", 5, 0], ["oreilles", 5, 1.2], ["pieds", 6, 0]])],
 s="رِسَالَة, chapitre 4, p. 25-27. Dessins d'après Healthicons, Font Awesome, Game-icons", d=[
 ("Reprenons tout, dans l'ordre. Fais les gestes en même temps que moi.", .8),
 ("Je me lave les mains.", 2.5), ("La bouche, puis le nez.", 2.5), ("Le visage, en entier.", 2.5),
 ("Les bras, jusqu'aux coudes : le droit, puis le gauche.", 2.5),
 ("La tête, puis les oreilles.", 2.5), ("Et les pieds : le droit, puis le gauche.", 2.5)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الوُضُوء ?", y="L'ablution"),
 dict(t="qu", q=3, r=4, x="Jusqu'où lave-t-on les bras ?", y="Jusqu'aux coudes inclus"),
 dict(t="qu", q=5, r=6, x="Lave-t-on la tête ?", y="Non, on y passe les mains mouillées")],
 s="Réponses : رِسَالَة, chapitre 4, p. 26-27", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Que veut dire le mot الوُضُوء ?", 4.0), ("L'ablution.", .8),
 ("Deuxième question. Jusqu'où lave-t-on les bras ?", 4.0), ("Jusqu'aux coudes inclus.", .8),
 ("Troisième question. Lave-t-on la tête ?", 4.0), ("Non. On y passe seulement les mains mouillées.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="S'entraîner aux ablutions, en suivant les dessins"),
 dict(t="pt", q=2, x="Retenir le mot الوُضُوء"),
 dict(t="suite", q=3, n="Leçon 7", x="Suite de la purification : le grand lavage")],
 s="رِسَالَة, chapitres 2 et 5, p. 22-23 et 28. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Entraîne-toi aux ablutions, en suivant la vidéo.", .5),
 ("Et retiens le mot الوُضُوء.", .6),
 ("Dans la leçon sept, nous parlerons du grand lavage.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 2**
> الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ
> وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ

**Risâla, chapitre 12**
> وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ ابْتَدَأَ الوُضُوءَ

**Risâla, chapitre 3**
> وَالمُصَلِّي يُنَاجِي رَبَّهُ
> وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ طَيِّبٌ طَاهِرٌ مُطَهِّرٌ
> وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ

**Risâla, chapitre 4**
> وَالمَضْمَضَةُ وَالِاسْتِنْشَاقُ وَالِاسْتِنْثَارُ وَمَسْحُ الأُذُنَيْنِ سُنَّةٌ وَبَاقِيهِ فَرِيضَةٌ
> فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا
> فَيُمَضْمِضُ فَاهُ ثَلَاثًا
> ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا
> يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا
> ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ
> ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ
> ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ
> ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا
> ثُمَّ يَغْسِلُ رِجْلَيْهِ
> أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ
> اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ
> فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ'''
RELECTEUR = '''- **À vérifier en priorité, car c'est de la pratique** : l'ordre et le nombre des gestes. Le livre range en « obligation divine » tout ce qui n'est pas sunna. Les manuels malikites plus tardifs comptent sept obligations (avec l'intention, le frottement et la continuité). Faut-il les citer ?
- Les pieds : le livre ne dit pas ici « jusqu'aux chevilles ». La leçon non plus. Faut-il l'ajouter, avec le verset 5:6 ?
- « Une seule fois suffit, si l'on a tout lavé » résume le passage de la page 27 et la note 1. Est-ce bien dit ?
- Le classement des causes en trois groupes est de nous ; toutes viennent de la page 22. Les mots sont pudiques : « un liquide clair, à cause du désir » pour مَذْي, « un liquide blanc et épais, après l'urine » pour وَدْي. Est-ce assez clair ?
- Le baiser : la note 1 de la page 22 (traducteur) dit que, selon l'opinion la plus répandue, le baiser sur la bouche annule l'ablution. La leçon s'en tient au texte (« avec désir »). Faut-il ajouter la note ?
- La femme qui touche son sexe : le livre dit « divergence », et la note 2 que l'avis dominant est de ne pas refaire l'ablution. La leçon dit seulement qu'il y a divergence. Faut-il donner la note ?
- « Une eau purifiante, c'est une eau qui rend propre pour la prière » : est-ce bien dit ? Faut-il préciser que l'eau du robinet convient ?
- Le coude : le livre donne deux avis et préfère le laver, par prudence. La leçon n'enseigne que cet avis. Faut-il parler de l'autre ?
- Les dessins (`cours/dessins.js`) : la partie dorée est-elle juste pour chaque geste ? Pour le pied, le doré s'efface au-dessus de la cheville, car le livre ne donne pas ici de limite.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
