# Leçon 6. Mêmes règles : tout vient du livre, avec la page. Formules : lecteurs humains (outils/formules.py). Gestes montrés par des dessins sans visage (cours/dessins.js).
NUMERO, TITRE = 6, "Les ablutions, geste par geste"
PLAN = ["Rappel", "Quand et pourquoi ?", "L'eau", "Les gestes", "Après les ablutions"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C4 = "رِسَالَة, chapitre 4, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la sixième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue dans cette sixième leçon.", .8)]),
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
 dict(t="cit", q=2, a="الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ<br>مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ", f="« L'ablution est obligatoire à la suite de la sortie, par l'une des deux issues, d'urine, de fèces ou de vent »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Quand faut-il refaire ses ablutions ? Je te lis les mots du livre, puis je te les explique. Il y a trois groupes de causes.", .5),
 ("Premier groupe : ce qui sort du corps.", .5),
 ("الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ.", .8),
 ("« L'ablution est obligatoire à la suite de la sortie, par l'une des deux issues, d'urine, de fèces ou de vent. »", .7),
 ("Les fèces, ce sont les selles. Le vent, c'est un gaz. Après cela, on refait donc l'ablution.", .9)]),
dict(p=2, h="D'autres choses qui sortent du corps", e=[
 dict(t="pt", q=0, x="« un liquide blanc et subtil », à cause du désir : laver, puis refaire l'ablution"),
 dict(t="pt", q=2, x="« un liquide blanc et épais émis immédiatement après la miction. Son émission entraîne la même obligation que l'urine. »"),
 dict(t="pt", q=4, x="« Quant au sang menstruiforme, il entraîne l'obligation de l'ablution. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Chez l'homme, « un liquide blanc et subtil » peut sortir à cause du désir. Subtil, c'est-à-dire très fin.", .6),
 ("Il lave toute cette partie du corps, puis il refait l'ablution.", .7),
 ("Il y a aussi « un liquide blanc et épais émis immédiatement après la miction. Son émission entraîne la même obligation que l'urine. »", .7),
 ("La miction, c'est le fait d'uriner.", .7),
 ("« Quant au sang menstruiforme, il entraîne l'obligation de l'ablution. »", .7),
 ("C'est le sang qu'une femme peut avoir en dehors de ses règles.", .9)]),
dict(p=2, h="Et si cela dure ?", e=[
 dict(t="pt", q=1, x="« Pour la femme atteinte de pertes de ce genre et pour l'homme atteint d'incontinence d'urine, l'ablution est recommandée avant chaque prière. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Et si cela ne s'arrête pas ? Le livre répond.", .5),
 ("« Pour la femme atteinte de pertes de ce genre et pour l'homme atteint d'incontinence d'urine, l'ablution est recommandée avant chaque prière. »", .7),
 ("Les pertes, c'est ce sang qui continue. L'incontinence, c'est quand on ne peut pas retenir son urine.", .9)]),
dict(p=2, h="Quand on perd conscience", e=[
 dict(t="cit", q=1, a="وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ<br>أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ", f="« … à la suite de l'obnubilation de la raison par un sommeil profond, à la suite d'un évanouissement ou de l'ivresse ou d'un accès de démence. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Deuxième groupe : quand on n'a plus toute sa raison.", .5),
 ("وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ.", .8),
 ("« L'ablution est encore obligatoire à la suite de l'obnubilation de la raison par un sommeil profond, à la suite d'un évanouissement ou de l'ivresse ou d'un accès de démence. »", .7),
 ("L'obnubilation de la raison, c'est quand l'esprit n'est plus clair. Un évanouissement, c'est perdre connaissance.", .6),
 ("L'ivresse, c'est quand l'alcool trouble l'esprit. Et la démence, c'est la folie.", .9)]),
dict(p=2, h="Le contact", e=[
 dict(t="pt", q=1, x="« … par l'attouchement ou le contact corporel ou le baiser si ces gestes sont faits en vue de la jouissance »"),
 dict(t="pt", q=3, x="L'homme qui touche son sexe"),
 dict(t="pt", q=4, x="La femme : « il y a divergence sur le point de savoir si cela entraîne l'obligation de l'ablution »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Troisième groupe : le contact.", .5),
 ("« Elle est encore rendue obligatoire par l'attouchement ou le contact corporel ou le baiser si ces gestes sont faits en vue de la jouissance. »", .7),
 ("En mots simples : quand on touche ou qu'on embrasse quelqu'un avec désir, comme un mari et sa femme.", .7),
 ("L'homme qui touche son sexe refait aussi l'ablution.", .6),
 ("Et pour la femme ? « Il y a divergence sur le point de savoir si cela entraîne l'obligation de l'ablution. »", .7),
 ("Divergence, c'est-à-dire que les savants ne sont pas tous du même avis.", .9)]),
dict(p=2, h="Et si je ne suis plus sûr ?", e=[
 dict(t="cit", q=1, a="وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ ابْتَدَأَ الوُضُوءَ", f="« Celui qui sera sûr d'avoir fait l'ablution rituelle, mais se demandera s'il n'a point contracté une souillure, recommencera l'ablution. »")],
 s="رِسَالَة, chapitre 12, p. 43. " + B, d=[
 ("Parfois, on ne sait plus. Le livre a aussi une réponse.", .5),
 ("وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ ابْتَدَأَ الوُضُوءَ.", .8),
 ("« Celui qui sera sûr d'avoir fait l'ablution rituelle, mais se demandera s'il n'a point contracté une souillure, recommencera l'ablution. »", .7),
 ("La souillure, ici, c'est une des causes que nous venons de voir. Tu ne sais plus si tu as perdu ton ablution ? Alors, tu la refais.", .7),
 ("Enfin, il y a des cas où l'ablution ne suffit pas : on lave alors tout le corps. Ce sera la leçon sept.", .9)]),

dict(p=3, h="Quelle eau ?", e=[
 dict(t="cit", q=1, a="وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ<br>وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ<br>طَيِّبٌ طَاهِرٌ مُطَهِّرٌ", f="« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Troisième partie : l'eau. Avec quelle eau peut-on se laver ?", .5),
 ("وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ طَيِّبٌ طَاهِرٌ مُطَهِّرٌ.", .8),
 ("« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »", .7),
 ("L'eau du ciel, c'est la pluie. Une eau purifiante, c'est une eau qui rend propre pour la prière.", .9)]),
dict(p=3, h="Sans gaspiller", e=[
 dict(t="cit", q=0, a="وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ", f="C'est une sunna « d'user de peu d'eau tout en accomplissant rigoureusement les pratiques de la purification par lavage ».")],
 s="رِسَالَة, chapitre 3, p. 24. Texte arabe : سُنَّة. La traduction Bercher écrit : « recommandé »", d=[
 ("وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ.", .8),
 ("C'est une سُنَّة « d'user de peu d'eau tout en accomplissant rigoureusement les pratiques de la purification par lavage. »", .7),
 ("En mots simples : on ne gaspille pas l'eau, mais on se lave avec soin.", .9)]),

dict(p=4, h="Avant de commencer", e=[
 dict(t="cit", q=1, a="فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ", f="« la perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met »"),
 dict(t="pt", q=4, x="« … d'après certains savants, prononcer le nom de Dieu. Mais d'autres ont estimé que ce n'était pas chose approuvable. »")],
 s=C4 % "26 et 28", d=[
 ("Quatrième partie : les gestes. Avant de commencer, il y a l'intention. Elle est dans le cœur.", .5),
 ("فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ.", .8),
 ("« La perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met. »", .6),
 ("En mots simples : pour bien faire une chose, il faut la vouloir vraiment. Ici, on se lave pour Dieu.", .7),
 ("Celui qui veut faire ses ablutions doit, « d'après certains savants, prononcer le nom de Dieu. Mais d'autres ont estimé que ce n'était pas chose approuvable. »", .7),
 ("Approuvable, c'est-à-dire que c'est une bonne chose. Le livre donne donc les deux avis.", .9)]),
dict(p=4, h="1. Les mains", g=[["mains", 0]], e=[
 dict(t="geste", q=1, a="فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا", f="« Le fidèle se lavera trois fois les mains avant de les plonger dans le récipient. »")],
 s=C4 % 26, d=[
 ("Premier geste : les mains. Écoute les mots du livre.", .5),
 ("فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا.", .8),
 ("« Le fidèle se lavera trois fois les mains avant de les plonger dans le récipient. »", .7),
 ("Le fidèle, c'est le croyant. Le récipient, c'est l'objet où se trouve l'eau.", 1.4)]),
dict(p=4, h="2. La bouche", g=[["bouche", 0]], e=[
 dict(t="geste", q=1, a="فَيُمَضْمِضُ فَاهُ ثَلَاثًا", f="« … se rincera la bouche par trois fois en une seule prise ou en trois, à son gré. »")],
 s=C4 % 26, d=[
 ("Deuxième geste : la bouche.", .5),
 ("فَيُمَضْمِضُ فَاهُ ثَلَاثًا.", .8),
 ("Le fidèle prend de l'eau, et il « se rincera la bouche par trois fois en une seule prise ou en trois, à son gré. »", .7),
 ("Une prise, c'est l'eau que l'on prend avec la main. À son gré, c'est-à-dire comme il veut.", 1.2)]),
dict(p=4, h="2. Puis le nez", g=[["nez", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا", f="« Puis, il aspirera par trois fois l'eau par le nez et la rejettera en soufflant par les narines. »"),
 dict(t="pt", q=3, x="« il placera la main sur le nez comme quand il se mouche »")],
 s=C4 % 26, d=[
 ("Ensuite, le nez.", .5),
 ("ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا.", .8),
 ("« Puis, il aspirera par trois fois l'eau par le nez et la rejettera en soufflant par les narines. »", .7),
 ("Pour cela, « il placera la main sur le nez comme quand il se mouche. »", 1.4)]),
dict(p=4, h="3. Le visage", g=[["visage", 0]], e=[
 dict(t="geste", q=1, a="يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا", f="« Il lavera ainsi son visage par trois fois en y portant l'eau. »"),
 dict(t="pt", q=3, x="« … à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton »"),
 dict(t="pt", q=5, x="« … toute la partie comprise entre les deux os de la mâchoire et les tempes »")],
 s=C4 % 26, d=[
 ("Troisième geste : le visage.", .5),
 ("يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا.", .8),
 ("« Il lavera ainsi son visage par trois fois en y portant l'eau. »", .7),
 ("Il commence en haut du front, « c'est-à-dire à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton. »", .7),
 ("L'extrémité du menton, c'est le bout du menton.", .6),
 ("Et sur les côtés ? Il lave « toute la partie comprise entre les deux os de la mâchoire et les tempes. »", .7),
 ("Les tempes sont entre les yeux et les oreilles.", 1.4)]),
dict(p=4, h="4. Le bras droit", g=[["brasD", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ", f="« Puis, il se lavera la main droite trois fois ou deux fois en répandant de l'eau dessus »"),
 dict(t="pt", q=3, x="« il la frottera avec sa main gauche, entre-croisera les doigts de ses deux mains en les frottant »")],
 s=C4 % 26, d=[
 ("Quatrième geste : la main et le bras. On commence par la droite.", .5),
 ("ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ.", .8),
 ("« Puis, il se lavera la main droite trois fois ou deux fois en répandant de l'eau dessus. »", .7),
 ("« Il la frottera avec sa main gauche, entre-croisera les doigts de ses deux mains en les frottant. »", .7),
 ("Répandre de l'eau, c'est la verser. Et entrecroiser les doigts, c'est passer les doigts d'une main entre ceux de l'autre.", 1.2)]),
dict(p=4, h="4. Le bras gauche", g=[["brasG", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ", f="« Ensuite, il procédera de même pour le lavage de la main gauche. »"),
 dict(t="pt", q=2, x="« Dans le lavage des deux mains, il ira jusqu'aux coudes inclus. »"),
 dict(t="pt", q=4, x="Un autre avis : sans les coudes. « Mais il est plus sûr de les y inclure »")],
 s=C4 % 26, d=[
 ("ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ.", .8),
 ("« Ensuite, il procédera de même pour le lavage de la main gauche. » C'est-à-dire qu'il fait la même chose à gauche.", .7),
 ("Et jusqu'où va-t-il ? « Dans le lavage des deux mains, il ira jusqu'aux coudes inclus. »", .7),
 ("Inclus, c'est-à-dire que le coude aussi est lavé.", .7),
 ("Le livre cite aussi un autre avis, sans les coudes. « Mais il est plus sûr de les y inclure. »", 1.0)]),
dict(p=4, h="5. La tête", g=[["tete0", 0], ["teteA", 4], ["teteR", 6]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ", f="« … il se passe les deux mains sur la tête en commençant par la partie antérieure »"),
 dict(t="pt", q=4, x="« … jusqu'à l'extrémité des cheveux sur la nuque »"),
 dict(t="pt", q=6, x="« et il les ramène à l'endroit où il a commencé »")],
 s=C4 % "26-27", d=[
 ("Cinquième geste : la tête. Attention, ici, on ne lave pas. On passe seulement ses mains mouillées.", .5),
 ("ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ.", .8),
 ("« Il se passe les deux mains sur la tête en commençant par la partie antérieure, depuis l'endroit où les cheveux poussent. »", .7),
 ("La partie antérieure, c'est le devant.", .7),
 ("« Puis il passe ses deux mains sur la tête jusqu'à l'extrémité des cheveux sur la nuque. »", .6),
 ("La nuque, c'est l'arrière du cou.", .7),
 ("« Et il les ramène à l'endroit où il a commencé. »", 2.0)]),
dict(p=4, h="6. Les oreilles", g=[["oreilles", 0]], e=[
 dict(t="geste", q=2, a="ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا", f="« puis, il se passera les mains sur les parties externes et internes [du pavillon] de l'oreille »")],
 s=C4 % 27, d=[
 ("Sixième geste : les oreilles.", .5),
 ("« Puis, il se versera de l'eau sur les deux index et les deux pouces. » L'index, c'est le doigt à côté du pouce.", .7),
 ("ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا.", .8),
 ("« Puis, il se passera les mains sur les parties externes et internes de l'oreille. »", .7),
 ("C'est-à-dire à l'extérieur, et à l'intérieur.", 1.4)]),
dict(p=4, h="7. Le pied droit", g=[["piedD", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ رِجْلَيْهِ", f="« Puis, le fidèle se lavera les pieds en versant de l'eau de la main droite sur le pied droit et en le frottant de la main gauche petit à petit, mais en entier, et ce, par trois fois. »")],
 s=C4 % 27, d=[
 ("Septième et dernier geste : les pieds.", .5),
 ("ثُمَّ يَغْسِلُ رِجْلَيْهِ.", .8),
 ("« Puis, le fidèle se lavera les pieds en versant de l'eau de la main droite sur le pied droit et en le frottant de la main gauche petit à petit, mais en entier, et ce, par trois fois. »", 1.4)]),
dict(p=4, h="7. Le pied gauche", g=[["piedG", 0]], e=[
 dict(t="pt", q=0, x="« Le fidèle procédera pour le pied gauche de la même façon que pour le pied droit. »"),
 dict(t="pt", q=1, x="« Il se frottera les talons et les tendons d'Achille »")],
 s=C4 % 27, d=[
 ("« Le fidèle procédera pour le pied gauche de la même façon que pour le pied droit. »", .8),
 ("« Il se frottera les talons et les tendons d'Achille. »", .7),
 ("Le tendon d'Achille est juste au-dessus du talon, à l'arrière du pied.", 1.2)]),
dict(p=4, h="Deux sortes de gestes", e=[
 dict(t="pt", q=1, x="Sunna : les mains au début, la bouche, le nez, les oreilles"),
 dict(t="pt", q=3, x="« Les autres obligations concernant l'ablution sont d'institution divine. »"),
 dict(t="pt", q=6, x="« Faire un lavage complet de chaque membre en moins de trois fois est valable, si on le fait parfaitement »")],
 s="رِسَالَة, chapitre 4, p. 25-27. Texte arabe : سُنَّة. La traduction Bercher écrit : « d'obligation traditionnelle »", d=[
 ("Le livre range ces gestes en deux groupes.", .5),
 ("Certains sont une سُنَّة : se laver les mains au début, se rincer la bouche, faire entrer l'eau dans le nez et la faire sortir, et passer la main sur les oreilles.", .6),
 ("Tu as appris ce mot dans la première leçon. C'est ce que faisait le Prophète, et que l'on suit.", .7),
 ("« Les autres obligations concernant l'ablution sont d'institution divine. »", .6),
 ("C'est-à-dire que ces gestes sont obligatoires : le visage, les bras, la tête et les pieds.", .7),
 ("Et si l'on fait moins de trois fois ? Le livre répond.", .6),
 ("« Faire un lavage complet de chaque membre en moins de trois fois est valable, si on le fait parfaitement. »", .9)]),

dict(p=5, h="La parole d'après", e=[
 dict(t="mot", q=1, a="أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ<br>وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", f="« Je témoigne qu'il n'y a d'autre divinité que Dieu seul<br>et qu'il n'a point d'associé ; je témoigne que Muhammad<br>est son serviteur et son Envoyé »")],
 s=C4 % 27 + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Cinquième partie. Que dit-on quand on a fini ? C'est la شَهَادَة, dans une forme plus longue. Écoute, puis répète.", .6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 10.0),
 ("Dieu « n'a point d'associé » : cela veut dire que personne n'est Dieu avec lui. Et le Prophète est « son serviteur et son Envoyé. »", .6),
 ("Celui qui fait bien ses ablutions et dit ces mots, le Prophète dit que « celui-là voit s'ouvrir pour lui les huit portes du Paradis et il entrera par celle qui lui plaira. »", .9)]),
dict(p=5, h="Une demande à Dieu", e=[
 dict(t="mot", q=1, a="اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ<br>وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ", f="« fais que je sois du nombre des repentants et des purifiés »")],
 s=C4 % "27-28" + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("« Certains docteurs tiennent pour recommandable » une autre parole. Les docteurs, ici, ce sont les savants. Écoute.", .5),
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
RELECTEUR = '''- **Décision du propriétaire** : après les ablutions, on garde la forme longue de la shahada, car c'est celle du livre (chapitre 4, p. 27). La forme courte est celle de la leçon 3 et de l'appel à la prière (chapitre 9, p. 32). À confirmer par le relecteur.
- **À vérifier en priorité, car c'est de la pratique** : l'ordre et le nombre des gestes. Le livre range en « obligation divine » tout ce qui n'est pas sunna. Les manuels malikites plus tardifs comptent sept obligations (avec l'intention, le frottement et la continuité). Faut-il les citer ?
- Les pieds : le livre ne dit pas ici « jusqu'aux chevilles ». La leçon non plus. Faut-il l'ajouter, avec le verset 5:6 ?
- **Règle du propriétaire** : les mots exacts du livre d'abord, l'explication simple ensuite. Seuls restent dits avec nos mots, par pudeur : le lavage après le مَذْي, et « l'homme qui touche son sexe » (le livre emploie un mot plus cru).
- Le classement des causes en trois groupes est de nous ; toutes viennent de la page 22. Les mots sont pudiques : « un liquide blanc et subtil » pour مَذْي, « un liquide blanc et épais » pour وَدْي. Est-ce assez clair ?
- Le baiser : la note 1 de la page 22 (traducteur) dit que, selon l'opinion la plus répandue, le baiser sur la bouche annule l'ablution. La leçon s'en tient au texte (« avec désir »). Faut-il ajouter la note ?
- La femme qui touche son sexe : le livre dit « divergence », et la note 2 que l'avis dominant est de ne pas refaire l'ablution. La leçon dit seulement qu'il y a divergence. Faut-il donner la note ?
- « Une eau purifiante, c'est une eau qui rend propre pour la prière » : est-ce bien dit ? Faut-il préciser que l'eau du robinet convient ?
- Le coude : le livre donne deux avis et préfère le laver, par prudence. La leçon enseigne le premier et signale l'autre.
- Les dessins (`cours/dessins.js`) : la partie dorée est-elle juste pour chaque geste ? Pour le pied, le doré s'efface au-dessus de la cheville, car le livre ne donne pas ici de limite.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
