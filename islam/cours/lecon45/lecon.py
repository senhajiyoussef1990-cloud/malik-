# Leçon 45. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 45, "Les invocations, la mosquée et le voyage"
PLAN = ['Rappel', 'En sortant de chez soi', 'Après la prière', 'Être protégé', 'La mosquée, le Coran et le voyage']
C = "رِسَالَة, chapitre 43, p. %s. " + B
K = "أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ"
AD = "اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أَضِلَّ أَوْ أُضَلَّ أَوْ أَزِلَّ أَوْ أُزَلَّ أَوْ أَظْلِمَ أَوْ أُظْلَمَ أَوْ أَجْهَلَ أَوْ يُجْهَلَ عَلَيَّ"
T = [
*debut(45, "quarante-cinquième", "Les invocations, la mosquée<br>et le voyage", "chapitre 43", [
 f"On peut parler à {DIEU}, partout et tout le temps : en sortant de chez soi, à la mosquée, ou en voyage.",
 "Voici de petites phrases que le Prophète disait. Choisis-en une, et commence par celle-là."]),
rappel(45, "رِسَالَة, chapitre 43, p. 130-131", [
 ("Répondre au salut : obligatoire ?", "Oui", "Quelqu'un te salue. Est-ce obligatoire de répondre ?", "Oui."),
 ("Combien de fois demande-t-on à entrer ?", "Trois fois au plus", "Combien de fois demande-t-on la permission d'entrer ?", "Trois fois, pas plus.")]),
tb(2, "En sortant de chez toi", C % 132, [
 cit(1, AD.replace(" أَوْ أَزِلَّ", "<br>أَوْ أَزِلَّ").replace(" أَوْ أَجْهَلَ", "<br>أَوْ أَجْهَلَ"), "Allâhoumma innî a‘oûdhou bika an adilla aw oudall, aw azilla aw ouzall, aw azlima aw ouzlam, aw ajhala aw youjhala ‘alayy", "« garde-moi d'errer ou d'induire en erreur »… « de commettre ou de subir une iniquité »")], [
 "Deuxième partie. Tu sors de chez toi ? Écoute cette phrase.",
 (AD + ".", 1.2),
 "Mon Dieu, garde-moi de me perdre, et de perdre les autres. Garde-moi d'être injuste, et que l'on soit injuste avec moi.",
 "Quelle belle façon de commencer la journée !"]),
tb(3, "Trente-trois fois", C % 132, [
 lig(1, "سُبْحَانَ اللَّهِ", "soubhâna Llâh", "33 fois", "Gloire à Dieu"),
 lig(2, "الحَمْدُ لِلَّهِ", "al-hamdou li-Llâh", "33 fois", "Louange à Dieu"),
 lig(3, "اللَّهُ أَكْبَرُ", "Allâhou akbar", "33 fois", "Dieu est le plus grand")], [
 "Troisième partie. Après chaque prière, on répète trois phrases. Chacune, trente-trois fois.",
 ("سُبْحَانَ اللَّهِ.", 2.5), ("الحَمْدُ لِلَّهِ.", 2.5), ("اللَّهُ أَكْبَرُ.", 2.5),
 "Compte sur tes doigts. Cela prend deux ou trois minutes."]),
tb(3, "Pour arriver à cent", C % 132, [
 cit(1, "لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ<br>لَهُ المُلْكُ وَلَهُ الحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ", "lâ ilâha illa Llâhou wahdahou lâ charîka lah, lahou l-moulkou wa lahou l-hamdou wa houwa ‘alâ koulli chay’in qadîr", "« Il n'y a d'autre divinité que Dieu seul »")], [
 "Trente-trois, trois fois, cela fait quatre-vingt-dix-neuf. La centième phrase est celle-ci. Écoute.",
 ("لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ لَهُ المُلْكُ وَلَهُ الحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ.", 1.2),
 "Il n'y a pas d'autre dieu que Dieu, seul, sans associé. À Lui le royaume, à Lui la louange, et Il peut tout."]),
tb(3, 'Aux toilettes', "رِسَالَة, chapitre 43, p. 132. " + B, [
 pt(1, "« Louange à Dieu qui m'a gratifié des délices de la nourriture »")], [
 'Même en sortant des toilettes, on remercie Dieu.',
 'Il nous a donné le plaisir de manger, Il a fait sortir ce qui est mauvais, et Il a gardé notre force.']),
tb(4, "Quand tu as peur", C % 132, [
 cit(1, K, "a‘oûdhou bi-kalimâti Llâhi t-tâmmâti min charri mâ khalaq", "« Je me réfugie dans les paroles parfaites de Dieu contre ce qu'il a créé de nuisible »"), rep(3)], [
 "Quatrième partie. Tu dors dans un nouvel endroit, ou tu as peur de quelque chose ? Dis ceci.",
 (K + ".", 1.2),
 "Je me réfugie dans les paroles parfaites de Dieu, contre le mal de ce qu'Il a créé.",
 ("Écoute encore, et répète : " + K + ".", 7.0)]),
tb(4, "En rentrant chez toi", C % 133, [
 cit(1, "مَا شَاءَ اللَّهُ لَا قُوَّةَ إِلَّا بِاللَّهِ", "mâ châ’a Llâh, lâ qouwwata illâ bi-Llâh", "« Que la volonté de Dieu soit faite ! »"),
 pt(1, "« Il n'y a de puissance qu'en Dieu »")], [
 "Tu rentres chez toi ? Tu dis : ce que Dieu veut arrive, il n'y a de force qu'avec Lui.",
 "La phrase arabe est à l'écran."]),
tb(5, "Respecter la mosquée", C % 133, [
 pt(0, "On n'y travaille pas"), pt(1, "On n'y prend pas de repas, seulement « des choses légères »"), pt(2, "On ne s'y coupe ni la moustache, ni les ongles")], [
 "Cinquième partie. La mosquée n'est pas un atelier. On n'y fait pas son travail.",
 "On n'y mange pas un vrai repas. Quelque chose de léger et de sec, comme une datte, c'est permis.",
 "On la garde propre, comme la maison d'une personne que l'on aime."], [["mosquee", 0]]),
tb(5, "Peu, mais en comprenant", C % 133, [
 cit(1, "وَالتَّفَهُّمُ مَعَ قِلَّةِ القِرَاءَةِ أَفْضَلُ", "wa t-tafahhoumou ma‘a qillati l-qirâ’ati afdal", "« il est plus méritoire d'en réciter peu en s'efforçant de le bien comprendre »")], [
 "Cinquième partie. Et le Coran ?",
 "Lire tout le Coran en une semaine, c'est bien. Mais en lire peu, et bien le comprendre, c'est encore mieux.",
 "Alors, lis une page par jour, dans ta langue si tu ne lis pas l'arabe. Et réfléchis à ce que tu lis."]),
tb(5, "Partir en voyage", "Coran, sourate 43, versets 13 et 14, cités dans la رِسَالَة, chapitre 43, p. 133", [
 verset(1, "43:13", "سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ", "soubhâna l-ladhî sakhkhara lanâ hâdhâ wa mâ kounnâ lahou mouqrinîn", "« Gloire à Celui qui nous a soumis tout cela »", "سُبۡحَٰنَ ٱلَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُۥ مُقۡرِنِينَ"),
 verset(1, "43:14", "وَإِنَّا إِلَى رَبِّنَا لَمُنْقَلِبُونَ", "wa innâ ilâ rabbinâ la-mounqaliboûn", "« C'est à notre Seigneur que nous ferons retour »", "وَإِنَّآ إِلَىٰ رَبِّنَا لَمُنقَلِبُونَ")], [
 "Tu pars en voyage ? En montant, dis : بِسْمِ اللَّهِ.",
 "Une fois installé, on récite ces mots du Coran. Ils sont à l'écran, avec les lettres françaises.",
 "On y remercie Dieu : sans Lui, nous ne pourrions pas conduire ces machines, ni ces animaux.",
 "Et quand tu as fini ce que tu avais à faire, rentre vite chez toi. Voyager, c'est fatigant."]),
tb(5, 'Voyager à plusieurs', "رِسَالَة, chapitre 43, p. 133-134. " + B, [
 pt(0, "Un trajet « d'un jour et d'une nuit ou plus »"),
 pt(1, 'Pour le pèlerinage obligatoire : « accompagnée de gens sûrs »')], [
 'Pour un long voyage, un jour et une nuit ou plus, une femme part avec son mari, ou avec un proche de sa famille.',
 "Pour le pèlerinage obligatoire, un groupe de confiance suffit. D'autres savants étendent cette permission aux voyages sûrs."]),
*fin(45, 5, "رِسَالَة, chapitre 43, p. 131-133", [
 ("Après la prière : combien de fois chaque phrase ?", "33 fois", "Après la prière, combien de fois répète-t-on chaque phrase ?", "Trente-trois fois."),
 ("Peut-on faire son travail à la mosquée ?", "Non", "Peut-on faire son travail à la mosquée ?", "Non. C'est un lieu pour prier."),
 ("Coran : beaucoup, ou bien comprendre ?", "Bien comprendre", "Lire beaucoup de Coran, ou bien le comprendre : que vaut-il mieux ?", "Bien le comprendre.")],
 [("Apprendre une seule de ces phrases", "Choisis une seule de ces phrases, et apprends-la cette semaine."),
  ("Lire une page du Coran par jour", "Et lis une page du Coran par jour, dans ta langue.")],
 ("Chapitre 44 : se soigner, et rester confiant", "Dans la leçon quarante-six, nous parlerons des maladies, des médicaments, et du mauvais œil."), "رِسَالَة, chapitres 43 et 44, p. 131-135")]
SOURCES = sources("chapitre 43", ["أَنْ يُسَبِّحَ اللَّهَ ثَلَاثًا وَثَلَاثِينَ وَيُكَبِّرَ اللَّهَ ثَلَاثًا وَثَلَاثِينَ وَيَحْمَدَ اللَّهَ ثَلَاثًا وَثَلَاثِينَ", "وَأَبْقَى فِي جِسْمِي قُوَّتَهُ"])
RELECTEUR = '''- **À vérifier en priorité** : le voyage d'une femme. Le livre demande un proche, sauf pour le pèlerinage obligatoire avec des gens sûrs. Le mari, et l'autre avis, sont ajoutés par nous.
- L'ordre des trois phrases : le livre met la louange en dernier. La leçon donne l'ordre le plus courant.
- « Lis une page par jour », « dans ta langue » et « compte sur tes doigts » sont de nous.
- Les invocations longues sont raccourcies. Celle des toilettes et celle de la maison sont dites en français seulement.
- « Rentre vite chez toi » vient de la suite du hadith, qui n'est pas dans le livre.
- Les mots du Coran (sourate 43, versets 13 et 14) sont écrits, pas récités.
- Quatre phrases sont dites par Muhammad Jumah (OpenDua) avec les mots du livre.''' + REGLES
