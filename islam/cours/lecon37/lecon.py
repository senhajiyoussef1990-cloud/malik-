# Leçon 37. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 37, "Le testament, les dons et les objets trouvés"
PLAN = ['Rappel', 'Le testament', 'Donner', "Ce que l'on te confie", 'Ce que tu trouves']
C5, C6 = "رِسَالَة, chapitre 35, p. %s. " + B, "رِسَالَة, chapitre 36, p. %s. " + B
T = [
*debut(37, "trente-septième", "Le testament, les dons<br>et les objets trouvés", "chapitres 35 et 36", [
 f"Nos affaires ne sont pas vraiment à nous. Tout appartient à {DIEU}, et un jour, nous laisserons tout.",
 "Alors, que faire de ce que l'on possède ? Et de ce qui est aux autres ?"]),
rappel(37, "رِسَالَة, chapitre 34, p. 88-89", [
 ("Je prête 100 euros : combien doit-on me rendre ?", "100 euros", "Je prête cent euros. Combien doit-on me rendre ?", "Cent euros, pas plus."),
 ("L'objet a un défaut : que fait-on ?", "On le dit", "Tu vends un objet qui a un défaut. Que fais-tu ?", "Je le dis à l'acheteur.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 35, p. 94", [
 mot(1, "الوَصِيَّة", "al-wasiyya", "le testament"), rep(3)], [
 "Deuxième partie. Un testament, c'est un papier où l'on écrit ce que l'on veut, pour après sa mort.",
 ("En arabe, c'est الوَصِيَّة.", .7),
 "Ce n'est pas seulement pour les personnes âgées.",
 ("Répète : الوَصِيَّة.", 3.0)]),
tb(2, "Deux limites", C5 % 94, [
 cit(1, "وَلَا وَصِيَّةَ لِوَارِثٍ<br>وَالوَصَايَا خَارِجَةٌ مِنَ الثُّلُثِ", "wa lâ wasiyyata li-wârithin wa l-wasâyâ khârijatoun mina th-thoulouth", "« Il ne peut y avoir de legs en faveur d'un héritier légitime »"),
 pt(2, "Pas plus d'un tiers")], [
 "Celui qui a des biens prépare son testament. Il y a deux limites.",
 "Un : on ne donne pas par testament à une personne qui hérite déjà, comme son fils ou sa femme. Ce ne serait pas juste pour les autres.",
 "Deux : on ne donne pas plus du tiers de ce que l'on a. Le reste est pour la famille.",
 "Et tant que l'on est vivant, on peut changer d'avis."]),
tb(2, 'Le cas des esclaves', "رِسَالَة, chapitre 35, p. 94-97. " + B, [
 pt(1, "« L'affranchissement » : chapitre 35")], [
 'À cette époque, il y avait encore des esclaves.',
 'On pouvait écrire dans son testament : il sera libre après ma mort. Leur rendre la liberté est une très belle action.',
 "Aujourd'hui, l'esclavage est interdit partout. Nous n'étudions donc pas ces règles."]),
tb(2, "Qu'est-ce qu'on y écrit ?", "Conseils de la leçon", [
 pt(0, "Ses dettes"), pt(1, "Ce que l'on garde pour les autres"), pt(2, "Comment on veut être enterré")], [
 "Écris d'abord tes dettes. Ta famille pourra les rembourser.",
 "Écris aussi les objets que l'on t'a confiés.",
 "Et si tu es converti, écris que tu veux être enterré selon l'islam. Ta famille ne peut pas le deviner."]),
tb(3, "Acheter la part de l'autre", "رِسَالَة, chapitre 36, p. 97-98. " + B, [
 pt(0, "« La šuf'a ne s'exerce que sur les choses indivises »"),
 pt(1, '« Celui qui est présent sur les lieux ne peut plus user du droit … après un an »')], [
 "Troisième partie. Deux personnes ont une maison ensemble, et l'une vend sa part. L'autre a le droit de la racheter avant un étranger, au même prix.",
 "Mais si elle est sur place, et qu'elle attend plus d'un an, elle perd ce droit."]),
tb(3, "Donner pour de vrai", C6 % 98, [
 cit(1, "وَلَا تَتِمُّ هِبَةٌ وَلَا صَدَقَةٌ وَلَا حُبُسٌ إِلَّا بِالحِيَازَةِ", "wa lâ tatimmou hibatoun wa lâ sadaqatoun wa lâ houbousoun illâ bi-l-hiyâza", "Le don et l'aumône « ne sont accomplis que par la prise de possession »")], [
 "Quand un don est-il vraiment un don ?",
 "Quand l'autre l'a reçu. Promettre, ce n'est pas encore donner.",
 "Et ce que tu as donné aux pauvres, tu ne le reprends pas. Tu ne le rachètes pas non plus. Un père, lui, peut reprendre un cadeau fait à son enfant."]),
tb(3, "Entre les enfants", C6 % 99, [
 cit(0, "وَيُكْرَهُ أَنْ يَهَبَ لِبَعْضِ وَلَدِهِ مَالَهُ كُلَّهُ", "wa youkrahou an yahaba li-ba‘di waladihi mâlahou koullah", "« Il est blâmable qu'un père fasse donation de tous ses biens à certains de ses enfants »")], [
 "Un père ne donne pas tous ses biens à un seul de ses enfants.",
 "Les autres seraient tristes, et la famille serait divisée.",
 "Un petit cadeau à l'un d'eux, cela ne pose pas de problème."]),
tb(3, "Un don qui dure", C6 % 100, [
 mot(1, "الحُبُس", "al-houbous", "le bien que l'on bloque pour une bonne cause"),
 cit(2, "وَلَا يُبَاعُ الحُبُسُ وَإِنْ خَرِبَ", "wa lâ youbâ‘ou l-houbousou wa in kharib", "« inaliénable par vente, même s'il tombe en ruines »")], [
 "Il existe un don très spécial. Une personne possède une maison, et elle la bloque, pour toujours, pour une bonne cause.",
 ("C'est الحُبُس.", .7),
 "On ne peut plus la vendre. Elle peut servir aux pauvres, à une école, ou à une mosquée.",
 "Beaucoup de mosquées anciennes vivent grâce à ces dons."]),
tb(4, 'Laisser un objet en garantie', "رِسَالَة, chapitre 36, p. 100. " + B, [
 pt(0, '« Le nantissement est licite. Il ne devient parfait que par la prise de possession. »')], [
 "Quatrième partie. Tu empruntes de l'argent ? Tu peux laisser un objet en garantie, jusqu'à ce que tu rembourses.",
 "Celui qui le garde en est responsable, si c'est un petit objet qui peut se perdre."]),
tb(4, "Un objet prêté ou confié", C6 % 100, [
 cit(0, "وَالعَارِيَةُ مُؤَدَّاةٌ", "wa l-‘âriyatou mou’addât", "On rend « l'objet lui-même »"),
 cit(2, "وَمَنِ اتَّجَرَ بِوَدِيعَةٍ فَذَلِكَ مَكْرُوهٌ", "wa mani ttajara bi-wadî‘atin fa-dhâlika makroûh", "Faire du commerce avec l'objet confié : « un acte blâmable »")], [
 "On t'a prêté un livre ? Tu le rends. Si tu l'as abîmé ou perdu, tu le remplaces.",
 "On te confie une chose à garder ? Tu la gardes, c'est tout.",
 "Tu ne t'en sers pas, et tu ne fais pas de commerce avec."]),
tb(5, "Un objet trouvé", C6 % "100-101", [
 cit(1, "وَمَنْ وَجَدَ لُقَطَةً فَلْيُعَرِّفْهَا سَنَةً<br>بِمَوْضِعٍ يَرْجُو التَّعْرِيفَ بِهَا", "wa man wajada louqatatan fa-l-you‘arrifhâ sanatan bi-mawdi‘in yarjou t-ta‘rîfa bihâ", "« doit en faire la publication, pendant un an »")], [
 "Cinquième partie. Tu trouves un portefeuille par terre. Que fais-tu ?",
 "Tu cherches à qui il est, pendant un an, là où on a le plus de chances de retrouver cette personne.",
 "Aujourd'hui, tu peux l'apporter aux objets trouvés, ou à la police.",
 "Quand quelqu'un vient le chercher, tu lui demandes de le décrire. S'il le décrit bien, tu le lui rends. Et si personne ne vient, après un an, tu peux le donner aux pauvres."]),
tb(5, "Ce qui a été volé", C6 % 101, [
 cit(0, "وَالغَاصِبُ ضَامِنٌ لِمَا غَصَبَ", "wa l-ghâsibou dâminoun limâ ghasab", "Celui qui prend par la force « est garant de ce qu'il a usurpé »")], [
 "Et si quelqu'un a pris une chose par la force ?",
 "Il doit la rendre. Si elle est abîmée ou perdue, il paie.",
 "Demander pardon à Dieu ne suffit pas. Il faut aussi rendre ce que l'on a pris."]),
*fin(37, 5, "رِسَالَة, chapitres 35 et 36, p. 94-101", [
 ("Testament : quelle part au maximum ?", "Un tiers", "Par testament, quelle part de ses biens peut-on donner, au maximum ?", "Un tiers."),
 ("Un objet trouvé : combien de temps chercher ?", "Un an", "Tu trouves un objet. Combien de temps cherches-tu à qui il est ?", "Un an."),
 ("Un don est complet quand…", "… l'autre l'a reçu", "Quand est-ce qu'un don est vraiment complet ?", "Quand l'autre l'a reçu.")],
 [("Écrire la liste de ses dettes", "Prends une feuille, et écris la liste de tes dettes."),
  ("Rendre un objet prêté", "Regarde chez toi. Un objet n'est pas à toi ? Rends-le.")],
 ("Chapitre 38 : être juste avec les autres", "Dans la leçon trente-huit, nous parlerons de la justice, et de la vie avec les voisins."), "رِسَالَة, chapitres 35 à 38, p. 94-115")]
SOURCES = sources("chapitres 35 et 36", ["وَيَحِقُّ عَلَى مَنْ لَهُ مَا يُوصِي فِيهِ أَنْ يُعِدَّ وَصِيَّتَهُ", "وَلِلرَّجُلِ الرُّجُوعُ عَنْ وَصِيَّتِهِ"])
RELECTEUR = '''- **À vérifier en priorité** : au bout d'un an, le livre permet de garder l'objet trouvé ou de le donner aux pauvres, à condition de le rembourser si le propriétaire revient. La leçon ne le dit pas. Faut-il l'ajouter ?
- Le testament : les dettes, les objets confiés et l'enterrement sont des conseils de nous. La loi du pays fixe aussi des règles.
- L'objet prêté : le livre dit que l'on remplace ce qui peut se cacher (un livre, un bijou), pas un animal mort sans faute. La leçon simplifie.
- « Aux objets trouvés ou à la police », et « beaucoup de mosquées anciennes » sont de nous.
- Non repris : tout ce qui concerne la libération des esclaves (presque tout le chapitre 35), le rachat d'une part (chouf‘a), et le gage (rahn).
- Un père peut reprendre un cadeau fait à son enfant, dans certains cas : la leçon n'en parle pas.''' + REGLES
