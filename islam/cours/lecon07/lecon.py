# Leçon 7. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 7, "Les ablutions, geste par geste"
PLAN = ["Rappel", "Se nettoyer d'abord", "Les gestes", "Après les gestes", "Pratique et révision"]
C4 = "رِسَالَة, chapitre 4, p. %s. " + B
T = debut(7, "septième", "Les ablutions,<br>geste par geste", "chapitre 4", [
 "Avant de prier, on se lave. Mais on ne le fait pas n'importe comment.",
 "Aujourd'hui, nous apprenons les ablutions ensemble : sept gestes, dans l'ordre. À la fin de la leçon, tu sauras les faire."]) + [
rappel(7, "رِسَالَة, chapitres 2 et 3, p. 22-24", [
 ("Que veut dire le mot الطَّهَارَة ?", "La pureté", "Que veut dire le mot الطَّهَارَة ?", "La pureté."),
 ("Que fait-on après un sommeil profond ?", "On refait l'ablution", "Et que fait-on après un sommeil profond ?", "On refait l'ablution.")]),
dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="الوُضُوء", f="l'ablution"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 4", d=[
 ("Voici le mot de la leçon : الوُضُوء. C'est l'ablution. On se lave avec de l'eau, dans un ordre précis, avant de prier.", 0.8),
 ("Écoute, puis répète : الوُضُوء.", 3),
 ("Encore une fois : الوُضُوء.", 3)]),
tb(2, "Après les toilettes", C4 % 25, [
 cit(1, "وَلَيْسَ الِاسْتِنْجَاءُ مِمَّا يَجِبُ أَنْ يُوصَلَ بِهِ الوُضُوءُ", "wa laysa l-istinjâ’ou mimmâ yajibou an yoûsala bihi l-woudoû’", "« Le nettoyage dit istinjâ n'est pas un complément obligatoire de l'ablution. »"),
 pt(2, "« … afin que le fidèle ne prie point avec un corps souillé »"),
 pt(3, "Il « est valable, même pratiqué sans intention »")], [
 "Deuxième partie. Tu es allé aux toilettes ? Nettoie-toi d'abord.",
 "Ce nettoyage ne fait pas partie de l'ablution.",
 "Mais il est obligatoire d'enlever ce qui est sale, pour ne pas prier avec un corps sale.",
 "Ici, pas besoin d'intention. C'est pareil quand tu laves un vêtement sale."]),
tb(2, "Comment se nettoyer ?", C4 % 25, [
 pt(0, "« Après s'être lavé la main »"),
 pt(2, "« avec de la terre sèche ou autre ou bien avec la main »"),
 pt(3, "« avec de l'eau qu'il fera couler sans interruption »"),
 pt(4, "« jusqu'à ce qu'il soit propre »")], [
 "D'abord, lave ta main gauche.",
 "Lave l'endroit par où sort l'urine.",
 "Ensuite, essuie le derrière, avec de la terre sèche ou autre chose, ou avec ta main. Puis lave cette main.",
 "Enfin, lave le derrière, en faisant couler l'eau sans t'arrêter.",
 "Frotte bien, jusqu'à ce que ce soit propre. Tu n'as pas à laver l'intérieur."]),
tb(2, "Avec des pierres, ou après un gaz", C4 % 25, [
 pt(0, "« avec trois cailloux et que le dernier soit resté propre, cela est valable »"),
 pt(1, "« mais l'eau est plus purifiante et plus sûre, et les docteurs de la loi la préfèrent »"),
 pt(2, "Pas de nettoyage « après un simple vent »")], [
 "On peut aussi se nettoyer avec trois pierres, sans eau. C'est valable, si la dernière reste propre.",
 "Mais l'eau nettoie mieux, et les savants la préfèrent.",
 "Et après un simple gaz ? On ne se nettoie pas. On refait seulement l'ablution."]),
tb(3, "Deux sortes de gestes", "رِسَالَة, chapitre 4, p. 25-26. Texte arabe : سُنَّة. La traduction Bercher écrit : « d'obligation traditionnelle »", [
 pt(1, "Sunna : les mains au début, la bouche, le nez, les oreilles"),
 pt(2, "« Les autres obligations concernant l'ablution sont d'institution divine. »")], [
 "Troisième partie : les gestes. Est-ce qu'ils sont tous obligatoires ?",
 "Non. Se laver les mains au début, se rincer la bouche, laver le nez et passer les mains sur les oreilles, c'est une سُنَّة.",
 "Le reste est obligatoire : le visage, les bras, la tête et les pieds."]),
tb(3, "Avant de commencer", C4 % 26, [
 pt(0, "« … d'après certains savants, prononcer le nom de Dieu. Mais d'autres ont estimé que ce n'était pas chose approuvable. »"),
 pt(1, "« Le fait que le récipient soit placé à droite permet au fidèle de le prendre plus facilement. »")], [
 "Faut-il dire بِسْمِ اللَّهِ avant de commencer ? Certains savants le demandent. D'autres ne l'approuvent pas.",
 "Pose l'eau à ta droite : c'est plus facile pour la prendre."]),
dict(p=3, h="1. Les mains", g=[["mains", 0]], e=[
 dict(t="geste", q=0, a="فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا", f="« Le fidèle se lavera trois fois les mains avant de les plonger dans le récipient. »")],
 s=C4 % 26, d=[
 ("Premier geste : les mains. Lave-les trois fois.", 0.7),
 ("Fais-le avant de les plonger dans le récipient, là où se trouve l'eau.", 1.6)]),
dict(p=3, h="2. La bouche", g=[["bouche", 0]], e=[
 dict(t="geste", q=0, a="فَيُمَضْمِضُ فَاهُ ثَلَاثًا", f="« … se rincera la bouche par trois fois en une seule prise ou en trois, à son gré. »"),
 dict(t="pt", q=2, x="« S'il se cure les dents avec le doigt, cela est considéré comme recommandable »")],
 s=C4 % 26, d=[
 ("Deuxième geste : la bouche. Prends de l'eau dans ta main, et rince ta bouche trois fois.", 0.7),
 ("Tu peux prendre l'eau en une seule fois, ou en trois fois. C'est comme tu veux.", 0.7),
 ("Et si tu frottes tes dents avec ton doigt, c'est encore mieux.", 1.4)]),
dict(p=3, h="2. Puis le nez", g=[["nez", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا", f="« Puis, il aspirera par trois fois l'eau par le nez et la rejettera en soufflant par les narines. »"),
 dict(t="pt", q=1, x="« il placera la main sur le nez comme quand il se mouche »"),
 dict(t="pt", q=2, x="« Moins de trois rinçages de la bouche et de trois aspirations d'eau par le nez sont considérées comme suffisantes et valables. »")],
 s=C4 % 26, d=[
 ("Ensuite, le nez. Aspire l'eau par le nez, puis souffle pour la faire sortir. Trois fois, là aussi.", 0.7),
 ("Pose la main sur ton nez, comme quand tu te mouches.", 0.8),
 ("Pour la bouche et le nez, moins de trois fois, c'est valable aussi. Mais trois fois, c'est mieux.", 1.4)]),
dict(p=3, h="3. Le visage", g=[["visage", 0]], e=[
 dict(t="geste", q=0, a="يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا", f="« Il lavera ainsi son visage par trois fois en y portant l'eau. »"),
 dict(t="pt", q=1, x="« … à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton »"),
 dict(t="pt", q=2, x="« … toute la partie comprise entre les deux os de la mâchoire et les tempes »")],
 s=C4 % 26, d=[
 ("Troisième geste : le visage. Porte l'eau à ton visage, et lave-le trois fois.", 0.7),
 ("De haut en bas : depuis l'endroit où poussent les cheveux, jusqu'au bout du menton.", 0.7),
 ("Et sur les côtés : toute la partie entre la mâchoire et les tempes. Les tempes sont entre les yeux et les oreilles.", 1.6)]),
tb(3, "3. Sur le visage, n'oublie pas", C4 % 26, [
 pt(0, "« les parties externes des paupières », « les rides de son front »"),
 pt(1, "« Il secouera sa barbe en se lavant le visage des deux mains, afin que l'eau y pénètre »")], [
 "Passe aussi tes mains sur tes paupières, sur les plis de ton front, et sous le bout de ton nez.",
 "Tu as une barbe ? Remue-la avec tes mains, pour que l'eau entre dedans. Tu n'es pas obligé d'y passer les doigts."], [["visage", 0]]),
dict(p=3, h="4. Le bras droit", g=[["brasD", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ", f="« Puis, il se lavera la main droite trois fois ou deux fois en répandant de l'eau dessus »"),
 dict(t="pt", q=2, x="« il la frottera avec sa main gauche, entre-croisera les doigts de ses deux mains en les frottant »")],
 s=C4 % 26, d=[
 ("Quatrième geste : la main et le bras. On commence par la droite.", 0.6),
 ("Verse de l'eau sur ta main droite, et frotte-la avec ta main gauche. Fais-le trois fois, ou deux fois.", 0.7),
 ("Passe aussi les doigts d'une main entre ceux de l'autre, en frottant.", 1.6)]),
dict(p=3, h="4. Le bras gauche", g=[["brasG", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ", f="« Ensuite, il procédera de même pour le lavage de la main gauche. »"),
 dict(t="pt", q=1, x="« Dans le lavage des deux mains, il ira jusqu'aux coudes inclus. »"),
 dict(t="pt", q=2, x="Un autre avis : sans les coudes. « Mais il est plus sûr de les y inclure »")],
 s=C4 % 26, d=[
 ("Fais la même chose à gauche.", 0.7),
 ("Jusqu'où faut-il aller ? Jusqu'aux coudes, et tu laves aussi les coudes.", 0.7),
 ("Il existe un autre avis, sans les coudes. Mais il est plus sûr de les laver.", 1.2)]),
dict(p=3, h="5. La tête", g=[["tete0", 0], ["teteA", 2], ["teteR", 3]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ", f="« … il se passe les deux mains sur la tête en commençant par la partie antérieure »"),
 dict(t="pt", q=2, x="« … jusqu'à l'extrémité des cheveux sur la nuque »"),
 dict(t="pt", q=3, x="« et il les ramène à l'endroit où il a commencé »")],
 s=C4 % "26-27", d=[
 ("Cinquième geste : la tête. Attention, ici, on ne lave pas. On passe seulement ses mains mouillées.", 0.6),
 ("Pose tes deux mains sur le devant de la tête, là où commencent les cheveux.", 0.7),
 ("Fais-les glisser vers l'arrière, jusqu'à la nuque.", 0.8),
 ("Puis ramène-les là où tu as commencé.", 2)]),
tb(3, "5. La tête : plus simple, et pour la femme", C4 % 27, [
 pt(0, "« cela est valable, pourvu que ce mouvement se fasse sur toute la tête »"),
 pt(1, "« sur les cheveux qui pendent sur ses tempes, mais non pas sur le tissu qui préserve sa chevelure »"),
 pt(2, "« elle fera pénétrer ses mains sous ses tresses »")], [
 "Tu fais autrement ? C'est valable, si tes mains passent sur toute la tête. Mais la première façon est meilleure.",
 "La femme fait la même chose. Elle passe aussi ses mains sur les cheveux qui tombent sur ses tempes, mais pas sur le tissu qui les couvre.",
 "Et quand elle ramène ses mains vers l'avant, elle les glisse sous ses tresses."], [["teteA", 0]]),
dict(p=3, h="6. Les oreilles", g=[["oreilles", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا", f="« puis, il se passera les mains sur les parties externes et internes [du pavillon] de l'oreille »")],
 s=C4 % 27, d=[
 ("Sixième geste : les oreilles. Verse de l'eau sur tes deux index et tes deux pouces.", 0.7),
 ("Puis passe-les sur tes oreilles : à l'extérieur, et à l'intérieur.", 1.6)]),
dict(p=3, h="7. Le pied droit", g=[["piedD", 0]], e=[
 dict(t="geste", q=1, a="ثُمَّ يَغْسِلُ رِجْلَيْهِ", f="« Puis, le fidèle se lavera les pieds en versant de l'eau de la main droite sur le pied droit et en le frottant de la main gauche petit à petit, mais en entier, et ce, par trois fois. »")],
 s=C4 % 27, d=[
 ("Septième et dernier geste : les pieds. On commence par le pied droit.", 0.6),
 ("Avec la main droite, verse de l'eau sur ton pied. Avec la main gauche, frotte-le petit à petit, mais en entier. Et cela, trois fois.", 1.8)]),
tb(3, "7. Les orteils et les talons", C4 % 27, [
 pt(0, "« il passera alors ses doigts entre ses orteils »"),
 pt(1, "« Il se frottera les talons et les tendons d'Achille »"),
 pt(2, "« Quel châtiment menace les talons dans l'Enfer ! »")], [
 "Tu peux passer tes doigts entre tes orteils, les doigts de pied. Ce n'est pas obligatoire, mais c'est mieux.",
 "Et n'oublie pas les talons ! Frotte aussi le tendon d'Achille, juste au-dessus du talon.",
 "Le Prophète nous a mis en garde contre des talons mal lavés. Alors, si ta peau est dure ou fendue, frotte plus fort."], [["piedD", 0]]),
dict(p=3, h="7. Le pied gauche", g=[["piedG", 0]], e=[
 dict(t="pt", q=0, x="« Le fidèle procédera pour le pied gauche de la même façon que pour le pied droit. »")],
 s=C4 % 27, d=[
 ("Fais la même chose avec le pied gauche.", 1.8)]),
tb(4, "Trois fois, ou moins ?", C4 % 27, [
 pt(1, "« C'est simplement un maximum. »"),
 pt(2, "« Faire un lavage complet de chaque membre en moins de trois fois est valable, si on le fait parfaitement »")], [
 "Quatrième partie : après les gestes. Tu connais maintenant les sept gestes. Faut-il toujours laver trois fois ?",
 "Trois fois, c'est le maximum.",
 "Et si tu te laves moins de trois fois ? C'est valable, si tu le fais parfaitement."]),
dict(p=4, h="La parole d'après", e=[
 dict(t="mot", q=2, a="أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ<br>وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", f="« Je témoigne qu'il n'y a d'autre divinité que Dieu seul<br>et qu'il n'a point d'associé ; je témoigne que Muhammad<br>est son serviteur et son Envoyé »")],
 s=C4 % 27 + ". Voix : Muhammad Jumah, OpenDua (CC BY)", d=[
 ("Tu as fini de te laver ? Lève les yeux vers le ciel. Il te reste une belle parole à dire : la شَهَادَة, le témoignage du musulman.", 0.7),
 ("Écoute, puis répète.", 0.6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 10),
 ("Tu dis que Dieu est seul : personne n'est Dieu avec lui. Et tu dis que مُحَمَّد est son serviteur et son Envoyé.", 0.7),
 ("Écoute ce que le Prophète promet à celui qui fait bien ses ablutions et dit ces mots. Les huit portes du Paradis s'ouvrent pour lui, et il entre par celle qui lui plaît.", 0.9)]),
dict(p=4, h="Une demande à Dieu", e=[
 dict(t="mot", q=1, a="اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ<br>وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ", f="« fais que je sois du nombre des repentants et des purifiés »")],
 s=C4 % "27-28" + ". Voix : Muhammad Jumah, OpenDua (CC BY)", d=[
 ("Tu peux ajouter une demande à اللَّه, سُبْحَانَهُ وَتَعَالَى. Certains savants la recommandent. Écoute.", 0.5),
 ("اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ.", 0.9),
 ("Mon Dieu, « fais que je sois du nombre des repentants et des purifiés. »", 0.6),
 ("Les repentants, ce sont ceux qui regrettent leurs fautes et reviennent vers Dieu. Tu reconnais التَّوْبَة, le mot de la leçon quatre.", 0.9)]),
tb(4, "Pour qui, et pourquoi ?", C4 % 28, [
 pt(0, "« L'ablution doit être faite uniquement en vue de Dieu Très Haut »"),
 pt(1, "« … dans l'espoir d'obtenir Son agrément et Sa récompense et d'être, par cette pratique, purifié des fautes commises »"),
 cit(3, "فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ", None, "« la perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met »")], [
 "Tu ne te laves pas seulement pour être propre. Tu te laves pour Dieu, parce qu'il nous l'a demandé.",
 "Et tu espères qu'il acceptera, qu'il te récompensera, et qu'il effacera tes fautes.",
 "Dis-toi que tu te prépares à parler à ton Seigneur, et à te tenir devant lui.",
 "Plus ton intention est bonne, plus ce que tu fais est bien fait."]),
dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["mains", 1, 0], ["bouche", 2, 0], ["nez", 2, 1.2], ["visage", 3, 0], ["bras", 4, 0], ["tete", 5, 0], ["oreilles", 5, 1.2], ["pieds", 6, 0]])],
 s="رِسَالَة, chapitre 4, p. 25-27. Dessins d'après Healthicons, Font Awesome, Game-icons", d=[
 ("Cinquième partie. À toi de jouer ! Fais tous les gestes avec moi, dans l'ordre.", 0.8),
 ("Je me lave les mains.", 2.5),
 ("La bouche, puis le nez.", 2.5),
 ("Le visage, en entier.", 2.5),
 ("Les bras, jusqu'aux coudes : le droit, puis le gauche.", 2.5),
 ("La tête, puis les oreilles.", 2.5),
 ("Et les pieds : le droit, puis le gauche.", 2.5)]),
]
T += fin(7, 5, "رِسَالَة, chapitre 4, p. 26-27", [
 ("Que veut dire le mot الوُضُوء ?", "L'ablution", "Que veut dire le mot الوُضُوء ?", "L'ablution."),
 ("Jusqu'où lave-t-on les bras ?", "Jusqu'aux coudes inclus", "Jusqu'où lave-t-on les bras ?", "Jusqu'aux coudes inclus."),
 ("Lave-t-on la tête ?", "Non, on y passe les mains mouillées", "Lave-t-on la tête ?", "Non. On y passe seulement les mains mouillées.")], [
 ("S'entraîner aux ablutions, en suivant les dessins", "Entraîne-toi aux ablutions, en suivant la vidéo."),
 ("Retenir le mot الوُضُوء", "Et retiens le mot الوُضُوء.")],
 ("Chapitre 5 : le grand lavage", "Dans la leçon huit, nous parlerons du grand lavage."), "رِسَالَة, chapitres 4 et 5, p. 25-28")

SOURCES = sources("chapitre 4", ["فَيَغْسِلُ يَدَيْهِ قَبْلَ أَنْ يُدْخِلَهُمَا فِي الإِنَاءِ ثَلَاثًا", "فَيُمَضْمِضُ فَاهُ ثَلَاثًا", "ثُمَّ يَسْتَنْشِقُ بِأَنْفِهِ المَاءَ وَيَسْتَنْثِرُهُ ثَلَاثًا", "يَغْسِلُ وَجْهَهُ هَكَذَا ثَلَاثًا", "ثُمَّ يَغْسِلُ يَدَهُ اليُمْنَى ثَلَاثًا أَوِ اثْنَتَيْنِ", "ثُمَّ يَغْسِلُ اليُسْرَى كَذَلِكَ", "ثُمَّ يَمْسَحُ بِهِمَا رَأْسَهُ", "ثُمَّ يَمْسَحُ أُذُنَيْهِ ظَاهِرَهُمَا وَبَاطِنَهُمَا", "ثُمَّ يَغْسِلُ رِجْلَيْهِ", "أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", "اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ"])
RELECTEUR = """- **Décision du propriétaire** : après les ablutions, on garde la forme longue de la shahada, car c'est celle du livre.
- **À vérifier en priorité, car c'est de la pratique** : l'ordre des gestes. Le découpage en sept gestes est de nous ; l'ordre est celui du livre.
- Se nettoyer après les toilettes : dit simplement, sans dessin. Est-ce assez clair ?
- « Les mains au début » sont une sunna. La note 3 de la page 26 dit que le deuxième et le troisième lavage sont seulement recommandés. La leçon ne le dit pas.
- « Le Prophète nous a mis en garde contre des talons mal lavés » : nos mots pour le hadith cité dans le livre, p. 27.""" + REGLES
