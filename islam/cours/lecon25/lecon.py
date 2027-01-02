# Leçon 25. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 25, "Le jeûne du Ramadan"
PLAN = ['Rappel', "Qu'est-ce que le jeûne ?", 'Quand commence-t-il ?', 'Une journée de jeûne', 'Ce qui le casse, ou non']
C = "رِسَالَة, chapitre 23, p. %s. " + B
T = [
*debut(25, "vingt-cinquième", "Le jeûne du Ramadan", "chapitre 23", [
 f"Pendant un mois, des millions de personnes ne mangent pas et ne boivent pas, du matin au soir. Elles le font pour {DIEU}.",
 "Comment se passe une journée ? Que peut-on faire, et que faut-il éviter ? C'est la leçon d'aujourd'hui."]),
rappel(25, "رِسَالَة, chapitre 21, p. 52", [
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
 cit(0, "وَصَوْمُ شَهْرِ رَمَضَانَ فَرِيضَةٌ", "wa sawmou chahri ramadâna farîda", "« Le jeûne du mois de Ramadan est une prescription à caractère d'obligation divine »"),], [
 "Le jeûne de ce mois est obligatoire pour l'adulte qui en a la santé.",]),
tb(3, "Regarder la lune", C % 55, [
 cit(1, "يُصَامُ لِرُؤْيَةِ الهِلَالِ وَيُفْطَرُ لِرُؤْيَتِهِ", "yousâmou li-rou’yati l-hilâli wa youftarou li-rou’yatih", "« On commence le jeûne à la vue de la nouvelle lune »"),
 pt(2, "« que le mois soit de trente ou de vingt-neuf jours »"),
 pt(3, "Nuages : « on compte trente jours »")], [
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
tb(4, 'Le jour du doute', "رِسَالَة, chapitre 23, p. 55. " + B, [
 pt(0, '« On ne doit pas jeûner le jour du doute »'),
 pt(2, "« Il devra s'abstenir de manger pendant tout le reste de la journée et jeûner pendant un autre jour »")], [
 'Le ciel était couvert, et tu ne sais pas si le Ramadan a commencé ? Ce jour-là, on ne jeûne pas par précaution.',
 'Mais on peut jeûner ce jour pour une autre raison, par amour, comme un jeûne en plus.',
 "Et si tu apprends, pendant la journée, que le Ramadan a commencé ? Tu arrêtes de manger jusqu'au soir, et tu refais ce jour plus tard."]),
tb(4, 'Arriver au milieu du jour', "رِسَالَة, chapitre 23, p. 55. " + B, [
 pt(0, "« l'un et l'autre pourront manger pendant le reste du jour »")], [
 "Un voyageur qui ne jeûnait pas arrive chez lui dans la journée ? Il peut continuer à manger jusqu'au soir.",
 "C'est pareil pour la femme, si ses règles s'arrêtent dans la journée."]),
tb(5, "Un jeûne en plus", C % 55, [
 cit(0, "وَإِنْ أَفْطَرَ سَاهِيًا فَلَا قَضَاءَ عَلَيْهِ", "wa in aftara sâhiyan fa-lâ qadâ’a ‘alayh", "« s'il a rompu le jeûne par simple oubli, il n'est tenu d'aucune compensation »")], [
 "Cinquième partie. On peut aussi jeûner d'autres jours dans l'année, par amour. Ce n'est pas obligatoire.",
 "Si tu manges par oubli un de ces jours, tu continues ton jeûne, et tu n'as rien à refaire.",
 "Mais si tu l'arrêtes exprès, tu refais ce jour."]),
tb(5, "J'ai mangé sans y penser", C % 56, [
 cit(1, "وَمَنْ أَفْطَرَ فِي نَهَارِ رَمَضَانَ نَاسِيًا<br>فَعَلَيْهِ القَضَاءُ فَقَطْ", "wa man aftara fî nahâri ramadâna nâsiyan fa-‘alayhi l-qadâ’ou faqat", "« Celui qui, par oubli, rompt le jeûne un jour de Ramadan est tenu de la compensation seulement »")], [
 "Tu as oublié que tu jeûnais, et tu as bu un verre d'eau. Ce n'est pas un péché.",
 "Tu t'arrêtes tout de suite, et tu continues ta journée sans manger. Après le Ramadan, tu refais ce jour.",
 "Il existe un autre avis : pour d'autres écoles, ce jour reste bon, et on ne le refait pas."]),
tb(5, "Ce qui ne casse pas le jeûne", C % 55, [
 cit(1, "وَلَا بَأْسَ بِالسِّوَاكِ لِلصَّائِمِ<br>فِي جَمِيعِ نَهَارِهِ", "wa lâ ba’sa bi-s-siwâki li-s-sâ’imi fî jamî‘i nahârih", "Se nettoyer les dents « est permis pour le jeûneur durant toute la journée »"),
 pt(3, "Vomir sans le vouloir : il « n'est pas tenu d'un jeûne compensatoire »")], [
 "Et maintenant, trois choses que l'on demande souvent.",
 "Se frotter les dents avec le bâton que l'on appelle siwak est permis toute la journée.",
 "Une prise de sang est permise aussi, si elle ne te rend pas trop faible.",
 "Si tu vomis sans le vouloir, ton jeûne reste bon. Mais si tu te fais vomir exprès, tu devras refaire ce jour."]),
*fin(25, 5, "رِسَالَة, chapitre 23, p. 55-57", [
 ("Quand commence le jeûne, chaque jour ?", "À l'aube", "Chaque jour, à quel moment commence le jeûne ?", "À l'aube."),
 ("Quand finit-il ?", "Au coucher du soleil", "Et à quel moment finit-il ?", "Au coucher du soleil."),
 ("Se frotter les dents : est-ce permis ?", "Oui", "Quand on jeûne, peut-on se frotter les dents avec le siwak ?", "Oui, toute la journée.")],
 [("Essayer un jour de jeûne, si la santé le permet", "Si ta santé le permet, essaie de jeûner un jour."),
  ("Ce jour-là, surveiller aussi sa langue", "Et ce jour-là, fais aussi attention à tes paroles.")],
 ("Chapitre 23, suite : qui ne jeûne pas, et comment rattraper", "Dans la leçon vingt-six, nous verrons qui a le droit de ne pas jeûner, et comment rattraper un jour."), "رِسَالَة, chapitre 23, p. 55-58")]
SOURCES = sources("chapitre 23", ["وَإِنْ شَكَّ فِي الفَجْرِ فَلَا يَأْكُلْ", "وَمَنْ ذَرَعَهُ القَيْءُ فِي رَمَضَانَ فَلَا قَضَاءَ عَلَيْهِ"])
RELECTEUR = '''- **À vérifier en priorité** : celui qui mange par oubli. Le livre demande de refaire le jour. La leçon l'enseigne, puis signale l'autre avis.
- L'intention : une seule pour tout le mois, selon le livre. Faut-il dire qu'on la refait après une interruption (maladie, voyage, règles) ?
- Le dentifrice : la leçon parle seulement du siwak, comme le livre.
- Le jour du doute (jeûner « au cas où » avant que la lune soit confirmée) : le livre dit de ne pas le faire. La leçon n'en parle pas.
- Le désir et ses conséquences exactes sur le jeûne sont dans le livre ; la leçon dit seulement que les époux s'abstiennent.
- Celui qui est encore en état d'impureté à l'aube jeûne valablement : la leçon ne le dit pas. Faut-il l'ajouter ?
- « Des millions de personnes », « suis les mosquées de ton pays » et « pas de mensonge, pas d'insulte, pas de moquerie » sont de nous.''' + REGLES
