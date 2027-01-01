# Leçon 43. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 43, "Saluer, entrer et visiter"
PLAN = ['Rappel', 'Saluer', 'Qui salue qui ?', 'Entrer chez les gens', 'À la mosquée et en voyage']
C = "رِسَالَة, chapitre 43, p. %s. " + B
T = debut(43, "quarante-troisième", "Saluer, entrer<br>et visiter", "chapitre 43", [
 f"Un simple bonjour peut être une prière. Le salut des musulmans demande à {DIEU}, la paix pour l'autre.",
 "Aujourd'hui, tu apprends à saluer, et à entrer chez les gens avec respect."]) + [
rappel(43, "رِسَالَة, chapitre 42, p. 129", [
 ("Que dit-on avant de manger ?", "بِسْمِ اللَّهِ", "Quels sont les deux mots à dire avant de manger ?", "On dit : بِسْمِ اللَّهِ."),
 ("Que dit-on après ?", "الحَمْدُ لِلَّهِ", "Et que dit-on après le repas ?", "On dit : الحَمْدُ لِلَّهِ.")]),
tb(2, "Le salut", C % 130, [
 cit(1, "السَّلَامُ عَلَيْكُمْ", "as-salâmou ‘alaykoum", "« Que le salut soit sur vous »"), rep(3)], [
 "Deuxième partie. Quand on rencontre quelqu'un, on dit :",
 ("السَّلَامُ عَلَيْكُمْ.", 1.0),
 "Que la paix soit sur vous.",
 ("Répète : السَّلَامُ عَلَيْكُمْ.", 3.5)]),
tb(2, "Répondre", C % 130, [
 cit(0, "وَعَلَيْكُمُ السَّلَامُ", "wa ‘alaykoumou s-salâm", "« et sur vous le salut »"), rep(2),
 cit(3, "وَرَدُّ السَّلَامِ وَاجِبٌ<br>وَالِابْتِدَاءُ بِهِ سُنَّةٌ", "wa raddou s-salâmi wâjiboun wa l-ibtidâ’ou bihi sounna", "« Répondre au salām est d'obligation divine »")], [
 ("Et l'autre répond : وَعَلَيْكُمُ السَّلَامُ.", 1.0),
 "Sur vous aussi, la paix.",
 ("Répète : وَعَلَيْكُمُ السَّلَامُ.", 3.5),
 "Saluer le premier, c'est une sunna. Mais répondre, c'est obligatoire. Quand on te salue, ne reste donc pas silencieux.",
 "Si l'autre te salue avec une phrase plus longue, réponds-lui avec une phrase aussi belle."]),
tb(3, "Qui commence ?", C % 130, [
 cit(1, "وَلْيُسَلِّمِ الرَّاكِبُ عَلَى المَاشِي<br>وَالمَاشِي عَلَى الجَالِسِ", "wa l-yousallimi r-râkibou ‘ala l-mâchî wa l-mâchî ‘ala l-jâlis", "« le piéton doit saluer celui qui est assis »")], [
 "Troisième partie. Qui doit saluer le premier ?",
 "Celui qui est en voiture, ou à vélo, salue celui qui marche. Et celui qui marche salue celui qui est assis.",
 "Dans un groupe, si une seule personne salue, cela suffit pour tout le groupe. C'est pareil pour la réponse.",
 "Se serrer la main est une belle habitude."]),
tb(3, "Ne laisser personne de côté", C % 131, [
 cit(1, "وَلَا يَتَنَاجَى اثْنَانِ دُونَ وَاحِدٍ", "wa lâ yatanâja thnâni doûna wâhid", "« Deux personnes ne doivent pas faire des apartés »")], [
 "Vous êtes trois.",
 "Deux personnes ne se parlent pas à voix basse, en laissant la troisième toute seule.",
 "Elle pourrait croire que l'on parle d'elle. Et cela fait de la peine."]),
tb(4, "Demander la permission", C % 131, [
 cit(1, "فَلَا تَدْخُلْ بَيْتًا فِيهِ أَحَدٌ<br>حَتَّى تَسْتَأْذِنَ ثَلَاثًا", "fa-lâ tadkhoul baytan fîhi ahadoun hattâ tasta’dhina thalâthâ", "« avant d'en demander trois fois la permission »")], [
 "Quatrième partie. Tu arrives chez quelqu'un. Tu n'entres pas directement.",
 "Tu frappes, et tu demandes la permission, jusqu'à trois fois.",
 "Si l'on te répond, tu entres. Sinon, tu repars, sans te fâcher.",
 "Même dans ta famille, frappe avant d'entrer dans une chambre."]),
tb(4, "Visiter les malades", C % 131, [
 cit(0, "وَيُرَغَّبُ فِي عِيَادَةِ المَرْضَى", "wa youraghghabou fî ‘iyâdati l-mardâ", "« Il est très recommandé de visiter les malades »")], [
 "Quelqu'un est malade ? Va le voir.",
 "Reste peu de temps, parle-lui avec douceur, et demande à Dieu de le guérir."]),
tb(5, "Respecter la mosquée", C % 133, [
 pt(0, "On n'y travaille pas"), pt(1, "On n'y prend pas de repas, seulement « des choses légères »"), pt(2, "On ne s'y coupe ni la moustache, ni les ongles")], [
 "Cinquième partie. La mosquée n'est pas un atelier. On n'y fait pas son travail.",
 "On n'y mange pas un vrai repas. Quelque chose de léger et de sec, comme une datte, c'est permis.",
 "On la garde propre, comme la maison d'une personne que l'on aime."], [["mosquee", 0]]),
tb(5, "Partir en voyage", "Coran, sourate 43, versets 13 et 14, cités dans la رِسَالَة, chapitre 43, p. 133", [
 verset(1, "43:13", "سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَذَا وَمَا كُنَّا لَهُ مُقْرِنِينَ", "soubhâna l-ladhî sakhkhara lanâ hâdhâ wa mâ kounnâ lahou mouqrinîn", "« Gloire à Celui qui nous a soumis tout cela »", "سُبۡحَٰنَ ٱلَّذِي سَخَّرَ لَنَا هَٰذَا وَمَا كُنَّا لَهُۥ مُقۡرِنِينَ"),
 verset(1, "43:14", "وَإِنَّا إِلَى رَبِّنَا لَمُنْقَلِبُونَ", "wa innâ ilâ rabbinâ la-mounqaliboûn", "« C'est à notre Seigneur que nous ferons retour »", "وَإِنَّآ إِلَىٰ رَبِّنَا لَمُنقَلِبُونَ")], [
 "Tu pars en voyage ? En montant, dis : بِسْمِ اللَّهِ.",
 "Une fois installé, on récite ces mots du Coran. Ils sont à l'écran, avec les lettres françaises.",
 "On y remercie Dieu : sans Lui, nous ne pourrions pas conduire ces machines, ni ces animaux.",
 "Et quand tu as fini ce que tu avais à faire, rentre vite chez toi. Voyager, c'est fatigant."]),
] + fin(43, 5, "رِسَالَة, chapitre 43, p. 130-134", [
 ("Répondre au salut : obligatoire ?", "Oui", "Quelqu'un te salue. Est-ce obligatoire de répondre ?", "Oui."),
 ("Combien de fois demande-t-on à entrer ?", "Trois fois au plus", "Combien de fois demande-t-on la permission d'entrer ?", "Trois fois, pas plus."),
 ("Vous êtes trois : que faut-il éviter ?", "De parler bas à deux", "Vous êtes trois. Que faut-il éviter ?", "De parler à voix basse à deux.")],
 [("Saluer le premier, chaque jour", "Cette semaine, chaque jour, salue quelqu'un le premier."),
  ("Prendre des nouvelles d'un malade", "Et prends des nouvelles d'une personne malade.")],
 ("Chapitre 43, suite : les invocations de la journée", "Dans la leçon quarante-quatre, tu apprendras les petites prières de la journée, du matin au soir."), "رِسَالَة, chapitre 43, p. 130-134")
SOURCES = sources("chapitre 43", ["وَإِذَا سَلَّمَ وَاحِدٌ مِنَ الجَمَاعَةِ أَجْزَأَ عَنْهُمْ", "وَالِاسْتِئْذَانُ وَاجِبٌ"])
RELECTEUR = '''- **À vérifier en priorité** : saluer un juif ou un chrétien. Le livre (p. 131) dit de ne pas commencer par le salut, et de répondre « sur toi ». La leçon n'en parle pas, alors que beaucoup de convertis ont une famille non musulmane. Que faut-il enseigner ?
- Le voyage d'une femme seule : le livre demande un proche, sauf pour le pèlerinage obligatoire avec des gens sûrs. La leçon n'en parle pas.
- L'accolade et le baiser sur la main : l'imam Mâlik les déconseille. Non repris.
- Le salut et la réponse : le livre accepte aussi سَلَامٌ عَلَيْكُمْ.
- La voiture, le vélo, la chambre et « rentre vite chez toi » sont de nous. La dernière idée vient de la suite du hadith, qui n'est pas dans le livre.
- Les mots du Coran (sourate 43, versets 13 et 14) sont écrits, pas récités.''' + REGLES
