# Leçon 26. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 26, "Ramadan : qui ne jeûne pas, et comment rattraper"
PLAN = ['Rappel', 'Ceux qui peuvent manger', 'Rattraper, et les jours interdits', 'Respecter son jeûne', 'Les nuits du Ramadan']
C = "رِسَالَة, chapitre 23, p. %s. " + B
T = [
*debut(26, "vingt-sixième", "Ne pas jeûner,<br>et rattraper", "chapitre 23", [
 f"Tout le monde ne peut pas jeûner. Des règles simples existent pour ces personnes, par la bonté de {DIEU}.",
 "Qui a le droit de manger pendant le Ramadan ? Et que faire ensuite ? Voyons cela."]),
rappel(26, "رِسَالَة, chapitre 23, p. 55", [
 ("Chaque jour, quand commence le jeûne ?", "À l'aube", "Chaque jour, à quel moment commence le jeûne ?", "À l'aube."),
 ("Le soir : attendre, ou manger tout de suite ?", "Tout de suite", "Le soir, quand le soleil est couché, faut-il attendre, ou manger tout de suite ?", "On mange tout de suite.")]),
tb(2, "La femme", C % "55-56", [
 cit(1, "وَإِذَا خَافَتِ الحَامِلُ عَلَى مَا فِي بَطْنِهَا أَفْطَرَتْ", "wa idhâ khâfati l-hâmilou ‘alâ mâ fî batnihâ aftarat", "« Si la femme enceinte a des craintes pour [la vie de] l'enfant »… « elle rompra le jeûne »"),
 pt(2, "Celle qui allaite, « si elle craint pour la santé » de l'enfant")], [
 "Deuxième partie. Qui peut ne pas jeûner ? Une femme qui a ses règles ne jeûne pas. Elle refera ces jours plus tard.",
 "Une femme enceinte, si elle a peur pour son bébé, ne jeûne pas.",
 "Une femme qui allaite non plus, si elle a peur pour son enfant, et que personne ne peut la remplacer. Elle donne alors aussi à manger à un pauvre."]),
tb(2, "La personne très âgée", C % 56, [
 cit(1, "وَيُسْتَحَبُّ لِلشَّيْخِ الكَبِيرِ إِذَا أَفْطَرَ أَنْ يُطْعِمَ", "wa youstahabbou li-ch-chaykhi l-kabîri idhâ aftara an yout‘im", "« Il est recommandé au vieillard très avancé en âge, quand il rompt son jeûne, de fournir ladite nourriture »"),
 pt(1, "« un mudd » de céréales « pour chaque jour »")], [
 "Une personne très âgée, qui n'a plus la force de jeûner, mange.",
 "Il lui est recommandé de nourrir un pauvre pour chaque jour. La mesure du livre s'appelle le moudd : c'est à peu près ce que contiennent deux mains réunies."]),
tb(3, "Rattraper un jour", "Mot tiré du livre, رِسَالَة, chapitre 23, p. 55-56", [
 mot(1, "القَضَاء", "al-qadâ’", "rattraper"), pt(2, "1 jour manqué : 1 jour refait"), rep(4)], [
 "Troisième partie. Comment rattraper ?",
 ("Refaire un jour manqué, en arabe, c'est القَضَاء.", .7),
 "Un jour manqué, un jour refait, après le Ramadan.",
 "Fais-le avant le Ramadan suivant. Si tu as trop attendu, par négligence, tu refais ces jours, et tu nourris aussi un pauvre pour chacun.",
 ("Répète : القَضَاء.", 3.0)]),
tb(3, 'Les enfants', "رِسَالَة, chapitre 23, p. 56. " + B, [
 pt(0, '« Les impubères ne sont pas tenus du jeûne »'),
 pt(1, "« C'est la puberté qui entraîne pour eux l'obligation d'accomplir les actes religieux corporels. »")], [
 'Les enfants, eux, ne sont pas obligés de jeûner.',
 "L'obligation commence à la puberté, comme pour la prière."]),
tb(3, "Se laver après l'aube", "رِسَالَة, chapitre 23, p. 56. " + B, [
 pt(1, "« l'un et l'autre jeûneront valablement ce jour-là »")], [
 "Tu devais faire le grand lavage, et l'aube est arrivée avant ?",
 'Ton jeûne est bon. Tu te laves, et tu continues ta journée.']),
tb(3, "Les jours où l'on ne jeûne pas", C % 56, [
 cit(1, "وَلَا يَجُوزُ صِيَامُ يَوْمِ الفِطْرِ وَلَا يَوْمِ النَّحْرِ", "wa lâ yajoûzou siyâmou yawmi l-fitri wa lâ yawmi n-nahr", "« Il n'est pas permis de jeûner le jour de la fête de la rupture du jeûne, ni le jour des Sacrifices »")], [
 "Il y a des jours où il est interdit de jeûner.",
 "Ce sont les deux fêtes. Le jour de la fête, on mange, et on se réjouit.",
 "Après la fête du sacrifice, on ne jeûne pas non plus les deux jours suivants. Et le troisième, on ne choisit pas de le jeûner."]),
tb(4, "Le malade et le voyageur", C % 56, [
 cit(2, "وَمَنْ سَافَرَ سَفَرًا تُقْصَرُ فِيهِ الصَّلَاةُ<br>فَلَهُ أَنْ يُفْطِرَ", "wa man sâfara safaran touqsarou fîhi s-salâtou fa-lahou an youftir", "« Celui qui fait un voyage dans les conditions où les prières peuvent être abrégées, peut rompre le jeûne »"),
 pt(3, "« nous préférons qu'il jeûne »")], [
 "Quatrième partie. Revenons à ceux qui peuvent manger.",
 "D'abord, le malade. Il se soigne, et il refera ses jours quand il ira mieux.",
 "Ensuite, le voyageur, quand le voyage est assez long pour raccourcir la prière.",
 "S'il a la force de jeûner, c'est mieux. Sinon, il mange, et il refera ses jours."]),
tb(4, "Manger exprès, sans raison", C % 57, [
 cit(1, "إِطْعَامُ سِتِّينَ مِسْكِينًا<br>لِكُلِّ مِسْكِينٍ مُدٌّ", "it‘âmou sittîna miskînan li-koulli miskînin moudd", "« nourrir soixante pauvres, à raison d'un mudd [de céréales] »"),
 pt(3, "ou « en jeûnant deux mois de suite »")], [
 "Celui qui s'est trompé, parce qu'il avait mal compris la règle, refait seulement son jour. Et celui qui casse son jeûne exprès, sans aucune raison ? C'est une faute grave.",
 "Il refait ce jour, et il doit aussi réparer : nourrir soixante pauvres.",
 "C'est la réparation préférée dans l'école malikite. Celui qui le veut peut jeûner deux mois de suite à la place.",
 "Et il demande pardon à Dieu."]),
tb(4, "S'évanouir la nuit", "رِسَالَة, chapitre 23, p. 57. " + B, [
 pt(0, '« Celui qui a un évanouissement pendant la nuit et qui reprend ses sens après le lever du jour, doit compenser le jeûne »')], [
 "Quelqu'un s'évanouit la nuit, et se réveille après l'aube ? Il refait ce jour."]),
tb(4, "Jeûner avec tout son corps", C % 57, [
 cit(1, "وَيَنْبَغِي لِلصَّائِمِ أَنْ يَحْفَظَ لِسَانَهُ وَجَوَارِحَهُ", "wa yanbaghî li-s-sâ’imi an yahfadha lisânahou wa jawârihah", "« Il convient que le jeûneur tienne sa langue et surveille ses gestes »")], [
 "Le jeûne, ce n'est pas seulement le ventre.",
 "Celui qui jeûne fait attention à sa langue : pas de mensonge, pas d'insulte, pas de moquerie.",
 "Il fait aussi attention à ses gestes, et il respecte ce mois."]),
tb(4, "Les époux", C % 57, [
 pt(0, "Le jour : ni rapports, ni caresses, ni baisers de désir"),
 pt(1, "« rien de cela ne lui est interdit pendant les nuits du Ramadan »")], [
 "Pendant la journée, les époux s'abstiennent aussi des rapports, et de ce qui y mène.",
 "La nuit, tout cela est permis."]),
tb(5, "Prier la nuit", C % 57, [
 cit(0, "وَمَنْ قَامَ رَمَضَانَ إِيمَانًا وَاحْتِسَابًا<br>غُفِرَ لَهُ مَا تَقَدَّمَ مِنْ ذَنْبِهِ", "wa man qâma ramadâna îmânan wa htisâban ghoufira lahou mâ taqaddama min dhanbih", "Celui qui le fait « avec foi et en comptant sur la récompense divine, ses péchés [véniels] antérieurs lui seront remis »")], [
 "Cinquième partie. Le Ramadan, c'est aussi la nuit.",
 "Après la prière de la nuit, on fait des prières en plus. Aujourd'hui, on les appelle souvent les tarawih.",
 "Celui qui prie ces nuits avec foi, en espérant la récompense de Dieu, ses fautes passées lui sont pardonnées."], [["etoiles", 0]]),
tb(5, "À la mosquée, ou chez soi", C % "57-58", [
 cit(0, "وَمَنْ شَاءَ قَامَ فِي بَيْتِهِ<br>وَهُوَ أَحْسَنُ لِمَنْ قَوِيَتْ نِيَّتُهُ وَحْدَهُ", "wa man châ’a qâma fî baytihi wa houwa ahsanou li-man qawiyat niyyatouhou wahdah", "« si l'on veut, on peut s'y livrer chez soi et cela est mieux pour celui dont le ferme propos se fortifie dans la solitude »"),
 pt(2, "« Après chaque groupe de deux rak'a-s, on doit prononcer le salut »")], [
 "On prie à la mosquée, avec un imam. On peut aussi prier chez soi, et c'est mieux pour celui qui a la volonté de le faire seul.",
 "Combien de tours ? Certains en font douze, d'autres vingt, d'autres trente-six. Tout cela est permis.",
 "On les fait deux par deux, avec le salut. Et on finit par la paire et l'impair, comme dans la leçon seize."]),
tb(5, "Bravo, tu as fait du chemin", "رِسَالَة, chapitres 1 à 23. " + B, [
 pt(0, "La foi"), pt(1, "Les ablutions et la prière"), pt(2, "Le jeûne")], [
 "Avec cette leçon, tu arrives à la moitié du livre.",
 "Tu as appris ce que croit un musulman. Tu sais te laver, prier, et jeûner.",
 "Sois fier de ce chemin, et remercie Dieu. La suite t'attend."]),
*fin(26, 5, "رِسَالَة, chapitre 23, p. 55-57", [
 ("Le voyageur est-il obligé de jeûner ?", "Non, il peut rattraper", "Le voyageur est-il obligé de jeûner ?", "Non. Il peut manger, et refaire ses jours."),
 ("Un jour manqué : combien de jours à refaire ?", "Un", "Pour un jour manqué, combien de jours faut-il refaire ?", "Un seul."),
 ("Jeûne-t-on le jour de la fête ?", "Non", "Peut-on jeûner le jour de la fête ?", "Non, c'est interdit.")],
 [("Compter les jours à rattraper", "Si tu as des jours à rattraper, compte-les, et écris-les."),
  ("En choisir un, et commencer", "Puis choisis un premier jour, et commence.")],
 ("Chapitre 24 : la retraite à la mosquée", "Dans la leçon vingt-sept, nous parlerons de ceux qui restent plusieurs jours à la mosquée, pour prier."), "رِسَالَة, chapitres 23 et 24, p. 55-59")]
SOURCES = sources("chapitre 23", ["وَكَذَلِكَ يُطْعِمُ مَنْ فَرَّطَ فِي قَضَاءِ رَمَضَانَ حَتَّى دَخَلَ عَلَيْهِ رَمَضَانُ آخَرُ", "وَإِنَّمَا الكَفَّارَةُ عَلَى مَنْ أَفْطَرَ مُتَعَمِّدًا", "وَكُلُّ ذَلِكَ وَاسِعٌ وَيُسَلِّمُ مِنْ كُلِّ رَكْعَتَيْنِ"])
RELECTEUR = '''- **À vérifier en priorité** : la femme enceinte et celle qui allaite. Le livre : la première ne nourrit pas de pauvre (un autre avis dit que si), la seconde si. La leçon dit la règle du livre. Doivent-elles aussi refaire les jours ? La leçon ne le dit pas clairement pour elles.
- Le malade : le livre en parle en une phrase (celui qui casse le jeûne par nécessité refait seulement le jour). La maladie qui ne guérit pas n'est pas dans le chapitre.
- « À peu près ce que contiennent deux mains réunies » (le moudd) est ajouté par nous. Est-ce juste ?
- La réparation : le livre cite aussi la libération d'un esclave. La leçon ne le dit pas.
- Le quatrième jour de la fête du sacrifice : la leçon dit « on ne choisit pas de le jeûner ». Est-ce clair ?
- Les nombres de tours la nuit (douze, vingt, trente-six) viennent du livre. Le mot « tarawih » vient de la note du traducteur.
- « Sois fier de ce chemin, et remercie Dieu » est de nous.''' + REGLES
