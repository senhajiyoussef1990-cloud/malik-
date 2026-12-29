# Leçon 6. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : lecteurs humains (outils/formules.py). Gestes montrés par des dessins sans visage (cours/dessins.js).
NUMERO, TITRE = 6, "Les ablutions, geste par geste"
PLAN = ["Rappel", "Quand et pourquoi ?", "L'eau", "Les gestes", "Après les ablutions"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C4 = "رِسَالَة, chapitre 4, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la sixième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue dans cette sixième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 6", x="Les ablutions,<br>geste par geste", s="Lecture guidée de la رِسَالَة, chapitres 2 à 4")], d=[
 ("Avant de prier, on se lave. Mais on ne le fait pas n'importe comment.", 0.5),
 ("Aujourd'hui, nous apprenons les ablutions ensemble : sept gestes, dans l'ordre. À la fin de la leçon, tu sauras les faire.", 0.9)]),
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
 ("Voici le mot de la leçon : الوُضُوء. C'est l'ablution. On se lave avec de l'eau, dans un ordre précis, avant de prier.", 0.8),
 ("Écoute, puis répète : الوُضُوء.", 3),
 ("Encore une fois : الوُضُوء.", 3)]),
dict(p=2, h="Pourquoi ?", e=[
 dict(t="cit", q=1, a="وَالمُصَلِّي يُنَاجِي رَبَّهُ", f="« Celui qui prie confie les secrets de son cœur à son Seigneur. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Pourquoi se laver avant de prier ?", 0.6),
 ("Parce que, quand tu pries, tu parles à ton Seigneur. Tu lui confies les secrets de ton cœur.", 0.6),
 ("C'est un moment important. Alors, avant, on se prépare.", 0.9)]),
dict(p=2, h="Quand faut-il les refaire ?", e=[
 dict(t="cit", q=3, a="الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ<br>مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ", f="« L'ablution est obligatoire à la suite de la sortie, par l'une des deux issues, d'urine, de fèces ou de vent »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Imagine. Tu as fait tes ablutions ce matin. Maintenant, c'est l'heure de la prière de midi. Est-ce que tu dois les refaire ?", 0.8),
 ("Cela dépend de ce qui s'est passé entre les deux. Il y a trois cas.", 0.6),
 ("Premier cas : ce qui sort du corps.", 0.5),
 ("Tu vas aux toilettes, ou tu as un gaz ? Alors, tu refais tes ablutions. C'est obligatoire.", 0.9)]),
dict(p=2, h="D'autres choses qui sortent du corps", e=[
 dict(t="pt", q=1, x="« un liquide blanc et subtil », à cause du désir : laver, puis refaire l'ablution"),
 dict(t="pt", q=2, x="« un liquide blanc et épais émis immédiatement après la miction. Son émission entraîne la même obligation que l'urine. »"),
 dict(t="pt", q=3, x="« Quant au sang menstruiforme, il entraîne l'obligation de l'ablution. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("D'autres choses peuvent sortir du corps.", 0.5),
 ("Chez l'homme, un liquide blanc et très fin peut sortir à cause du désir. Il lave toute cette partie du corps, puis il refait l'ablution.", 0.7),
 ("Un liquide blanc et épais peut aussi sortir juste après l'urine. Là encore, on refait l'ablution.", 0.7),
 ("Et chez la femme, du sang peut venir en dehors des règles. Elle aussi refait l'ablution.", 0.9)]),
dict(p=2, h="Et si cela dure ?", e=[
 dict(t="pt", q=1, x="« Pour la femme atteinte de pertes de ce genre et pour l'homme atteint d'incontinence d'urine, l'ablution est recommandée avant chaque prière. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Et si cela ne s'arrête pas ? Par exemple, une femme qui a ce sang tout le temps, ou un homme qui ne peut pas retenir son urine.", 0.6),
 ("Dans ce cas, il est recommandé de faire l'ablution avant chaque prière.", 0.9)]),
dict(p=2, h="Quand on perd conscience", e=[
 dict(t="cit", q=1, a="وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ<br>أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ", f="« … à la suite de l'obnubilation de la raison par un sommeil profond, à la suite d'un évanouissement ou de l'ivresse ou d'un accès de démence. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Deuxième cas : quand on perd conscience.", 0.5),
 ("Tu as dormi profondément ? Au réveil, tu refais tes ablutions.", 0.6),
 ("C'est pareil après un évanouissement.", 0.5),
 ("Et c'est encore pareil après l'ivresse, ou après une crise de folie.", 0.9)]),
dict(p=2, h="Le contact", e=[
 dict(t="pt", q=1, x="« … par l'attouchement ou le contact corporel ou le baiser si ces gestes sont faits en vue de la jouissance »"),
 dict(t="pt", q=2, x="L'homme qui touche son sexe"),
 dict(t="pt", q=3, x="La femme : « il y a divergence sur le point de savoir si cela entraîne l'obligation de l'ablution »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Troisième cas : le contact.", 0.5),
 ("Quand on touche ou qu'on embrasse quelqu'un avec désir, comme un mari et sa femme, on refait ses ablutions.", 0.7),
 ("L'homme qui touche son sexe les refait aussi.", 0.6),
 ("Et pour la femme ? Là, les savants ne sont pas tous du même avis.", 0.9)]),
dict(p=2, h="Et si je ne suis plus sûr ?", e=[
 dict(t="cit", q=2, a="وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ ابْتَدَأَ الوُضُوءَ", f="« Celui qui sera sûr d'avoir fait l'ablution rituelle, mais se demandera s'il n'a point contracté une souillure, recommencera l'ablution. »")],
 s="رِسَالَة, chapitre 12, p. 43. " + B, d=[
 ("Et si tu as un doute ?", 0.6),
 ("Tu es sûr d'avoir fait tes ablutions. Mais depuis, est-ce que tu les as perdues ? Tu ne sais plus.", 0.6),
 ("Alors, c'est simple : tu les refais.", 0.8),
 ("Parfois, l'ablution ne suffit pas : il faut laver tout le corps. Nous verrons cela dans la leçon sept.", 0.9)]),
dict(p=3, h="Quelle eau ?", e=[
 dict(t="cit", q=1, a="وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ<br>وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ<br>طَيِّبٌ طَاهِرٌ مُطَهِّرٌ", f="« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Troisième partie : l'eau. Quelle eau peux-tu utiliser ?", 0.7),
 ("L'eau de la pluie, l'eau d'un puits, l'eau d'une source, et même l'eau de la mer.", 0.6),
 ("Elles sont pures, et elles te purifient pour la prière.", 0.9)]),
dict(p=3, h="Sans gaspiller", e=[
 dict(t="cit", q=1, a="وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ", f="C'est une sunna « d'user de peu d'eau tout en accomplissant rigoureusement les pratiques de la purification par lavage ».")],
 s="رِسَالَة, chapitre 3, p. 24. Texte arabe : سُنَّة. La traduction Bercher écrit : « recommandé »", d=[
 ("Mais attention : on ne gaspille pas !", 0.6),
 ("Prendre peu d'eau, et bien se laver quand même, c'est une سُنَّة.", 0.6),
 ("Tu te souviens de ce mot ? C'est ce que faisait le Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ, et que l'on suit.", 0.9)]),
dict(p=4, h="Avant de commencer", e=[
 dict(t="cit", q=2, a="فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ", f="« la perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met »"),
 dict(t="pt", q=3, x="« … d'après certains savants, prononcer le nom de Dieu. Mais d'autres ont estimé que ce n'était pas chose approuvable. »")],
 s=C4 % "26 et 28", d=[
 ("Quatrième partie : les gestes. Avant de toucher l'eau, il y a une chose à faire, dans ton cœur : l'intention.", 0.6),
 ("Tu ne te laves pas seulement pour être propre. Tu te laves pour اللَّه, سُبْحَانَهُ وَتَعَالَى.", 0.6),
 ("Et plus ton intention est bonne, plus ce que tu fais est bien fait.", 0.7),
 ("Faut-il dire بِسْمِ اللَّهِ avant de commencer ? Certains savants le demandent. D'autres ne l'approuvent pas.", 0.9)]),
dict(p=4, h="1. Les mains", g=[["mains", 0]], e=[
 dict(t="geste", q=0, a="فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا", f="« Le fidèle se lavera trois fois les mains avant de les plonger dans le récipient. »")],
 s=C4 % 26, d=[
 ("Premier geste : les mains. Lave-les trois fois.", 0.7),
 ("Fais-le avant de les plonger dans le récipient, là où se trouve l'eau.", 1.6)]),
dict(p=4, h="2. La bouche", g=[["bouche", 0]], e=[
 dict(t="geste", q=0, a="فَيُمَضْمِضُ فَاهُ ثَلَاثًا", f="« … se rincera la bouche par trois fois en une seule prise ou en trois, à son gré. »")],
 s=C4 % 26, d=[
 ("Deuxième geste : la bouche. Prends de l'eau dans ta main, et rince ta bouche trois fois.", 0.7),
 ("Tu peux prendre l'eau en une seule fois, ou en trois fois. C'est comme tu veux.", 1.4)]),
dict(p=4, h="2. Puis le nez", g=[["nez", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا", f="« Puis, il aspirera par trois fois l'eau par le nez et la rejettera en soufflant par les narines. »"),
 dict(t="pt", q=1, x="« il placera la main sur le nez comme quand il se mouche »")],
 s=C4 % 26, d=[
 ("Ensuite, le nez. Aspire l'eau par le nez, puis souffle pour la faire sortir. Trois fois, là aussi.", 0.7),
 ("Pose la main sur ton nez, comme quand tu te mouches.", 1.6)]),
dict(p=4, h="3. Le visage", g=[["visage", 0]], e=[
 dict(t="geste", q=0, a="يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا", f="« Il lavera ainsi son visage par trois fois en y portant l'eau. »"),
 dict(t="pt", q=1, x="« … à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton »"),
 dict(t="pt", q=2, x="« … toute la partie comprise entre les deux os de la mâchoire et les tempes »")],
 s=C4 % 26, d=[
 ("Troisième geste : le visage. Porte l'eau à ton visage, et lave-le trois fois.", 0.7),
 ("De haut en bas : depuis l'endroit où poussent les cheveux, jusqu'au bout du menton.", 0.7),
 ("Et sur les côtés : toute la partie entre la mâchoire et les tempes. Les tempes sont entre les yeux et les oreilles.", 1.6)]),
dict(p=4, h="4. Le bras droit", g=[["brasD", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ", f="« Puis, il se lavera la main droite trois fois ou deux fois en répandant de l'eau dessus »"),
 dict(t="pt", q=2, x="« il la frottera avec sa main gauche, entre-croisera les doigts de ses deux mains en les frottant »")],
 s=C4 % 26, d=[
 ("Quatrième geste : la main et le bras. On commence par la droite.", 0.6),
 ("Verse de l'eau sur ta main droite, et frotte-la avec ta main gauche. Fais-le trois fois, ou deux fois.", 0.7),
 ("Passe aussi les doigts d'une main entre ceux de l'autre, en frottant.", 1.6)]),
dict(p=4, h="4. Le bras gauche", g=[["brasG", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ", f="« Ensuite, il procédera de même pour le lavage de la main gauche. »"),
 dict(t="pt", q=1, x="« Dans le lavage des deux mains, il ira jusqu'aux coudes inclus. »"),
 dict(t="pt", q=2, x="Un autre avis : sans les coudes. « Mais il est plus sûr de les y inclure »")],
 s=C4 % 26, d=[
 ("Fais la même chose à gauche.", 0.7),
 ("Jusqu'où faut-il aller ? Jusqu'aux coudes, et tu laves aussi les coudes.", 0.7),
 ("Il existe un autre avis, sans les coudes. Mais il est plus sûr de les laver.", 1.2)]),
dict(p=4, h="5. La tête", g=[["tete0", 0], ["teteA", 2], ["teteR", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ", f="« … il se passe les deux mains sur la tête en commençant par la partie antérieure »"),
 dict(t="pt", q=2, x="« … jusqu'à l'extrémité des cheveux sur la nuque »"),
 dict(t="pt", q=3, x="« et il les ramène à l'endroit où il a commencé »")],
 s=C4 % "26-27", d=[
 ("Cinquième geste : la tête. Attention, ici, on ne lave pas. On passe seulement ses mains mouillées.", 0.6),
 ("Pose tes deux mains sur le devant de la tête, là où commencent les cheveux.", 0.7),
 ("Fais-les glisser vers l'arrière, jusqu'à la nuque.", 0.8),
 ("Puis ramène-les là où tu as commencé.", 2)]),
dict(p=4, h="6. Les oreilles", g=[["oreilles", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا", f="« puis, il se passera les mains sur les parties externes et internes [du pavillon] de l'oreille »")],
 s=C4 % 27, d=[
 ("Sixième geste : les oreilles. Verse de l'eau sur tes deux index et tes deux pouces.", 0.7),
 ("Puis passe-les sur tes oreilles : à l'extérieur, et à l'intérieur.", 1.6)]),
dict(p=4, h="7. Le pied droit", g=[["piedD", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ رِجْلَيْهِ", f="« Puis, le fidèle se lavera les pieds en versant de l'eau de la main droite sur le pied droit et en le frottant de la main gauche petit à petit, mais en entier, et ce, par trois fois. »")],
 s=C4 % 27, d=[
 ("Septième et dernier geste : les pieds. On commence par le pied droit.", 0.6),
 ("Avec la main droite, verse de l'eau sur ton pied. Avec la main gauche, frotte-le petit à petit, mais en entier. Et cela, trois fois.", 1.8)]),
dict(p=4, h="7. Le pied gauche", g=[["piedG", 0]], e=[
 dict(t="pt", q=0, x="« Le fidèle procédera pour le pied gauche de la même façon que pour le pied droit. »"),
 dict(t="pt", q=1, x="« Il se frottera les talons et les tendons d'Achille »")],
 s=C4 % 27, d=[
 ("Fais la même chose avec le pied gauche.", 0.8),
 ("Et n'oublie pas les talons ! Frotte aussi le tendon d'Achille, juste au-dessus du talon.", 1.6)]),
dict(p=4, h="Deux sortes de gestes", e=[
 dict(t="pt", q=1, x="Sunna : les mains au début, la bouche, le nez, les oreilles"),
 dict(t="pt", q=2, x="« Les autres obligations concernant l'ablution sont d'institution divine. »"),
 dict(t="pt", q=3, x="« Faire un lavage complet de chaque membre en moins de trois fois est valable, si on le fait parfaitement »")],
 s="رِسَالَة, chapitre 4, p. 25-27. Texte arabe : سُنَّة. La traduction Bercher écrit : « d'obligation traditionnelle »", d=[
 ("Bravo, tu connais maintenant les sept gestes ! Mais est-ce qu'ils sont tous obligatoires ?", 0.8),
 ("Non. Se laver les mains au début, se rincer la bouche, laver le nez et passer les mains sur les oreilles, c'est une سُنَّة.", 0.7),
 ("Le reste est obligatoire : le visage, les bras, la tête et les pieds.", 0.7),
 ("Et si tu te laves moins de trois fois ? C'est valable, si tu le fais parfaitement.", 0.9)]),
dict(p=5, h="La parole d'après", e=[
 dict(t="mot", q=1, a="أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ<br>وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", f="« Je témoigne qu'il n'y a d'autre divinité que Dieu seul<br>et qu'il n'a point d'associé ; je témoigne que Muhammad<br>est son serviteur et son Envoyé »")],
 s=C4 % 27 + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Cinquième partie. Tu as fini de te laver ? Il te reste une belle parole à dire. C'est la شَهَادَة, dans une forme plus longue. Écoute, puis répète.", 0.6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 10),
 ("Tu dis que Dieu est seul : personne n'est Dieu avec lui. Et tu dis que مُحَمَّد est son serviteur et son Envoyé.", 0.7),
 ("Écoute ce que le Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ, promet à celui qui fait bien ses ablutions et dit ces mots. Les huit portes du Paradis s'ouvrent pour lui, et il entre par celle qui lui plaît.", 0.9)]),
dict(p=5, h="Une demande à Dieu", e=[
 dict(t="mot", q=1, a="اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ<br>وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ", f="« fais que je sois du nombre des repentants et des purifiés »")],
 s=C4 % "27-28" + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Tu peux ajouter une demande à Dieu. Certains savants la recommandent. Écoute.", 0.5),
 ("اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ.", 0.9),
 ("Mon Dieu, « fais que je sois du nombre des repentants et des purifiés. »", 0.6),
 ("Les repentants, ce sont ceux qui regrettent leurs fautes et reviennent vers Dieu. Tu reconnais التَّوْبَة, le mot de la leçon quatre.", 0.9)]),
dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["mains", 1, 0], ["bouche", 2, 0], ["nez", 2, 1.2], ["visage", 3, 0], ["bras", 4, 0], ["tete", 5, 0], ["oreilles", 5, 1.2], ["pieds", 6, 0]])],
 s="رِسَالَة, chapitre 4, p. 25-27. Dessins d'après Healthicons, Font Awesome, Game-icons", d=[
 ("À toi de jouer ! Fais tous les gestes avec moi, dans l'ordre.", 0.8),
 ("Je me lave les mains.", 2.5),
 ("La bouche, puis le nez.", 2.5),
 ("Le visage, en entier.", 2.5),
 ("Les bras, jusqu'aux coudes : le droit, puis le gauche.", 2.5),
 ("La tête, puis les oreilles.", 2.5),
 ("Et les pieds : le droit, puis le gauche.", 2.5)]),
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
- **Règle du propriétaire (nouvelle)** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Le classement des causes en trois groupes est de nous ; toutes viennent de la page 22. Les mots sont pudiques : « un liquide blanc et subtil » pour مَذْي, « un liquide blanc et épais » pour وَدْي. Est-ce assez clair ?
- Le baiser : la note 1 de la page 22 (traducteur) dit que, selon l'opinion la plus répandue, le baiser sur la bouche annule l'ablution. La leçon s'en tient au texte (« avec désir »). Faut-il ajouter la note ?
- La femme qui touche son sexe : le livre dit « divergence », et la note 2 que l'avis dominant est de ne pas refaire l'ablution. La leçon dit seulement qu'il y a divergence. Faut-il donner la note ?
- « Une eau purifiante, c'est une eau qui rend propre pour la prière » : est-ce bien dit ? Faut-il préciser que l'eau du robinet convient ?
- Le coude : le livre donne deux avis et préfère le laver, par prudence. La leçon enseigne le premier et signale l'autre.
- Les dessins (`cours/dessins.js`) : la partie dorée est-elle juste pour chaque geste ? Pour le pied, le doré s'efface au-dessus de la cheville, car le livre ne donne pas ici de limite.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
