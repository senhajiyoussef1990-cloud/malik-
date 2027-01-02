# Leçon 6. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 6, "Se préparer à prier"
PLAN = ["Rappel", "Refaire l'ablution", "Laver tout le corps", "L'eau", "L'endroit et les vêtements"]
C2, C3 = "رِسَالَة, chapitre 2, p. %s. " + B, "رِسَالَة, chapitre 3, p. %s. " + B
T = debut(6, "sixième", "Se préparer<br>à prier", "chapitres 2 et 3", [
 "Tu sais maintenant ce que croit le musulman. Nous commençons la deuxième partie du cours : se purifier, pour pouvoir prier.",
 "À la fin de cette leçon, tu sauras quand il faut se laver, avec quelle eau, et où l'on peut prier."]) + [
rappel(6, "رِسَالَة, chapitre 1, p. 20-21", [
 ("Que veut dire le mot نِيَّة ?", "L'intention", "Que veut dire le mot نِيَّة ?", "L'intention."),
 ("Qui écrit ce que nous faisons ?", "Des anges", "Et qui écrit ce que nous faisons ?", "Des anges.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, titre du chapitre 3", [
 mot(0, "الطَّهَارَة", "at-tahâra", "la pureté, la propreté pour prier"), rep(1)], [
 ("Le mot de cette leçon est الطَّهَارَة. C'est la pureté : être propre, pour pouvoir prier.", .8),
 ("Écoute, puis répète : الطَّهَارَة.", 3.0), ("Encore une fois : الطَّهَارَة.", 3.0)]),
tb(2, "Deux façons de se laver", "رِسَالَة, titre du chapitre 2, p. 22. " + B, [
 pt(1, "« l'ablution » : on lave certaines parties du corps"),
 pt(2, "« le lavage » : on lave tout le corps")], [
 "Deuxième partie. Pour prier, il y a deux façons de se laver.",
 "La première, c'est l'ablution. On lave seulement certaines parties du corps.",
 "La seconde, c'est le grand lavage. On lave tout le corps.",
 "Les gestes, nous les apprendrons dans les deux prochaines leçons. Aujourd'hui, voyons quand il faut les faire."]),
dict(p=2, h="Quand faut-il les refaire ?", e=[
 dict(t="cit", q=3, a="الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ<br>مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ", f="« L'ablution est obligatoire à la suite de la sortie, par l'une des deux issues, d'urine, de fèces ou de vent »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Imagine. Tu as fait tes ablutions ce matin. Maintenant, c'est l'heure de la prière de midi. Est-ce que tu dois les refaire ?", 0.8),
 ("Cela dépend de ce qui s'est passé entre les deux. Il y a trois cas.", 0.6),
 ("Premier cas : ce qui sort du corps.", 0.5),
 ("Tu vas aux toilettes, ou tu as un gaz ? Alors, tu refais tes ablutions. C'est obligatoire.", 0.9)]),
dict(p=2, h="D'autres choses qui sortent du corps", e=[
 dict(t="pt", q=1, x="« un liquide blanc et subtil », à cause du désir : laver, puis refaire l'ablution"),
 dict(t="pt", q=2, x="« un liquide blanc et épais émis immédiatement après la miction. Son émission entraîne la même obligation que l'urine. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("D'autres choses peuvent sortir du corps.", 0.5),
 ("Chez l'homme, un liquide blanc et très fin peut sortir à cause du désir. Il lave toute cette partie du corps, puis il refait l'ablution.", 0.7),
 ("Un liquide blanc et épais peut aussi sortir juste après l'urine. Là encore, on refait l'ablution.", 0.9)]),
dict(p=2, h="Et si cela dure ?", e=[
 dict(t="pt", q=0, x="« Quant au sang menstruiforme, il entraîne l'obligation de l'ablution. »"),
 dict(t="pt", q=2, x="« Pour la femme atteinte de pertes de ce genre et pour l'homme atteint d'incontinence d'urine, l'ablution est recommandée avant chaque prière. »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Chez la femme, du sang peut venir en dehors des règles. Elle aussi refait l'ablution.", 0.7),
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
tb(3, "Quand faut-il laver tout le corps ?", C2 % "22-23", [
 pt(1, "« un liquide jaillissant qui sort au moment de la jouissance majeure »"),
 pt(2, "« pendant le sommeil ou à l'état de veille, tant par l'homme que par la femme »"),
 pt(3, "Après une relation intime, même si aucun liquide n'est sorti")], [
 "Troisième partie : quand l'ablution ne suffit pas. Il y a trois cas où l'on lave tout le corps.",
 "Le premier cas, c'est l'intimité. Quand le liquide du plus grand plaisir sort du corps, on fait le grand lavage.",
 "Éveillé ou endormi, homme ou femme, c'est la même règle.",
 "Après une relation intime, on fait le grand lavage, même si aucun liquide n'est sorti."]),
tb(3, "Ce qu'une relation intime entraîne aussi", C2 % "23", [
 pt(0, "« elle entache de nullité le pèlerinage et le jeûne »")], [
 "Retiens aussi ceci : une relation intime annule le jeûne et le pèlerinage.",
 "Elle entraîne encore d'autres règles, comme celles du mariage. Nous les verrons plus tard, à leur place."]),
dict(p=3, h="Deuxième cas : les règles", e=[
 dict(t="lig", q=0, a="الحَيْضَة", f="« les menstrues »", s="Les règles de la femme"),
 dict(t="pt", q=2, x="« Quand la femme voit le liquide blanchâtre dont l'écoulement marque la fin des menstrues et, de même, quand elle constate la siccité »"),
 dict(t="pt", q=3, x="« elle doit aussitôt procéder à la purification par lavage »")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("Le deuxième cas, c'est الحَيْضَة : les règles de la femme.", 0.7),
 ("Comment sait-elle que c'est fini ? Il y a deux signes.", 0.5),
 ("Elle voit un liquide presque blanc. Ou bien il n'y a plus rien : c'est sec.", 0.7),
 ("Dès qu'elle voit l'un de ces deux signes, elle se lave. Même si c'est après un jour, ou après une heure.", 0.9)]),
dict(p=3, h="Et si le sang revient ?", e=[
 dict(t="pt", q=1, x="« elle devra s'abstenir de prier. Quand cet écoulement aura cessé, elle procédera au lavage et priera. »"),
 dict(t="pt", q=2, x="« Si l'écoulement sanguin persiste, la femme devra attendre quinze jours »"),
 dict(t="pt", q=3, x="« elle procédera alors à la purification par lavage, jeûnera, priera »")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("Et si le sang revient ?", 0.5),
 ("Alors, elle ne prie pas. Quand le sang s'arrête, elle se lave, et elle prie.", 0.7),
 ("Et s'il ne s'arrête pas ? Elle attend quinze jours.", 0.6),
 ("Après ces quinze jours, elle se lave, elle jeûne et elle prie.", 0.9)]),
dict(p=3, h="Troisième cas : après un accouchement", e=[
 dict(t="lig", q=0, a="النِّفَاس", f="« les lochies »", s="Le sang qui vient après un accouchement"),
 dict(t="pt", q=1, x="« … même très peu après ce dernier, la femme procédera à sa purification par lavage et fera la prière. »"),
 dict(t="pt", q=2, x="« si cet écoulement sanguin persiste, elle attendra soixante jours, puis procédera à la purification par lavage »")],
 s="رِسَالَة, chapitre 2, p. 23. " + B, d=[
 ("Le troisième cas, c'est النِّفَاس : le sang qui vient après un accouchement.", 0.7),
 ("Dès que ce sang s'arrête, même très vite, la femme se lave, et elle prie.", 0.7),
 ("Et s'il continue ? Elle attend soixante jours, puis elle se lave.", 0.9)]),
dict(p=4, h="Pourquoi ?", e=[
 dict(t="cit", q=1, a="وَالمُصَلِّي يُنَاجِي رَبَّهُ", f="« Celui qui prie confie les secrets de son cœur à son Seigneur. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Quatrième partie : l'eau. Mais d'abord, pourquoi se laver avant de prier ?", 0.6),
 ("Parce que, quand tu pries, tu parles à ton Seigneur. Tu lui confies les secrets de ton cœur.", 0.6),
 ("C'est un moment important. Alors, avant, on se prépare.", 0.9)]),
dict(p=4, h="Quelle eau ?", e=[
 dict(t="cit", q=1, a="وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ<br>وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ<br>طَيِّبٌ طَاهِرٌ مُطَهِّرٌ", f="« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Alors, quelle eau peux-tu utiliser ?", 0.7),
 ("L'eau de la pluie, l'eau d'un puits, l'eau d'une source, et même l'eau de la mer.", 0.6),
 ("Elles sont pures, et elles te purifient pour la prière.", 0.9)]),
tb(4, "Si l'eau a changé", C3 % "24", [
 pt(0, "« L'eau dont la couleur est altérée par un corps pur qui s'y est intégré est pure, mais non purifiante »"),
 pt(1, "« L'eau altérée par la présence d'un corps impur n'est pas pure. »"),
 pt(2, "« Exception est faite pour l'eau dont la couleur est altérée par la terre qui la contient. »")], [
 "Et si quelque chose de propre a changé la couleur de l'eau ? Elle reste pure, mais elle ne purifie plus : on ne s'en sert pas pour l'ablution.",
 "Si c'est quelque chose de sale qui l'a changée, l'eau n'est plus pure du tout. Et un peu d'eau devient impure, même avec un peu de saleté.",
 "Il y a une exception : si c'est la terre où elle se trouve qui a changé sa couleur, tu peux l'utiliser."]),
dict(p=4, h="Sans gaspiller", e=[
 dict(t="cit", q=1, a="وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ", f="C'est une sunna « d'user de peu d'eau tout en accomplissant rigoureusement les pratiques de la purification par lavage ».")],
 s="رِسَالَة, chapitre 3, p. 24. Texte arabe : سُنَّة. La traduction Bercher écrit : « recommandé »", d=[
 ("Mais attention : on ne gaspille pas !", 0.6),
 ("Prendre peu d'eau, et bien se laver quand même, c'est une سُنَّة.", 0.6),
 ("Tu te souviens de ce mot ? C'est l'exemple du Prophète. Nous le suivons.", 0.9)]),
tb(4, "L'exemple du Prophète", "رِسَالَة, chapitre 3, p. 24, et note 5. " + B, [
 pt(1, "L'ablution : « à peu près un demi-litre »"),
 pt(2, "Le grand lavage : quatre fois plus")], [
 "Combien d'eau le Prophète prenait-il ?",
 "Pour l'ablution, à peu près un demi-litre. C'est une petite bouteille.",
 "Et pour laver tout son corps, quatre fois plus : environ deux litres."]),
tb(5, "Un endroit propre, des vêtements propres", C3 % "24", [
 cit(1, "وَطَهَارَةُ البُقْعَةِ لِلصَّلَاةِ وَاجِبَةٌ<br>وَكَذَلِكَ طَهَارَةُ الثَّوْبِ", "wa tahâratou l-bouq‘ati li-s-salâti wâjiba<br>wa kadhâlika tahâratou th-thawb", "« La pureté de l'endroit où l'on fait la prière est obligatoire ainsi que celle des vêtements »"),
 pt(3, "Un autre avis : c'est une sunna renforcée")], [
 "Cinquième partie : l'endroit et les vêtements.",
 "Ton corps est propre. L'endroit où tu pries doit l'être aussi, et tes vêtements également.",
 "C'est obligatoire.",
 "Il existe un autre avis : ce serait une سُنَّة très importante."]),
tb(5, "Où l'on ne prie pas", C3 % "24-25", [
 pt(1, "« sur la chaussée des routes »"),
 pt(2, "« dans les parcs où sont rassemblés les chameaux pour l'abreuvoir »"),
 pt(3, "« sur les dépôts d'immondices, dans les lieux d'abattage »"),
 pt(4, "« dans les bains, quand on n'est pas sûr de leur pureté »")], [
 "Il y a des endroits où il est interdit de prier.",
 "Au milieu de la route, là où les gens passent.",
 "Là où les chameaux se rassemblent pour boire.",
 "Là où l'on jette les ordures, et là où l'on abat les animaux.",
 "Et dans les bains publics, quand on n'est pas sûr qu'ils soient propres."]),
tb(5, "Et encore trois endroits", C3 % "24-25", [
 pt(0, "« sur le toit de la Maison sacrée de Dieu [la Ka'ba] »"),
 pt(1, "« dans les cimetières des infidèles ou dans leurs églises »")], [
 "On ne prie pas non plus sur le toit de الكَعْبَة, à La Mecque.",
 "Ni dans les cimetières de ceux qui ne sont pas musulmans, ni dans leurs églises."]),
tb(5, "Les vêtements de l'homme", "رِسَالَة, chapitre 3, p. 25, et note 1. " + B, [
 pt(1, "« une pièce d'étoffe qui cache [ses parties honteuses] » : « Du nombril au genou »"),
 pt(2, "« Il est blâmable qu'il prie avec un vêtement qui laisse ses épaules complètement nues. »"),
 pt(3, "« s'il le fait, il n'est point tenu de recommencer sa prière »")], [
 "Comment s'habiller pour prier ? Commençons par l'homme.",
 "Il porte au moins un vêtement qui le couvre, du nombril jusqu'aux genoux.",
 "Il couvre aussi ses épaules. Prier les épaules nues, ce n'est pas bien.",
 "Mais s'il l'a fait, il ne recommence pas sa prière."]),
tb(5, "Les vêtements de la femme", C3 % "25", [
 pt(0, "« une tunique épaisse et longue qui lui couvrira le dessus des pieds »"),
 pt(1, "« elle aura un voile pour cacher ses cheveux et son cou »"),
 pt(2, "« Elle touchera le sol avec les paumes des mains, tout comme l'homme, dans la prosternation. »")], [
 "La femme porte au moins une robe épaisse et longue, qui couvre aussi le dessus de ses pieds.",
 "Elle porte aussi un voile, qui cache ses cheveux et son cou.",
 "Ses mains, elle les pose directement sur le sol quand elle se prosterne, tout comme l'homme."]),
] + fin(6, 5, "رِسَالَة, chapitres 2 et 3, p. 22-25", [
 ("Que veut dire le mot الطَّهَارَة ?", "La pureté", "Que veut dire le mot الطَّهَارَة ?", "La pureté."),
 ("Peut-on se laver avec l'eau de la mer ?", "Oui, elle est pure et purifiante", "Peut-on se laver avec l'eau de la mer ?", "Oui. Elle est pure, et elle purifie."),
 ("Tu as dormi profondément : que fais-tu avant de prier ?", "Je refais l'ablution", "Tu as dormi profondément. Que fais-tu avant de prier ?", "Je refais l'ablution.")], [
 ("Choisir chez toi un endroit propre pour prier", "Choisis chez toi un endroit propre, où tu pourras prier."),
 ("Retenir le mot الطَّهَارَة", "Et retiens le mot الطَّهَارَة.")],
 ("Chapitre 4 : les ablutions, geste par geste", "Dans la leçon sept, nous apprendrons l'ablution, geste par geste."), "رِسَالَة, chapitres 2 à 4, p. 22-25")

SOURCES = sources("chapitre 3") + '''

**Risâla, chapitre 2**
> الوُضُوءُ يَجِبُ لِمَا يَخْرُجُ مِنْ أَحَدِ المَخْرَجَيْنِ مِنْ بَوْلٍ أَوْ غَائِطٍ أَوْ رِيحٍ
> وَيَجِبُ الوُضُوءُ مِنْ زَوَالِ العَقْلِ بِنَوْمٍ مُسْتَثْقَلٍ أَوْ إِغْمَاءٍ أَوْ سُكْرٍ أَوْ تَخَبُّطِ جُنُونٍ

**Risâla, chapitre 3**
> وَالمُصَلِّي يُنَاجِي رَبَّهُ
> وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ طَيِّبٌ طَاهِرٌ مُطَهِّرٌ
> وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ'''
RELECTEUR = '''- **Décision du propriétaire** : les sujets intimes sont dits simplement, avec pudeur, et sans dessin. Est-ce assez clair pour un adulte converti ?
- **Décision du propriétaire** : les endroits où l'on ne prie pas sont tous cités, comme dans le livre, y compris les cimetières et les églises.
- La durée de quinze jours, puis de soixante jours après un accouchement, est celle du livre. Le livre parle aussi de huit ou dix jours entre deux périodes ; la note 5 de la page 23 dit que l'avis répandu est quinze jours. La leçon ne le dit pas. Convient-il ?
- Le lavage à la fin du sang hors règles (اسْتِحَاضَة) est discuté (note 4, p. 22). La leçon ne le dit pas.
- La femme qui se touche : le livre dit que les savants divergent ; la note 2 donne comme avis retenu que l'ablution n'est pas à refaire.
- Une petite quantité d'eau : la note 4 de la page 24 nuance la règle du livre. Faut-il le dire ?
- « Environ deux litres » est notre calcul : quatre fois le demi-litre de la note 5.''' + REGLES
