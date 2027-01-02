# Leçon 1. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 1, "Pourquoi apprendre sa religion, et comment"
PLAN = ["Notre livre et son auteur", "Merci à Dieu", "Ce que l'on va apprendre", "Apprendre dès l'enfance", "Révision"]
I = "رِسَالَة, introduction de l'auteur, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue sur la chaîne")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", .5),
 ("Bienvenue sur la chaîne.", .8)]),
dict(p=0, h="Tu es au bon endroit", e=[
 dict(t="pt", q=0, x="Tu es curieux"),
 dict(t="pt", q=1, x="Tu viens de te convertir"),
 dict(t="pt", q=2, x="Tu veux réapprendre ta religion")], d=[
 ("Si tu es curieux,", 0.25),
 ("si tu viens de te convertir,", 0.25),
 ("ou si tu veux tout simplement réapprendre ta religion, tu es au bon endroit.", 0.7),
 ("Ici, on apprend l'islam depuis le début, pas à pas. Tu n'as besoin de rien savoir avant. Nous suivons l'islam sunnite, selon l'école malikite.", 0.5),
 ("À chaque leçon, je t'explique une chose avec des mots simples, puis on s'entraîne ensemble.", 0.8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 1", x="Pourquoi apprendre<br>sa religion, et comment", s="Lecture guidée de la رِسَالَة d'Ibn Abî Zayd al-Qayrawânî")], d=[
 ("Dans cette première leçon, nous découvrons notre livre : الرِّسَالَة. Et nous lisons ses premières pages.", .9)]),
dict(p=1, h="L'auteur", e=[
 dict(t="lig", q=0, a="ابْنُ أَبِي زَيْدٍ القَيْرَوَانِيّ", f="Son nom", s="Né vers 922, mort en 996 (an 386 du calendrier musulman)"),
 dict(t="lig", q=1, a="القَيْرَوَان", f="Sa ville", s="Au dixième siècle, l'un des foyers du monde islamique"),
 dict(t="lig", q=3, a="مَالِكُ بْنُ أَنَس", f="L'école suivie", s="Un grand savant, né et mort à المَدِينَة. Auteur de المُوَطَّأ")],
 s="Avant-propos de L. Bercher, p. 6-7, et note p. 11", d=[
 ("Première partie. Avant de commencer, je te présente celui que nous allons suivre. Il s'appelle ابْنُ أَبِي زَيْدٍ القَيْرَوَانِيّ.", 0.5),
 ("Il est né il y a plus de mille ans, et il a passé la plus grande partie de sa vie à القَيْرَوَان, une ville de Tunisie.", 0.6),
 ("C'était un grand savant de l'école malikite. On l'appelait même le petit مَالِك ! Des élèves venaient de très loin pour l'écouter.", 0.6),
 ("Et qui était مَالِكُ بْنُ أَنَس ? Un grand savant de المَدِينَة. C'est de son nom que vient le mot malikite.", 0.6),
 ("À sa mort, il a été enterré dans sa propre maison.", 0.9)]),
dict(p=1, h="Pour qui ce livre a-t-il été écrit ?", e=[
 dict(t="pt", q=1, x="À la demande d'un enseignant de Tunis, qui instruisait des adultes et des enfants"),
 dict(t="cit", q=2, f="« Il contient des enseignements qui, s'il plaît à Dieu, profiteront aux enfants désireux d'acquérir ces notions et aux adultes qui en ont besoin. »")],
 s="Avant-propos, p. 7. رِسَالَة, postface. "+B, d=[
 ("Pourquoi a-t-il écrit ce livre ?", 0.5),
 ("Un enseignant de Tunis le lui a demandé. Il avait pour élèves des enfants et des adultes, et il voulait un livre qu'ils puissent comprendre.", 0.6),
 ("Ce livre s'appelle الرِّسَالَة. Il est fait pour ceux qui commencent, petits et grands.", 0.6),
 ("Plus de mille ans après, on apprend encore avec lui. Et c'est ce que nous allons faire ensemble.", 0.6),
 ("Maintenant, place au cours ! Je vais t'expliquer avec des mots simples. Les mots exacts du livre seront à l'écran, avec la page.", 0.9)]),
dict(p=1, h="Deux marques de respect", e=[
 dict(t="lig", q=0, a="سُبْحَانَهُ وَتَعَالَى", f="Après le nom d'Allah", s="Gloire à lui, le Très-Haut"),
 dict(t="lig", q=1, a="صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ", f="Après le nom de Muhammad", s="Que Dieu le bénisse et lui accorde le salut"),
 dict(t="lig", q=2, a="عَلَيْهِ السَّلَام", f="Une formule plus courte", s="Que la paix soit sur lui")],
 s="Formules employées dans le texte arabe de la رِسَالَة", d=[
 ("Avant de continuer, voici deux marques de respect. Quand on dit اللَّه, on ajoute : سُبْحَانَهُ وَتَعَالَى. C'est-à-dire : gloire à lui, le Très-Haut.", 0.7),
 ("Quand on dit مُحَمَّد, on ajoute : صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ. C'est-à-dire : que Dieu le bénisse et lui accorde le salut.", 0.7),
 ("On entend aussi une formule plus courte : عَلَيْهِ السَّلَام. Que la paix soit sur lui.", 0.7),
 ("Tu entendras ces mots dans nos leçons.", 0.9)])] + [
tb(2, "« Louange à Dieu »", I % 10, [
 cit(1, "الحَمْدُ لِلَّهِ الَّذِي ابْتَدَأَ الإِنْسَانَ بِنِعْمَتِهِ", "al-hamdou li-Llâhi lladhî btada’a l-insâna bi-ni‘matih", "« Louange à Dieu qui a créé l'homme par un effet de Sa grâce »"),
 pt(3, "« qui a appris à l'homme ce qu'il ne savait pas »")], [
 "Deuxième partie. Par quoi commence-t-on ? Par un merci.",
 f"Louange à {DIEU}. C'est lui qui a créé l'homme. Il l'a formé dans le ventre de sa mère.",
 "Puis il l'a fait naître, et il lui a donné tout ce qu'il faut pour vivre.",
 "Et il lui a appris ce qu'il ne savait pas."]),
tb(2, "Ceux qui ont cru", I % 10, [
 pt(1, "« ils ont appris ce qu'il leur a enseigné »"),
 pt(2, "« ils se sont arrêtés aux limites qu'il leur a imposées »"),
 pt(3, "« ils se sont contentés de ce qu'il leur a permis »")], [
 "Que font les croyants ?",
 "Ils apprennent ce que Dieu leur a enseigné.",
 "Ils respectent les limites que Dieu a fixées.",
 "Ce qui est permis leur suffit. Et ils laissent ce qui est interdit."]),
tb(3, "Trois choses à apprendre", I % 10, [
 dict(t="tri", q=0, m=[("الأَلْسِنَة", "« ce que les langues<br>doivent prononcer »", 1), ("القُلُوب", "« ce que les cœurs<br>doivent croire »", 2), ("الجَوَارِح", "« ce que les membres<br>doivent faire »", 3)])], [
 "Troisième partie : qu'allons-nous apprendre ? Il y a trois sortes de choses.",
 "La première, c'est ce que dit ta langue.",
 "La deuxième, c'est ce que croit ton cœur : la foi.",
 "La troisième, c'est ce que fait ton corps. Par exemple, la prière.",
 "Ce que l'on dit, ce que l'on croit, ce que l'on fait. Voilà tout ce que nous allons apprendre."]),
tb(3, "Deux mots à connaître", I % "10-11", [
 lig(1, "الوَاجِب", None, "L'obligation", "Ce que l'on doit faire"),
 lig(2, "السُّنَّة", None, "La sunna", "Ce que faisait le Prophète, et que l'on suit")], [
 "Voici maintenant deux mots importants. Tu les entendras dans toutes nos leçons.",
 "Le premier est الوَاجِب, l'obligation.",
 "Le deuxième est السُّنَّة. Ce sont deux sortes d'actes. Voyons-les un par un."]),
tb(3, "1. L'obligation", "Note du livre, p. 10. " + B, [
 mot(0, "الوَاجِب", None, "« acte qui entraîne approbation quand on le fait<br>et désapprobation quand on s'en abstient »")], [
 "الوَاجِب, c'est ce qui est obligatoire. Dieu nous le demande, dans le Coran, ou par la bouche de son Prophète.",
 "Si on le fait, on est approuvé. Si on ne le fait pas, on est désapprouvé.",
 "Par exemple, les cinq prières de chaque jour."]),
tb(3, "2. La sunna", "Note du livre, p. 11. " + B, [
 mot(0, "السُّنَّة", None, "« Un acte a le caractère de sunna quand, sans être wâjib,<br>il a été fait habituellement et publiquement<br>par le Prophète »")], [
 "La سُنَّة, c'est ce que le Prophète faisait souvent, devant tout le monde, sans que ce soit obligatoire.",
 "Alors, nous le faisons aussi, pour suivre son exemple."]),
tb(3, "Les deux mots à retenir", "Mots tirés du passage lu, رِسَالَة, introduction", [
 lig(0, "وَاجِب", None, "obligatoire", "On doit le faire"),
 lig(1, "سُنَّة", None, "sunna", "On suit l'exemple du Prophète"), rep(0)], [
 ("Écoute, puis répète : الوَاجِب.", 3.0), ("Et maintenant : السُّنَّة.", 3.0)]),
tb(4, "Le meilleur des cœurs", I % 11, [
 cit(1, "وَاعْلَمْ أَنَّ خَيْرَ القُلُوبِ أَوْعَاهَا لِلْخَيْرِ", None, "« Sache que l'esprit le meilleur est celui qui a le plus de capacité pour recevoir la vertu »")], [
 "Quatrième partie : apprendre. Sais-tu quel est le meilleur des cœurs ?",
 "C'est celui qui contient le plus de bien. Alors, remplis le tien !"]),
tb(4, "Une gravure dans la pierre", I % 11, [
 cit(1, "وَأَنَّ تَعْلِيمَ الشَّيْءِ فِي الصِّغَرِ<br>كَالنَّقْشِ فِي الحَجَرِ", "wa anna ta‘lîma ch-chay’i fi s-sighari ka-n-naqchi fi l-hajar", "« ce qui est appris dans l'enfance est aussi durable que la gravure sur la pierre »")], [
 "Quand faut-il commencer à apprendre ?",
 "Dès l'enfance. Ce qu'on apprend quand on est petit, c'est comme une gravure dans la pierre : cela ne s'efface pas.",
 "Et si tu commences plus tard ? Commence aujourd'hui. Ce cours est aussi fait pour les adultes."]),
tb(4, "À sept ans", I % "11-12", [
 cit(0, "وَقَدْ جَاءَ أَنْ يُؤْمَرُوا بِالصَّلَاةِ لِسَبْعِ سِنِينَ", "wa qad jâ’a an you’marou bi-s-salâti li-sab‘i sinîn", "« on doit leur ordonner de prier dès l'âge de sept ans »"),
 pt(1, "« il convient qu'ils soient instruits avant leur puberté des obligations que Dieu impose »"),
 pt(2, "« afin que, devenus pubères, ces choses soient profondément ancrées dans leurs cœurs »")], [
 "À sept ans, on demande à l'enfant de prier, pour qu'il s'habitue.",
 "La prière devient obligatoire pour lui quand il est pubère.",
 "Ce jour-là, il la connaît déjà, et son cœur y est habitué."]),
tb(4, "Chapitre par chapitre", "رِسَالَة, introduction, p. 12, et table des matières, p. 141-144. " + B, [
 pt(1, "Chapitre 1 : ce que la bouche exprime et ce que le cœur croit"),
 pt(2, "Chapitres 2 à 7 : la purification"),
 pt(3, "Chapitres 8 à 22 : la prière"),
 pt(4, "Chapitres 23 à 28 : le jeûne, l'aumône obligatoire, le pèlerinage"),
 pt(5, "Chapitres 29 à 45 : la famille, l'argent, la justice, la vie de tous les jours")], [
 "Voici maintenant l'ordre de nos leçons.",
 "D'abord la foi : ce que la bouche exprime et ce que le cœur croit.",
 "Ensuite, la purification : comment se laver avant de prier.",
 "Puis la prière, geste par geste.",
 "Puis le jeûne, l'aumône obligatoire, c'est-à-dire ce que l'on donne aux pauvres, et le pèlerinage.",
 "Et plus loin, la famille, l'argent, la justice et la vie de tous les jours."])] + fin(1, 5, "رِسَالَة, introduction, p. 10-11", [
 ("Quel livre étudions-nous ?", "الرِّسَالَة", "Quel livre étudions-nous ?", "La réponse : الرِّسَالَة."),
 ("Quelles sont les trois parties de ce que l'on apprend ?", "La langue, le cœur, les membres", "Quelles sont les trois parties de ce que l'on apprend ?", "La langue, le cœur et les membres."),
 ("Que veut dire le mot الوَاجِب ?", "L'obligation", "Que veut dire le mot الوَاجِب ?", "L'obligation : ce que l'on doit faire.")],
 [("Répéter les mots الوَاجِب et السُّنَّة", "Répète les deux mots que tu viens d'apprendre."),
  ("Retenir leur différence", "Et retiens bien la différence entre les deux.")],
 ("Chapitre 1 : « Dieu est une divinité unique »", "Dans la leçon deux, nous ouvrirons le premier chapitre du livre. Il commence par la foi en un Dieu unique."), "رِسَالَة, chapitre 1, p. 13")
SOURCES = sources("introduction de l'auteur")
RELECTEUR = '''- **Décision du propriétaire** : le livre dit aussi de corriger l'enfant de dix ans qui ne prie pas, et de séparer les enfants au lit. La leçon ne le dit pas. Elle dit que la prière devient obligatoire à la puberté.
- La biographie de l'auteur vient de l'avant-propos du traducteur, p. 6-7. Les deux marques de respect sont une demande du propriétaire.
- « Les cinq prières » comme exemple d'obligation est de nous.''' + REGLES
