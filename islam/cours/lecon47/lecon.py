# Leçon 47. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 47, "Les rêves, les jeux et la science"
PLAN = ['Rappel', 'Les rêves', 'Bâiller et éternuer', 'Les jeux et les animaux', 'La science, et la fin du livre']
C = "رِسَالَة, chapitre 45, p. %s. " + B
T = [
*debut(47, "quarante-septième", "Les rêves, les jeux<br>et la science", "chapitre 45", [
 f"Voici la dernière leçon de ce livre. Nous remercions {DIEU}, qui nous a aidés à arriver jusqu'ici.",
 "Il nous reste quelques petites règles, et un très beau conseil."]),
rappel(47, "رِسَالَة, chapitre 44, p. 134", [
 ("Le médicament ou la prière ?", "Les deux", "Quand on est malade : le médicament, ou la prière ?", "Les deux."),
 ("L'horoscope ?", "On le laisse", "Peut-on croire à l'horoscope ?", "Non, on le laisse.")]),
tb(2, "Un beau rêve", C % 135, [
 cit(1, "الرُّؤْيَا الحَسَنَةُ مِنَ الرَّجُلِ الصَّالِحِ", "ar-rou’ya l-hasanatou mina r-rajouli s-sâlih", "« Le songe heureux, chez un homme vertueux »")], [
 "Deuxième partie. Tu as fait un beau rêve ? C'est une bonne nouvelle.",
 "Le Prophète a dit que le beau rêve d'une personne pieuse est une petite partie de la prophétie.",
 "Mais un rêve ne remplace jamais le Coran, ni les règles que tu as apprises."]),
tb(2, "Un mauvais rêve", C % 135, [
 pt(0, "Souffler trois fois à gauche, avec un peu de salive"),
 cit(1, "اللَّهُمَّ إِنِّي أَعُوذُ بِكَ<br>مِنْ شَرِّ مَا رَأَيْتُ فِي مَنَامِي", "Allâhoumma innî a‘oûdhou bika min charri mâ ra’aytou fî manâmî", "« je me réfugie en Toi contre le mal de ce que j'ai vu en songe »")], [
 "Et si c'est un cauchemar ? En te réveillant, tu souffles trois fois à ta gauche, avec un tout petit peu de salive.",
 "Puis tu demandes à Dieu de te protéger du mal de ce rêve.",
 "Ensuite, tu l'oublies. Et tu ne demandes pas à n'importe qui de l'expliquer."]),
tb(3, "Quand on bâille", C % 135, [
 cit(0, "وَمَنْ تَثَاءَبَ فَلْيَضَعْ يَدَهُ عَلَى فِيهِ", "wa man tathâ’aba fa-l-yada‘ yadahou ‘alâ fîh", "« il faut se mettre la main sur la bouche »")], [
 "Troisième partie. Quand on bâille, on met la main devant la bouche.",
 "C'est une question de politesse."]),
tb(3, "Quand on éternue", C % 135, [
 lig(1, "الحَمْدُ لِلَّهِ", "al-hamdou li-Llâh", "Celui qui éternue", "« Louange à Dieu »"),
 lig(3, "يَرْحَمُكَ اللَّهُ", "yarhamouka Llâh", "Celui qui l'entend", "« Dieu te fasse miséricorde »"),
 lig(5, "يَهْدِيكُمُ اللَّهُ وَيُصْلِحُ بَالَكُمْ", "yahdîkoumou Llâhou wa youslihou bâlakoum", "Celui qui a éternué", "« Dieu vous dirige dans la voie droite »")], [
 "Éternuer, c'est toute une conversation ! Celui qui éternue dit :",
 ("الحَمْدُ لِلَّهِ.", 1.0),
 "Celui qui l'entend lui répond :",
 ("يَرْحَمُكَ اللَّهُ.", 1.0),
 "Et le premier termine :",
 ("يَهْدِيكُمُ اللَّهُ وَيُصْلِحُ بَالَكُمْ.", 1.2),
 "Que Dieu vous guide, et qu'Il améliore votre vie."]),
tb(4, "Les jeux", C % "135-136", [
 cit(0, "وَلَا يَجُوزُ اللَّعِبُ بِالنَّرْدِ وَلَا بِالشِّطْرَنْجِ", "wa lâ yajoûzou l-la‘ibou bi-n-nardi wa lâ bi-ch-chitranj", "« Ni le jeu de nard, ni le jeu d'échecs ne sont licites »"),
 pt(2, "Permis : la course de chevaux, le tir à l'arc")], [
 "Quatrième partie. Peut-on jouer ? Dans l'école malikite, les jeux de dés et les échecs ne sont pas permis.",
 "Un autre avis permet les échecs, sans argent, et sans oublier la prière.",
 "Mais on a le droit de s'amuser ! Les courses de chevaux et le tir à l'arc, par exemple, sont permis."]),
tb(4, "Les petites bêtes", C % 136, [
 cit(1, "وَلَوْ لَمْ تُقْتَلْ كَانَ أَحَبَّ إِلَيْنَا", "wa law lam touqtal kâna ahabba ilaynâ", "« il est préférable de ne pas les tuer »")], [
 "Des fourmis entrent dans ta cuisine. Peux-tu les tuer ?",
 "Si elles te gênent vraiment, et que tu n'as pas d'autre solution, oui. Mais ne pas les tuer est mieux.",
 "Et on ne brûle jamais une bête, même toute petite."]),
tb(4, "Tous enfants d'Adam", C % 136, [
 cit(1, "أَنْتُمْ بَنُو آدَمَ وَآدَمُ مِنْ تُرَابٍ", "antoum banoû Âdama wa Âdamou min tourâb", "« Vous êtes les enfants d'Adam qui lui-même a été issu de terre »")], [
 "Certains sont fiers de leur famille, de leur pays, ou de leur couleur.",
 "Le Prophète a rappelé ceci : vous êtes tous les enfants d'Adam, et Adam vient de la terre.",
 "Personne n'est donc meilleur par sa naissance. Ce qui compte, c'est le cœur, et les actes."]),
tb(5, 'Les poèmes', "رِسَالَة, chapitre 45, p. 136. " + B, [
 pt(1, "« Il n'y a pas de mal à réciter des vers »")], [
 'Cinquième partie. Aimes-tu les poèmes ? Tu peux en réciter.',
 'Mais un peu seulement : cela ne doit pas prendre toute ta vie.']),
tb(5, "Le mot à retenir", C % "136-137", [
 mot(1, "العِلْم", "al-‘ilm", "la science, le savoir"),
 pt(3, "« S'adonner à la science est la plus méritoire des œuvres »"), rep(4)], [
 "Le dernier mot de ce livre est aussi le plus beau.",
 ("C'est العِلْم.", .7),
 "C'est ce que tu fais depuis la première leçon : apprendre.",
 "Et la meilleure science, c'est celle qui te rapproche de Dieu.",
 ("Répète : العِلْم.", 3.0)]),
tb(5, "Le plus savant", C % 137, [
 cit(1, "وَالعِلْمُ دَلِيلٌ إِلَى الخَيْرَاتِ وَقَائِدٌ إِلَيْهَا", "wa l-‘ilmou dalîloun ila l-khayrâti wa qâ’idoun ilayhâ", "« La science est un guide qui conduit au bien »")], [
 "Qui est le plus savant ? Ce n'est pas celui qui parle le plus.",
 "C'est celui qui respecte le plus Dieu, et qui agit avec ce qu'il sait.",
 "La science est un guide, qui conduit au bien. Alors, suis-la."]),
tb(5, 'Suivre ceux qui savaient', "رِسَالَة, chapitre 45, p. 137. " + B, [
 pt(0, '« Recourir au Livre de Dieu … et à la Sunna de son Prophète et des Compagnons »')], [
 'Et pour ne pas se perdre ? On suit le Coran, la سُنَّة du Prophète, et ceux qui ont appris avec lui.',
 "C'est ce que tu as fait, leçon après leçon."]),
*fin(47, 5, "رِسَالَة, chapitre 45, p. 135-137", [
 ("Que dit celui qui éternue ?", "الحَمْدُ لِلَّهِ", "Que dit celui qui éternue ?", "Il dit : الحَمْدُ لِلَّهِ."),
 ("De quoi Adam a-t-il été créé ?", "De terre", "De quoi Adam a-t-il été créé ?", "De terre."),
 ("Quelle est la meilleure science ?", "Celle qui rapproche de Dieu", "Quelle est la meilleure science ?", "Celle qui te rapproche de Dieu.")],
 [("Revoir la leçon que l'on a la plus oubliée", "Revois la leçon que tu as le plus oubliée."),
  ("Apprendre une chose à quelqu'un", "Et apprends une chose à quelqu'un. Un savoir que l'on donne ne diminue pas.")],
 ("Apprendre à lire l'arabe, sur cette chaîne", "Ce livre est terminé. Mais tu n'as pas fini d'apprendre : pour lire le Coran toi-même, suis nos cours de lecture de l'arabe, sur cette chaîne."), "رِسَالَة, chapitre 45, p. 135-137")]
T[-1]["h"] = "Et maintenant ?"; T[-1]["e"][-1]["n"] = "Pour continuer"
T[-1]["d"][0] = ("Nous avons terminé le livre. Voici ton travail, pour garder ce que tu as appris.", .4)
SOURCES = sources("chapitre 45", ["وَالعِلْمُ أَفْضَلُ الأَعْمَالِ", "وَلَا يَنْبَغِي أَنْ يُفَسِّرَ الرُّؤْيَا مَنْ لَا عِلْمَ لَهُ بِهَا", "وَلَا بَأْسَ بِالسَّبَقِ بِالخَيْلِ وَبِالإِبِلِ"])
RELECTEUR = '''- **À vérifier en priorité** : les échecs. Le livre les interdit. La leçon le dit, et signale un autre avis, connu chez les chafiites.
- Les rêves : le livre dit « une quarante-sixième partie de la prophétie ». La leçon dit « une petite partie ».
- « Leur pays, ou leur couleur » et « ce qui compte, c'est le cœur, et les actes » sont de nous. Le livre oppose le croyant pieux et le pécheur malheureux.
- Les paris sur une course : le livre donne des règles précises. La leçon n'en parle pas.
- Non repris : les serpents, les lézards, les grenouilles, et l'étude des ancêtres.
- La fin annonce des cours de lecture de l'arabe sur la chaîne. À garder seulement si ces cours existent à la date de publication.
- « يهديكم الله ويصلح بالكم » est dit par Muhammad Jumah (OpenDua).''' + REGLES
