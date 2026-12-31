# Leçon 24. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 24, "Le jeûne du Ramadan"
PLAN = ['Rappel', "Qu'est-ce que le jeûne ?", 'Quand commence-t-il ?', 'Une journée de jeûne', 'Ce qui le casse, ou non']
C = "رِسَالَة, chapitre 23, p. %s. " + B
T = debut(24, "vingt-quatrième", "Le jeûne du Ramadan", "chapitre 23", [
 f"Pendant un mois, des millions de personnes ne mangent pas et ne boivent pas, du matin au soir. Elles le font pour {DIEU}.",
 "Comment se passe une journée ? Que peut-on faire, et que faut-il éviter ? C'est la leçon d'aujourd'hui."]) + [
rappel(24, "رِسَالَة, chapitre 21, p. 52", [
 ("Prière pour le défunt : combien de fois اللَّهُ أَكْبَرُ ?", "Quatre", "Dans la prière pour le défunt, combien de fois dit-on اللَّهُ أَكْبَرُ ?", "Quatre fois."),
 ("Y a-t-il une prosternation ?", "Non", "Y a-t-il une prosternation dans cette prière ?", "Non, on reste debout.")]),
tb(2, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 23, p. 55", [
 lig(1, "الصِّيَام", "as-siyâm", "Le jeûne", "ne pas manger, ne pas boire"),
 lig(2, "رَمَضَان", "ramadân", "Le Ramadan", "le mois du jeûne"), rep(3)], [
 "Deuxième partie. Jeûner, c'est s'arrêter de manger et de boire, de l'aube jusqu'au coucher du soleil.",
 ("En arabe, on dit الصِّيَام.", .7),
 ("Le mois du jeûne s'appelle رَمَضَان.", .7),
 ("Répète : الصِّيَام.", 3.0), ("رَمَضَان.", 3.0)]),
tb(2, "C'est une obligation", C % "55-56", [
 cit(0, "وَصَوْمُ شَهْرِ رَمَضَانَ فَرِيضَةٌ", "wa sawmou chahri ramadâna farîda", "« Le jeûne du mois de Ramadan est une prescription à caractère d'obligation divine »"),
 pt(1, "« Les impubères ne sont pas tenus du jeûne »")], [
 "Le jeûne de ce mois est obligatoire pour l'adulte qui en a la santé.",
 "Les enfants ne sont pas obligés. L'obligation commence quand ils deviennent grands, à la puberté."]),
tb(3, "Regarder la lune", C % 55, [
 cit(1, "يُصَامُ لِرُؤْيَةِ الهِلَالِ وَيُفْطَرُ لِرُؤْيَتِهِ", "yousâmou li-rou’yati l-hilâli wa youftarou li-rou’yatih", "« On commence le jeûne à la vue de la nouvelle lune »"),
 pt(2, "« que le mois soit de trente ou de vingt-neuf jours »"),
 pt(3, "Caché par des nuages : « on compte trente jours »")], [
 "Troisième partie. Quel jour commence le Ramadan ?",
 "On regarde le ciel. Quand on voit le fin croissant de la nouvelle lune, le jeûne commence. Et il finit de la même façon.",
 "Le mois a donc vingt-neuf jours, ou trente.",
 "S'il y a des nuages, on compte trente jours pour le mois d'avant.",
 "Aujourd'hui, les mosquées de ton pays annoncent la date. Suis-les."], [["lune", 0]]),
tb(3, "L'intention", C % 55, [
 cit(1, "وَيُبَيِّتُ الصِّيَامَ فِي أَوَّلِهِ", "wa youbayyitou s-siyâma fî awwalih", "l'intention de jeûner « dès la première nuit de Ramadan ; mais cette intention n'est pas requise pour le reste du mois »")], [
 "Avant de commencer, il faut l'intention. Tu te rappelles ? L'intention est dans le cœur.",
 "La première nuit, tu décides de jeûner tout le mois, pour Dieu. Une seule fois suffit pour le mois entier.",
 "Il existe un autre avis : d'autres écoles demandent une intention chaque nuit."]),
tb(4, "Le matin et le soir", C % 55, [
 geste(1, "وَمِنَ السُّنَّةِ<br>تَعْجِيلُ الفِطْرِ وَتَأْخِيرُ السَّحُورِ", "wa mina s-sounnati ta‘jîlou l-fitri wa ta’khîrou s-sahoûr", "« Que l'on fasse diligence pour rompre le jeûne »… prendre le repas de la nuit « le plus tard possible »")], [
 "Quatrième partie. Voici une journée de jeûne.",
 "À la fin de la nuit, on prend un repas. La sunna est de le prendre le plus tard possible, juste avant l'aube.",
 "Quand l'aube arrive, on s'arrête. Et si tu n'es pas sûr que l'aube soit là, ne mange plus.",
 "Le soir, dès que le soleil est couché, on mange sans attendre."], [["aube", 0], ["couchant", 3]]),
tb(4, "Jeûner avec tout son corps", C % 57, [
 cit(1, "وَيَنْبَغِي لِلصَّائِمِ أَنْ يَحْفَظَ لِسَانَهُ وَجَوَارِحَهُ", "wa yanbaghî li-s-sâ’imi an yahfadha lisânahou wa jawârihah", "« Il convient que le jeûneur tienne sa langue et surveille ses gestes »")], [
 "Le jeûne, ce n'est pas seulement le ventre.",
 "Celui qui jeûne fait attention à sa langue : pas de mensonge, pas d'insulte, pas de moquerie.",
 "Il fait aussi attention à ses gestes, et il respecte ce mois."]),
tb(4, "Les époux", C % 57, [
 pt(0, "Le jour : ni rapports, ni caresses, ni baisers de désir"),
 pt(1, "« rien de cela ne lui est interdit pendant les nuits du Ramadan »")], [
 "Pendant la journée, les époux s'abstiennent aussi des rapports, et de ce qui y mène.",
 "La nuit, tout cela est permis."]),
tb(5, "Ce qui ne casse pas le jeûne", C % 55, [
 cit(1, "وَلَا بَأْسَ بِالسِّوَاكِ لِلصَّائِمِ<br>فِي جَمِيعِ نَهَارِهِ", "wa lâ ba’sa bi-s-siwâki li-s-sâ’imi fî jamî‘i nahârih", "Se nettoyer les dents « est permis pour le jeûneur durant toute la journée »"),
 pt(2, "Vomir sans le vouloir : il « n'est pas tenu d'un jeûne compensatoire »")], [
 "Cinquième partie. Qu'est-ce qui casse le jeûne, et qu'est-ce qui ne le casse pas ?",
 "Se frotter les dents avec le bâton que l'on appelle siwak est permis toute la journée.",
 "Si tu vomis sans le vouloir, ton jeûne reste bon. Mais si tu te fais vomir exprès, tu devras refaire ce jour."]),
tb(5, "J'ai mangé sans y penser", C % 56, [
 cit(1, "وَمَنْ أَفْطَرَ فِي نَهَارِ رَمَضَانَ نَاسِيًا<br>فَعَلَيْهِ القَضَاءُ فَقَطْ", "wa man aftara fî nahâri ramadâna nâsiyan fa-‘alayhi l-qadâ’ou faqat", "« Celui qui, par oubli, rompt le jeûne un jour de Ramadan est tenu de la compensation seulement »")], [
 "Tu as oublié que tu jeûnais, et tu as bu un verre d'eau. Ce n'est pas un péché.",
 "Tu t'arrêtes tout de suite, et tu continues ta journée sans manger. Après le Ramadan, tu refais ce jour.",
 "Il existe un autre avis : pour d'autres écoles, ce jour reste bon, et on ne le refait pas."]),
] + fin(24, 5, "رِسَالَة, chapitre 23, p. 55-57", [
 ("Quand commence le jeûne, chaque jour ?", "À l'aube", "Chaque jour, à quel moment commence le jeûne ?", "À l'aube."),
 ("Quand finit-il ?", "Au coucher du soleil", "Et à quel moment finit-il ?", "Au coucher du soleil."),
 ("Se frotter les dents : est-ce permis ?", "Oui", "Quand on jeûne, peut-on se frotter les dents avec le siwak ?", "Oui, toute la journée.")],
 [("Essayer un jour de jeûne, si la santé le permet", "Si ta santé le permet, essaie de jeûner un jour."),
  ("Ce jour-là, surveiller aussi sa langue", "Et ce jour-là, fais aussi attention à tes paroles.")],
 ("Chapitre 23, suite : qui ne jeûne pas, et comment rattraper", "Dans la leçon vingt-cinq, nous verrons qui a le droit de ne pas jeûner, et comment rattraper un jour."), "رِسَالَة, chapitre 23, p. 55-58")
SOURCES = sources("chapitre 23", ["وَإِنْ شَكَّ فِي الفَجْرِ فَلَا يَأْكُلْ", "وَمَنْ ذَرَعَهُ القَيْءُ فِي رَمَضَانَ فَلَا قَضَاءَ عَلَيْهِ"])
RELECTEUR = '''- **À vérifier en priorité** : celui qui mange par oubli. Le livre demande de refaire le jour. La leçon l'enseigne, puis signale l'autre avis.
- L'intention : une seule pour tout le mois, selon le livre. Faut-il dire qu'on la refait après une interruption (maladie, voyage, règles) ?
- Le dentifrice : la leçon parle seulement du siwak, comme le livre.
- Le jour du doute (jeûner « au cas où » avant que la lune soit confirmée) : le livre dit de ne pas le faire. La leçon n'en parle pas.
- Le désir et ses conséquences exactes sur le jeûne sont dans le livre ; la leçon dit seulement que les époux s'abstiennent.
- Celui qui est encore en état d'impureté à l'aube jeûne valablement : la leçon ne le dit pas. Faut-il l'ajouter ?
- « Des millions de personnes », « suis les mosquées de ton pays » et « pas de mensonge, pas d'insulte, pas de moquerie » sont de nous.''' + REGLES
