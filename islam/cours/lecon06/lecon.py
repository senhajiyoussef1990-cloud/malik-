# Leçon 6. Mêmes règles : tout vient du livre, avec la page. Formules : lecteurs humains (outils/formules.py). Pas de personnage à l'écran : les gestes sont dits et écrits.
NUMERO, TITRE = 6, "Les ablutions, geste par geste"
PLAN = ["Rappel", "Quand et pourquoi ?", "L'eau", "Les gestes", "Après les ablutions"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C4 = "رِسَالَة, chapitre 4, p. %s. " + B
T = [
dict(p=0, e=[dict(t="mot", q=0, a="السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", f="Bienvenue dans la sixième leçon")], d=[
 ("السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ. J'espère que tu vas bien, et que tu as envie de continuer.", .5),
 ("Bienvenue dans cette sixième leçon. Elle est très pratique : ne cherche pas à tout retenir du premier coup.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 6", x="Les ablutions,<br>geste par geste", s="Lecture guidée de la رِسَالَة, chapitres 2 à 4")], d=[
 ("Jusqu'ici, nous avons parlé de la foi. Aujourd'hui, nous passons aux gestes.", .5),
 ("À la fin de cette leçon, tu sauras te préparer à la prière avec un peu d'eau.", .9)]),

dict(p=1, h="Rappel de la leçon 5", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot نِيَّة ?", y="L'intention"),
 dict(t="qu", q=3, r=4, x="Que dit-on avant de manger ?", y="بِسْمِ اللَّهِ")],
 s="رِسَالَة, chapitre 1, p. 20, et chapitre 42, p. 129", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Que veut dire le mot نِيَّة ?", 4.0), ("L'intention.", .8),
 ("Et que dit-on avant de manger ?", 4.0), ("بِسْمِ اللَّهِ.", .9)]),

dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="الوُضُوء", f="l'ablution"), dict(t="rep", q=1)],
 s="Mot tiré du livre, رِسَالَة, chapitres 2 et 4", d=[
 ("Le mot de cette leçon est الوُضُوء. C'est l'ablution : un lavage précis, fait avec de l'eau, avant la prière.", .8),
 ("Écoute, puis répète : الوُضُوء.", 3.0), ("Encore une fois : الوُضُوء.", 3.0)]),
dict(p=2, h="Pourquoi ?", e=[
 dict(t="cit", q=1, a="وَالمُصَلِّي يُنَاجِي رَبَّهُ", f="« Celui qui prie confie les secrets de son cœur à son Seigneur. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Deuxième partie. Pourquoi se laver avant de prier ? Écoute la réponse.", .5),
 ("وَالمُصَلِّي يُنَاجِي رَبَّهُ.", .8),
 ("« Celui qui prie confie les secrets de son cœur à son Seigneur. »", .7),
 ("Il doit donc, dit le livre, « se préparer à cet acte par l'ablution. » On se prépare pour une rencontre.", .9)]),
dict(p=2, h="Quand faut-il les refaire ?", e=[
 dict(t="pt", q=1, x="Après être allé aux toilettes"),
 dict(t="pt", q=2, x="Après un vent"),
 dict(t="pt", q=3, x="Après « un sommeil profond »"),
 dict(t="pt", q=4, x="Après « un évanouissement »")],
 s="رِسَالَة, chapitre 2, p. 22. " + B, d=[
 ("Quand faut-il refaire ses ablutions ? Voici les cas les plus courants.", .4),
 ("Quand on est allé aux toilettes.", .4), ("Quand on a émis un vent.", .4),
 ("Après « un sommeil profond ».", .4), ("Et après « un évanouissement ».", .6),
 ("Il y a d'autres cas. Nous les verrons dans la leçon suivante, avec le grand lavage.", .9)]),

dict(p=3, h="Quelle eau ?", e=[
 dict(t="cit", q=1, a="وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ<br>وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ<br>طَيِّبٌ طَاهِرٌ مُطَهِّرٌ", f="« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("Troisième partie : l'eau. Laquelle peut-on utiliser ?", .5),
 ("وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ طَيِّبٌ طَاهِرٌ مُطَهِّرٌ.", .8),
 ("« L'eau du ciel, l'eau des puits, l'eau des sources et l'eau de la mer sont bonnes, pures et purifiantes. »", .7),
 ("C'est donc de l'eau naturelle, à laquelle rien n'a été mélangé.", .9)]),
dict(p=3, h="Sans gaspiller", e=[
 dict(t="cit", q=0, a="وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ", f="« Il est recommandé d'user de peu d'eau. »")],
 s="رِسَالَة, chapitre 3, p. 24. " + B, d=[
 ("وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ.", .8),
 ("« Il est recommandé d'user de peu d'eau. » Mais on lave avec soin.", .9)]),

dict(p=4, h="Avant de commencer", e=[
 dict(t="cit", q=1, a="فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ", f="« la perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met »")],
 s=C4 % "26 et 28", d=[
 ("Quatrième partie : les gestes. Tout commence dans le cœur, avec l'intention.", .5),
 ("فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ.", .8),
 ("« La perfection de tout acte est subordonnée à l'excellence de l'intention qu'on y met. »", .7),
 ("Certains savants demandent aussi de prononcer le nom de Dieu : بِسْمِ اللَّهِ. D'autres ne le demandent pas. Le livre rapporte les deux avis.", .9)]),
dict(p=4, h="1. Les mains", e=[
 dict(t="lig", q=0, a="اليَدَانِ", f="Les mains", s="Trois fois, avant de les plonger dans l'eau")],
 s=C4 % "25-26", d=[
 ("Premier geste : les mains. On se lave les mains trois fois, avant de les plonger dans le récipient.", .9)]),
dict(p=4, h="2. La bouche et le nez", e=[
 dict(t="lig", q=0, a="المَضْمَضَة", f="La bouche", s="La rincer trois fois, puis rejeter l'eau"),
 dict(t="lig", q=1, a="الِاسْتِنْشَاق", f="Le nez", s="Aspirer l'eau trois fois, puis souffler pour la rejeter")],
 s=C4 % "25-26", d=[
 ("Deuxième geste : la bouche. On la rince trois fois, et l'on rejette l'eau. En arabe : المَضْمَضَة.", .7),
 ("Puis le nez. On aspire un peu d'eau, trois fois, et on la rejette en soufflant. En arabe : الِاسْتِنْشَاق.", .9)]),
dict(p=4, h="3. Le visage", e=[
 dict(t="lig", q=0, a="الوَجْه", f="Le visage", s="Trois fois, avec les deux mains"),
 dict(t="cit", q=1, a="", f="« à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton »")],
 s=C4 % 26, d=[
 ("Troisième geste : le visage. On le lave trois fois, avec les deux mains.", .5),
 ("On le lave en entier, « à partir de l'endroit où les cheveux poussent jusqu'à l'extrémité du menton. »", .6),
 ("Et sur les côtés, jusqu'aux tempes.", .9)]),
dict(p=4, h="4. Les bras", e=[
 dict(t="lig", q=0, a="اليَدُ اليُمْنَى", f="Le côté droit d'abord", s="Deux ou trois fois, en frottant"),
 dict(t="lig", q=2, a="اليَدُ اليُسْرَى", f="Puis le côté gauche", s="De la même façon"),
 dict(t="cit", q=3, a="", f="« il ira jusqu'aux coudes inclus »")],
 s=C4 % 26, d=[
 ("Quatrième geste : la main droite et l'avant-bras. On verse l'eau, et l'on frotte avec l'autre main, deux ou trois fois.", .5),
 ("On passe aussi les doigts d'une main entre ceux de l'autre.", .5),
 ("Puis on fait la même chose à gauche.", .5),
 ("Jusqu'où ? Le fidèle « ira jusqu'aux coudes inclus. »", .9)]),
dict(p=4, h="5. La tête", e=[
 dict(t="lig", q=0, a="مَسْحُ الرَّأْسِ", f="Passer les mains mouillées sur la tête", s="Du front vers la nuque, puis retour"),
 dict(t="cit", q=2, a="", f="« jusqu'à l'extrémité des cheveux sur la nuque et il les ramène à l'endroit où il a commencé »")],
 s=C4 % "26-27", d=[
 ("Cinquième geste : la tête. Cette fois, on ne lave pas. On passe seulement les mains mouillées.", .5),
 ("On part du front, là où les cheveux commencent.", .5),
 ("On va « jusqu'à l'extrémité des cheveux sur la nuque », puis on ramène les mains « à l'endroit où » l'on a commencé.", .9)]),
dict(p=4, h="6. Les oreilles", e=[
 dict(t="lig", q=0, a="الأُذُنَانِ", f="Les oreilles", s="L'extérieur et l'intérieur, avec les doigts mouillés")],
 s=C4 % 27, d=[
 ("Sixième geste : les oreilles. On se mouille les index et les pouces, et on les passe à l'extérieur et à l'intérieur des oreilles.", .9)]),
dict(p=4, h="7. Les pieds", e=[
 dict(t="lig", q=0, a="الرِّجْلَانِ", f="Le pied droit, puis le gauche", s="Trois fois, en frottant de la main gauche"),
 dict(t="pt", q=2, x="Sans oublier les talons")],
 s=C4 % 27, d=[
 ("Septième et dernier geste : les pieds. Le droit d'abord, puis le gauche.", .5),
 ("On verse l'eau de la main droite et l'on frotte de la main gauche, trois fois.", .5),
 ("On n'oublie pas les talons. Le livre insiste beaucoup sur ce point.", .9)]),
dict(p=4, h="Le nécessaire et le recommandé", e=[
 dict(t="cit", q=1, a="وَالمَضْمَضَةُ وَالِاسْتِنْشَاقُ وَالِاسْتِنْثَارُ<br>وَمَسْحُ الأُذُنَيْنِ سُنَّةٌ وَبَاقِيهِ فَرِيضَةٌ", f=""),
 dict(t="pt", q=2, x="Tradition du Prophète : les mains au début, la bouche, le nez, les oreilles"),
 dict(t="pt", q=3, x="Obligation divine : le visage, les bras, la tête, les pieds")],
 s=C4 % "25-26", d=[
 ("Tous ces gestes ont-ils la même force ? Non. Le livre les range en deux groupes.", .5),
 ("وَالمَضْمَضَةُ وَالِاسْتِنْشَاقُ وَالِاسْتِنْثَارُ وَمَسْحُ الأُذُنَيْنِ سُنَّةٌ وَبَاقِيهِ فَرِيضَةٌ.", .8),
 ("Les mains au début, la bouche, le nez et les oreilles viennent de la tradition du Prophète.", .5),
 ("Les autres gestes sont d'obligation divine : le visage, les bras, la tête et les pieds.", .6),
 ("Et trois fois, c'est le maximum. Une seule fois suffit, si l'on a tout lavé.", .9)]),

dict(p=5, h="La parole d'après", e=[
 dict(t="mot", q=1, a="أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ<br>وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", f="« Je témoigne qu'il n'y a d'autre divinité que Dieu seul<br>et qu'il n'a point d'associé ; je témoigne que Muhammad<br>est son serviteur et son Envoyé »")],
 s=C4 % 27 + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Cinquième partie. Qu'est-ce que l'on dit après ? C'est la شَهَادَة, dans une forme plus longue. Écoute, puis répète.", .6),
 ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ.", 10.0),
 ("Au milieu, on ajoute que Dieu est « seul » et « qu'il n'a point d'associé. » À la fin, on dit que le Prophète est « son serviteur et son Envoyé. »", .6),
 ("Pour celui qui fait bien ses ablutions et dit ces paroles, le Prophète annonce que s'ouvrent « les huit portes du Paradis. »", .9)]),
dict(p=5, h="Une demande à Dieu", e=[
 dict(t="mot", q=1, a="اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ<br>وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ", f="« fais que je sois du nombre des repentants et des purifiés »")],
 s=C4 % "27-28" + ". Lecture humaine : archive.org, « Hisnul Muslim »", d=[
 ("Des savants recommandent aussi cette demande.", .5),
 ("اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ.", .9),
 ("Mon Dieu, « fais que je sois du nombre des repentants et des purifiés. »", .6),
 ("Tu reconnais التَّوْبَة, le mot de la leçon quatre. L'eau lave le corps, et le repentir lave le cœur.", .9)]),
dict(p=5, h="Récapitulons", e=[
 dict(t="pt", q=1, x="1. Les mains ; 2. la bouche et le nez"),
 dict(t="pt", q=2, x="3. Le visage ; 4. les bras, jusqu'aux coudes"),
 dict(t="pt", q=3, x="5. La tête ; 6. les oreilles"),
 dict(t="pt", q=4, x="7. Les pieds")],
 s=C4 % "25-27", d=[
 ("Reprenons tout, dans l'ordre. Tu peux faire les gestes en même temps.", .7),
 ("Les mains. La bouche, puis le nez.", 2.5), ("Le visage. Les bras, jusqu'aux coudes.", 2.5),
 ("La tête, puis les oreilles.", 2.5), ("Et les pieds, le droit, puis le gauche.", 2.5)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Que veut dire le mot الوُضُوء ?", y="L'ablution"),
 dict(t="qu", q=3, r=4, x="Jusqu'où lave-t-on les bras ?", y="Jusqu'aux coudes inclus"),
 dict(t="qu", q=5, r=6, x="Lave-t-on la tête ?", y="Non, on y passe les mains mouillées")],
 s="Réponses : رِسَالَة, chapitre 4, p. 26-27", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Que veut dire le mot الوُضُوء ?", 4.0), ("L'ablution.", .8),
 ("Deuxième question. Jusqu'où lave-t-on les bras ?", 4.0), ("Jusqu'aux coudes inclus.", .8),
 ("Troisième question. Lave-t-on la tête ?", 4.0), ("Non. On y passe seulement les mains mouillées.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="S'entraîner aux ablutions, en suivant la liste"),
 dict(t="pt", q=2, x="Retenir le mot الوُضُوء"),
 dict(t="suite", q=3, n="Leçon 7", x="Suite de la purification : le grand lavage")],
 s="رِسَالَة, chapitres 2 et 5, p. 22-23 et 28. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Entraîne-toi aux ablutions, en suivant la vidéo.", .5),
 ("Et retiens le mot الوُضُوء.", .6),
 ("Dans la leçon sept, nous parlerons du grand lavage.", .6),
 ("Merci pour ton attention, et prends soin de toi. السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ.", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 3**
> وَالمُصَلِّي يُنَاجِي رَبَّهُ
> وَمَاءُ السَّمَاءِ وَمَاءُ العُيُونِ وَمَاءُ الآبَارِ وَمَاءُ البَحْرِ طَيِّبٌ طَاهِرٌ مُطَهِّرٌ
> وَقِلَّةُ المَاءِ مَعَ إِحْكَامِ الغَسْلِ سُنَّةٌ

**Risâla, chapitre 4**
> وَالمَضْمَضَةُ وَالِاسْتِنْشَاقُ وَالِاسْتِنْثَارُ وَمَسْحُ الأُذُنَيْنِ سُنَّةٌ وَبَاقِيهِ فَرِيضَةٌ
> أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ
> اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ
> فَإِنَّ تَمَامَ كُلِّ عَمَلٍ بِحُسْنِ النِّيَّةِ فِيهِ'''
RELECTEUR = '''- **À vérifier en priorité, car c'est de la pratique** : l'ordre et le nombre des gestes. Le livre range en « obligation divine » tout ce qui n'est pas sunna. Les manuels malikites plus tardifs comptent sept obligations (avec l'intention, le frottement et la continuité). Faut-il les citer ?
- Les pieds : le livre ne dit pas ici « jusqu'aux chevilles ». La leçon non plus. Faut-il l'ajouter, avec le verset 5:6 ?
- « Une seule fois suffit, si l'on a tout lavé » résume le passage de la page 27 et la note 1. Est-ce bien dit ?
- « Quand on est allé aux toilettes », « quand on a émis un vent » : nos mots, plus simples que ceux du livre. Les autres causes de la page 22 (dont le contact et l'état d'ivresse) sont annoncées pour la leçon 7. Convient-il ainsi ?
- « C'est donc de l'eau naturelle, à laquelle rien n'a été mélangé » : le livre admet l'eau changée par la terre qui la contient. Faut-il le dire ? Et préciser que l'eau du robinet convient ?
- L'eau tirée du nez en soufflant s'appelle الِاسْتِنْثَار : la leçon ne donne que المَضْمَضَة et الِاسْتِنْشَاق.
- « L'eau lave le corps, et le repentir lave le cœur » : cette phrase est de nous. Convient-elle ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
