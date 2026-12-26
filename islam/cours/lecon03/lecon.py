# Leçon 3. Mêmes règles : tout vient du livre, avec la page. Versets : Saad Al-Ghamidi. Shahada et prière sur le Prophète : Hamad Al-Duraihim (outils/formules.py).
NUMERO, TITRE = 3, "La parole de Dieu et ses envoyés"
PLAN = ["Rappel", "La parole de Dieu", "Les envoyés", "Le dernier Prophète", "La shahada"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C1 = "رِسَالَة, chapitre 1, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la troisième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("Te voilà déjà à la troisième leçon. Bravo pour tes efforts !", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 3", x="La parole de Dieu<br>et ses envoyés", s="Lecture guidée de la رِسَالَة, suite du chapitre 1")], d=[
 ("Nous continuons le premier chapitre de notre livre, celui de la foi.", .5),
 ("À la fin de cette leçon, tu comprendras la شَهَادَة tout entière, et tu apprendras à la dire en arabe.", .9)]),

dict(p=1, h="Rappel de la leçon 2", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire لَا إِلَٰهَ إِلَّا اللَّهُ ?", y="Il n'y a d'autre divinité que Dieu"),
 dict(t="qu", q=3, r=4, x="Combien d'articles la foi compte-t-elle ?", y="Six")],
 s="رِسَالَة, chapitre 9, p. 32, et chapitre 1, p. 13", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire cette phrase : لَا إِلَٰهَ إِلَّا اللَّهُ ?", 4.0), ("Il n'y a d'autre divinité que Dieu.", .8),
 ("Et combien d'articles la foi compte-t-elle ?", 4.0),
 ("Six. Dieu, ses anges, ses livres, ses messagers, le Jour Dernier et la prédestination. Aujourd'hui, nous étudions les livres et les messagers.", .9)]),

dict(p=2, h="Dieu parle", e=[
 dict(t="cit", q=1, a="كَلَّمَ مُوسَى بِكَلَامِهِ", f="« Il a parlé à Moïse avec Sa Parole. »")],
 s=C1 % 15, d=[
 ("Deuxième partie : la parole de Dieu. Le livre commence par un exemple.", .5),
 ("كَلَّمَ مُوسَى بِكَلَامِهِ.", .8),
 ("« Il a parlé à Moïse avec Sa Parole. »", .7),
 ("Moïse, que la paix soit sur lui, est un prophète. Dieu lui a parlé. La parole est donc un attribut de Dieu.", .9)]),
dict(p=2, h="Le Coran", e=[
 dict(t="cit", q=1, a="وَأَنَّ القُرْآنَ كَلَامُ اللَّهِ لَيْسَ بِمَخْلُوقٍ", f="« Le Coran est la parole de Dieu, non point créée. »")],
 s=C1 % 15, d=[
 ("Et le Coran ? Voici ce qu'il faut croire.", .4),
 ("وَأَنَّ القُرْآنَ كَلَامُ اللَّهِ لَيْسَ بِمَخْلُوقٍ.", .8),
 ("« Le Coran est la parole de Dieu, non point créée. »", .7),
 ("Le ciel, la terre, les hommes ont été créés. La parole de Dieu, non.", .5),
 ("C'est pourquoi le musulman lit le Coran avec tant de respect : ce n'est pas la parole d'un homme.", .9)]),
dict(p=2, h="À quoi sert ce Livre ?", e=[
 dict(t="cit", q=1, a="وَأَنْزَلَ عَلَيْهِ كِتَابَهُ الحَكِيمَ<br>وَشَرَحَ بِهِ دِينَهُ القَوِيمَ", f="« Dieu a révélé à son Prophète son Livre plein de sagesse. » « Par lui, il a expliqué sa religion bien établie, a dirigé les hommes dans la voie droite. »")],
 s=C1 % 17, d=[
 ("Un peu plus loin, l'auteur explique à quoi sert ce Livre.", .4),
 ("وَأَنْزَلَ عَلَيْهِ كِتَابَهُ الحَكِيمَ وَشَرَحَ بِهِ دِينَهُ القَوِيمَ.", .8),
 ("« Dieu a révélé à son Prophète son Livre plein de sagesse. »", .5),
 ("« Par lui, il a expliqué sa religion bien établie, a dirigé les hommes dans la voie droite. »", .7),
 ("Le Coran explique, et il guide.", .9)]),

dict(p=3, h="Pourquoi des envoyés ?", e=[
 dict(t="cit", q=1, a="البَاعِثُ الرُّسُلَ إِلَيْهِمْ لِإِقَامَةِ الحُجَّةِ عَلَيْهِمْ", f="« …qui leur a envoyé les Prophètes afin que ceux-ci engagent, par leur témoignage, la responsabilité des hommes. »")],
 s=C1 % 17, d=[
 ("Troisième partie : les envoyés. Pourquoi Dieu envoie-t-il des prophètes ?", .5),
 ("البَاعِثُ الرُّسُلَ إِلَيْهِمْ لِإِقَامَةِ الحُجَّةِ عَلَيْهِمْ.", .8),
 ("C'est lui « qui leur a envoyé les Prophètes afin que ceux-ci engagent, par leur témoignage, la responsabilité des hommes. »", .8),
 ("Autrement dit : quand le message est arrivé, personne ne peut plus dire : je ne savais pas.", .9)]),
dict(p=3, h="Un même message", e=[
 dict(t="cit", q=1, a="وَمَآ أَرۡسَلۡنَا مِن قَبۡلِكَ مِن رَّسُولٍ إِلَّا نُوحِيٓ إِلَيۡهِ أَنَّهُۥ لَآ إِلَٰهَ إِلَّآ أَنَا۠ فَٱعۡبُدُونِ ۝٢٥", f="« Et Nous n'avons envoyé avant toi aucun Messager à qui Nous n'ayons révélé : Point de divinité en dehors de Moi. Adorez-Moi donc. »", qf=2)],
 s="Coran, sourate 21, verset 25. Trad. M. Hamidullah", d=[
 ("Et quel était leur message ? Le Coran répond dans la sourate vingt et un.", .4),
 ("Écoute, en suivant le texte à l'écran.", .9),
 ("@021025", 1.2),
 ("En voici le sens : « Et Nous n'avons envoyé avant toi aucun Messager à qui Nous n'ayons révélé : Point de divinité en dehors de Moi. Adorez-Moi donc. »", 1.0),
 ("C'est exactement ce que nous avons appris dans la leçon deux. Tous les envoyés ont apporté le même message : un seul Dieu.", .9)]),
dict(p=3, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="رَسُول", f="envoyé, messager"), dict(t="rep", q=1)],
 s="Mot tiré du passage lu, رِسَالَة, chapitre 1", d=[
 ("Le mot de cette leçon est رَسُول. Il veut dire : envoyé, messager.", .8),
 ("Écoute, puis répète : رَسُول.", 3.0), ("Encore une fois : رَسُول.", 3.0),
 ("Tu entends la ressemblance avec le titre de notre livre ? الرِّسَالَة, c'est le message, la lettre que l'on envoie.", .9)]),

dict(p=4, h="Le dernier des prophètes", e=[
 dict(t="cit", q=1, a="ثُمَّ خَتَمَ الرِّسَالَةَ وَالنِّذَارَةَ وَالنُّبُوَّةَ بِمُحَمَّدٍ نَبِيِّهِ", f="« Il a clos la série des Prophètes et mis un terme à leur mission d'avertisseurs, avec Muhammad, son Prophète. »")],
 s=C1 % 17, d=[
 ("Quatrième partie. Qui est le dernier de ces envoyés ?", .5),
 ("ثُمَّ خَتَمَ الرِّسَالَةَ وَالنِّذَارَةَ وَالنُّبُوَّةَ بِمُحَمَّدٍ نَبِيِّهِ.", .8),
 ("Dieu « a clos la série des Prophètes et mis un terme à leur mission d'avertisseurs, avec مُحَمَّد, son Prophète. »", .6),
 ("Quand on cite son nom, on ajoute cette prière : صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ.", .6),
 ("Elle demande à Dieu de répandre sur lui ses bénédictions et de lui accorder le salut.", .9)]),
dict(p=4, h="Ce que dit le Coran", e=[
 dict(t="cit", q=0, a="مَّا كَانَ مُحَمَّدٌ أَبَآ أَحَدٖ مِّن رِّجَالِكُمۡ وَلَٰكِن رَّسُولَ ٱللَّهِ وَخَاتَمَ ٱلنَّبِيِّـۧنَۗ وَكَانَ ٱللَّهُ بِكُلِّ شَيۡءٍ عَلِيمٗا ۝٤٠", f="« Muhammad n'a jamais été le père de l'un de vos hommes, mais le messager de Dieu et le dernier des prophètes. » « Allah est Omniscient. »", qf=1)],
 s="Coran, sourate 33, verset 40. Traduction citée en note, رِسَالَة, p. 17 ; fin : M. Hamidullah", d=[
 ("La note du livre renvoie ici à un verset de la sourate trente-trois. Écoute.", .9),
 ("@033040", 1.2),
 ("En voici le sens : « مُحَمَّد n'a jamais été le père de l'un de vos hommes, mais le messager de Dieu et le dernier des prophètes. »", .6),
 ("Et le verset se termine ainsi : « اللَّه est Omniscient. » Il sait tout.", .7),
 ("Après lui, il n'y a donc plus de nouveau prophète.", .9)]),
dict(p=4, h="Sa mission", e=[
 dict(t="pt", q=1, x="« pour annoncer la bonne nouvelle »"),
 dict(t="pt", q=2, x="« pour avertir »"),
 dict(t="pt", q=3, x="« pour appeler à la religion de Dieu »"),
 dict(t="pt", q=4, x="« un lumineux flambeau »")],
 s=C1 % 17, d=[
 ("Quelle est sa mission ? Le livre reprend ici les mots du Coran.", .4),
 ("Dieu l'a envoyé « pour annoncer la bonne nouvelle. »", .5),
 ("« Pour avertir. »", .5),
 ("« Pour appeler à la religion de Dieu. »", .5),
 ("Et il le compare à « un lumineux flambeau » : une lumière qui montre le chemin.", .9)]),

dict(p=5, h="Serviteur et envoyé", e=[
 dict(t="lig", q=1, a="عَبْدُهُ", f="Son serviteur", s="Il adore Dieu : on ne l'adore pas"),
 dict(t="lig", q=2, a="وَرَسُولُهُ", f="et son envoyé", s="Il transmet le message de Dieu")],
 s="رِسَالَة, chapitre 10, p. 35. "+B, d=[
 ("Cinquième partie : la شَهَادَة. Tu connais déjà la première moitié. La seconde dit deux choses du Prophète.", .5),
 ("عَبْدُهُ. Son serviteur. Le Prophète adore Dieu. Lui-même, on ne l'adore pas.", .6),
 ("وَرَسُولُهُ. Et son envoyé. Il nous transmet le message de Dieu.", .6),
 ("Le livre traduit cette seconde moitié par ces mots : « Je témoigne que مُحَمَّد est son serviteur et son Envoyé. »", .9)]),
dict(p=5, h="La première moitié", e=[
 dict(t="mot", q=1, a="أَشْهَدُ أَنْ<br>لَا إِلَٰهَ إِلَّا اللَّهُ", f="« Je témoigne qu'il n'y a d'autre divinité que Dieu »"), dict(t="rep", q=1)],
 s="رِسَالَة, chapitre 9, p. 32. "+B, d=[
 ("Apprenons-la pas à pas. Si tu es ici par curiosité, tu peux simplement écouter. D'abord, la première moitié.", .6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ.", 5.0)]),
dict(p=5, h="La seconde moitié", e=[
 dict(t="mot", q=1, a="وَأَشْهَدُ أَنَّ مُحَمَّدًا<br>عَبْدُهُ وَرَسُولُهُ", f="« Je témoigne que Muhammad est son serviteur et son Envoyé »"), dict(t="rep", q=1)],
 s="رِسَالَة, chapitre 10, p. 35. "+B, d=[
 ("Puis la seconde moitié. Répète.", .6),
 ("وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 6.0)]),
dict(p=5, h="La shahada complète", e=[
 dict(t="mot", q=1, a="أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ<br>وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", f="Je témoigne qu'il n'y a d'autre divinité que Dieu,<br>et que Muhammad est son serviteur et son Envoyé")],
 s="رِسَالَة, chapitres 9 et 10, p. 32 et 35. Lecture : Hamad Al-Duraihim", d=[
 ("Maintenant, les deux moitiés ensemble. Écoute, puis répète.", .6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 9.0),
 ("Encore une fois.", .5),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 9.0)]),
dict(p=5, h="Où l'entend-on ?", e=[
 dict(t="pt", q=1, x="Dans la prière, en position assise : c'est le تَشَهُّد (chapitre 10, p. 35)"),
 dict(t="pt", q=3, x="Dans l'appel à la prière : « Muhammad est le Messager de Dieu » (chapitre 9, p. 32)")],
 s="رِسَالَة. "+B, d=[
 ("Tu retrouveras ces mots tous les jours.", .4),
 ("Dans la prière, quand on est assis. Ce passage s'appelle le تَشَهُّد. Il contient la شَهَادَة, mais c'est un autre mot.", .5),
 ("Le livre y ajoute, après la première moitié, que Dieu est unique et qu'il n'a point d'associé.", .6),
 ("Et dans l'appel à la prière, avec une fin un peu différente : « مُحَمَّد est le Messager de Dieu. » Le sens est le même.", .9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Le Coran est-il la parole d'un homme ?", y="Non, c'est la parole de Dieu"),
 dict(t="qu", q=3, r=4, x="Que veut dire le mot رَسُول ?", y="Envoyé, messager"),
 dict(t="qu", q=5, r=6, x="Y a-t-il un prophète après Muhammad ?", y="Non, il est le dernier")],
 s="Réponses : رِسَالَة, chapitre 1, p. 15 et 17", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Le Coran est-il la parole d'un homme ?", 4.0), ("Non. C'est la parole de Dieu.", .8),
 ("Deuxième question. Que veut dire le mot رَسُول ?", 4.0), ("Envoyé, messager.", .8),
 ("Troisième question. Y a-t-il un nouveau prophète après مُحَمَّد ?", 4.0), ("Non. Il est le dernier.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Répéter la shahada, moitié par moitié, puis en entier"),
 dict(t="pt", q=2, x="Retenir le mot رَسُول"),
 dict(t="suite", q=3, n="Leçon 4", x="Suite du chapitre 1 : le Jour Dernier")],
 s=C1 % "17-19", d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Répète la شَهَادَة, moitié par moitié, puis en entier.", .5),
 ("Et retiens le mot رَسُول.", .6),
 ("Dans la leçon quatre, nous parlerons du Jour Dernier.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Coran 21:25**
> وَمَآ أَرۡسَلۡنَا مِن قَبۡلِكَ مِن رَّسُولٍ إِلَّا نُوحِيٓ إِلَيۡهِ أَنَّهُۥ لَآ إِلَٰهَ إِلَّآ أَنَا۠ فَٱعۡبُدُونِ

**Coran 33:40**
> مَّا كَانَ مُحَمَّدٌ أَبَآ أَحَدٖ مِّن رِّجَالِكُمۡ وَلَٰكِن رَّسُولَ ٱللَّهِ وَخَاتَمَ ٱلنَّبِيِّـۧنَۗ وَكَانَ ٱللَّهُ بِكُلِّ شَيۡءٍ عَلِيمٗا

**Risâla, chapitre 1**
> كَلَّمَ مُوسَى بِكَلَامِهِ
> وَأَنَّ القُرْآنَ كَلَامُ اللَّهِ لَيْسَ بِمَخْلُوقٍ
> وَأَنْزَلَ عَلَيْهِ كِتَابَهُ الحَكِيمَ وَشَرَحَ بِهِ دِينَهُ القَوِيمَ
> البَاعِثُ الرُّسُلَ إِلَيْهِمْ لِإِقَامَةِ الحُجَّةِ عَلَيْهِمْ
> ثُمَّ خَتَمَ الرِّسَالَةَ وَالنِّذَارَةَ وَالنُّبُوَّةَ بِمُحَمَّدٍ نَبِيِّهِ

**Risâla, chapitres 9 et 10**
> أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ
> وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ'''
RELECTEUR = '''- La shahada est donnée avec « Son serviteur et Son Envoyé », forme du tachahhoud (lecture humaine de Hamad Al-Duraihim). Dans le chapitre 10, le livre ajoute « unique, sans associé » après la première moitié : la leçon le dit. Cela convient-il ?
- La leçon ne dit pas que prononcer la shahada avec foi fait entrer dans l'islam, ni comment se passe une conversion. Faut-il l'ajouter, et avec quels mots ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ? Faut-il garder la phonétique sous les versets ?
- « Personne ne peut plus dire : je ne savais pas », « il adore Dieu, on ne l'adore pas » : ces explications courtes sont de nous. Conviennent-elles ?
- « Le ciel, la terre, les hommes ont été créés. La parole de Dieu, non » : cette explication du Coran incréé convient-elle à des débutants ?'''
