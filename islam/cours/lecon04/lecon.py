# Leçon 4. Mêmes règles : tout vient du livre, avec la page. Versets : Saad Al-Ghamidi. Formules : lecteurs humains (outils/formules.py).
NUMERO, TITRE = 4, "Le Jour Dernier"
PLAN = ["Rappel", "L'Heure", "Le jugement", "Le Paradis et l'Enfer", "Pratique : le repentir"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C1 = "رِسَالَة, chapitre 1, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la quatrième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("Merci d'être là pour cette quatrième leçon. Si un mot t'échappe, reviens en arrière autant de fois que tu veux.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 4", x="Le Jour Dernier", s="Lecture guidée de la رِسَالَة, suite du chapitre 1")], d=[
 ("Aujourd'hui, nous abordons une question que tout le monde se pose un jour. Qu'y a-t-il après la mort ?", .5),
 ("À la fin de cette leçon, tu sauras ce que répond notre livre, et tu apprendras une phrase pour demander pardon à Dieu.", .9)]),

dict(p=1, h="Rappel de la leçon 3", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot رَسُول ?", y="Envoyé, messager"),
 dict(t="qu", q=3, r=4, x="Qui est le dernier des prophètes ?", y="Muhammad")],
 s="رِسَالَة, chapitre 1, p. 17", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot رَسُول ?", 4.0), ("Envoyé, messager.", .8),
 ("Et qui est le dernier des prophètes ?", 4.0), ("C'est مُحَمَّد, صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ.", .9)]),

dict(p=2, h="L'Heure arrive", e=[
 dict(t="cit", q=1, a="وَأَنَّ السَّاعَةَ آتِيَةٌ لَا رَيْبَ فِيهَا", f="« l'Heure arrivera inéluctablement »")],
 s=C1 % 17, d=[
 ("Deuxième partie : l'Heure. C'est ainsi que le livre appelle le Jour Dernier.", .5),
 ("وَأَنَّ السَّاعَةَ آتِيَةٌ لَا رَيْبَ فِيهَا.", .8),
 ("« L'Heure arrivera inéluctablement. »", .6),
 ("En mots simples : ce jour viendra, c'est sûr. Le texte arabe le dit : il n'y a là aucun doute.", .6),
 ("Et quand viendra-t-elle ? Le livre ne donne pas de date.", .9)]),
dict(p=2, h="Le retour à la vie", e=[
 dict(t="cit", q=1, a="وَأَنَّ اللَّهَ يَبْعَثُ مَنْ يَمُوتُ<br>كَمَا بَدَأَهُمْ يَعُودُونَ", f="« Dieu ressuscitera les morts », « ils redeviendront tels qu'il les avait créés »")],
 s=C1 % 17, d=[
 ("Que se passera-t-il ce jour-là ?", .4),
 ("وَأَنَّ اللَّهَ يَبْعَثُ مَنْ يَمُوتُ كَمَا بَدَأَهُمْ يَعُودُونَ.", .8),
 ("« Dieu ressuscitera les morts. » « Ils redeviendront tels qu'il les avait créés. »", .7),
 ("Ressusciter, c'est revenir à la vie. Celui qui nous a créés une première fois nous fera revenir.", .9)]),

dict(p=3, h="La balance", e=[
 dict(t="cit", q=1, a="وَتُوضَعُ المَوَازِينُ<br>لِوَزْنِ أَعْمَالِ العِبَادِ", f="« les balances seront disposées pour peser les actions des hommes »")],
 s=C1 % 19, d=[
 ("Troisième partie : le jugement. Le livre dit que nos actions seront pesées.", .5),
 ("وَتُوضَعُ المَوَازِينُ لِوَزْنِ أَعْمَالِ العِبَادِ.", .8),
 ("« Les balances seront disposées pour peser les actions des hommes. »", .7),
 ("En mots simples : tout ce que l'on a fait sera pesé.", .9)]),
dict(p=3, h="Le poids d'un atome", e=[
 dict(t="cit", q=0, a="فَمَن يَعۡمَلۡ مِثۡقَالَ ذَرَّةٍ خَيۡرٗا يَرَهُۥ ۝٧ وَمَن يَعۡمَلۡ مِثۡقَالَ ذَرَّةٖ شَرّٗا يَرَهُۥ ۝٨", f="« Quiconque fait un bien, fût-ce du poids d'un atome, le verra, et quiconque fait un mal, fût-ce du poids d'un atome, le verra. »", qf=1)],
 s="Coran, sourate 99, versets 7 et 8. Trad. M. Hamidullah. Verset 7 cité dans la رِسَالَة, p. 17", d=[
 ("Même un tout petit geste ? Le livre cite ici la sourate quatre-vingt-dix-neuf. Écoute, en suivant le texte à l'écran.", .9),
 ("@099007-099008", 1.2),
 ("En voici le sens : « Quiconque fait un bien, fût-ce du poids d'un atome, le verra, et quiconque fait un mal, fût-ce du poids d'un atome, le verra. »", .8),
 ("Un atome, c'est une chose minuscule. Aucun bien n'est perdu, même tout petit. Et aucun mal n'est oublié.", .9)]),
dict(p=3, h="Le livre de chacun", e=[
 dict(t="cit", q=1, a="وَيُؤْتَوْنَ صَحَائِفَهُمْ بِأَعْمَالِهِمْ", f="« les hommes recevront les feuillets où sont inscrites leurs actions »")],
 s=C1 % 19, d=[
 ("Chacun recevra aussi le compte de sa vie, par écrit.", .4),
 ("وَيُؤْتَوْنَ صَحَائِفَهُمْ بِأَعْمَالِهِمْ.", .8),
 ("« Les hommes recevront les feuillets où sont inscrites leurs actions. » Un feuillet, c'est une page.", .9)]),
dict(p=3, h="Dans la main droite", e=[
 dict(t="cit", q=0, a="فَأَمَّا مَنۡ أُوتِيَ كِتَٰبَهُۥ بِيَمِينِهِۦ ۝٧ فَسَوۡفَ يُحَاسَبُ حِسَابٗا يَسِيرٗا ۝٨ وَيَنقَلِبُ إِلَىٰٓ أَهۡلِهِۦ مَسۡرُورٗا ۝٩", f="« Celui qui recevra son livre en sa main droite sera soumis à un jugement facile, et retournera réjoui auprès de sa famille. »", qf=1)],
 s="Coran, sourate 84, versets 7 à 9. Cités en note, رِسَالَة, p. 19", d=[
 ("La note du livre cite la sourate quatre-vingt-quatre. Écoute.", .9),
 ("@084007-084009", 1.2),
 ("En voici le sens : « Celui qui recevra son livre en sa main droite sera soumis à un jugement facile, et retournera réjoui auprès de sa famille. »", .9)]),

dict(p=4, h="Le Paradis", e=[
 dict(t="cit", q=1, a="خَلَقَ الجَنَّةَ<br>فَأَعَدَّهَا دَارَ خُلُودٍ لِأَوْلِيَائِهِ", f="« a créé le Paradis et l'a réservé comme éternelle demeure pour ses fidèles »")],
 s=C1 % 18, d=[
 ("Quatrième partie. Où va-t-on ensuite ? D'abord, le Paradis.", .5),
 ("خَلَقَ الجَنَّةَ فَأَعَدَّهَا دَارَ خُلُودٍ لِأَوْلِيَائِهِ.", .8),
 ("Dieu « a créé le Paradis et l'a réservé comme éternelle demeure pour ses fidèles. »", .6),
 ("En arabe, le Paradis se dit الجَنَّة. Une demeure éternelle, c'est une maison où l'on reste pour toujours.", .9)]),
dict(p=4, h="L'Enfer", e=[
 dict(t="cit", q=1, a="وَخَلَقَ النَّارَ فَأَعَدَّهَا دَارَ خُلُودٍ لِمَنْ كَفَرَ بِهِ", f="« a créé l'Enfer », pour « ceux qui ne croient point en Lui et qui s'écartent de la voie droite »")],
 s=C1 % 18, d=[
 ("Puis le livre parle de l'Enfer.", .4),
 ("وَخَلَقَ النَّارَ فَأَعَدَّهَا دَارَ خُلُودٍ لِمَنْ كَفَرَ بِهِ.", .8),
 ("Dieu « a créé l'Enfer », pour « ceux qui ne croient point en Lui et qui s'écartent de la voie droite. »", .7),
 ("Le livre le dit clairement, et nous te le lisons tel quel. Mais le juge, c'est Dieu. Ce n'est pas nous.", .9)]),
dict(p=4, h="Le pont", e=[
 dict(t="cit", q=1, a="وَأَنَّ الصِّرَاطَ حَقٌّ<br>يَجُوزُهُ العِبَادُ بِقَدْرِ أَعْمَالِهِمْ", f="« son franchissement par les hommes est fonction de leurs œuvres »")],
 s=C1 % 19, d=[
 ("Il y a enfin un pont que chacun devra franchir. En arabe : الصِّرَاط.", .5),
 ("وَأَنَّ الصِّرَاطَ حَقٌّ يَجُوزُهُ العِبَادُ بِقَدْرِ أَعْمَالِهِمْ.", .8),
 ("« Son franchissement par les hommes est fonction de leurs œuvres. » En mots simples : chacun passera selon ce qu'il a fait.", .9)]),

dict(p=5, h="Dieu pardonne", e=[
 dict(t="cit", q=1, a="وَصَفَحَ لَهُمْ بِالتَّوْبَةِ<br>عَنْ كَبَائِرِ السَّيِّئَاتِ", f="« multiplier pour ses serviteurs Croyants le mérite de leurs bonnes actions », « être indulgent pour leurs fautes graves s'ils s'en repentent »")],
 s=C1 % 17, d=[
 ("Cinquième partie : la pratique. Et si l'on a mal agi ? Le livre répond aussitôt.", .5),
 ("وَصَفَحَ لَهُمْ بِالتَّوْبَةِ عَنْ كَبَائِرِ السَّيِّئَاتِ.", .8),
 ("Dieu a décidé de « multiplier pour ses serviteurs Croyants le mérite de leurs bonnes actions. »", .6),
 ("Et d'« être indulgent pour leurs fautes graves s'ils s'en repentent. »", .7),
 ("Le bien est multiplié. La faute, elle, peut être pardonnée.", .9)]),
dict(p=5, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="التَّوْبَة", f="le repentir"), dict(t="rep", q=1)],
 s="Mot tiré des passages lus, رِسَالَة, chapitres 1 et 41", d=[
 ("Le mot de cette leçon est التَّوْبَة. C'est le repentir : regretter sa faute, et revenir vers Dieu.", .8),
 ("Écoute, puis répète : التَّوْبَة.", 3.0), ("Encore une fois : التَّوْبَة.", 3.0)]),
dict(p=5, h="Comment se repentir ?", e=[
 dict(t="pt", q=1, x="« réparer ses torts »"),
 dict(t="pt", q=2, x="« éviter les choses prohibées »"),
 dict(t="pt", q=3, x="« avoir le ferme propos de ne plus pécher »")],
 s="رِسَالَة, chapitre 41, p. 126-127. " + B, d=[
 ("Comment fait-on ? L'auteur l'explique vers la fin du livre, en trois points.", .5),
 ("Un : « réparer ses torts. » Si tu as pris quelque chose, tu le rends.", .6),
 ("Deux : « éviter les choses prohibées. » On arrête de faire ce qui est interdit.", .6),
 ("Trois : « avoir le ferme propos de ne plus pécher. » On décide vraiment de ne pas recommencer.", .9)]),
dict(p=5, h="Ne jamais désespérer", e=[
 dict(t="cit", q=1, a="", f="« Qu'il ne désespère point de la miséricorde de Dieu. »")],
 s="رِسَالَة, chapitre 41, p. 127. " + B, d=[
 ("Et l'auteur donne au croyant ce conseil.", .4),
 ("« Qu'il ne désespère point de la miséricorde de Dieu. »", .7),
 ("La miséricorde, c'est la grande bonté de Dieu. Quoi que tu aies fait, tu peux donc toujours revenir vers lui.", .9)]),
dict(p=5, h="Demander pardon", e=[
 dict(t="mot", q=1, a="أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ", f="« Je sollicite ton pardon et t'adresse ma repentance »"), dict(t="rep", q=2)],
 s="رِسَالَة, chapitre 43, p. 132. " + B + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Voici des mots que le Prophète disait avant de s'endormir. Ils font partie d'une invocation plus longue.", .5),
 ("أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ. « Je sollicite ton pardon et t'adresse ma repentance. » C'est-à-dire : je te demande pardon, et je reviens vers toi.", .8),
 ("À toi. Écoute, puis répète : أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ.", 4.5),
 ("Encore une fois : أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ.", 4.5)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Que pèseront les balances ?", y="Les actions des hommes"),
 dict(t="qu", q=3, r=4, x="Un tout petit bien sera-t-il oublié ?", y="Non, même du poids d'un atome"),
 dict(t="qu", q=5, r=6, x="Que veut dire le mot التَّوْبَة ?", y="Le repentir")],
 s="Réponses : رِسَالَة, chapitre 1, p. 17 et 19", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Que pèseront les balances ?", 4.0), ("Les actions des hommes.", .8),
 ("Deuxième question. Un tout petit bien sera-t-il oublié ?", 4.0), ("Non. Même du poids d'un atome, il sera compté.", .8),
 ("Troisième question. Que veut dire le mot التَّوْبَة ?", 4.0), ("Le repentir.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Dire أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ avant de dormir"),
 dict(t="pt", q=2, x="Retenir le mot التَّوْبَة"),
 dict(t="suite", q=3, n="Leçon 5", x="Fin du chapitre 1 : la foi, en paroles et en actes")],
 s=C1 % "20-21", d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Le soir, avant de dormir, répète la phrase que tu viens d'apprendre.", .5),
 ("Et retiens le mot التَّوْبَة.", .6),
 ("Dans la leçon cinq, nous finirons ce chapitre. Nous verrons que la foi se dit et se vit.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Coran 99:7**
> فَمَن يَعۡمَلۡ مِثۡقَالَ ذَرَّةٍ خَيۡرٗا يَرَهُۥ

**Coran 99:8**
> وَمَن يَعۡمَلۡ مِثۡقَالَ ذَرَّةٖ شَرّٗا يَرَهُۥ

**Coran 84:7**
> فَأَمَّا مَنۡ أُوتِيَ كِتَٰبَهُۥ بِيَمِينِهِۦ

**Coran 84:8**
> فَسَوۡفَ يُحَاسَبُ حِسَابٗا يَسِيرٗا

**Coran 84:9**
> وَيَنقَلِبُ إِلَىٰٓ أَهۡلِهِۦ مَسۡرُورٗا

**Risâla, chapitre 1**
> وَأَنَّ السَّاعَةَ آتِيَةٌ لَا رَيْبَ فِيهَا
> وَأَنَّ اللَّهَ يَبْعَثُ مَنْ يَمُوتُ كَمَا بَدَأَهُمْ يَعُودُونَ
> وَصَفَحَ لَهُمْ بِالتَّوْبَةِ عَنْ كَبَائِرِ السَّيِّئَاتِ
> خَلَقَ الجَنَّةَ فَأَعَدَّهَا دَارَ خُلُودٍ لِأَوْلِيَائِهِ
> وَخَلَقَ النَّارَ فَأَعَدَّهَا دَارَ خُلُودٍ لِمَنْ كَفَرَ بِهِ
> وَتُوضَعُ المَوَازِينُ لِوَزْنِ أَعْمَالِ العِبَادِ
> وَيُؤْتَوْنَ صَحَائِفَهُمْ بِأَعْمَالِهِمْ
> وَأَنَّ الصِّرَاطَ حَقٌّ يَجُوزُهُ العِبَادُ بِقَدْرِ أَعْمَالِهِمْ

**Risâla, chapitre 43**
> أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ'''
RELECTEUR = '''- Le passage sur l'Enfer est lu tel qu'il est dans le livre, avec cette phrase de nous : « Le juge, c'est Dieu. Ce n'est pas nous. » Convient-elle, pour un public de curieux et de convertis ?
- Points du livre laissés de côté : la vision de Dieu au Paradis, l'intercession du Prophète, la sortie de l'Enfer des croyants pécheurs, le bassin, la descente d'Adam. Faut-il en parler dès maintenant ?
- « Dieu ne pardonne pas qu'on lui donne des associés » n'est pas cité dans la partie sur le pardon. La phrase « Quoi que tu aies fait, tu peux donc toujours revenir vers lui » est de nous : est-elle juste ainsi ?
- « Si tu as pris quelque chose, tu le rends » : notre exemple pour « réparer ses torts ». Convient-il ?
- La phrase à répéter est extraite d'une invocation plus longue du coucher. Peut-on l'apprendre seule ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
