# Leçon 13. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : voix libres (outils/formules_libres.py). Gestes : dessins sans visage (cours/dessins.js).
NUMERO, TITRE = 13, "La prière : la prosternation"
PLAN = ['Rappel', 'La prosternation', "S'asseoir", 'Le second tour', "L'invocation"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C = "رِسَالَة, chapitre 10, p. %s. " + B
SAL, BI = "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
Q1, Q2 = "اللَّهُمَّ إِنَّا نَسْتَعِينُكَ وَنَسْتَغْفِرُكَ وَنُؤْمِنُ بِكَ وَنَتَوَكَّلُ عَلَيْكَ", "وَنَخْنَعُ لَكَ وَنَخْلَعُ وَنَتْرُكُ مَنْ يَكْفُرُكَ"
Q3, Q4 = "اللَّهُمَّ إِيَّاكَ نَعْبُدُ وَلَكَ نُصَلِّي وَنَسْجُدُ وَإِلَيْكَ نَسْعَى وَنَحْفِدُ نَرْجُو رَحْمَتَكَ", "وَنَخَافُ عَذَابَكَ الجِدَّ إِنَّ عَذَابَكَ بِالكَافِرِينَ مُلْحِقٌ"
T = [
dict(p=0, e=[dict(t="mot", q=0, a=BI, f="Bienvenue dans la treizième leçon")], d=[
 (SAL + ".", .5),
 ("Bienvenue dans cette treizième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 13", x="La prière :<br>la prosternation", s="Lecture guidée de la رِسَالَة, chapitre 10")], d=[
 ("Il y a un geste où l'homme pose son front par terre, devant son Seigneur.", .5),
 ("C'est la prosternation. Nous l'apprenons aujourd'hui, et nous finissons les gestes de la prière.", .9)]),
dict(p=1, h="Rappel de la leçon 12", e=[
 dict(t="qu", q=1, r=2, x="Quelle phrase ouvre la prière ?", y="اللَّهُ أَكْبَرُ"),
 dict(t="qu", q=3, r=4, x="Comment s'appelle l'inclinaison ?", y="الرُّكُوع")],
 s="رِسَالَة, chapitre 10, p. 33", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Quelle phrase ouvre la prière ?", 4.0), ("اللَّهُ أَكْبَرُ.", .8),
 ("Comment s'appelle l'inclinaison ?", 4.0), ("C'est الرُّكُوع.", .9)]),
dict(p=2, h="1. Descendre", g=[["sujud", 1]], e=[
 dict(t="geste", q=1, a="ثُمَّ تَهْوِي سَاجِدًا لَا تَجْلِسُ", f="« il se mettra en devoir de se prosterner, mais sans s'asseoir »"),
 dict(t="pt", q=4, x="Le mot arabe : السُّجُود")],
 s=C % 34, d=[
 ("Tu es debout, après l'inclinaison.", .5),
 ("Tu descends directement vers le sol, sans t'asseoir avant.", .5),
 ("En descendant, tu dis :", .4),
 ("اللَّهُ أَكْبَرُ.", .8),
 ("Cette position s'appelle السُّجُود. C'est la prosternation.", .9)]),
dict(p=2, h="2. Le front et le nez", g=[["sujudFront", 0]], e=[
 dict(t="geste", q=0, a="فَتُمَكِّنُ جَبْهَتَكَ وَأَنْفَكَ مِنَ الأَرْضِ", f="« Il touchera terre avec le front et avec le nez. »")],
 s=C % 34, d=[
 ("Ton front touche le sol, et ton nez aussi.", .6),
 ("On les pose bien, sans rester en l'air.", .9)]),
dict(p=2, h="3. Les mains et les bras", g=[["sujudMains", 0]], e=[
 dict(t="geste", q=0, a="بَاسِطًا يَدَيْكَ مُسْتَوِيَتَيْنِ إِلَى القِبْلَةِ", f="« ses deux mains ouvertes et bien droites en direction de la qibla, à côté des oreilles ou en deçà »"),
 dict(t="pt", q=2, x="Pas les avant-bras au sol ; les bras écartés « modérément »")],
 s=C % 34, d=[
 ("Tes deux mains sont ouvertes, à plat sur le sol.", .5),
 ("Elles sont à côté des oreilles, ou un peu plus bas. Les doigts regardent vers القِبْلَة.", .6),
 ("Les avant-bras ne touchent pas le sol. Les bras sont un peu écartés du corps, sans exagérer.", .9)]),
dict(p=2, h="4. Les pieds", g=[["sujudPieds", 0]], e=[
 dict(t="geste", q=0, a="وَتَكُونُ رِجْلَاكَ فِي سُجُودِكَ قَائِمَتَيْنِ", f="« les deux pieds seront perpendiculaires au sol, le dessous des deux gros orteils touchant terre »")],
 s=C % 34, d=[
 ("Tes deux pieds sont dressés.", .5),
 ("Le dessous des gros orteils touche le sol.", .9)]),
dict(p=2, h="Que dit-on, prosterné ?", e=[
 dict(t="mot", q=1, a="سُبْحَانَكَ رَبِّي ظَلَمْتُ نَفْسِي<br>وَعَمِلْتُ سُوءًا فَاغْفِرْ لِي", f="Gloire à Toi, mon Seigneur ! J'ai été injuste envers moi-même<br>et j'ai mal agi. Pardonne-moi donc !"), dict(t="rep", q=3)],
 s="رِسَالَة, chapitre 10, p. 34. Traduit de l'arabe : la traduction imprimée est plus courte", d=[
 ("Dans la prosternation, tu peux dire par exemple :", .4),
 ("سُبْحَانَكَ رَبِّي ظَلَمْتُ نَفْسِي وَعَمِلْتُ سُوءًا فَاغْفِرْ لِي.", .8),
 ("Gloire à Toi, mon Seigneur. J'ai été injuste envers moi-même, et j'ai mal agi. Pardonne-moi donc.", .7),
 ("À toi. سُبْحَانَكَ رَبِّي ظَلَمْتُ نَفْسِي وَعَمِلْتُ سُوءًا فَاغْفِرْ لِي.", 8.0)]),
dict(p=2, h="Tu peux aussi demander", e=[
 dict(t="cit", q=0, a="وَتَدْعُو فِي السُّجُودِ إِنْ شِئْتَ", f="« Durant la prosternation, le fidèle peut, s'il veut, faire une invocation. »"),
 dict(t="pt", q=3, x="« une immobilité parfaite »")],
 s=C % 34, d=[
 ("Tu peux dire une autre phrase, si tu veux. Et tu peux demander à اللَّه, سُبْحَانَهُ وَتَعَالَى, ce dont tu as besoin.", .6),
 ("Pour toi, pour ta famille, pour ceux que tu aimes.", .6),
 ("Combien de temps rester ? Il n'y a pas de durée fixée.", .6),
 ("Mais attends au moins que tout ton corps soit bien posé et ne bouge plus.", .9)]),
dict(p=3, h="5. S'asseoir un moment", g=[["assis", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ تَرْفَعُ رَأْسَكَ بِالتَّكْبِيرِ فَتَجْلِسُ", f="« Puis, le fidèle relèvera la tête »… « puis, il s'assoira »"),
 dict(t="pt", q=2, x="Pied gauche replié, pied droit dressé, mains sur les genoux")],
 s=C % 34, d=[
 ("Troisième partie. Tu relèves la tête, et tu t'assois. Tu dis encore :", .4),
 ("اللَّهُ أَكْبَرُ.", .8),
 ("Ton pied gauche est replié. Ton pied droit est dressé, les orteils au sol. Tes mains sont posées sur tes genoux.", .9)]),
dict(p=3, h="6. Une seconde prosternation", g=[["sujudBis", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ تَسْجُدُ الثَّانِيَةَ كَمَا فَعَلْتَ أَوَّلًا", f="« puis il fera la seconde prosternation comme la première fois »")],
 s=C % 34, d=[
 ("Puis tu te prosternes une seconde fois, exactement comme la première.", .7),
 ("Retiens bien : dans chaque tour, on s'incline une fois, et on se prosterne deux fois.", .9)]),
dict(p=4, h="7. Se lever pour le second tour", g=[["debout2", 0]], e=[
 dict(t="geste", q=0, a="ثُمَّ تَقُومُ مِنَ الأَرْضِ كَمَا أَنْتَ<br>مُعْتَمِدًا عَلَى يَدَيْكَ", f="« Puis il se relèvera directement en s'appuyant sur les deux mains »")],
 s=C % 34, d=[
 ("Quatrième partie. Tu te lèves directement, sans te rasseoir. Tu t'appuies sur tes deux mains, et tu dis :", .4),
 ("اللَّهُ أَكْبَرُ.", .8),
 ("Le premier tour est fini. Le second commence.", .9)]),
dict(p=4, h="Le second tour", e=[
 dict(t="cit", q=0, a="ثُمَّ تَقْرَأُ كَمَا قَرَأْتَ فِي الأُولَى أَوْ دُونَ ذَلِكَ", f="« Puis, il récitera du Coran, comme il l'a fait la première fois, ou moins »")],
 s=C % 34, d=[
 ("Debout, tu récites comme la première fois : la première sourate, puis une autre. La seconde peut être plus courte.", .7),
 ("Puis tu refais les mêmes gestes : l'inclinaison, et les deux prosternations.", .7),
 ("Mais à la prière de l'aube, il y a une chose en plus.", .9)]),
dict(p=5, h="Une invocation pour l'aube", e=[
 dict(t="mot", q=1, a="القُنُوت", f="l'invocation de la prière de l'aube"),
 dict(t="pt", q=2, x="Après l'inclinaison, « ou, s'il veut, avant, une fois terminée la récitation »"), dict(t="rep", q=4)],
 s=C % 34, d=[
 ("Cinquième partie. Dans le second tour de la prière de l'aube, on fait une invocation. C'est-à-dire qu'on parle à Dieu, et qu'on lui demande.", .6),
 ("Elle s'appelle القُنُوت.", .7),
 ("On la dit debout, juste après l'inclinaison. On peut aussi la dire juste avant, quand on a fini de réciter.", .7),
 ("Elle fait partie de la façon malikite de prier. D'autres musulmans ne la disent pas à l'aube, et c'est un autre avis.", .7),
 ("Répète : القُنُوت.", 3.0)]),
dict(p=5, h="L'invocation : le début", e=[
 dict(t="mot", q=1, a=Q1, f="« Ô mon Dieu, nous te demandons ton aide et ton pardon, nous croyons en Toi ; nous plaçons notre confiance en Toi »")],
 s=C % 34, d=[
 ("Voici ses mots, partie par partie. Écoute d'abord le début.", .5),
 (Q1 + ".", 1.0),
 ("Ô mon Dieu, nous te demandons ton aide et ton pardon. Nous croyons en Toi, et nous plaçons notre confiance en Toi.", .9)]),
dict(p=5, h="L'invocation : la suite", e=[
 dict(t="mot", q=0, a=Q2, f="Nous nous soumettons humblement à Toi, nous renonçons au reste,<br>et nous nous écartons de celui qui Te renie.")],
 s="رِسَالَة, chapitre 10, p. 34. Traduit de l'arabe, mot à mot", d=[
 (Q2 + ".", 1.0),
 ("Nous nous soumettons humblement à Toi. Nous renonçons à tout le reste, et nous nous écartons de celui qui Te renie.", .9)]),
dict(p=5, h="L'invocation : le cœur", e=[
 dict(t="mot", q=0, a=Q3, f="« c'est Toi que nous adorons ; c'est pour Toi que nous prions et nous prosternons »")],
 s=C % 34, d=[
 (Q3 + ".", 1.0),
 ("Ô mon Dieu, c'est Toi que nous adorons. C'est pour Toi que nous prions et que nous nous prosternons. Nous nous empressons vers Toi, et nous espérons ta miséricorde.", .9)]),
dict(p=5, h="L'invocation : la fin", e=[
 dict(t="mot", q=0, a=Q4, f="Nous craignons « ton rude châtiment. Certes, ton châtiment atteindra les infidèles »")],
 s=C % 34, d=[
 (Q4 + ".", 1.0),
 ("Et nous craignons ton rude châtiment. Certes, ton châtiment atteindra ceux qui renient.", .7),
 ("C'est long, et c'est normal de ne pas la savoir tout de suite. Apprends une partie par semaine.", .9)]),
dict(p=5, h="Tout, dans l'ordre", e=[
 dict(t="gril", q=0, m=[["sujudMains", 1, 0, "1. On se prosterne"], ["assis", 2, 0, "2. On s'assoit"], ["sujudMains", 3, 0, "3. Une seconde fois"], ["debout", 4, 0, "4. On se lève"]])],
 s="Résumé de la leçon. " + R + ", chapitre 10, p. 34", d=[
 ("Refaisons tout, dans l'ordre.", .5),
 ("Un. On se prosterne : le front et le nez au sol.", .7),
 ("Deux. On s'assoit un moment.", .7),
 ("Trois. On se prosterne une seconde fois.", .7),
 ("Quatre. On se lève pour le second tour.", .9)]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Combien de fois se prosterne-t-on dans chaque tour ?", y="Deux fois"),
 dict(t="qu", q=3, r=4, x="Qu'est-ce qui touche le sol avec le front ?", y="Le nez"),
 dict(t="qu", q=5, r=6, x="Comment s'appelle l'invocation de l'aube ?", y="القُنُوت")],
 s="Réponses : رِسَالَة, chapitre 10, p. 34", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Combien de fois se prosterne-t-on dans chaque tour ?", 4.0), ("Deux fois.", .8),
 ("Deuxième question. Qu'est-ce qui touche le sol avec le front ?", 4.0), ("Le nez.", .8),
 ("Troisième question. Comment s'appelle l'invocation de l'aube ?", 4.0), ("C'est القُنُوت.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="S'entraîner aux gestes d'un tour complet, lentement"),
 dict(t="pt", q=2, x="Apprendre le début de l'invocation de l'aube"),
 dict(t="suite", q=3, n="Leçon 14", x="Chapitre 10, suite : terminer la prière")],
 s=C % "34-35", d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Entraîne-toi aux gestes d'un tour complet, lentement.", .5),
 ("Et apprends le début de l'invocation de l'aube.", .6),
 ("Dans la leçon quatorze, nous verrons comment terminer la prière.", .6),
 ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)]),
]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 10**
> ثُمَّ تَهْوِي سَاجِدًا لَا تَجْلِسُ
> فَتُمَكِّنُ جَبْهَتَكَ وَأَنْفَكَ مِنَ الأَرْضِ
> بَاسِطًا يَدَيْكَ مُسْتَوِيَتَيْنِ إِلَى القِبْلَةِ
> وَتَكُونُ رِجْلَاكَ فِي سُجُودِكَ قَائِمَتَيْنِ
> سُبْحَانَكَ رَبِّي ظَلَمْتُ نَفْسِي وَعَمِلْتُ سُوءًا فَاغْفِرْ لِي
> وَتَدْعُو فِي السُّجُودِ إِنْ شِئْتَ
> ثُمَّ تَرْفَعُ رَأْسَكَ بِالتَّكْبِيرِ فَتَجْلِسُ
> ثُمَّ تَسْجُدُ الثَّانِيَةَ كَمَا فَعَلْتَ أَوَّلًا ثُمَّ تَقُومُ مِنَ الأَرْضِ كَمَا أَنْتَ مُعْتَمِدًا عَلَى يَدَيْكَ
> ثُمَّ تَقْرَأُ كَمَا قَرَأْتَ فِي الأُولَى أَوْ دُونَ ذَلِكَ
> اللَّهُمَّ إِنَّا نَسْتَعِينُكَ وَنَسْتَغْفِرُكَ وَنُؤْمِنُ بِكَ وَنَتَوَكَّلُ عَلَيْكَ وَنَخْنَعُ لَكَ وَنَخْلَعُ وَنَتْرُكُ مَنْ يَكْفُرُكَ
> اللَّهُمَّ إِيَّاكَ نَعْبُدُ وَلَكَ نُصَلِّي وَنَسْجُدُ وَإِلَيْكَ نَسْعَى وَنَحْفِدُ نَرْجُو رَحْمَتَكَ
> وَنَخَافُ عَذَابَكَ الجِدَّ إِنَّ عَذَابَكَ بِالكَافِرِينَ مُلْحِقٌ'''
RELECTEUR = '''- **À vérifier en priorité** : les mots du qounoût et leurs voyelles (نَخْنَعُ، نَحْفِدُ، مُلْحِقٌ). La leçon suit le texte arabe du livre.
- La phrase de la prosternation vient du texte arabe ; la traduction imprimée saute « ظلمت نفسي وعملت سوءا ». Notre traduction est-elle juste ?
- « D'autres musulmans ne la disent pas à l'aube, et c'est un autre avis » est de nous.
- « Pour toi, pour ta famille » (exemples de demandes) est de nous.
- Une partie du qounoût est dite par un vrai lecteur, le reste par la voix arabe du cours.
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
