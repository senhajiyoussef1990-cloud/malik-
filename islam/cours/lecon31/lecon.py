# Leçon 31. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 31, "Le pèlerinage (2) : jour après jour"
PLAN = ['Rappel', 'Vers Arafat', 'Le jour du sacrifice', 'La visite', 'Ce que le pèlerin évite']
C = "رِسَالَة, chapitre 28, p. %s. " + B
AY = "آيِبُونَ تَائِبُونَ عَابِدُونَ لِرَبِّنَا حَامِدُونَ"
T = [
*debut(31, "trente et unième", "Le pèlerinage (2)<br>Jour après jour", "chapitre 28", [
 f"Le pèlerin a tourné autour de la Ka'ba, et il a marché entre Safa et Marwa. Maintenant viennent les grands jours, pour {DIEU}.",
 "Suivons-le, étape par étape."]),
rappel(31, "رِسَالَة, chapitre 28, p. 64-67", [
 ("Comment s'appelle l'état du pèlerin ?", "الإِحْرَام", "Comment s'appelle l'état du pèlerin ?", "C'est الإِحْرَام."),
 ("Combien de tours autour de la Ka'ba ?", "Sept", "Combien de tours fait-on autour de la Ka'ba ?", "Sept.")]),
tb(2, "Le chemin des jours", "Résumé de la leçon. رِسَالَة, chapitre 28, p. 66", [
 pt(1, "Le 8 du mois : Mina"), pt(2, "Le 9 : Arafat"), pt(3, "La nuit : Mouzdalifa"), pt(4, "Le 10 : retour à Mina")], [
 "Deuxième partie. Voici le grand voyage. Il se fait pendant le mois du pèlerinage.",
 "Le huit du mois, tout le monde part à Mina, et y passe la nuit.",
 "Le neuf, on va à Arafat.",
 "Le soir, on dort à Mouzdalifa.",
 "Et le dix, au matin, on revient à Mina."], [["etapes", 1]]),
tb(2, "Le jour d'Arafat", C % 66, [
 cit(1, "فَيَقِفُ مَعَهُ إِلَى غُرُوبِ الشَّمْسِ", "fa-yaqifou ma‘ahou ilâ ghouroûbi ch-chams", "« il y stationnera avec lui jusqu'au coucher du soleil »")], [
 "Arafat est une grande plaine. C'est le cœur du pèlerinage.",
 "On prie, on demande pardon, et on reste là jusqu'au coucher du soleil.",
 "Puis on part vers Mouzdalifa. Là, on fait les prières du soir, on dort, et on prie l'aube."], [["couchant", 1]]),
tb(3, "Le dixième jour", C % 66, [
 cit(1, "رَمَى جَمْرَةَ العَقَبَةِ بِسَبْعِ حَصَيَاتٍ", "ramâ jamrata l-‘aqabati bi-sab‘i hasayât", "« sept cailloux de la grosseur d'une fève ou d'un noyau de datte »"),
 pt(3, "Puis : le sacrifice, se raser, et sept tours autour de la Ka'ba")], [
 "Troisième partie. Le dixième jour est le jour de la fête, et il est bien rempli.",
 "À Mina, le pèlerin lance sept petits cailloux contre un pilier. À chaque caillou, il dit : اللَّهُ أَكْبَرُ.",
 "Ce sont de tout petits cailloux, pas plus gros qu'un noyau de datte.",
 "Ensuite, il sacrifie sa bête, s'il en a une. Il se rase la tête, et il retourne faire sept tours autour de la Ka'ba."]),
tb(3, "Les jours de Mina", C % 66, [
 pt(0, "« il séjournera à Mina durant trois jours »"), pt(1, "Chaque jour : trois piliers, sept cailloux pour chacun"),
 cit(3, "وَإِنْ شَاءَ تَعَجَّلَ فِي يَوْمَيْنِ", "wa in châ’a ta‘ajjala fî yawmayn", "S'il le veut, il part après deux jours")], [
 "Après cela, il reste trois jours à Mina.",
 "Chaque jour, l'après-midi, il lance sept cailloux contre chacun des trois piliers.",
 "Après le premier, puis après le deuxième, il s'arrête pour faire des invocations. Après le dernier, il s'en va.",
 "Celui qui est pressé peut partir après deux jours."]),
tb(3, "Au revoir, La Mecque", C % 66, [
 cit(0, "فَإِذَا خَرَجَ مِنْ مَكَّةَ طَافَ لِلْوَدَاعِ", "fa-idhâ kharaja min makkata tâfa li-l-wadâ‘", "« Au moment de quitter La Mecque, il fera un circuit d'adieu »")], [
 "Avant de rentrer chez lui, le pèlerin fait sept derniers tours autour de la Ka'ba. C'est un au revoir."]),
tb(4, "La visite, plus courte", C % 66, [
 pt(0, "L'état du pèlerin, les sept tours, Safa et Marwa, puis les cheveux")], [
 "Quatrième partie. Et la visite, العُمْرَة ? Elle est beaucoup plus simple. On se met en état de pèlerin, on fait les sept tours, puis Safa et Marwa.",
 "L'homme se rase la tête, ou se coupe les cheveux. La femme coupe seulement un peu ses cheveux.",
 "Et c'est fini."]),
tb(5, "Ce que le pèlerin évite", C % 67, [
 cit(1, "وَيَجْتَنِبُ فِي حَجِّهِ وَعُمْرَتِهِ<br>النِّسَاءَ وَالطِّيبَ وَمَخِيطَ الثِّيَابِ وَالصَّيْدَ", "wa yajtanibou fî hajjihi wa ‘oumratihi n-nisâ’a wa t-tîba wa makhîta th-thiyâbi wa s-sayd", "« le fidèle s'abstiendra de femmes, de parfums, de vêtements cousus »"),
 pt(3, "« il ne se couvrira pas la tête et il ne la rasera pas »")], [
 "Cinquième partie. Pendant cet état, le pèlerin évite plusieurs choses.",
 "Les rapports entre époux, le parfum, les habits cousus pour l'homme, et la chasse.",
 "Il ne se coupe ni les ongles, ni les cheveux.",
 "L'homme ne se couvre pas la tête. Une ombrelle peut le protéger du soleil."]),
tb(5, "Et pour la femme ?", C % 67, [
 cit(0, "وَإِحْرَامُ المَرْأَةِ فِي وَجْهِهَا وَكَفَّيْهَا", "wa ihrâmou l-mar’ati fî wajhihâ wa kaffayhâ", "« La femme en état de sacralisation peut porter des chaussures et des vêtements ordinaires »")], [
 "La femme garde ses habits normaux et ses chaussures.",
 "Mais elle laisse son visage et ses mains découverts.",
 "Pour le reste, les interdits sont les mêmes que pour l'homme."]),
tb(5, "Si l'on est obligé", C % 67, [
 pt(0, "Se raser pour se soigner est permis"), pt(1, "On compense : « jeûner trois jours » ou « nourrir six pauvres », ou offrir un mouton")], [
 "Et si tu es malade, et que tu dois te raser la tête ? C'est permis.",
 "Tu répares ensuite, au choix : jeûner trois jours, nourrir six pauvres, ou offrir un mouton."]),
tb(5, 'Trois façons de faire', "رِسَالَة, chapitre 28, p. 67-68. " + B, [
 pt(1, '« destiné uniquement au ḥajj » : « plus méritoire, pour nous »'),
 pt(2, 'Les deux dans le même voyage : « doit une victime »'),
 pt(3, 'Sinon : « trois jours durant le pèlerinage » et « sept jours après son retour »')], [
 'Le grand voyage et le petit, peut-on les faire ensemble ?',
 "Dans l'école malikite, le mieux est de faire le grand pèlerinage seul.",
 'Mais on peut aussi faire les deux dans le même voyage. On offre alors une bête.',
 "Celui qui n'a pas de bête jeûne dix jours : trois pendant le pèlerinage, et sept après son retour."]),
tb(5, 'Tuer une bête sauvage', "رِسَالَة, chapitre 28, p. 68. " + B, [
 pt(0, '« Quiconque tue du gibier, en doit réparation »'),
 pt(1, '« Il a le choix entre ce sacrifice et une expiation consistant à nourrir des pauvres »')], [
 'Le pèlerin a chassé quand même ? Il doit réparer, avec une bête semblable.',
 'Ou bien il nourrit des pauvres, ou il jeûne. Mais il peut se défendre contre un animal dangereux, comme un serpent ou un scorpion.']),
tb(5, "La visite, au moins une fois", C % 68, [
 cit(0, "وَالعُمْرَةُ سُنَّةٌ مُؤَكَّدَةٌ مَرَّةً فِي العُمْرِ", "wa l-‘oumratou sounnatoun mou’akkadatoun marratan fi l-‘oumr", "« au moins une fois dans la vie »")], [
 "Et rappelle-toi : la visite, العُمْرَة, est une sunna très recommandée, au moins une fois dans la vie."]),
tb(5, "La phrase du retour", C % 68, [
 cit(1, AY, "âyiboûna, tâ’iboûna, ‘âbidoûna, li-rabbinâ hâmidoûn", "« Nous revenons, nous nous repentons, nous adorons notre Seigneur et Le louons »")], [
 "Sur le chemin du retour, il dit une très belle phrase. Écoute.",
 (AY + ".", 1.2),
 "Nous revenons, nous nous repentons, nous adorons notre Seigneur, et nous Le louons."]),
*fin(31, 5, "رِسَالَة, chapitre 28, p. 65-68", [
 ("Combien de tours autour de la Ka'ba ?", "Sept", "Combien de tours fait-on autour de la Ka'ba ?", "Sept."),
 ("Où est-on le neuvième jour ?", "À Arafat", "Le neuvième jour, où est le pèlerin ?", "À Arafat."),
 ("Entre quelles collines marche-t-on ?", "Safa et Marwa", "Entre quelles collines le pèlerin marche-t-il ?", "Entre Safa et Marwa.")],
 [("Raconter le chemin du pèlerin, dans l'ordre", "Raconte le chemin du pèlerin à une personne de ta famille, dans l'ordre."),
  ("Écrire une prière que l'on aimerait y faire", "Et écris une chose que tu aimerais demander à Dieu, là-bas.")],
 ("Chapitre 29 : le sacrifice, et ce que l'on mange", "Dans la leçon trente-deux, nous parlerons du sacrifice, et de la viande que l'on peut manger."), "رِسَالَة, chapitres 28 et 29, p. 64-72")]
SOURCES = sources("chapitre 28", ["ثُمَّ يَخْرُجُ يَوْمَ التَّرْوِيَةِ إِلَى مِنًى", "وَسُنَّةُ المَرْأَةِ التَّقْصِيرُ", "وَالإِفْرَادُ بِالحَجِّ أَفْضَلُ"])
RELECTEUR = '''- **À vérifier en priorité** : l'ordre des jours. Le 8 à Mina, le 9 à Arafat, la nuit à Mouzdalifa, le 10 à Mina, puis trois jours.
- Les cailloux des jours suivants : l'arabe dit « quand le soleil décline » (après midi). La traduction française dit « au coucher du soleil ». La leçon suit l'arabe (« l'après-midi »).
- « C'est le cœur du pèlerinage », « il ne pousse personne » et la traduction de Mouzdalifa par « on dort » sont de nous.
- Le livre préfère le grand pèlerinage seul (ifrâd) aux deux autres façons (tamattou‘ et qirân), qui demandent un sacrifice. La leçon n'en parle pas. Faut-il l'ajouter ? Beaucoup de pèlerins font aujourd'hui la visite, puis le pèlerinage.
- La porte d'entrée, le pas rapide des trois premiers tours, et l'angle yéménite ne sont pas dits.
- Dessin des sept tours : vu du dessus, le pèlerin tourne dans le sens inverse des aiguilles d'une montre, la Ka'ba à sa gauche. Dessin du chemin : simple schéma, sans échelle.
- La phrase du retour est dite par Muhammad Jumah (OpenDua). Le livre la continue par deux phrases que la leçon ne reprend pas.''' + REGLES
