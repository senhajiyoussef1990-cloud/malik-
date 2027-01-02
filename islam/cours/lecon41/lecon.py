# Leçon 41. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 41, "Le permis, l'interdit et le pardon"
PLAN = ['Rappel', "Manger et gagner ce qui est permis", 'Le vin et le reste', "L'intention", 'Le pardon']
C = "رِسَالَة, chapitre 40, p. %s. " + B
T = debut(41, "quarante et unième", "Le permis, l'interdit<br>et le pardon", "chapitre 40", [
 f"Presque tout est permis. {DIEU}, a interdit peu de choses, et ce sont des choses qui nous font du mal.",
 "Voyons lesquelles. Et surtout, voyons ce que l'on fait quand on a fauté."]) + [
rappel(41, "رِسَالَة, chapitre 40, p. 123-126", [
 ("Combien de jours peut-on rester fâché ?", "Trois au plus", "Combien de jours peut-on rester fâché ?", "Trois jours, pas plus."),
 ("« Ne te mets pas en colère » : en arabe ?", "لَا تَغْضَبْ", "« Ne te mets pas en colère » : quelle est la phrase arabe ?", "On dit : لَا تَغْضَبْ.")]),
tb(2, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 40, p. 124", [
 lig(1, "حَلَال", "halâl", "Permis", "bon pour toi"),
 lig(2, "حَرَام", "harâm", "Interdit", "à éviter"), rep(3)], [
 "Deuxième partie. Tu connais peut-être déjà ces deux mots.",
 ("Le premier veut dire permis : حَلَال.", .7),
 ("Le second veut dire interdit : حَرَام.", .7),
 ("Répète : حَلَال.", 3.0), ("حَرَام.", 3.0)]),
tb(2, "Pas seulement la viande", C % 124, [
 cit(1, "فَلَا يَحِلُّ لَكَ أَنْ تَأْكُلَ إِلَّا طَيِّبًا<br>وَلَا تَلْبَسَ إِلَّا طَيِّبًا", "fa-lâ yahillou laka an ta’koula illâ tayyiban wa lâ talbasa illâ tayyiba", "« tout ce que tu utiliseras pour en tirer profit devra être bon, c'est-à-dire licite »")], [
 "Ces mots ne concernent pas seulement la viande.",
 "Ta nourriture, tes habits, ta maison, ton argent : tout doit être gagné honnêtement.",
 "Un repas permis, acheté avec de l'argent volé, n'est pas un bon repas."]),
tb(2, "L'argent mal gagné", C % 124, [
 cit(1, "الغَصْبُ وَالتَّعَدِّي وَالخِيَانَةُ وَالرِّبَا<br>وَالسُّحْتُ وَالقِمَارُ وَالغَرَرُ وَالغِشُّ", "al-ghasbou wa t-ta‘addî wa l-khiyânatou wa r-ribâ wa s-souhtou wa l-qimârou wa l-ghararou wa l-ghichch", "« l'usure »… « la corruption vénale »… « jeu d'argent »… « la fraude »")], [
 "Quel argent est mal gagné ?",
 "Le vol, la tricherie, l'usure, l'argent que l'on donne pour acheter quelqu'un, et les jeux d'argent.",
 "Le loto et les paris en font partie."]),
tb(2, "Entre les deux", C % 124, [
 cit(1, "مَنْ تَرَكَهَا سَلِمَ", "man tarakahâ salim", "« Quand on les évite, on est sauvé »")], [
 "Entre le permis et l'interdit, il y a des choses douteuses. On ne sait pas trop.",
 "Le plus sûr, c'est de les laisser.",
 "Imagine un berger. Si ses moutons mangent tout au bord du champ du voisin, ils finiront par y entrer."]),
tb(3, "Le vin et les drogues", C % 125, [
 cit(1, "كُلُّ مَا أَسْكَرَ كَثِيرُهُ مِنَ الأَشْرِبَةِ<br>فَقَلِيلُهُ حَرَامٌ", "koullou mâ askara kathîrouhou mina l-achribati fa-qalîlouhou harâm", "Si beaucoup rend ivre, un peu est interdit aussi")], [
 "Troisième partie. L'alcool est interdit, même un seul verre.",
 "La règle est claire : si une boisson rend ivre quand on en boit beaucoup, alors un peu est interdit aussi.",
 "Tout ce qui fait perdre la raison est pareil. On ne le boit pas, et on ne le vend pas.",
 "Tu as du mal à arrêter ? Tu n'es pas seul. Parle à un médecin, et demande l'aide de Dieu."]),
tb(3, "Ce que l'on ne mange pas", C % 124, [
 cit(0, "وَكُلُّ شَيْءٍ مِنَ الخِنْزِيرِ حَرَامٌ", "wa koullou chay’in mina l-khinzîri harâm", "« tout ce qui provient de cet animal est légalement prohibé »"),
 pt(1, "Ni le sang, ni une bête morte toute seule")], [
 "On ne mange pas de porc.",
 "On ne mange pas non plus le sang, ni une bête morte toute seule.",
 "Mais tu te rappelles : celui qui meurt de faim peut en manger, pour sauver sa vie."]),
tb(4, "Pour qui le fais-tu ?", C % 126, [
 cit(1, "وَالرِّيَاءُ الشِّرْكُ الأَصْغَرُ", "wa r-riyâ’ou ch-chirkou l-asghar", "« rechercher, dans toute parole ou acte pieux, l'agrément de Dieu »")], [
 "Quatrième partie. Tu fais une bonne action. Pour qui ?",
 "Si c'est pour que les gens t'admirent, elle perd sa valeur.",
 "On la fait pour Dieu. Et parfois, on la cache un peu, pour garder son cœur propre."]),
tb(5, "Revenir vers Dieu", C % "126-127", [
 mot(1, "التَّوْبَة", "at-tawba", "le repentir"), rep(3)], [
 "Cinquième partie. Tout le monde fait des erreurs. Le chemin du retour a un nom.",
 ("C'est التَّوْبَة.", .7),
 "C'est revenir vers Dieu, après une faute. Et c'est une obligation, pour chaque faute.",
 ("Répète : التَّوْبَة.", 3.0)]),
tb(5, "Comment faire ?", C % "126-127", [
 pt(0, "Arrêter"), pt(1, "« réparer ses torts »"), pt(2, "« ne plus pécher »")], [
 "Un : tu arrêtes la faute, tout de suite.",
 "Deux : si tu as fait du tort à quelqu'un, tu répares. Tu rends l'objet, ou tu demandes pardon.",
 "Trois : tu décides vraiment de ne plus recommencer.",
 "Et tu demandes pardon à Dieu. Si tu retombes, tu reviens encore."]),
tb(5, "Ne perds jamais espoir", C % 127, [
 cit(0, "وَلَا يَيْأَسْ مِنْ رَحْمَةِ اللَّهِ", "wa lâ yay’as min rahmati Llâh", "« Qu'il ne désespère point de la miséricorde de Dieu »")], [
 "Retiens surtout ceci : ne perds jamais espoir en la miséricorde de Dieu.",
 "Ta faute n'est jamais plus grande que Son pardon."]),
] + fin(41, 5, "رِسَالَة, chapitre 40, p. 124-127", [
 ("Un seul verre d'alcool ?", "Interdit aussi", "Un seul verre d'alcool, est-ce permis ?", "Non, c'est interdit aussi."),
 ("Une chose douteuse : que fait-on ?", "On la laisse", "Tu as un doute sur une chose. Que fais-tu ?", "Je la laisse."),
 ("Le repentir, en arabe ?", "التَّوْبَة", "Comment s'appelle le repentir, en arabe ?", "C'est التَّوْبَة.")],
 [("Faire une bonne action en secret", "Fais une bonne action, et ne le dis à personne."),
  ("Réparer une faute, même petite", "Et répare une faute, même toute petite.")],
 ("Chapitre 41 : la propreté du corps et les habits", "Dans la leçon quarante-deux, nous parlerons de la propreté du corps, et des habits."), "رِسَالَة, chapitres 40 et 41, p. 124-130")
SOURCES = sources("chapitre 40", ["وَالتَّوْبَةُ فَرِيضَةٌ مِنْ كُلِّ ذَنْبٍ مِنْ غَيْرِ إِصْرَارٍ", "وَحَرَّمَ اللَّهُ سُبْحَانَهُ شُرْبَ الخَمْرِ قَلِيلَهَا وَكَثِيرَهَا"])
RELECTEUR = '''- **À vérifier en priorité** : la musique. Le livre (p. 126) interdit d'écouter la musique et le chant profanes. La leçon n'en parle pas, car la question demande du détail. Faut-il l'ajouter ?
- Le livre (p. 123) dit dans quels cas le sang d'un musulman peut être versé. La leçon n'en parle pas (voir la leçon 38).
- « Des choses qui nous font du mal », le loto, les paris, les drogues, le médecin, « on la cache un peu » et « ta faute n'est jamais plus grande que Son pardon » sont de nous.
- La viande de cheval, d'âne et de mulet est interdite d'après le livre (p. 125) : la leçon ne le dit pas. Faut-il l'ajouter ?
- Baisser le regard (p. 123) n'est pas traité.''' + REGLES
