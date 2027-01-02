# Leçon 38. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 38, "Être juste avec les autres"
PLAN = ['Rappel', 'Accuser quelqu\'un', 'Témoigner', 'Les voisins', 'Les dettes']
C = "رِسَالَة, chapitre 38, p. %s. " + B
T = [
*debut(38, "trente-huitième", "Être juste<br>avec les autres", "chapitre 38", [
 f"{DIEU}, aime la justice. Mais être juste, c'est difficile, surtout quand on est en colère.",
 "Aujourd'hui, nous allons voir comment on règle un désaccord, et comment on vit avec ses voisins."]),
rappel(38, "رِسَالَة, chapitres 35 et 36, p. 94-100", [
 ("Testament : quelle part au maximum ?", "Un tiers", "Par testament, quelle part de ses biens peut-on donner, au maximum ?", "Un tiers."),
 ("Un objet trouvé : combien de temps chercher ?", "Un an", "Tu trouves un objet. Combien de temps cherches-tu à qui il est ?", "Un an.")]),
tb(2, "Et les punitions ?", "Le chapitre 37 (p. 101-110) : les crimes et les peines", [
 pt(0, "Un tribunal, un juge, des preuves"), pt(2, "Jamais une personne seule")], [
 "Deuxième partie. Il existe, dans le droit musulman, des règles sur les crimes et les peines. Elles concernent un État et ses juges.",
 "Elles demandent des preuves très difficiles à réunir.",
 "Aucune personne n'a le droit de punir elle-même. Ni toi, ni moi, ni un groupe.",
 "Si tu vois un crime, tu appelles la police. Voilà pourquoi nous n'étudions pas ces règles ici."]),
tb(2, "Prouver ce que l'on dit", C % 110, [
 cit(1, "وَالبَيِّنَةُ عَلَى المُدَّعِي وَاليَمِينُ عَلَى مَنْ أَنْكَرَ", "wa l-bayyinatou ‘ala l-moudda‘î wa l-yamînou ‘alâ man ankar", "« Le demandeur est tenu de fournir la preuve »… « le serment incombe à celui qui nie »")], [
 "Dans la vie de tous les jours, maintenant. Quelqu'un dit : tu m'as volé cent euros ! Qui doit prouver ?",
 "C'est celui qui accuse. Il doit apporter une preuve.",
 "S'il n'en a pas, celui qui est accusé jure que c'est faux.",
 "Retiens cette règle : on n'accuse personne sans preuve."]),
tb(3, "Être témoin", C % 111, [
 pt(0, "On n'accepte pas le témoin qui a l'habitude de mentir"),
 pt(2, "Ni celui qui y gagne quelque chose")], [
 "Troisième partie. Un témoin raconte ce qu'il a vu, et rien d'autre.",
 "Une personne qui a l'habitude de mentir, on ne la croit plus.",
 "Et on n'écoute pas celui qui gagne quelque chose avec son témoignage.",
 "Même pour son propre père, ou pour son fils : le juge n'accepte pas leur témoignage l'un pour l'autre."]),
tb(3, "Faire la paix", C % 111, [
 cit(1, "وَالصُّلْحُ جَائِزٌ إِلَّا مَا جَرَّ إِلَى حَرَامٍ", "wa s-soulhou jâ’izoun illâ mâ jarra ilâ harâm", "S'arranger est permis, sauf si cela mène à une chose interdite")], [
 "Le mieux, souvent, c'est de ne pas aller jusqu'au juge.",
 "Chacun accepte de perdre un peu, et l'on fait la paix.",
 "C'est permis, tant que l'accord ne contient rien d'interdit."]),
tb(4, 'Une maison, deux étages', "رِسَالَة, chapitre 38, p. 113. " + B, [
 pt(0, '« la mise en état du rez-de-chaussée est à la charge du propriétaire de celui-ci »')], [
 "Quatrième partie. Deux personnes habitent la même maison, l'une en bas, l'autre en haut. Celle du bas doit garder ses murs solides, car ils portent l'étage."]),
tb(4, "Ne fais de mal à personne", C % 112, [
 cit(1, "وَلَا ضَرَرَ وَلَا ضِرَارَ", "wa lâ darara wa lâ dirâr", "« On ne doit causer ni tort, ni préjudice »"), rep(3)], [
 "Voici une phrase courte, et très importante.",
 ("لَا ضَرَرَ وَلَا ضِرَارَ.", 1.0),
 "On ne fait pas de mal, et on ne répond pas au mal par le mal.",
 ("Répète : لَا ضَرَرَ وَلَا ضِرَارَ.", 4.0)]),
tb(4, "Chez les voisins", C % 112, [
 cit(1, "فَلَا يَفْعَلُ مَا يُضِرُّ بِجَارِهِ", "fa-lâ yaf‘alou mâ youdirrou bi-jârih", "« un voisin ne devra pas faire des aménagements susceptibles de nuire à son voisin »")], [
 "Commence par tes voisins.",
 "On n'ouvre pas une fenêtre qui donne directement chez eux.",
 "On ne creuse pas un trou qui abîme leur maison, même sur son propre terrain.",
 "Et aujourd'hui ? On ne met pas la musique trop fort, et on ne bloque pas leur porte avec sa voiture."]),
tb(4, "Aider son voisin", C % 112, [
 cit(0, "وَيَنْبَغِي أَنْ لَا يَمْنَعَ الرَّجُلُ جَارَهُ<br>أَنْ يَغْرِزَ خَشَبَهُ فِي جِدَارِهِ", "wa yanbaghî an lâ yamna‘a r-rajoulou jârahou an yaghriza khachabahou fî jidârih", "« Un voisin fera bien de ne pas empêcher son voisin de ficher des poutres »")], [
 "Ton voisin a besoin d'appuyer une poutre sur ton mur ? Laisse-le faire, si cela ne casse rien.",
 "S'il a un puits qui s'écroule, et que ses plantes vont mourir, tu lui donnes l'eau que tu as en trop.",
 "Un bon voisin, c'est un trésor."]),
tb(4, 'Si tes bêtes font des dégâts', "رِسَالَة, chapitre 38, p. 113. " + B, [
 pt(0, '« Les dégâts causés de nuit par les animaux … engagent la responsabilité des propriétaires »')], [
 "Tes moutons ont mangé le champ du voisin, pendant la nuit ? Tu paies. En plein jour, c'est à lui de surveiller son champ."]),
tb(5, "Celui qui ne peut pas payer", C % "113-114", [
 cit(1, "وَلَا حَبْسَ عَلَى مُعْدِمٍ", "wa lâ habsa ‘alâ mou‘dim", "Pas de prison pour celui qui n'a rien"),
 cit(3, "وَالضَّامِنُ غَارِمٌ", "wa d-dâminou ghârim", "Celui qui se porte garant paie")], [
 "Cinquième partie. Une personne doit de l'argent, et elle n'a vraiment rien.",
 "On ne la met pas en prison. On lui laisse du temps.",
 "Et toi, si tu dis : je me porte garant pour lui ? Alors, tu t'engages.",
 "S'il ne peut pas payer, c'est toi qui paies. Réfléchis avant de signer."]),
tb(5, 'Partager ce qui est à plusieurs', "رِسَالَة, chapitre 38, p. 114. " + B, [
 pt(0, '« Ce qui est partageable sans dommage est partagé »')], [
 "Une maison appartient à plusieurs personnes ? Si l'on peut la partager sans l'abîmer, on la partage.",
 "Sinon, on la vend, et chacun prend sa part d'argent."]),
tb(5, "Après une mort", C % "114-115", [
 cit(1, "وَيُبْدَأُ بِالكَفَنِ ثُمَّ الدَّيْنِ<br>ثُمَّ الوَصِيَّةِ ثُمَّ المِيرَاثِ", "wa youbda’ou bi-l-kafani thoumma d-dayni thoumma l-wasiyyati thoumma l-mîrâth", "« puis les dettes, puis les legs, puis l'héritage »")], [
 "Quand une personne meurt, que deviennent ses biens ? Il y a un ordre.",
 "D'abord, on paie l'enterrement. Ensuite, ses dettes. Puis son testament. Et à la fin, on partage l'héritage.",
 "Les dettes passent donc avant la famille. Une dette, c'est sérieux."]),
*fin(38, 5, "رِسَالَة, chapitre 38, p. 110-115", [
 ("Qui doit prouver ?", "Celui qui accuse", "Quelqu'un accuse une personne. Qui doit apporter la preuve ?", "Celui qui accuse."),
 ("Peut-on punir soi-même ?", "Non, jamais", "Une personne peut-elle punir elle-même un coupable ?", "Non, jamais."),
 ("Après une mort : les dettes ou l'héritage d'abord ?", "Les dettes", "Après une mort, que règle-t-on d'abord : les dettes, ou l'héritage ?", "Les dettes.")],
 [("Rendre un service à un voisin", "Cette semaine, rends un service à un voisin."),
  ("Ne rien répéter sans preuve", "Et ne répète aucune histoire sur quelqu'un, si tu n'as pas de preuve.")],
 ("Chapitre 39 : partager un héritage", "Dans la leçon trente-neuf, nous verrons comment on partage un héritage."), "رِسَالَة, chapitres 38 et 39, p. 110-120")]
SOURCES = sources("chapitre 38", ["وَلَا تَجُوزُ شَهَادَةُ الِابْنِ لِلْأَبَوَيْنِ", "وَاخْتُلِفَ هَلْ عَلَيْهِ فِي ذَلِكَ ثَمَنٌ أَمْ لَا"])
RELECTEUR = '''- **À vérifier en priorité, chapitre laissé de côté** : le chapitre 37 (les crimes et les peines : mise à mort, coups, main coupée, abandon de l'islam, insulte au Prophète). La leçon dit seulement que ces règles concernent un État et ses juges, et qu'une personne seule ne punit jamais. C'est un choix volontaire.
- Le témoignage des femmes : le livre compte deux femmes pour un homme, seulement dans les affaires d'argent. La leçon n'en parle pas.
- « On ne répond pas au mal par le mal » est une explication courante du mot ضِرَار.
- La police, la musique, la voiture, « un bon voisin, c'est un trésor » et « on lui laisse du temps » sont de nous.
- L'eau : le livre parle d'un voisin dont les cultures vont périr. Il signale un désaccord : doit-il payer cette eau ?
- Non repris : le serment dans la mosquée, le mur entre deux maisons, le partage des biens, et les esclaves.''' + REGLES
