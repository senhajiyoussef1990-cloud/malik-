# Leçon 30. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 30, "Le pèlerinage (1) : se préparer, et arriver"
PLAN = ['Rappel', "Qu'est-ce que le pèlerinage ?", 'Se mettre en état', 'La phrase du pèlerin', 'Arriver à La Mecque']
C = "رِسَالَة, chapitre 28, p. %s. " + B
T1, T2 = "لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ لَبَّيْكَ لَا شَرِيكَ لَكَ لَبَّيْكَ", "إِنَّ الحَمْدَ وَالنِّعْمَةَ لَكَ وَالمُلْكَ لَا شَرِيكَ لَكَ"
T = [
*debut(30, "trentième", "Le pèlerinage (1)<br>Se préparer", "chapitre 28", [
 f"Chaque année, des gens du monde entier arrivent à La Mecque. Ils ne parlent pas la même langue, mais ils disent tous la même phrase à {DIEU}.",
 "Le pèlerinage demande deux leçons. Aujourd'hui, on se prépare, et on arrive à La Mecque. La prochaine fois, on suit les grands jours."]),
rappel(30, "رِسَالَة, chapitre 27, p. 64", [
 ("La zakat de la fin du jeûne : pour qui ?", "Pour chaque personne", "La zakat de la fin du jeûne, pour qui la donne-t-on ?", "Pour chaque personne de la famille."),
 ("Quel est le meilleur moment ?", "Le matin de la fête, à l'aube", "Et quel est le meilleur moment ?", "Le matin de la fête, à l'aube.")]),
tb(2, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 28, p. 64", [
 lig(1, "الحَجّ", "al-hajj", "Le pèlerinage", "à des jours précis de l'année"),
 lig(2, "العُمْرَة", "al-‘oumra", "La visite, plus courte", "presque toute l'année"), rep(3)], [
 "Deuxième partie. Il y a deux voyages à La Mecque.",
 ("Le grand, à des jours précis de l'année : c'est الحَجّ.", .7),
 ("Le petit, plus court, que l'on peut faire presque toute l'année : c'est العُمْرَة.", .7),
 ("Répète : الحَجّ.", 3.0), ("العُمْرَة.", 3.0)]),
tb(2, "Une fois dans la vie", C % 64, [
 cit(0, "فَرِيضَةٌ عَلَى كُلِّ مَنِ اسْتَطَاعَ<br>إِلَى ذَلِكَ سَبِيلًا", "farîdatoun ‘alâ koulli mani statâ‘a ilâ dhâlika sabîlâ", "« une obligation d'institution divine à la charge de tous ceux qui peuvent s'y rendre »"),
 pt(2, "Une route sûre, de quoi vivre, et la santé")], [
 "Le grand pèlerinage est obligatoire une seule fois dans la vie, pour l'adulte qui le peut.",
 "Pouvoir, qu'est-ce que cela veut dire ?",
 "La route est sûre, tu as assez d'argent pour le voyage, et tu es en bonne santé.",
 "S'il te manque une de ces choses, tu n'as rien à te reprocher."]),
tb(3, "L'état du pèlerin", "Mot tiré du livre, رِسَالَة, chapitre 28, p. 64", [
 mot(1, "الإِحْرَام", "al-ihrâm", "l'état du pèlerin"), rep(3)], [
 "Troisième partie. Avant d'arriver à La Mecque, le pèlerin entre dans un état spécial.",
 ("Cela s'appelle الإِحْرَام.", .7),
 "À partir de ce moment, certaines choses lui sont interdites, jusqu'à la fin.",
 ("Répète : الإِحْرَام.", 3.0)]),
tb(3, "Où commence-t-il ?", C % 64, [
 cit(0, "وَإِنَّمَا يُؤْمَرُ أَنْ يُحْرِمَ مِنَ المِيقَاتِ", "wa innamâ you’marou an youhrima mina l-mîqât", "On ne commence « qu'à partir de points déterminés »"),
 pt(2, "Pour la Syrie, l'Égypte et le Maghreb : « al-Juḥfa »"), pt(3, "Par Médine : « ḏū-l-Ḥulayfa »")], [
 "On ne commence pas n'importe où. Autour de La Mecque, il y a des endroits précis, selon la route par laquelle tu arrives.",
 "On ne les dépasse pas sans être en état de pèlerin.",
 "Pour ceux qui viennent du Maghreb, d'Égypte ou de Syrie, l'endroit est Al Jouhfa.",
 "Pour ceux qui passent par Médine, c'est à la sortie de la ville. En avion, l'équipage prévient souvent avant de le survoler."]),
tb(4, "Me voici", C % 65, [
 cit(1, T1, "Labbayka Llâhoumma labbayk, labbayka lâ charîka laka labbayk", "« Me voici, ô mon Dieu, me voici ! Tu n'as point d'associé, me voici ! »"), rep(3)], [
 ("Quatrième partie. À cet endroit, le pèlerin prie. Et juste après, il dit une phrase célèbre. Voici la première moitié.", .6),
 (T1 + ".", 1.2),
 "Me voici, ô mon Dieu, me voici. Tu n'as pas d'associé, me voici.",
 ("Écoute encore, et répète : " + T1 + ".", 7.0)]),
tb(4, "La seconde moitié", C % 65, [
 cit(0, T2, "Inna l-hamda wa n-ni‘mata laka wa l-moulk, lâ charîka lak", "« À Toi la louange et la grâce et le royaume ! Tu n'as point d'associé ! »"), rep(2)], [
 (T2 + ".", 1.2),
 "La louange est à Toi, les bienfaits sont à Toi, et le royaume aussi. Tu n'as pas d'associé.",
 ("À toi : " + T2 + ".", 7.0),
 "En la disant, il décide dans son cœur : je fais le pèlerinage, ou je fais la visite.",
 "On la répète après les prières, sur les hauteurs, et quand on rencontre d'autres pèlerins."]),
tb(4, "Comment il se prépare", C % 65, [
 cit(0, "وَيُؤْمَرُ أَنْ يَغْتَسِلَ عِنْدَ الإِحْرَامِ قَبْلَ أَنْ يُحْرِمَ<br>وَيَتَجَرَّدَ مِنْ مَخِيطِ الثِّيَابِ", "wa you’marou an yaghtasila ‘inda l-ihrâmi qabla an youhrima wa yatajarrada min makhîti th-thiyâb", "Le lavage, puis « il se dépouillera [à cet effet] de tout vêtement cousu »")], [
 "Avant d'entrer dans cet état, il a fait le grand lavage.",
 "L'homme a aussi enlevé ses habits cousus. Il porte deux grands tissus simples, souvent blancs, et des sandales.",
 "Riche ou pauvre, on ne voit plus la différence."]),
tb(5, "Tourner autour de la Ka'ba", C % 65, [
 geste(1, "يَطُوفُ وَالبَيْتُ عَلَى يَسَارِهِ سَبْعَةَ أَطْوَافٍ", "yatoûfou wa l-baytou ‘alâ yasârihi sab‘ata atwâf", "« en ayant le temple à sa gauche. Ce circuit est de sept tours »")], [
 "Cinquième partie. Le voilà à La Mecque. Le pèlerin entre dans la mosquée, et va vers la pierre noire, dans un coin de la Ka'ba.",
 "S'il le peut, il l'embrasse, ou il la touche. Puis il tourne sept fois autour de la Ka'ba, qui reste à sa gauche.",
 "S'il y a trop de monde, il ne pousse personne. À chaque passage, il dit : اللَّهُ أَكْبَرُ.",
 "À la fin, il prie deux tours."], [["tawaf", 1]]),
tb(5, "Entre Safa et Marwa", C % "65-66", [
 geste(0, "ثُمَّ يَخْرُجُ إِلَى الصَّفَا فَيَقِفُ عَلَيْهِ لِلدُّعَاءِ", "thoumma yakhroujou ila s-safâ fa-yaqifou ‘alayhi li-d-dou‘â’", "« Ṣafā où il se tiendra debout pour prononcer des invocations »"),
 pt(2, "« sept fois »")], [
 "Ensuite, il va à Safa, une petite colline. Il s'arrête, et il demande à Dieu ce qu'il veut.",
 "Puis il marche jusqu'à Marwa, l'autre colline, et il fait la même chose.",
 "Il fait sept trajets. Le premier commence à Safa, le dernier finit à Marwa."], [["safa", 0]]),
*fin(30, 5, "رِسَالَة, chapitre 28, p. 64-67", [
 ("Combien de fois le pèlerinage est-il obligatoire ?", "Une fois dans la vie", "Combien de fois le grand pèlerinage est-il obligatoire ?", "Une seule fois dans la vie."),
 ("Comment s'appelle l'état du pèlerin ?", "الإِحْرَام", "Comment s'appelle l'état du pèlerin ?", "C'est الإِحْرَام."),
 ("Combien de tours autour de la Ka'ba ?", "Sept", "Combien de tours fait-on autour de la Ka'ba ?", "Sept.")],
 [("Apprendre la phrase du pèlerin", "Réécoute la phrase du pèlerin, et apprends-la par cœur."),
  ("Écouter le récit d'une personne qui y est allée", "Et si tu connais une personne qui a fait le voyage, écoute son récit.")],
 ("Chapitre 28, suite : les jours du pèlerinage", "Dans la leçon trente et un, nous partons pour Arafat. Tu suivras le pèlerin, jour après jour."), "رِسَالَة, chapitre 28, p. 64-68")]
SOURCES = sources("chapitre 28", ["وَيُحْرِمُ الحَاجُّ أَوِ المُعْتَمِرُ بِإِثْرِ صَلَاةِ فَرِيضَةٍ أَوْ نَافِلَةٍ", "وَلَا يُغَطِّي رَأْسَهُ فِي الإِحْرَامِ وَلَا يَحْلِقُهُ إِلَّا مِنْ ضَرُورَةٍ"])
RELECTEUR = '''- **À vérifier en priorité** : l'ombrelle (« une ombrelle peut le protéger du soleil ») n'est pas dans le livre. Est-ce juste dans l'école malikite, ou faut-il l'enlever ?
- La femme : le livre dit que son état concerne son visage et ses mains. La note du traducteur ajoute qu'elle peut laisser pendre un tissu devant son visage. La leçon n'en parle pas.
- Les endroits de départ : seuls deux sont nommés. Le livre donne aussi ceux de l'Irak, du Yémen et du Najd. L'avion est ajouté par nous.
- Les deux tissus blancs et les sandales : le livre dit seulement « sans vêtement cousu ».
- La chasse : le livre détaille la réparation. La leçon n'en parle pas.
- Le livre préfère le grand pèlerinage seul (ifrâd) à la visite suivie du pèlerinage (tamattou‘) ou aux deux ensemble (qirân). Ce sera signalé dans la leçon 31.
- La phrase du pèlerin est dite par Muhammad Jumah (OpenDua), dans les mêmes mots que le livre.''' + REGLES
