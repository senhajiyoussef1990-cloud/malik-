# Leçon 35. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 35, "Se séparer, et protéger les enfants"
PLAN = ['Rappel', 'Le divorce', 'Des cas particuliers', "Le délai d'attente", 'Les enfants et les parents']
C2, C3 = "رِسَالَة, chapitre 32, p. %s. " + B, "رِسَالَة, chapitre 33, p. %s. " + B
T = [
*debut(35, "trente-cinquième", "Se séparer,<br>et protéger les enfants", "chapitres 32 et 33", [
 f"Parfois, un couple n'arrive plus à vivre ensemble. {DIEU}, a permis de se séparer, mais pas n'importe comment.",
 "Même quand on se sépare, on reste juste. Surtout avec les enfants."]),
rappel(35, "رِسَالَة, chapitre 32, p. 76-77", [
 ("Combien de témoins pour un mariage ?", "Deux", "Pour un mariage, combien de témoins faut-il ?", "Deux témoins."),
 ("Peut-on se marier pour un mois ?", "Non", "Peut-on se marier juste pour un mois ?", "Non, c'est interdit.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 32, p. 76", [
 mot(1, "الطَّلَاق", "at-talâq", "le divorce"), rep(3)], [
 "Deuxième partie. Le mot du jour est un mot sérieux.",
 ("C'est الطَّلَاق.", .7),
 "On ne le dit jamais pour rire, ni sous la colère.",
 ("Répète : الطَّلَاق.", 3.0)]),
tb(2, "Trois fois d'un coup", C2 % 80, [
 cit(0, "وَطَلَاقُ الثَّلَاثِ فِي كَلِمَةٍ وَاحِدَةٍ بِدْعَةٌ", "wa talâqou th-thalâthi fî kalimatin wâhidatin bid‘a", "« La répudiation triple prononcée en une seule formule est une innovation »")], [
 "Certains disent, dans la colère : je te divorce trois fois. C'est une faute.",
 "Et c'est grave, car dans l'école malikite, ces mots comptent quand même. Le couple ne peut plus se remarier, sauf si la femme épouse un autre homme, puis s'en sépare vraiment. D'autres savants disent que cela ne compte qu'une fois.",
 "Si cela t'arrive, ne décide rien seul. Va voir un imam, tout de suite."]),
tb(2, "La bonne manière", C2 % 80, [
 cit(1, "أَنْ يُطَلِّقَهَا فِي طُهْرٍ لَمْ يَقْرَبْهَا فِيهِ طَلْقَةً", "an youtalliqahâ fî touhrin lam yaqrabhâ fîhi talqa", "« une formule unique »… « durant laquelle il n'a pas eu de rapports sexuels avec elle »")], [
 "Il existe donc une bonne manière de faire. On la suit pas à pas.",
 "Le mari prononce le divorce une seule fois.",
 "Il le fait en dehors des règles de sa femme, et sans avoir eu de rapports avec elle depuis ses dernières règles.",
 "Puis on attend. Pendant ce temps, le mari peut changer d'avis, et le couple se retrouve."]),
tb(2, 'Le partage et le cadeau', "رِسَالَة, chapitre 32, p. 81. " + B, [
 pt(0, '« La femme répudiée avant la consommation du mariage a droit à la moitié de la dot »'),
 pt(1, '« Le mari répudiateur doit faire un don à la femme, mais cela reste facultatif. »')], [
 "Ils se séparent avant d'avoir vécu ensemble ? La femme garde la moitié du don du mariage.",
 'Et il est beau que le mari lui fasse un cadeau, pour se quitter avec respect.']),
tb(3, 'Un mari malade, ou disparu', "رِسَالَة, chapitre 32, p. 81-82. " + B, [
 pt(0, "« on laisse un délai d'un an »"),
 pt(1, '« un délai de quatre années, à compter du jour où la femme a signalé officiellement la disparition »')], [
 'Troisième partie : des cas particuliers. Le mari ne peut pas avoir de rapports ? On lui laisse un an pour se soigner. Ensuite, la femme peut demander la séparation.',
 'Le mari a disparu ? On le cherche pendant quatre ans. Puis elle fait le deuil, et elle peut se remarier.',
 "Aujourd'hui, c'est un juge qui s'en occupe."]),
tb(3, 'Des paroles à ne jamais dire', "رِسَالَة, chapitre 32, p. 82-83. " + B, [
 pt(1, "Jurer de s'éloigner « pendant plus de quatre mois »"),
 pt(2, '« il jeûnera deux mois consécutifs » ou « il nourrira soixante pauvres »'),
 pt(3, '« La séparation des époux … rend le mariage à jamais impossible entre eux. »')], [
 'Un mari ne joue pas avec sa femme.',
 "S'il jure de ne plus l'approcher, il a quatre mois pour revenir vers elle. Sinon, on les sépare.",
 "S'il lui dit : tu es pour moi comme ma mère, il doit réparer, avant de l'approcher de nouveau. Il jeûne deux mois de suite, ou il nourrit soixante pauvres.",
 "Et s'il l'accuse de l'avoir trompé, sans témoin, chacun jure devant le juge. Puis ils se séparent pour toujours."]),
tb(3, "La femme aussi peut partir", C2 % 83, [
 cit(1, "وَلِلْمَرْأَةِ أَنْ تَفْتَدِيَ مِنْ زَوْجِهَا", "wa li-l-mar’ati an taftadiya min zawjihâ", "« La femme peut racheter sa liberté »"),
 pt(3, "« si elle a été lésée », elle récupère ce qu'elle a donné")], [
 "Et si c'est la femme qui veut partir ?",
 "Elle le peut, en rendant par exemple le don du mariage.",
 "Mais si son mari lui faisait du mal, c'est différent.",
 "Elle récupère ce qu'elle a donné, et la séparation reste valable.",
 "Si tu vis de la violence, mets-toi à l'abri, et demande de l'aide. C'est ton droit."]),
tb(3, "Le même lait", C2 % 84, [
 cit(1, "فَإِنَّهُ يُحَرِّمُ وَإِنْ مَصَّةً وَاحِدَةً", "fa-innahou youharrimou wa in massatan wâhida", "« même s'il n'y a eu qu'une seule succion »"),
 pt(2, "Pendant les deux premières années")], [
 "Voici une autre règle, que l'on connaît peu : celle du lait.",
 "Une femme donne son lait au bébé d'une autre, même une seule fois. Ce bébé devient comme son enfant.",
 "Cela compte pendant les deux premières années.",
 "Plus tard, il ne pourra pas épouser les enfants de cette femme. Ils sont ses frères et sœurs de lait."]),
tb(4, "Attendre avant de se remarier", C3 % 84, [
 mot(1, "العِدَّة", "al-‘idda", "le délai d'attente"), rep(3)], [
 "Quatrième partie. Après la séparation, la femme attend un certain temps avant de se remarier.",
 ("Ce délai s'appelle العِدَّة.", .7),
 "Ainsi, on sait si elle attend un enfant. Et chacun a le temps de réfléchir.",
 ("Répète : العِدَّة.", 3.0)]),
tb(4, "Combien de temps ?", C3 % 84, [
 pt(0, "Après un divorce : environ trois cycles, ou trois mois"),
 pt(2, "Enceinte : jusqu'à la naissance"),
 cit(3, "أَرْبَعَةُ أَشْهُرٍ وَعَشْرٌ", "arba‘atou ach-hourin wa ‘achr", "Après un décès : « quatre mois et dix jours »")], [
 "Après un divorce, c'est à peu près trois cycles.",
 "Celle qui n'a plus ses règles attend trois mois.",
 "Celle qui est enceinte attend la naissance du bébé.",
 "Et celle dont le mari est mort attend quatre mois et dix jours. Pendant ce deuil, elle ne se maquille pas, et elle ne met ni bijoux, ni parfum."]),
tb(4, "Elle garde un toit", C3 % 85, [
 cit(1, "وَالسُّكْنَى لِكُلِّ مُطَلَّقَةٍ مَدْخُولٍ بِهَا", "wa s-souknâ li-koulli moutallaqatin madkhoûlin bihâ", "« Toute femme répudiée, le mariage ayant été consommé, a droit au logement »")], [
 "Pendant ce délai, la femme n'est pas mise à la rue.",
 "Elle garde son logement.",
 "Si elle est enceinte, le mari paie aussi de quoi vivre, jusqu'à la naissance."]),
tb(5, "Avec qui vivent les enfants ?", C3 % 86, [
 cit(1, "وَالحَضَانَةُ لِلْأُمِّ بَعْدَ الطَّلَاقِ", "wa l-hadânatou li-l-oummi ba‘da t-talâq", "« Le droit de garde »… « appartient à la mère »"),
 pt(2, "Ensuite : la grand-mère, puis la tante maternelle")], [
 "Cinquième partie. Et les enfants ?",
 "Après la séparation, c'est d'abord la mère qui les garde.",
 "Si elle n'est plus là, ou si elle se remarie, c'est la grand-mère, puis la sœur de la mère.",
 "Aujourd'hui, un juge décide selon le bien de l'enfant. On suit sa décision."]),
tb(5, "Qui paie pour qui ?", C3 % 86, [
 cit(1, "وَعَلَى أَبَوَيْهِ الفَقِيرَيْنِ", "wa ‘alâ abawayhi l-faqîrayn", "« à l'égard de ses père et mère pauvres »"),
 pt(0, "Ses enfants, jusqu'à ce qu'ils soient grands")], [
 "Le père paie pour ses enfants, même s'ils ne vivent pas avec lui. Pour un garçon, jusqu'à ce qu'il soit grand. Pour une fille, jusqu'à son mariage.",
 "Et toi, quand tu seras grand, si tes parents sont pauvres, tu devras les aider à ton tour.",
 "Ce n'est pas un cadeau. C'est un devoir."]),
*fin(35, 5, "رِسَالَة, chapitres 32 et 33, p. 80-86", [
 ("Combien de fois prononce-t-on le divorce ?", "Une seule fois", "Dans la bonne manière, combien de fois prononce-t-on le divorce ?", "Une seule fois."),
 ("Après un décès, combien de temps attendre ?", "Quatre mois et dix jours", "Une femme a perdu son mari. Combien de temps attend-elle ?", "Quatre mois et dix jours."),
 ("Après une séparation, qui garde les enfants ?", "D'abord la mère", "Après une séparation, qui garde les enfants ?", "D'abord la mère.")],
 [("Ne jamais parler sous la colère", "Cette semaine, quand la colère monte, tais-toi un moment avant de parler."),
  ("Rendre service à ses parents", "Et rends un service à tes parents, ou à une personne âgée.")],
 ("Chapitre 34 : vendre et acheter avec honnêteté", "Dans la leçon trente-six, nous irons au marché, pour apprendre à vendre et à acheter avec honnêteté."), "رِسَالَة, chapitres 33 et 34, p. 84-95")]
SOURCES = sources("chapitres 32 et 33", ["وَلَا تُخْطَبُ المَرْأَةُ فِي عِدَّتِهَا", "وَعِدَّةُ الحَامِلِ فِي وَفَاةٍ أَوْ طَلَاقٍ وَضْعُ حَمْلِهَا"])
RELECTEUR = '''- **À vérifier en priorité** : le divorce prononcé trois fois d'un coup. Le livre dit que c'est une innovation, mais qu'il compte. La leçon le dit, et signale que d'autres savants le comptent pour un seul.
- Un vrai divorce se fait aussi devant la loi. La leçon renvoie au juge pour les enfants, et à un imam pour le reste. Est-ce assez clair ?
- La violence : « mets-toi à l'abri, et demande de l'aide » est de nous.
- Résumés en une phrase chacun : le serment de ne plus approcher sa femme (îlâ’), le zihâr, l'accusation entre époux (li‘ân, sans parler de sa peine), la disparition du mari. Non repris : les règles des esclaves, et le délai des filles trop jeunes.
- « C'est un juge qui s'en occupe » et « pour se soigner » sont de nous.
- Le délai pour reprendre sa femme : le livre dit jusqu'au début des troisièmes règles.
- « Jamais pour rire, ni sous la colère », « chacun a le temps de réfléchir » et « un juge décide » sont de nous.''' + REGLES
