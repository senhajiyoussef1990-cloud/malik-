# Leçon 2. Mêmes règles que la leçon 1 : tout vient du livre, avec la page. Les versets sont récités par Saad Al-Ghamidi, jamais par la voix de synthèse,
# y compris quand l'auteur reprend les mots d'un verset (feuille, veine jugulaire, noms les plus beaux) : ces passages sont seulement affichés ou dits en français.
NUMERO, TITRE = 2, "Un Dieu unique"
PLAN = ["Rappel", "Le cœur et la langue", "Dieu est unique", "Ce que l'on sait de lui", "Pratique et révision"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la deuxième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("C'est une joie de te retrouver pour cette deuxième leçon. Prends ton temps : nous avançons ensemble.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 2", x="Un Dieu unique", s="Lecture guidée de la رِسَالَة, chapitre 1")], d=[
 ("Aujourd'hui, nous ouvrons le premier chapitre de notre livre. Il parle de la foi.", .5),
 ("À la fin de cette leçon, tu connaîtras la phrase qui résume cette foi, et tu sauras la dire en arabe.", .9)]),

dict(p=1, h="Rappel de la leçon 1", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot عِلْم ?", y="La science, le savoir"),
 dict(t="qu", q=3, r=4, x="Saluer le premier : obligatoire ou recommandé ?", y="Recommandé")],
 s="رِسَالَة, chapitre 43, p. 130, pour la seconde réponse", d=[
 ("D'abord, un petit rappel. Deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot عِلْم ?", 4.0), ("C'est la science, le savoir.", .8),
 ("Saluer le premier, est-ce obligatoire ou recommandé ?", 4.0), ("C'est recommandé. Ce qui est obligatoire, c'est de répondre.", .9)]),

dict(p=2, h="Croire et dire", e=[
 dict(t="cit", q=1, f="« …propositions que la bouche doit exprimer et auxquelles le cœur doit croire. »"),
 dict(t="cit", q=3, a="الإِيمَانُ بِالقَلْبِ وَالنُّطْقُ بِاللِّسَانِ", f="« …la croyance, que le cœur doit contenir et la bouche proclamer. »")],
 s="رِسَالَة, chapitre 1, titre et premières lignes, p. 13. "+B, d=[
 ("Ouvrons le livre. Le titre du premier chapitre annonce de quoi il s'agit.", .4),
 ("Ce sont des « propositions que la bouche doit exprimer et auxquelles le cœur doit croire. » Ce sont donc des choses que l'on dit, et que l'on croit.", .7),
 ("Et voici les premiers mots du chapitre.", .4),
 ("الإِيمَانُ بِالقَلْبِ وَالنُّطْقُ بِاللِّسَانِ.", .8),
 ("« La croyance, que le cœur doit contenir et la bouche proclamer. »", .7),
 ("Retiens cet ordre : le cœur croit, et la langue le dit. Les deux vont ensemble.", .9)]),

dict(p=2, h="Les six articles de la foi", e=[
 dict(t="pt", q=2, x="Dieu"), dict(t="pt", q=3, x="Ses anges"), dict(t="pt", q=4, x="Ses livres"),
 dict(t="pt", q=5, x="Ses messagers"), dict(t="pt", q=6, x="Le Jour Dernier"), dict(t="pt", q=7, x="La prédestination")],
 s="Hadith cité en note, رِسَالَة, chapitre 1, p. 13. "+B, d=[
 ("Mais que contient cette foi ? Une note du livre rappelle une célèbre conversation. L'ange Gabriel interroge le Prophète صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ.", .6),
 ("Il lui demande ce qu'est la foi. La réponse tient en six points.", .5),
 ("« La foi consiste à croire en Dieu. »", .4), ("« Ses anges. »", .4), ("« Ses livres. »", .4), ("« Ses messagers. »", .4), ("Au « Jour Dernier. »", .4),
 ("Et « à croire à la prédestination, du mal comme du bien. » C'est-à-dire que rien n'arrive sans que Dieu l'ait décidé.", .7),
 ("Six points, donc. Nous les étudierons un par un. Aujourd'hui, nous prenons le premier, le plus important : la foi en Dieu.", .9)]),

dict(p=3, h="La première phrase", e=[
 dict(t="cit", q=1, a="أَنَّ اللَّهَ إِلَٰهٌ وَاحِدٌ لَا إِلَٰهَ غَيْرُهُ", f="« Dieu est une divinité unique », « il n'y en a point d'autre. »")],
 s="رِسَالَة, chapitre 1, p. 13. "+B, d=[
 ("Que faut-il croire en premier ? Écoute la première affirmation du livre.", .5),
 ("أَنَّ اللَّهَ إِلَٰهٌ وَاحِدٌ لَا إِلَٰهَ غَيْرُهُ.", .8),
 ("« Dieu est une divinité unique. » Et : « il n'y en a point d'autre. » Une divinité, c'est ce que l'on adore.", .7),
 ("Retiens bien cela : il y a un seul Dieu. Tout le reste commence ici.", .9)]),
dict(p=3, h="Rien ne lui est comparable", e=[
 dict(t="cit", q=1, a="وَلَا شَبِيهَ لَهُ وَلَا نَظِيرَ لَهُ وَلَا وَلَدَ لَهُ<br>وَلَا وَالِدَ لَهُ وَلَا صَاحِبَةَ لَهُ وَلَا شَرِيكَ لَهُ", f="« Il n'a point de pareil, point d'égal, point de fils ni de père, point de compagne et point d'associé. »"),
 dict(t="cit", q=4, f="« Rien n'est à Sa semblance. »")],
 s="رِسَالَة, chapitre 1, p. 13. Coran 42:11, cité en note. "+B, d=[
 ("L'auteur précise aussitôt ce que veut dire « unique ».", .4),
 ("وَلَا شَبِيهَ لَهُ وَلَا نَظِيرَ لَهُ وَلَا وَلَدَ لَهُ وَلَا وَالِدَ لَهُ وَلَا صَاحِبَةَ لَهُ وَلَا شَرِيكَ لَهُ.", .8),
 ("« Il n'a point de pareil, point d'égal, point de fils ni de père, point de compagne et point d'associé. »", .8),
 ("En mots simples : personne ne lui ressemble. Il n'a pas d'enfant, pas de parents, pas d'épouse. Et personne n'est Dieu avec lui.", .6),
 ("La note du livre cite ici le Coran, dans la sourate quarante-deux : « Rien n'est à Sa semblance. » C'est-à-dire : rien ne lui ressemble.", .9)]),
dict(p=3, h="La sourate 112", e=[
 dict(t="cit", q=2, a="قُلۡ هُوَ ٱللَّهُ أَحَدٌ ۝١ ٱللَّهُ ٱلصَّمَدُ ۝٢ لَمۡ يَلِدۡ وَلَمۡ يُولَدۡ ۝٣ وَلَمۡ يَكُن لَّهُۥ كُفُوًا أَحَدُۢ ۝٤", f="« Dis : Il est Allah, Unique. Allah, Le Seul à être imploré pour ce que nous désirons. Il n'a jamais engendré, n'a pas été engendré non plus. Et nul n'est égal à Lui. »", qf=3)],
 s="Coran, sourate 112, versets 1 à 4. Trad. M. Hamidullah. Citée en note, رِسَالَة, p. 13", d=[
 ("D'où viennent ces paroles ? Du Coran.", .4),
 ("Une note du livre renvoie ici à la sourate cent douze.", .5),
 ("Elle a quatre versets. Écoute-la en entier, en suivant le texte à l'écran.", .9),
 ("@112001-112004", 1.2),
 ("En voici le sens : « Dis : Il est اللَّه, Unique. اللَّه, Le Seul à être imploré pour ce que nous désirons. Il n'a jamais engendré, n'a pas été engendré non plus. Et nul n'est égal à Lui. »", 1.0),
 ("Implorer, c'est demander de tout son cœur. Et tu retrouves ici la phrase du livre : pas d'enfant, pas de père, pas d'égal.", .9)]),
dict(p=3, h="Sans début et sans fin", e=[
 dict(t="cit", q=1, a="لَيْسَ لِأَوَّلِيَّتِهِ ابْتِدَاءٌ وَلَا لِآخِرِيَّتِهِ انْقِضَاءٌ", f="« Il n'a point de commencement, ni de fin. »")],
 s="رِسَالَة, chapitre 1, p. 13. "+B, d=[
 ("Le livre continue.", .3),
 ("لَيْسَ لِأَوَّلِيَّتِهِ ابْتِدَاءٌ وَلَا لِآخِرِيَّتِهِ انْقِضَاءٌ.", .8),
 ("« Il n'a point de commencement, ni de fin. »", .7),
 ("Tout ce que nous voyons autour de nous commence un jour, puis finit. Dieu, non.", .9)]),
dict(p=3, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="وَاحِد", f="un, unique"), dict(t="rep", q=1)],
 s="Mot tiré du passage lu, رِسَالَة, chapitre 1", d=[
 ("Le mot de cette leçon est وَاحِد. Il veut dire : un, unique.", .8),
 ("Écoute, puis répète : وَاحِد.", 3.0), ("Encore une fois : وَاحِد.", 3.0)]),

dict(p=4, h="Réfléchir à ses signes", e=[
 dict(t="cit", q=1, a="يَعْتَبِرُ المُتَفَكِّرُونَ بِآيَاتِهِ<br>وَلَا يَتَفَكَّرُونَ فِي مَائِيَّةِ ذَاتِهِ", f="« Ceux qui réfléchissent tirent un enseignement de ses signes ; ils ne peuvent approfondir son essence. »")],
 s="رِسَالَة, chapitre 1, p. 13. "+B, d=[
 ("Quatrième partie. Que peut-on savoir de Dieu ? L'auteur donne une règle.", .5),
 ("يَعْتَبِرُ المُتَفَكِّرُونَ بِآيَاتِهِ وَلَا يَتَفَكَّرُونَ فِي مَائِيَّةِ ذَاتِهِ.", .8),
 ("« Ceux qui réfléchissent tirent un enseignement de ses signes. Ils ne peuvent approfondir son essence. »", .7),
 ("En mots simples : regarder les signes de Dieu, et réfléchir, oui.", .4),
 ("Mais comprendre comment Dieu est en lui-même, non. Notre esprit ne le peut pas.", .9)]),
dict(p=4, h="Il sait tout", e=[
 dict(t="cit", q=1, f="« Aucune feuille ne tombe sans qu'il la connaisse. »")],
 s="رِسَالَة, chapitre 1, p. 14. "+B, d=[
 ("Le livre parle ensuite de ce que Dieu sait, avec une image très simple.", .4),
 ("« Aucune feuille ne tombe sans qu'il la connaisse. »", .8),
 ("Ce sont presque les mots du Coran, dans la sourate six. Dieu sait tout, même les plus petites choses.", .9)]),
dict(p=4, h="Il sait ce que chacun porte en lui", e=[
 dict(t="cit", q=0, a="وَلَقَدۡ خَلَقۡنَا ٱلۡإِنسَٰنَ وَنَعۡلَمُ مَا تُوَسۡوِسُ بِهِۦ نَفۡسُهُۥۖ وَنَحۡنُ أَقۡرَبُ إِلَيۡهِ مِنۡ حَبۡلِ ٱلۡوَرِيدِ ۝١٦", f="« Nous avons effectivement créé l'homme et Nous savons ce que son âme lui suggère et Nous sommes plus près de lui que sa veine jugulaire. »", qf=1)],
 s="Coran, sourate 50, verset 16. Trad. M. Hamidullah. Cité en note, رِسَالَة, p. 14", d=[
 ("Dieu sait aussi ce que chacun porte en lui. L'auteur reprend ici un verset de la sourate cinquante. Écoute.", .9),
 ("@050016", 1.2),
 ("En voici le sens : « Nous avons effectivement créé l'homme et Nous savons ce que son âme lui suggère et Nous sommes plus près de lui que sa veine jugulaire. »", 1.0),
 ("La veine jugulaire, c'est celle du cou. Rien de ce que tu penses ne lui échappe.", .9)]),
dict(p=4, h="Les noms les plus beaux", e=[
 dict(t="lig", q=1, a="السَّمِيع", f="L'Entendant", s="Il entend"),
 dict(t="lig", q=2, a="البَصِير", f="Le Voyant", s="Il voit"),
 dict(t="lig", q=3, a="القَدِير", f="Le Tout-Puissant", s="Il peut tout")],
 s="رِسَالَة, chapitre 1, p. 13-14. "+B, d=[
 ("Comment connaître Dieu, alors ? Par ses noms. Le livre dit qu'à lui « appartiennent les noms les plus beaux ». En voici trois, tirés de cette page.", .6),
 ("السَّمِيع. L'Entendant.", .8),
 ("البَصِير. Le Voyant.", .8),
 ("القَدِير. Le Tout-Puissant.", .9)]),

dict(p=5, h="La phrase qui résume tout", e=[
 dict(t="lig", q=2, a="لَا إِلَٰهَ", f="Il n'y a pas de divinité", s="Première moitié : on écarte tout le reste"),
 dict(t="lig", q=3, a="إِلَّا اللَّهُ", f="sauf Dieu", s="Seconde moitié : on affirme Dieu seul")],
 s="رِسَالَة, chapitre 9, p. 32. "+B, d=[
 ("Cinquième partie : la pratique. Le cœur croit en un seul Dieu. Que dit la langue ?", .5),
 ("لَا إِلَٰهَ إِلَّا اللَّهُ.", .8),
 ("Cette phrase a deux moitiés. La première : il n'y a pas de divinité.", .5),
 ("La seconde : sauf Dieu.", .5),
 ("Notre livre la traduit par ces mots : « Il n'y a d'autre divinité que Dieu. »", .9)]),
dict(p=5, h="Quand la dit-on ?", e=[
 dict(t="pt", q=1, x="À la fin de l'appel à la prière (chapitre 9, p. 32)"),
 dict(t="pt", q=2, x="Après les prières, à la fin des formules de louange (chapitre 10, p. 36)"),
 dict(t="pt", q=3, x="Auprès de celui qui va mourir (chapitre 20, p. 50)")],
 s="رِسَالَة. "+B, d=[
 ("Le livre la cite à plusieurs moments de la vie du musulman.", .4),
 ("Elle termine l'appel à la prière.", .5),
 ("Elle est recommandée après les prières, à la fin des formules de louange.", .5),
 ("Et on la dit auprès de celui qui va mourir, pour la lui rappeler.", .9)]),
dict(p=5, h="Apprends-la", e=[
 dict(t="mot", q=1, a="لَا إِلَٰهَ إِلَّا اللَّهُ", f="« Il n'y a d'autre divinité que Dieu »"), dict(t="rep", q=1)],
 s="رِسَالَة, chapitre 9, p. 32. "+B, d=[
 ("Apprenons à la prononcer. Si tu es ici par curiosité, tu peux simplement écouter.", .6),
 ("À toi. Répète : لَا إِلَٰهَ إِلَّا اللَّهُ.", 4.5), ("Encore une fois : لَا إِلَٰهَ إِلَّا اللَّهُ.", 4.5), ("Une dernière fois : لَا إِلَٰهَ إِلَّا اللَّهُ.", 4.5)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Dieu a-t-il un égal ou un associé ?", y="Non, ni égal ni associé"),
 dict(t="qu", q=3, r=4, x="Que veut dire le mot وَاحِد ?", y="Un, unique"),
 dict(t="qu", q=5, r=6, x="Peut-on comprendre comment Dieu est en lui-même ?", y="Non, mais on réfléchit à ses signes")],
 s="Réponses : رِسَالَة, chapitre 1, p. 13", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Dieu a-t-il un égal ou un associé ?", 4.0), ("Non. Ni égal ni associé.", .8),
 ("Deuxième question. Que veut dire le mot وَاحِد ?", 4.0), ("Un, unique.", .8),
 ("Troisième question. Peut-on comprendre comment Dieu est en lui-même ?", 5.0), ("Non. Mais on réfléchit à ses signes.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Répéter لَا إِلَٰهَ إِلَّا اللَّهُ et son sens"),
 dict(t="pt", q=2, x="Réécouter la sourate 112"),
 dict(t="suite", q=3, n="Leçon 3", x="Suite du chapitre 1 : la parole de Dieu et ses envoyés")],
 s="رِسَالَة, chapitre 1, p. 15-17. "+B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Répète la phrase que tu viens d'apprendre, en pensant à son sens.", .5),
 ("Et réécoute la sourate cent douze, plusieurs fois.", .6),
 ("Dans la leçon trois, nous continuerons ce chapitre avec la parole de Dieu et ses envoyés.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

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

**Risâla, chapitre 1**
> الإِيمَانُ بِالقَلْبِ وَالنُّطْقُ بِاللِّسَانِ
> أَنَّ اللَّهَ إِلَٰهٌ وَاحِدٌ لَا إِلَٰهَ غَيْرُهُ
> وَلَا شَبِيهَ لَهُ وَلَا نَظِيرَ لَهُ وَلَا وَلَدَ لَهُ وَلَا وَالِدَ لَهُ وَلَا صَاحِبَةَ لَهُ وَلَا شَرِيكَ لَهُ
> لَيْسَ لِأَوَّلِيَّتِهِ ابْتِدَاءٌ وَلَا لِآخِرِيَّتِهِ انْقِضَاءٌ
> يَعْتَبِرُ المُتَفَكِّرُونَ بِآيَاتِهِ وَلَا يَتَفَكَّرُونَ فِي مَائِيَّةِ ذَاتِهِ
> القَدِيرُ السَّمِيعُ البَصِيرُ

**Risâla, chapitres 9, 10 et 20**
> لَا إِلَٰهَ إِلَّا اللَّهُ'''
RELECTEUR = '''- La phrase de l'unicité est dite par un vrai lecteur, non nommé (recueil Hisn al-Mouslim, archive.org). Sa lecture convient-elle à un cours malikite ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ? Faut-il garder la phonétique sous les versets ?
- Le chapitre dit aussi que Dieu « est sur Son Trône ». Les savants malikites expliquent cette phrase de plusieurs façons : la leçon n'en parle pas. Faut-il l'aborder, et comment ?
- « Personne ne partage sa divinité », « on écarte tout le reste, on affirme Dieu seul » : ces explications courtes sont de nous. Conviennent-elles ?
- « Percer ce qu'il est en lui-même » pour مَائِيَّةِ ذَاتِهِ : la formule convient-elle ?
- La leçon fait répéter la formule de l'unicité, et dit aux curieux qu'ils peuvent simplement écouter. Faut-il ajouter une précision sur la conversion ?'''
