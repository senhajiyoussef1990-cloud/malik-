# Leçon 7. Tout vient du livre, avec la page. Choix du propriétaire : causes dites clairement et avec pudeur ; pieds au début ou à la fin, comme dans le livre. Dessins : cours/dessins.js.
NUMERO, TITRE = 7, "Le grand lavage"
PLAN = ["Rappel", "Qu'est-ce que c'est ?", "Quand ?", "Les gestes", "Pratique et révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C5 = "رِسَالَة, chapitre 5, p. 28. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la septième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("Bienvenue dans cette septième leçon. Comme d'habitude, nous irons doucement.", .8)]),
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
 dict(t="cit", q=1, a="أَمَّا الطُّهْرُ فَهُوَ مِنَ الجَنَابَةِ<br>وَمِنَ الحَيْضَةِ وَالنِّفَاسِ سَوَاءً", f="« Ces trois causes la rendent également obligatoire. »")],
 s=C5, d=[
 ("Troisième partie. Quand doit-on faire ce lavage ? Le livre donne trois causes.", .5),
 ("أَمَّا الطُّهْرُ فَهُوَ مِنَ الجَنَابَةِ وَمِنَ الحَيْضَةِ وَالنِّفَاسِ سَوَاءً.", .8),
 ("« Ces trois causes la rendent également obligatoire. » Voyons-les une par une.", .9)]),
dict(p=3, h="Première cause : après l'intimité", e=[
 dict(t="lig", q=0, a="الجَنَابَة", f="Après l'intimité", s="Entre un mari et sa femme"),
 dict(t="pt", q=1, x="Après une relation intime, même si aucun liquide n'est sorti"),
 dict(t="pt", q=2, x="Quand un liquide jaillit au moment du plaisir, éveillé ou endormi"),
 dict(t="pt", q=3, x="Pour l'homme comme pour la femme")],
 s="رِسَالَة, chapitre 2, p. 22-23. " + B, d=[
 ("La première s'appelle الجَنَابَة. C'est l'état où l'on est après l'intimité entre un mari et sa femme.", .7),
 ("Après une relation intime, on fait le grand lavage, même si aucun liquide n'est sorti.", .7),
 ("On le fait aussi quand un liquide jaillit du corps, au moment du plaisir. Cela peut arriver éveillé, ou pendant le sommeil.", .7),
 ("La règle est la même pour l'homme et pour la femme.", .9)]),
dict(p=3, h="Deuxième cause : après les règles", e=[
 dict(t="lig", q=0, a="الحَيْضَة", f="Après les règles", s="La femme se lave quand elles sont finies"),
 dict(t="pt", q=2, x="Deux signes de la fin : un liquide blanc, ou plus aucun sang"),
 dict(t="pt", q=4, x="Le sang revient : elle arrête de prier, puis se lave à nouveau"),
 dict(t="pt", q=5, x="Le sang ne s'arrête pas : elle attend quinze jours, puis se lave")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("La deuxième, الحَيْضَة, ce sont les règles de la femme. Quand elles sont finies, elle fait le grand lavage.", .7),
 ("Comment sait-elle que c'est fini ? Le livre donne deux signes.", .5),
 ("Elle voit un liquide blanc. Ou bien, il n'y a plus rien : c'est sec.", .7),
 ("Dès qu'elle voit l'un de ces signes, elle se lave. Même si les règles n'ont duré qu'un jour ou deux.", .7),
 ("Et si le sang revient ? Elle arrête de prier. Quand il s'arrête, elle se lave à nouveau, et elle prie.", .7),
 ("Et s'il ne s'arrête pas ? Elle attend quinze jours. Ensuite, elle se lave, et elle prie.", .9)]),
dict(p=3, h="Troisième cause : après un accouchement", e=[
 dict(t="lig", q=0, a="النِّفَاس", f="Après un accouchement", s="Quand le sang s'est arrêté"),
 dict(t="pt", q=1, x="Même très peu de temps après la naissance"),
 dict(t="pt", q=2, x="Le sang continue : elle attend soixante jours, puis se lave")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("La troisième, النِّفَاس, c'est le sang qui vient après un accouchement. Quand il s'arrête, on se lave aussi.", .7),
 ("Même s'il s'arrête très peu de temps après la naissance, la femme se lave, et elle prie.", .7),
 ("Et s'il continue ? Elle attend soixante jours. Ensuite, elle se lave, et elle prie.", .9)]),
dict(p=3, h="Pour celui qui vient de se convertir", e=[
 dict(t="cit", q=1, a="وَالغُسْلُ عَلَى مَنْ أَسْلَمَ فَرِيضَةٌ", f="« Pour le nouveau converti à l'islam, le lavage est d'obligation divine. »")],
 s="رِسَالَة, chapitre 40, p. 120. " + B, d=[
 ("Et si tu viens de te convertir ? Le livre parle aussi de toi, au chapitre quarante.", .5),
 ("وَالغُسْلُ عَلَى مَنْ أَسْلَمَ فَرِيضَةٌ.", .8),
 ("« Pour le nouveau converti à l'islam, le lavage est d'obligation divine. »", .7),
 ("En mots simples : celui qui entre dans l'islam fait ce grand lavage.", .9)]),
dict(p=3, h="D'autres moments", e=[
 dict(t="pt", q=1, x="Pour la prière du vendredi (chapitre 15, p. 47)"),
 dict(t="pt", q=2, x="Pour les deux fêtes : recommandé, « mais il n'est pas de rigueur » (chapitre 17, p. 49)")],
 s="رِسَالَة. " + B, d=[
 ("On se lave aussi pour de belles occasions.", .4),
 ("Le livre le demande pour la prière du vendredi.", .5),
 ("Et il le recommande pour les deux grandes fêtes, « mais il n'est pas de rigueur. » C'est-à-dire qu'il n'est pas obligatoire.", .9)]),

dict(p=4, h="1. Se préparer", e=[
 dict(t="pt", q=1, x="L'intention, dans le cœur"),
 dict(t="pt", q=2, x="Laver les parties intimes, et ce qui est sale sur le corps")],
 s="رِسَالَة, chapitre 1, p. 20, et chapitre 5, p. 28. " + B, d=[
 ("Quatrième partie : les gestes. Il y a sept étapes.", .5),
 ("Avant tout, il y a l'intention, dans le cœur. Tu l'as appris dans la leçon cinq : aucun acte ne vaut sans elle.", .6),
 ("Première étape. On lave ses parties intimes, et tout ce qui est sale sur le corps.", .9)]),
dict(p=4, h="2. Faire l'ablution", e=[
 dict(t="geste", q=1, a="ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ", f="On fait l'ablution, comme pour la prière."),
 dict(t="pt", q=3, x="Les pieds : maintenant, ou à la toute fin")],
 g=[["mains", 0], ["visage", 2], ["piedD", 3]],
 s=C5, d=[
 ("Deuxième étape : l'ablution.", .5),
 ("ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ.", .8),
 ("On fait l'ablution comme pour la prière. Ce sont les gestes de la leçon six.", .7),
 ("Pour les pieds, le livre te laisse le choix. Tu peux les laver maintenant, ou les garder pour la toute fin.", 1.2)]),
dict(p=4, h="3. Les racines des cheveux", g=[["teteDoigts", 0]], e=[
 dict(t="geste", q=1, a="فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ", f="On passe les doigts mouillés à la racine des cheveux.")],
 s=C5, d=[
 ("Troisième étape : les cheveux.", .5),
 ("فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ.", .8),
 ("On plonge ses deux mains dans l'eau, puis on les ressort. Avec les doigts mouillés, on frotte la racine des cheveux. La racine, c'est l'endroit où le cheveu sort de la peau.", 1.2)]),
dict(p=4, h="4. L'eau sur la tête", g=[["teteEau", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ", f="On verse de l'eau sur la tête, trois fois, en la lavant."),
 dict(t="pt", q=3, x="Pour la femme : « Elle n'est pas obligée de défaire ses tresses »")],
 s=C5, d=[
 ("Quatrième étape : la tête.", .5),
 ("ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ.", .8),
 ("On prend de l'eau avec ses deux mains, et on la verse sur la tête. Trois fois, en lavant la tête.", .7),
 ("La femme fait la même chose. Elle rassemble ses cheveux, pour que l'eau arrive jusqu'à la peau. « Elle n'est pas obligée de défaire ses tresses. »", 1.0)]),
dict(p=4, h="5. Le corps", g=[["coteD", 0], ["coteG", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ<br>ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ", f="On fait couler l'eau sur le côté droit, puis sur le côté gauche.")],
 s=C5, d=[
 ("Cinquième étape : le corps. On commence par la droite.", .5),
 ("ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ.", .8),
 ("On fait couler l'eau sur tout le côté droit.", 1.4),
 ("Puis on fait couler l'eau sur tout le côté gauche.", 1.6)]),
dict(p=4, h="6. Frotter", g=[["corps", 0]], e=[
 dict(t="geste", q=1, a="وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ", f="On frotte avec les deux mains, juste après avoir versé l'eau, sur tout le corps.")],
 s=C5, d=[
 ("Sixième étape : frotter.", .5),
 ("وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ.", .8),
 ("Juste après avoir versé l'eau, on frotte avec ses deux mains, sur tout le corps.", .6),
 ("Tu n'es pas sûr que l'eau a touché un endroit ? Tu le mouilles, et tu le frottes à nouveau.", 1.0)]),
dict(p=4, h="7. Les endroits cachés", g=[["plis1", 1], ["plis2", 2], ["plis3", 3], ["plis4", 4], ["plis5", 5]], e=[
 dict(t="pt", q=1, x="Le nombril"), dict(t="pt", q=2, x="Sous le menton, et dans la barbe"), dict(t="pt", q=3, x="Les aisselles"),
 dict(t="pt", q=4, x="Sous les genoux"), dict(t="pt", q=5, x="Le dessous des pieds")],
 s=C5, d=[
 ("Septième étape. L'eau n'arrive pas toujours partout. Le livre cite donc des endroits à ne pas oublier.", .5),
 ("Le nombril, au milieu du ventre.", .6), ("Le dessous du menton. Et l'homme passe ses doigts dans sa barbe.", .6), ("Les aisselles, sous les bras.", .6),
 ("Le dessous des genoux.", .6), ("Et le dessous des pieds.", .6),
 ("Il cite aussi les plis du corps, en haut des cuisses. Et si tu n'as pas encore lavé tes pieds, c'est maintenant.", .9)]),
dict(p=4, h="Et l'ablution ?", e=[
 dict(t="pt", q=1, x="Le grand lavage sans l'ablution : « cela est valable et suffisant »"),
 dict(t="pt", q=2, x="Mais il est préférable de faire aussi l'ablution")],
 s=C5, d=[
 ("Et si l'on fait seulement le grand lavage, sans faire l'ablution ?", .5),
 ("Le livre répond : « cela est valable et suffisant. »", .6),
 ("Mais il est préférable de faire aussi l'ablution, comme je viens de te le montrer.", .9)]),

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
> وَالغُسْلُ عَلَى مَنْ أَسْلَمَ فَرِيضَةٌ'''
RELECTEUR = '''- **À vérifier en priorité, car c'est de la pratique** : l'ordre des étapes. Le découpage en sept étapes est de nous ; l'ordre est celui du livre.
- Les causes sont dites clairement et avec pudeur, à la demande du propriétaire de la chaîne : « une relation intime », « un liquide jaillit au moment du plaisir » (p. 22-23). Est-ce assez clair pour un adulte converti ?
- Les règles : le livre dit que la femme se lave dès le signe de la fin, « après un jour, deux jours ou une heure ». La leçon dit « un jour ou deux ». La durée de quinze jours, puis de soixante jours après un accouchement, est celle du livre. Faut-il parler de la durée habituelle de chaque femme, que donnent d'autres livres ?
- Le livre cite aussi la fin du sang hors règles (اسْتِحَاضَة) ; la note 4 dit que ce point est discuté. La leçon ne le dit pas. Convient-il ?
- Une règle du livre n'est pas dite, par pudeur : l'homme évite de se toucher le sexe avec la paume pendant le lavage, sinon il refait l'ablution (p. 28). Faut-il l'ajouter ?
- Le lavage du vendredi : le chapitre 15 le dit obligatoire (وَاجِب), le chapitre 40 le dit traditionnel (سُنَّة). La leçon dit seulement que le livre le demande. Convient-il ?
- Le nouveau converti : le livre donne pour raison qu'il est en état de جَنَابَة. La leçon ne donne pas cette raison. Faut-il la dire ?
- L'intention vient du chapitre 1 : le chapitre 5 ne la répète pas. Est-elle bien placée ?
- Les dessins : la silhouette des côtés droit et gauche est vue de dos. La partie dorée est-elle juste ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
