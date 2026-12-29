# Leçon 1. Règle : tout le contenu vient d'un livre cité, avec la page. Le professeur ne fait que lire, relier et faire répéter.
# Chaque tableau : p = partie du plan ; e = éléments à l'écran (q = numéro de la phrase qui les fait apparaître) ; d = ce qui est dit, puis le silence.
# Les versets sont affichés, jamais récités par la voix de synthèse.
NUMERO, TITRE = 1, "Pourquoi apprendre sa religion, et comment"
PLAN = ["Le livre que nous suivons", "La place du savoir", "Ce que l'on va apprendre", "Pratique : le salut", "Révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue sur la chaîne")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue sur la chaîne.", .8)]),
dict(p=0, h="Tu es au bon endroit", e=[
 dict(t="pt", q=0, x="Tu es curieux"),
 dict(t="pt", q=1, x="Tu viens de te convertir"),
 dict(t="pt", q=2, x="Tu veux réapprendre ta religion")], d=[
 ("Si tu es curieux,", 0.25),
 ("si tu viens de te convertir,", 0.25),
 ("ou si tu veux tout simplement réapprendre ta religion, tu es au bon endroit.", 0.7),
 ("Ici, on apprend l'islam depuis le début, pas à pas. Tu n'as besoin de rien savoir avant. Nous suivons l'islam sunnite, selon l'école malikite.", 0.5),
 ("À chaque leçon, je t'explique une chose avec des mots simples, puis on s'entraîne ensemble.", 0.8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 1", x="Pourquoi apprendre<br>sa religion, et comment", s="Lecture guidée de la رِسَالَة d'Ibn Abî Zayd al-Qayrawânî")], d=[
 ("Dans cette première leçon, nous découvrons notre livre : الرِّسَالَة. Et nous apprenons à saluer.", .9)]),
dict(p=1, h="L'auteur", e=[
 dict(t="lig", q=0, a="ابْنُ أَبِي زَيْدٍ القَيْرَوَانِيّ", f="Son nom", s="Né vers 922, mort en 996 (an 386 du calendrier musulman)"),
 dict(t="lig", q=1, a="القَيْرَوَان", f="Sa ville", s="Au dixième siècle, l'un des foyers du monde islamique"),
 dict(t="lig", q=3, a="مَالِكُ بْنُ أَنَس", f="L'école suivie", s="Un grand savant, né et mort à المَدِينَة. Auteur de المُوَطَّأ")],
 s="Avant-propos de L. Bercher, p. 6-7, et note p. 11", d=[
 ("Première partie. Avant de commencer, je te présente celui que nous allons suivre. Il s'appelle ابْنُ أَبِي زَيْدٍ القَيْرَوَانِيّ.", 0.5),
 ("Il est né il y a plus de mille ans, et il a passé la plus grande partie de sa vie à القَيْرَوَان, une ville de Tunisie.", 0.6),
 ("C'était un grand savant de l'école malikite. On l'appelait même le petit مَالِك ! Des élèves venaient de très loin pour l'écouter.", 0.6),
 ("Et qui était مَالِكُ بْنُ أَنَس ? Un grand savant de المَدِينَة. C'est de son nom que vient le mot malikite.", 0.6),
 ("À sa mort, il a été enterré dans sa propre maison.", 0.9)]),
dict(p=1, h="Pour qui ce livre a-t-il été écrit ?", e=[
 dict(t="pt", q=1, x="À la demande d'un enseignant de Tunis, qui instruisait des adultes et des enfants"),
 dict(t="cit", q=2, f="« Il contient des enseignements qui, s'il plaît à Dieu, profiteront aux enfants désireux d'acquérir ces notions et aux adultes qui en ont besoin. »")],
 s="Avant-propos, p. 7. رِسَالَة, postface. "+B, d=[
 ("Pourquoi a-t-il écrit ce livre ?", 0.5),
 ("Un enseignant de Tunis le lui a demandé. Il avait pour élèves des enfants et des adultes, et il voulait un livre qu'ils puissent comprendre.", 0.6),
 ("Ce livre s'appelle الرِّسَالَة. Il est fait pour ceux qui commencent, petits et grands.", 0.6),
 ("Plus de mille ans après, on apprend encore avec lui. Et c'est ce que nous allons faire ensemble.", 0.6),
 ("Maintenant, place au cours ! Je vais t'expliquer avec des mots simples. Les mots exacts du livre seront à l'écran, avec la page.", 0.9)]),
dict(p=1, h="Deux marques de respect", e=[
 dict(t="lig", q=0, a="سُبْحَانَهُ وَتَعَالَى", f="Après le nom d'Allah", s="Gloire à lui, le Très-Haut"),
 dict(t="lig", q=1, a="صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ", f="Après le nom de Muhammad", s="Que Dieu le bénisse et lui accorde le salut"),
 dict(t="lig", q=2, a="عَلَيْهِ السَّلَام", f="Une formule plus courte", s="Que la paix soit sur lui")],
 s="Formules employées dans le texte arabe de la رِسَالَة", d=[
 ("Avant de continuer, voici deux marques de respect. Quand on dit اللَّه, on ajoute : سُبْحَانَهُ وَتَعَالَى. C'est-à-dire : gloire à lui, le Très-Haut.", 0.7),
 ("Quand on dit مُحَمَّد, on ajoute : صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ. C'est-à-dire : que Dieu le bénisse et lui accorde le salut.", 0.7),
 ("On entend aussi une formule plus courte : عَلَيْهِ السَّلَام. Que la paix soit sur lui.", 0.7),
 ("Tu entendras ces mots dans nos leçons.", 0.9)]),
dict(p=1, h="Deux mots à connaître", e=[
 dict(t="lig", q=1, a="الوَاجِب", f="L'obligation", s="Ce que l'on doit faire"),
 dict(t="lig", q=2, a="السُّنَّة", f="La sunna", s="Ce que faisait le Prophète, et que l'on suit")],
 s="رِسَالَة, introduction de l'auteur, p. 10-11. "+B, d=[
 ("Voici maintenant deux mots importants. Tu les entendras dans toutes nos leçons.", 0.5),
 ("Le premier est الوَاجِب, l'obligation.", 0.5),
 ("Le deuxième est السُّنَّة. Ce sont deux sortes d'actes. Voyons-les un par un.", 0.9)]),
dict(p=1, h="1. L'obligation", e=[
 dict(t="mot", q=0, a="الوَاجِب", f="« acte qui entraîne approbation quand on le fait<br>et désapprobation quand on s'en abstient »")],
 s="Note du livre, p. 10. "+B, d=[
 ("الوَاجِب, c'est ce qui est obligatoire. Dieu nous le demande, dans le Coran, ou par la bouche de son Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ.", 0.7),
 ("Si on le fait, on est approuvé. Si on ne le fait pas, on est désapprouvé.", 0.7),
 ("Par exemple, les cinq prières de chaque jour.", 0.9)]),
dict(p=1, h="2. La sunna", e=[
 dict(t="mot", q=0, a="السُّنَّة", f="« Un acte a le caractère de sunna quand, sans être wâjib,<br>il a été fait habituellement et publiquement<br>par le Prophète »")],
 s="Note du livre, p. 11. "+B, d=[
 ("La سُنَّة, c'est ce que le Prophète, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ, faisait souvent, devant tout le monde, sans que ce soit obligatoire.", 0.7),
 ("Alors, nous le faisons aussi, pour suivre son exemple.", 0.9)]),
dict(p=1, h="Pour bien retenir", e=[
 dict(t="lig", q=1, a="وَاجِب", f="Répondre au salut", s="C'est obligatoire"),
 dict(t="lig", q=2, a="سُنَّة", f="Saluer le premier", s="C'est une sunna")],
 s="رِسَالَة, chapitre 43, p. 130", d=[
 ("Prenons un exemple, que nous verrons à la fin de cette leçon : le salut.", .5),
 ("Répondre au salut, c'est obligatoire.", .5),
 ("Saluer le premier, c'est une سُنَّة.", .7),
 ("Dans chaque leçon, je te dirai donc si un geste est obligatoire, ou si c'est une سُنَّة.", .9)]),
dict(p=2, h="Le savoir, dans le Coran", e=[
 dict(t="cit", q=1, a="ٱقۡرَأۡ بِٱسۡمِ رَبِّكَ ٱلَّذِي خَلَقَ ۝١ خَلَقَ ٱلۡإِنسَٰنَ مِنۡ عَلَقٍ ۝٢ ٱقۡرَأۡ وَرَبُّكَ ٱلۡأَكۡرَمُ ۝٣ ٱلَّذِي عَلَّمَ بِٱلۡقَلَمِ ۝٤ عَلَّمَ ٱلۡإِنسَٰنَ مَا لَمۡ يَعۡلَمۡ ۝٥", f="« Lis, au nom de ton Seigneur qui a créé, qui a créé l'homme d'une adhérence. Lis ! Ton Seigneur est le Très Noble, qui a enseigné par la plume, a enseigné à l'homme ce qu'il ne savait pas. »", qf=2)],
 s="Coran, sourate 96, versets 1 à 5. Trad. M. Hamidullah", d=[
 ("Deuxième partie : pourquoi apprendre ? Commençons par le Coran. C'est la parole de Dieu.", 0.5),
 ("Une sourate, c'est un chapitre du Coran. Voici le début de la sourate quatre-vingt-seize. Écoute, en suivant le texte à l'écran.", 0.9),
 ("@096001-096005", 1.2),
 ("En voici le sens : « Lis, au nom de ton Seigneur qui a créé, qui a créé l'homme d'une adhérence. Lis ! Ton Seigneur est le Très Noble, qui a enseigné par la plume, a enseigné à l'homme ce qu'il ne savait pas. »", 1),
 ("Retiens ceci : c'est اللَّه, سُبْحَانَهُ وَتَعَالَى, qui a appris à l'homme ce qu'il ne savait pas.", 0.9)]),
dict(p=2, h="« La plus méritoire des œuvres »", e=[
 dict(t="cit", q=1, a="وَالعِلْمُ أَفْضَلُ الأَعْمَالِ", f="« S'adonner à la science est la plus méritoire des œuvres. »"),
 dict(t="cit", q=2, a="وَالعِلْمُ دَلِيلٌ إِلَى الخَيْرَاتِ وَقَائِدٌ إِلَيْهَا", f="« La science est un guide qui conduit au bien. »")],
 s="رِسَالَة, chapitre 45, p. 137. "+B, d=[
 ("Est-ce qu'apprendre, cela compte vraiment ?", 0.6),
 ("Oui. Apprendre, c'est la meilleure des actions !", 0.7),
 ("Pourquoi ? Parce que le savoir est un guide. Il te conduit vers le bien.", 0.9)]),
dict(p=2, h="Quelle science ?", e=[
 dict(t="cit", q=1, f="« La meilleure des sciences, la plus méritoire, est celle qui rapproche le plus de Dieu, c'est celle de la religion de Dieu et de ses préceptes. »"),
 dict(t="cit", q=2, f="Bien le comprendre, puis « s'appliquer à l'observer et à le mettre en pratique. »")],
 s="رِسَالَة, chapitre 45, p. 136-137. "+B, d=[
 ("Mais apprendre quoi ?", 0.5),
 ("Le plus beau savoir, c'est celui qui te rapproche de Dieu : connaître sa religion, et ce qu'il nous demande.", 0.7),
 ("Et comment faire ? D'abord, on comprend. Ensuite, on met en pratique. C'est ce que nous ferons ici.", 0.9)]),
dict(p=2, h="Est-ce une obligation ?", e=[
 dict(t="cit", q=1, a="طَلَبُ العِلْمِ فَرِيضَةٌ عَامَّةٌ يَحْمِلُهَا مَنْ قَامَ بِهَا", f="« La recherche de la science est une obligation d'institution divine de caractère général. Ceux qui la remplissent en déchargent les autres… »"),
 dict(t="cit", q=2, f="« …sauf en ce qui concerne les connaissances indispensables à tout fidèle. »")],
 s="رِسَالَة, chapitre 40, p. 121. "+B, d=[
 ("Est-ce que tout le monde doit apprendre ?", 0.6),
 ("Devenir un grand savant, non. Quand certains le font, les autres n'y sont plus obligés.", 0.7),
 ("Mais il y a des choses que chaque musulman doit savoir. Ce sont elles que nous allons apprendre.", 0.9)]),
dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="عِلْم", f="la science, le savoir"), dict(t="rep", q=1)],
 s="Mot tiré des passages lus", d=[
 ("Voici le mot à retenir : عِلْم. C'est la science, le savoir.", 0.8),
 ("Écoute, puis répète : عِلْم.", 3),
 ("Encore une fois : عِلْم.", 3)]),
dict(p=3, h="La demande faite à l'auteur", e=[
 dict(t="tri", q=0, m=[("الأَلْسِنَة", "« ce que les langues<br>doivent prononcer »", 1), ("القُلُوب", "« ce que les cœurs<br>doivent croire »", 2), ("الجَوَارِح", "« ce que les membres<br>doivent faire »", 3)])],
 s="رِسَالَة, introduction de l'auteur, p. 10. "+B, d=[
 ("Troisième partie : qu'allons-nous apprendre ? Il y a trois sortes de choses.", 0.5),
 ("La première, c'est ce que dit ta langue.", 0.5),
 ("La deuxième, c'est ce que croit ton cœur : la foi.", 0.5),
 ("La troisième, c'est ce que fait ton corps. Par exemple, la prière.", 0.7),
 ("Ce que l'on dit, ce que l'on croit, ce que l'on fait. Voilà tout ce que nous allons apprendre.", 0.9)]),
dict(p=3, h="Une image de l'auteur", e=[
 dict(t="cit", q=1, a="وَاعْلَمْ أَنَّ خَيْرَ القُلُوبِ أَوْعَاهَا لِلْخَيْرِ", f="« Sache que l'esprit le meilleur est celui qui a le plus de capacité pour recevoir la vertu. »"),
 dict(t="cit", q=2, f="« Ce qui est appris dans l'enfance est aussi durable que la gravure sur la pierre. »")],
 s="رِسَالَة, introduction de l'auteur, p. 11. "+B, d=[
 ("Sais-tu quel est le meilleur des cœurs ?", 0.6),
 ("C'est celui qui contient le plus de bien. Alors, remplis le tien !", 0.7),
 ("Et les enfants ? Ce qu'on apprend quand on est petit, c'est comme une gravure dans la pierre : cela ne s'efface pas.", 0.9)]),
dict(p=3, h="L'ordre du livre", e=[
 dict(t="pt", q=1, x="Chapitre 1 : ce que la bouche exprime et ce que le cœur croit"),
 dict(t="pt", q=2, x="Chapitres 2 à 7 : la purification"),
 dict(t="pt", q=3, x="Chapitres 8 à 22 : la prière"),
 dict(t="pt", q=4, x="Chapitres 23 à 28 : le jeûne, l'aumône obligatoire, le pèlerinage"),
 dict(t="pt", q=5, x="Chapitres 41 à 45 : le comportement de tous les jours")],
 s="رِسَالَة, table des matières, p. 141-144. "+B, d=[
 ("Voici maintenant l'ordre de nos leçons.", 0.4),
 ("D'abord la foi : ce que la bouche exprime et ce que le cœur croit.", 0.4),
 ("Ensuite, la purification : comment se laver avant de prier.", 0.4),
 ("Puis la prière, geste par geste.", 0.4),
 ("Puis le jeûne, l'aumône obligatoire, c'est-à-dire ce que l'on donne aux pauvres, et le pèlerinage.", 0.4),
 ("Et plus loin, la vie de tous les jours : la politesse, la nourriture et le salut.", 0.6),
 ("Justement, prenons tout de suite un point pratique.", 0.8)]),
dict(p=4, h="Deux règles", e=[
 dict(t="cit", q=1, a="وَرَدُّ السَّلَامِ وَاجِبٌ<br>وَالِابْتِدَاءُ بِهِ سُنَّةٌ مُرَغَّبٌ فِيهَا", f="« Répondre au salut est d'obligation divine », et l'adresser le premier est une sunna recommandée.")],
 s="رِسَالَة, chapitre 43, p. 130. Texte arabe : سُنَّة. La traduction Bercher écrit : « tradition »", d=[
 ("Quatrième partie : la pratique. Nous apprenons le salut.", 0.5),
 ("Quand tu rencontres quelqu'un, sois le premier à saluer. C'est une سُنَّة recommandée.", 0.7),
 ("Et si c'est lui qui te salue ? Là, tu dois répondre. C'est obligatoire.", 0.9)]),
dict(p=4, h="Saluer", e=[
 dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُم", f="« Que le salut soit sur vous »"), dict(t="rep", q=1)],
 s="رِسَالَة, chapitre 43, p. 130. "+B, d=[
 ("Voici comment saluer : السَّلَامُ عَلَيْكُم. Cela veut dire : que le salut soit sur vous.", 0.8),
 ("À toi. Répète : السَّلَامُ عَلَيْكُم.", 4),
 ("Encore une fois : السَّلَامُ عَلَيْكُم.", 4)]),
dict(p=4, h="Répondre", e=[
 dict(t="mot", q=0, a="وَعَلَيْكُمُ السَّلَام", f="« Et sur vous le salut »"), dict(t="rep", q=1)],
 s="رِسَالَة, chapitre 43, p. 130. "+B, d=[
 ("Et l'on répond : وَعَلَيْكُمُ السَّلَام. C'est-à-dire : et sur vous le salut.", 0.8),
 ("À toi. Répète : وَعَلَيْكُمُ السَّلَام.", 4),
 ("Encore une fois : وَعَلَيْكُمُ السَّلَام.", 4)]),
dict(p=4, h="La réponse la plus complète", e=[
 dict(t="mot", q=1, a="وَعَلَيْكُمُ السَّلَامُ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="« Et sur vous le salut, la miséricorde de Dieu et ses bénédictions »"), dict(t="rep", q=3)],
 s="رِسَالَة, chapitre 43, p. 130. "+B, d=[
 ("Tu veux donner une réponse encore plus belle ? Voici la plus complète.", 0.5),
 ("وَعَلَيْكُمُ السَّلَامُ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 0.8),
 ("Cela veut dire : et sur vous le salut, la miséricorde de Dieu et ses bénédictions. La miséricorde de Dieu, c'est sa grande bonté.", 0.7),
 ("À toi. Répète lentement : وَعَلَيْكُمُ السَّلَامُ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 6)]),
dict(p=4, h="Qui salue le premier ?", e=[
 dict(t="pt", q=1, x="« L'homme monté doit saluer le piéton »"),
 dict(t="pt", q=2, x="« Le piéton doit saluer celui qui est assis »"),
 dict(t="pt", q=3, x="Dans un groupe, le salut d'une seule personne suffit pour tous")],
 s="رِسَالَة, chapitre 43, p. 130. "+B, d=[
 ("Mais qui doit saluer le premier ?", 0.5),
 ("Celui qui est sur une monture, un cheval par exemple, salue celui qui marche.", 0.5),
 ("Celui qui marche salue celui qui est assis.", 0.5),
 ("Et dans un groupe, si une seule personne salue, cela suffit pour tout le groupe. Il en va de même pour la réponse.", 0.9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Quel livre étudions-nous ?", y="الرِّسَالَة"),
 dict(t="qu", q=3, r=4, x="Quelles sont les trois parties de ce que l'on apprend ?", y="La langue, le cœur, les membres"),
 dict(t="qu", q=5, r=6, x="Saluer, répondre : lequel est obligatoire ?", y="Répondre")],
 s="Réponses : رِسَالَة, p. 10 et 130", d=[
 ("Terminons par trois questions. Je te laisse à chaque fois un moment pour répondre.", .6),
 ("Première question. Quel livre étudions-nous ?", 4.0), ("La réponse : الرِّسَالَة.", .8),
 ("Deuxième question. Quelles sont les trois parties de ce que l'on apprend ?", 5.0), ("La langue, le cœur et les membres.", .8),
 ("Troisième question. Saluer le premier ou répondre au salut : lequel est obligatoire ?", 5.0), ("C'est la réponse au salut.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Répéter le mot عِلْم"),
 dict(t="pt", q=2, x="Répéter le salut et sa réponse"),
 dict(t="suite", q=3, n="Leçon 2", x="Chapitre 1 : « Dieu est une divinité unique »")],
 s="رِسَالَة, chapitre 1, p. 13. "+B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Répète le mot عِلْم, jusqu'à ce qu'il devienne familier.", .5),
 ("Et répète le salut, avec sa réponse.", .6),
 ("Dans la leçon deux, nous ouvrirons le premier chapitre du livre. Il commence par la foi en un Dieu unique.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Coran 96:1**
> ٱقۡرَأۡ بِٱسۡمِ رَبِّكَ ٱلَّذِي خَلَقَ

**Coran 96:2**
> خَلَقَ ٱلۡإِنسَٰنَ مِنۡ عَلَقٍ

**Coran 96:3**
> ٱقۡرَأۡ وَرَبُّكَ ٱلۡأَكۡرَمُ

**Coran 96:4**
> ٱلَّذِي عَلَّمَ بِٱلۡقَلَمِ

**Coran 96:5**
> عَلَّمَ ٱلۡإِنسَٰنَ مَا لَمۡ يَعۡلَمۡ

**Risâla, chapitre 45**
> وَالعِلْمُ أَفْضَلُ الأَعْمَالِ
> وَالعِلْمُ دَلِيلٌ إِلَى الخَيْرَاتِ وَقَائِدٌ إِلَيْهَا

**Risâla, chapitre 40**
> طَلَبُ العِلْمِ فَرِيضَةٌ عَامَّةٌ يَحْمِلُهَا مَنْ قَامَ بِهَا

**Risâla, introduction**
> وَاعْلَمْ أَنَّ خَيْرَ القُلُوبِ أَوْعَاهَا لِلْخَيْرِ

**Risâla, chapitre 43**
> وَرَدُّ السَّلَامِ وَاجِبٌ وَالِابْتِدَاءُ بِهِ سُنَّةٌ مُرَغَّبٌ فِيهَا
> السَّلَامُ عَلَيْكُمْ وَيَقُولُ الرَّادُّ وَعَلَيْكُمُ السَّلَامُ
> وَعَلَيْكُمُ السَّلَامُ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ'''
RELECTEUR = '''- **Règle du propriétaire (nouvelle)** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les textes arabes en ligne n'ont pas de voyelles : nous les avons ajoutées pour la lecture. Sont-elles justes ?
- Le texte français dit « le salam » ; nous écrivons « le salut » pour éviter la phonétique.
- Le chapitre 43 dit aussi de ne pas saluer en premier les juifs et les chrétiens par cette formule. La leçon n'en parle pas : faut-il l'aborder, et comment ?
- « Tout le monde n'a pas à devenir savant » : ce résumé du chapitre 40 convient-il ?'''
