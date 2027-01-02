# Leçon 41. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 41, "Ma famille, les autres et le pardon"
PLAN = ['Rappel', 'Ses parents', 'Les croyants entre eux', 'Quatre phrases à retenir', 'Revenir vers Dieu']
C = "رِسَالَة, chapitre 40, p. %s. " + B
T = [
*debut(41, "quarante et unième", "Ma famille, les autres<br>et le pardon", "chapitre 40", [
 f"Prier et jeûner, c'est important. Mais {DIEU}, regarde aussi comment tu traites les gens.",
 "Aujourd'hui : tes parents, les autres, et le chemin du retour quand on a fauté."]),
rappel(41, "رِسَالَة, chapitre 40, p. 123-125", [
 ("Un seul verre d'alcool ?", "Interdit aussi", "Un seul verre d'alcool, est-ce permis ?", "Non, c'est interdit aussi."),
 ("Une chose douteuse : que fait-on ?", "On la laisse", "Tu as un doute sur une chose. Que fais-tu ?", "Je la laisse.")]),
tb(2, "Être bon avec ses parents", C % 125, [
 cit(1, "فَلْيَقُلْ لَهُمَا قَوْلًا لَيِّنًا<br>وَلْيُعَاشِرْهُمَا بِالمَعْرُوفِ", "fa-l-yaqoul lahoumâ qawlan layyinan wa l-you‘âchirhoumâ bi-l-ma‘roûf", "« leur parler avec douceur, vivre avec eux en faisant le bien »")], [
 "Deuxième partie. Être bon avec ses parents est une obligation.",
 "On leur parle avec douceur, et on vit avec eux en faisant le bien.",
 "Même si tes parents ne sont pas musulmans. Même s'ils font des erreurs.",
 "Si tu es converti, retiens bien cela : ta famille doit voir que tu es devenu meilleur avec elle."]),
tb(2, "Une seule limite", C % 125, [
 cit(0, "وَلَا يُطِعْهُمَا فِي مَعْصِيَةٍ", "wa lâ youti‘houmâ fî ma‘siya", "« ne leur point obéir s'ils lui commandent de faire quelque chose qui soit un péché »")], [
 "Une seule limite : si on te demande une chose interdite par Dieu, tu ne la fais pas.",
 "Mais tu refuses avec politesse, et tu restes gentil.",
 "On garde aussi le lien avec le reste de la famille : un appel, une visite, un service."]),
tb(3, "Ce que l'on doit à l'autre", C % 125, [
 pt(0, "Le saluer"), pt(1, "Le visiter, s'il est malade"), pt(2, "Lui répondre, s'il éternue"), pt(3, "Aller à son enterrement"), pt(4, "Le respecter, même s'il n'est pas là")], [
 "Troisième partie. Quand tu rencontres un autre musulman, tu le salues.",
 "Quand il est malade, tu lui rends visite.",
 "Quand il éternue, et qu'il remercie Dieu, tu lui réponds : que Dieu te fasse miséricorde.",
 "Quand il meurt, tu vas à son enterrement.",
 "Et quand il est absent, tu protèges son honneur."]),
tb(3, "Trois jours, pas plus", C % 125, [
 cit(1, "وَلَا يَهْجُرُ أَخَاهُ فَوْقَ ثَلَاثِ لَيَالٍ", "wa lâ yahjourou akhâhou fawqa thalâthi layâl", "« ne point se bouder plus de trois jours pleins »")], [
 "On s'est disputé. Cela arrive.",
 "Mais on ne reste pas fâché plus de trois jours.",
 "Le premier qui dit bonjour met fin à la dispute. Sois celui-là."]),
tb(3, "Quand a-t-on le droit d'en parler ?", C % 126, [
 pt(0, "« quand on est consulté en vue d'un mariage »"), pt(2, "Devant un juge")], [
 "On ne dit pas de mal d'un absent. Mais il y a des exceptions. Ton ami veut se marier, et il te demande ce que tu sais sur la personne. Tu lui dis la vérité, sans exagérer.",
 "Ce n'est pas de la méchanceté, c'est un conseil.",
 "C'est pareil devant un juge, ou pour protéger quelqu'un d'un danger."]),
tb(3, 'Pardonner', "رِسَالَة, chapitre 40, p. 126. " + B, [
 pt(1, '« pardonner à qui vous a fait tort, de donner à qui vous a privé »')], [
 'Le plus beau caractère, le voici.',
 "Tu pardonnes à celui qui t'a fait du tort. Tu donnes à celui qui t'a privé. Et tu vas vers celui qui s'est éloigné de toi."]),
tb(4, "Quatre phrases du Prophète", C % 126, [
 cit(1, "فَلْيَقُلْ خَيْرًا أَوْ لِيَصْمُتْ", "fa-l-yaqoul khayran aw li-yasmout", "« qu'il tienne de bons propos ou qu'il se taise »"),
 cit(2, "تَرْكُهُ مَا لَا يَعْنِيهِ", "tarkouhou mâ lâ ya‘nîh", "« il s'abstient de s'occuper de ce qui ne le concerne point »")], [
 "Quatrième partie. Tout le bon comportement tient dans quatre phrases du Prophète.",
 "Un : celui qui croit en Dieu et au dernier Jour dit du bien, ou se tait.",
 "Deux : un bon musulman ne se mêle pas de ce qui ne le regarde pas."]),
tb(4, "Les deux autres", C % 126, [
 cit(0, "لَا تَغْضَبْ", "lâ taghdab", "« Ne te mets pas en colère »"),
 cit(3, "المُؤْمِنُ يُحِبُّ لِأَخِيهِ المُؤْمِنِ<br>مَا يُحِبُّ لِنَفْسِهِ", "al-mou’minou youhibbou li-akhîhi l-mou’mini mâ youhibbou li-nafsih", "« souhaiter pour son frère musulman ce qu'il souhaite pour lui-même »")], [
 ("Trois : لَا تَغْضَبْ.", .8),
 "Ne te mets pas en colère.",
 ("Répète : لَا تَغْضَبْ.", 3.0),
 "Et quatre : tu souhaites aux autres ce que tu souhaites pour toi."]),
tb(4, "Ce que l'on écoute", "رِسَالَة, chapitre 40, p. 126. " + B, [
 pt(0, "« ni d'écouter la musique et le chant profanes »"),
 pt(2, "« qu'avec une grave componction »")], [
 "On fait aussi attention à ce que l'on écoute : pas de mensonges, pas de paroles sales, et pas de musique ni de chansons.",
 'Il existe un autre avis : certains savants en permettent une partie. Parle avec un imam.',
 'Et le Coran ne se récite pas comme une chanson. On le récite avec calme et respect.']),
tb(4, 'Appeler au bien', "رِسَالَة, chapitre 40, p. 126. " + B, [
 pt(1, "« Si on n'est pas en mesure de le faire par les actes, on le fera par la parole, si on ne peut le faire par la parole, on le fera par le cœur. »")], [
 "Tu vois quelque chose de mal ? Celui qui a l'autorité, comme un chef ou un juge, l'arrête.",
 "Les autres en parlent avec douceur. Et si l'on ne peut pas parler, on n'est pas d'accord dans son cœur."]),
tb(5, "Pour qui le fais-tu ?", C % 126, [
 cit(1, "وَالرِّيَاءُ الشِّرْكُ الأَصْغَرُ", "wa r-riyâ’ou ch-chirkou l-asghar", "« rechercher, dans toute parole ou acte pieux, l'agrément de Dieu »")], [
 "Cinquième partie. Tu fais une bonne action. Pour qui ?",
 "Si c'est pour que les gens t'admirent, elle perd sa valeur.",
 "On la fait pour Dieu. Et parfois, on la cache un peu, pour garder son cœur propre."]),
tb(5, "Revenir vers Dieu", C % "126-127", [
 mot(1, "التَّوْبَة", "at-tawba", "le repentir"), rep(3)], [
 "Tout le monde fait des erreurs. Le chemin du retour a un nom.",
 ("C'est التَّوْبَة.", .7),
 "C'est revenir vers Dieu, après une faute. Et c'est une obligation, pour chaque faute.",
 ("Répète : التَّوْبَة.", 3.0)]),
tb(5, "Comment faire ?", C % "126-127", [
 pt(0, "Arrêter"), pt(1, "« réparer ses torts »"), pt(2, "« ne plus pécher »")], [
 "Un : tu arrêtes la faute, tout de suite.",
 "Deux : si tu as fait du tort à quelqu'un, tu répares. Tu rends l'objet, ou tu demandes pardon.",
 "Trois : tu décides vraiment de ne plus recommencer.",
 "Et tu demandes pardon à Dieu. Si tu retombes, tu reviens encore."]),
tb(5, 'Rattraper ce qui manque', "رِسَالَة, chapitre 40, p. 127. " + B, [
 pt(0, "« Quant aux prescriptions d'obligation divine qu'il a omises, il devra les exécuter sur-le-champ »")], [
 'Il te manque des prières, ou des jours de jeûne ? Tu les rattrapes dès maintenant, et tu demandes à Dieu de les accepter.']),
tb(5, "Ne perds jamais espoir", C % 127, [
 cit(0, "وَلَا يَيْأَسْ مِنْ رَحْمَةِ اللَّهِ", "wa lâ yay’as min rahmati Llâh", "« Qu'il ne désespère point de la miséricorde de Dieu »")], [
 "Retiens surtout ceci : ne perds jamais espoir en la miséricorde de Dieu.",
 "Ta faute n'est jamais plus grande que Son pardon."]),
*fin(41, 5, "رِسَالَة, chapitre 40, p. 125-127", [
 ("Mes parents ne sont pas musulmans : je fais quoi ?", "Je suis bon avec eux", "Mes parents ne sont pas musulmans. Comment dois-je être avec eux ?", "Bon, et doux."),
 ("Combien de jours peut-on rester fâché ?", "Trois au plus", "Combien de jours peut-on rester fâché ?", "Trois jours, pas plus."),
 ("Le repentir, en arabe ?", "التَّوْبَة", "Comment s'appelle le repentir, en arabe ?", "C'est التَّوْبَة.")],
 [("Appeler quelqu'un avec qui l'on est fâché", "Si tu es fâché avec quelqu'un, envoie-lui un message aujourd'hui."),
  ("Réparer une faute, même petite", "Et répare une faute, même toute petite.")],
 ("Chapitre 41 : la propreté du corps et les habits", "Dans la leçon quarante-deux, nous parlerons de la propreté du corps, et des habits."), "رِسَالَة, chapitres 40 et 41, p. 125-129")]
SOURCES = sources("chapitre 40", ["وَالتَّوْبَةُ فَرِيضَةٌ مِنْ كُلِّ ذَنْبٍ مِنْ غَيْرِ إِصْرَارٍ", "وَمِنَ الفَرَائِضِ بِرُّ الوَالِدَيْنِ وَإِنْ كَانَا فَاسِقَيْنِ", "وَيَعُودُهُ إِذَا مَرِضَ وَيُشَمِّتُهُ إِذَا عَطَسَ"])
RELECTEUR = '''- **À vérifier en priorité** : la musique. Le livre (p. 126) interdit d'écouter la musique et le chant profanes. La leçon le dit, et signale qu'il existe un autre avis (ajouté par nous).
- Rompre avec quelqu'un : le livre le permet avec celui qui innove ou pèche en public. La leçon n'en parle pas.
- « On la cache un peu » et « ta faute n'est jamais plus grande que Son pardon » sont de nous.''' + REGLES
