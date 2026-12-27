# Leçon 8. Tout vient du livre, avec la page. Choix du propriétaire : premier avis du livre, puis signaler l'autre ; geste précis, puis geste facile. Dessins : cours/dessins.js.
NUMERO, TITRE = 8, "Quand on n'a pas d'eau"
PLAN = ["Rappel", "Quand ?", "Les gestes", "Les chaussures", "Pratique et révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C6, C7 = "رِسَالَة, chapitre 6, p. 29. " + B, "رِسَالَة, chapitre 7, p. 30. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la huitième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu es prêt à continuer.", .5),
 ("Bienvenue dans cette huitième leçon. Nous allons avancer tranquillement.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 8", x="Quand on n'a pas d'eau", s="Lecture guidée de la رِسَالَة, chapitres 6 et 7")], d=[
 ("Pour prier, on se lave avec de l'eau. Mais que faire quand il n'y en a pas, ou quand on est malade ?", .5),
 ("Aujourd'hui, tu vas découvrir deux facilités. La première remplace l'eau. La seconde concerne les chaussures.", .9)]),

dict(p=1, h="Rappel de la leçon 7", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الغُسْل ?", y="Le grand lavage"),
 dict(t="qu", q=3, r=4, x="Par quel côté du corps commence-t-on ?", y="Par le côté droit")],
 s="رِسَالَة, chapitre 5, p. 28", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot الغُسْل ?", 4.0), ("Le grand lavage.", .8),
 ("Et par quel côté du corps commence-t-on ?", 4.0), ("Par le côté droit.", .9)]),

dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="التَّيَمُّم", f="se purifier avec la terre, sans eau"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 6", d=[
 ("Deuxième partie. Le premier mot de cette leçon est التَّيَمُّم. C'est se purifier avec de la terre propre, quand on ne peut pas utiliser l'eau.", .8),
 ("Écoute, puis répète : التَّيَمُّم.", 3.0), ("Encore une fois : التَّيَمُّم.", 3.0)]),
dict(p=2, h="Une facilité donnée par Dieu", e=[
 dict(t="cit", q=1, f="« Allah ne veut pas vous imposer quelque gêne, mais Il veut vous purifier. »")],
 s="Coran, sourate 5, verset 6. Trad. M. Hamidullah", d=[
 ("Cette facilité vient du Coran. Dans la sourate cinq, au verset six, Dieu dit de prendre une terre pure quand on ne trouve pas d'eau. Puis il explique pourquoi.", .6),
 ("« اللَّه ne veut pas vous imposer quelque gêne, mais Il veut vous purifier. »", .7),
 ("Dieu ne veut donc pas te rendre la vie difficile.", .9)]),
dict(p=2, h="Premier cas : pas d'eau en voyage", e=[
 dict(t="cit", q=1, a="التَّيَمُّمُ يَجِبُ لِعَدَمِ المَاءِ فِي السَّفَرِ<br>إِذَا يَئِسَ أَنْ يَجِدَهُ فِي الوَقْتِ", f="Il est obligatoire « quand on n'a pas d'eau en voyage et qu'on désespère d'en trouver au moment fixé pour la prière. »")],
 s=C6, d=[
 ("Quand peut-on le faire ? Je te lis les mots du livre, puis je te les explique. Voici le premier cas.", .5),
 ("التَّيَمُّمُ يَجِبُ لِعَدَمِ المَاءِ فِي السَّفَرِ إِذَا يَئِسَ أَنْ يَجِدَهُ فِي الوَقْتِ.", .8),
 ("Il est obligatoire « quand on n'a pas d'eau en voyage et qu'on désespère d'en trouver au moment fixé pour la prière. »", .7),
 ("Désespérer d'en trouver, c'est penser que l'on n'en trouvera pas à temps.", .9)]),
dict(p=2, h="Trois autres cas", e=[
 dict(t="pt", q=1, x="« quand le fidèle ne peut toucher l'eau, en voyage ou en stationnement dans une agglomération, en raison d'une maladie »"),
 dict(t="pt", q=3, x="« quand, bien que malade, il peut toucher l'eau mais ne trouve personne pour la lui donner »"),
 dict(t="pt", q=4, x="« le voyageur qui a de l'eau à sa portée, mais qui ne peut y accéder par crainte des brigands ou des bêtes fauves »")],
 s=C6, d=[
 ("Parfois, il y a de l'eau, mais on ne peut pas l'utiliser. Le livre donne trois cas.", .5),
 ("« Quand le fidèle ne peut toucher l'eau, en voyage ou en stationnement dans une agglomération, en raison d'une maladie. »", .7),
 ("Le fidèle, c'est le croyant. Une agglomération, c'est une ville ou un village. Cela vaut donc aussi chez soi.", .7),
 ("Deuxième cas : « quand, bien que malade, il peut toucher l'eau mais ne trouve personne pour la lui donner. »", .7),
 ("Troisième cas : « le voyageur qui a de l'eau à sa portée, mais qui ne peut y accéder par crainte des brigands ou des bêtes fauves. »", .7),
 ("Les brigands, ce sont des voleurs. Les bêtes fauves, ce sont des animaux sauvages, comme le lion.", .9)]),
dict(p=2, h="Faut-il attendre l'eau ?", e=[
 dict(t="lig", q=1, a="آخِرِهِ", f="« certain qu'il trouvera de l'eau »", s="« il attendra jusqu'à la fin de ce temps »"),
 dict(t="lig", q=3, a="أَوَّلِهِ", f="« s'il désespère de trouver de l'eau »", s="« dès le commencement du moment de la prière »"),
 dict(t="lig", q=4, a="وَسَطِهِ", f="« S'il ignore s'il trouvera de l'eau »", s="« au milieu de la période fixée pour la prière »")],
 s=C6, d=[
 ("Le voyageur doit-il attendre de trouver de l'eau ? Le livre répond avec trois situations.", .5),
 ("« Si le voyageur est certain qu'il trouvera de l'eau au moment fixé pour la prière, il attendra jusqu'à la fin de ce temps. »", .7),
 ("Il est sûr d'en trouver : alors, il attend.", .7),
 ("« S'il désespère de trouver de l'eau », il n'attend pas. Il se purifie avec la terre « dès le commencement du moment de la prière. »", .7),
 ("« S'il ignore s'il trouvera de l'eau », c'est-à-dire s'il ne sait pas, il le fait « au milieu de la période fixée pour la prière. »", .9)]),

dict(p=3, h="Avec quoi ?", g=[["sol", 0]], e=[
 dict(t="geste", q=1, a="مِنْ تُرَابٍ أَوْ رَمْلٍ أَوْ حِجَارَةٍ أَوْ سَبَخَةٍ", f="« C'est ce qui apparaît à la surface du sol : terre, sable, pierre ou terrain salin »"),
 dict(t="pt", q=4, x="Cette terre est pure, c'est-à-dire sans saleté")],
 s=C6, d=[
 ("Troisième partie : les gestes. Et d'abord, avec quoi ? Avec de la terre pure.", .5),
 ("مِنْ تُرَابٍ أَوْ رَمْلٍ أَوْ حِجَارَةٍ أَوْ سَبَخَةٍ.", .8),
 ("« C'est ce qui apparaît à la surface du sol : terre, sable, pierre ou terrain salin. »", .7),
 ("Un terrain salin, c'est un sol où il y a du sel.", .6),
 ("Et une terre pure, c'est une terre sans saleté.", .9)]),
dict(p=3, h="1. Les mains sur la terre", g=[["sol", 0], ["secouer", 4]], e=[
 dict(t="geste", q=2, a="يَضْرِبُ بِيَدَيْهِ الأَرْضَ", f="« Le fidèle posera les mains sur le sol »"),
 dict(t="pt", q=4, x="« si quelque chose adhère à celles-ci, il les secouera légèrement »")],
 s=C6, d=[
 ("Avant tout, il y a l'intention, dans le cœur. Tu l'as appris dans la leçon cinq : aucun acte ne vaut sans elle.", .6),
 ("Premier geste.", .4),
 ("يَضْرِبُ بِيَدَيْهِ الأَرْضَ.", .8),
 ("« Le fidèle posera les mains sur le sol. »", .8),
 ("« Si quelque chose adhère à celles-ci, il les secouera légèrement. » Adhérer, c'est rester collé. C'est pour faire tomber la poussière.", 1.2)]),
dict(p=3, h="2. Le visage", g=[["visageS", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ بِهِمَا وَجْهَهُ كُلَّهُ مَسْحًا", f="« puis il se les passera sur tout le visage en frottant légèrement »")],
 s=C6, d=[
 ("Deuxième geste : le visage.", .5),
 ("ثُمَّ يَمْسَحُ بِهِمَا وَجْهَهُ كُلَّهُ مَسْحًا.", .8),
 ("« Puis il se les passera sur tout le visage en frottant légèrement. »", 1.2)]),
dict(p=3, h="3. Les mains sur la terre, encore", g=[["sol", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَضْرِبُ بِيَدَيْهِ الأَرْضَ", f="« puis il les posera à nouveau sur le sol »")],
 s=C6, d=[
 ("Troisième geste. On recommence le premier.", .5),
 ("ثُمَّ يَضْرِبُ بِيَدَيْهِ الأَرْضَ.", .8),
 ("« Puis il les posera à nouveau sur le sol. » Cette fois, c'est pour les bras.", 1.0)]),
dict(p=3, h="4. Le bras droit : le dessus", g=[["avDos", 0]], e=[
 dict(t="geste", q=1, a="فَيَمْسَحُ يُمْنَاهُ بِيُسْرَاهُ", f="La main gauche passe sur le bras droit."),
 dict(t="pt", q=3, x="« il passera ses doigts sur le dos de la main et sur l'avant-bras … et il devra prolonger ce geste jusqu'au coude »")],
 s=C6, d=[
 ("Quatrième geste : le bras droit. Regarde bien le dessin.", .5),
 ("فَيَمْسَحُ يُمْنَاهُ بِيُسْرَاهُ.", .8),
 ("La main gauche passe sur le bras droit. On commence au bout des doigts.", .6),
 ("« Il passera ses doigts sur le dos de la main et sur l'avant-bras en les repliant sur celui-ci et il devra prolonger ce geste jusqu'au coude. »", .7),
 ("L'avant-bras, c'est la partie du bras entre la main et le coude.", 1.0)]),
dict(p=3, h="4. Le bras droit : l'intérieur", g=[["avDed", 0], ["pouce", 2]], e=[
 dict(t="pt", q=0, x="« Puis il saisira avec la main la face interne de l'avant-bras à partir du pli du coude et glissera ainsi jusqu'au poignet »"),
 dict(t="pt", q=2, x="« Puis il se passera la face interne du pouce gauche sur la face externe du pouce droit. »")],
 s="رِسَالَة, chapitre 6, p. 29-30. " + B, d=[
 ("« Puis il saisira avec la main la face interne de l'avant-bras à partir du pli du coude et glissera ainsi jusqu'au poignet. »", .7),
 ("La face interne, c'est l'intérieur du bras. Cette fois, la main revient vers le poignet.", .9),
 ("« Puis il se passera la face interne du pouce gauche sur la face externe du pouce droit. » La face externe, c'est le dessus.", 1.2)]),
dict(p=3, h="5. Le bras gauche, puis les paumes", g=[["avG", 0], ["paumes", 4]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ اليُسْرَى بِاليُمْنَى هَكَذَا", f="« Il fera les mêmes opérations pour la main gauche avec la main droite. »"),
 dict(t="pt", q=4, x="« Ayant atteint le poignet, il se frottera le creux de la main droite avec le creux de la main gauche jusqu'aux extrémités des doigts. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Cinquième geste : le bras gauche.", .5),
 ("ثُمَّ يَمْسَحُ اليُسْرَى بِاليُمْنَى هَكَذَا.", .8),
 ("« Il fera les mêmes opérations pour la main gauche avec la main droite. »", .7),
 ("On refait donc la même chose : le dessus jusqu'au coude, puis l'intérieur jusqu'au poignet.", 1.2),
 ("« Ayant atteint le poignet, il se frottera le creux de la main droite avec le creux de la main gauche jusqu'aux extrémités des doigts. »", .7),
 ("Le creux de la main, c'est la paume. Les extrémités des doigts, c'est le bout des doigts.", 1.0)]),
dict(p=3, h="C'est trop difficile ?", e=[
 dict(t="cit", q=1, a="كَيْفَ شَاءَ وَتَيَسَّرَ عَلَيْهِ<br>وَأَوْعَبَ المَسْحَ لَأَجْزَأَهُ", f="« … comme cela lui est le plus commode, pourvu que le frottement porte sur toutes les parties prescrites, cela serait valable et suffisant. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Tu trouves cela difficile à retenir ? Rassure-toi. Le livre permet aussi de passer la main gauche sur le bras droit, puis la main droite sur le bras gauche, comme on veut.", .5),
 ("كَيْفَ شَاءَ وَتَيَسَّرَ عَلَيْهِ وَأَوْعَبَ المَسْحَ لَأَجْزَأَهُ.", .8),
 ("« Comme cela lui est le plus commode, pourvu que le frottement porte sur toutes les parties prescrites, cela serait valable et suffisant. »", .7),
 ("Le plus commode, c'est le plus facile. Il y a donc une seule condition : ne rien oublier, des doigts jusqu'aux coudes.", .9)]),
dict(p=3, h="Pour combien de prières ?", e=[
 dict(t="pt", q=1, x="« Aucune des personnes ci-dessus énumérées ne peut faire deux prières avec un seul … »"),
 dict(t="pt", q=3, x="« sauf le malade qui ne peut toucher l'eau en raison d'un mal corporel persistant »"),
 dict(t="pt", q=5, x="Un autre avis : ce malade aussi le refait « pour chaque prière »")],
 s=C6, d=[
 ("Une question importante : peut-on faire deux prières de suite, sans refaire les gestes ?", .5),
 ("« Aucune des personnes ci-dessus énumérées ne peut faire deux prières avec un seul التَّيَمُّم. »", .7),
 ("Énumérées, c'est-à-dire celles que l'on a citées. On refait donc les gestes pour chaque prière.", .7),
 ("Il y a une exception : « sauf le malade qui ne peut toucher l'eau en raison d'un mal corporel persistant. »", .7),
 ("C'est un mal dans son corps, qui dure encore à la prière suivante.", .7),
 ("Le livre cite aussi un autre avis : même ce malade le refait « pour chaque prière. »", .9)]),
dict(p=3, h="Il remplace aussi le grand lavage", e=[
 dict(t="pt", q=1, x="Quand ils « ne trouvent pas d'eau pour la purification par lavage », ils font ces gestes « et pourront prier »"),
 dict(t="pt", q=3, x="« Mais, s'ils trouvent ensuite de l'eau, ils se purifieront par lavage et ne recommenceront pas les prières déjà faites. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Et ceux qui doivent faire le grand lavage de la leçon sept, après l'intimité ou après les règles ?", .5),
 ("Quand ils « ne trouvent pas d'eau pour la purification par lavage », ils font les mêmes gestes, « et pourront prier. »", .7),
 ("Et si l'eau arrive plus tard ? Le livre répond.", .5),
 ("« Mais, s'ils trouvent ensuite de l'eau, ils se purifieront par lavage et ne recommenceront pas les prières déjà faites. »", .9)]),
dict(p=3, h="Qui doit recommencer sa prière ?", e=[
 dict(t="pt", q=1, x="« le malade qui n'aura trouvé personne pour lui donner de l'eau »"),
 dict(t="pt", q=2, x="« celui qui a été retenu par la crainte des bêtes fauves et autres »"),
 dict(t="pt", q=3, x="« le voyageur qui craignait de ne pas arriver à l'eau en temps voulu, tout en espérant y arriver à temps »"),
 dict(t="pt", q=4, x="« Seuls ceux-là sont tenus de recommencer la prière. »")],
 s="رِسَالَة, chapitre 6, p. 29. " + B, d=[
 ("Parfois, on a déjà prié sans eau, et on trouve de l'eau avant la fin du temps de la prière. Trois personnes recommencent alors leur prière.", .5),
 ("« Le malade qui n'aura trouvé personne pour lui donner de l'eau. »", .6),
 ("« Celui qui a été retenu par la crainte des bêtes fauves et autres. »", .6),
 ("Et « le voyageur qui craignait de ne pas arriver à l'eau en temps voulu, tout en espérant y arriver à temps. »", .6),
 ("« Seuls ceux-là sont tenus de recommencer la prière. » Les autres n'ont rien à refaire.", .9)]),

dict(p=4, h="Une facilité pour les pieds", e=[
 dict(t="mot", q=0, a="الخُفّ", f="une chaussure en cuir, qui couvre le pied et les chevilles"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 7. Définition donnée par la chaîne", d=[
 ("Quatrième partie : les chaussures. Voici un nouveau mot : الخُفّ. C'est une chaussure en cuir, qui couvre le pied et les chevilles.", .8),
 ("Écoute, puis répète : الخُفّ.", 3.0),
 ("Pendant l'ablution, on peut passer ses mains mouillées dessus, au lieu de laver ses pieds. Au chapitre quarante, le livre dit que c'est « une tolérance et un allègement. » C'est-à-dire une facilité.", .9)]),
dict(p=4, h="À quelle condition ?", e=[
 dict(t="cit", q=1, a="فِي الحَضَرِ وَالسَّفَرِ مَا لَمْ يَنْزِعْهُمَا", f="« Le fidèle peut passer la main sur ses chaussures pour les humecter » … « à la condition qu'il ne se soit pas [préalablement] déchaussé »"),
 dict(t="pt", q=4, x="« quand il se sera chaussé après s'être lavé les pieds au cours d'ablutions rendant la prière valable »")],
 s=C7, d=[
 ("Voici ce que dit le livre.", .5),
 ("فِي الحَضَرِ وَالسَّفَرِ مَا لَمْ يَنْزِعْهُمَا.", .8),
 ("« Le fidèle peut passer la main sur ses chaussures pour les humecter », chez lui comme en voyage, « à la condition qu'il ne se soit pas déchaussé. »", .7),
 ("Humecter, c'est mouiller un peu. Et se déchausser, c'est enlever ses chaussures.", .7),
 ("Il peut le faire « quand il se sera chaussé après s'être lavé les pieds au cours d'ablutions rendant la prière valable. »", .7),
 ("En mots simples : il a fait une ablution complète, il a lavé ses pieds, puis il a mis ses chaussures. Et il ne les a pas enlevées depuis.", .9)]),
dict(p=4, h="Le geste, avec les mains mouillées", g=[["khuffD", 0], ["khuffG", 3]], e=[
 dict(t="pt", q=1, x="« … sa main droite sur la partie supérieure de la chaussure, à partir de l'extrémité des orteils. Il placera sa main gauche par-dessous et fera ainsi glisser les mains jusqu'aux chevilles »"),
 dict(t="pt", q=3, x="« Il fera de même pour la chaussure du pied gauche en mettant sa main gauche par-dessus et sa main droite par-dessous. »")],
 s=C7, d=[
 ("Voici le geste. On commence par le pied droit.", .5),
 ("« Le fidèle mettra sa main droite sur la partie supérieure de la chaussure, à partir de l'extrémité des orteils. Il placera sa main gauche par-dessous et fera ainsi glisser les mains jusqu'aux chevilles. »", .8),
 ("La partie supérieure, c'est le dessus. Les orteils, ce sont les doigts de pied.", .8),
 ("« Il fera de même pour la chaussure du pied gauche en mettant sa main gauche par-dessus et sa main droite par-dessous. »", 1.6)]),
dict(p=4, h="Une chaussure propre", e=[
 dict(t="pt", q=0, x="« … il ne passera pas la main sur la terre qui pourrait se trouver sous sa chaussure, ou sur le crottin d'une bête de somme. Il devra au préalable enlever cela en frottant ou en le lavant. »"),
 dict(t="pt", q=2, x="Un autre avis pour le dessous : « en commençant aux chevilles pour aboutir aux extrémités des orteils »")],
 s="رِسَالَة, chapitre 7, p. 30-31. " + B, d=[
 ("« Il ne passera pas la main sur la terre qui pourrait se trouver sous sa chaussure, ou sur le crottin d'une bête de somme. Il devra au préalable enlever cela en frottant ou en le lavant. »", .7),
 ("Le crottin, c'est la saleté d'un animal, comme l'âne ou le cheval. On nettoie donc la chaussure avant.", .7),
 ("Pour le dessous, le livre cite aussi un autre avis : on le fait « en commençant aux chevilles pour aboutir aux extrémités des orteils. »", .7),
 ("Attention, le livre parle ici de cette chaussure précise. Pour tes chaussures de tous les jours, pose la question à un imam.", .9)]),

dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["sol", 1, 0, "Les mains au sol"], ["secouer", 2, 0, "Secouer un peu"], ["visageS", 3, 0, "Le visage"], ["sol", 4, 0, "Les mains au sol"], ["avDos", 5, 0, "Bras droit"], ["avG", 6, 0, "Bras gauche"], ["paumes", 7, 0, "Les paumes"]])],
 s="رِسَالَة, chapitre 6, p. 29-30. Visage et mains : dessins de la chaîne", d=[
 ("Cinquième partie. Reprenons les gestes sans eau, dans l'ordre.", .8),
 ("Je pose mes mains sur la terre.", 1.4), ("Je les secoue un peu.", 1.4), ("Je les passe sur tout mon visage.", 1.6),
 ("Je pose à nouveau mes mains sur la terre.", 1.4), ("Le bras droit, jusqu'au coude.", 1.6), ("Le bras gauche, jusqu'au coude.", 1.6), ("Et je frotte mes deux paumes.", 1.8)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot التَّيَمُّم ?", y="Se purifier avec la terre, sans eau"),
 dict(t="qu", q=3, r=4, x="Combien de fois pose-t-on les mains sur la terre ?", y="Deux fois"),
 dict(t="qu", q=5, r=6, x="Quelles parties du corps essuie-t-on ?", y="Le visage, puis les bras jusqu'aux coudes")],
 s="Réponses : رِسَالَة, chapitre 6, p. 29-30", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Que veut dire le mot التَّيَمُّم ?", 4.0), ("Se purifier avec la terre, sans eau.", .8),
 ("Deuxième question. Combien de fois pose-t-on les mains sur la terre ?", 4.0), ("Deux fois.", .8),
 ("Troisième question. Quelles parties du corps essuie-t-on ?", 4.0), ("Le visage, puis les bras, jusqu'aux coudes.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Revoir les gestes, avec les dessins"),
 dict(t="pt", q=2, x="Retenir le mot التَّيَمُّم"),
 dict(t="suite", q=3, n="Leçon 9", x="Chapitre 8 : les cinq prières et leurs heures")],
 s="رِسَالَة, chapitres 6 et 8, p. 29-31. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Regarde encore une fois les gestes, avec les dessins.", .5),
 ("Et retiens le mot التَّيَمُّم.", .6),
 ("Dans la leçon neuf, nous verrons les cinq prières, et leurs heures.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 6**
> التَّيَمُّمُ يَجِبُ لِعَدَمِ المَاءِ فِي السَّفَرِ إِذَا يَئِسَ أَنْ يَجِدَهُ فِي الوَقْتِ
> مِنْ تُرَابٍ أَوْ رَمْلٍ أَوْ حِجَارَةٍ أَوْ سَبَخَةٍ
> يَضْرِبُ بِيَدَيْهِ الأَرْضَ
> ثُمَّ يَمْسَحُ بِهِمَا وَجْهَهُ كُلَّهُ مَسْحًا
> ثُمَّ يَضْرِبُ بِيَدَيْهِ الأَرْضَ فَيَمْسَحُ يُمْنَاهُ بِيُسْرَاهُ
> ثُمَّ يَمْسَحُ اليُسْرَى بِاليُمْنَى هَكَذَا
> كَيْفَ شَاءَ وَتَيَسَّرَ عَلَيْهِ وَأَوْعَبَ المَسْحَ لَأَجْزَأَهُ

**Risâla, chapitre 7**
> فِي الحَضَرِ وَالسَّفَرِ مَا لَمْ يَنْزِعْهُمَا

**Coran 5:6** (traduction Hamidullah)
> مَا يُرِيدُ اللَّهُ لِيَجْعَلَ عَلَيْكُم مِّنْ حَرَجٍ وَلَٰكِن يُرِيدُ لِيُطَهِّرَكُمْ'''
RELECTEUR = '''- **À vérifier en priorité, car c'est de la pratique** : l'ordre des gestes et le sens des mains. Le découpage en cinq gestes est de nous ; l'ordre est celui du livre.
- « يَضْرِبُ » veut dire « frapper » ; la traduction du livre dit « poser les mains sur le sol ». La leçon suit la traduction. Convient-il ?
- La traduction inverse les mains au début (« sa main droite sur sa main gauche ») ; l'arabe dit que la gauche essuie la droite, et la suite de la traduction aussi. La leçon suit l'arabe.
- **Règle du propriétaire** : les mots exacts du livre d'abord, l'explication simple ensuite.
- L'intention vient du chapitre 1 : le chapitre 6 ne la répète pas. Est-elle bien placée ?
- Le malade et les deux prières : la leçon donne le premier avis du livre, puis signale l'autre. Le livre précise « un malade résidant » (مُقِيم) ; il donne aussi une parole de Mâlik sur les prières oubliées. La leçon ne dit pas ces deux points.
- Le livre dit aussi qu'après les règles, les époux attendent l'eau avant l'intimité (p. 30). La leçon ne le dit pas. Faut-il l'ajouter ?
- La définition du الخُفّ (chaussure en cuir couvrant les chevilles) n'est pas dans le chapitre : elle est de nous. Est-elle juste ? La leçon renvoie à un imam pour les chaussures d'aujourd'hui.
- Le verset 5:6 est cité en français seulement : en arabe, il est long, et nous ne coupons jamais une récitation.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
