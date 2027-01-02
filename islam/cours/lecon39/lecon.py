# Leçon 39. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 39, "Partager un héritage"
PLAN = ['Rappel', 'Qui hérite ?', 'Le mari et la femme', 'Les parents et les enfants', 'Un exemple']
C = "رِسَالَة, chapitre 39, p. %s. " + B
T = [
*debut(39, "trente-neuvième", "Partager un héritage", "chapitre 39", [
 f"Beaucoup de familles se disputent pour un héritage. {DIEU}, a donc fixé Lui-même la part de chacun, dans le Coran.",
 "Nous allons voir les parts les plus simples. Pour un vrai partage, on va toujours voir un spécialiste."]),
rappel(39, "رِسَالَة, chapitre 38, p. 110-115", [
 ("Qui doit prouver ?", "Celui qui accuse", "Quelqu'un accuse une personne. Qui doit apporter la preuve ?", "Celui qui accuse."),
 ("Les dettes ou l'héritage d'abord ?", "Les dettes", "Après une mort, que règle-t-on d'abord : les dettes, ou l'héritage ?", "Les dettes.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 39, p. 115", [
 mot(1, "المِيرَاث", "al-mîrâth", "l'héritage"), rep(3)], [
 "Deuxième partie. Le mot du jour.",
 ("C'est المِيرَاث.", .7),
 "C'est ce que la personne laisse, après avoir payé l'enterrement, les dettes, et le testament.",
 ("Répète : المِيرَاث.", 3.0)]),
tb(2, "Ceux qui héritent", C % 115, [
 pt(0, "Hommes : le fils, le petit-fils, le père, le grand-père, le frère, l'oncle, le mari…"),
 pt(1, "Femmes : la fille, la fille du fils, la mère, la grand-mère, la sœur, l'épouse")], [
 "Du côté des hommes, il y a par exemple le fils, le père, le frère, et le mari.",
 "Du côté des femmes, il y a la fille, la mère, la grand-mère, la sœur, et l'épouse.",
 "Tout le monde n'hérite pas en même temps. Quand il y a un fils, par exemple, les frères du mort n'ont rien.",
 "La règle générale : le plus proche passe avant le plus éloigné."]),
tb(3, "La part du mari", C % 115, [
 lig(1, "النِّصْفُ", "an-nisf", "La moitié", "si sa femme n'a pas laissé d'enfant"),
 lig(2, "الرُّبُعُ", "ar-roubou‘", "Le quart", "si elle a laissé un enfant")], [
 "Troisième partie. Une femme meurt. Que reçoit son mari ?",
 "Si elle n'a pas d'enfant, il reçoit la moitié.",
 "Si elle a un enfant, même d'un autre mariage, il reçoit le quart."]),
tb(3, "La part de la femme", C % 115, [
 lig(1, "الرُّبُعُ", "ar-roubou‘", "Le quart", "si son mari n'a pas laissé d'enfant"),
 lig(2, "الثُّمُنُ", "ath-thoumoun", "Le huitième", "s'il a laissé un enfant")], [
 "Un homme meurt. Que reçoit sa femme ?",
 "S'il n'a pas d'enfant, elle reçoit le quart.",
 "S'il a un enfant, elle reçoit le huitième.",
 "Et son propre argent, à elle, n'entre pas dans le partage. Il reste à elle."]),
tb(4, "La part des parents", C % "115-116", [
 lig(0, "السُّدُسُ", "as-soudous", "Le sixième chacun", "si le mort a laissé un fils"),
 lig(1, "الثُّلُثُ", "ath-thoulouth", "Le tiers pour la mère", "s'il n'a ni enfant, ni plusieurs frères et sœurs")], [
 "Quatrième partie. Un homme meurt avant ses parents, et il laisse un fils. Son père et sa mère reçoivent chacun un sixième.",
 "S'il n'a pas d'enfant, ni plusieurs frères et sœurs, sa mère reçoit en général un tiers.",
 "Et son père prend ce qui reste."]),
tb(4, "La part des enfants", C % 116, [
 cit(1, "فَلِلذَّكَرِ مِثْلُ حَظِّ الأُنْثَيَيْنِ", "fa-li-dh-dhakari mithlou hazzi l-ounthayayn", "« la part du fils est égale à celle de deux filles »"),
 pt(3, "Une fille seule : la moitié. Deux filles ou plus : les deux tiers")], [
 "Les enfants prennent ce qui reste, après les parents et l'époux.",
 "Quand il y a des fils et des filles, un fils reçoit autant que deux filles.",
 "Tu te demandes pourquoi ? Rappelle-toi : le mari paie le don du mariage, le logement et la nourriture. La femme garde tout pour elle.",
 "S'il n'y a qu'une fille, sans fils, elle reçoit la moitié. Deux filles ou plus se partagent les deux tiers."]),
tb(4, 'Les frères, les sœurs, les grands-parents', "رِسَالَة, chapitre 39, p. 117-119. " + B, [
 pt(0, 'Une sœur seule : la moitié. Deux ou plus : les deux tiers'),
 pt(1, 'Frère ou sœur par la mère : un sixième ; plusieurs : un tiers'),
 pt(2, 'La grand-mère : un sixième')], [
 "Et les frères et sœurs ? Ils héritent seulement si le mort n'a laissé ni père, ni fils. Une sœur seule reçoit la moitié. Deux sœurs ou plus, les deux tiers.",
 "Ceux qui ont la même mère, mais pas le même père, reçoivent un sixième chacun. S'ils sont plusieurs, ils se partagent un tiers.",
 "La grand-mère reçoit un sixième, si la mère n'est plus là. Le grand-père remplace souvent le père."]),
tb(5, "Un exemple", "Calcul de la leçon, d'après la رِسَالَة, chapitre 39, p. 115-116", [
 pt(0, "Un homme laisse 24 000 euros, sa femme, un fils et une fille"),
 pt(1, "La femme : un huitième, 3 000 euros"), pt(2, "Le fils : 14 000 euros"), pt(3, "La fille : 7 000 euros")], [
 "Cinquième partie. Faisons un calcul ensemble. Un homme laisse vingt-quatre mille euros, sa femme, un fils et une fille.",
 "Sa femme reçoit un huitième : trois mille euros. Il reste vingt et un mille euros.",
 "On fait trois parts de sept mille. Le fils en prend deux : quatorze mille.",
 "La fille en prend une : sept mille."]),
tb(5, "Et s'il n'y a pas assez ?", "رِسَالَة, chapitre 39, p. 120. " + B, [
 pt(1, '« la diminution est supportée par tous »')], [
 "Parfois, on additionne toutes les parts, et l'on trouve plus que ce qu'il y a.",
 "Alors, on baisse un peu la part de chacun. Personne n'est oublié."]),
tb(5, "Des cas particuliers", C % "117-118", [
 cit(1, "وَلَا يَرِثُ المُسْلِمُ الكَافِرَ وَلَا الكَافِرُ المُسْلِمَ", "wa lâ yarithou l-mouslimou l-kâfira wa la l-kâfirou l-mouslim", "Entre un musulman et un non-musulman : pas d'héritage"),
 pt(3, "Celui qui a tué n'hérite pas")], [
 "Deux cas à connaître, surtout si tu es converti.",
 "Dans l'école malikite, on n'hérite pas entre un musulman et un non-musulman. Mais une personne peut faire un don, ou un testament.",
 "D'autres savants ont permis à un converti d'hériter de ses parents. Avant de décider, parle avec un imam, et avec un notaire.",
 "Et celui qui a tué quelqu'un exprès n'hérite pas de lui."]),
*fin(39, 5, "رِسَالَة, chapitre 39, p. 115-118", [
 ("La femme, si le mari a un enfant ?", "Un huitième", "Un homme meurt, et il a un enfant. Quelle est la part de sa femme ?", "Un huitième."),
 ("Une fille seule, sans fils ?", "La moitié", "Il n'y a qu'une fille, sans fils. Quelle est sa part ?", "La moitié."),
 ("Qui fait un vrai partage ?", "Un spécialiste", "Pour un vrai partage, qui va-t-on voir ?", "Un spécialiste.")],
 [("Refaire le calcul avec 48 000 euros", "Refais le même calcul avec quarante-huit mille euros. La femme reçoit six mille euros."),
  ("Noter les adresses d'un imam et d'un notaire", "Et note l'adresse d'un imam, et celle d'un notaire.")],
 ("Chapitre 40 : surveiller sa langue, et respecter les autres", "Dans la leçon quarante, nous parlerons de la langue, du respect, et de la famille."), "رِسَالَة, chapitres 39 et 40, p. 115-127")]
SOURCES = sources("chapitre 39", ["وَهَكَذَا يَكُونُ الأَقْرَبُ أَوْلَى", "وَلَا مِيرَاثَ لِلْإِخْوَةِ وَالأَخَوَاتِ مَعَ الأَبِ وَلَا مَعَ الوَلَدِ الذَّكَرِ"])
RELECTEUR = '''- **À vérifier en priorité** : le calcul. 24 000 euros : la femme 1/8 = 3 000 ; reste 21 000 ; le fils 14 000, la fille 7 000.
- **Le converti** : le livre dit qu'un musulman et un non-musulman n'héritent pas l'un de l'autre. La leçon le dit, puis signale que d'autres savants ont permis au converti d'hériter de ses parents. À valider, car la question est très fréquente.
- « Rappelle-toi : le mari paie… » est une explication courante, pas une phrase de ce chapitre.
- La part des parents : la leçon simplifie. Le livre donne deux cas spéciaux (époux et deux parents), et la réduction des parts (‘awl).
- Non repris : le grand-père avec les frères, les sœurs, les petites-filles, les frères par la mère, l'affranchissement, et le divorce pendant une maladie.
- La loi du pays fixe ses propres règles : la leçon renvoie au notaire.''' + REGLES
