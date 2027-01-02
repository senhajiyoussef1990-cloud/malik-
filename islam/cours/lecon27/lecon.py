# Leçon 27. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 27, "La retraite à la mosquée"
PLAN = ['Rappel', "Qu'est-ce que c'est ?", 'Combien de temps ?', "Ce que l'on évite", 'Entrer et sortir']
C = "رِسَالَة, chapitre 24, p. %s. " + B
T = [
*debut(27, "vingt-septième", "La retraite à la mosquée", "chapitre 24", [
 f"Parfois, on a besoin de silence. On laisse le travail, le téléphone et les visites, pour être seul avec {DIEU}.",
 "C'est possible, pendant quelques jours, à la mosquée. Voyons comment."]),
rappel(27, "رِسَالَة, chapitre 23, p. 55-57", [
 ("Un jour de jeûne manqué : que fait-on ?", "On le refait", "Quand on a manqué un jour de jeûne, que fait-on ?", "On le refait, après le Ramadan."),
 ("Jeûne-t-on le jour de la fête ?", "Non", "Peut-on jeûner le jour de la fête ?", "Non, c'est interdit.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 24, p. 58", [
 mot(1, "الِاعْتِكَاف", "al-i‘tikâf", "la retraite à la mosquée"), rep(3)], [
 "Deuxième partie. Cette retraite porte un nom.",
 ("En arabe, c'est الِاعْتِكَاف.", .7),
 "On reste à la mosquée, jour et nuit, pour prier, lire le Coran et penser à Dieu.",
 ("Répète : الِاعْتِكَاف.", 3.0)]),
tb(2, "Est-ce obligatoire ?", C % 58, [
 cit(0, "وَالِاعْتِكَافُ مِنْ نَوَافِلِ الخَيْرِ", "wa l-i‘tikâfou min nawâfili l-khayr", "« La retraite spirituelle est parmi les pratiques surérogatoires excellentes »")], [
 "Non, ce n'est pas obligatoire. C'est une très belle action, en plus.",
 "Beaucoup de musulmans la font à la fin du Ramadan."]),
tb(2, "Trois conditions", C % 58, [
 cit(0, "وَلَا اعْتِكَافَ إِلَّا بِصِيَامٍ", "wa la ‘tikâfa illâ bi-siyâm", "« Le jeûne est une condition de la retraite spirituelle »"),
 pt(1, "« Elle doit être ininterrompue »"),
 pt(2, "elle « ne se fait que dans les mosquées »")], [
 "Il y a trois conditions. Un : il faut jeûner, même en dehors du Ramadan.",
 "Deux : les jours se suivent, sans coupure.",
 "Trois : on la fait dans une mosquée, pas à la maison.",
 "Et si un vendredi tombe pendant ta retraite, choisis une mosquée où l'on fait la prière du vendredi."]),
tb(3, "Combien de jours ?", C % "58-59", [
 cit(0, "وَأَقَلُّ مَا هُوَ أَحَبُّ إِلَيْنَا<br>مِنَ الِاعْتِكَافِ عَشَرَةُ أَيَّامٍ", "wa aqallou mâ houwa ahabbou ilaynâ mina l-i‘tikâfi ‘acharatou ayyâm", "Ce que l'école préfère : dix jours, au moins"),
 pt(1, "On peut faire moins : un jour et une nuit")], [
 "Combien de temps ? Dans l'école malikite, on aime que cela dure au moins dix jours.",
 "Mais on peut faire moins, par exemple un jour et une nuit."]),
tb(3, "Ce qui fait tout recommencer", C % 58, [
 cit(1, "وَمَنْ أَفْطَرَ فِيهِ مُتَعَمِّدًا<br>فَلْيَبْتَدِىءِ اعْتِكَافَهُ", "wa man aftara fîhi mouta‘ammidan fa-l-yabtadi’i ‘tikâfah", "S'il rompt le jeûne exprès, « il devra la recommencer »"),
 pt(2, "De même après des rapports, « soit de nuit, soit de jour »")], [
 "Deux choses cassent la retraite, et il faut alors tout recommencer.",
 "La première : manger exprès pendant la journée.",
 "La seconde : avoir des rapports entre époux, même la nuit."]),
tb(3, "Si tu tombes malade", C % 58, [
 cit(0, "وَإِنْ مَرِضَ خَرَجَ إِلَى بَيْتِهِ<br>فَإِذَا صَحَّ بَنَى عَلَى مَا تَقَدَّمَ", "wa in marida kharaja ilâ baytihi fa-idhâ sahha banâ ‘alâ mâ taqaddam", "« Quand il sera rétabli, il reprendra sa retraite au point où il l'avait laissée »")], [
 "Tu tombes malade ? Tu rentres chez toi.",
 "Quand tu vas mieux, tu reviens aussitôt, et tu continues là où tu t'étais arrêté. Tu ne perds rien.",
 "Pour une femme qui a ses règles, c'est pareil : elle rentre, puis elle revient."]),
tb(4, "On ne sort pas", C % 59, [
 cit(0, "وَلَا يَخْرُجُ المُعْتَكِفُ مِنْ مُعْتَكَفِهِ<br>إِلَّا لِحَاجَةِ الإِنْسَانِ", "wa lâ yakhroujou l-mou‘takifou min mou‘takafihi illâ li-hâjati l-insân", "sortir seulement « pour satisfaire aux humaines nécessités »"),
 pt(2, "Ni visite aux malades, ni funérailles, ni commerce")], [
 "Quatrième partie. Pendant la retraite, on reste à l'intérieur.",
 "On sort seulement pour les besoins naturels, comme aller aux toilettes.",
 "On ne sort pas pour visiter un malade, ni pour un enterrement, ni pour vendre ou acheter.",
 "Ce sont de bonnes actions, mais en ce moment, tu as choisi autre chose."]),
tb(5, "Quand entrer, quand sortir", C % 59, [
 cit(1, "وَلْيَدْخُلْ مُعْتَكَفَهُ قَبْلَ غُرُوبِ الشَّمْسِ", "wa l-yadkhoul mou‘takafahou qabla ghouroûbi ch-chams", "« Il y entrera avant le coucher du soleil »"),
 pt(2, "Il sort « après le coucher du soleil du dernier jour »")], [
 "Cinquième partie. Tu te rappelles ? En islam, la journée commence le soir.",
 "On entre donc à la mosquée avant le coucher du soleil.",
 "Et on sort le dernier jour, quand le soleil est couché.",
 "Si la retraite finit la veille de la fête, on dort à la mosquée, et on part le matin, à la prière de la fête."], [["couchant", 1]]),
tb(5, 'Ce qui reste permis', "رِسَالَة, chapitre 24, p. 58. " + B, [
 pt(0, "« L'imam de la mosquée peut, sans inconvénient, y faire retraite. »"),
 pt(1, "« peut se marier lui-même et présider au mariage d'autrui »")], [
 "L'imam de la mosquée peut faire cette retraite, lui aussi.",
 'Et même un mariage peut être conclu pendant ces jours.']),
*fin(27, 5, "رِسَالَة, chapitre 24, p. 58-59", [
 ("Où fait-on cette retraite ?", "À la mosquée", "Où fait-on cette retraite ?", "À la mosquée."),
 ("Faut-il jeûner ?", "Oui", "Pendant la retraite, faut-il jeûner ?", "Oui, c'est une condition."),
 ("Quand entre-t-on ?", "Avant le coucher du soleil", "À quel moment entre-t-on à la mosquée ?", "Avant le coucher du soleil.")],
 [("Passer dix minutes au calme, sans téléphone", "Passe dix minutes au calme, sans téléphone, et pense à Dieu."),
  ("Chercher une mosquée qui accueille les retraites", "Et cherche une mosquée qui accueille les retraites, près de chez toi.")],
 ("Chapitre 25 : la zakat, donner une part de son argent", "Dans la leçon vingt-huit, nous verrons la zakat : une part de ce que l'on possède, pour ceux qui en ont besoin."), "رِسَالَة, chapitres 24 et 25, p. 58-61")]
SOURCES = sources("chapitre 24", ["وَلَا يَكُونُ إِلَّا مُتَتَابِعًا وَلَا يَكُونُ إِلَّا فِي المَسَاجِدِ", "وَلَا يَعُودُ مَرِيضًا وَلَا يُصَلِّي عَلَى جَنَازَةٍ وَلَا يَخْرُجُ لِتِجَارَةٍ"])
RELECTEUR = '''- **À vérifier en priorité** : la durée. Le texte arabe dit « le moins que nous préférons est dix jours ». La traduction française dit « la durée maximum ». La leçon suit l'arabe.
- « Beaucoup de musulmans la font à la fin du Ramadan », « prier, lire le Coran et penser à Dieu » et le téléphone sont de nous.
- « On peut faire moins, un jour et une nuit » est tiré de ce que le livre dit du vœu d'une nuit. Est-ce juste pour une retraite sans vœu ?
- Le livre dit que l'on peut se marier pendant la retraite, et que l'imam peut la faire : la leçon n'en parle pas.
- Le verset cité dans ce chapitre (sourate 2, verset 187) n'est pas montré.''' + REGLES
