# Leçon 40. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 40, "Ma langue, ma famille et les autres"
PLAN = ['Rappel', 'Surveiller sa langue', 'Ses parents', 'Les croyants entre eux', 'Quatre phrases à retenir']
C = "رِسَالَة, chapitre 40, p. %s. " + B
T = debut(40, "quarantième", "Ma langue, ma famille<br>et les autres", "chapitre 40", [
 f"Prier et jeûner, c'est important. Mais {DIEU}, regarde aussi comment tu parles, et comment tu traites les gens.",
 "Cette leçon est l'une des plus utiles pour la vie de tous les jours."]) + [
rappel(40, "رِسَالَة, chapitres 38 et 39, p. 112-115", [
 ("Peut-on faire du mal à son voisin ?", "Non", "Peut-on faire du mal à son voisin ?", "Non. On ne fait de mal à personne."),
 ("La femme, si le mari a un enfant ?", "Un neuvième", "Un homme meurt, et il a un enfant. Quelle est la part de sa femme ?", "Un huitième.")]),
tb(2, "Garder sa langue", C % 123, [
 cit(1, "صَوْنُ اللِّسَانِ عَنِ الكَذِبِ وَالزُّورِ<br>وَالفَحْشَاءِ وَالغِيبَةِ وَالنَّمِيمَةِ", "sawnou l-lisâni ‘ani l-kadhibi wa z-zoûri wa l-fahchâ’i wa l-ghîbati wa n-namîma", "« garder sa langue du mensonge, des propos obscènes, de la médisance et de la délation »")], [
 "Deuxième partie. Ta langue est petite, mais elle peut faire très mal.",
 "On la garde donc du mensonge, des gros mots, et des paroles qui blessent.",
 "Et attention, c'est une obligation, pas un simple conseil."]),
tb(2, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 40, p. 123", [
 lig(1, "الغِيبَة", "al-ghîba", "Dire du mal d'un absent", "même si c'est vrai"),
 lig(2, "النَّمِيمَة", "an-namîma", "Répéter pour fâcher", "de l'un à l'autre"), rep(3)], [
 "Deux fautes sont très courantes.",
 ("La première : dire du mal de quelqu'un qui n'est pas là, même si c'est vrai. C'est الغِيبَة.", .7),
 ("La seconde : répéter les paroles de l'un à l'autre, pour les fâcher. C'est النَّمِيمَة.", .7),
 ("Répète : الغِيبَة.", 3.0), ("النَّمِيمَة.", 3.0)]),
tb(2, "Quand a-t-on le droit d'en parler ?", C % 126, [
 pt(0, "« quand on est consulté en vue d'un mariage »"), pt(2, "Devant un juge")], [
 "Il y a des exceptions. Ton ami veut se marier, et il te demande ce que tu sais sur la personne. Tu lui dis la vérité, sans exagérer.",
 "Ce n'est pas de la méchanceté, c'est un conseil.",
 "C'est pareil devant un juge, ou pour protéger quelqu'un d'un danger."]),
tb(3, "Être bon avec ses parents", C % 125, [
 cit(1, "فَلْيَقُلْ لَهُمَا قَوْلًا لَيِّنًا<br>وَلْيُعَاشِرْهُمَا بِالمَعْرُوفِ", "fa-l-yaqoul lahoumâ qawlan layyinan wa l-you‘âchirhoumâ bi-l-ma‘roûf", "« leur parler avec douceur, vivre avec eux en faisant le bien »")], [
 "Troisième partie. Être bon avec ses parents est une obligation.",
 "On leur parle avec douceur, et on vit avec eux en faisant le bien.",
 "Même si tes parents ne sont pas musulmans. Même s'ils font des erreurs.",
 "Si tu es converti, retiens bien cela : ta famille doit voir que tu es devenu meilleur avec elle."]),
tb(3, "Une seule limite", C % 125, [
 cit(0, "وَلَا يُطِعْهُمَا فِي مَعْصِيَةٍ", "wa lâ youti‘houmâ fî ma‘siya", "« ne leur point obéir s'ils lui commandent de faire quelque chose qui soit un péché »")], [
 "Une seule limite : si on te demande une chose interdite par Dieu, tu ne la fais pas.",
 "Mais tu refuses avec politesse, et tu restes gentil.",
 "On garde aussi le lien avec le reste de la famille : un appel, une visite, un service."]),
tb(4, "Ce que l'on doit à l'autre", C % 125, [
 pt(0, "Le saluer"), pt(1, "Le visiter, s'il est malade"), pt(2, "Lui répondre, s'il éternue"), pt(3, "Aller à son enterrement"), pt(4, "Le respecter, même s'il n'est pas là")], [
 "Quatrième partie. Quand tu rencontres un autre musulman, tu le salues.",
 "Quand il est malade, tu lui rends visite.",
 "Quand il éternue, et qu'il remercie Dieu, tu lui réponds : que Dieu te fasse miséricorde.",
 "Quand il meurt, tu vas à son enterrement.",
 "Et quand il est absent, tu protèges son honneur."]),
tb(4, "Trois jours, pas plus", C % 125, [
 cit(1, "وَلَا يَهْجُرُ أَخَاهُ فَوْقَ ثَلَاثِ لَيَالٍ", "wa lâ yahjourou akhâhou fawqa thalâthi layâl", "« ne point se bouder plus de trois jours pleins »")], [
 "On s'est disputé. Cela arrive.",
 "Mais on ne reste pas fâché plus de trois jours.",
 "Le premier qui dit bonjour met fin à la dispute. Sois celui-là."]),
tb(5, "Quatre phrases du Prophète", C % 126, [
 cit(1, "فَلْيَقُلْ خَيْرًا أَوْ لِيَصْمُتْ", "fa-l-yaqoul khayran aw li-yasmout", "« qu'il tienne de bons propos ou qu'il se taise »"),
 cit(2, "تَرْكُهُ مَا لَا يَعْنِيهِ", "tarkouhou mâ lâ ya‘nîh", "« il s'abstient de s'occuper de ce qui ne le concerne point »")], [
 "Cinquième partie. Tout le bon comportement tient dans quatre phrases du Prophète.",
 "Un : celui qui croit en Dieu et au dernier Jour dit du bien, ou se tait.",
 "Deux : un bon musulman ne se mêle pas de ce qui ne le regarde pas."]),
tb(5, "Les deux autres", C % 126, [
 cit(0, "لَا تَغْضَبْ", "lâ taghdab", "« Ne te mets pas en colère »"),
 cit(3, "المُؤْمِنُ يُحِبُّ لِأَخِيهِ المُؤْمِنِ<br>مَا يُحِبُّ لِنَفْسِهِ", "al-mou’minou youhibbou li-akhîhi l-mou’mini mâ youhibbou li-nafsih", "« souhaiter pour son frère musulman ce qu'il souhaite pour lui-même »")], [
 ("Trois : لَا تَغْضَبْ.", .8),
 "Ne te mets pas en colère.",
 ("Répète : لَا تَغْضَبْ.", 3.0),
 "Et quatre : tu souhaites aux autres ce que tu souhaites pour toi."]),
] + fin(40, 5, "رِسَالَة, chapitre 40, p. 123-126", [
 ("Dire du mal d'un absent, si c'est vrai ?", "C'est interdit", "Peut-on dire du mal d'un absent, si c'est vrai ?", "Non, c'est interdit aussi."),
 ("Combien de jours peut-on rester fâché ?", "Trois au plus", "Combien de jours peut-on rester fâché ?", "Trois jours, pas plus."),
 ("Mes parents ne sont pas musulmans : je fais quoi ?", "Je suis bon avec eux", "Mes parents ne sont pas musulmans. Comment dois-je être avec eux ?", "Bon, et doux.")],
 [("Une journée sans parler mal de quelqu'un", "Choisis une journée, et ne dis du mal de personne."),
  ("Appeler quelqu'un avec qui l'on est fâché", "Et si tu es fâché avec quelqu'un, envoie-lui un message aujourd'hui.")],
 ("Chapitre 40, suite : le permis, l'interdit et le pardon", "Dans la leçon quarante et un, nous parlerons du permis, de l'interdit, et du pardon."), "رِسَالَة, chapitre 40, p. 120-127")
SOURCES = sources("chapitre 40", ["وَمِنَ الفَرَائِضِ بِرُّ الوَالِدَيْنِ وَإِنْ كَانَا فَاسِقَيْنِ", "وَيَعُودُهُ إِذَا مَرِضَ وَيُشَمِّتُهُ إِذَا عَطَسَ"])
RELECTEUR = '''- **À vérifier en priorité** : « même si c'est vrai » pour la ghîba n'est pas dans ce chapitre. C'est une explication connue, tirée d'un hadith.
- Les exceptions : le livre cite aussi celui qui innove en religion, ou qui pèche en public. La leçon ne cite que le mariage et le témoin. « Protéger quelqu'un d'un danger » est de nous.
- Rompre avec quelqu'un : le livre le permet avec celui qui innove ou pèche en public. La leçon n'en parle pas.
- « Ta famille doit voir que tu es devenu meilleur », « sois celui-là », « un appel, une visite, un service » sont de nous.
- Le début du chapitre résume les leçons passées (ce qui est obligatoire, recommandé ou en plus). La leçon ne le reprend pas.''' + REGLES
