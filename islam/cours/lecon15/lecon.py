# Leçon 15. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : voix libres (outils/formules_libres.py). Gestes : dessins sans visage (cours/dessins.js).
NUMERO, TITRE = 15, "Les prières en plus"
PLAN = ['Rappel', 'Autour des cinq prières', 'Avant de dormir', 'La nuit', 'À la mosquée']
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C = "رِسَالَة, chapitre 10, p. %s. " + B
SAL, BI = "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
FALAQ = [["قُلْ أَعُوذُ بِرَبِّ الفَلَقِ", 0.7, "Dis: «Je cherche protection auprès du Seigneur de l'aube naissante"], ["مِنْ شَرِّ مَا خَلَقَ", 5.7, "contre le mal des êtres qu'Il a créés"],
 ["وَمِنْ شَرِّ غَاسِقٍ إِذَا وَقَبَ", 10.6, "contre le mal de l'obscurité quand elle s'approfondit"], ["وَمِنْ شَرِّ النَّفَّاثَاتِ فِي العُقَدِ", 17.3, "contre le mal de celles qui soufflent [les sorcières] sur les nœuds"], ["وَمِنْ شَرِّ حَاسِدٍ إِذَا حَسَدَ", 24.8, "et contre le mal de l'envieux quand il envie»"]]
NAS = [["قُلْ أَعُوذُ بِرَبِّ النَّاسِ", 0.5, "Dis: «Je cherche protection auprès du Seigneur des hommes"], ["مَلِكِ النَّاسِ", 6.4, "Le Souverain des hommes"], ["إِلَٰهِ النَّاسِ", 10.6, "Dieu des hommes"],
 ["مِنْ شَرِّ الوَسْوَاسِ الخَنَّاسِ", 15.1, "contre le mal du mauvais conseiller, furtif"], ["الَّذِي يُوَسْوِسُ فِي صُدُورِ النَّاسِ", 23.0, "qui souffle le mal dans les poitrines des hommes"], ["مِنَ الجِنَّةِ وَالنَّاسِ", 30.8, "qu'il (le conseiller) soit un djinn, ou un être humain»"]]
T = [
dict(p=0, e=[dict(t="mot", q=0, a=BI, f="Bienvenue dans la quinzième leçon")], d=[
 (SAL + ".", .5),
 ("Bienvenue dans cette quinzième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 15", x="Les prières en plus", s="Lecture guidée de la رِسَالَة, chapitre 10")], d=[
 ("Cinq prières sont obligatoires. Mais on peut en faire d'autres, par amour, pour se rapprocher de اللَّه, سُبْحَانَهُ وَتَعَالَى.", .5),
 ("Ce sont les prières en plus. Voyons lesquelles, et à quel moment.", .9)]),
dict(p=1, h="Rappel de la leçon 14", e=[
 dict(t="qu", q=1, r=2, x="Combien de tours a la prière de midi ?", y="Quatre"),
 dict(t="qu", q=3, r=4, x="À l'aube : voix haute ou voix basse ?", y="Voix haute")],
 s="رِسَالَة, chapitre 10, p. 33 et 36", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Combien de tours a la prière de midi ?", 4.0), ("Quatre.", .8),
 ("À l'aube, récite-t-on à voix haute ou à voix basse ?", 4.0), ("À voix haute.", .9)]),
dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=1, a="النَّوَافِل", f="les prières en plus"), dict(t="rep", q=4)],
 s="Mot tiré du livre, رِسَالَة, titre du chapitre 10", d=[
 ("Ces prières ont un nom.", .5),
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
dict(p=2, h="Dans la journée", e=[
 dict(t="lig", q=0, a="الظُّهْر", f="Après la prière de midi", s="4 tours, deux par deux"),
 dict(t="lig", q=1, a="العَصْر", f="Avant celle de l'après-midi", s="4 tours, deux par deux"),
 dict(t="lig", q=2, a="المَغْرِب", f="Après le coucher du soleil", s="2 tours, ou plus")],
 s=C % 37, d=[
 ("Après la prière de midi, il est recommandé de prier quatre tours, deux par deux.", .6),
 ("Avant celle de l'après-midi, quatre tours aussi.", .6),
 ("Après celle du coucher du soleil, deux tours. Et si tu en fais six, c'est très bien.", .6),
 ("Tu débutes ? Garde d'abord bien les cinq prières. Le reste viendra après.", .9)]),
dict(p=2, h="Quand s'arrêter ?", g=[["aubeFin", 0]], e=[
 dict(t="geste", q=1, a="وَلَا صَلَاةَ نَافِلَةً بَعْدَ الفَجْرِ<br>إِلَّا رَكْعَتَا الفَجْرِ إِلَى طُلُوعِ الشَّمْسِ", f="« Il n'y a pas de prière surérogatoire après le fajr »… « en dehors des deux rak'a-s du fajr »")],
 s=C % 38, d=[
 ("Il y a aussi un moment où l'on ne fait pas de prière en plus.", .5),
 ("Quand l'aube est là, on fait seulement les deux petits tours, puis la prière obligatoire. Ensuite, on attend que le soleil soit levé.", .9)]),
dict(p=3, h="Après la prière de la nuit", e=[
 dict(t="lig", q=1, a="الشَّفْع", f="La paire", s="au moins 2 tours"),
 dict(t="lig", q=2, a="الوِتْر", f="L'impair", s="1 seul tour, pour finir"), dict(t="rep", q=4)],
 s=C % "37-38", d=[
 ("Troisième partie. Après la prière de la nuit, on termine sa journée avec deux petites prières.", .5),
 ("La première s'appelle الشَّفْع. Elle a deux tours, avec le salut à la fin.", .7),
 ("La seconde s'appelle الوِتْر. Elle a un seul tour. C'est la seule prière comme cela.", .7),
 ("On les récite à voix haute.", .5),
 ("Répète : الشَّفْع.", 3.0), ("الوِتْر.", 3.0)]),
dict(p=3, h="Que réciter ?", e=[
 dict(t="pt", q=1, x="La paire, premier tour : la sourate 87"),
 dict(t="pt", q=2, x="La paire, second tour : la sourate 109"),
 dict(t="pt", q=3, x="L'impair : les sourates 112, 113 et 114")],
 s=C % 38 + ". Numéros des sourates donnés par le traducteur", d=[
 ("Dans chaque tour, on commence toujours par la première sourate. Puis on ajoute :", .5),
 ("Dans le premier tour de la paire, la sourate quatre-vingt-sept.", .6),
 ("Dans le second, la sourate cent neuf.", .6),
 ("Et dans le tour impair, les trois dernières sourates du Coran, l'une après l'autre.", .6),
 ("Tu connais déjà la cent douze, depuis la leçon deux. Écoutons les deux autres.", .9)]),
dict(p=3, h="La sourate 113", e=[
 dict(t="appel", q=0, k="r113001-113005", m=FALAQ)],
 s="Coran, sourate 113, versets 1 à 5. Trad. M. Hamidullah", d=[
 ("On y demande à Dieu de nous protéger du mal.", .8),
 ("@113001-113005", 1.2)]),
dict(p=3, h="La sourate 114", e=[
 dict(t="appel", q=0, k="r114001-114006", m=NAS)],
 s="Coran, sourate 114, versets 1 à 6. Trad. M. Hamidullah", d=[
 ("Et voici la dernière sourate du Coran. On y demande la protection contre les mauvaises pensées.", .8),
 ("@114001-114006", 1.2)]),
dict(p=4, h="Prier la nuit", g=[["nuit", 0]], e=[
 dict(t="geste", q=1, a="وَأَفْضَلُ اللَّيْلِ آخِرُهُ فِي القِيَامِ", f="« La meilleure partie de la nuit pour les dévotions, c'est la fin. »"),
 dict(t="pt", q=2, x="« douze rak'a-s, ou dix », puis un tour impair")],
 s=C % 38, d=[
 ("Quatrième partie. Quand tout le monde dort, certains se lèvent pour prier.", .5),
 ("Le meilleur moment, c'est la fin de la nuit, juste avant l'aube.", .6),
 ("مُحَمَّد صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ priait ainsi, la nuit : dix ou douze tours, puis un seul pour finir.", .9)]),
dict(p=4, h="Et si je ne me réveille pas ?", e=[
 dict(t="pt", q=1, x="Tu te réveilles facilement : garde l'impair pour la fin de la nuit"),
 dict(t="pt", q=2, x="Tu n'es pas sûr : « qu'il fasse le witr »… « dès le début de la nuit »"),
 dict(t="pt", q=3, x="« il ne recommencera pas le witr »")],
 s=C % 38, d=[
 ("Quand faire la prière impaire ?", .5),
 ("Si tu es sûr de te réveiller, garde-la pour la fin de la nuit. C'est mieux.", .6),
 ("Si tu n'es pas sûr, fais-la avant de dormir.", .6),
 ("Et si tu te réveilles quand même ? Tu peux prier encore, deux tours par deux tours. Mais tu ne refais pas l'impair.", .9)]),
dict(p=4, h="Si on l'a oubliée", e=[
 dict(t="cit", q=0, a="وَلَا يَقْضِي الوِتْرَ مَنْ ذَكَرَهُ بَعْدَ أَنْ صَلَّى الصُّبْحَ", f="« Quand on a oublié le witr, on ne le fait pas à titre compensatoire après la prière du ṣubḥ. »")],
 s=C % 38, d=[
 ("Tu as oublié la prière impaire, et tu as déjà fait celle de l'aube ? Alors, c'est passé : on ne la rattrape pas.", .9)]),
dict(p=5, h="En entrant à la mosquée", g=[["minaret", 0]], e=[
 dict(t="geste", q=1, a="وَمَنْ دَخَلَ المَسْجِدَ عَلَى وُضُوءٍ<br>فَلَا يَجْلِسْ حَتَّى يُصَلِّيَ رَكْعَتَيْنِ", f="Il « ne s'assoira pas avant d'avoir fait deux rak'a-s »"),
 dict(t="pt", q=3, x="« s'il s'agit d'un moment où il est permis de faire une prière surérogatoire »")],
 s=C % 38, d=[
 ("Cinquième partie. Tu entres dans une mosquée, et tu as tes ablutions.", .5),
 ("Avant de t'asseoir, tu pries deux tours.", .6),
 ("C'est une belle façon de saluer ce lieu.", .5),
 ("On le fait seulement si c'est un moment où les prières en plus sont permises.", .9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Combien de tours a الوِتْر ?", y="Un seul"),
 dict(t="qu", q=3, r=4, x="Quel est le meilleur moment de la nuit pour prier ?", y="La fin de la nuit"),
 dict(t="qu", q=5, r=6, x="Que fait-on en entrant à la mosquée, avant de s'asseoir ?", y="Deux tours de prière")],
 s="Réponses : رِسَالَة, chapitre 10, p. 38", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Combien de tours a الوِتْر ?", 4.0), ("Un seul.", .8),
 ("Deuxième question. Quel est le meilleur moment de la nuit pour prier ?", 4.0), ("La fin de la nuit.", .8),
 ("Troisième question. Que fait-on en entrant à la mosquée, avant de s'asseoir ?", 4.0), ("On prie deux tours.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Apprendre la sourate 113 ou la sourate 114"),
 dict(t="pt", q=2, x="Essayer la paire et l'impair, après la prière de la nuit"),
 dict(t="suite", q=3, n="Leçon 16", x="Chapitre 11 : prier derrière un imam")],
 s="رِسَالَة, chapitres 10 et 11, p. 38-39. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Apprends une des deux sourates que tu viens d'entendre.", .5),
 ("Et essaie la paire et l'impair, un soir, après la prière de la nuit.", .6),
 ("Dans la leçon seize, tu apprendras à prier derrière un imam.", .6),
 ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 10**
> وَيَرْكَعُ رَكْعَتَيِ الفَجْرِ قَبْلَ صَلَاةِ الصُّبْحِ بَعْدَ الفَجْرِ
> وَلَا صَلَاةَ نَافِلَةً بَعْدَ الفَجْرِ إِلَّا رَكْعَتَا الفَجْرِ إِلَى طُلُوعِ الشَّمْسِ
> ثُمَّ يُصَلِّي الشَّفْعَ وَالوِتْرَ جَهْرًا وَكَذَلِكَ يُسْتَحَبُّ فِي نَوَافِلِ اللَّيْلِ الإِجْهَارُ
> وَأَفْضَلُ اللَّيْلِ آخِرُهُ فِي القِيَامِ
> وَلَا يَقْضِي الوِتْرَ مَنْ ذَكَرَهُ بَعْدَ أَنْ صَلَّى الصُّبْحَ
> وَمَنْ دَخَلَ المَسْجِدَ عَلَى وُضُوءٍ فَلَا يَجْلِسْ حَتَّى يُصَلِّيَ رَكْعَتَيْنِ

**Coran 113:1** (traduction Hamidullah ; récitation des versets 1 à 5)
> قُلۡ أَعُوذُ بِرَبِّ ٱلۡفَلَقِ

**Coran 114:1** (traduction Hamidullah ; récitation des versets 1 à 6)
> قُلۡ أَعُوذُ بِرَبِّ ٱلنَّاسِ'''
RELECTEUR = '''- **À vérifier en priorité** : les prières en plus la nuit. Le texte arabe recommande la voix haute la nuit et la voix basse le jour ; la traduction imprimée écrit l'inverse pour la nuit. La leçon parle seulement de la voix haute pour الشَّفْع et الوِتْر, sur laquelle les deux sont d'accord.
- « On les fait deux tours par deux tours » : le livre le dit pour midi, l'après-midi et la nuit. Est-ce juste pour toutes ?
- « C'est une belle façon de saluer ce lieu » et « garde d'abord bien les cinq prières » sont de nous.
- « C'est la seule prière comme cela » (un seul tour) est de nous.
- Le livre permet de prier la nuit manquée entre l'aube et la prière de l'aube ; la leçon ne le dit pas. Il parle aussi de celui qui a prié les deux tours de l'aube chez lui avant de venir à la mosquée (divergence) ; la leçon ne le dit pas.
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
