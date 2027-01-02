# Leçon 12. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : voix libres (outils/formules_libres.py). Gestes : dessins sans visage (cours/dessins.js).
from communs import *
neuf()
NUMERO, TITRE = 12, "La prière : debout et incliné"
PLAN = ['Rappel', 'Se préparer', 'Debout', "L'inclinaison", 'Se relever']
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C = "رِسَالَة, chapitre 10, p. %s. " + B
SAL, BI = "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
FATIHA = [["الحَمْدُ لِلَّهِ رَبِّ العَالَمِينَ", 1.0, "Louange à Allah, Seigneur de l'univers"], ["الرَّحْمَٰنِ الرَّحِيمِ", 7.1, "Le Tout Miséricordieux, le Très Miséricordieux"],
 ["مَالِكِ يَوْمِ الدِّينِ", 11.9, "Maître du Jour de la rétribution"], ["إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ", 16.7, "C'est Toi [Seul] que nous adorons, et c'est Toi [Seul] dont nous implorons secours"],
 ["اهْدِنَا الصِّرَاطَ المُسْتَقِيمَ", 24.2, "Guide-nous dans le droit chemin"], ["صِرَاطَ الَّذِينَ أَنْعَمْتَ عَلَيْهِمْ", 30.5, "le chemin de ceux que Tu as comblés de faveurs"], ["غَيْرِ المَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ", 34.9, "non pas de ceux qui ont encouru Ta colère, ni des égarés"]]
T = [
dict(p=0, e=[dict(t="mot", q=0, a=BI, f="Bienvenue dans la douzième leçon")], d=[
 (SAL + ".", .5),
 ("Bienvenue dans cette douzième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 12", x="La prière :<br>debout et incliné", s="Lecture guidée de la رِسَالَة, chapitre 10")], d=[
 ("Tu sais te laver. Tu connais les heures. Tu as entendu l'appel. Il est temps de prier.", .5),
 ("Nous allons apprendre la prière doucement, geste par geste, en deux leçons. Aujourd'hui, la première moitié.", .9)]),
dict(p=1, h="Rappel de la leçon 11", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الأَذَان ?", y="L'appel à la prière"),
 dict(t="qu", q=3, r=4, x="Comment s'appelle le second appel, juste avant de prier ?", y="الإِقَامَة")],
 s="رِسَالَة, chapitre 9, p. 32", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot الأَذَان ?", 4.0), ("L'appel à la prière.", .8),
 ("Comment s'appelle le second appel, juste avant de prier ?", 4.0), ("C'est الإِقَامَة.", .9)]),
dict(p=2, h="Dans quelle direction ?", e=[
 dict(t="mot", q=2, a="القِبْلَة", f="la direction de la prière"), dict(t="rep", q=4)],
 s="Mot tiré du livre, رِسَالَة, chapitre 10, p. 34", d=[
 ("Tu as fait tes ablutions, et l'heure est arrivée. Où te tourner ?", .5),
 ("Tous les musulmans du monde se tournent vers la même ville : La Mecque.", .6),
 ("Cette direction a un nom : القِبْلَة.", .7),
 ("Une boussole, ou une application sur ton téléphone, t'aidera à la trouver.", .7),
 ("Écoute, puis répète : القِبْلَة.", 3.0)]),
dict(p=2, h="Les parties de la prière", e=[
 dict(t="mot", q=2, a="رَكْعَة", f="une unité de prière"), dict(t="rep", q=4)],
 s="Mot tiré du livre, رِسَالَة, chapitre 10, p. 36", d=[
 ("Une prière, c'est une suite de gestes et de paroles. On est debout, on s'incline, on se prosterne.", .6),
 ("Puis on recommence.", .5),
 ("Chaque tour s'appelle رَكْعَة.", .7),
 ("Pour apprendre, nous prenons la prière de l'aube. C'est la plus courte : elle a deux tours.", .7),
 ("Répète après moi : رَكْعَة.", 3.0)]),
dict(p=3, h="1. La phrase qui ouvre la prière", e=[
 dict(t="mot", q=2, a="اللَّهُ أَكْبَرُ", f="Dieu est le plus Grand"),
 dict(t="pt", q=4, x="« Seule cette formule est suffisante et valable. »"), dict(t="rep", q=6)],
 s=C % 33, d=[
 ("La prière est un moment avec اللَّه, سُبْحَانَهُ وَتَعَالَى. On laisse tout le reste derrière soi.", .6),
 ("Pour y entrer, on dit une phrase.", .5),
 ("اللَّهُ أَكْبَرُ.", .8),
 ("Dieu est le plus Grand.", .6),
 ("Aucune autre phrase ne peut la remplacer.", .6),
 ("Dès que tu l'as dite, ta prière a commencé.", .6),
 ("À toi. اللَّهُ أَكْبَرُ.", 3.0)]),
dict(p=3, h="2. Les mains", g=[["takbir", 0]], e=[
 dict(t="geste", q=1, a="وَتَرْفَعُ يَدَيْكَ حَذْوَ مَنْكِبَيْكَ أَوْ دُونَ ذَلِكَ", f="On lève « ses deux mains à la hauteur des épaules », ou un peu plus bas"),
 dict(t="pt", q=3, x="Et les bras, ensuite ? Le chapitre n'en parle pas.")],
 s=C % 33, d=[
 ("En disant cette phrase, on fait un geste.", .5),
 ("On lève les deux mains, à la hauteur des épaules, ou un peu plus bas.", .7),
 ("Et après, où mettre ses bras ?", .5),
 ("Tu verras deux façons de faire : les bras le long du corps, ou les mains posées l'une sur l'autre. Sur ce point, demande conseil à ton imam.", .9)]),
dict(p=3, h="3. La première sourate du Coran", e=[
 dict(t="cit", q=2, a="قَرَأْتَ جَهْرًا بِأُمِّ القُرْآنِ", f="« il récitera à haute voix le chapitre initial »")],
 s=C % 33, d=[
 ("Tu es debout. Maintenant, tu récites.", .5),
 ("On commence par la première sourate du Coran. Elle s'appelle الفَاتِحَة.", .7),
 ("À la prière de l'aube, on la récite à voix haute.", .9)]),
dict(p=3, h="4. On commence directement", e=[
 dict(t="cit", q=1, a="لَا تَسْتَفْتِحْ بِبِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ<br>فِي أُمِّ القُرْآنِ وَلَا فِي السُّورَةِ الَّتِي بَعْدَهَا", f="« sans le faire précéder, non plus que la sourate qui suit, de la formule » : au nom de Dieu…")],
 s=C % 33, d=[
 ("Dans le Coran, il y a une petite phrase avant cette sourate : au nom de Dieu, le Tout Miséricordieux, le Très Miséricordieux.", .6),
 ("Dans cette prière, on ne la dit pas. On commence directement par la suite.", .7),
 ("Tu entendras peut-être quelqu'un la dire. Ne sois pas surpris : c'est un autre avis.", .9)]),
dict(p=3, h="Écoute la sourate", e=[
 dict(t="appel", q=0, k="r001002-001007", m=FATIHA)],
 s="Coran, sourate 1, versets 2 à 7. Trad. M. Hamidullah", d=[
 ("Écoute-la en entier, en suivant les mots à l'écran.", .8),
 ("@001002-001007", 1.2)]),
dict(p=3, h="5. Le mot de la fin", e=[
 dict(t="mot", q=1, a="آمِينَ", f="Réponds-nous !"),
 dict(t="pt", q=3, x="« s'il prie seul ou derrière un imam, et il prononcera ce mot à voix basse »"), dict(t="rep", q=4)],
 s=C % 33, d=[
 ("À la fin de cette sourate, on ajoute un mot.", .5),
 ("آمِينَ.", .8),
 ("On demande à Dieu de nous répondre.", .6),
 ("On le dit à voix basse, quand on prie seul, et aussi derrière un imam.", .7),
 ("L'imam le dit tout bas, lui aussi. Certains savants pensent qu'il peut le dire à voix haute.", .6),
 ("À toi, tout bas : آمِينَ.", 3.0)]),
dict(p=3, h="6. Une autre sourate", e=[
 dict(t="cit", q=0, a="ثُمَّ تَقْرَأُ سُورَةً مِنْ طِوَالِ المُفَصَّلِ", f="« Puis, le fidèle récitera une sourate d'entre les sourates longues »"),
 dict(t="pt", q=1, x="« Cette sourate sera récitée à haute voix. »")],
 s=C % 33, d=[
 ("Ensuite, on récite une autre sourate. À l'aube, on en choisit une assez longue.", .6),
 ("On la récite aussi à voix haute.", .6),
 ("Tu n'en connais qu'une petite ? Commence avec elle. Tu en apprendras d'autres, une par une.", .9)]),
dict(p=4, h="7. L'inclinaison", g=[["ruku", 1]], e=[
 dict(t="geste", q=1, a="كَبَّرْتَ فِي انْحِطَاطِكَ لِلرُّكُوعِ", f="« en se penchant pour faire l'inclinaison »"),
 dict(t="pt", q=3, x="Le mot arabe : الرُّكُوع")],
 s=C % 33, d=[
 ("Quatrième partie. Tu as fini de réciter.", .5),
 ("Tu te penches en avant, et tu dis en même temps :", .4),
 ("اللَّهُ أَكْبَرُ.", .8),
 ("Cette position s'appelle الرُّكُوع.", .9)]),
dict(p=4, h="La bonne position", g=[["ruku2", 0]], e=[
 dict(t="geste", q=0, a="فَتُمَكِّنُ يَدَيْكَ مِنْ رُكْبَتَيْكَ<br>وَتُسَوِّي ظَهْرَكَ مُسْتَوِيًا", f="« De ses deux mains, il saisira ses genoux en ayant soin de ne pas voûter le dos »"),
 dict(t="pt", q=2, x="« de ne pas lever ni baisser la tête et en écartant les bras des côtés du corps »")],
 s=C % 33, d=[
 ("Tes deux mains tiennent tes genoux.", .5),
 ("Ton dos est bien droit, comme une table.", .6),
 ("Ta tête reste dans la ligne du dos : ni levée, ni baissée.", .6),
 ("Et tes bras sont un peu écartés du corps. Le plus important, c'est d'être humble et sincère.", .9)]),
dict(p=4, h="Que dit-on, incliné ?", e=[
 dict(t="mot", q=1, a="سُبْحَانَ رَبِّيَ العَظِيمِ وَبِحَمْدِهِ", f="« Gloire à mon Seigneur, le Très Grand !<br>Que Sa louange soit proclamée ! »"), dict(t="rep", q=4)],
 s=C % 33, d=[
 ("Dans cette position, tu peux dire :", .4),
 ("سُبْحَانَ رَبِّيَ العَظِيمِ وَبِحَمْدِهِ.", .8),
 ("Gloire à mon Seigneur, le Très Grand, et louange à Lui.", .6),
 ("Il n'y a pas de nombre fixé, ni de durée fixée. Mais ici, on ne fait pas de demandes. Elles viendront plus tard, dans la prosternation.", .8),
 ("À toi. سُبْحَانَ رَبِّيَ العَظِيمِ وَبِحَمْدِهِ.", 6.0)]),
dict(p=5, h="8. Se relever", g=[["releve", 0]], e=[
 dict(t="geste", q=1, a="سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ", f="« Dieu écoute celui qui le loue »")],
 s=C % 34, d=[
 ("Cinquième partie. Tu relèves la tête, et tu dis :", .4),
 ("سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ.", .8),
 ("Dieu écoute celui qui le loue.", .9)]),
dict(p=5, h="Puis on répond", e=[
 dict(t="mot", q=1, a="اللَّهُمَّ رَبَّنَا وَلَكَ الحَمْدُ", f="« Ô mon Dieu, notre Seigneur, à toi la louange ! »"), dict(t="rep", q=3)],
 s=C % 34, d=[
 ("Ensuite, tu ajoutes :", .4),
 ("اللَّهُمَّ رَبَّنَا وَلَكَ الحَمْدُ.", .8),
 ("Ô mon Dieu, notre Seigneur, à Toi la louange.", .7),
 ("À toi. اللَّهُمَّ رَبَّنَا وَلَكَ الحَمْدُ.", 5.0)]),
dict(p=5, h="Qui dit quoi ?", e=[
 dict(t="lig", q=1, a="سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ<br>اللَّهُمَّ رَبَّنَا وَلَكَ الحَمْدُ", f="Tu pries seul", s="les deux phrases"),
 dict(t="lig", q=2, a="سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ", f="Tu es l'imam", s="la première seulement"),
 dict(t="lig", q=3, a="اللَّهُمَّ رَبَّنَا وَلَكَ الحَمْدُ", f="Tu pries derrière un imam", s="la seconde seulement")],
 s=C % 34, d=[
 ("Qui dit ces deux phrases ?", .5),
 ("Quand tu pries seul, tu dis les deux.", .6),
 ("L'imam dit seulement la première.", .6),
 ("Et ceux qui prient derrière lui disent seulement la seconde.", .9)]),
dict(p=5, h="Une pause, debout", e=[
 dict(t="cit", q=1, a="وَتَسْتَوِي قَائِمًا مُطْمَئِنًّا", f="« une immobilité sereine et soutenue »")],
 s=C % 34, d=[
 ("Ne te presse pas.", .5),
 ("Tu te tiens bien droit, et tu restes un moment sans bouger, calmement.", .6),
 ("La prière n'est pas une course.", .9)]),
dict(p=5, h="Tout, dans l'ordre", e=[
 dict(t="gril", q=0, m=[["takbir", 1, 0, "1. On entre"], ["debout", 2, 0, "2. On récite"], ["ruku2", 3, 0, "3. On s'incline"], ["debout", 4, 0, "4. On se relève"]])],
 s="Résumé de la leçon. " + R + ", chapitre 10, p. 33-34", d=[
 ("Refaisons tout, dans l'ordre.", .5),
 ("Un. On lève les mains, et on dit que Dieu est le plus Grand.", .7),
 ("Deux. Debout, on récite la première sourate, puis une autre.", .7),
 ("Trois. On s'incline, le dos bien droit.", .7),
 ("Quatre. On se relève, et on reste un moment debout.", .9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Quelle phrase ouvre la prière ?", y="اللَّهُ أَكْبَرُ"),
 dict(t="qu", q=3, r=4, x="Quelle sourate récite-t-on en premier ?", y="الفَاتِحَة"),
 dict(t="qu", q=5, r=6, x="Comment est le dos quand on s'incline ?", y="Bien droit")],
 s="Réponses : رِسَالَة, chapitre 10, p. 33", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Quelle phrase ouvre la prière ?", 4.0), ("اللَّهُ أَكْبَرُ.", .8),
 ("Deuxième question. Quelle sourate récite-t-on en premier ?", 4.0), ("C'est الفَاتِحَة.", .8),
 ("Troisième question. Comment est le dos quand on s'incline ?", 4.0), ("Bien droit.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Réécouter la première sourate, chaque jour"),
 dict(t="pt", q=2, x="S'entraîner : debout, incliné, debout"),
 dict(t="suite", q=3, n="Leçon 13", x="Chapitre 10, suite : la prosternation")],
 s=C % "33-34", d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Réécoute la première sourate chaque jour, et répète-la, verset par verset.", .5),
 ("Entraîne-toi aussi aux gestes : debout, incliné, puis debout.", .6),
 ("Dans la leçon treize, nous apprendrons la prosternation.", .6),
 ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)])]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 10**
> وَتَرْفَعُ يَدَيْكَ حَذْوَ مَنْكِبَيْكَ أَوْ دُونَ ذَلِكَ
> قَرَأْتَ جَهْرًا بِأُمِّ القُرْآنِ
> لَا تَسْتَفْتِحْ بِبِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ فِي أُمِّ القُرْآنِ وَلَا فِي السُّورَةِ الَّتِي بَعْدَهَا
> فَقُلْ آمِينَ إِنْ كُنْتَ وَحْدَكَ أَوْ خَلْفَ إِمَامٍ وَتُخْفِيهَا
> ثُمَّ تَقْرَأُ سُورَةً مِنْ طِوَالِ المُفَصَّلِ
> كَبَّرْتَ فِي انْحِطَاطِكَ لِلرُّكُوعِ فَتُمَكِّنُ يَدَيْكَ مِنْ رُكْبَتَيْكَ وَتُسَوِّي ظَهْرَكَ مُسْتَوِيًا
> سُبْحَانَ رَبِّيَ العَظِيمِ وَبِحَمْدِهِ
> سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ ثُمَّ تَقُولُ اللَّهُمَّ رَبَّنَا وَلَكَ الحَمْدُ إِنْ كُنْتَ وَحْدَكَ
> وَتَسْتَوِي قَائِمًا مُطْمَئِنًّا

**Coran 1:2** (traduction Hamidullah ; récitation des versets 2 à 7)
> ٱلۡحَمۡدُ لِلَّهِ رَبِّ ٱلۡعَٰلَمِينَ'''
RELECTEUR = '''- **À vérifier en priorité** : les bras après le takbîr. Le chapitre n'en parle pas. La leçon dit qu'il existe deux façons (le long du corps, ou les mains posées l'une sur l'autre) et renvoie à l'imam. Faut-il enseigner les bras le long du corps ?
- La phrase « au nom de Dieu… » n'est pas dite avant la première sourate, comme dans le livre. La leçon ajoute « c'est un autre avis » pour ceux qui la disent.
- « Commence avec une petite sourate » est de nous.
- L'explication de la direction (La Mecque, la boussole) est de nous ; le livre emploie seulement le mot القِبْلَة ici.
- L'imam et le mot آمِينَ : le livre donne un détail et une divergence, non repris dans la leçon. Faut-il les ajouter ?
- La formule de l'inclinaison est formée de deux enregistrements du même lecteur, joints entre deux mots. Est-elle bien dite ?
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
