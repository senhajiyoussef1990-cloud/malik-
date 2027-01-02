# Leçon 21. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 21, "La prière du vendredi"
PLAN = ['Rappel', 'Une prière à part', 'À la mosquée', 'Se préparer', 'Et en cas de danger ?']
C = "رِسَالَة, chapitre 15, p. %s. " + B
T = [
*debut(21, "vingt et unième", "La prière du vendredi", "chapitres 15 et 16", [
 f"Une fois par semaine, les musulmans se rassemblent pour prier {DIEU}, tous ensemble.",
 "C'est le vendredi. Aujourd'hui, tu vas savoir comment te préparer, et ce qui se passe à la mosquée."]),
rappel(21, "رِسَالَة, chapitre 14, p. 46", [
 ("En voyage, combien de tours à midi ?", "Deux", "En voyage, combien de tours a la prière de midi ?", "Deux tours."),
 ("Chez soi, peut-on raccourcir ?", "Non, il faut avoir quitté sa ville", "Peut-on raccourcir la prière avant de quitter sa ville ?", "Non. Il faut avoir laissé les maisons derrière soi.")]),
tb(2, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 15, p. 47", [
 lig(1, "الجُمُعَة", "al-joumou‘a", "Le vendredi", "et la prière de ce jour"),
 lig(2, "الخُطْبَة", "al-khoutba", "Le discours", "que l'imam fait avant la prière"), rep(4)], [
 "Deuxième partie. Le vendredi, à midi, la prière est différente.",
 ("Elle s'appelle الجُمُعَة.", .7),
 ("L'imam parle d'abord aux gens. Ce discours s'appelle الخُطْبَة.", .7),
 "Ensuite, on prie deux tours, au lieu des quatre de midi.",
 ("Répète : الجُمُعَة.", 3.0), ("الخُطْبَة.", 3.0)]),
tb(2, "C'est une obligation", C % 47, [
 cit(1, "وَالسَّعْيُ إِلَى الجُمُعَةِ فَرِيضَةٌ", "wa s-sa‘you ila l-joumou‘ati farîda", "« C'est une obligation divine que de se hâter vers la prière du vendredi »"),
 pt(1, "Elle se fait « dans un groupe de fidèles »")], [
 "Aller à cette prière, ce n'est pas un choix : c'est une obligation.",
 "Et on ne la fait pas seul chez soi. Elle se fait en groupe, avec un imam."]),
tb(2, "Quand l'appel commence", C % 47, [
 cit(0, "وَيَحْرُمُ حِينَئِذٍ البَيْعُ", "wa yahroumou hîna’idhini l-bay‘", "« toute vente devient illicite ainsi que tout ce qui peut détourner de se hâter vers cette prière »")], [
 "L'imam s'assoit, et l'appel à la prière commence.",
 "À ce moment, on arrête tout : on ne vend plus, on n'achète plus. On va prier.",
 "Le travail attendra une heure."], [["minaret", 0]]),
tb(3, "Le discours", C % 47, [
 pt(0, "Dans « un centre urbain » et « un groupe de fidèles formant communauté »"),
 pt(1, "« Le prône y est obligatoire avant la prière elle-même »"),
 pt(2, "« s'asseoir au début et au milieu »")], [
 "Troisième partie. Cette prière se fait là où vit une communauté.",
 "L'imam parle avant la prière. Ce discours est obligatoire.",
 "Il s'assoit au début, puis encore un petit moment au milieu."]),
tb(3, "Prier deux tours", C % 47, [
 cit(1, "وَيُصَلِّي الإِمَامُ رَكْعَتَيْنِ<br>يَجْهَرُ فِيهِمَا بِالقِرَاءَةِ", "wa yousalli l-imâmou rak‘atayni yajharou fîhimâ bi-l-qirâ’a", "« L'imam fait deux rak'a-s dans lesquelles il fait à voix haute les récitations coraniques »")], [
 "Le discours est fini. On se lève pour prier.",
 "Deux tours seulement, et l'imam récite à voix haute. Tu l'écoutes, comme dans la leçon dix-sept.",
 "Souvent, il récite la sourate soixante-deux, qui porte le nom du vendredi."]),
tb(3, "Pour qui ?", C % 47, [
 cit(1, "وَلَا تَجِبُ عَلَى مُسَافِرٍ", "wa lâ tajibou ‘alâ mousâfir", "« elle n'est pas obligatoire pour le voyageur »"),
 pt(2, "« ni pour la femme, ni pour l'impubère »"),
 pt(3, "« Les femmes se placeront derrière les rangs des hommes »")], [
 "Elle est obligatoire pour l'homme adulte qui habite la ville, ou tout près.",
 "Elle n'est pas obligatoire pour le voyageur.",
 "Ni pour la femme, ni pour l'enfant. Ils font alors la prière de midi, comme les autres jours.",
 "Mais si une femme vient, elle prie avec les autres, derrière les hommes, et sa prière compte."]),
tb(3, "Écouter le discours", C % 47, [
 cit(1, "وَيُنْصِتُ لِلْإِمَامِ فِي خُطْبَتِهِ", "wa younsitou li-l-imâmi fî khoutbatih", "« On doit écouter attentivement l'imam qui fait son prône et les fidèles lui feront face »")], [
 "L'imam se lève, et il parle.",
 "Tu te tournes vers lui, et tu écoutes en silence. On ne discute pas avec son voisin.",
 "Le téléphone, lui aussi, se tait."]),
tb(4, "Se laver", C % 47, [
 geste(1, "وَالغُسْلُ لَهَا وَاجِبٌ", "wa l-ghouslou lahâ wâjib", "« Le lavage est obligatoire pour cette prière »")], [
 "Quatrième partie. On se prépare avant de partir.",
 "On fait d'abord le grand lavage, celui de la leçon huit. Il est obligatoire pour cette prière.",
 "Il existe un autre avis : beaucoup de savants le disent très recommandé, mais pas obligatoire."], [["corps", 0]]),
tb(4, "Se faire beau", C % 47, [
 cit(0, "وَلْيَتَطَيَّبْ لَهَا وَيَلْبَسْ أَحْسَنَ ثِيَابِهِ", "wa l-yatatayyab lahâ wa yalbas ahsana thiyâbih", "« se parfumer à cette intention et de revêtir ses plus beaux vêtements »")], [
 "Ensuite, on se parfume, et on met ses plus beaux vêtements.",
 "Chaque vendredi, c'est un peu comme une fête.",
 "Et pour l'heure ? On part vers midi, quand il fait chaud, et non tôt le matin."]),
tb(4, "Après la prière", C % 47, [
 pt(0, "Il est préférable « que le fidèle se retire après avoir achevé cette prière »")], [
 "Après la prière, on rentre chez soi. Les prières en plus se font plutôt à la maison, ou avant, à la mosquée."]),
tb(5, "La prière en cas de danger", "رِسَالَة, chapitre 16, p. 48. " + B, [
 cit(2, "صَلَّوْا وُحْدَانًا بِقَدْرِ طَاقَتِهِمْ", "sallaw wouhdânan bi-qadri tâqatihim", "Ils « prieront individuellement, comme ils pourront, à pied ou à cheval »")], [
 "Cinquième partie. Et si l'on est en danger, pendant une guerre par exemple ?",
 "Le groupe se partage en deux : les uns prient, pendant que les autres veillent. Puis ils échangent.",
 "Et si le danger est trop grand, chacun prie seul, comme il peut, même en marchant.",
 "Tu vois combien la prière est importante : même là, on ne l'abandonne pas."]),
*fin(21, 5, "رِسَالَة, chapitre 15, p. 47", [
 ("Combien de tours a la prière du vendredi ?", "Deux", "Combien de tours a la prière du vendredi ?", "Deux tours."),
 ("Que fait-on pendant le discours ?", "On écoute en silence", "Que fait-on pendant le discours de l'imam ?", "On écoute en silence."),
 ("Est-elle obligatoire pour le voyageur ?", "Non", "Est-elle obligatoire pour le voyageur ?", "Non.")],
 [("Trouver l'heure du vendredi dans la mosquée la plus proche", "Cherche l'heure de la prière du vendredi dans la mosquée la plus proche."),
  ("Vendredi : se laver, se parfumer, écouter", "Et vendredi, prépare-toi : lave-toi, parfume-toi, puis écoute.")],
 ("Chapitres 17 à 19 : les deux fêtes, l'éclipse et la pluie", "Dans la leçon vingt-deux, nous parlerons des deux grandes fêtes."), "رِسَالَة, chapitres 15 à 19, p. 47-50")]
SOURCES = sources("chapitres 15 et 16")
RELECTEUR = '''- **À vérifier en priorité** : le grand lavage du vendredi. Le livre écrit « obligatoire » (وَاجِب). Beaucoup de savants malikites l'expliquent comme une sunna très recommandée. La leçon enseigne le livre, puis signale l'autre avis.
- Le livre dit que la jeune femme ne sort pas pour cette prière. La leçon ne le dit pas : faut-il en parler ? Il parle aussi de l'esclave : la leçon ne le dit pas.
- « Ils font alors la prière de midi » et « sa prière compte » (la femme qui vient) : la seconde vient du livre, la première est une conséquence.
- Le livre dit que cette prière demande une ville, un groupe et un discours, et que l'obligation vaut jusqu'à trois milles. La leçon dit « ou tout près ».
- « On ne discute pas avec son voisin », le téléphone, « un peu comme une fête » et « le travail attendra une heure » sont de nous.
- Les deux appels du vendredi : le livre raconte leur histoire, la leçon n'en parle pas.
- La prière du danger est résumée en quelques phrases.''' + REGLES
