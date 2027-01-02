# Leçon 23. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 23, "Quand quelqu'un meurt"
PLAN = ['Rappel', 'Les derniers instants', 'Le chagrin', 'Laver et envelopper', 'La mise en terre']
C = "رِسَالَة, chapitre 20, p. %s. " + B
T = [
*debut(23, "vingt-troisième", "Quand quelqu'un meurt", "chapitre 20", [
 f"Aujourd'hui, nous parlons doucement d'un sujet difficile. Chaque personne retourne un jour à {DIEU}.",
 "Quand on sait que faire, on peut aider sa famille, et rester calme le moment venu."]),
rappel(23, "رِسَالَة, chapitres 17 et 18, p. 48-49", [
 ("Combien de fêtes dans l'année ?", "Deux", "Combien de fêtes y a-t-il dans l'année ?", "Deux."),
 ("Pendant une éclipse, que fait-on ?", "On prie", "Pendant une éclipse, que fait-on ?", "On prie.")]),
tb(2, "Près de celui qui part", C % 50, [
 cit(1, "وَيُسْتَحَبُّ اسْتِقْبَالُ القِبْلَةِ بِالمُحْتَضَرِ", "wa youstahabbou stiqbâlou l-qiblati bi-l-mouhtadar", "« Il est recommandable de tourner l'agonisant vers la qibla »"),
 pt(2, "et « de lui fermer les yeux quand il a trépassé »")], [
 "Deuxième partie. Une personne vit ses derniers instants.",
 "On la tourne vers la qibla, avec douceur.",
 "Et quand elle est morte, on lui ferme les yeux."]),
tb(2, "La dernière phrase", C % 50, [
 mot(1, "لَا إِلَٰهَ إِلَّا اللَّهُ", "lâ ilâha illa Llâh", "« Il n'y a d'autre divinité que Dieu »")], [
 "Près d'elle, on dit doucement cette phrase, pour qu'elle puisse la dire aussi.",
 ("لَا إِلَٰهَ إِلَّا اللَّهُ.", 1.2),
 "On ne la force pas. On la dit tranquillement, à côté d'elle.",
 "C'est la première phrase que l'on dit en entrant dans l'islam. C'est beau que ce soit aussi la dernière."]),
tb(2, 'Une sourate près de lui ?', "رِسَالَة, chapitre 20, p. 50. " + B, [
 pt(0, "« les personnes en état d'impureté ne l'approchent point »"),
 pt(1, "« Un certain savant admet qu'on lise à son chevet la sourate Yâ-Sîn »"),
 pt(2, "« Mais pour Mâlik, ce n'était pas une pratique à suivre. »")], [
 "Il vaut mieux que ceux qui sont près de cette personne aient fait le grand lavage, et que tout soit propre autour d'elle.",
 "Certains savants permettent de lire la sourate trente-six à côté d'elle.",
 "Mais pour l'imam Mâlik, ce n'était pas une habitude à suivre."]),
tb(3, "Peut-on pleurer ?", C % 50, [
 cit(1, "وَلَا بَأْسَ بِالبُكَاءِ بِالدُّمُوعِ حِينَئِذٍ", "wa lâ ba’sa bi-l-boukâ’i bi-d-doumoû‘i hîna’idh", "« Il ne messied pas de répandre des larmes à ce moment »"),
 cit(3, "وَيُنْهَى عَنِ الصُّرَاخِ وَالنِّيَاحَةِ", "wa younhâ ‘ani s-sourâkhi wa n-niyâha", "« Il est interdit de pousser des cris et des lamentations »")], [
 "Troisième partie. Et ceux qui restent ?",
 "Oui, on peut pleurer. Les larmes ne sont pas une faute.",
 "Si l'on trouve la force d'être patient, c'est encore plus beau.",
 "Mais on ne hurle pas, et on ne se lamente pas en criant."]),
tb(4, "Laver le corps", C % 51, [
 cit(1, "وَلَكِنْ يُنَقَّى وَيُغْسَلُ وِتْرًا بِمَاءٍ وَسِدْرٍ", "wa lâkin younaqqâ wa youghsalou witran bi-mâ’in wa sidr", "« On le lavera un nombre de fois impair avec de l'eau et du lotus »"),
 pt(3, "« On couvrira ses parties honteuses »")], [
 "Quatrième partie. On lave le corps, avec beaucoup de respect.",
 "Le but est simple : qu'il soit propre. On le lave trois fois, cinq fois, ou plus, mais toujours un nombre impair.",
 "On utilise de l'eau et une plante, le sidr. Au dernier lavage, on ajoute du camphre, qui sent bon.",
 "On cache toujours ce qui doit rester caché. On ne coupe ni les ongles, ni les cheveux."]),
tb(4, "Qui lave ?", C % 51, [
 pt(0, "Les hommes lavent un homme, les femmes lavent une femme"),
 cit(1, "وَلَا بَأْسَ بِغُسْلِ أَحَدِ الزَّوْجَيْنِ صَاحِبَهُ", "wa lâ ba’sa bi-ghousli ahadi z-zawjayni sâhibah", "Un époux peut laver l'autre, « même s'il se trouve d'autres personnes pour le faire »")], [
 "Les hommes lavent un homme, et les femmes lavent une femme.",
 "Mais un mari peut laver sa femme, et une femme son mari. C'est un dernier geste d'amour. Et si personne ne peut laver le corps, on lui fait seulement le tayammum, avec de la terre."]),
tb(4, "Le tissu blanc", C % 51, [
 cit(1, "وَيُسْتَحَبُّ أَنْ يُكَفَّنَ المَيِّتُ فِي وِتْرٍ", "wa youstahabbou an youkaffana l-mayyitou fî witr", "« Il est recommandable d'envelopper le mort dans un nombre impair de vêtements »… « trois ou cinq ou sept »"),
 pt(3, "« Il convient de le parfumer »")], [
 "Puis on enveloppe le corps dans des tissus.",
 "Trois, cinq ou sept : encore un nombre impair.",
 "مُحَمَّد صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ a été enveloppé dans trois tissus blancs, tout simples.",
 "On met aussi du parfum, surtout aux endroits qui touchaient le sol pendant la prière."]),
tb(4, 'Celui qui meurt au combat', "رِسَالَة, chapitre 20, p. 51. " + B, [
 pt(0, "« On l'inhume avec ses vêtements. »"),
 pt(1, "« on fait la prière sur celui qui s'est donné la mort »")], [
 'Il y a des cas particuliers. Celui qui est tué au combat est enterré avec ses vêtements, sans lavage et sans prière.',
 "Et celui qui s'est donné la mort ? On prie pour lui aussi, comme pour les autres. Seulement, ce n'est pas le grand imam qui dirige cette prière."]),
tb(5, "Dans la tombe", C % 51, [
 cit(1, "وَيُجْعَلُ المَيِّتُ فِي قَبْرِهِ عَلَى شِقِّهِ الأَيْمَنِ", "wa youj‘alou l-mayyitou fî qabrihi ‘alâ chiqqihi l-ayman", "« On place le mort dans son tombeau sur son côté droit »")], [
 "Cinquième partie. On fait d'abord la prière pour le défunt : c'est la prochaine leçon. Puis on l'accompagne à pied.",
 "On le pose dans la tombe, sur le côté droit, tourné vers la qibla.",
 "On demande à Dieu de l'accueillir, et de l'aider."]),
tb(5, "Une tombe simple", C % "51-52", [
 cit(1, "وَيُكْرَهُ البِنَاءُ عَلَى القُبُورِ وَتَجْصِيصُهَا", "wa youkrahou l-binâ’ou ‘ala l-qouboûri wa tajsîsouhâ", "« Il est blâmable de construire au-dessus des tombeaux et de les blanchir »")], [
 "La tombe reste simple. Si le sol est dur, on creuse une petite place sur le côté, vers la qibla. On ne construit rien au-dessus, et on ne la décore pas.",
 "Riche ou pauvre, connu ou inconnu : tout le monde part de la même façon."], [["tombe", 0]]),
tb(5, "Si ton père n'était pas musulman", "رِسَالَة, chapitre 20, p. 52. " + B, [
 pt(1, "« il ne le mettra pas dans son tombeau à moins qu'il ne craigne que le cadavre ne reste à l'abandon. En ce cas, qu'il le mette en terre. »")], [
 "Et si ton père n'était pas musulman ? Ce n'est pas toi qui laves son corps, ni qui l'enterres. Tu laisses sa famille s'en occuper, selon ses habitudes.",
 "Mais s'il n'y a personne d'autre, tu ne l'abandonnes pas : tu l'enterres."]),
*fin(23, 5, "رِسَالَة, chapitre 20, p. 50-52", [
 ("Quelle phrase dit-on près d'un mourant ?", "لَا إِلَٰهَ إِلَّا اللَّهُ", "Quelle est la phrase que l'on dit près d'un mourant ?", "لَا إِلَٰهَ إِلَّا اللَّهُ."),
 ("Peut-on pleurer ?", "Oui, sans crier", "Quand on perd quelqu'un, peut-on pleurer ?", "Oui, mais sans pousser de cris."),
 ("Comment est une tombe ?", "Simple", "Comment doit être une tombe ?", "Elle doit rester simple.")],
 [("Demander à Dieu du bien pour une personne perdue", "Pense à une personne que tu as perdue, et demande à Dieu de lui faire du bien."),
  ("Parler de ce sujet avec sa famille, calmement", "Et parle de ce sujet avec ta famille, calmement.")],
 ("Chapitres 21 et 22 : la prière pour le défunt", "Dans la leçon vingt-quatre, tu apprendras la prière pour le défunt."), "رِسَالَة, chapitres 20 à 22, p. 50-54")]
SOURCES = sources("chapitre 20", ["وَيُلَقَّنُ لَا إِلَهَ إِلَّا اللَّهُ عِنْدَ المَوْتِ", "وَقَدْ كُفِّنَ النَّبِيُّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ فِي ثَلَاثَةِ أَثْوَابٍ بِيضٍ"])
RELECTEUR = '''- **À vérifier en priorité** : la leçon ne parle pas de celui qui meurt au combat, de celui qui se donne la mort (le livre dit que l'on prie pour lui), ni du père non musulman. Ce sont des sujets sensibles. Faut-il les traiter ?
- La lecture de la sourate 36 près du mourant : le livre dit que certains l'ont permise et que Mâlik ne la pratiquait pas. La leçon n'en parle pas.
- « Les hommes lavent un homme, et les femmes lavent une femme » : le livre le laisse comprendre par les exceptions qu'il donne.
- « On ne la force pas », « c'est beau que ce soit aussi la dernière », « c'est un dernier geste d'amour » et « tout le monde part de la même façon » sont de nous.
- « Tourné vers la qibla » dans la tombe : le livre parle de la niche creusée du côté de la qibla.
- Le livre dit de marcher devant le convoi : la leçon dit seulement « on l'accompagne à pied ».''' + REGLES
