# Leçon 44. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 44, "Saluer, visiter et se souvenir de Dieu"
PLAN = ['Rappel', 'Saluer', 'Qui salue qui ?', 'Entrer, et visiter', 'Se souvenir de Dieu']
C = "رِسَالَة, chapitre 43, p. %s. " + B
T = [
*debut(44, "quarante-quatrième", "Saluer, visiter<br>et se souvenir de Dieu", "chapitre 43", [
 f"Un simple bonjour peut être une prière. Le salut des musulmans demande à {DIEU}, la paix pour l'autre.",
 "Aujourd'hui, tu apprends à saluer, à entrer chez les gens avec respect, et à te souvenir de Dieu."]),
rappel(44, "رِسَالَة, chapitre 42, p. 129", [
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
tb(3, 'Avec les juifs et les chrétiens', "رِسَالَة, chapitre 43, p. 131. " + B, [
 pt(0, '« On ne devra pas adresser le premier le salām aux Juifs ou aux Chrétiens »'),
 pt(1, '« il faut répondre : ʿalayka »')], [
 "Une personne juive ou chrétienne n'est pas saluée en premier avec cette phrase-là. Si elle te salue ainsi, tu réponds : sur toi aussi.",
 'Certains savants permettent de commencer. Et bien sûr, on reste toujours poli : on dit bonjour à sa famille et à ses voisins.']),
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
tb(4, "Ne laisser personne de côté", C % 131, [
 cit(1, "وَلَا يَتَنَاجَى اثْنَانِ دُونَ وَاحِدٍ", "wa lâ yatanâja thnâni doûna wâhid", "« Deux personnes ne doivent pas faire des apartés »")], [
 "Vous êtes trois.",
 "Deux personnes ne se parlent pas à voix basse, en laissant la troisième toute seule.",
 "Elle pourrait croire que l'on parle d'elle. Et cela fait de la peine."]),
tb(5, "Deux mots à retenir", "Mots tirés du livre, رِسَالَة, chapitre 43, p. 130", [
 lig(1, "الذِّكْر", "adh-dhikr", "Se souvenir de Dieu", "avec la langue et le cœur"),
 lig(2, "الدُّعَاء", "ad-dou‘â’", "Demander à Dieu", "dans ta langue aussi"), rep(3)], [
 "Cinquième partie. Se souvenir de Dieu. Il y a deux mots à connaître.",
 ("Se souvenir de Dieu, c'est الذِّكْر.", .7),
 ("Demander quelque chose à Dieu, c'est الدُّعَاء.", .7),
 ("Répète : الذِّكْر.", 3.0), ("الدُّعَاء.", 3.0)]),
tb(5, "Le plus beau souvenir", C % 131, [
 cit(1, "ذِكْرُ اللَّهِ عِنْدَ أَمْرِهِ وَنَهْيِهِ", "dhikrou Llâhi ‘inda amrihi wa nahyih", "« l'évocation de Dieu dans ce qu'il ordonne et défend »")], [
 "Dire le nom de Dieu avec sa langue, c'est bien.",
 "Mais il y a mieux : se souvenir de Lui au moment d'agir. Tu allais mentir, tu penses à Lui, et tu te tais. Voilà le plus beau souvenir."]),
tb(5, "Le matin et le soir", C % 131, [
 cit(1, "اللَّهُمَّ بِكَ نُصْبِحُ وَبِكَ نُمْسِي<br>وَبِكَ نَحْيَا وَبِكَ نَمُوتُ", "Allâhoumma bika nousbihou wa bika noumsî wa bika nahyâ wa bika namoût", "« c'est grâce à Toi que nous voyons le matin et le soir, grâce à Toi que nous vivons »")], [
 "Le matin et le soir, on dit à Dieu :",
 "Grâce à Toi, nous arrivons au matin et au soir. Grâce à Toi, nous vivons, et nous mourons.",
 "Le matin, on ajoute : et c'est vers Toi que nous serons ressuscités. Le soir : et c'est vers Toi que nous reviendrons.",
 "La phrase arabe est à l'écran. Mais tu peux commencer en français."], [["aube", 0]]),
tb(5, "Avant de dormir", C % "131-132", [
 pt(0, "La main droite sous la joue droite"),
 cit(1, "اللَّهُمَّ بِاسْمِكَ وَضَعْتُ جَنْبِي وَبِاسْمِكَ أَرْفَعُهُ", "Allâhoumma bi-smika wada‘tou janbî wa bi-smika arfa‘ouh", "« c'est en Ton nom que j'étends mon côté ; c'est en Ton nom que je le relèverai »")], [
 "Le soir, on se couche sur le côté droit, la main droite sous la joue.",
 "Et on dit : mon Dieu, c'est en Ton nom que je me couche, et c'est en Ton nom que je me lèverai.",
 "Si Tu prends mon âme, pardonne-lui. Si Tu me la laisses, protège-la.",
 "Essaie ce soir. On s'endort le cœur léger."], [["etoiles", 0]]),
*fin(44, 5, "رِسَالَة, chapitre 43, p. 130-132", [
 ("Répondre au salut : obligatoire ?", "Oui", "Quelqu'un te salue. Est-ce obligatoire de répondre ?", "Oui."),
 ("Combien de fois demande-t-on à entrer ?", "Trois fois au plus", "Combien de fois demande-t-on la permission d'entrer ?", "Trois fois, pas plus."),
 ("Vous êtes trois : que faut-il éviter ?", "De parler bas à deux", "Vous êtes trois. Que faut-il éviter ?", "De parler à voix basse à deux.")],
 [("Saluer le premier, chaque jour", "Cette semaine, chaque jour, salue quelqu'un le premier."),
  ("Prendre des nouvelles d'un malade", "Et prends des nouvelles d'une personne malade.")],
 ("Chapitre 43, suite : les invocations, la mosquée et le voyage", "Dans la leçon quarante-cinq, tu apprendras d'autres petites prières, et les règles de la mosquée et du voyage."), "رِسَالَة, chapitre 43, p. 130-134")]
SOURCES = sources("chapitre 43", ["وَإِذَا سَلَّمَ وَاحِدٌ مِنَ الجَمَاعَةِ أَجْزَأَ عَنْهُمْ", "وَالِاسْتِئْذَانُ وَاجِبٌ"])
RELECTEUR = '''- **À vérifier en priorité** : saluer un juif ou un chrétien (p. 131). La leçon dit la règle du livre, puis ajoute deux phrases de nous : « certains savants permettent de commencer », et « on dit bonjour à sa famille ».
- **À vérifier en priorité** : la phrase du matin et du soir. Le livre dit « بِكَ نُصْبِحُ وَبِكَ نُمْسِي ». Le texte le plus connu dit « بِكَ أَصْبَحْنَا وَبِكَ أَمْسَيْنَا ». La leçon garde les mots du livre, à l'écran seulement.
- Les invocations longues (matin, sommeil) sont raccourcies. « On s'endort le cœur léger » est de nous.
- L'accolade et le baiser sur la main : l'imam Mâlik les déconseille. Non repris.
- Le salut et la réponse : le livre accepte aussi سَلَامٌ عَلَيْكُمْ.
- La voiture, le vélo et la chambre sont de nous.''' + REGLES
