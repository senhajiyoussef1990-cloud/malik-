# Leçon 24. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 24, "La prière pour le défunt"
PLAN = ['Rappel', 'Une prière debout', 'Les quatre étapes', 'Que dire ?', 'Pour un enfant']
C = "رِسَالَة, chapitre 21, p. %s. " + B
D1, D2 = "اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ", "وَأَبْدِلْهُ دَارًا خَيْرًا مِنْ دَارِهِ وَأَهْلًا خَيْرًا مِنْ أَهْلِهِ"
D3, D4 = "اللَّهُمَّ اغْفِرْ لِحَيِّنَا وَمَيِّتِنَا", "وَصَغِيرِنَا وَكَبِيرِنَا وَذَكَرِنَا وَأُنْثَانَا"
T = [
*debut(24, "vingt-quatrième", "La prière pour le défunt", "chapitres 21 et 22", [
 f"Quand un musulman meurt, les autres se rassemblent, et ils demandent à {DIEU} de lui pardonner.",
 "C'est une prière courte. Tu pourras l'apprendre facilement."]),
rappel(24, "رِسَالَة, chapitre 20, p. 50-51", [
 ("Quand on perd quelqu'un, peut-on pleurer ?", "Oui, sans crier", "Quand on perd quelqu'un, peut-on pleurer ?", "Oui, mais sans pousser de cris."),
 ("De quel côté pose-t-on le défunt dans la tombe ?", "Sur le côté droit", "De quel côté pose-t-on le défunt dans la tombe ?", "Sur le côté droit.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 21, p. 52", [
 mot(1, "الجَنَازَة", "al-janâza", "les funérailles"), rep(4)], [
 "Deuxième partie. Cette prière porte un nom.",
 ("C'est la prière de الجَنَازَة.", .7),
 "Elle est différente des autres : on reste debout du début à la fin.",
 "Il n'y a ni inclinaison, ni prosternation.",
 ("Répète : الجَنَازَة.", 3.0)]),
tb(2, "Quatre fois", C % 52, [
 geste(1, "وَالتَّكْبِيرُ عَلَى الجَنَازَةِ أَرْبَعُ تَكْبِيرَاتٍ", "wa t-takbîrou ‘ala l-janâzati arba‘ou takbîrât", "« quatre formules »"),
 pt(3, "« L'imam élève les mains en prononçant la première formule »")], [
 "Comment se passe cette prière ?",
 "On dit quatre fois اللَّهُ أَكْبَرُ. C'est tout son plan.",
 "La première fois, on lève les mains. Pour les autres, on peut les lever ou non.",
 "Après chaque fois, on demande du bien pour le défunt."], [["takbir", 0]]),
tb(3, "Où se place l'imam ?", C % 52, [
 cit(1, "وَيَقِفُ الإِمَامُ فِي الرَّجُلِ عِنْدَ وَسَطِهِ<br>وَفِي المَرْأَةِ عِنْدَ مَنْكِبَيْهَا", "wa yaqifou l-imâmou fi r-rajouli ‘inda wasatihi wa fi l-mar’ati ‘inda mankibayhâ", "« à la hauteur du milieu du corps du défunt ; pour une femme, il se placera à la hauteur des épaules »")], [
 "Troisième partie. Le défunt est posé devant l'imam, et les gens se mettent en rangs derrière lui.",
 "Si c'est un homme, l'imam se place devant le milieu du corps.",
 "Si c'est une femme, il se place devant les épaules."]),
tb(3, "Tout, dans l'ordre", "Résumé de la leçon. رِسَالَة, chapitre 21, p. 52-53", [
 pt(0, "1er takbîr, puis une invocation"), pt(1, "2e takbîr, puis une invocation"), pt(1, "3e takbîr, puis une invocation"),
 pt(2, "4e takbîr, puis une invocation, si l'on veut"), pt(3, "Un seul salut, « à voix très basse »")], [
 "Première fois, puis une invocation.",
 "Deuxième fois, troisième fois : la même chose.",
 "Quatrième fois : on peut encore faire une invocation, pour tous les musulmans.",
 "Enfin, un seul salut, à voix très basse. La prière est finie."]),
tb(3, "Une grande récompense", C % 52, [
 cit(0, "وَفِي الصَّلَاةِ عَلَى المَيِّتِ قِيرَاطٌ مِنَ الأَجْرِ<br>وَقِيرَاطٌ فِي حُضُورِ دَفْنِهِ", "wa fi s-salâti ‘ala l-mayyiti qîrâtoun mina l-ajri wa qîrâtoun fî houdoûri dafnih", "« ce qui équivaut à une récompense égale au poids du mont Uḥud »")], [
 "Celui qui fait cette prière a une grande récompense. Et celui qui reste jusqu'à la mise en terre en a une seconde.",
 "Chacune est comparée à une montagne entière.",
 "Alors, si tu entends que quelqu'un est mort, et que tu peux y aller, vas-y. Même si tu ne le connaissais pas."]),
tb(4, "Des mots libres", C % 52, [
 cit(1, "وَيُقَالُ فِي الدُّعَاءِ عَلَى المَيِّتِ غَيْرُ شَيْءٍ مَحْدُودٍ<br>وَذَلِكَ كُلُّهُ وَاسِعٌ", "wa youqâlou fi d-dou‘â’i ‘ala l-mayyiti ghayrou chay’in mahdoûdin wa dhâlika koullouhou wâsi‘", "« on n'est pas tenu par des formules précises et on a toute latitude à cet égard »")], [
 "Quatrième partie. Que dire pour le défunt ?",
 "Il n'y a pas de phrase obligatoire. Tu peux demander du bien pour lui avec tes mots.",
 "On commence par louer Dieu, et par demander du bien pour le Prophète. Puis on parle du défunt.",
 "Voici de belles phrases, que l'on dit souvent."]),
tb(4, "Pour le défunt", C % 53, [
 cit(0, D1, "Allâhoumma ghfir lahou wa rhamh", "« Pardonne-lui, fais-lui miséricorde »"), rep(2)], [
 ("Première phrase. Écoute.", .5), (D1 + ".", 1.0),
 ("Ô mon Dieu, pardonne-lui, et fais-lui miséricorde. Répète après lui : " + D1 + ".", 6.0),
 "Pour une femme, on change la fin des mots, car on parle d'elle."]),
tb(4, "Une maison meilleure", C % 53, [
 cit(0, D2, "wa abdilhou dâran khayran min dârih, wa ahlan khayran min ahlih", "« Donne-lui en échange une demeure meilleure que la sienne, une famille meilleure que la sienne »")], [
 ("Deuxième phrase.", .5), (D2 + ".", 1.2),
 "Donne-lui une maison meilleure que la sienne, et une famille meilleure que la sienne."]),
tb(4, "Pour nous tous", C % 53, [
 cit(1, D3, "Allâhoumma ghfir li-hayyinâ wa mayyitinâ", "« pardonne à nos vivants et à nos morts »"),
 cit(3, D4, "wa saghîrinâ wa kabîrinâ wa dhakarinâ wa ounthânâ", "« qui sont jeunes ou âgés, du sexe masculin ou du sexe féminin »")], [
 "Et après la quatrième fois, on prie pour tout le monde.",
 (D3 + ".", 1.0), "Ô mon Dieu, pardonne à nos vivants et à nos morts.",
 (D4 + ".", 1.0), "Aux jeunes et aux âgés, aux hommes et aux femmes."]),
tb(4, 'Plusieurs défunts, ou pas de prière', "رِسَالَة, chapitre 21, p. 53-54. " + B, [
 pt(0, '« faire sur plusieurs morts à enterrer une seule et même prière »'),
 pt(1, '« on prie sur le tombeau »'),
 pt(2, '« On ne fait pas la prière deux fois sur le même mort. »')], [
 'Il y a plusieurs défunts ? On fait une seule prière pour tous.',
 "Quelqu'un a été enterré sans prière ? On prie alors devant sa tombe.",
 'Mais on ne prie pas deux fois pour la même personne.']),
tb(5, "Quand c'est un enfant", "رِسَالَة, chapitre 22, p. 54. " + B, [
 pt(1, "« Fais qu'il soit pour ses parents comme un gage fourni à l'avance et une réserve »"),
 pt(2, "« Donne-lui en échange une demeure meilleure que la sienne »")], [
 "Cinquième partie. Quand c'est un petit enfant, la prière est la même, mais les mots sont pour lui, et pour ses parents.",
 "On demande que cet enfant soit un trésor, qui attend ses parents auprès de Dieu.",
 "Et on demande pour lui une maison meilleure que la sienne."]),
tb(5, 'Un tout petit bébé', "رِسَالَة, chapitre 22, p. 54. " + B, [
 pt(0, "« On ne prie point sur l'enfant nouveau-né décédé sans avoir vagi à la naissance. »"),
 pt(1, "« les femmes lavent la dépouille de l'impubère mâle de six ou de sept ans »")], [
 "Pour un bébé mort avant la naissance, qui n'a jamais poussé de cri, on ne fait pas cette prière.",
 'Et pour laver un petit garçon de six ou sept ans, une femme peut le faire. Une petite fille, elle, est lavée par des femmes.']),
*fin(24, 5, "رِسَالَة, chapitre 21, p. 52", [
 ("Combien de fois dit-on اللَّهُ أَكْبَرُ ?", "Quatre", "Dans cette prière, combien de fois dit-on اللَّهُ أَكْبَرُ ?", "Quatre fois."),
 ("Y a-t-il une prosternation ?", "Non", "Y a-t-il une prosternation ?", "Non, on reste debout."),
 ("Combien de saluts à la fin ?", "Un seul", "Combien de saluts y a-t-il à la fin ?", "Un seul.")],
 [("Apprendre la première phrase par cœur", "Apprends par cœur la première phrase, celle qui demande le pardon."),
  ("La dire pour une personne que l'on a perdue", "Et dis-la pour une personne que tu as perdue.")],
 ("Chapitre 23 : le jeûne du Ramadan", "Dans la leçon vingt-cinq, nous commencerons un grand sujet : le jeûne du Ramadan."), "رِسَالَة, chapitres 21 à 23, p. 52-55")]
SOURCES = sources("chapitres 21 et 22", ["وَالسَّلَامُ مِنَ الصَّلَاةِ عَلَى الجَنَائِزِ تَسْلِيمَةٌ وَاحِدَةٌ خَفِيَّةٌ لِلْإِمَامِ وَالمَأْمُومِ"])
RELECTEUR = '''- **À vérifier en priorité** : la première sourate dans cette prière. Le livre n'en parle pas (l'école malikite commence par la louange), la leçon non plus. D'autres écoles la récitent. Faut-il le signaler ?
- Les invocations sont des extraits de la longue invocation du livre, dits par Muhammad Jumah (OpenDua). L'ordre du livre est gardé, mais des phrases sont passées.
- « Un trésor, qui attend ses parents auprès de Dieu » est notre façon de dire le gage et la réserve du livre.
- « Même si tu ne le connaissais pas » est de nous.
- Le livre dit aussi que l'enfant qui n'a pas crié à la naissance n'a pas cette prière, comment ranger plusieurs défunts, et que l'on prie sur la tombe si l'on a oublié : la leçon ne le dit pas.''' + REGLES
