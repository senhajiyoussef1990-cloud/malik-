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
 ("Quand peut-on le faire ? Voici le premier cas du livre.", .5),
 ("التَّيَمُّمُ يَجِبُ لِعَدَمِ المَاءِ فِي السَّفَرِ إِذَا يَئِسَ أَنْ يَجِدَهُ فِي الوَقْتِ.", .8),
 ("En mots simples : tu es en voyage, tu n'as pas d'eau, et tu penses ne pas en trouver avant la fin de l'heure de la prière.", .9)]),
dict(p=2, h="Trois autres cas", e=[
 dict(t="pt", q=1, x="La maladie empêche de toucher l'eau, en voyage ou chez soi"),
 dict(t="pt", q=2, x="Le malade n'a personne pour lui donner de l'eau"),
 dict(t="pt", q=3, x="Le voyageur a peur : des voleurs ou des bêtes sauvages l'empêchent d'aller à l'eau")],
 s=C6, d=[
 ("Parfois, il y a de l'eau, mais on ne peut pas l'utiliser. Le livre donne trois cas.", .5),
 ("Un malade ne peut pas toucher l'eau, à cause de sa maladie. Cela vaut en voyage, et aussi chez soi.", .7),
 ("Un malade peut toucher l'eau, mais il n'y a personne pour la lui donner.", .7),
 ("Un voyageur voit de l'eau tout près. Mais il ne peut pas y aller, car il a peur des voleurs ou des bêtes sauvages.", .9)]),
dict(p=2, h="Faut-il attendre l'eau ?", e=[
 dict(t="lig", q=1, a="آخِرِهِ", f="Tu es sûr d'en trouver", s="Attends la fin de l'heure"),
 dict(t="lig", q=2, a="أَوَّلِهِ", f="Tu n'as plus d'espoir", s="Fais-le au début de l'heure"),
 dict(t="lig", q=3, a="وَسَطِهِ", f="Tu ne sais pas", s="Fais-le au milieu de l'heure")],
 s=C6, d=[
 ("Le voyageur doit-il attendre de trouver de l'eau ? Le livre répond avec trois situations.", .5),
 ("Tu es sûr de trouver de l'eau à temps ? Alors attends, jusqu'à la fin de l'heure de la prière.", .7),
 ("Tu n'as plus d'espoir d'en trouver ? Alors n'attends pas : fais-le dès le début.", .7),
 ("Tu ne sais pas ? Alors fais-le au milieu.", .9)]),

dict(p=3, h="Avec quoi ?", g=[["sol", 0]], e=[
 dict(t="geste", q=1, a="مِنْ تُرَابٍ أَوْ رَمْلٍ أَوْ حِجَارَةٍ أَوْ سَبَخَةٍ", f="« terre, sable, pierre ou terrain salin »"),
 dict(t="pt", q=3, x="La terre doit être pure, c'est-à-dire sans saleté")],
 s=C6, d=[
 ("Troisième partie : les gestes. Et d'abord, avec quoi ? Avec ce qui se trouve à la surface du sol.", .5),
 ("مِنْ تُرَابٍ أَوْ رَمْلٍ أَوْ حِجَارَةٍ أَوْ سَبَخَةٍ.", .8),
 ("« Terre, sable, pierre ou terrain salin. » Un terrain salin, c'est un sol où il y a du sel.", .6),
 ("Et cette terre doit être pure, c'est-à-dire sans saleté.", .9)]),
dict(p=3, h="1. Les mains sur la terre", g=[["sol", 0], ["secouer", 4]], e=[
 dict(t="geste", q=2, a="يَضْرِبُ بِيَدَيْهِ الأَرْضَ", f="On pose ses deux mains sur le sol."),
 dict(t="pt", q=4, x="S'il reste de la poussière, on secoue légèrement les mains")],
 s=C6, d=[
 ("Avant tout, il y a l'intention, dans le cœur. Tu l'as appris : aucun acte ne vaut sans elle.", .6),
 ("Premier geste.", .4),
 ("يَضْرِبُ بِيَدَيْهِ الأَرْضَ.", .8),
 ("On pose ses deux mains sur le sol.", .8),
 ("Si de la poussière reste collée, on secoue légèrement les mains.", 1.4)]),
dict(p=3, h="2. Le visage", g=[["visageS", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ بِهِمَا وَجْهَهُ كُلَّهُ مَسْحًا", f="Puis on passe ses deux mains sur tout le visage.")],
 s=C6, d=[
 ("Deuxième geste : le visage.", .5),
 ("ثُمَّ يَمْسَحُ بِهِمَا وَجْهَهُ كُلَّهُ مَسْحًا.", .8),
 ("On passe ses deux mains sur tout le visage, en frottant légèrement.", 1.2)]),
dict(p=3, h="3. Les mains sur la terre, encore", g=[["sol", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَضْرِبُ بِيَدَيْهِ الأَرْضَ", f="On pose à nouveau ses deux mains sur le sol.")],
 s=C6, d=[
 ("Troisième geste. On recommence le premier.", .5),
 ("ثُمَّ يَضْرِبُ بِيَدَيْهِ الأَرْضَ.", .8),
 ("On pose à nouveau ses deux mains sur le sol. Cette fois, c'est pour les bras.", 1.0)]),
dict(p=3, h="4. Le bras droit", g=[["avDos", 0], ["avDed", 4], ["pouce", 5]], e=[
 dict(t="geste", q=1, a="فَيَمْسَحُ يُمْنَاهُ بِيُسْرَاهُ", f="On passe la main gauche sur le bras droit."),
 dict(t="pt", q=3, x="Le dessus : du bout des doigts jusqu'au coude"),
 dict(t="pt", q=4, x="L'intérieur : du pli du coude jusqu'au poignet"),
 dict(t="pt", q=5, x="Puis le dessus du pouce")],
 s="رِسَالَة, chapitre 6, p. 29-30. " + B, d=[
 ("Quatrième geste : le bras droit. Regarde bien le dessin.", .5),
 ("فَيَمْسَحُ يُمْنَاهُ بِيُسْرَاهُ.", .8),
 ("On passe la main gauche sur le bras droit.", .6),
 ("On commence par le dessus. La main part du bout des doigts, et elle monte jusqu'au coude.", 1.4),
 ("Ensuite, on fait l'intérieur du bras. La main part du pli du coude, et elle revient jusqu'au poignet.", 1.4),
 ("Pour finir, on passe le pouce gauche sur le dessus du pouce droit.", 1.4)]),
dict(p=3, h="5. Le bras gauche, puis les paumes", g=[["avG", 0], ["paumes", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ اليُسْرَى بِاليُمْنَى هَكَذَا", f="On fait la même chose avec le bras gauche."),
 dict(t="pt", q=3, x="À la fin, on frotte les deux paumes l'une contre l'autre")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Cinquième geste : le bras gauche.", .5),
 ("ثُمَّ يَمْسَحُ اليُسْرَى بِاليُمْنَى هَكَذَا.", .8),
 ("On fait la même chose, avec la main droite : le dessus jusqu'au coude, puis l'intérieur jusqu'au poignet.", 1.4),
 ("Arrivé au poignet, on frotte les deux paumes l'une contre l'autre, jusqu'au bout des doigts. La paume, c'est l'intérieur de la main.", 1.4)]),
dict(p=3, h="C'est trop difficile ?", e=[
 dict(t="cit", q=1, a="كَيْفَ شَاءَ وَتَيَسَّرَ عَلَيْهِ<br>وَأَوْعَبَ المَسْحَ لَأَجْزَأَهُ", f="« … pourvu que le frottement porte sur toutes les parties prescrites, cela serait valable et suffisant. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Tu trouves cela difficile à retenir ? Rassure-toi. Le livre permet de passer sur ses bras comme on veut, de la façon la plus facile.", .5),
 ("كَيْفَ شَاءَ وَتَيَسَّرَ عَلَيْهِ وَأَوْعَبَ المَسْحَ لَأَجْزَأَهُ.", .8),
 ("Il y a une seule condition : n'oublier aucun endroit, des doigts jusqu'aux coudes. Alors, « cela serait valable et suffisant. »", .9)]),
dict(p=3, h="Pour combien de prières ?", e=[
 dict(t="pt", q=1, x="On le refait pour chaque prière"),
 dict(t="pt", q=2, x="Exception : le malade qui ne peut pas toucher l'eau, car elle ferait du mal à son corps"),
 dict(t="pt", q=3, x="Le livre cite aussi un autre avis")],
 s=C6, d=[
 ("Une question importante : peut-on faire plusieurs prières avec ?", .5),
 ("Non. On le refait pour chaque prière.", .7),
 ("Il y a une exception : le malade qui ne peut pas toucher l'eau, car elle ferait du mal à son corps. Lui peut faire deux prières.", .7),
 ("Le livre cite aussi un autre avis : même ce malade le refait pour chaque prière.", .9)]),
dict(p=3, h="Il remplace aussi le grand lavage", e=[
 dict(t="pt", q=1, x="Pas d'eau pour le grand lavage ? On fait les mêmes gestes, et on prie"),
 dict(t="pt", q=2, x="Quand on trouve de l'eau, on se lave"),
 dict(t="pt", q=3, x="On ne refait pas les prières déjà faites")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Et si l'on doit faire le grand lavage de la leçon sept, mais que l'on n'a pas d'eau ?", .5),
 ("On fait exactement les mêmes gestes, et on peut prier.", .7),
 ("Ensuite, dès que l'on trouve de l'eau, on fait le grand lavage.", .6),
 ("Mais on ne refait pas les prières que l'on a déjà faites.", .9)]),
dict(p=3, h="Et si l'eau arrive juste après la prière ?", e=[
 dict(t="pt", q=1, x="Le malade n'avait personne pour lui donner de l'eau"),
 dict(t="pt", q=2, x="Quelqu'un avait peur des bêtes sauvages, ou d'un autre danger de ce genre"),
 dict(t="pt", q=3, x="Le voyageur espérait arriver à l'eau, mais craignait d'y arriver trop tard")],
 s="رِسَالَة, chapitre 6, p. 29. " + B, d=[
 ("Parfois, on a déjà prié, et l'eau arrive avant la fin de l'heure. Trois personnes seulement refont alors leur prière.", .5),
 ("Le malade qui n'avait personne pour lui donner de l'eau.", .6),
 ("Celui qui avait peur des bêtes sauvages, ou d'un autre danger de ce genre.", .6),
 ("Et le voyageur qui espérait arriver à l'eau, mais qui craignait d'y arriver trop tard.", .6),
 ("Les autres n'ont rien à refaire.", .9)]),

dict(p=4, h="Une facilité pour les pieds", e=[
 dict(t="mot", q=0, a="الخُفّ", f="une chaussure en cuir, qui couvre le pied et les chevilles"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 7", d=[
 ("Quatrième partie : les chaussures. Voici un nouveau mot : الخُفّ. C'est une chaussure en cuir, qui couvre le pied et les chevilles.", .8),
 ("Écoute, puis répète : الخُفّ.", 3.0),
 ("Pendant l'ablution, on peut la garder aux pieds. On passe alors ses mains mouillées dessus, au lieu de laver ses pieds.", .9)]),
dict(p=4, h="À deux conditions", e=[
 dict(t="cit", q=1, a="فِي الحَضَرِ وَالسَّفَرِ مَا لَمْ يَنْزِعْهُمَا", f="Chez soi comme en voyage, tant qu'on ne les a pas enlevées."),
 dict(t="pt", q=3, x="On les a mises après s'être lavé les pieds, dans une ablution complète"),
 dict(t="pt", q=4, x="On ne les a pas enlevées depuis")],
 s=C7, d=[
 ("Où peut-on le faire ? Le livre répond.", .5),
 ("فِي الحَضَرِ وَالسَّفَرِ مَا لَمْ يَنْزِعْهُمَا.", .8),
 ("Chez soi, comme en voyage. Mais il y a deux conditions.", .6),
 ("D'abord, on a mis ces chaussures après s'être lavé les pieds, dans une ablution complète.", .7),
 ("Ensuite, on ne les a pas enlevées depuis. Sinon, on se lave les pieds normalement.", .9)]),
dict(p=4, h="Le geste, avec les mains mouillées", g=[["khuffD", 0], ["khuffG", 3]], e=[
 dict(t="pt", q=1, x="Pied droit : la main droite dessus, la main gauche dessous"),
 dict(t="pt", q=2, x="On va du bout des orteils jusqu'aux chevilles"),
 dict(t="pt", q=3, x="Pied gauche : la main gauche dessus, la main droite dessous")],
 s=C7, d=[
 ("Voici le geste. On commence par le pied droit.", .5),
 ("On pose la main droite sur le dessus, au bout des orteils. Et la main gauche en dessous.", .6),
 ("Puis on fait glisser les deux mains jusqu'aux chevilles.", 1.4),
 ("Pour le pied gauche, c'est l'inverse : la main gauche dessus, et la main droite dessous.", 2.0)]),
dict(p=4, h="Une semelle propre", e=[
 dict(t="pt", q=0, x="Boue ou saleté sous la chaussure : on l'enlève d'abord, en frottant ou en lavant"),
 dict(t="pt", q=2, x="Pour le dessous, le livre cite aussi un autre avis : partir des chevilles vers les orteils"),
 dict(t="pt", q=3, x="Le livre parle ici de cette chaussure précise")],
 s="رِسَالَة, chapitre 7, p. 30-31. " + B, d=[
 ("S'il y a de la boue ou de la saleté sous la chaussure, on ne passe pas la main dessus.", .5),
 ("On l'enlève d'abord, en frottant ou en lavant.", .7),
 ("Pour le dessous, le livre cite aussi un autre avis : aller des chevilles vers les orteils.", .7),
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
- L'intention vient du chapitre 1 : le chapitre 6 ne la répète pas. Est-elle bien placée ?
- Le malade et les deux prières : la leçon donne le premier avis du livre, puis signale l'autre. Le livre précise « un malade résidant » (مُقِيم) ; il donne aussi une parole de Mâlik sur les prières oubliées. La leçon ne dit pas ces deux points.
- Le livre dit aussi qu'après les règles, les époux attendent l'eau avant l'intimité (p. 30). La leçon ne le dit pas. Faut-il l'ajouter ?
- La définition du الخُفّ (chaussure en cuir couvrant les chevilles) n'est pas dans le chapitre : elle est de nous. Est-elle juste ? La leçon renvoie à un imam pour les chaussures d'aujourd'hui.
- Le verset 5:6 est cité en français seulement : en arabe, il est long, et nous ne coupons jamais une récitation.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
