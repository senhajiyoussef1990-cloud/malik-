# Leçon 22. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 22, "Les deux fêtes, l'éclipse et la pluie"
PLAN = ['Rappel', 'Les deux fêtes', 'Le sacrifice et la fête', "L'éclipse", 'Demander la pluie']
C17 = "رِسَالَة, chapitre 17, p. %s. " + B
TK = "اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ لَا إِلَهَ إِلَّا اللَّهُ وَاللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ وَلِلَّهِ الحَمْدُ"
T = [
*debut(22, "vingt-deuxième", "Les deux fêtes,<br>l'éclipse et la pluie", "chapitres 17 à 19", [
 f"Il y a des prières pour les jours de joie, et des prières pour les moments où l'on a besoin d'aide. Toutes sont pour {DIEU}.",
 "Commençons par la joie : les deux grandes fêtes."]),
rappel(22, "رِسَالَة, chapitre 15, p. 47", [
 ("Combien de tours a la prière du vendredi ?", "Deux", "Combien de tours a la prière du vendredi ?", "Deux tours."),
 ("Le discours : avant ou après la prière ?", "Avant", "Le vendredi, le discours est avant la prière, ou après ?", "Avant la prière.")]),
tb(2, "Deux fêtes dans l'année", "Mots tirés du livre, رِسَالَة, chapitre 17, p. 48", [
 lig(1, "الفِطْر", "al-fitr", "La fête de la rupture", "à la fin du Ramadan"),
 lig(2, "الأَضْحَى", "al-adhâ", "La fête du sacrifice", "pendant le pèlerinage"), rep(3)], [
 "Deuxième partie. Les musulmans ont deux fêtes dans l'année.",
 ("La première vient quand le Ramadan est fini. C'est الفِطْر.", .7),
 ("La seconde est la fête du sacrifice. C'est الأَضْحَى.", .7),
 ("Répète : الفِطْر.", 3.0), ("الأَضْحَى.", 3.0)]),
tb(2, "La prière de la fête", C17 % 48, [
 cit(1, "وَلَيْسَ فِيهَا أَذَانٌ وَلَا إِقَامَةٌ<br>فَيُصَلِّي بِهِمْ رَكْعَتَيْنِ", "wa laysa fîhâ adhânoun wa lâ iqâmatoun fa-yousallî bihim rak‘atayn", "« Elle ne comporte ni appel, ni réappel »"),
 pt(2, "Deux tours, à voix haute")], [
 "Quand le soleil est levé, on prie ensemble.",
 "Il n'y a pas d'appel, ni le premier, ni le second.",
 "L'imam fait deux tours, à voix haute."]),
tb(2, "Ce qui est différent", C17 % 48, [
 lig(0, "سَبْعًا قَبْلَ القِرَاءَةِ", "sab‘an qabla l-qirâ’a", "Premier tour", "7 fois « Dieu est le plus grand »"),
 lig(2, "خَمْسَ تَكْبِيرَاتٍ", "khamsa takbîrât", "Second tour", "5 fois « Dieu est le plus grand »")], [
 "Dans le premier tour, avant de réciter, on dit sept fois اللَّهُ أَكْبَرُ.",
 "Celui qui ouvre la prière est compté dans les sept.",
 "Dans le second tour, on le dit cinq fois, sans compter celui que l'on dit en se levant.",
 "Si tu es derrière l'imam, tu le suis, tout simplement. Après la prière, il fait un discours, et on l'écoute."], [["takbir", 0]]),
tb(2, "Rentrer par un autre chemin", C17 % 48, [
 cit(0, "وَيُسْتَحَبُّ أَنْ يَرْجِعَ مِنْ طَرِيقٍ<br>غَيْرِ الطَّرِيقِ الَّتِي أَتَى مِنْهَا", "wa youstahabbou an yarji‘a min tarîqin ghayri t-tarîqi llatî atâ minhâ", "Il est recommandé « qu'au retour il prenne un autre chemin »")], [
 "Et pour rentrer, on prend un autre chemin qu'à l'aller."]),
tb(3, "La fête du sacrifice", C17 % 48, [
 cit(1, "فَذَبَحَهَا أَوْ نَحَرَهَا لِيَعْلَمَ ذَلِكَ النَّاسُ<br>فَيَذْبَحُونَ بَعْدَهُ", "fa-dhabahahâ aw naharahâ li-ya‘lama dhâlika n-nâsou fa-yadhbahoûna ba‘dah", "L'imam d'abord, puis les fidèles « égorgent »… « leurs victimes »")], [
 "Troisième partie. Le jour de la fête du sacrifice, chaque famille qui le peut offre une bête, souvent un mouton.",
 "On prie d'abord. L'imam fait son sacrifice, puis les gens font le leur.",
 "Nous en parlerons dans une autre leçon."]),
tb(3, "En chemin", C17 % "48-49", [
 pt(0, "« dire à haute voix » : اللَّهُ أَكْبَرُ, jusqu'au lieu de la prière")], [
 "Pour les deux fêtes, en sortant de la maison, on dit à voix haute : اللَّهُ أَكْبَرُ.",
 "On le répète jusqu'au lieu de la prière. Et quand l'imam le dit dans son discours, on le dit aussi, puis on écoute en silence."]),
tb(3, "Après chaque prière", C17 % 49, [
 cit(1, TK, "Allâhou akbar, Allâhou akbar, lâ ilâha illa Llâh, wa Llâhou akbar, Allâhou akbar, wa li-Llâhi l-hamd", "De la prière de midi, le premier jour, à celle de l'aube, le quatrième jour")], [
 "À la fête du sacrifice, on dit trois fois اللَّهُ أَكْبَرُ, après chaque prière obligatoire, pendant plusieurs jours.",
 ("On peut aussi dire cette phrase, plus complète. Écoute.", .6), (TK + ".", 1.5),
 "Dieu est le plus grand. Il n'y a pas de divinité à part Dieu. Et la louange est à Dieu.",
 "On commence à midi, le premier jour, et on s'arrête à l'aube du quatrième."]),
tb(3, "Se préparer", C17 % 49, [
 cit(1, "وَالغُسْلُ لِلْعِيدَيْنِ حَسَنٌ وَلَيْسَ بِلَازِمٍ", "wa l-ghouslou li-l-‘îdayni hasanoun wa laysa bi-lâzim", "« Le lavage est recommandé pour les deux fêtes, mais il n'est pas de rigueur »"),
 pt(2, "« L'usage du parfum est aussi recommandé »… « ainsi que le port de beaux vêtements »")], [
 "Enfin, le matin de la fête, on se prépare.",
 "On fait le grand lavage. C'est bien, mais ce n'est pas obligatoire.",
 "On se parfume, et on met de beaux vêtements."]),
tb(4, "Quand le soleil se cache", "رِسَالَة, chapitre 18, p. 49. " + B, [
 cit(1, "إِذَا خَسَفَتِ الشَّمْسُ خَرَجَ الإِمَامُ إِلَى المَسْجِدِ", "idhâ khasafati ch-chamsou kharaja l-imâmou ila l-masjid", "« Quand le soleil subit une éclipse, l'imam sort et se rend à la mosquée »")], [
 "Quatrième partie. En plein jour, le soleil disparaît peu à peu. C'est une éclipse.",
 "On n'a pas peur, et on ne crie pas : on va prier."], [["eclipse", 0]]),
tb(4, "Une prière très longue", "رِسَالَة, chapitre 18, p. 49-50. " + B, [
 pt(0, "Dans chaque tour : réciter, s'incliner, réciter encore, s'incliner encore"),
 pt(1, "Le Coran « à voix basse »"),
 pt(2, "« Celui qui veut faire cette prière de l'éclipse chez lui »… « peut le faire »"),
 pt(4, "« La prière de l'éclipse de lune ne se fait pas en groupe »")], [
 "Elle a deux tours. Mais dans chaque tour, on récite et on s'incline deux fois, au lieu d'une.",
 "Tout est très long, et l'imam récite à voix basse.",
 "On peut aussi la faire chez soi.",
 "Il n'y a pas de vrai discours, mais l'imam peut donner quelques conseils.",
 "Et si c'est la lune qui disparaît ? Alors, chacun prie seul, à voix haute."]),
tb(5, "Quand la pluie ne vient plus", "رِسَالَة, chapitre 19, p. 50. " + B, [
 mot(1, "الِاسْتِسْقَاء", "al-istisqâ’", "demander la pluie"), rep(3)], [
 "Cinquième partie. Il ne pleut plus. Les plantes et les bêtes ont soif.",
 ("Les gens sortent alors pour demander la pluie à Dieu. C'est الِاسْتِسْقَاء.", .7),
 "Comme pour les fêtes, l'imam sort le matin, et fait deux tours, à voix haute.",
 ("Répète : الِاسْتِسْقَاء.", 3.0)], [["pluie", 1]]),
tb(5, "Un geste étonnant", "رِسَالَة, chapitre 19, p. 50. " + B, [
 cit(1, "يَجْعَلُ مَا عَلَى مَنْكِبِهِ الأَيْمَنِ عَلَى الأَيْسَرِ", "yaj‘alou mâ ‘alâ mankibihi l-aymani ‘ala l-aysar", "Il met « la partie qui recouvrait l'épaule droite sur l'épaule gauche »"),
 pt(3, "« Les fidèles doivent l'imiter en restant assis »")], [
 "L'imam fait ensuite un discours. Puis il se tourne vers la qibla.",
 "Il change son manteau de côté : ce qui était sur l'épaule droite passe sur la gauche.",
 "C'est comme pour dire : que notre situation change, elle aussi.",
 "Les gens font comme lui, en restant assis, et l'imam demande la pluie à Dieu."]),
*fin(22, 5, "رِسَالَة, chapitres 17 à 19, p. 48-50", [
 ("Quelle fête vient après le Ramadan ?", "الفِطْر", "Quelle fête vient après le Ramadan ?", "C'est الفِطْر."),
 ("Y a-t-il un appel pour la prière de la fête ?", "Non", "Y a-t-il un appel pour la prière de la fête ?", "Non, il n'y en a pas."),
 ("Pendant une éclipse, que fait-on ?", "On prie", "Pendant une éclipse, que fait-on ?", "On prie.")],
 [("Apprendre la phrase des jours de fête", "Réécoute la phrase des jours de fête, et apprends-la."),
  ("Chercher la date de la prochaine fête", "Et cherche la date de la prochaine fête.")],
 ("Chapitre 20 : accompagner un mourant, et le défunt", "La leçon vingt-trois sera plus grave, mais très utile. Nous parlerons de ce que l'on fait quand quelqu'un meurt."), "رِسَالَة, chapitres 17 à 20, p. 48-52")]
SOURCES = sources("chapitres 17 à 19", ["وَيُكَبِّرُ فِي الأُولَى سَبْعًا قَبْلَ القِرَاءَةِ يَعُدُّ فِيهَا تَكْبِيرَةَ الإِحْرَامِ", "وَلَيْسَ فِي صَلَاةِ خُسُوفِ القَمَرِ جَمَاعَةٌ"])
RELECTEUR = '''- **À vérifier en priorité** : les jours où l'on dit « Dieu est le plus grand » après les prières. Le livre : de la prière de midi du premier jour à celle de l'aube du quatrième jour, comprise.
- « C'est comme pour dire : que notre situation change, elle aussi » n'est pas dans le livre : c'est l'explication habituelle du geste.
- « On n'a pas peur, et on ne crie pas » et « les plantes et les bêtes ont soif » sont de nous.
- « Chaque famille qui le peut offre une bête » : le détail sera vu au chapitre 29.
- La phrase longue des jours de fête est dite par la voix arabe du cours, faute d'enregistrement libre.
- La prière de l'éclipse est résumée : le livre décrit chaque récitation, de plus en plus courte.''' + REGLES
