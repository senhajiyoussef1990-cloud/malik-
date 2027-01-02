# Leçon 15. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : voix libres (outils/formules_libres.py). Gestes : dessins sans visage (cours/dessins.js).
from communs import *
neuf()
NUMERO, TITRE = 15, "Les cinq prières, une par une"
PLAN = ["Rappel", "L'aube et midi", "L'après-midi et le soir", "La nuit", "Bien réciter"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C = "رِسَالَة, chapitre 10, p. %s. " + B
SAL, BI = "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
QADR = [["إِنَّا أَنْزَلْنَاهُ فِي لَيْلَةِ القَدْرِ", 0.6, "Nous l'avons certes, fait descendre (le Coran) pendant la nuit d'Al-Qadr"], ["وَمَا أَدْرَاكَ مَا لَيْلَةُ القَدْرِ", 10.1, "Et qui te dira ce qu'est la nuit d'Al-Qadr"],
 ["لَيْلَةُ القَدْرِ خَيْرٌ مِنْ أَلْفِ شَهْرٍ", 17.4, "La nuit d'Al-Qadr est meilleure que mille mois"], ["تَنَزَّلُ المَلَائِكَةُ وَالرُّوحُ فِيهَا بِإِذْنِ رَبِّهِمْ مِنْ كُلِّ أَمْرٍ", 24.8, "Durant celle-ci descendent les Anges ainsi que l'Esprit, par permission de leur Seigneur pour tout ordre"],
 ["سَلَامٌ هِيَ حَتَّى مَطْلَعِ الفَجْرِ", 38.5, "Elle est paix et salut jusqu'à l'apparition de l'aube"]]
T = [
dict(p=0, e=[dict(t="mot", q=0, a=BI, f="Bienvenue dans la quinzième leçon")], d=[
 (SAL + ".", .5),
 ("Bienvenue dans cette quinzième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 15", x="Les cinq prières,<br>une par une", s="Lecture guidée de la رِسَالَة, chapitre 10")], d=[
 ("Tu connais maintenant la prière de l'aube, du début à la fin.", .5),
 ("Bonne nouvelle : les quatre autres se font presque de la même façon. Voyons ce qui change.", .9)]),
dict(p=1, h="Rappel de la leçon 14", e=[
 dict(t="qu", q=1, r=2, x="Comment s'appellent les paroles que l'on dit assis ?", y="التَّشَهُّد"),
 dict(t="qu", q=3, r=4, x="Quels mots terminent la prière ?", y="السَّلَامُ عَلَيْكُمْ")],
 s="رِسَالَة, chapitre 10, p. 35-36", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Comment s'appellent les paroles que l'on dit assis ?", 4.0), ("C'est التَّشَهُّد.", .8),
 ("Quels mots terminent la prière ?", 4.0), ("السَّلَامُ عَلَيْكُمْ.", .9)]),
dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=1, a="النَّوَافِل", f="les prières en plus"), dict(t="rep", q=4)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 10", d=[
 ("Deuxième partie. Autour des cinq prières, tu peux prier en plus. Ces prières ont un nom.", .5),
 ("النَّوَافِل.", .7),
 ("Elles ne sont pas obligatoires. Si tu les fais, c'est un bien en plus.", .6),
 ("On les fait deux tours par deux tours, avec le salut à la fin.", .6),
 ("Répète : النَّوَافِل.", 3.0)]),
dict(p=2, h="Avant la prière de l'aube", g=[["aube", 0]], e=[
 dict(t="geste", q=0, a="وَيَرْكَعُ رَكْعَتَيِ الفَجْرِ قَبْلَ صَلَاةِ الصُّبْحِ بَعْدَ الفَجْرِ", f="On les fait « avant la prière du ṣubḥ et après l'aube »"),
 dict(t="pt", q=1, x="« il récitera à voix basse la première sourate du Coran »")],
 s=C % 36, d=[
 ("La première est à l'aube. Quand l'aube est apparue, avant la prière obligatoire, on prie deux tours.", .6),
 ("Ils sont courts : dans chacun, on récite seulement la première sourate, à voix basse.", .9)]),
dict(p=2, h="La prière de midi", e=[
 dict(t="mot", q=1, a="الظُّهْر", f="4 tours, à voix basse"),
 dict(t="pt", q=3, x="Des sourates longues, comme à l'aube, « ou un peu moins »")],
 s=C % 36, d=[
 ("Prenons maintenant les prières une par une. À midi, il y a quatre tours.", .5),
 ("الظُّهْر.", .7),
 ("Tout se récite à voix basse.", .6),
 ("Dans les deux premiers tours, on récite des sourates assez longues, comme à l'aube, ou un peu moins.", .9)]),
dict(p=2, h="La pause du milieu", g=[["assisF", 0]], e=[
 dict(t="geste", q=1, a="وَيَتَشَهَّدُ فِي الجَلْسَةِ الأُولَى", f="« Dans la première position assise, il dira le tašahhud »"),
 dict(t="pt", q=3, x="« Puis, il se lèvera et ne récitera le takbîr que quand il sera tout à fait dans la position debout. »")],
 s=C % 36, d=[
 ("Quand la prière a trois ou quatre tours, on s'assoit au milieu, après le deuxième.", .6),
 ("On dit les paroles que tu as apprises, jusqu'à la fin de l'attestation de foi. Mais on ne fait pas encore le salut.", .7),
 ("On se lève.", .5),
 ("Et une fois bien debout, pas avant, on dit :", .4),
 ("اللَّهُ أَكْبَرُ.", .7),
 ("Derrière un imam, attends qu'il ait dit cette phrase. Ensuite, lève-toi, et dis-la à ton tour.", .9)]),
dict(p=2, h="Les tours qui restent", e=[
 dict(t="cit", q=0, a="وَفِي الأَخِيرَتَيْنِ بِأُمِّ القُرْآنِ وَحْدَهَا سِرًّا", f="« Pour les deux dernières rak'a-s, il récitera la première sourate seulement et à voix basse. »")],
 s=C % 36, d=[
 ("Dans le troisième et le quatrième tour, c'est plus court.", .6),
 ("On récite seulement la première sourate, à voix basse. Pas d'autre sourate après.", .7),
 ("À la fin du dernier tour, on s'assoit, on dit les paroles, et cette fois, on fait le salut.", .9)]),
tb(2, "Autour de la prière de l'après-midi", C % 37, [
 pt(0, "Après la prière de midi : « quatre rak'a-s avec prononcé de la formule du salut final après chaque groupe de deux »"),
 pt(1, "« recommandées avant la prière » de l'après-midi")], [
 "Après la prière de midi, il est recommandé de prier quatre tours, deux par deux.",
 "Avant celle de l'après-midi, quatre tours aussi."]),
dict(p=3, h="La prière de l'après-midi", e=[
 dict(t="mot", q=0, a="العَصْر", f="4 tours, à voix basse"),
 dict(t="pt", q=2, x="« une des sourates courtes »")],
 s=C % 37, d=[
 ("Troisième partie. Voici la prière de l'après-midi. العَصْر.", .7),
 ("On fait exactement comme à midi, à voix basse.", .6),
 ("Mais on choisit des sourates courtes. Par exemple, celle que tu vas entendre.", .9)]),
dict(p=4, h="Une sourate courte", e=[
 dict(t="appel", q=0, k="r097001-097005", m=QADR)],
 s="Coran, sourate 97, versets 1 à 5. Trad. M. Hamidullah", d=[
 ("Voici la sourate quatre-vingt-dix-sept. Elle parle de la nuit où le Coran est descendu.", .8),
 ("@097001-097005", 1.2)]),
dict(p=3, h="La prière du coucher du soleil", e=[
 dict(t="mot", q=0, a="المَغْرِب", f="3 tours"),
 dict(t="pt", q=1, x="Les deux premiers à voix haute, avec « une sourate parmi les sourates courtes »"),
 dict(t="pt", q=2, x="« Dans la troisième, il récitera seulement la première sourate du Coran. »")],
 s=C % 37, d=[
 ("المَغْرِب.", .7),
 ("Les deux premiers tours sont à voix haute, avec une sourate courte.", .6),
 ("Dans le troisième, on récite seulement la première sourate.", .9)]),
tb(3, "Après le coucher du soleil", C % 37, [
 pt(0, "« deux rak'a-s surérogatoires », « six rak'a-s » : « cela est excellent »")], [
 "Après celle du coucher du soleil, deux tours. Et si tu en fais six, c'est très bien.",
 "Tu débutes ? Garde d'abord bien les cinq prières. Le reste viendra après."]),
dict(p=4, h="La prière de la nuit", e=[
 dict(t="mot", q=0, a="العِشَاء", f="4 tours"),
 dict(t="pt", q=1, x="Les deux premiers à voix haute ; la sourate « sera un peu plus longue que celle du » milieu d'après-midi"),
 dict(t="pt", q=2, x="Les deux derniers : la première sourate, « à voix basse »")],
 s=C % 37, d=[
 ("Quatrième partie. Voici la prière de la nuit. العِشَاء.", .7),
 ("Les deux premiers tours sont à voix haute. La sourate est un peu plus longue que celle de l'après-midi.", .6),
 ("Les deux derniers sont à voix basse, avec la première sourate seulement.", .9)]),
dict(p=4, h="Autour de la prière de la nuit", e=[
 dict(t="cit", q=0, a="وَيُكْرَهُ النَّوْمُ قَبْلَهَا وَالحَدِيثُ بَعْدَهَا لِغَيْرِ ضَرُورَةٍ", f="Il n'est pas bien « de dormir avant »… « et de causer après, s'il n'y a pas nécessité de le faire »")],
 s=C % 37, d=[
 ("Un conseil. Évite de dormir avant la prière de la nuit : tu risques de la manquer.", .6),
 ("Et après, évite de bavarder sans besoin. Va te reposer, car l'aube arrive vite.", .9)]),
dict(p=4, h="Tout, sur une page", e=[
 dict(t="lig", q=0, a="الصُّبْح", f="2 tours, voix haute", s="sourates longues"),
 dict(t="lig", q=1, a="الظُّهْر", f="4 tours, voix basse", s="sourates assez longues"),
 dict(t="lig", q=2, a="العَصْر", f="4 tours, voix basse", s="sourates courtes"),
 dict(t="lig", q=3, a="المَغْرِب", f="3 tours, voix haute au début", s="sourates courtes"),
 dict(t="lig", q=4, a="العِشَاء", f="4 tours, voix haute au début", s="un peu plus longues que l'après-midi")],
 s="Résumé de la leçon. " + R + ", chapitre 10, p. 36-37", d=[
 ("Voici tout sur une seule page. À l'aube, deux tours, à voix haute.", .6),
 ("À midi, quatre tours, à voix basse.", .6),
 ("L'après-midi, quatre tours, à voix basse aussi.", .6),
 ("Au coucher du soleil, trois tours. Les deux premiers sont à voix haute.", .6),
 ("Et la nuit, quatre tours. Les deux premiers sont à voix haute.", .6),
 ("Fais une photo de cet écran : elle t'aidera les premiers jours.", 3.0)]),
dict(p=5, h="À voix basse", e=[
 dict(t="cit", q=2, a="هِيَ بِتَحْرِيكِ اللِّسَانِ بِالتَّكَلُّمِ بِالقُرْآنِ", f="« en remuant la langue pour prononcer les paroles coraniques »")],
 s=C % 37, d=[
 ("Cinquième partie : bien réciter. Dans certaines prières, on récite à voix haute. Dans d'autres, à voix basse.", .6),
 ("À voix basse, cela ne veut pas dire dans sa tête.", .6),
 ("Ta langue bouge, et tu prononces vraiment les mots, tout doucement.", .9)]),
dict(p=5, h="À voix haute", e=[
 dict(t="cit", q=0, a="فَأَنْ يُسْمِعَ نَفْسَهُ وَمَنْ يَلِيهِ إِنْ كَانَ وَحْدَهُ", f="« se faire entendre à lui-même sa propre voix et à la faire entendre à ses voisins immédiats »"),
 dict(t="pt", q=2, x="« La femme, dans la récitation à haute voix, doit avoir le verbe moins haut que l'homme. »")],
 s=C % 37, d=[
 ("À voix haute, tu t'entends toi-même, et la personne juste à côté de toi t'entend aussi.", .6),
 ("Il ne s'agit pas de crier.", .6),
 ("La femme récite aussi, mais moins fort que l'homme.", .9)]),
dict(p=5, h="Pour la femme", e=[
 dict(t="cit", q=0, a="وَهِيَ فِي هَيْأَةِ الصَّلَاةِ مِثْلُهُ", f="« Pour les positions de la prière, elle fait comme l'homme »"),
 dict(t="pt", q=1, x="« elle doit se ramasser sur elle-même », assise et prosternée")],
 s=C % 37, d=[
 ("La femme fait les mêmes gestes que l'homme.", .6),
 ("Il y a une différence : elle garde les bras et les jambes plus près du corps, quand elle est assise et quand elle se prosterne.", .9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Combien de tours a la prière du coucher du soleil ?", y="Trois"),
 dict(t="qu", q=3, r=4, x="Midi : voix haute ou voix basse ?", y="Voix basse"),
 dict(t="qu", q=5, r=6, x="Que récite-t-on dans les deux derniers tours ?", y="La première sourate seulement")],
 s="Réponses : رِسَالَة, chapitre 10, p. 36-37", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Combien de tours a la prière du coucher du soleil ?", 4.0), ("Trois.", .8),
 ("Deuxième question. À midi, récite-t-on à voix haute ou à voix basse ?", 4.0), ("À voix basse.", .8),
 ("Troisième question. Que récite-t-on dans les deux derniers tours ?", 4.0), ("La première sourate seulement.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Apprendre le nombre de tours des cinq prières"),
 dict(t="pt", q=2, x="Commencer à prier, même avec une feuille à côté de soi"),
 dict(t="suite", q=3, n="Leçon 16", x="Chapitre 10, fin : les prières en plus")],
 s=C % "36-38", d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Apprends le nombre de tours des cinq prières.", .5),
 ("Et commence à prier, sans attendre de tout savoir par cœur. Au début, une feuille à côté de toi peut t'aider.", .6),
 ("اللَّه, سُبْحَانَهُ وَتَعَالَى, connaît ton effort. Dans la leçon seize, nous verrons les prières que l'on fait en plus.", .6),
 ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)])]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 10**
> هِيَ بِتَحْرِيكِ اللِّسَانِ بِالتَّكَلُّمِ بِالقُرْآنِ
> فَأَنْ يُسْمِعَ نَفْسَهُ وَمَنْ يَلِيهِ إِنْ كَانَ وَحْدَهُ
> وَفِي الأَخِيرَتَيْنِ بِأُمِّ القُرْآنِ وَحْدَهَا سِرًّا وَيَتَشَهَّدُ فِي الجَلْسَةِ الأُولَى
> وَهِيَ فِي هَيْأَةِ الصَّلَاةِ مِثْلُهُ
> وَيُكْرَهُ النَّوْمُ قَبْلَهَا وَالحَدِيثُ بَعْدَهَا لِغَيْرِ ضَرُورَةٍ

**Coran 97:1** (traduction Hamidullah ; récitation des versets 1 à 5)
> إِنَّآ أَنزَلۡنَٰهُ فِي لَيۡلَةِ ٱلۡقَدۡرِ'''
RELECTEUR = '''- **À vérifier en priorité** : le résumé des cinq prières (nombre de tours, voix, longueur des sourates).
- « Même avec une feuille à côté de soi » : est-ce un bon conseil pour un débutant ? Il est de nous.
- « Tu risques de la manquer » et « l'aube arrive vite » : les raisons sont de nous, le livre donne seulement la règle.
- La prière en groupe (celui qui suit l'imam) sera vue dans la leçon sur l'imam, chapitre 11.
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
