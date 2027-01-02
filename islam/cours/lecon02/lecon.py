# Leçon 2. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 2, "Un Dieu unique"
PLAN = ["Rappel", "Le cœur et la langue", "Dieu est unique", "Ce que l'on sait de lui", "Révision"]
C = "رِسَالَة, chapitre 1, p. %s. " + B
T = debut(2, "deuxième", "Un Dieu unique", "chapitre 1", [
 "Aujourd'hui, nous commençons par le plus important : la foi.",
 "À la fin de cette leçon, tu sauras ce que le musulman croit au sujet de Dieu."]) + [
rappel(2, "رِسَالَة, introduction, p. 10-11", [
 ("Que veut dire le mot السُّنَّة ?", "L'exemple du Prophète, que l'on suit", "Que veut dire le mot السُّنَّة ?", "C'est ce que faisait le Prophète, et que nous suivons."),
 ("Quelles sont les trois sortes de choses à apprendre ?", "Ce que l'on dit, ce que l'on croit, ce que l'on fait", "Et quelles sont les trois sortes de choses à apprendre ?", "Ce que l'on dit, ce que l'on croit, et ce que l'on fait.")]),
tb(2, "Croire et dire", "رِسَالَة, chapitre 1, titre et premières lignes, p. 13. " + B, [
 dict(t="cit", q=1, f="« …propositions que la bouche doit exprimer et auxquelles le cœur doit croire. »"),
 cit(2, "الإِيمَانُ بِالقَلْبِ وَالنُّطْقُ بِاللِّسَانِ", None, "« …la croyance, que le cœur doit contenir et la bouche proclamer. »")], [
 "La foi, où est-elle ?", "Elle est d'abord dans le cœur. Le cœur croit.", "Ensuite, la langue le dit.",
 "Retiens cet ordre : le cœur croit, et la langue le dit. Les deux vont ensemble."]),
dict(p=2, h="Les six articles de la foi", e=[
 dict(t="pt", q=2, x="Dieu"), dict(t="pt", q=3, x="Ses anges"), dict(t="pt", q=4, x="Ses livres"),
 dict(t="pt", q=5, x="Ses messagers"), dict(t="pt", q=6, x="Le Jour Dernier"), dict(t="pt", q=7, x="La prédestination")],
 s="Hadith cité en note, رِسَالَة, chapitre 1, p. 13. "+B, d=[
 ("Mais à quoi faut-il croire ? Un jour, l'ange Gabriel a posé cette question au Prophète.", 0.6),
 ("Il a répondu en six points.", 0.5),
 ("Croire en اللَّه, سُبْحَانَهُ وَتَعَالَى.", 0.5),
 ("Croire en ses anges.", 0.5),
 ("Croire en ses livres.", 0.5),
 ("Croire en ses messagers.", 0.5),
 ("Croire au Jour Dernier.", 0.5),
 ("Et croire à la prédestination, du mal comme du bien. C'est-à-dire que rien n'arrive sans que Dieu l'ait décidé.", 0.7),
 ("Six points, donc. Nous les étudierons un par un. Aujourd'hui, nous prenons le premier, le plus important : la foi en Dieu.", 0.9)]),
tb(3, "La première phrase", C % 13, [
 cit(1, "أَنَّ اللَّهَ إِلَٰهٌ وَاحِدٌ لَا إِلَٰهَ غَيْرُهُ", None, "« Dieu est une divinité unique », « il n'y en a point d'autre. »")], [
 "Que faut-il croire en premier ?", "Il y a un seul Dieu. Il n'y en a pas d'autre.", "C'est la base. Tout le reste commence ici."]),
tb(3, "Rien ne lui est comparable", "رِسَالَة, chapitre 1, p. 13. Coran 42:11, cité en note. " + B, [
 cit(1, "وَلَا شَبِيهَ لَهُ وَلَا نَظِيرَ لَهُ وَلَا وَلَدَ لَهُ<br>وَلَا وَالِدَ لَهُ وَلَا صَاحِبَةَ لَهُ وَلَا شَرِيكَ لَهُ", None, "« Il n'a point de pareil, point d'égal, point de fils ni de père, point de compagne et point d'associé. »"),
 dict(t="cit", q=3, f="« Rien n'est à Sa semblance. »")], [
 "Dieu est unique. Qu'est-ce que cela veut dire ?", "Personne n'est son égal.",
 "Il n'a pas d'enfant, pas de parents, pas d'épouse. Et personne n'est Dieu avec lui.",
 "Essaie de penser à quelque chose qui lui ressemble. Tu ne trouveras pas : rien ne lui ressemble."]),
dict(p=3, h="La sourate 112", e=[
 dict(t="cit", q=1, a="قُلۡ هُوَ ٱللَّهُ أَحَدٌ ۝١ ٱللَّهُ ٱلصَّمَدُ ۝٢ لَمۡ يَلِدۡ وَلَمۡ يُولَدۡ ۝٣ وَلَمۡ يَكُن لَّهُۥ كُفُوًا أَحَدُۢ ۝٤", f="« Dis : Il est Allah, Unique. Allah, Le Seul à être imploré pour ce que nous désirons. Il n'a jamais engendré, n'a pas été engendré non plus. Et nul n'est égal à Lui. »", qf=2)],
 s="Coran, sourate 112, versets 1 à 4. Trad. M. Hamidullah. Citée en note, رِسَالَة, p. 13", d=[
 ("C'est ce que dit une sourate très courte et très connue, la sourate cent douze.", 0.5),
 ("Elle a quatre versets. Écoute-la en entier, en suivant le texte à l'écran.", 0.9),
 ("@112001-112004", 1.2),
 ("En voici le sens : « Dis : Il est اللَّه, Unique. اللَّه, Le Seul à être imploré pour ce que nous désirons. Il n'a jamais engendré, n'a pas été engendré non plus. Et nul n'est égal à Lui. »", 1),
 ("Implorer, c'est demander de tout son cœur. Tu retrouves ici ce que nous venons de voir : pas d'enfant, pas de père, pas d'égal.", 0.9)]),
tb(3, "Sans début et sans fin", C % 13, [
 cit(1, "لَيْسَ لِأَوَّلِيَّتِهِ ابْتِدَاءٌ وَلَا لِآخِرِيَّتِهِ انْقِضَاءٌ", None, "« Il n'a point de commencement, ni de fin. »")], [
 "Et depuis quand Dieu existe-t-il ?", "Depuis toujours. Il n'a pas de commencement, et il n'a pas de fin.",
 "Tout ce que nous voyons autour de nous commence un jour, puis finit. Dieu, non."]),
tb(3, "Le mot à retenir", "Mot tiré du passage lu, رِسَالَة, chapitre 1", [mot(0, "وَاحِد", None, "un, unique"), rep(1)], [
 "Le mot de cette leçon est وَاحِد. Il veut dire : un, unique.",
 ("Écoute, puis répète : وَاحِد.", 3.0), ("Encore une fois : وَاحِد.", 3.0)]),
tb(4, "Réfléchir à ses signes", C % 13, [
 cit(1, "يَعْتَبِرُ المُتَفَكِّرُونَ بِآيَاتِهِ<br>وَلَا يَتَفَكَّرُونَ فِي مَائِيَّةِ ذَاتِهِ", None, "« Ceux qui réfléchissent tirent un enseignement de ses signes ; ils ne peuvent approfondir son essence. »")], [
 "Quatrième partie. Que peut-on savoir de Dieu ?",
 "Regarde le ciel, la mer, la vie autour de toi. Ce sont des signes de Dieu. Réfléchir à ses signes, oui.",
 "Mais comprendre comment Dieu est en lui-même, non. Notre esprit ne le peut pas."]),
tb(4, "Il garde les cieux et la terre", C % 13, [
 dict(t="cit", q=0, f="« Son Trône s'étend sur les Cieux et sur la Terre et Il n'a point de peine à les conserver »")], [
 "Son Trône s'étend sur les cieux et sur la terre.",
 "Il les garde, et cela ne le fatigue jamais."]),
tb(4, "Il entend et il voit", C % "13-14", [
 lig(1, "القَدِير", None, "Le Tout-Puissant", "Il peut tout"),
 lig(2, "السَّمِيع", None, "L'Entendant", "Il entend"),
 lig(3, "البَصِير", None, "Le Voyant", "Il voit")], [
 "Comment connaître Dieu, alors ? Par ses noms. En voici trois.",
 ("القَدِير. Le Tout-Puissant.", .8), ("السَّمِيع. L'Entendant.", .8), ("البَصِير. Le Voyant.", .9)]),
tb(4, "Sur son Trône, et il sait tout", "رِسَالَة, chapitre 1, p. 14, et note 4. " + B, [
 cit(0, "وَهُوَ فِي كُلِّ مَكَانٍ بِعِلْمِهِ", "wa houwa fî koulli makânin bi-‘ilmih", "« il est sur Son Trône », « il est en tous lieux avec Sa science »"),
 pt(2, "« on ne doit pas spéculer sur la modalité de cet établissement. On doit juste y croire. »")], [
 "Dieu est sur son Trône. Et par sa science, il est partout : rien ne lui échappe.",
 "Mais comment est-il sur son Trône ?",
 "On ne cherche pas à l'imaginer. On y croit, tout simplement."]),
dict(p=4, h="Il sait ce que chacun porte en lui", e=[
 dict(t="cit", q=0, a="وَلَقَدۡ خَلَقۡنَا ٱلۡإِنسَٰنَ وَنَعۡلَمُ مَا تُوَسۡوِسُ بِهِۦ نَفۡسُهُۥۖ وَنَحۡنُ أَقۡرَبُ إِلَيۡهِ مِنۡ حَبۡلِ ٱلۡوَرِيدِ ۝١٦", f="« Nous avons effectivement créé l'homme et Nous savons ce que son âme lui suggère et Nous sommes plus près de lui que sa veine jugulaire. »", qf=1)],
 s="Coran, sourate 50, verset 16. Trad. M. Hamidullah. Cité en note, رِسَالَة, p. 14", d=[
 ("Il sait aussi ce que tu portes en toi. Écoute ce verset de la sourate cinquante.", 0.9),
 ("@050016", 1.2),
 ("En voici le sens : « Nous avons effectivement créé l'homme et Nous savons ce que son âme lui suggère et Nous sommes plus près de lui que sa veine jugulaire. »", 1),
 ("La veine jugulaire, c'est celle du cou. Rien de ce que tu penses ne lui échappe.", 0.9)]),
tb(4, "Une seule feuille", C % 14, [
 dict(t="cit", q=1, f="« Aucune feuille ne tombe sans qu'il la connaisse. »")], [
 "Imagine une grande forêt, et une seule feuille qui tombe d'un arbre. Qui le sait ?",
 "Dieu le sait. Aucune feuille ne tombe sans qu'il la connaisse.", "Il sait tout, même les plus petites choses."]),
tb(4, "Les noms les plus beaux", C % 14, [
 cit(0, "لَمْ يَزَلْ بِجَمِيعِ صِفَاتِهِ وَأَسْمَائِهِ", "lam yazal bi-jamî‘i sifâtihi wa asmâ’ih", "« à Lui appartiennent les noms les plus beaux » ; « il n'a jamais cessé d'être avec tous ses attributs et tous ses noms »")], [
 "À Dieu appartiennent les noms les plus beaux.",
 "Ces noms, personne ne les a inventés. Il les a depuis toujours."])] + fin(2, 5, "رِسَالَة, chapitre 1, p. 13", [
 ("Dieu a-t-il un égal ou un associé ?", "Non, ni égal ni associé", "Dieu a-t-il un égal ou un associé ?", "Non. Ni égal ni associé."),
 ("Que veut dire le mot وَاحِد ?", "Un, unique", "Que veut dire le mot وَاحِد ?", "Un, unique."),
 ("Peut-on comprendre comment Dieu est en lui-même ?", "Non, mais on réfléchit à ses signes", "Peut-on comprendre comment Dieu est en lui-même ?", "Non. Mais on réfléchit à ses signes.")],
 [("Répéter le mot وَاحِد", "Répète le mot وَاحِد, en pensant à son sens."),
  ("Réécouter la sourate 112", "Et réécoute la sourate cent douze, plusieurs fois.")],
 ("Suite du chapitre 1 : la parole de Dieu, le destin et les prophètes", "Dans la leçon trois, nous continuerons ce chapitre avec la parole de Dieu, le destin et les prophètes."), "رِسَالَة, chapitre 1, p. 15-17")
SOURCES = sources("chapitre 1") + '''

**Coran 112:1**
> قُلۡ هُوَ ٱللَّهُ أَحَدٌ

**Coran 112:2**
> ٱللَّهُ ٱلصَّمَدُ

**Coran 112:3**
> لَمۡ يَلِدۡ وَلَمۡ يُولَدۡ

**Coran 112:4**
> وَلَمۡ يَكُن لَّهُۥ كُفُوًا أَحَدُۢ

**Coran 50:16**
> وَلَقَدۡ خَلَقۡنَا ٱلۡإِنسَٰنَ وَنَعۡلَمُ مَا تُوَسۡوِسُ بِهِۦ نَفۡسُهُۥۖ وَنَحۡنُ أَقۡرَبُ إِلَيۡهِ مِنۡ حَبۡلِ ٱلۡوَرِيدِ

**Coran 42:11**
> لَيۡسَ كَمِثۡلِهِۦ شَيۡءٞ
'''
RELECTEUR = '''- **À vérifier en priorité** : « Dieu est sur son Trône ». Le livre ajoute بِذَاتِهِ, que la traduction rend par « Glorieux par Son essence même » et que les savants malikites ont beaucoup commenté. La leçon dit seulement « sur son Trône », et que l'on n'imagine pas le comment (note 4, p. 14). Convient-il ?
- Les six articles de la foi et la sourate 112 viennent des notes de la page 13.
- Le nom كُرْسِيّ est traduit par « Trône » dans le livre (note 6, p. 13). Faut-il faire la différence ?''' + REGLES
