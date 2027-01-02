# Leçon 33. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 33, "Tenir sa parole : les serments et les vœux"
PLAN = ['Rappel', 'Jurer', 'Quatre serments', 'Réparer', 'Les vœux']
C = "رِسَالَة, chapitre 31, p. %s. " + B
T = [
*debut(33, "trente-troisième", "Tenir sa parole :<br>les serments et les vœux", "chapitre 31", [
 f"Je te le jure ! On le dit vite, parfois pour rien. Mais quand on jure par le nom de {DIEU}, on donne sa parole devant Lui.",
 "Que faire si l'on n'a pas tenu cette parole ? Tout se répare. Voyons comment."]),
rappel(33, "رِسَالَة, chapitre 29, p. 69-71", [
 ("Peut-on vendre la peau de la bête offerte ?", "Non", "Peut-on vendre la peau de la bête que l'on a offerte ?", "Non, on ne vend rien."),
 ("Peut-on chasser juste pour s'amuser ?", "C'est déconseillé", "Est-ce bien de chasser juste pour s'amuser ?", "Non, c'est déconseillé.")]),
tb(2, "Jurer par Dieu, ou se taire", C % 74, [
 cit(1, "وَمَنْ كَانَ حَالِفًا فَلْيَحْلِفْ بِاللَّهِ أَوْ لِيَصْمُتْ", "wa man kâna hâlifan fa-l-yahlif bi-Llâhi aw li-yasmout", "« Qui jure, doit le faire par Dieu, ou se taire »")], [
 "Deuxième partie. La règle est courte.",
 "Si tu dois jurer, tu jures par Dieu. Sinon, tu te tais.",
 "On ne jure donc pas sur la tête de sa mère, ni sur la vie de ses enfants.",
 "Et on ne menace jamais de divorcer pour donner du poids à sa parole."]),
tb(2, "La phrase qui protège", C % 74, [
 cit(1, "إِنْ شَاءَ اللَّهُ", "in châ’a Llâh", "« S'il plaît à Dieu »"),
 pt(3, "Dite « à la fin de son serment et avant de se taire »")], [
 "Il y a une petite phrase très utile.",
 ("إِنْ شَاءَ اللَّهُ.", 1.0),
 "Si Dieu le veut.",
 "Si tu l'ajoutes tout de suite après ton serment, en le pensant vraiment, tu n'auras rien à réparer.",
 "Mais si tu t'arrêtes, et que tu la dis plus tard, elle ne compte plus."]),
tb(3, "Quatre sortes de serments", C % 74, [
 cit(0, "وَالأَيْمَانُ بِاللَّهِ أَرْبَعَةٌ<br>فَيَمِينَانِ تُكَفَّرَانِ", "wa l-aymânou bi-Llâhi arba‘atoun fa-yamînâni toukaffarân", "« Les serments faits par Dieu sont de quatre sortes »"),
 pt(1, "1. Je ne ferai pas"), pt(2, "2. Je ferai"), pt(3, "3. Je me suis trompé, sans mentir"), pt(4, "4. J'ai menti exprès")], [
 "Troisième partie. Il existe quatre serments.",
 "Le premier : je jure que je ne ferai pas telle chose. Et je la fais. Il faut réparer.",
 "Le deuxième : je jure que je ferai telle chose. Et je ne la fais pas. Il faut réparer aussi.",
 "Le troisième : tu jures que ton ami est chez lui. Tu en es sûr, mais tu te trompes. Ce n'est pas une faute.",
 "Le quatrième : tu jures, et tu sais que c'est faux. C'est le plus grave."]),
tb(3, "Le faux serment", C % 74, [
 cit(2, "وَلْيَتُبْ مِنْ ذَلِكَ<br>إِلَى اللَّهِ سُبْحَانَهُ وَتَعَالَى", "wa l-yatoub min dhâlika ila Llâhi soubhânahou wa ta‘âlâ", "Il « devra s'en repentir auprès de Dieu Très Haut »")], [
 "Pour un mensonge volontaire, donner à manger aux pauvres ne suffit pas.",
 "C'est trop grave pour se réparer avec de la nourriture ou de l'argent.",
 "Il faut regretter, demander pardon à Dieu, et ne plus recommencer.",
 "Et si tu as fait du tort à une personne, répare ce tort."]),
tb(4, "Comment réparer ?", C % 74, [
 cit(1, "إِطْعَامُ عَشَرَةِ مَسَاكِينَ", "it‘âmou ‘acharati masâkîn", "« nourrir dix pauvres »"),
 pt(3, "Ou « vêtir le même nombre de pauvres »"), pt(4, "Sinon, « trois jours » de jeûne")], [
 "Quatrième partie. Tu n'as pas tenu ta parole. Que fais-tu ?",
 "Tu donnes à manger à dix pauvres.",
 "Pour chacun, au moins ce que contiennent deux mains réunies, avec la nourriture du pays.",
 "Ou bien, tu donnes un vêtement à chacun des dix.",
 "Tu n'as pas les moyens ? Alors, et seulement alors, tu jeûnes trois jours. Le mieux, c'est trois jours de suite."]),
tb(5, "Faire un vœu", C % 74, [
 cit(2, "وَمَنْ نَذَرَ أَنْ يُطِيعَ اللَّهَ فَلْيُطِعْهُ<br>وَمَنْ نَذَرَ أَنْ يَعْصِيَ اللَّهَ فَلَا يَعْصِهِ", "wa man nadhara an youtî‘a Llâha fa-l-youti‘hou wa man nadhara an ya‘siya Llâha fa-lâ ya‘sih", "« Quand on a fait vœu d'accomplir un acte conforme aux commandements de Dieu, on est tenu d'exécuter ce vœu »")], [
 "Cinquième partie. Un vœu, c'est une promesse que l'on fait à Dieu.",
 "Par exemple : je promets de jeûner lundi. C'est une bonne action, alors tu dois le faire.",
 "Mais si l'on promet une chose interdite, on ne la fait pas, et on ne doit rien.",
 "Alors, réfléchis bien avant de promettre."]),
tb(5, 'Un vœu sans détail', "رِسَالَة, chapitre 31, p. 75. " + B, [
 pt(0, "« on est tenu de l'expiation dite du serment »"),
 pt(1, "« n'est pas tenu par cet engagement »")], [
 'Tu dis seulement : je fais un vœu, sans dire lequel ? Tu répares comme pour un serment : dix pauvres.',
 "Et l'on ne promet pas de donner ce qui est à quelqu'un d'autre. Ce vœu ne compte pas."]),
tb(5, "Un serment pour faire du mal", C % 75, [
 cit(1, "وَإِنْ حَلَفَ بِاللَّهِ لَيَفْعَلَنَّ مَعْصِيَةً<br>فَلْيُكَفِّرْ عَنْ يَمِينِهِ وَلَا يَفْعَلْ ذَلِكَ", "wa in halafa bi-Llâhi la-yaf‘alanna ma‘siyatan fa-l-youkaffir ‘an yamînihi wa lâ yaf‘al dhâlik", "On répare son serment, « mais on s'abstiendra de commettre l'acte impie »")], [
 "Imagine : en colère, quelqu'un jure de faire une chose interdite.",
 "Doit-il la faire, pour tenir parole ? Non. Il ne la fait pas, et il répare son serment.",
 "La colère passe, et on a évité le mal."]),
tb(5, "D'autres paroles", "رِسَالَة, chapitre 31, p. 75. " + B, [
 pt(0, '« devra seulement demander le pardon de Dieu »'),
 pt(1, '« ne sera point tenu par ce serment »'),
 pt(2, '« le tiers seulement de ses biens »')], [
 'Certains disent : si je fais cela, je ne suis plus musulman. On ne parle pas ainsi, et on demande pardon à Dieu.',
 "Un autre jure de ne plus jamais manger de pain. Cela ne l'oblige à rien : le pain reste permis.",
 "Un autre promet de donner tout ce qu'il possède. Il donne le tiers, et c'est suffisant."]),
tb(5, "Promettre d'aller à La Mecque", "رِسَالَة, chapitre 31, p. 75-76. " + B, [
 pt(0, '« est tenu de se rendre à pied à La Mecque »')], [
 "Celui qui a promis d'aller à La Mecque à pied doit le faire, pour le grand ou le petit pèlerinage. S'il n'a plus la force de marcher, il monte, et il offre une bête."]),
tb(5, "Trois mosquées seulement", C % 76, [
 pt(1, "La Mecque, Médine et Jérusalem"),
 cit(2, "وَلْيُصَلِّ بِمَوْضِعِهِ", "wa l-yousalli bi-mawdi‘ih", "Sinon, il « se bornera à prier là où il est »")], [
 "Et si quelqu'un promet d'aller prier dans une mosquée, loin de chez lui ?",
 "On ne doit faire le voyage que pour trois mosquées : celle de La Mecque, celle de Médine, et celle de Jérusalem.",
 "Pour toutes les autres, on prie là où l'on est. Dieu entend partout."]),
*fin(33, 5, "رِسَالَة, chapitre 31, p. 74-76", [
 ("Par qui jure-t-on ?", "Par Dieu, ou on se tait", "Quand on doit jurer, par qui jure-t-on ?", "Par Dieu. Ou bien on se tait."),
 ("Serment non tenu : combien de pauvres ?", "Dix", "Pour réparer un serment, à combien de pauvres donne-t-on à manger ?", "À dix pauvres."),
 ("Un vœu interdit : faut-il le tenir ?", "Non", "On a promis une chose interdite. Faut-il la faire ?", "Non, jamais.")],
 [("Passer la semaine sans jurer", "Cette semaine, essaie de ne pas jurer du tout."),
  ("Dire « إِنْ شَاءَ اللَّهُ » pour un projet", "Et quand tu parles d'un projet, ajoute : إِنْ شَاءَ اللَّهُ.")],
 ("Chapitre 32 : le mariage", "Dans la leçon trente-quatre, nous parlerons du mariage."), "رِسَالَة, chapitres 31 et 32, p. 74-84")]
SOURCES = sources("chapitre 31", ["وَمَنِ اسْتَثْنَى فَلَا كَفَّارَةَ عَلَيْهِ إِذَا قَصَدَ الِاسْتِثْنَاءَ", "فَإِنْ لَمْ يَجِدْ ذَلِكَ وَلَا إِطْعَامًا فَلْيَصُمْ ثَلَاثَةَ أَيَّامٍ"])
RELECTEUR = '''- **À vérifier en priorité** : le chapitre 30 (la guerre) n'a pas de leçon. Ces règles concernent un État et son armée, pas une personne. Une vidéo courte serait mal comprise.
- Jurer par le divorce : le livre dit que ce serment engage vraiment. La leçon dit seulement de ne jamais le faire. Faut-il le dire ?
- La réparation : le livre cite aussi la libération d'un esclave. La leçon n'en parle pas.
- « Répare ce tort », « sur la tête de sa mère », « réfléchis bien avant de promettre » et « Dieu entend partout » sont de nous.
- Non repris : le vœu d'aller à pied à La Mecque, de donner tous ses biens, de sacrifier son fils, et le serment « que je devienne juif ou chrétien ».
- « إن شاء الله » est dit par Muhammad Jumah (OpenDua).''' + REGLES
