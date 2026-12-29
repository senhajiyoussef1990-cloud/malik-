# Leçon 8. Tout vient du livre, avec la page. Choix du propriétaire : premier avis du livre, puis signaler l'autre ; geste précis, puis geste facile. Dessins : cours/dessins.js.
NUMERO, TITRE = 8, "Quand on n'a pas d'eau"
PLAN = ["Rappel", "Quand ?", "Les gestes", "Les chaussures", "Pratique et révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C6, C7 = "رِسَالَة, chapitre 6, p. 29. " + B, "رِسَالَة, chapitre 7, p. 30. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la huitième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue dans cette huitième leçon.", .8)]),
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
 ("Cette facilité vient du Coran. Quand on ne trouve pas d'eau, اللَّه, سُبْحَانَهُ وَتَعَالَى, dit de prendre une terre pure. Et il explique pourquoi.", 0.6),
 ("« اللَّه ne veut pas vous imposer quelque gêne, mais Il veut vous purifier. »", 0.7),
 ("Dieu ne veut donc pas te rendre la vie difficile.", 0.9)]),
dict(p=2, h="Premier cas : pas d'eau en voyage", e=[
 dict(t="cit", q=1, a="التَّيَمُّمُ يَجِبُ لِعَدَمِ المَاءِ فِي السَّفَرِ<br>إِذَا يَئِسَ أَنْ يَجِدَهُ فِي الوَقْتِ", f="Il est obligatoire « quand on n'a pas d'eau en voyage et qu'on désespère d'en trouver au moment fixé pour la prière. »")],
 s=C6, d=[
 ("Quand peut-on le faire ? Voici le premier cas.", 0.5),
 ("Tu es en voyage. C'est l'heure de prier, et tu n'as pas d'eau. Tu penses que tu n'en trouveras pas à temps.", 0.7),
 ("Alors, tu te purifies avec la terre. C'est obligatoire.", 0.9)]),
dict(p=2, h="Trois autres cas", e=[
 dict(t="pt", q=1, x="« quand le fidèle ne peut toucher l'eau, en voyage ou en stationnement dans une agglomération, en raison d'une maladie »"),
 dict(t="pt", q=2, x="« quand, bien que malade, il peut toucher l'eau mais ne trouve personne pour la lui donner »"),
 dict(t="pt", q=3, x="« le voyageur qui a de l'eau à sa portée, mais qui ne peut y accéder par crainte des brigands ou des bêtes fauves »")],
 s=C6, d=[
 ("Parfois, il y a de l'eau, mais tu ne peux pas l'utiliser. Il y a trois cas.", 0.5),
 ("Tu es malade, et tu ne peux pas toucher l'eau. En voyage ou chez toi, c'est la même règle.", 0.7),
 ("Ou bien tu es malade, tu peux toucher l'eau, mais il n'y a personne pour te la donner.", 0.7),
 ("Ou bien tu voyages, et il y a de l'eau tout près. Mais tu as peur des voleurs, ou des animaux sauvages.", 0.9)]),
dict(p=2, h="Faut-il attendre l'eau ?", e=[
 dict(t="lig", q=1, a="آخِرِهِ", f="« certain qu'il trouvera de l'eau »", s="« il attendra jusqu'à la fin de ce temps »"),
 dict(t="lig", q=2, a="أَوَّلِهِ", f="« s'il désespère de trouver de l'eau »", s="« dès le commencement du moment de la prière »"),
 dict(t="lig", q=3, a="وَسَطِهِ", f="« S'il ignore s'il trouvera de l'eau »", s="« au milieu de la période fixée pour la prière »")],
 s=C6, d=[
 ("Tu es en voyage. Faut-il attendre de trouver de l'eau ? Cela dépend.", 0.6),
 ("Tu es sûr d'en trouver à temps ? Alors, tu attends, jusqu'à la fin du temps de la prière.", 0.7),
 ("Tu penses que tu n'en trouveras pas ? Alors, n'attends pas : purifie-toi avec la terre dès le début.", 0.7),
 ("Tu ne sais pas ? Alors, fais-le au milieu du temps de la prière.", 0.9)]),
dict(p=3, h="Avec quoi ?", g=[["sol", 0]], e=[
 dict(t="geste", q=1, a="مِنْ تُرَابٍ أَوْ رَمْلٍ أَوْ حِجَارَةٍ أَوْ سَبَخَةٍ", f="« C'est ce qui apparaît à la surface du sol : terre, sable, pierre ou terrain salin »"),
 dict(t="pt", q=2, x="Cette terre est pure, c'est-à-dire propre")],
 s=C6, d=[
 ("Troisième partie : les gestes. Et d'abord, avec quoi ?", 0.6),
 ("Avec ce qu'il y a à la surface du sol : de la terre, du sable, de la pierre, ou un sol où il y a du sel.", 0.7),
 ("Mais attention : cette terre doit être propre.", 0.9)]),
dict(p=3, h="1. Les mains sur la terre", g=[["sol", 0], ["secouer", 2]], e=[
 dict(t="geste", q=1, a="يَضْرِبُ بِيَدَيْهِ الأَرْضَ", f="« Le fidèle posera les mains sur le sol »"),
 dict(t="pt", q=2, x="« si quelque chose adhère à celles-ci, il les secouera légèrement »")],
 s=C6, d=[
 ("Avant tout, il y a l'intention, dans ton cœur. Tu t'en souviens ? Aucun acte ne vaut sans elle.", 0.6),
 ("Premier geste : pose tes mains sur le sol.", 1),
 ("S'il reste de la poussière dessus, secoue-les légèrement.", 1.6)]),
dict(p=3, h="2. Le visage", g=[["visageS", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَمْسَحُ بِهِمَا وَجْهَهُ كُلَّهُ مَسْحًا", f="« puis il se les passera sur tout le visage en frottant légèrement »")],
 s=C6, d=[
 ("Deuxième geste : le visage. Passe tes mains sur tout ton visage, en frottant légèrement.", 1.8)]),
dict(p=3, h="3. Les mains sur la terre, encore", g=[["sol", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَضْرِبُ بِيَدَيْهِ الأَرْضَ", f="« puis il les posera à nouveau sur le sol »")],
 s=C6, d=[
 ("Troisième geste : pose encore tes mains sur le sol. Cette fois, c'est pour les bras.", 1.6)]),
dict(p=3, h="4. Le bras droit : le dessus", g=[["avDos", 0]], e=[
 dict(t="geste", q=1, a="فَيَمْسَحُ يُمْنَاهُ بِيُسْرَاهُ", f="La main gauche passe sur le bras droit."),
 dict(t="pt", q=2, x="« il passera ses doigts sur le dos de la main et sur l'avant-bras … et il devra prolonger ce geste jusqu'au coude »")],
 s=C6, d=[
 ("Quatrième geste : le bras droit. Regarde bien le dessin.", 0.5),
 ("Avec ta main gauche, commence au bout des doigts de ta main droite.", 0.7),
 ("Passe sur le dos de la main, puis sur l'avant-bras, jusqu'au coude. L'avant-bras, c'est la partie du bras entre la main et le coude.", 1.4)]),
dict(p=3, h="4. Le bras droit : l'intérieur", g=[["avDed", 0], ["pouce", 1]], e=[
 dict(t="pt", q=0, x="« Puis il saisira avec la main la face interne de l'avant-bras à partir du pli du coude et glissera ainsi jusqu'au poignet »"),
 dict(t="pt", q=1, x="« Puis il se passera la face interne du pouce gauche sur la face externe du pouce droit. »")],
 s="رِسَالَة, chapitre 6, p. 29-30. " + B, d=[
 ("Puis passe à l'intérieur du bras. Reviens du pli du coude jusqu'au poignet.", 1),
 ("Et passe l'intérieur de ton pouce gauche sur le dessus de ton pouce droit.", 1.6)]),
dict(p=3, h="5. Le bras gauche, puis les paumes", g=[["avG", 0], ["paumes", 1]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَمْسَحُ اليُسْرَى بِاليُمْنَى هَكَذَا", f="« Il fera les mêmes opérations pour la main gauche avec la main droite. »"),
 dict(t="pt", q=1, x="« Ayant atteint le poignet, il se frottera le creux de la main droite avec le creux de la main gauche jusqu'aux extrémités des doigts. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Cinquième geste : le bras gauche. Avec ta main droite, fais la même chose : le dessus jusqu'au coude, puis l'intérieur jusqu'au poignet.", 1),
 ("Pour finir, frotte tes deux paumes l'une contre l'autre, jusqu'au bout des doigts. La paume, c'est le creux de la main.", 1.4)]),
dict(p=3, h="C'est trop difficile ?", e=[
 dict(t="cit", q=1, a="كَيْفَ شَاءَ وَتَيَسَّرَ عَلَيْهِ<br>وَأَوْعَبَ المَسْحَ لَأَجْزَأَهُ", f="« … comme cela lui est le plus commode, pourvu que le frottement porte sur toutes les parties prescrites, cela serait valable et suffisant. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Tu trouves cela difficile à retenir ? Rassure-toi.", 0.5),
 ("Tu peux aussi passer la main gauche sur le bras droit, puis la main droite sur le bras gauche, comme c'est le plus facile pour toi.", 0.7),
 ("Il y a une seule condition : ne rien oublier, des doigts jusqu'aux coudes.", 0.9)]),
dict(p=3, h="Pour combien de prières ?", e=[
 dict(t="pt", q=1, x="« Aucune des personnes ci-dessus énumérées ne peut faire deux prières avec un seul … »"),
 dict(t="pt", q=2, x="« sauf le malade qui ne peut toucher l'eau en raison d'un mal corporel persistant »"),
 dict(t="pt", q=3, x="Un autre avis : ce malade aussi le refait « pour chaque prière »")],
 s=C6, d=[
 ("Peut-on faire deux prières de suite, sans refaire ces gestes ?", 0.6),
 ("Non. On les refait pour chaque prière.", 0.7),
 ("Il y a une exception : le malade qui ne peut pas toucher l'eau, quand son mal dure encore à la prière suivante.", 0.7),
 ("Mais il existe un autre avis : même ce malade refait les gestes pour chaque prière.", 0.9)]),
dict(p=3, h="Il remplace aussi le grand lavage", e=[
 dict(t="pt", q=1, x="Quand ils « ne trouvent pas d'eau pour la purification par lavage », ils font ces gestes « et pourront prier »"),
 dict(t="pt", q=2, x="« Mais, s'ils trouvent ensuite de l'eau, ils se purifieront par lavage et ne recommenceront pas les prières déjà faites. »")],
 s="رِسَالَة, chapitre 6, p. 30. " + B, d=[
 ("Et ceux qui doivent faire le grand lavage de la leçon sept, après l'intimité ou après les règles ?", 0.5),
 ("S'ils ne trouvent pas d'eau, ils font les mêmes gestes, et ils peuvent prier.", 0.7),
 ("Et si l'eau arrive plus tard ? Alors, ils font le grand lavage. Mais ils ne refont pas les prières déjà faites.", 0.9)]),
dict(p=3, h="Qui doit recommencer sa prière ?", e=[
 dict(t="pt", q=1, x="« le malade qui n'aura trouvé personne pour lui donner de l'eau »"),
 dict(t="pt", q=2, x="« celui qui a été retenu par la crainte des bêtes fauves et autres »"),
 dict(t="pt", q=3, x="« le voyageur qui craignait de ne pas arriver à l'eau en temps voulu, tout en espérant y arriver à temps »"),
 dict(t="pt", q=4, x="« Seuls ceux-là sont tenus de recommencer la prière. »")],
 s="رِسَالَة, chapitre 6, p. 29. " + B, d=[
 ("Parfois, on a déjà prié sans eau, et on trouve de l'eau avant la fin du temps de la prière. Trois personnes recommencent alors leur prière.", 0.5),
 ("Le malade qui n'avait personne pour lui donner de l'eau.", 0.6),
 ("Celui qui avait peur des animaux sauvages, ou d'un autre danger.", 0.6),
 ("Et le voyageur qui espérait arriver à l'eau, mais qui craignait de ne pas y arriver à temps.", 0.6),
 ("Les autres n'ont rien à refaire.", 0.9)]),
dict(p=4, h="Une facilité pour les pieds", e=[
 dict(t="mot", q=0, a="الخُفّ", f="une chaussure en cuir, qui couvre le pied et les chevilles"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 7. Définition donnée par la chaîne", d=[
 ("Quatrième partie : les chaussures. Voici un nouveau mot : الخُفّ. C'est une chaussure en cuir, qui couvre le pied et les chevilles.", 0.8),
 ("Écoute, puis répète : الخُفّ.", 3),
 ("Pendant l'ablution, tu peux passer tes mains mouillées dessus, au lieu de laver tes pieds. C'est une facilité.", 0.9)]),
dict(p=4, h="À quelle condition ?", e=[
 dict(t="cit", q=1, a="فِي الحَضَرِ وَالسَّفَرِ مَا لَمْ يَنْزِعْهُمَا", f="« Le fidèle peut passer la main sur ses chaussures pour les humecter » … « à la condition qu'il ne se soit pas [préalablement] déchaussé »"),
 dict(t="pt", q=1, x="« quand il se sera chaussé après s'être lavé les pieds au cours d'ablutions rendant la prière valable »")],
 s=C7, d=[
 ("Mais il y a une condition.", 0.5),
 ("D'abord, tu fais une ablution complète, et tu laves tes pieds. Ensuite, tu mets ces chaussures.", 0.7),
 ("Depuis, tu ne les as pas enlevées ? Alors, tu peux passer tes mains mouillées dessus, chez toi comme en voyage.", 0.9)]),
dict(p=4, h="Le geste, avec les mains mouillées", g=[["khuffD", 0], ["khuffG", 3]], e=[
 dict(t="pt", q=1, x="« … sa main droite sur la partie supérieure de la chaussure, à partir de l'extrémité des orteils. Il placera sa main gauche par-dessous et fera ainsi glisser les mains jusqu'aux chevilles »"),
 dict(t="pt", q=3, x="« Il fera de même pour la chaussure du pied gauche en mettant sa main gauche par-dessus et sa main droite par-dessous. »")],
 s=C7, d=[
 ("Voici le geste. On commence par le pied droit.", 0.5),
 ("Pose ta main droite sur le dessus de la chaussure, au bout des orteils, et ta main gauche en dessous. Les orteils, ce sont les doigts de pied.", 0.7),
 ("Fais glisser tes deux mains jusqu'aux chevilles.", 1),
 ("Pour le pied gauche, c'est l'inverse : la main gauche au-dessus, et la main droite en dessous.", 1.6)]),
dict(p=4, h="Une chaussure propre", e=[
 dict(t="pt", q=0, x="« … il ne passera pas la main sur la terre qui pourrait se trouver sous sa chaussure, ou sur le crottin d'une bête de somme. Il devra au préalable enlever cela en frottant ou en le lavant. »"),
 dict(t="pt", q=1, x="Un autre avis pour le dessous : « en commençant aux chevilles pour aboutir aux extrémités des orteils »")],
 s="رِسَالَة, chapitre 7, p. 30-31. " + B, d=[
 ("Et si la chaussure est sale en dessous ? Nettoie-la avant, en la frottant ou en la lavant.", 0.7),
 ("Pour le dessous, il existe aussi un autre avis : on va des chevilles jusqu'au bout des orteils.", 0.7),
 ("Attention, je te parle ici de cette chaussure en cuir. Pour tes chaussures de tous les jours, pose la question à un imam.", 0.9)]),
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
- **Règle du propriétaire (nouvelle)** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- L'intention vient du chapitre 1 : le chapitre 6 ne la répète pas. Est-elle bien placée ?
- Le malade et les deux prières : la leçon donne le premier avis du livre, puis signale l'autre. Le livre précise « un malade résidant » (مُقِيم) ; il donne aussi une parole de Mâlik sur les prières oubliées. La leçon ne dit pas ces deux points.
- Le livre dit aussi qu'après les règles, les époux attendent l'eau avant l'intimité (p. 30). La leçon ne le dit pas. Faut-il l'ajouter ?
- La définition du الخُفّ (chaussure en cuir couvrant les chevilles) n'est pas dans le chapitre : elle est de nous. Est-elle juste ? La leçon renvoie à un imam pour les chaussures d'aujourd'hui.
- Le verset 5:6 est cité en français seulement : en arabe, il est long, et nous ne coupons jamais une récitation.
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
