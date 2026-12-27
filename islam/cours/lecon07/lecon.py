# Leçon 7. Tout vient du livre, avec la page. Choix du propriétaire : causes dites clairement et avec pudeur ; pieds au début ou à la fin, comme dans le livre. Dessins : cours/dessins.js.
NUMERO, TITRE = 7, "Le grand lavage"
PLAN = ["Rappel", "Qu'est-ce que c'est ?", "Quand ?", "Les gestes", "Pratique et révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C5 = "رِسَالَة, chapitre 5, p. 28. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la septième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue dans cette septième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 7", x="Le grand lavage", s="Lecture guidée de la رِسَالَة, chapitre 5")], d=[
 ("Dans la leçon six, tu as appris l'ablution. On y lave certaines parties du corps.", .5),
 ("Aujourd'hui, tu vas apprendre un autre lavage. Cette fois, on lave tout le corps.", .9)]),

dict(p=1, h="Rappel de la leçon 6", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الوُضُوء ?", y="L'ablution"),
 dict(t="qu", q=3, r=4, x="Quel est le premier geste des ablutions ?", y="Se laver les mains, trois fois")],
 s="رِسَالَة, chapitre 4, p. 26", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot الوُضُوء ?", 4.0), ("L'ablution.", .8),
 ("Et quel est le premier geste des ablutions ?", 4.0), ("Se laver les mains, trois fois.", .9)]),

dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="الغُسْل", f="le grand lavage"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 5", d=[
 ("Le mot de cette leçon est الغُسْل. C'est le grand lavage : on lave tout son corps avec de l'eau, pour pouvoir prier.", .8),
 ("Écoute, puis répète : الغُسْل.", 3.0), ("Encore une fois : الغُسْل.", 3.0)]),

dict(p=3, h="Quand est-il obligatoire ?", e=[
 dict(t="cit", q=1, a="أَمَّا الطُّهْرُ فَهُوَ مِنَ الجَنَابَةِ<br>وَمِنَ الحَيْضَةِ وَالنِّفَاسِ سَوَاءً", f="« … elle est nécessitée par la souillure majeure, par les menstrues et par les lochies. Ces trois causes la rendent également obligatoire. »")],
 s=C5, d=[
 ("Troisième partie. Quand faut-il faire ce lavage ? Je te lis les mots du livre, puis je te les explique.", .5),
 ("أَمَّا الطُّهْرُ فَهُوَ مِنَ الجَنَابَةِ وَمِنَ الحَيْضَةِ وَالنِّفَاسِ سَوَاءً.", .8),
 ("« Quant à la purification par lavage, elle est nécessitée par la souillure majeure, par les menstrues et par les lochies. Ces trois causes la rendent également obligatoire. »", .7),
 ("Ces mots sont difficiles. Voyons les trois causes, une par une.", .9)]),
dict(p=3, h="Première cause : la souillure majeure", e=[
 dict(t="lig", q=0, a="الجَنَابَة", f="« la souillure majeure »", s="Après l'intimité entre un mari et sa femme"),
 dict(t="pt", q=1, x="Après une relation intime, même si aucun liquide n'est sorti"),
 dict(t="pt", q=2, x="« un liquide jaillissant qui sort au moment de la jouissance majeure »"),
 dict(t="pt", q=4, x="« pendant le sommeil ou à l'état de veille, tant par l'homme que par la femme »")],
 s="رِسَالَة, chapitre 2, p. 22-23. " + B, d=[
 ("La première s'appelle الجَنَابَة. Le livre dit : « la souillure majeure. » C'est l'état où l'on est après l'intimité entre un mari et sa femme.", .7),
 ("Après une relation intime, on fait le grand lavage, même si aucun liquide n'est sorti.", .7),
 ("On le fait aussi après la sortie d'« un liquide jaillissant qui sort au moment de la jouissance majeure. »", .6),
 ("La jouissance majeure, c'est le moment du plus grand plaisir.", .7),
 ("Cela vaut « pendant le sommeil ou à l'état de veille, tant par l'homme que par la femme. »", .6),
 ("L'état de veille, c'est quand on est éveillé.", .9)]),
dict(p=3, h="Deuxième cause : les règles", e=[
 dict(t="lig", q=0, a="الحَيْضَة", f="« les menstrues »", s="Les règles de la femme"),
 dict(t="pt", q=2, x="« Quand la femme voit le liquide blanchâtre dont l'écoulement marque la fin des menstrues et, de même, quand elle constate la siccité »"),
 dict(t="pt", q=4, x="« elle doit aussitôt procéder à la purification par lavage »")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("La deuxième, الحَيْضَة, ce sont « les menstrues. » C'est-à-dire les règles de la femme.", .7),
 ("Comment sait-elle que c'est fini ? Le livre donne deux signes.", .5),
 ("« Quand la femme voit le liquide blanchâtre dont l'écoulement marque la fin des menstrues et, de même, quand elle constate la siccité. »", .7),
 ("Blanchâtre, c'est presque blanc. Et la siccité, c'est quand il n'y a plus rien, quand c'est sec.", .7),
 ("Alors, « elle doit aussitôt procéder à la purification par lavage, qu'elle ait fait ces constatations après un jour, deux jours ou une heure. »", .7),
 ("Donc, dès qu'elle voit l'un de ces deux signes, elle se lave.", .9)]),
dict(p=3, h="Et si le sang revient ?", e=[
 dict(t="pt", q=1, x="« elle devra s'abstenir de prier. Quand cet écoulement aura cessé, elle procédera au lavage et priera. »"),
 dict(t="pt", q=3, x="« Si l'écoulement sanguin persiste, la femme devra attendre quinze jours »"),
 dict(t="pt", q=5, x="« elle procédera alors à la purification par lavage, jeûnera, priera »")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("Et si le sang revient ?", .5),
 ("« Elle devra s'abstenir de prier. Quand cet écoulement aura cessé, elle procédera au lavage et priera. »", .7),
 ("S'abstenir de prier, c'est ne pas prier.", .7),
 ("« Si l'écoulement sanguin persiste, la femme devra attendre quinze jours. »", .6),
 ("Persister, c'est continuer.", .6),
 ("Après ces quinze jours, « elle procédera alors à la purification par lavage, jeûnera, priera. »", .9)]),
dict(p=3, h="Troisième cause : après un accouchement", e=[
 dict(t="lig", q=0, a="النِّفَاس", f="« les lochies »", s="Le sang qui vient après un accouchement"),
 dict(t="pt", q=1, x="« … même très peu après ce dernier, la femme procédera à sa purification par lavage et fera la prière. »"),
 dict(t="pt", q=3, x="« si cet écoulement sanguin persiste, elle attendra soixante jours, puis procédera à la purification par lavage »")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("La troisième, النِّفَاس, ce sont « les lochies. » C'est le sang qui vient après un accouchement.", .7),
 ("« Quand l'écoulement sanguin consécutif à l'accouchement a cessé, même très peu après ce dernier, la femme procédera à sa purification par lavage et fera la prière. »", .7),
 ("Donc, dès que ce sang s'arrête, elle se lave, et elle prie.", .7),
 ("« Si cet écoulement sanguin persiste, elle attendra soixante jours, puis procédera à la purification par lavage. »", .9)]),
dict(p=3, h="Pour celui qui vient de se convertir", e=[
 dict(t="cit", q=1, a="وَالغُسْلُ عَلَى مَنْ أَسْلَمَ فَرِيضَةٌ", f="« Pour le nouveau converti à l'islam, le lavage est d'obligation divine. »")],
 s="رِسَالَة, chapitre 40, p. 120. " + B, d=[
 ("Et si tu viens de te convertir ? Le livre parle aussi de toi, au chapitre quarante.", .5),
 ("وَالغُسْلُ عَلَى مَنْ أَسْلَمَ فَرِيضَةٌ.", .8),
 ("« Pour le nouveau converti à l'islam, le lavage est d'obligation divine. »", .7),
 ("En mots simples : celui qui entre dans l'islam fait ce grand lavage.", .9)]),
dict(p=3, h="D'autres moments", e=[
 dict(t="pt", q=1, x="Pour la prière du vendredi : « Le lavage est obligatoire pour cette prière. » (chapitre 15, p. 47)"),
 dict(t="pt", q=2, x="Au chapitre 40, p. 120, ce même lavage est une sunna"),
 dict(t="pt", q=4, x="« Le lavage est recommandé pour les deux fêtes, mais il n'est pas de rigueur » (chapitre 17, p. 49)")],
 s="رِسَالَة. Chapitre 40, texte arabe : سُنَّة. La traduction Bercher écrit : « pratique traditionnelle »", d=[
 ("On se lave aussi à d'autres moments.", .4),
 ("Pour la prière du vendredi, le livre dit : « Le lavage est obligatoire pour cette prière. »", .6),
 ("Au chapitre quarante, il dit que ce même lavage est une سُنَّة.", .6),
 ("C'est-à-dire qu'il vient de l'exemple du Prophète.", .7),
 ("Et « le lavage est recommandé pour les deux fêtes, mais il n'est pas de rigueur. » C'est-à-dire qu'il n'est pas obligatoire.", .9)]),

dict(p=4, h="1. Se préparer", e=[
 dict(t="pt", q=1, x="« aucune parole et aucun acte ne valent que par l'intention » (chapitre 1)"),
 dict(t="pt", q=3, x="« … laver les souillures de ses parties sexuelles ou de son corps »")],
 s="رِسَالَة, chapitre 1, p. 20, et chapitre 5, p. 28. " + B, d=[
 ("Quatrième partie : les gestes. Il y a sept étapes.", .5),
 ("Avant tout, il y a l'intention, dans le cœur. Le premier chapitre dit qu'« aucune parole et aucun acte ne valent que par l'intention. »", .6),
 ("Première étape. Écoute les mots du livre.", .5),
 ("« Laver les souillures de ses parties sexuelles ou de son corps. »", .6),
 ("Une souillure, c'est une saleté. On lave donc d'abord ce qui est sale.", .9)]),
dict(p=4, h="2. Faire l'ablution", e=[
 dict(t="geste", q=1, a="ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ", f="« Il fera ensuite l'ablution prescrite pour la prière. »"),
 dict(t="pt", q=4, x="« S'il le veut, il se lavera d'abord les pieds ou bien il ne le fera qu'à la fin de la purification par lavage. »")],
 g=[["mains", 0], ["visage", 2], ["piedD", 4]],
 s=C5, d=[
 ("Deuxième étape : l'ablution.", .5),
 ("ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ.", .8),
 ("« Il fera ensuite l'ablution prescrite pour la prière. »", .6),
 ("Prescrite, c'est-à-dire demandée. Ce sont les gestes de la leçon six.", .7),
 ("« S'il le veut, il se lavera d'abord les pieds ou bien il ne le fera qu'à la fin de la purification par lavage. »", .6),
 ("Pour les pieds, tu as donc le choix : maintenant, ou à la fin.", 1.0)]),
dict(p=4, h="3. La racine des cheveux", g=[["teteDoigts", 0]], e=[
 dict(t="geste", q=1, a="فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ", f="« Puis il plongera les deux mains dans le récipient et les retirera sans puiser de liquide ; puis il se les passera [sur le crâne] à la racine des cheveux. »")],
 s=C5, d=[
 ("Troisième étape : les cheveux.", .5),
 ("فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ.", .8),
 ("« Puis il plongera les deux mains dans le récipient et les retirera sans puiser de liquide ; puis il se les passera à la racine des cheveux. »", .7),
 ("Sans puiser, c'est-à-dire sans prendre d'eau : ses mains sont seulement mouillées.", .6),
 ("La racine, c'est l'endroit où le cheveu sort de la peau.", 1.2)]),
dict(p=4, h="4. L'eau sur la tête", g=[["teteEau", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ", f="« Puis il puisera l'eau avec les mains [et se la versera] sur la tête à trois reprises et en se la lavant. »")],
 s=C5, d=[
 ("Quatrième étape : la tête.", .5),
 ("ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ.", .8),
 ("« Puis il puisera l'eau avec les mains et se la versera sur la tête à trois reprises et en se la lavant. »", .7),
 ("À trois reprises, c'est-à-dire trois fois.", 1.0)]),
dict(p=4, h="4. Et pour la femme ?", g=[["teteEau", 0]], e=[
 dict(t="pt", q=0, x="« La femme fera la même chose, mais en rassemblant et en nouant ses cheveux pour que l'eau pénètre jusqu'à la peau. »"),
 dict(t="pt", q=2, x="« Elle n'est pas obligée de défaire ses tresses pour cela. »")],
 s=C5, d=[
 ("« La femme fera la même chose, mais en rassemblant et en nouant ses cheveux pour que l'eau pénètre jusqu'à la peau. »", .7),
 ("Nouer ses cheveux, c'est les attacher.", .6),
 ("« Elle n'est pas obligée de défaire ses tresses pour cela. »", 1.0)]),
dict(p=4, h="5. Le corps", g=[["coteD", 0], ["coteG", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ<br>ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ", f="« … le fidèle fait couler l'eau sur son côté droit, puis sur son côté gauche »")],
 s=C5, d=[
 ("Cinquième étape : le corps.", .5),
 ("ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ.", .8),
 ("« Le fidèle fait couler l'eau sur son côté droit, puis sur son côté gauche. »", .8),
 ("D'abord tout le côté droit. Ensuite, tout le côté gauche.", 1.6)]),
dict(p=4, h="6. Frotter", g=[["corps", 0]], e=[
 dict(t="geste", q=1, a="وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ", f="« et immédiatement après, il se frotte avec les deux mains en veillant à ce que cette friction s'étende à tout le corps »"),
 dict(t="pt", q=4, x="En cas de doute : « il faudra les mouiller et les frotter à nouveau »")],
 s=C5, d=[
 ("Sixième étape : frotter.", .5),
 ("وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ.", .8),
 ("« Et immédiatement après, il se frotte avec les deux mains en veillant à ce que cette friction s'étende à tout le corps. »", .7),
 ("La friction, c'est le fait de frotter.", .7),
 ("« Pour les parties dont on doute que l'eau les ait atteintes, il faudra les mouiller et les frotter à nouveau. »", .6),
 ("Tu n'es pas sûr que l'eau a touché un endroit ? Tu recommences à cet endroit.", 1.0)]),
dict(p=4, h="7. Les endroits cachés", g=[["plis1", 1], ["plis2", 2], ["plis3", 4], ["plis4", 5], ["plis5", 6]], e=[
 dict(t="pt", q=1, x="« le creux de son nombril »"), dict(t="pt", q=2, x="« la partie inférieure du menton » et « la barbe »"), dict(t="pt", q=4, x="« les aisselles »"),
 dict(t="pt", q=5, x="« sous les genoux »"), dict(t="pt", q=6, x="« les parties inférieures des pieds »")],
 s=C5, d=[
 ("Septième étape. L'eau n'arrive pas toujours partout. Le livre cite donc des endroits à ne pas oublier.", .5),
 ("« Le fidèle ne négligera pas de laver et frotter le creux de son nombril. » C'est au milieu du ventre.", .6),
 ("Il lave « la partie inférieure du menton. » C'est-à-dire le dessous.", .6),
 ("« Il se passera les doigts dans la barbe. »", .6),
 ("Puis « dans les aisselles. » C'est sous les bras.", .6),
 ("« Sous les genoux. »", .6),
 ("Et « sur les parties inférieures des pieds. » C'est-à-dire le dessous des pieds.", .6),
 ("Il cite aussi les plis du corps, entre les fesses et en haut des cuisses. Et si tu n'as pas encore lavé tes pieds, c'est maintenant.", .9)]),
dict(p=4, h="Et l'ablution ?", e=[
 dict(t="pt", q=1, x="« Si le fidèle qui veut se purifier se borne à ce lavage sans faire l'ablution rituelle, cela est valable et suffisant. »"),
 dict(t="pt", q=3, x="« Mais, il est préférable pour lui de faire l'ablution »")],
 s=C5, d=[
 ("Et si l'on fait seulement le grand lavage, sans faire l'ablution ? Le livre répond.", .5),
 ("« Si le fidèle qui veut se purifier se borne à ce lavage sans faire l'ablution rituelle, cela est valable et suffisant. »", .7),
 ("Se borner à ce lavage, c'est faire seulement ce lavage.", .7),
 ("« Mais, il est préférable pour lui de faire l'ablution », comme je viens de te le montrer.", .9)]),

dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["mains", 2, 0, "L'ablution"], ["teteDoigts", 3, 0, "La racine"], ["teteEau", 4, 0, "La tête"], ["coteD", 5, 0, "Côté droit"], ["coteG", 5, 1.5, "Côté gauche"], ["corps", 6, 0, "Frotter"], ["plis5", 7, 0, "Endroits cachés"], ["pieds", 8, 0]])],
 s="رِسَالَة, chapitre 5, p. 28. Dessins d'après Healthicons, Font Awesome, Game-icons", d=[
 ("Cinquième partie : reprenons tout, dans l'ordre.", .8),
 ("D'abord, je lave ce qui est sale.", 1.0), ("Je fais l'ablution.", 1.6), ("Je frotte la racine des cheveux.", 1.6), ("Je verse l'eau sur la tête, trois fois.", 1.6),
 ("Le côté droit, puis le côté gauche.", 2.0), ("Je frotte tout le corps.", 1.6), ("Je n'oublie pas les endroits cachés.", 1.6), ("Et mes pieds, si je ne les ai pas encore lavés.", 1.8)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الغُسْل ?", y="Le grand lavage"),
 dict(t="qu", q=3, r=4, x="Combien de fois verse-t-on l'eau sur la tête ?", y="Trois fois"),
 dict(t="qu", q=5, r=6, x="Par quel côté du corps commence-t-on ?", y="Par le côté droit")],
 s="Réponses : رِسَالَة, chapitre 5, p. 28", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Que veut dire le mot الغُسْل ?", 4.0), ("Le grand lavage.", .8),
 ("Deuxième question. Combien de fois verse-t-on l'eau sur la tête ?", 4.0), ("Trois fois.", .8),
 ("Troisième question. Par quel côté du corps commence-t-on ?", 4.0), ("Par le côté droit.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Revoir les sept étapes, avec les dessins"),
 dict(t="pt", q=2, x="Retenir le mot الغُسْل"),
 dict(t="suite", q=3, n="Leçon 8", x="Chapitre 6 : que faire quand on n'a pas d'eau ?")],
 s="رِسَالَة, chapitres 5 et 6, p. 28-29. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Regarde encore une fois les sept étapes, avec les dessins.", .5),
 ("Et retiens le mot الغُسْل.", .6),
 ("Dans la leçon huit, nous verrons ce que l'on fait quand on n'a pas d'eau.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 5**
> أَمَّا الطُّهْرُ فَهُوَ مِنَ الجَنَابَةِ وَمِنَ الحَيْضَةِ وَالنِّفَاسِ سَوَاءً
> ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ
> فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ
> ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ
> ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ
> وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ

**Risâla, chapitre 40**
> وَالغُسْلُ عَلَى مَنْ أَسْلَمَ فَرِيضَةٌ
> وَغُسْلُ الجُمُعَةِ سُنَّةٌ'''
RELECTEUR = '''- **À vérifier en priorité, car c'est de la pratique** : l'ordre des étapes. Le découpage en sept étapes est de nous ; l'ordre est celui du livre.
- Les causes sont dites clairement et avec pudeur, à la demande du propriétaire de la chaîne : « une relation intime » est dit avec nos mots, car le livre emploie des mots plus crus ; le reste cite le livre (p. 22-23). Est-ce assez clair pour un adulte converti ?
- Les règles : le livre dit que la femme se lave dès le signe de la fin, « après un jour, deux jours ou une heure ». La leçon cite cette phrase. La durée de quinze jours, puis de soixante jours après un accouchement, est celle du livre. Faut-il parler de la durée habituelle de chaque femme, que donnent d'autres livres ?
- Le livre cite aussi la fin du sang hors règles (اسْتِحَاضَة) ; la note 4 dit que ce point est discuté. La leçon ne le dit pas. Convient-il ?
- Une règle du livre n'est pas dite, par pudeur : l'homme évite de se toucher le sexe avec la paume pendant le lavage, sinon il refait l'ablution (p. 28). Faut-il l'ajouter ?
- Le lavage du vendredi : le chapitre 15 le dit obligatoire (وَاجِب), le chapitre 40 le dit traditionnel (سُنَّة). La leçon cite les deux. Convient-il ?
- Le nouveau converti : le livre donne pour raison qu'il est en état de جَنَابَة. La leçon ne donne pas cette raison. Faut-il la dire ?
- L'intention vient du chapitre 1 : le chapitre 5 ne la répète pas. Est-elle bien placée ?
- Les dessins : la silhouette des côtés droit et gauche est vue de dos. La partie dorée est-elle juste ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
