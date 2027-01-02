# Leçon 46. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 46, "Se soigner, et rester confiant"
PLAN = ['Rappel', 'Le Coran et la protection', 'Se soigner', 'La chance et les étoiles', 'Les animaux']
C = "رِسَالَة, chapitre 44, p. %s. " + B
T = [
*debut(46, "quarante-sixième", "Se soigner,<br>et rester confiant", "chapitre 44", [
 f"Tu es malade. Est-ce que tu pries, ou est-ce que tu vas chez le médecin ? Les deux ! {DIEU}, a créé la maladie, et aussi le remède.",
 "Voyons comment se soigner, sans tomber dans la peur ni dans la magie."]),
rappel(46, "رِسَالَة, chapitre 43, p. 132-133", [
 ("Après la prière : combien de fois chaque phrase ?", "33 fois", "Après la prière, combien de fois répète-t-on chaque phrase ?", "Trente-trois fois."),
 ("Coran : beaucoup, ou bien comprendre ?", "Bien comprendre", "Lire beaucoup de Coran, ou bien le comprendre : que vaut-il mieux ?", "Bien le comprendre.")]),
tb(2, "Le mot à retenir", "Dans le livre, le mot est au pluriel : الرُّقَى. رِسَالَة, chapitre 44, p. 134", [
 mot(1, "الرُّقْيَة", "ar-rouqya", "la récitation pour demander la guérison"), rep(3)], [
 "Deuxième partie. On peut réciter du Coran, pour demander à Dieu la guérison.",
 ("Cela s'appelle الرُّقْيَة.", .7),
 "On récite sur soi-même, ou sur un proche. Par exemple, la première sourate, ou les trois dernières.",
 ("Répète : الرُّقْيَة.", 3.0)]),
tb(2, "Le mauvais œil", C % 134, [
 cit(1, "وَلَا بَأْسَ بِالِاسْتِرْقَاءِ مِنَ العَيْنِ", "wa lâ ba’sa bi-l-istirqâ’i mina l-‘ayn", "On peut demander une récitation « contre le mauvais œil »")], [
 "Le mauvais œil existe : c'est un regard plein de jalousie.",
 "Contre lui, on récite du Coran, et on demande la protection de Dieu.",
 "Mais ne vois pas le mauvais œil partout. Une mauvaise note, c'est souvent une leçon mal apprise !"]),
tb(3, "Prendre un médicament", C % 134, [
 cit(1, "وَالتَّعَالُجِ وَشُرْبِ الدَّوَاءِ", "wa t-ta‘âlouji wa chourbi d-dawâ’", "« chercher à se soigner en usant de médicaments »")], [
 "Troisième partie. Et les médicaments ? Se soigner est permis, et même conseillé.",
 "Tu vas chez le médecin, et tu prends tes médicaments.",
 "Cela ne veut pas dire que tu manques de foi. Le médecin aide, et c'est Dieu qui guérit."]),
tb(3, "Avec quoi ?", C % 134, [
 cit(0, "وَلَا يُتَعَالَجُ بِالخَمْرِ", "wa lâ youta‘âlajou bi-l-khamr", "« On ne devra pas se soigner avec du vin »")], [
 "On ne se soigne pas avec de l'alcool à boire, ni avec une chose sale ou interdite.",
 "Un médicament contient un produit interdit, et il n'y en a pas d'autre ? Parle à ton médecin et à un imam. Mais n'arrête jamais un traitement tout seul."]),
tb(3, "Attention aux trompeurs", C % 134, [
 cit(0, "وَالرُّقَى بِكِتَابِ اللَّهِ وَبِالكَلَامِ الطَّيِّبِ", "wa r-rouqâ bi-kitâbi Llâhi wa bi-l-kalâmi t-tayyib", "« des formules tirées du Livre de Dieu »")], [
 "On récite avec le Livre de Dieu, et avec de bonnes paroles, c'est tout.",
 "Méfie-toi de celui qui demande beaucoup d'argent, qui dit des mots que personne ne comprend, ou qui te fait peur.",
 "Et personne n'a le droit de te frapper, ni de te toucher, pour te soigner."]),
tb(3, 'Du Coran autour du cou', "رِسَالَة, chapitre 44, p. 134. " + B, [
 pt(0, "« On peut également faire usage d'amulettes … contenant des versets du Coran »")], [
 "Peut-on porter au cou un petit étui avec des versets du Coran ? Dans l'école malikite, oui.",
 "D'autres savants le refusent. Et un porte-bonheur sans Coran, comme un fer à cheval, ne sert à rien."]),
tb(3, "Quand une maladie se répand", C % 134, [
 cit(1, "فَلَا يُقْدَمُ عَلَيْهِ وَمَنْ كَانَ بِهَا<br>فَلَا يَخْرُجُ فِرَارًا مِنْهُ", "fa-lâ youqdamou ‘alayhi wa man kâna bihâ fa-lâ yakhroujou firâran minh", "« on ne devra pas s'y rendre et ceux qui s'y trouvent ne devront point le quitter pour échapper au mal »")], [
 "Une maladie grave se répand dans une ville. Que fait-on ?",
 "Si tu es dehors, tu n'y entres pas. Si tu es dedans, tu ne t'enfuis pas.",
 "Ainsi, on protège les autres. Cette règle a plus de mille ans !"]),
tb(4, "Les bonnes paroles", C % 134, [
 cit(1, "وَيُحِبُّ الفَأْلَ الحَسَنَ", "wa youhibbou l-fa’la l-hasan", "« aimait tout ce qui est de bon augure »")], [
 "Quatrième partie. Un chat noir, le chiffre treize : tout cela ne porte pas malheur.",
 "Le Prophète, lui, aimait les bonnes paroles, et les jolis noms. Il n'aimait pas les noms laids.",
 "Alors, dis des choses qui donnent du courage."]),
tb(4, "Les étoiles", C % "134-135", [
 cit(1, "وَلَا يُنْظَرُ فِي النُّجُومِ<br>إِلَّا مَا يُسْتَدَلُّ بِهِ عَلَى القِبْلَةِ وَأَجْزَاءِ اللَّيْلِ", "wa lâ younzarou fi n-noujoûmi illâ mâ youstadallou bihi ‘ala l-qiblati wa ajzâ’i l-layl", "« la direction de la qibla et sur les diverses divisions de la nuit »")], [
 "Les étoiles servent à trouver la direction de la prière, et à connaître l'heure de la nuit.",
 "Elles ne disent pas ton avenir. On laisse donc l'horoscope et les voyantes.",
 "Seul Dieu sait ce qui arrivera demain."], [["etoiles", 0]]),
tb(5, "Le chien", C % 135, [
 pt(0, "Pour garder les champs ou les bêtes, et pour la chasse")], [
 "Cinquième partie. Peut-on avoir un chien ?",
 "On ne le garde pas dans la maison, juste pour le plaisir.",
 "Mais il est permis pour garder un champ ou un troupeau, et pour chasser sa nourriture. D'autres besoins s'en rapprochent, comme guider une personne aveugle.",
 "Et dans tous les cas, on ne lui fait jamais de mal."]),
tb(5, "La douceur avec les animaux", C % 135, [
 cit(1, "وَلَا يُكَلَّفُ مِنَ العَمَلِ إِلَّا مَا يُطِيقُ", "wa lâ youkallafou mina l-‘amali illâ mâ youtîq", "« ne pas leur imposer un travail au-dessus de leurs forces »")], [
 "On est doux avec ceux qui dépendent de nous : les gens qui travaillent pour nous, et les animaux.",
 "On ne leur demande pas un travail trop dur.",
 "On les nourrit, et on ne les fait pas souffrir. On ne marque jamais une bête au visage."]),
*fin(46, 5, "رِسَالَة, chapitre 44, p. 134-135", [
 ("Le médicament ou la prière ?", "Les deux", "Quand on est malade : le médicament, ou la prière ?", "Les deux."),
 ("L'horoscope ?", "On le laisse", "Peut-on croire à l'horoscope ?", "Non, on le laisse."),
 ("Épidémie : peut-on entrer dans la ville ?", "Non", "Une maladie se répand dans une ville. Peut-on y entrer ?", "Non.")],
 [("Dire une bonne parole à quelqu'un", "Dis une bonne parole à quelqu'un qui n'a pas le moral."),
  ("Réciter les trois dernières sourates, le soir", "Et le soir, récite les trois dernières sourates.")],
 ("Chapitre 45 : les rêves, les jeux et la science", "La leçon quarante-sept sera la dernière de ce livre. Nous parlerons des rêves, des jeux, et de la science."), "رِسَالَة, chapitres 44 et 45, p. 134-137")]
SOURCES = sources("chapitre 44", ["وَإِذَا وَقَعَ الوَبَاءُ بِأَرْضِ قَوْمٍ", "وَيُكْرَهُ الوَسْمُ فِي الوَجْهِ"])
RELECTEUR = '''- **À vérifier en priorité** : les amulettes. Le livre permet de porter au cou une amulette qui contient du Coran (p. 134). D'autres savants l'interdisent. La leçon dit les deux avis. « Un fer à cheval » est de nous.
- Le chien : le livre ne cite que les champs, les troupeaux et la chasse. Le chien d'aveugle est ajouté par nous.
- Le mauvais œil : le livre décrit aussi un lavage de la personne qui a regardé. La leçon n'en parle pas.
- Le livre cite un hadith sur le malheur « dans la maison, dans la femme et dans le cheval ». La leçon ne le reprend pas, car il serait mal compris sans explication.
- « Se soigner est même conseillé » : le livre dit que c'est permis, et que les ventouses sont recommandées.
- La dernière phrase du livre parle de l'esclave. Le traducteur ajoute les animaux. La leçon parle des gens qui travaillent pour nous, et des animaux.
- L'horoscope, les voyantes, le chat noir, les trompeurs, et « n'arrête jamais un traitement » sont de nous.
- Les sourates à réciter pour la guérison ne sont pas nommées dans ce chapitre.''' + REGLES
