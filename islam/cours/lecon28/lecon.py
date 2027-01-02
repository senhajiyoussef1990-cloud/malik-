# Leçon 28. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 28, "La zakat : donner une part de son argent"
PLAN = ['Rappel', "Qu'est-ce que la zakat ?", "L'or et l'argent", 'Commerce et dettes', 'Ce qui ne compte pas']
C = "رِسَالَة, chapitre 25, p. %s. " + B
T = [
*debut(28, "vingt-huitième", "La zakat", "chapitre 25", [
 f"Tout ce que nous avons vient de {DIEU}. Et dans cet argent, il y a une part pour les pauvres.",
 "Qui doit donner, combien, et quand ? Tu vas voir, le calcul est facile."]),
rappel(28, "رِسَالَة, chapitre 24, p. 58", [
 ("La retraite : où la fait-on ?", "À la mosquée", "La retraite, où la fait-on ?", "À la mosquée."),
 ("Est-elle obligatoire ?", "Non", "Est-elle obligatoire ?", "Non, c'est une belle action en plus.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 25, p. 59", [
 mot(1, "الزَّكَاة", "az-zakât", "la part obligatoire pour les pauvres"), rep(3)], [
 "Deuxième partie. Le mot du jour est court.",
 ("C'est الزَّكَاة.", .7),
 "C'est l'un des cinq piliers de l'islam, comme la prière et le jeûne.",
 ("Répète : الزَّكَاة.", 3.0)]),
tb(2, "C'est une obligation", C % 59, [
 cit(0, "وَزَكَاةُ العَيْنِ وَالحَرْثِ<br>وَالمَاشِيَةِ فَرِيضَةٌ", "wa zakâtou l-‘ayni wa l-harthi wa l-mâchiyati farîda", "« sur l'argent, sur les récoltes et le bétail »… « une prescription divine »")], [
 "La zakat est obligatoire sur trois choses : l'argent, les récoltes et les troupeaux.",
 "Aujourd'hui, nous parlons des récoltes et de l'argent. Les troupeaux, ce sera dans la prochaine leçon.",
 "Ce n'est pas un cadeau que l'on fait aux pauvres. C'est leur part."]),
tb(2, "Le jour de la récolte", C % 59, [
 cit(0, "فَأَمَّا زَكَاةُ الحَرْثِ فَيَوْمَ حَصَادِهِ", "fa-ammâ zakâtou l-harthi fa-yawma hasâdih", "« Pour les récoltes, cet impôt doit être payé le jour de la moisson »"),
 pt(1, "Le blé, l'orge, les dattes, les raisins secs, les olives…")], [
 "Pour les récoltes, on n'attend pas un an. On donne le jour où l'on récolte.",
 "Cela concerne ce qui se garde longtemps : le blé, l'orge, les dattes, les raisins secs, ou les olives, pour leur huile."]),
tb(2, "Quel minimum ?", C % 59, [
 pt(0, "Rien « pour moins de cinq charges de céréales ou de dattes »"),
 cit(1, "وَلَا زَكَاةَ فِي الفَوَاكِهِ وَالخُضَرِ", "wa lâ zakâta fi l-fawâkihi wa l-khoudar", "« Point de zakat sur les fruits et légumes frais »")], [
 "Il y a un minimum : cinq charges. C'est une grande quantité, plusieurs centaines de kilos.",
 "Et pour les fruits et les légumes frais, comme les pommes ou les tomates, on ne donne rien.",
 "Si tu as un petit potager, tu peux dormir tranquille."]),
tb(3, "Une quantité minimum", C % "59-60", [
 cit(1, "وَلَا زَكَاةَ مِنَ الذَّهَبِ<br>فِي أَقَلَّ مِنْ عِشْرِينَ دِينَارًا", "wa lâ zakâta mina dh-dhahabi fî aqalla min ‘ichrîna dînâran", "pas de zakat « sur l'or en quantité moindre que vingt dinars »"),
 pt(2, "20 dinars : environ 85 grammes d'or")], [
 "Troisième partie. Celui qui a peu d'argent ne paie pas la zakat. Il faut avoir une quantité minimum.",
 "Pour l'or, c'est vingt dinars. Le dinar était une pièce en or.",
 "Aujourd'hui, on compte environ quatre-vingt-cinq grammes d'or. Ta mosquée peut te dire combien cela fait en argent, cette année.",
 "Pour l'argent métal, c'était deux cents pièces, que l'on appelait des dirhams."]),
tb(3, "Le calcul", C % 59, [
 cit(0, "نِصْفُ دِينَارٍ رُبُعُ العُشْرِ", "nisfou dînârin roubou‘ou l-‘ouchr", "« un demi dinar, soit le quart du dixième »"),
 pt(1, "1 sur 40, c'est-à-dire 2,5 %"), pt(3, "4 000 euros : 100 euros")], [
 "Combien donner ? Le quart du dixième.",
 "Cela fait un sur quarante. Ou, si tu préfères, deux et demi pour cent.",
 "Le plus simple : tu divises par quarante.",
 "Un exemple, si tu dépasses le minimum. Tu as quatre mille euros : tu divises par quarante, et tu donnes cent euros."]),
tb(3, "Une année complète", C % 59, [
 cit(0, "وَالعَيْنُ وَالمَاشِيَةُ فَفِي كُلِّ حَوْلٍ مَرَّةً", "wa l-‘aynou wa l-mâchiyatou fa-fî koulli hawlin marra", "« pour l'argent et le bétail, une fois par an »")], [
 "Il y a une autre condition : le temps.",
 "Tu as gardé cet argent pendant une année entière ? Alors tu donnes la zakat. Une fois par an, pas plus.",
 "On compte l'année du calendrier musulman, celui de la lune."]),
tb(4, 'Les marchandises', "رِسَالَة, chapitre 25, p. 60. " + B, [
 pt(0, "« tant qu'ils ne sont pas destinés au commerce »"),
 pt(1, '« ces personnes devront estimer leur avoir … chaque année et payer la zakât là-dessus »')], [
 "Quatrième partie. Les objets ne comptent pas, sauf si l'on en fait commerce.",
 'Un commerçant compte, chaque année, ce que valent ses marchandises. Il ajoute son argent, et il donne la zakat sur le tout.']),
tb(4, "Si tu dois de l'argent", C % 60, [
 pt(0, "Ta dette se retire de ton argent"),
 pt(2, "On te doit de l'argent : pas de zakat avant d'être remboursé")], [
 "Tu as des dettes ? Tu les retires d'abord de ton argent.",
 "S'il ne te reste plus assez, tu n'as pas de zakat à payer.",
 "Et si c'est quelqu'un d'autre qui te doit de l'argent, tu attends. Quand il te rembourse, tu donnes la zakat, pour une seule année."]),
tb(4, 'Même pour un enfant', "رِسَالَة, chapitre 25, p. 61. " + B, [
 pt(0, '« La zakât est due par les mineurs sur leurs biens »')], [
 "Un enfant a de l'argent à lui, un héritage par exemple ? On donne aussi la zakat sur cet argent."]),
tb(5, "Ce qui ne compte pas", C % 61, [
 cit(0, "وَلَا مَا يُتَّخَذُ لِلْقِنْيَةِ مِنَ الرِّبَاعِ وَالعُرُوضِ", "wa lâ mâ youttakhadhou li-l-qinyati mina r-ribâ‘i wa l-‘ouroûd", "« ni sur sa maison, ni sur les acquisitions destinées à l'usage personnel »"),
 pt(1, "« ni sur les bijoux d'usage personnel »")], [
 "Cinquième partie. Ta maison, ta voiture, tes meubles, tes habits : tu ne paies rien pour eux.",
 "Les bijoux qu'une femme porte ne comptent pas non plus. Il existe un autre avis : certaines écoles les comptent."]),
tb(5, 'Les mines et les trésors', "رِسَالَة, chapitre 25, p. 61-62. " + B, [
 pt(0, 'Les mines : « le quart du dixième (2,50 %) »'),
 pt(1, "« Sur le trésor enfoui … l'inventeur devra payer le cinquième. »")], [
 "Celui qui tire de l'or ou de l'argent d'une mine donne un quarantième, le jour même.",
 'Celui qui découvre un trésor très ancien donne un cinquième.',
 "Autrefois, les États prenaient aussi un impôt aux non-musulmans, et aux commerçants de passage. C'était l'affaire de ces États."]),
tb(5, "À qui la donner ?", "Coran, sourate 9, verset 60 (les personnes qui reçoivent la zakat)", [
 pt(0, "D'abord, les pauvres et ceux qui sont dans le besoin"), pt(2, "Par une mosquée ou une association sérieuse")], [
 "À qui la donner ? D'abord aux pauvres, et à ceux qui sont dans le besoin.",
 "Le Coran donne la liste complète, dans la sourate neuf, au verset soixante.",
 "Tu peux la donner toi-même, ou passer par une mosquée ou une association sérieuse.",
 "Et on la donne avec discrétion, sans jamais humilier celui qui reçoit."]),
*fin(28, 5, "رِسَالَة, chapitre 25, p. 59-61", [
 ("Combien de temps faut-il garder l'argent ?", "Un an", "Pour payer la zakat, combien de temps faut-il avoir gardé l'argent ?", "Un an."),
 ("Par combien divise-t-on ?", "Par 40", "Pour faire le calcul, par combien divise-t-on ?", "Par quarante."),
 ("Paie-t-on la zakat sur sa maison ?", "Non", "Paie-t-on la zakat sur la maison que l'on habite ?", "Non.")],
 [("Faire le calcul pour 8 000 euros", "Entraîne-toi : calcule la zakat pour huit mille euros. La réponse est deux cents."),
  ("Noter la date, si l'on a assez d'argent", "Et si tu as assez d'argent, note la date, pour compter ton année.")],
 ("Chapitres 25 à 27 : les récoltes, les troupeaux, et la fin du Ramadan", "Dans la leçon vingt-neuf, nous verrons les récoltes, les troupeaux, et le don de la fin du Ramadan."), "رِسَالَة, chapitres 25 à 27, p. 59-64")]
SOURCES = sources("chapitre 25", ["وَمَنْ لَهُ مَالٌ تَجِبُ فِيهِ الزَّكَاةُ وَعَلَيْهِ دَيْنٌ مِثْلُهُ أَوْ يَنْقُصُهُ عَنْ مِقْدَارِ مَالِ الزَّكَاةِ فَلَا زَكَاةَ عَلَيْهِ", "وَلَا زَكَاةَ عَلَيْهِ فِي دَيْنٍ حَتَّى يَقْبِضَهُ"])
RELECTEUR = '''- **À vérifier en priorité** : les équivalents d'aujourd'hui. Vingt dinars = environ 85 grammes d'or, et les billets comptés comme l'or : ce n'est pas dans le livre. Faut-il compter sur l'or ou sur l'argent métal (200 dirhams, environ 595 grammes) ?
- La dette : le livre dit qu'elle ne retire la zakat que si la personne n'a pas d'autres biens pour la payer (un second logement, par exemple). La leçon simplifie. Est-ce acceptable ?
- À qui donner : ce chapitre ne le dit pas. La leçon renvoie au Coran, sourate 9, verset 60.
- Le commerçant : le livre distingue celui qui vend sans arrêt (il estime sa marchandise chaque année) et celui qui attend une hausse des prix. La leçon dit seulement que les marchandises comptent.
- « La zakat est l'un des cinq piliers », la voiture, les meubles, et « on la donne avec discrétion » sont de nous.
- Le chapitre parle aussi des esclaves, des mines, des trésors et de l'impôt des non-musulmans (jizya). La leçon n'en parle pas.''' + REGLES
