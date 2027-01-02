# Leçon 8. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 8, "Le grand lavage"
PLAN = ["Rappel", "Quand ?", "Avec ou sans l'ablution", "Les gestes", "Pratique et révision"]
C5 = "رِسَالَة, chapitre 5, p. 28. " + B
T = debut(8, "huitième", "Le grand lavage", "chapitre 5", [
 "Dans la leçon sept, tu as appris l'ablution. On y lave certaines parties du corps.",
 "Aujourd'hui, tu vas apprendre un autre lavage. Cette fois, on lave tout le corps."]) + [
rappel(8, "رِسَالَة, chapitre 4, p. 26", [
 ("Que veut dire le mot الوُضُوء ?", "L'ablution", "Que veut dire le mot الوُضُوء ?", "L'ablution."),
 ("Quel est le premier geste des ablutions ?", "Se laver les mains, trois fois", "Et quel est le premier geste des ablutions ?", "Se laver les mains, trois fois.")]),
dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="الغُسْل", f="le grand lavage"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 5", d=[
 ("Le mot de cette leçon est الغُسْل. C'est le grand lavage : on lave tout son corps avec de l'eau, pour pouvoir prier.", .8),
 ("Écoute, puis répète : الغُسْل.", 3.0), ("Encore une fois : الغُسْل.", 3.0)]),
tb(2, "Trois causes", C5, [
 cit(1, "أَمَّا الطُّهْرُ فَهُوَ مِنَ الجَنَابَةِ<br>وَمِنَ الحَيْضَةِ وَالنِّفَاسِ سَوَاءً", None, "« … elle est nécessitée par la souillure majeure, par les menstrues et par les lochies. Ces trois causes la rendent également obligatoire. »")], [
 "Quand faut-il faire ce grand lavage ? Tu connais déjà les trois cas, depuis la leçon six.",
 "Après l'intimité, après les règles, et après un accouchement. À chaque fois, c'est obligatoire."]),
tb(2, "Leurs noms en arabe", C5, [
 lig(0, "الجَنَابَة", None, "« la souillure majeure »", "Après l'intimité entre un mari et sa femme"),
 lig(1, "الحَيْضَة", None, "« les menstrues »", "Les règles de la femme"),
 lig(2, "النِّفَاس", None, "« les lochies »", "Le sang qui vient après un accouchement")], [
 "L'état où l'on est après l'intimité s'appelle الجَنَابَة.",
 "Les règles de la femme, c'est الحَيْضَة.",
 "Et le sang qui vient après un accouchement, c'est النِّفَاس."]),
dict(p=3, h="Faut-il aussi l'ablution ?", e=[
 dict(t="pt", q=1, x="« Si le fidèle qui veut se purifier se borne à ce lavage sans faire l'ablution rituelle, cela est valable et suffisant. »"),
 dict(t="pt", q=2, x="« Mais, il est préférable pour lui de faire l'ablution »")],
 s=C5, d=[
 ("Troisième partie. Et si tu fais seulement le grand lavage, sans l'ablution ?", 0.6),
 ("C'est valable, et cela suffit.", 0.7),
 ("Mais il vaut mieux faire aussi l'ablution, comme je vais te le montrer.", 0.9)]),
dict(p=4, h="1. Se préparer", e=[
 dict(t="pt", q=2, x="« … laver les souillures de ses parties sexuelles ou de son corps »")],
 s="رِسَالَة, chapitre 5, p. 28. " + B, d=[
 ("Quatrième partie : les gestes. Il y a sept étapes.", 0.5),
 ("Avant tout, il y a l'intention, dans ton cœur. Tu l'as apprise dans la leçon cinq.", 0.6),
 ("Première étape : lave ce qui est sale, sur tes parties intimes, ou ailleurs sur ton corps.", 0.9)]),
dict(p=4, h="2. Faire l'ablution", e=[
 dict(t="geste", q=1, a="ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ", f="« Il fera ensuite l'ablution prescrite pour la prière. »"),
 dict(t="pt", q=2, x="« S'il le veut, il se lavera d'abord les pieds ou bien il ne le fera qu'à la fin de la purification par lavage. »")],
 g=[["mains", 0], ["visage", 1], ["piedD", 2]],
 s=C5, d=[
 ("Deuxième étape : l'ablution.", 0.5),
 ("Fais les gestes que tu as appris dans la leçon sept.", 0.7),
 ("Et les pieds ? Tu as le choix : tu les laves maintenant, ou à la fin.", 1)]),
dict(p=4, h="3. La racine des cheveux", g=[["teteDoigts", 0]], e=[
 dict(t="geste", q=0, a="فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ", f="« Puis il plongera les deux mains dans le récipient et les retirera sans puiser de liquide ; puis il se les passera [sur le crâne] à la racine des cheveux. »")],
 s=C5, d=[
 ("Troisième étape : les cheveux. Plonge tes deux mains dans l'eau, et retire-les sans prendre d'eau.", 0.6),
 ("Tes mains sont mouillées. Passe-les à la racine de tes cheveux, là où le cheveu sort de la peau.", 1.4)]),
dict(p=4, h="4. L'eau sur la tête", g=[["teteEau", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ", f="« Puis il puisera l'eau avec les mains [et se la versera] sur la tête à trois reprises et en se la lavant. »")],
 s=C5, d=[
 ("Quatrième étape : la tête. Prends de l'eau avec tes mains, verse-la sur ta tête, et lave-la.", 0.6),
 ("Fais-le trois fois.", 1.4)]),
dict(p=4, h="4. Et pour la femme ?", g=[["teteEau", 0]], e=[
 dict(t="pt", q=0, x="« La femme fera la même chose, mais en rassemblant et en nouant ses cheveux pour que l'eau pénètre jusqu'à la peau. »"),
 dict(t="pt", q=1, x="« Elle n'est pas obligée de défaire ses tresses pour cela. »")],
 s=C5, d=[
 ("La femme fait la même chose. Elle rassemble ses cheveux et elle les noue, pour que l'eau arrive jusqu'à la peau.", 0.7),
 ("Et si elle a des tresses ? Elle n'est pas obligée de les défaire.", 1)]),
dict(p=4, h="5. Le corps", g=[["coteD", 0], ["coteG", 1]], e=[
 dict(t="geste", q=0, a="ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ<br>ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ", f="« … le fidèle fait couler l'eau sur son côté droit, puis sur son côté gauche »")],
 s=C5, d=[
 ("Cinquième étape : le corps. Fais couler l'eau sur ton côté droit.", 1),
 ("Puis sur ton côté gauche.", 1.8)]),
dict(p=4, h="6. Frotter", g=[["corps", 0]], e=[
 dict(t="geste", q=0, a="وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ", f="« et immédiatement après, il se frotte avec les deux mains en veillant à ce que cette friction s'étende à tout le corps »"),
 dict(t="pt", q=1, x="En cas de doute : « il faudra les mouiller et les frotter à nouveau »")],
 s=C5, d=[
 ("Sixième étape : frotter. Juste après avoir versé l'eau, frotte tout ton corps avec tes deux mains.", 0.8),
 ("Tu n'es pas sûr que l'eau ait touché un endroit ? Mouille-le, et frotte-le encore.", 1.2)]),
dict(p=4, h="7. Les endroits cachés", g=[["plis1", 1], ["plis2", 2], ["plis3", 3], ["plis4", 4], ["plis5", 5]], e=[
 dict(t="pt", q=1, x="« le creux de son nombril »"), dict(t="pt", q=2, x="« la partie inférieure du menton » et « la barbe »"), dict(t="pt", q=3, x="« les aisselles »"),
 dict(t="pt", q=4, x="« sous les genoux »"), dict(t="pt", q=5, x="« les parties inférieures des pieds »")],
 s=C5, d=[
 ("Septième étape : les endroits cachés. L'eau n'y arrive pas toujours.", 0.5),
 ("Lave et frotte ton nombril, au milieu du ventre.", 0.6),
 ("Le dessous du menton. Et si tu as une barbe, passe tes doigts dedans.", 0.6),
 ("Les aisselles, sous les bras.", 0.6),
 ("Le dessous des genoux.", 0.6),
 ("Et le dessous des pieds.", 0.6),
 ("N'oublie pas les plis du corps, entre les fesses et en haut des cuisses, ni tes doigts. Et si tu n'as pas encore lavé tes pieds, c'est maintenant.", 0.9)]),
tb(4, "Un point d'attention pour l'homme", "رِسَالَة, chapitre 5, p. 28-29. " + B, [
 pt(1, "« Si pourtant il le fait après s'être purifié tout le corps par lavage, il recommencera l'ablution. »"),
 pt(2, "Au début du lavage : il repasse « les mains avec de l'eau » sur les parties de l'ablution")], [
 "L'homme fait attention à ne pas toucher son sexe avec la paume, le creux de la main.",
 "Il l'a touché après avoir fini ? Il refait seulement l'ablution.",
 "Il l'a touché au début, après son ablution ? Il repasse de l'eau sur les parties de l'ablution, avec l'intention de la refaire."]),
dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["mains", 2, 0, "L'ablution"], ["teteDoigts", 3, 0, "La racine"], ["teteEau", 4, 0, "La tête"], ["coteD", 5, 0, "Côté droit"], ["coteG", 5, 1.5, "Côté gauche"], ["corps", 6, 0, "Frotter"], ["plis5", 7, 0, "Endroits cachés"], ["pieds", 8, 0]])],
 s="رِسَالَة, chapitre 5, p. 28. Dessins d'après Healthicons, Font Awesome, Game-icons", d=[
 ("Cinquième partie : reprenons tout, dans l'ordre.", .8),
 ("D'abord, je lave ce qui est sale.", 1.0), ("Je fais l'ablution.", 1.6), ("Je frotte la racine des cheveux.", 1.6), ("Je verse l'eau sur la tête, trois fois.", 1.6),
 ("Le côté droit, puis le côté gauche.", 2.0), ("Je frotte tout le corps.", 1.6), ("Je n'oublie pas les endroits cachés.", 1.6), ("Et mes pieds, si je ne les ai pas encore lavés.", 1.8)]),
]
T += fin(8, 5, "رِسَالَة, chapitre 5, p. 28", [
 ("Que veut dire le mot الغُسْل ?", "Le grand lavage", "Que veut dire le mot الغُسْل ?", "Le grand lavage."),
 ("Combien de fois verse-t-on l'eau sur la tête ?", "Trois fois", "Combien de fois verse-t-on l'eau sur la tête ?", "Trois fois."),
 ("Par quel côté du corps commence-t-on ?", "Par le côté droit", "Par quel côté du corps commence-t-on ?", "Par le côté droit.")], [
 ("Revoir les sept étapes, avec les dessins", "Regarde encore une fois les sept étapes, avec les dessins."),
 ("Retenir le mot الغُسْل", "Et retiens le mot الغُسْل.")],
 ("Chapitre 6 : que faire quand on n'a pas d'eau ?", "Dans la leçon neuf, nous verrons ce que l'on fait quand on n'a pas d'eau."), "رِسَالَة, chapitres 5 et 6, p. 28-29")

SOURCES = sources("chapitre 5", ["ثُمَّ يَتَوَضَّأُ وُضُوءَ الصَّلَاةِ", "فَيُخَلِّلُ بِهِمَا أُصُولَ شَعْرِ رَأْسِهِ", "ثُمَّ يَغْرِفُ بِهِمَا المَاءَ عَلَى رَأْسِهِ ثَلَاثَ غَرَفَاتٍ", "ثُمَّ يُفِيضُ المَاءَ عَلَى شِقِّهِ الأَيْمَنِ ثُمَّ عَلَى شِقِّهِ الأَيْسَرِ", "وَيَتَدَلَّكُ بِيَدَيْهِ بِإِثْرِ صَبِّ المَاءِ حَتَّى يَعُمَّ جَسَدَهُ"])
RELECTEUR = """- **À vérifier en priorité, car c'est de la pratique** : l'ordre des étapes. Le découpage en sept étapes est de nous ; l'ordre est celui du livre.
- Les causes sont dites clairement et avec pudeur, à la demande du propriétaire de la chaîne.
- L'intention n'est pas répétée au début du chapitre 5 : elle vient de la leçon cinq. Est-elle bien placée ?
- Le lavage du converti, du vendredi et des deux fêtes n'est pas ici : il vient plus loin, à sa place dans le livre.
- Les dessins : la silhouette des côtés droit et gauche est vue de dos. La partie dorée est-elle juste ?""" + REGLES
