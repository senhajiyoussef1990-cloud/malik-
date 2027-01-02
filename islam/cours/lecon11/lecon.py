# Leçon 11. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 11, "L'appel à la prière"
PLAN = ["Rappel", "Qui appelle, et quand ?", "Les phrases", "Écouter l'appel", "Le second appel"]
C9 = "رِسَالَة, chapitre 9, p. 32. " + B
TA, S1, S2, HS, HF, LA = "اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ", "أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ", "أَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللَّهِ", "حَيَّ عَلَى الصَّلَاةِ", "حَيَّ عَلَى الفَلَاحِ", "لَا إِلَٰهَ إِلَّا اللَّهُ"
KH, QA = "الصَّلَاةُ خَيْرٌ مِنَ النَّوْمِ", "قَدْ قَامَتِ الصَّلَاةُ"
T = debut(11, "onzième", "L'appel à la prière", "chapitre 9", [
 "Tu as peut-être déjà entendu une belle voix s'élever d'une mosquée. C'est l'appel à la prière.",
 "Aujourd'hui, tu vas comprendre chacune de ses phrases."]) + [
rappel(11, "رِسَالَة, chapitre 8, p. 31", [
 ("Comment s'appelle la prière de l'aube ?", "الصُّبْح", "Comment s'appelle la prière de l'aube ?", "C'est الصُّبْح."),
 ("Et celle du coucher du soleil ?", "المَغْرِب", "Et celle du coucher du soleil ?", "C'est المَغْرِب.")]),
dict(p=2, h="Le mot à retenir", g=[["minaret", 0]], e=[
 dict(t="mot", q=0, a="الأَذَان", f="l'appel à la prière"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 9", d=[
 ("Deuxième partie. Le mot de cette leçon est الأَذَان. C'est l'appel à la prière. Il annonce que l'heure de la prière est arrivée.", .8),
 ("Écoute, puis répète : الأَذَان.", 3.0), ("Encore une fois : الأَذَان.", 3.0)]),
dict(p=2, h="Qui le fait ?", e=[
 dict(t="cit", q=1, a="وَالأَذَانُ وَاجِبٌ فِي المَسَاجِدِ", f="Il a « un caractère obligatoire dans les mosquées et les réunions régulières et périodiques. »"),
 dict(t="pt", q=2, x="« L'homme qui prie seul et pour son compte personnel agira louablement » en le faisant")],
 s=C9, d=[
 ("Qui doit faire cet appel ?", 0.6),
 ("Dans les mosquées, il est obligatoire. Et aussi dans les groupes qui se retrouvent régulièrement pour prier.", 0.7),
 ("Et l'homme qui prie tout seul ? S'il le fait, c'est bien.", 0.9)]),
dict(p=2, h="Juste avant de prier", e=[
 dict(t="mot", q=0, a="الإِقَامَة", f="le second appel, juste avant la prière"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 9", d=[
 ("Il y a aussi un second appel, plus court. Quand on est prêt à prier, on fait le second appel. Il s'appelle الإِقَامَة.", .8),
 ("Écoute, puis répète : الإِقَامَة.", 3.0)]),
dict(p=2, h="Pour qui ?", e=[
 dict(t="pt", q=0, x="L'homme, même seul : « c'est pour lui une obligation »"),
 dict(t="pt", q=1, x="La femme : si elle le fait, « cela est louable »"),
 dict(t="pt", q=2, x="« sinon, elle n'encourt aucune responsabilité »")],
 s=C9, d=[
 ("L'homme doit le faire, même quand il prie seul. C'est une obligation pour lui.", 0.7),
 ("Et la femme ? Si elle le fait, c'est bien.", 0.7),
 ("Si elle ne le fait pas, on ne lui reproche rien.", 0.9)]),
dict(p=2, h="À quel moment ?", e=[
 dict(t="cit", q=1, a="وَلَا يُؤَذَّنُ لِصَلَاةٍ قَبْلَ وَقْتِهَا إِلَّا الصُّبْحَ", f="On ne le fait pas « avant le temps de cette prière », sauf pour la prière de l'aube."),
 dict(t="cit", q=2, a="فِي السُّدُسِ الأَخِيرِ مِنَ اللَّيْلِ", f="dans le dernier sixième de la nuit")],
 s="رِسَالَة, chapitre 9, p. 32. Texte arabe : « dernier sixième ». La traduction Bercher écrit : « dernier tiers de la nuit »", d=[
 ("Revenons au premier appel. Peut-on appeler en avance ?", 0.5),
 ("Non. On attend l'heure de la prière. Il y a une seule exception : la prière de l'aube.", 0.6),
 ("Pour elle, on peut appeler plus tôt, dans le dernier sixième de la nuit. On coupe la nuit en six parts, et on prend la dernière, juste avant l'aube.", 0.9)]),
dict(p=3, h="1. Dieu est le plus grand", e=[
 dict(t="mot", q=1, a=TA, f="« Dieu est [le] plus Grand ! Dieu est [le] plus Grand ! »"), dict(t="rep", q=3)],
 s=C9, d=[
 ("Troisième partie : les phrases, une par une. Tu vas entendre une vraie voix humaine. Celui qui appelle à la prière s'appelle le muezzin.", 0.6),
 ("اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ.", 0.9),
 ("Cela veut dire : Dieu est le plus Grand. On le dit deux fois.", 0.7),
 ("À toi. اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ.", 5)]),
dict(p=3, h="2. Les deux témoignages", e=[
 dict(t="cit", q=1, a=S1, f="« Je témoigne qu'il n'y a d'autre Divinité que Dieu ! »"),
 dict(t="cit", q=3, a=S2, f="« Je témoigne que Muhammad est le Messager de Dieu ! »")],
 s=C9, d=[
 ("Ensuite viennent deux phrases très importantes. Ensemble, elles forment la شَهَادَة, le témoignage du musulman.", 0.5),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ.", 0.8),
 ("Je témoigne qu'il n'y a d'autre divinité que Dieu.", 0.7),
 ("أَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللَّهِ.", 0.8),
 ("Je témoigne que مُحَمَّد est le Messager de Dieu.", 0.7),
 ("On dit chaque phrase deux fois.", 0.9)]),
dict(p=3, h="3. À voix basse, puis à voix haute", e=[
 dict(t="cit", q=1, a="ثُمَّ تُرَجِّعُ بِأَرْفَعَ مِنْ صَوْتِكَ أَوَّلَ مَرَّةٍ", f="« Puis on répète [ce double témoignage] en haussant la voix »"),
 dict(t="pt", q=2, x="Dans l'appel, on entend donc chaque témoignage deux fois")],
 s=C9, d=[
 ("Comment fait le muezzin pour ces deux témoignages ?", 0.5),
 ("La première fois, à voix basse. Puis il les reprend, à voix haute.", 0.7),
 ("C'est pourquoi, dans l'appel, tu entends chaque témoignage deux fois.", 0.9)]),
dict(p=3, h="4. L'invitation", e=[
 dict(t="cit", q=1, a=HS, f="« Venez à la prière ! »"),
 dict(t="cit", q=3, a=HF, f="« Venez au succès ! »")],
 s=C9, d=[
 ("Maintenant, on invite les gens.", 0.5),
 ("حَيَّ عَلَى الصَّلَاةِ.", 0.8),
 ("Venez à la prière ! On le dit deux fois.", 0.7),
 ("حَيَّ عَلَى الفَلَاحِ.", 0.8),
 ("Venez au succès ! On le dit aussi deux fois.", 0.9)]),
dict(p=3, h="Seulement pour la prière de l'aube", e=[
 dict(t="mot", q=1, a=KH, f="« La prière vaut mieux que le sommeil. »")],
 s=C9, d=[
 ("Pour la prière de l'aube, on ajoute ici ces mots, deux fois.", 0.5),
 ("الصَّلَاةُ خَيْرٌ مِنَ النَّوْمِ.", 0.8),
 ("La prière vaut mieux que le sommeil.", 0.7),
 ("On ne dit cette phrase pour aucune autre prière.", 0.7),
 ("Notre muezzin ne dit donc pas cette phrase dans son appel.", 0.9)]),
dict(p=3, h="5. La fin", e=[
 dict(t="cit", q=1, a=TA, f="« Dieu est [le] plus Grand ! Dieu est [le] plus Grand ! »"),
 dict(t="cit", q=3, a=LA, f="« Il n'y a d'autre divinité que Dieu. »")],
 s=C9, d=[
 ("L'appel se termine comme il a commencé.", 0.5),
 ("اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ.", 0.8),
 ("Puis vient la dernière phrase.", 0.5),
 ("لَا إِلَٰهَ إِلَّا اللَّهُ.", 0.8),
 ("Il n'y a d'autre divinité que Dieu.", 0.7),
 ("Attention : cette dernière phrase, on la dit une seule fois.", 0.9)]),
dict(p=4, h="L'appel en entier", e=[
 dict(t="appel", q=0, m=[[TA, 0, ""], [S1, 1, "2 fois"], [S2, 2, "2 fois"], [HS, 3, "2 fois"], [HF, 4, "2 fois"], [TA + " " + LA, 5, ""]])],
 s="رِسَالَة, chapitre 9, p. 32. Voix : Aaqib Azeez. Ce que l'on entend à voix haute", d=[
 ("Quatrième partie. Voici maintenant l'appel complet, avec la voix de notre muezzin. Installe-toi bien, et suis les phrases à l'écran.", .8),
 ("@adhan", 1.2)]),
dict(p=5, h="Chaque phrase une seule fois", e=[
 dict(t="appel", q=0, m=[[TA, "i", ""], [S1, "i", "1 fois"], [S2, "i", "1 fois"], [HS, "i", "1 fois"], [HF, "i", "1 fois"], [QA, "i", "1 fois : la phrase nouvelle"], [TA, "i", ""], [LA, "i", "1 fois"]])],
 s="رِسَالَة, chapitre 9, p. 32. Voix : Aaqib Azeez ; la phrase nouvelle est dite par la voix arabe du cours", d=[
 ("Cinquième partie : le second appel, الإِقَامَة. Cette fois, on dit chaque phrase une seule fois. Sauf une : Dieu est le plus Grand. Celle-là, on la dit deux fois, au début et à la fin. Écoute.", 0.7),
 ("@iqama", 1)]),
dict(p=5, h="La phrase nouvelle", e=[
 dict(t="mot", q=1, a=QA, f="« Le temps de la prière est venu. »"), dict(t="rep", q=3)],
 s=C9, d=[
 ("As-tu remarqué la phrase nouvelle ?", 0.5),
 ("قَدْ قَامَتِ الصَّلَاةُ.", 0.8),
 ("Cela veut dire : le temps de la prière est venu. C'est le signal : la prière va commencer.", 0.7),
 ("À toi. قَدْ قَامَتِ الصَّلَاةُ.", 4)]),
]
T += fin(11, 5, "رِسَالَة, chapitre 9, p. 32", [
 ("Que veut dire le mot الأَذَان ?", "L'appel à la prière", "Que veut dire le mot الأَذَان ?", "L'appel à la prière."),
 ("Combien de fois prononce-t-on la toute dernière phrase ?", "Une seule fois", "Combien de fois prononce-t-on la toute dernière phrase ?", "Une seule fois."),
 ("Quelle prière a une phrase en plus dans son appel ?", "Celle de l'aube", "Quelle prière a une phrase en plus dans son appel ?", "Celle de l'aube.")], [
 ("Réécouter l'appel en entier, en suivant les phrases", "Réécoute l'appel en entier, en suivant les phrases."),
 ("Apprendre par cœur le second appel", "Et apprends par cœur le second appel, petit à petit.")],
 ("Chapitre 10 : comment prier", "Dans la leçon douze, nous commencerons enfin la prière elle-même."), "رِسَالَة, chapitres 9 et 10, p. 32-33")

SOURCES = sources("chapitre 9") + f"""

**Risâla, chapitre 9**
> وَالأَذَانُ وَاجِبٌ فِي المَسَاجِدِ
> وَلَا يُؤَذَّنُ لِصَلَاةٍ قَبْلَ وَقْتِهَا إِلَّا الصُّبْحَ
> فِي السُّدُسِ الأَخِيرِ مِنَ اللَّيْلِ
> ثُمَّ تُرَجِّعُ بِأَرْفَعَ مِنْ صَوْتِكَ أَوَّلَ مَرَّةٍ
> {TA} {S1} {S1} {S2} {S2}
> {S1} {S1} {S2} {S2} {HS} {HS} {HF} {HF}
> {KH} {KH}
> {TA} {LA} مَرَّةً وَاحِدَةً
> {TA} {S1} {S2} {HS} {HF} {QA} {TA} {LA}"""
RELECTEUR = """- **À vérifier en priorité** : la forme de l'appel. Le livre donne chaque témoignage deux fois, puis une reprise plus forte (تَرْجِيع). La leçon explique que la première fois se dit à voix basse et la reprise à voix haute, donc qu'on entend chaque témoignage deux fois. Le livre dit seulement « plus fort que la première fois » : les mots « à voix basse » ne viennent pas de lui, mais de résumés trouvés en ligne. Est-ce juste ?
- Le début suit le livre : deux « اللَّهُ أَكْبَرُ ». Le muezzin en dit quatre dans son enregistrement ; deux sont retirés. Faut-il prévenir l'élève ?
- L'explication de l'appel est faite avec la même voix (Aaqib Azeez). La phrase de l'aube et « قد قامت الصلاة », absentes de son appel, sont dites par la voix arabe de synthèse.
- Le second appel est composé avec les phrases du même lecteur, une fois chacune. « قد قامت الصلاة » n'est pas dans son enregistrement : la voix arabe du cours la dit. Est-ce acceptable ?
- L'appel de l'aube avant l'heure : le texte arabe dit « le dernier sixième de la nuit » (السُّدُسِ الأَخِيرِ), la traduction écrit « le dernier tiers ». La leçon suit l'arabe, et l'écran signale la différence.""" + REGLES
