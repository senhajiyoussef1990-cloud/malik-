# Leçon 32. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 32, "Le sacrifice, et ce que l'on mange"
PLAN = ['Rappel', 'Le sacrifice de la fête', 'Comment faire ?', 'La viande permise', 'Une naissance']
C = "رِسَالَة, chapitre 29, p. %s. " + B
T = [
*debut(32, "trente-deuxième", "Le sacrifice,<br>et ce que l'on mange", "chapitre 29", [
 f"Une bête est une créature de {DIEU}. On ne la tue pas pour s'amuser, et on ne la mange pas n'importe comment.",
 "Commençons par la fête du sacrifice. Ensuite, nous parlerons de la viande de tous les jours."]),
rappel(32, "رِسَالَة, chapitre 28, p. 65-66", [
 ("Combien de tours autour de la Ka'ba ?", "Sept", "Combien de tours fait-on autour de la Ka'ba ?", "Sept."),
 ("Où est le pèlerin, le neuvième jour ?", "À Arafat", "Le neuvième jour, où est le pèlerin ?", "À Arafat.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 29, p. 68", [
 mot(1, "الأُضْحِيَّة", "al-oud-hiyya", "le sacrifice de la fête"), rep(3)], [
 "Deuxième partie. Le jour de la grande fête, on offre une bête.",
 ("En arabe, c'est الأُضْحِيَّة.", .7),
 "C'est une sunna très forte, pour celui qui a les moyens. Celui qui ne peut pas n'est pas en faute.",
 ("Répète : الأُضْحِيَّة.", 3.0)]),
tb(2, "Quelle bête ?", C % "68-69", [
 pt(0, "Un mouton d'un an, une chèvre de plus d'un an, une vache dans sa quatrième année"),
 cit(2, "وَيُتَّقَى فِيهَا العَيْبُ كُلُّهُ", "wa youttaqâ fîha l-‘aybou koullouh", "« ni borgne, ni malade, ni nettement boiteuse, ni maigre »")], [
 "Le plus courant, c'est un mouton d'un an. On peut aussi offrir une chèvre, une vache ou un chameau.",
 "Dans l'école malikite, le mouton est le meilleur choix.",
 "La bête est en bonne santé : elle n'est ni aveugle d'un œil, ni malade, ni boiteuse, ni toute maigre.",
 "On offre quelque chose de beau."]),
tb(3, "Quand ?", C % 69, [
 cit(0, "وَمَنْ ذَبَحَ قَبْلَ أَنْ يَذْبَحَ الإِمَامُ<br>أَوْ يَنْحَرَ أَعَادَ أُضْحِيَّتَهُ", "wa man dhabaha qabla an yadhbaha l-imâmou aw yanhara a‘âda oud-hiyyatah", "Avant l'imam, il « devra recommencer son sacrifice »"),
 pt(2, "Trois jours : « le premier est le préférable »"), pt(3, "Jamais la nuit")], [
 "Troisième partie. On attend la fin de la prière, et le sacrifice de l'imam. Celui qui fait le sien avant doit le refaire.",
 "Si tu n'as pas d'imam, tu te règles sur la mosquée la plus proche.",
 "On a trois jours pour le faire, et le premier est le meilleur.",
 "On ne le fait pas pendant la nuit."]),
tb(3, "Les mots à dire", C % 69, [
 cit(1, "بِسْمِ اللَّهِ وَاللَّهُ أَكْبَرُ", "bismi Llâhi wa Llâhou akbar", "« Bismillāh ! wa Allāhu akbar »"),
 pt(3, "La bête est tournée « en direction de la qibla »")], [
 "L'homme peut faire le sacrifice lui-même. À ce moment, on dit :",
 ("بِسْمِ اللَّهِ وَاللَّهُ أَكْبَرُ.", 1.0),
 "Au nom de Dieu, et Dieu est le plus grand.",
 "On tourne la bête vers la qibla. Et si l'on oublie ces mots, sans le vouloir, la viande reste bonne.",
 "Aujourd'hui, dans beaucoup de pays, cela se fait dans un lieu prévu par la loi. Respecte la loi de ton pays."]),
tb(3, "Et la viande ?", C % "69-70", [
 cit(0, "وَيَأْكُلُ الرَّجُلُ مِنْ أُضْحِيَّتِهِ<br>وَيَتَصَدَّقُ مِنْهَا أَفْضَلُ لَهُ", "wa ya’koulou r-rajoulou min oud-hiyyatihi wa yatasaddaqou minhâ afdalou lah", "« L'homme peut manger de la chair de ses victimes »… « il est préférable qu'il en fasse l'aumône »"),
 pt(2, "« On ne doit rien vendre »… « ni peau, ni autre chose »")], [
 "La famille mange une partie de la viande.",
 "Et on en donne aux pauvres : c'est encore mieux.",
 "Mais on ne vend rien de la bête, ni la viande, ni la peau."]),
tb(4, "Égorger, et rien d'autre", "رِسَالَة, chapitre 29, p. 70. " + B, [
 pt(1, "« trancher la gorge et les jugulaires de l'animal »"),
 pt(2, "« L'égorgement pratiqué par la nuque rend la bête inconsommable. »")], [
 'Quatrième partie. Et la viande de tous les jours ?',
 "Pour qu'une viande soit permise, on égorge la bête d'un seul coup, à la gorge, sans s'arrêter au milieu.",
 'Jamais par la nuque. Pour un chameau, on pique au bas du cou.']),
tb(4, "Ce que l'on ne mange pas", C % "70-71", [
 pt(0, "La bête morte toute seule, étranglée, assommée, ou tombée"),
 cit(1, "وَلَا بَأْسَ لِلْمُضْطَرِّ أَنْ يَأْكُلَ المَيْتَةَ", "wa lâ ba’sa li-l-moudtarri an ya’koula l-mayta", "« En cas de nécessité absolue, on peut »… « manger la chair des animaux morts »")], [
 "On ne mange pas une bête qui est morte toute seule, étranglée, assommée, ou après une chute.",
 "Mais celui qui risque de mourir de faim peut en manger. Sauver sa vie passe avant."]),
tb(4, "Peau, laine, et souris dans l'huile", "رِسَالَة, chapitre 29, p. 70-71. " + B, [
 pt(0, '« On peut utiliser la peau … quand elle est tannée. Mais on ne priera pas dessus »'),
 pt(1, '« On peut utiliser la laine » et les poils'),
 pt(2, "Liquide : il doit « être jeté ». Solide : « on jettera la souris avec la partie qui l'entoure »")], [
 "La peau d'une bête morte toute seule peut servir, quand elle est tannée. Mais on ne prie pas dessus.",
 'Sa laine et ses poils peuvent servir aussi, après un bon lavage.',
 "Une souris est morte dans ton huile ? On jette toute l'huile. Dans du beurre dur ? On enlève seulement la souris, et ce qui l'entoure."]),
tb(4, "La viande des autres", C % 71, [
 cit(0, "وَلَا بَأْسَ بِطَعَامِ أَهْلِ الكِتَابِ وَذَبَائِحِهِمْ", "wa lâ ba’sa bi-ta‘âmi ahli l-kitâbi wa dhabâ’ihihim", "« On peut sans inconvénient manger des aliments des gens du Livre »… « et des animaux immolés par eux »")], [
 "Les gens du Livre, ce sont les juifs et les chrétiens. On peut manger leur nourriture, et les bêtes qu'ils ont égorgées.",
 "Aujourd'hui, dans les abattoirs, la bête n'est pas toujours égorgée. Les savants ne sont pas tous d'accord sur cette viande.",
 "Dans le doute, choisis une viande dont tu connais l'origine."]),
tb(4, "La chasse", C % 71, [
 cit(0, "وَالصَّيْدُ لِلَّهْوِ مَكْرُوهٌ<br>وَالصَّيْدُ لِغَيْرِ اللَّهْوِ مُبَاحٌ", "wa s-saydou li-l-lahwi makroûhoun wa s-saydou li-ghayri l-lahwi moubâh", "« Chasser pour se divertir est blâmable, mais chasser dans un autre but que la distraction est licite »")], [
 "Et la chasse ? Chasser pour se nourrir est permis.",
 "Chasser juste pour s'amuser n'est pas bien. Une vie, même celle d'un animal, n'est pas un jeu.",
 "Le chasseur dit le nom de Dieu. Si la bête est encore vivante quand il la trouve, il l'égorge."]),
tb(5, "Quand un enfant naît", C % "71-72", [
 mot(1, "العَقِيقَة", "al-‘aqîqa", "le mouton de la naissance"), pt(2, "Au septième jour"), rep(5)], [
 "Cinquième partie. Un bébé est né. Quelle joie !",
 ("Au septième jour, il est recommandé d'offrir un mouton. C'est العَقِيقَة.", .7),
 "On ne compte pas le jour de la naissance.",
 "On en mange, et on en donne.",
 "On peut aussi raser les cheveux du bébé, et donner leur poids en argent aux pauvres.",
 ("Répète : العَقِيقَة.", 3.0)]),
tb(5, 'La circoncision', "رِسَالَة, chapitre 29, p. 72. " + B, [
 pt(0, "« La circoncision est une pratique d'obligation pour les enfants mâles »")], [
 "Pour les garçons, la circoncision est une sunna obligatoire. Aujourd'hui, c'est un médecin qui la fait."]),
tb(5, 'Un mot sur la guerre', "رِسَالَة, chapitre 30, p. 72-74. " + B, [
 pt(0, '« Le Jihâd » : chapitre 30')], [
 "Il y a aussi des règles sur la guerre. Elles concernent un État et son chef, jamais une personne seule. Ce n'est pas ta vie de tous les jours, et nous n'en ferons pas de leçon."]),
*fin(32, 5, "رِسَالَة, chapitre 29, p. 68-71", [
 ("Peut-on vendre la peau de la bête offerte ?", "Non", "Peut-on vendre la peau de la bête que l'on a offerte ?", "Non, on ne vend rien."),
 ("Combien de jours pour faire le sacrifice ?", "Trois", "Combien de jours a-t-on pour faire le sacrifice ?", "Trois jours."),
 ("Peut-on chasser juste pour s'amuser ?", "C'est déconseillé", "Est-ce bien de chasser juste pour s'amuser ?", "Non, c'est déconseillé.")],
 [("Dire « بِسْمِ اللَّهِ » avant chaque repas", "Cette semaine, pense à dire بِسْمِ اللَّهِ avant chaque repas."),
  ("Regarder d'où vient la viande que l'on achète", "Et regarde d'où vient la viande que tu achètes.")],
 ("Chapitre 31 : tenir sa parole, les serments et les vœux", "Dans la leçon trente-trois, nous parlerons de la parole donnée : les serments et les vœux."), "رِسَالَة, chapitres 29 à 31, p. 68-76")]
SOURCES = sources("chapitre 29", ["وَالأُضْحِيَّةُ سُنَّةٌ وَاجِبَةٌ عَلَى مَنِ اسْتَطَاعَهَا", "وَلَا يُبَاعُ شَيْءٌ مِنَ الأُضْحِيَّةِ جِلْدٌ وَلَا غَيْرُهُ", "وَالعَقِيقَةُ سُنَّةٌ مُسْتَحَبَّةٌ"])
RELECTEUR = '''- **À vérifier en priorité** : le livre (p. 72) parle aussi de l'excision des filles, qu'il dit recommandable. La leçon ne l'enseigne pas et n'en parle pas : c'est une mutilation interdite par la loi, et dangereuse.
- « Aujourd'hui, c'est un médecin qui la fait » (circoncision) est de nous.
- Le chapitre 30 (la guerre) est nommé en une phrase, sans leçon.
- **À vérifier en priorité** : la viande des abattoirs d'aujourd'hui. Le livre permet la viande des juifs et des chrétiens. La leçon le dit, puis signale le désaccord des savants sur les bêtes qui ne sont pas égorgées.
- **Laissé de côté volontairement** : la dernière phrase du chapitre sur la circoncision des garçons et l'excision des filles. L'excision est dangereuse et interdite par la loi dans beaucoup de pays. La leçon n'en parle pas.
- La loi du pays et l'abattoir ne sont pas dans le livre.
- Le mouton d'un an : le livre cite aussi d'autres avis (huit mois, dix mois).
- Les détails de l'égorgement, des peaux, des graisses et de la souris tombée dans l'huile ne sont pas repris.
- « Une vie, même celle d'un animal, n'est pas un jeu » est de nous.
- Le chapitre 30 (la guerre) n'est pas annoncé : à décider avec le propriétaire.''' + REGLES
