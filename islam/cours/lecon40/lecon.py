# Leçon 40. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 40, "Ma langue, le permis et l'interdit"
PLAN = ['Rappel', 'Obligatoire, ou recommandé ?', 'Son regard et sa langue', 'Gagner ce qui est permis', 'Manger et boire']
C = "رِسَالَة, chapitre 40, p. %s. " + B
T = [
*debut(40, "quarantième", "Ma langue, le permis<br>et l'interdit", "chapitre 40", [
 f"Presque tout est permis. {DIEU}, a interdit peu de choses, et ce sont des choses qui nous font du mal.",
 "Voyons lesquelles. Mais d'abord, rassemblons ce que tu as appris depuis le début."]),
rappel(40, "رِسَالَة, chapitres 38 et 39, p. 112-115", [
 ("Peut-on faire du mal à son voisin ?", "Non", "Peut-on faire du mal à son voisin ?", "Non. On ne fait de mal à personne."),
 ("La femme, si le mari a un enfant ?", "Un huitième", "Un homme meurt, et il a un enfant. Quelle est la part de sa femme ?", "Un huitième.")]),
tb(2, 'Obligatoire, ou recommandé ?', "رِسَالَة, chapitre 40, p. 120-122. " + B, [
 pt(1, "Obligatoire : l'ablution, les cinq prières, le jeûne, la zakat, le pèlerinage"),
 pt(2, "سُنَّة : l'impair, les deux fêtes, la visite à La Mecque"),
 pt(3, "En plus : les prières de la nuit, le jeûne d'autres jours")], [
 "Deuxième partie. Tout n'a pas le même poids.",
 "Il y a ce qui est obligatoire : l'ablution, les cinq prières, le jeûne du Ramadan, la zakat, et le pèlerinage.",
 "Il y a la سُنَّة : l'impair, la prière des deux fêtes, ou la visite à La Mecque.",
 "Et il y a ce que l'on fait en plus, par amour : prier la nuit, ou jeûner d'autres jours."]),
tb(2, 'Les grands lavages', "رِسَالَة, chapitre 40, p. 120. " + B, [
 pt(0, 'Obligatoire : après une grande impureté, après les règles'),
 pt(1, "« Pour le nouveau converti à l'islam, le lavage est d'obligation divine »"),
 pt(2, 'Vendredi : « pratique traditionnelle ». Les deux fêtes : « recommandable »')], [
 "Prenons l'exemple du grand lavage. Il est obligatoire après les rapports, et après les règles.",
 'Tu viens de devenir musulman ? Il est obligatoire pour toi aussi.',
 "Pour le vendredi, c'est une سُنَّة très forte. Et pour les deux fêtes, c'est recommandé."]),
tb(2, 'Prier ensemble, apprendre', "رِسَالَة, chapitre 40, p. 121-122. " + B, [
 pt(0, 'La prière en commun : « vingt-sept degrés » de plus'),
 pt(1, '« Pour les prières surérogatoires, il vaut mieux les faire chez soi. »'),
 pt(2, '« La recherche de la science est une obligation »')], [
 'Prier en groupe vaut vingt-sept fois plus que prier seul.',
 'Mais les prières en plus, il vaut mieux les faire chez soi.',
 "Et apprendre ce dont tu as besoin pour ta religion, c'est une obligation. C'est ce que tu fais ici."]),
tb(3, 'Garder son regard', "رِسَالَة, chapitre 40, p. 123. " + B, [
 pt(1, "« un premier regard jeté sur elles, sans intention coupable, n'est pas un péché »")], [
 'Troisième partie. On garde son regard. Un homme ne fixe pas une femme avec désir, et une femme fait de même.',
 "Un premier regard, sans le vouloir, n'est pas une faute. On tourne simplement les yeux.",
 'Et quand on veut se marier, on a le droit de se voir.']),
tb(3, "Garder sa langue", C % 123, [
 cit(1, "صَوْنُ اللِّسَانِ عَنِ الكَذِبِ وَالزُّورِ<br>وَالفَحْشَاءِ وَالغِيبَةِ وَالنَّمِيمَةِ", "sawnou l-lisâni ‘ani l-kadhibi wa z-zoûri wa l-fahchâ’i wa l-ghîbati wa n-namîma", "« garder sa langue du mensonge, des propos obscènes, de la médisance et de la délation »")], [
 "Et la langue ? Elle est petite, mais elle peut faire très mal.",
 "On la garde donc du mensonge, des gros mots, et des paroles qui blessent.",
 "Et attention, c'est une obligation, pas un simple conseil."]),
tb(3, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 40, p. 123", [
 lig(1, "الغِيبَة", "al-ghîba", "Dire du mal d'un absent", "même si c'est vrai"),
 lig(2, "النَّمِيمَة", "an-namîma", "Répéter pour fâcher", "de l'un à l'autre"), rep(3)], [
 "Deux fautes sont très courantes.",
 ("La première : dire du mal de quelqu'un qui n'est pas là, même si c'est vrai. C'est الغِيبَة.", .7),
 ("La seconde : répéter les paroles de l'un à l'autre, pour les fâcher. C'est النَّمِيمَة.", .7),
 ("Répète : الغِيبَة.", 3.0), ("النَّمِيمَة.", 3.0)]),
tb(3, "La vie, les biens, l'honneur", "رِسَالَة, chapitre 40, p. 123. " + B, [
 pt(0, 'Dieu « a déclaré intangibles les vies des Musulmans, leurs biens et leur honneur »')], [
 "Trois choses sont sacrées : la vie des gens, leurs biens, et leur honneur. On n'y touche pas."]),
tb(4, "Permis, interdit", "Mots tirés du livre, رِسَالَة, chapitre 40, p. 124", [
 lig(1, "حَلَال", "halâl", "Permis", "bon pour toi"),
 lig(2, "حَرَام", "harâm", "Interdit", "à éviter"), rep(3)], [
 "Quatrième partie. Tu connais peut-être déjà ces deux mots.",
 ("Le premier veut dire permis : حَلَال.", .7),
 ("Le second veut dire interdit : حَرَام.", .7),
 ("Répète : حَلَال.", 3.0), ("حَرَام.", 3.0)]),
tb(4, "Pas seulement la viande", C % 124, [
 cit(1, "فَلَا يَحِلُّ لَكَ أَنْ تَأْكُلَ إِلَّا طَيِّبًا<br>وَلَا تَلْبَسَ إِلَّا طَيِّبًا", "fa-lâ yahillou laka an ta’koula illâ tayyiban wa lâ talbasa illâ tayyiba", "« tout ce que tu utiliseras pour en tirer profit devra être bon, c'est-à-dire licite »")], [
 "Ces mots ne concernent pas seulement la viande.",
 "Ta nourriture, tes habits, ta maison, ton argent : tout doit être gagné honnêtement.",
 "Un repas permis, acheté avec de l'argent volé, n'est pas un bon repas."]),
tb(4, "Entre les deux", C % 124, [
 cit(1, "مَنْ تَرَكَهَا سَلِمَ", "man tarakahâ salim", "« Quand on les évite, on est sauvé »")], [
 "Entre le permis et l'interdit, il y a des choses douteuses. On ne sait pas trop.",
 "Le plus sûr, c'est de les laisser.",
 "Imagine un berger. Si ses moutons mangent tout au bord du champ du voisin, ils finiront par y entrer."]),
tb(4, "L'argent mal gagné", C % 124, [
 cit(1, "الغَصْبُ وَالتَّعَدِّي وَالخِيَانَةُ وَالرِّبَا<br>وَالسُّحْتُ وَالقِمَارُ وَالغَرَرُ وَالغِشُّ", "al-ghasbou wa t-ta‘addî wa l-khiyânatou wa r-ribâ wa s-souhtou wa l-qimârou wa l-ghararou wa l-ghichch", "« l'usure »… « la corruption vénale »… « jeu d'argent »… « la fraude »")], [
 "Quel argent est mal gagné ?",
 "Le vol, la tricherie, l'usure, l'argent que l'on donne pour acheter quelqu'un, et les jeux d'argent.",
 "Le loto et les paris en font partie."]),
tb(5, "Ce que l'on ne mange pas", C % 124, [
 cit(0, "وَكُلُّ شَيْءٍ مِنَ الخِنْزِيرِ حَرَامٌ", "wa koullou chay’in mina l-khinzîri harâm", "« tout ce qui provient de cet animal est légalement prohibé »"),
 pt(1, "Ni le sang, ni une bête morte toute seule")], [
 "Cinquième partie. On ne mange pas de porc.",
 "On ne mange pas non plus le sang, ni une bête morte toute seule.",
 "Mais tu te rappelles : celui qui meurt de faim peut en manger, pour sauver sa vie."]),
tb(5, "Le vin et les drogues", C % 125, [
 cit(1, "كُلُّ مَا أَسْكَرَ كَثِيرُهُ مِنَ الأَشْرِبَةِ<br>فَقَلِيلُهُ حَرَامٌ", "koullou mâ askara kathîrouhou mina l-achribati fa-qalîlouhou harâm", "Si beaucoup rend ivre, un peu est interdit aussi")], [
 "L'alcool est interdit, même un seul verre.",
 "La règle est claire : si une boisson rend ivre quand on en boit beaucoup, alors un peu est interdit aussi.",
 "Tout ce qui fait perdre la raison est pareil. On ne le boit pas, et on ne le vend pas.",
 "Tu as du mal à arrêter ? Tu n'es pas seul. Parle à un médecin, et demande l'aide de Dieu."]),
tb(5, "D'autres viandes", "رِسَالَة, chapitre 40, p. 125. " + B, [
 pt(0, '« de manger de la chair des bêtes de proie … et celle des ânes domestiques »'),
 pt(1, '« On peut manger la chair des oiseaux »')], [
 "On ne mange pas non plus le lion, le loup, ni l'âne. Dans l'école malikite, on ne mange pas le cheval. D'autres savants le permettent.",
 'Les oiseaux, eux, sont permis.']),
*fin(40, 5, "رِسَالَة, chapitre 40, p. 120-125", [
 ("Dire du mal d'un absent, si c'est vrai ?", "C'est interdit", "Peut-on dire du mal d'un absent, si c'est vrai ?", "Non, c'est interdit aussi."),
 ("Un seul verre d'alcool ?", "Interdit aussi", "Un seul verre d'alcool, est-ce permis ?", "Non, c'est interdit aussi."),
 ("Une chose douteuse : que fait-on ?", "On la laisse", "Tu as un doute sur une chose. Que fais-tu ?", "Je la laisse.")],
 [("Une journée sans parler mal de quelqu'un", "Choisis une journée, et ne dis du mal de personne."),
  ("Regarder d'où vient son argent", "Et demande-toi si ton argent est gagné honnêtement.")],
 ("Chapitre 40, suite : ma famille, les autres et le pardon", "Dans la leçon quarante et un, nous parlerons de tes parents, des autres, et du pardon."), "رِسَالَة, chapitre 40, p. 120-127")]
SOURCES = sources("chapitre 40", ["وَحَرَّمَ اللَّهُ سُبْحَانَهُ شُرْبَ الخَمْرِ قَلِيلَهَا وَكَثِيرَهَا"])
RELECTEUR = '''- **À vérifier en priorité** : « même si c'est vrai » pour la ghîba n'est pas dans ce chapitre. C'est une explication connue, tirée d'un hadith.
- Les exceptions : le livre cite aussi celui qui innove en religion, ou qui pèche en public. La leçon ne cite que le mariage et le témoin. « Protéger quelqu'un d'un danger » est de nous.
- « Ta famille doit voir que tu es devenu meilleur », « sois celui-là », « un appel, une visite, un service » sont de nous.
- Le début du chapitre (p. 120-122) est une longue liste de ce qui est obligatoire ou recommandé. La leçon en garde les exemples principaux.
- Le lavage du vendredi : p. 47 le livre écrit « obligatoire », ici (p. 120) « pratique traditionnelle ». La leçon dit « une sunna très forte ».
- « Une femme fait de même », le lion et le loup sont de nous. Le cheval : l'autre avis est ajouté par nous.
- Le livre (p. 123) dit dans quels cas le sang d'un musulman peut être versé. La leçon n'en parle pas (voir la leçon 38).
- « Des choses qui nous font du mal », le loto, les paris, les drogues et le médecin sont de nous.''' + REGLES
