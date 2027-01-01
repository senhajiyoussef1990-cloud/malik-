# Leçon 44. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 44, "Les invocations de la journée"
PLAN = ['Rappel', 'Se souvenir de Dieu', 'Après la prière', 'Du matin au soir', 'Lire le Coran']
C = "رِسَالَة, chapitre 43, p. %s. " + B
K = "أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ"
AD = "اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أَضِلَّ أَوْ أُضَلَّ أَوْ أَزِلَّ أَوْ أُزَلَّ أَوْ أَظْلِمَ أَوْ أُظْلَمَ أَوْ أَجْهَلَ أَوْ يُجْهَلَ عَلَيَّ"
T = debut(44, "quarante-quatrième", "Les invocations<br>de la journée", "chapitre 43", [
 f"On peut parler à {DIEU}, partout et tout le temps : au réveil, en sortant de chez soi, ou avant de dormir.",
 "Voici de petites phrases que le Prophète disait. Choisis-en une, et commence par celle-là."]) + [
rappel(44, "رِسَالَة, chapitre 43, p. 130-131", [
 ("Répondre au salut : obligatoire ?", "Oui", "Quelqu'un te salue. Est-ce obligatoire de répondre ?", "Oui."),
 ("Combien de fois demande-t-on à entrer ?", "Trois fois au plus", "Combien de fois demande-t-on la permission d'entrer ?", "Trois fois, pas plus.")]),
tb(2, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 43, p. 130", [
 lig(1, "الذِّكْر", "adh-dhikr", "Se souvenir de Dieu", "avec la langue et le cœur"),
 lig(2, "الدُّعَاء", "ad-dou‘â’", "Demander à Dieu", "dans ta langue aussi"), rep(3)], [
 "Deuxième partie. Il y a deux mots à connaître.",
 ("Se souvenir de Dieu, c'est الذِّكْر.", .7),
 ("Demander quelque chose à Dieu, c'est الدُّعَاء.", .7),
 ("Répète : الذِّكْر.", 3.0), ("الدُّعَاء.", 3.0)]),
tb(2, "Le plus beau souvenir", C % 131, [
 cit(1, "ذِكْرُ اللَّهِ عِنْدَ أَمْرِهِ وَنَهْيِهِ", "dhikrou Llâhi ‘inda amrihi wa nahyih", "« l'évocation de Dieu dans ce qu'il ordonne et défend »")], [
 "Dire le nom de Dieu avec sa langue, c'est bien.",
 "Mais il y a mieux : se souvenir de Lui au moment d'agir. Tu allais mentir, tu penses à Lui, et tu te tais. Voilà le plus beau souvenir."]),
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
tb(4, "Le matin et le soir", C % 131, [
 cit(1, "اللَّهُمَّ بِكَ نُصْبِحُ وَبِكَ نُمْسِي<br>وَبِكَ نَحْيَا وَبِكَ نَمُوتُ", "Allâhoumma bika nousbihou wa bika noumsî wa bika nahyâ wa bika namoût", "« c'est grâce à Toi que nous voyons le matin et le soir, grâce à Toi que nous vivons »")], [
 "Quatrième partie. Le matin et le soir, on dit à Dieu :",
 "Grâce à Toi, nous arrivons au matin et au soir. Grâce à Toi, nous vivons, et nous mourons.",
 "Le matin, on ajoute : et c'est vers Toi que nous serons ressuscités. Le soir : et c'est vers Toi que nous reviendrons.",
 "La phrase arabe est à l'écran. Mais tu peux commencer en français."], [["aube", 0]]),
tb(4, "En sortant de chez toi", C % 132, [
 cit(1, AD.replace(" أَوْ أَزِلَّ", "<br>أَوْ أَزِلَّ").replace(" أَوْ أَجْهَلَ", "<br>أَوْ أَجْهَلَ"), "Allâhoumma innî a‘oûdhou bika an adilla aw oudall, aw azilla aw ouzall, aw azlima aw ouzlam, aw ajhala aw youjhala ‘alayy", "« garde-moi d'errer ou d'induire en erreur »… « de commettre ou de subir une iniquité »")], [
 "Tu sors de chez toi ? Écoute cette phrase.",
 (AD + ".", 1.2),
 "Mon Dieu, garde-moi de me perdre, et de perdre les autres. Garde-moi d'être injuste, et que l'on soit injuste avec moi.",
 "Quelle belle façon de commencer la journée !"]),
tb(4, "Quand tu as peur", C % 132, [
 cit(1, K, "a‘oûdhou bi-kalimâti Llâhi t-tâmmâti min charri mâ khalaq", "« Je me réfugie dans les paroles parfaites de Dieu contre ce qu'il a créé de nuisible »"), rep(3)], [
 "Tu dors dans un nouvel endroit, ou tu as peur de quelque chose ? Dis ceci.",
 (K + ".", 1.2),
 "Je me réfugie dans les paroles parfaites de Dieu, contre le mal de ce qu'Il a créé.",
 ("Écoute encore, et répète : " + K + ".", 7.0)]),
tb(4, "Avant de dormir", C % "131-132", [
 pt(0, "La main droite sous la joue droite"),
 cit(1, "اللَّهُمَّ بِاسْمِكَ وَضَعْتُ جَنْبِي وَبِاسْمِكَ أَرْفَعُهُ", "Allâhoumma bi-smika wada‘tou janbî wa bi-smika arfa‘ouh", "« c'est en Ton nom que j'étends mon côté ; c'est en Ton nom que je le relèverai »")], [
 "Le soir, on se couche sur le côté droit, la main droite sous la joue.",
 "Et on dit : mon Dieu, c'est en Ton nom que je me couche, et c'est en Ton nom que je me lèverai.",
 "Si Tu prends mon âme, pardonne-lui. Si Tu me la laisses, protège-la.",
 "Essaie ce soir. On s'endort le cœur léger."], [["etoiles", 0]]),
tb(5, "Peu, mais en comprenant", C % 133, [
 cit(1, "وَالتَّفَهُّمُ مَعَ قِلَّةِ القِرَاءَةِ أَفْضَلُ", "wa t-tafahhoumou ma‘a qillati l-qirâ’ati afdal", "« il est plus méritoire d'en réciter peu en s'efforçant de le bien comprendre »")], [
 "Cinquième partie. Et le Coran ?",
 "Lire tout le Coran en une semaine, c'est bien. Mais en lire peu, et bien le comprendre, c'est encore mieux.",
 "Alors, lis une page par jour, dans ta langue si tu ne lis pas l'arabe. Et réfléchis à ce que tu lis."]),
] + fin(44, 5, "رِسَالَة, chapitre 43, p. 131-133", [
 ("Après la prière : combien de fois chaque phrase ?", "33 fois", "Après la prière, combien de fois répète-t-on chaque phrase ?", "Trente-trois fois."),
 ("De quel côté se couche-t-on ?", "Le côté droit", "De quel côté se couche-t-on ?", "Sur le côté droit."),
 ("Coran : beaucoup, ou bien comprendre ?", "Bien comprendre", "Lire beaucoup de Coran, ou bien le comprendre : que vaut-il mieux ?", "Bien le comprendre.")],
 [("Apprendre une seule de ces phrases", "Choisis une seule de ces phrases, et apprends-la cette semaine."),
  ("Lire une page du Coran par jour", "Et lis une page du Coran par jour, dans ta langue.")],
 ("Chapitre 44 : se soigner, et rester confiant", "Dans la leçon quarante-cinq, nous parlerons des maladies, des médicaments, et du mauvais œil."), "رِسَالَة, chapitres 43 et 44, p. 131-135")
SOURCES = sources("chapitre 43", ["أَنْ يُسَبِّحَ اللَّهَ ثَلَاثًا وَثَلَاثِينَ وَيُكَبِّرَ اللَّهَ ثَلَاثًا وَثَلَاثِينَ وَيَحْمَدَ اللَّهَ ثَلَاثًا وَثَلَاثِينَ", "وَأَبْقَى فِي جِسْمِي قُوَّتَهُ"])
RELECTEUR = '''- **À vérifier en priorité** : la phrase du matin et du soir. Le livre dit « بِكَ نُصْبِحُ وَبِكَ نُمْسِي ». Le texte le plus connu dit « بِكَ أَصْبَحْنَا وَبِكَ أَمْسَيْنَا ». La leçon garde les mots du livre, à l'écran seulement.
- L'ordre des trois phrases : le livre met la louange en dernier. La leçon donne l'ordre le plus courant.
- « Lis une page par jour », « dans ta langue », « on s'endort le cœur léger » et « compte sur tes doigts » sont de nous.
- Les invocations longues (matin, sommeil, protection) sont raccourcies, et celle des toilettes n'est pas dite.
- Quatre phrases sont dites par Muhammad Jumah (OpenDua) avec les mots du livre.''' + REGLES
