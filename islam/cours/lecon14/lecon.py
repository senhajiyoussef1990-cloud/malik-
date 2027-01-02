# Leçon 14. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : voix libres (outils/formules_libres.py). Gestes : dessins sans visage (cours/dessins.js).
from communs import *
neuf()
NUMERO, TITRE = 14, "Terminer la prière"
PLAN = ['Rappel', "S'asseoir", 'Les mots', 'Le salut', 'Après la prière']
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C = "رِسَالَة, chapitre 10, p. %s. " + B
SAL, BI = "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
T1 = "التَّحِيَّاتُ لِلَّهِ الزَّاكِيَاتُ لِلَّهِ الطَّيِّبَاتُ الصَّلَوَاتُ لِلَّهِ"
T2 = "السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللَّهِ الصَّالِحِينَ"
T3 = "أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ"
SM, RB = "اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّدٍ", "رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ"
TL = "لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ لَهُ المُلْكُ وَلَهُ الحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ"
T = [
dict(p=0, e=[dict(t="mot", q=0, a=BI, f="Bienvenue dans la quatorzième leçon")], d=[
 (SAL + ".", .5),
 ("Bienvenue dans cette quatorzième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 14", x="Terminer la prière", s="Lecture guidée de la رِسَالَة, chapitre 10")], d=[
 ("On entre dans la prière avec une phrase. On en sort avec un salut.", .5),
 ("Aujourd'hui, nous apprenons la fin de la prière. Ensuite, tu sauras prier du début à la fin.", .9)]),
dict(p=1, h="Rappel de la leçon 13", e=[
 dict(t="qu", q=1, r=2, x="Comment s'appelle la prosternation ?", y="السُّجُود"),
 dict(t="qu", q=3, r=4, x="Combien de fois se prosterne-t-on dans chaque tour ?", y="Deux fois")],
 s="رِسَالَة, chapitre 10, p. 34", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Comment s'appelle la prosternation ?", 4.0), ("C'est السُّجُود.", .8),
 ("Combien de fois se prosterne-t-on dans chaque tour ?", 4.0), ("Deux fois.", .9)]),
dict(p=2, h="1. La dernière position", g=[["assisF", 0]], e=[
 dict(t="geste", q=1, a="وَلَا تَقْعُدْ عَلَى رِجْلِكَ اليُسْرَى", f="« en évitant de s'asseoir sur le pied gauche »"),
 dict(t="pt", q=2, x="Pied droit dressé, « la partie inférieure des orteils reposant sur le sol »")],
 s=C % "34-35", d=[
 ("À la fin du dernier tour, après les deux prosternations, tu restes assis.", .6),
 ("Le pied gauche est replié, mais on ne s'assoit pas dessus. On s'assoit sur le sol.", .6),
 ("Le pied droit est dressé. Si c'est difficile, tu peux l'incliner un peu.", .9)]),
dict(p=3, h="Le mot à retenir", e=[
 dict(t="mot", q=1, a="التَّشَهُّد", f="les paroles que l'on dit assis"), dict(t="rep", q=3)],
 s="Mot tiré du livre, رِسَالَة, chapitre 10, p. 35", d=[
 ("Troisième partie. Assis, on dit des paroles importantes. Elles ont un nom.", .5),
 ("التَّشَهُّد.", .8),
 ("À l'intérieur, tu vas reconnaître l'attestation de foi.", .6),
 ("Répète : التَّشَهُّد.", 3.0)]),
dict(p=3, h="Le début", e=[
 dict(t="mot", q=1, a=T1, f="« Les salutations sont destinées à Dieu, les œuvres pies sont pour Dieu ainsi que les pieuses paroles et les prières. »"), dict(t="rep", q=3)],
 s=C % 35, d=[
 ("On commence par s'adresser à اللَّه, سُبْحَانَهُ وَتَعَالَى.", .5),
 (T1 + ".", 1.0),
 ("Les salutations, les bonnes œuvres, les bonnes paroles et les prières : tout est pour Dieu.", .7),
 ("À toi. " + T1 + ".", 8.0)]),
dict(p=3, h="La suite", e=[
 dict(t="mot", q=1, a=T2, f="« Que le Salut soit sur toi, ô Prophète, ainsi que miséricorde de Dieu et ses bénédictions ! Que le Salut soit sur nous et sur les bons serviteurs de Dieu ! »")],
 s=C % 35, d=[
 ("Puis on salue le Prophète, et on se salue les uns les autres.", .5),
 (T2 + ".", 1.0),
 ("Que le salut soit sur toi, ô Prophète, avec la miséricorde de Dieu et ses bénédictions. Que le salut soit sur nous, et sur les bons serviteurs de Dieu.", .9)]),
dict(p=3, h="L'attestation de foi", e=[
 dict(t="mot", q=1, a=T3, f="« Je témoigne qu'il n'y a d'autre divinité que Dieu unique et qu'Il n'a point d'associé. Je témoigne que Muhammad est son serviteur et son Envoyé »")],
 s=C % 35, d=[
 ("Enfin, l'attestation de foi, dans sa forme longue. Tu la connais depuis la leçon sept.", .5),
 (T3 + ".", 1.0),
 ("Je témoigne qu'il n'y a d'autre divinité que Dieu, unique, sans associé. Et je témoigne que مُحَمَّد est son serviteur et son envoyé.", .9)]),
tb(3, "C'est suffisant", C % 35, [
 pt(1, "« Si, après cela, le fidèle dit le salut final, cela est valable et suffisant. »"),
 pt(3, "« que le Paradis existe véritablement ; que l'Enfer existe véritablement ; que l'Heure viendra inéluctablement »")], [
 "Ces trois parties, tu peux les apprendre petit à petit.",
 "Quand tu les as dites, tu peux déjà terminer ta prière. C'est suffisant.",
 "Mais on peut aussi ajouter quelques belles paroles.",
 "Par exemple, on témoigne que le Paradis est vrai, que l'Enfer est vrai, et que le Jour Dernier viendra."]),
dict(p=3, h="Une prière pour le Prophète", e=[
 dict(t="mot", q=1, a=SM, f="Ô mon Dieu, bénis Muhammad et la famille de Muhammad")],
 s="رِسَالَة, chapitre 10, p. 35. Début de la formule, traduit de l'arabe", d=[
 ("On demande à Dieu de bénir le Prophète. Cela commence ainsi :", .5),
 (SM + ".", 1.0),
 ("On demande aussi à Dieu de le bénir comme il a béni إِبْرَاهِيم, عَلَيْهِ السَّلَام, et sa famille.", .9)]),
dict(p=3, h="Une demande pour ici et pour après", e=[
 dict(t="mot", q=1, a=RB, f="Seigneur, donne-nous une belle part ici-bas, une belle part dans l'au-delà, et protège-nous du châtiment du feu")],
 s="رِسَالَة, chapitre 10, p. 35. Paroles du Coran, sourate 2, verset 201. Traduit de l'arabe", d=[
 ("Et voici une demande facile à retenir.", .5),
 (RB + ".", 1.0),
 ("Seigneur, donne-nous une belle part ici-bas, et une belle part dans l'au-delà. Et protège-nous du feu.", .9)]),
tb(3, "D'autres demandes", C % 35, [
 pt(0, "« accorde-moi une miséricorde décisive, ainsi qu'à mes parents, à nos imams et à ceux qui nous précédés dans la foi »"),
 pt(1, "« pardonne-nous les péchés que nous avons commis »"),
 pt(2, "« Je me réfugie en Toi contre la séduction pendant la vie et au moment de la mort, contre l'épreuve du tombeau »")], [
 "On peut aussi prier pour ses parents, pour nos imams, et pour les croyants qui ont vécu avant nous.",
 "On peut demander pardon pour nos fautes, celles que l'on cache et celles que l'on montre.",
 "Et on demande à Dieu de nous protéger des épreuves de la vie, de la mort et de la tombe."]),
dict(p=4, h="Le salut, quand on prie seul", g=[["salamD", 1]], e=[
 dict(t="geste", q=1, a="السَّلَامُ عَلَيْكُمْ", f="« Que le salut soit sur vous »"),
 dict(t="pt", q=2, x="« une fois seulement »… « il tournera légèrement la tête à droite »")],
 s=C % 36, d=[
 ("Quatrième partie. Pour sortir de la prière, tu dis le salut.", .5),
 ("السَّلَامُ عَلَيْكُمْ.", .8),
 ("Tu regardes devant toi, puis tu tournes un peu la tête à droite.", .6),
 ("Quand tu pries seul, une seule fois suffit. L'imam fait la même chose.", .9)]),
dict(p=4, h="Le salut, derrière un imam", g=[["salamD", 0], ["salamF", 1], ["salamG", 2]], e=[
 dict(t="geste", q=0, a="وَأَمَّا المَأْمُومُ فَيُسَلِّمُ وَاحِدَةً يَتَيَامَنُ بِهَا قَلِيلًا", f="« une fois en tournant légèrement la tête à droite »"),
 dict(t="pt", q=1, x="« une deuxième fois en réponse à l'imam et droit devant lui »"),
 dict(t="pt", q=2, x="Et il répond « au fidèle placé à sa gauche et qui le lui a adressé »")],
 s=C % 36, d=[
 ("Derrière un imam, il y a au moins deux saluts. Le premier est vers la droite.", .7),
 ("Le deuxième est devant toi, pour répondre à l'imam.", .7),
 ("Et si quelqu'un à ta gauche t'a salué, tu lui réponds aussi, vers la gauche.", .9)]),
dict(p=4, h="Un autre avis : à droite, puis à gauche", g=[["salamD", 1], ["salamG", 2]], e=[
 dict(t="pt", q=0, x="Beaucoup de musulmans font deux saluts, même seuls"),
 dict(t="pt", q=3, x="Un compagnon, Saad, a vu le Prophète saluer à droite et à gauche")],
 s="Hadith rapporté par Mouslim, n° 582", d=[
 ("Tu verras beaucoup de musulmans faire deux saluts, même quand ils prient seuls.", .5),
 ("Un salut à droite :", .4), ("puis un salut à gauche.", .7),
 ("Cela vient aussi du Prophète. Un de ses compagnons l'a vu saluer des deux côtés.", .6),
 ("Alors, un salut ou deux ? Les deux existent. Avec un seul, ta prière est terminée. Avec deux, elle est belle aussi.", .9)]),
dict(p=4, h="Et les mains, quand on est assis ?", g=[["index", 0]], e=[
 dict(t="geste", q=1, a="وَيَقْبِضُ أَصَابِعَ يَدِهِ اليُمْنَى وَيَبْسُطُ السَّبَّابَةَ", f="« Il fermera les doigts de la main droite et il allongera l'index »"),
 dict(t="pt", q=2, x="« Il étendra la main gauche sur la cuisse gauche »")],
 s=C % 36, d=[
 ("Revenons au moment où tu es assis. Tes mains sont posées sur tes cuisses.", .5),
 ("À droite, tu fermes les doigts, et tu allonges l'index devant toi.", .6),
 ("À gauche, la main reste ouverte, et elle ne bouge pas.", .6),
 ("Ce doigt tendu rappelle une chose : Dieu est unique.", .6),
 ("Faut-il le faire bouger ? Les savants ne sont pas tous du même avis.", .9)]),
dict(p=5, h="Après la prière", e=[
 dict(t="lig", q=1, a="سُبْحَانَ اللَّهِ", f="« Gloire à Dieu ! »", s="33 fois"),
 dict(t="lig", q=3, a="الحَمْدُ لِلَّهِ", f="« Louange à Dieu ! »", s="33 fois"),
 dict(t="lig", q=5, a="اللَّهُ أَكْبَرُ", f="Dieu est le plus Grand", s="33 fois")],
 s=C % 36, d=[
 ("Cinquième partie. La prière est finie, mais ne pars pas tout de suite. Il est recommandé de dire trois petites phrases.", .5),
 ("سُبْحَانَ اللَّهِ.", .6), ("Gloire à Dieu. Trente-trois fois.", .7),
 ("الحَمْدُ لِلَّهِ.", .6), ("Louange à Dieu. Trente-trois fois.", .7),
 ("اللَّهُ أَكْبَرُ.", .6), ("Dieu est le plus Grand. Trente-trois fois.", .7),
 ("Compte sur tes doigts, tranquillement.", .9)]),
dict(p=5, h="La centième", e=[
 dict(t="mot", q=1, a=TL, f="« Il n'y a d'autre divinité que Dieu unique ; il n'a point d'associé.<br>À Lui le Royaume ; à Lui la louange. Il est tout-Puissant »")],
 s=C % 36, d=[
 ("Trois fois trente-trois, cela fait quatre-vingt-dix-neuf. Pour arriver à cent, on dit :", .5),
 (TL + ".", 1.0),
 ("Il n'y a d'autre divinité que Dieu, unique, sans associé. À lui le royaume, à lui la louange. Il est capable de tout.", .9)]),
tb(5, "Après la prière de l'aube", C % 36, [
 pt(0, "« de continuer à faire le dikr, à prononcer la formule de demande de pardon … jusqu'au lever du soleil »"),
 pt(2, "« cela n'a point le caractère obligatoire »")], [
 "Après la prière de l'aube, il est recommandé de rester encore un peu, jusqu'au lever du soleil.",
 "On se souvient de Dieu, on lui demande pardon, et on l'invoque.",
 "Mais ce n'est pas obligatoire."]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Quel doigt allonge-t-on, assis ?", y="L'index de la main droite"),
 dict(t="qu", q=3, r=4, x="Que dit-on pour sortir de la prière ?", y="السَّلَامُ عَلَيْكُمْ"),
 dict(t="qu", q=5, r=6, x="Combien de fois dit-on chaque petite phrase après la prière ?", y="Trente-trois fois")],
 s="Réponses : رِسَالَة, chapitre 10, p. 35-36", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Quel doigt allonge-t-on, quand on est assis ?", 4.0), ("L'index de la main droite.", .8),
 ("Deuxième question. Que dit-on pour sortir de la prière ?", 4.0), ("السَّلَامُ عَلَيْكُمْ.", .8),
 ("Troisième question. Après la prière, il faut dire chaque petite phrase : combien de fois ?", 4.0), ("Trente-trois fois.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Apprendre les paroles que l'on dit assis, partie par partie"),
 dict(t="pt", q=2, x="Revoir les gestes des leçons 12 et 13"),
 dict(t="suite", q=3, n="Leçon 15", x="Chapitre 10, suite : les cinq prières, une par une")],
 s=C % "35-37", d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Apprends les paroles que l'on dit assis, partie par partie.", .5),
 ("Et revois les gestes des leçons douze et treize.", .6),
 ("Dans la leçon quinze, nous verrons les cinq prières, une par une.", .6),
 ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)])]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 10**
> وَلَا تَقْعُدْ عَلَى رِجْلِكَ اليُسْرَى
> وَيَقْبِضُ أَصَابِعَ يَدِهِ اليُمْنَى وَيَبْسُطُ السَّبَّابَةَ
> التَّحِيَّاتُ لِلَّهِ الزَّاكِيَاتُ لِلَّهِ الطَّيِّبَاتُ الصَّلَوَاتُ لِلَّهِ السَّلَامُ عَلَيْكَ أَيُّهَا النَّبِيُّ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ السَّلَامُ عَلَيْنَا وَعَلَى عِبَادِ اللَّهِ الصَّالِحِينَ أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ فَإِنْ سَلَّمْتَ بَعْدَ هَذَا أَجْزَأَكَ
> اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّدٍ
> رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ
> ثُمَّ تَقُولُ السَّلَامُ عَلَيْكُمْ تَسْلِيمَةً وَاحِدَةً عَنْ يَمِينِكَ
> وَأَمَّا المَأْمُومُ فَيُسَلِّمُ وَاحِدَةً يَتَيَامَنُ بِهَا قَلِيلًا وَيَرُدُّ أُخْرَى عَلَى الإِمَامِ

**Hors du livre** : les deux saluts, à droite puis à gauche : Sahîh Mouslim, n° 582, d'après Saad ibn Abî Waqqâs ([sunnah.com/muslim:582](https://sunnah.com/muslim:582)).'''
RELECTEUR = '''- **À vérifier en priorité** : le salut final. Le livre dit un seul salut pour celui qui prie seul et pour l'imam. À la demande du propriétaire de la chaîne, la leçon montre aussi les deux saluts (droite, gauche), présentés comme un autre avis, avec le hadith de Mouslim n° 582. Est-ce bien dit ? « Avec deux, elle est belle aussi » est de nous.
- Les mots du tachahhoud suivent la version du livre (التحيات لله الزاكيات لله…). Un vrai lecteur dit la deuxième et la troisième partie ; la première, propre à cette version, est dite par la voix arabe du cours.
- La leçon dit de s'asseoir sur le sol, pied gauche replié. Est-ce assez clair ?
- La prière pour le Prophète : la leçon ne donne que le début, sans la partie longue du livre.
- Le verset 2:201, dit dans la prière, est dit par le lecteur des invocations.
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
