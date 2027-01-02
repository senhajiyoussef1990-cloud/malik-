# Leçon 29. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 29, "Les troupeaux, et la zakat de la fin du Ramadan"
PLAN = ['Rappel', 'Les troupeaux', 'Compter avec honnêteté', 'La zakat de la fin du jeûne', 'Quand la donner']
C5, C6, C7 = "رِسَالَة, chapitre 25, p. 59. " + B, "رِسَالَة, chapitre 26, p. %s. " + B, "رِسَالَة, chapitre 27, p. 64. " + B
T = [
*debut(29, "vingt-neuvième", "Les récoltes, les troupeaux,<br>et la fin du Ramadan", "chapitres 25 à 27", [
 f"Un champ de blé, un troupeau de moutons : ce sont aussi des cadeaux de {DIEU}. On en donne donc une part.",
 "Puis nous verrons un don que presque tout le monde fait, à la fin du Ramadan."]),
rappel(29, "رِسَالَة, chapitre 25, p. 59", [
 ("La zakat de l'argent : on divise par combien ?", "Par 40", "Pour la zakat de l'argent, on divise par combien ?", "Par quarante."),
 ("Combien de fois par an ?", "Une fois", "Combien de fois par an donne-t-on la zakat de l'argent ?", "Une fois.")]),
tb(2, "À partir de combien de bêtes ?", C6 % "62-63", [
 lig(1, "خَمْسِ ذَوْدٍ", "khamsi dhawd", "5 chameaux", "on donne un mouton ou une chèvre"),
 lig(2, "ثَلَاثِينَ", "thalâthîn", "30 vaches", "on donne un veau de deux ans"),
 lig(3, "أَرْبَعِينَ شَاةً", "arba‘îna châtan", "40 moutons ou chèvres", "on donne une bête")], [
 "Deuxième partie. Un berger regarde son troupeau. Il donne une part à partir de combien de bêtes ?",
 "Cinq chameaux : il donne un mouton ou une chèvre.",
 "Trente vaches : il donne un veau de deux ans.",
 "Quarante moutons : il en donne un. Avec trente-neuf, il ne donne rien."]),
tb(2, 'Et si le troupeau est plus grand ?', "رِسَالَة, chapitre 26, p. 62-63. " + B, [
 pt(0, '10 chameaux : 2 ; 15 : 3 ; 20 : 4 moutons ou chèvres. À partir de 25 : une jeune chamelle'),
 pt(1, '40 vaches : une vache dans sa quatrième année'),
 pt(2, 'Plus de 120 moutons : 2 bêtes ; plus de 200 : 3 ; puis une par centaine')], [
 'Quand le troupeau grandit, la part grandit aussi, par étages. Dix chameaux, deux moutons. Et à partir de vingt-cinq, une jeune chamelle.',
 'Quarante vaches : une vache de quatre ans.',
 'Plus de cent vingt moutons : deux bêtes. Plus de deux cents : trois. Ensuite, une de plus à chaque centaine.',
 'Inutile de tout apprendre. Le berger qui en a besoin regarde le tableau.']),
tb(3, 'Compter honnêtement', "رِسَالَة, chapitre 26, p. 63. " + B, [
 pt(0, 'On compte ensemble « les ovins et les caprins »'),
 pt(1, '« Quand deux troupeaux sont mélangés » : chacun paie sa part'),
 pt(2, "Ni réunir, ni séparer les bêtes « pour échapper à l'impôt »")], [
 'Troisième partie. Pour compter, on met ensemble les moutons et les chèvres.',
 "Deux bergers ont mélangé leurs bêtes ? Chacun paie selon ce qu'il possède.",
 "Et l'on ne sépare pas son troupeau, juste avant la date, pour payer moins."]),
tb(3, "Ni la pire, ni la meilleure", C6 % 63, [
 cit(1, "وَلَا خِيَارُ أَمْوَالِ النَّاسِ", "wa lâ khiyârou amwâli n-nâs", "ni « les animaux qui sont les meilleurs du troupeau »"),
 pt(0, "Ni les tout petits, ni les bêtes trop vieilles")], [
 "On ne donne pas une bête trop jeune, ni une bête trop vieille.",
 "Mais on ne prend pas non plus les plus belles bêtes du berger.",
 "On cherche ce qui est juste, pour les pauvres et pour lui."]),
tb(4, "La zakat de la fin du jeûne", "Mot tiré du livre, رِسَالَة, chapitre 27, p. 64", [
 mot(1, "زَكَاةُ الفِطْر", "zakâtou l-fitr", "la zakat de la fin du jeûne"), rep(3)], [
 "Quatrième partie. Le Ramadan se termine. Avant de faire la fête, on pense aux pauvres.",
 ("Ce don s'appelle زَكَاةُ الفِطْر.", .7),
 "Ainsi, ce jour-là, tout le monde peut manger.",
 ("Répète : زَكَاةُ الفِطْر.", 3.0)]),
tb(4, "Combien ?", C7, [
 cit(0, "صَاعًا عَنْ كُلِّ نَفْسٍ", "sâ‘an ‘an koulli nafs", "un ṣâ‘ par personne : quatre fois deux mains pleines"),
 pt(1, "« de la nourriture la plus répandue dans chaque pays »")], [
 "Combien ? Quatre fois ce que contiennent deux mains réunies. Cela fait entre deux et trois kilos.",
 "On donne ce que les gens mangent le plus dans le pays : du blé, du riz, des dattes, ou de la semoule.",
 "Aujourd'hui, beaucoup de mosquées demandent une petite somme d'argent à la place. Il existe plusieurs avis : suis ta mosquée."]),
tb(4, "Pour chaque personne", C7, [
 cit(0, "عَلَى كُلِّ كَبِيرٍ أَوْ صَغِيرٍ ذَكَرٍ أَوْ أُنْثَى", "‘alâ koulli kabîrin aw saghîrin dhakarin aw ounthâ", "« tout musulman majeur ou mineur de l'un ou de l'autre sexe »"),
 pt(2, "Pour l'enfant « qui n'a pas de biens propres, par son père »")], [
 "On la donne pour chaque personne de la famille : les grands et les petits, les hommes et les femmes.",
 "Même pour un bébé.",
 "Le père donne pour ses enfants, et pour ceux dont il a la charge."]),
tb(5, "Le bon moment", C7, [
 cit(0, "وَيُسْتَحَبُّ إِخْرَاجُهَا إِذَا طَلَعَ الفَجْرُ<br>مِنْ يَوْمِ الفِطْرِ", "wa youstahabbou ikhrâjouhâ idhâ tala‘a l-fajrou min yawmi l-fitr", "« dès l'aurore du jour de la rupture du jeûne »"),
 pt(2, "Et manger « avant de se rendre » à la prière")], [
 "Cinquième partie. Le meilleur moment, c'est le matin de la fête, à l'aube, avant d'aller prier.",
 "En pratique, prépare ton don quelques jours avant, pour que les pauvres le reçoivent à temps.",
 "Ce matin-là, on mange aussi quelque chose avant de sortir. Le jeûne est bien fini."], [["aube", 0]]),
*fin(29, 5, "رِسَالَة, chapitres 26 et 27, p. 62-64", [
 ("La zakat de la fin du jeûne : quel est le meilleur moment ?", "Le matin de la fête, à l'aube", "Quel est le meilleur moment pour donner la zakat de la fin du jeûne ?", "Le matin de la fête, à l'aube."),
 ("À partir de combien de moutons ?", "40", "À partir de combien de moutons donne-t-on la zakat ?", "À partir de quarante."),
 ("La zakat de la fin du jeûne : pour qui ?", "Pour chaque personne", "La zakat de la fin du jeûne, pour qui la donne-t-on ?", "Pour chaque personne de la famille.")],
 [("Compter les personnes de sa famille", "Compte les personnes de ta famille. Tu sauras combien de parts donner."),
  ("Demander à sa mosquée comment elle fait", "Et demande à ta mosquée comment elle organise ce don.")],
 ("Chapitre 28 : se préparer au pèlerinage", "Dans la leçon trente, nous partons pour La Mecque. Tu apprendras à te préparer au pèlerinage."), "رِسَالَة, chapitres 26 à 28, p. 62-67")]
SOURCES = sources("chapitres 25 à 27", ["وَلَا زَكَاةَ مِنَ الحَبِّ وَالتَّمْرِ فِي أَقَلَّ مِنْ خَمْسَةِ أَوْسُقٍ", "فَإِذَا بَلَغَتْهَا فَفِيهَا شَاةٌ جَذَعَةٌ أَوْ ثَنِيَّةٌ", "وَتُؤَدَّى مِنْ جُلِّ عَيْشِ أَهْلِ ذَلِكَ البَلَدِ"])
RELECTEUR = '''- **À vérifier en priorité** : la zakat de la fin du jeûne en argent. Le livre parle de nourriture. La leçon dit qu'il existe plusieurs avis et renvoie à la mosquée.
- « Entre deux et trois kilos » et « plusieurs centaines de kilos » (cinq charges, environ 650 kilos) sont des équivalents d'aujourd'hui, ajoutés par nous.
- « Prépare ton don quelques jours avant » n'est pas dans le livre.
- La part à donner sur une récolte (un dixième, ou un vingtième si l'on arrose soi-même) n'est pas dans ce chapitre : la leçon ne la dit pas. Faut-il l'ajouter ?
- Les tableaux complets des chameaux, des vaches et des moutons ne sont pas repris : la leçon donne seulement le premier nombre.
- Le livre cite aussi l'esclave pour la zakat de la fin du jeûne : la leçon ne le dit pas.''' + REGLES
