# Leçon 36. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 36, "Vendre et acheter avec honnêteté"
PLAN = ['Rappel', "L'usure", 'Être clair et honnête', 'Prêter, commander, acheter', 'Travailler ensemble']
C = "رِسَالَة, chapitre 34, p. %s. " + B
T = [
*debut(36, "trente-sixième", "Vendre et acheter<br>avec honnêteté", "chapitre 34", [
 f"Le marché aussi est un endroit où l'on obéit à {DIEU}. On peut y gagner de l'argent, et rester droit.",
 "Voici quelques règles simples, pour vendre, acheter, prêter et travailler."]),
rappel(36, "رِسَالَة, chapitre 33, p. 84-86", [
 ("Après une séparation, qui garde les enfants ?", "D'abord la mère", "Après une séparation, qui garde les enfants ?", "D'abord la mère."),
 ("Après un décès, combien de temps attendre ?", "Quatre mois et dix jours", "Une femme a perdu son mari. Combien de temps attend-elle ?", "Quatre mois et dix jours.")]),
tb(2, "La règle de départ", "Coran, sourate 2, verset 275, cité dans la رِسَالَة, chapitre 34, p. 86. " + B, [
 cit(0, "وَأَحَلَّ اللَّهُ البَيْعَ وَحَرَّمَ الرِّبَا", "wa ahalla Llâhou l-bay‘a wa harrama r-ribâ", "« Dieu a déclaré la vente licite et il a interdit l'usure »")], [
 "Deuxième partie. Vendre est permis. Mais une chose est interdite : l'usure.",
 "L'usure, c'est gagner de l'argent sur un prêt, seulement parce que le temps passe."]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 34, p. 86", [
 mot(0, "الرِّبَا", "ar-ribâ", "l'usure, les intérêts"), rep(3)], [
 ("En arabe, l'usure se dit الرِّبَا.", .7),
 "Voici un exemple. Je te prête cent euros. Dans un mois, tu ne peux pas me rembourser.",
 "Je te dis : d'accord, mais tu me devras cent vingt euros. Voilà ce qui est interdit.",
 ("Répète : الرِّبَا.", 3.0)]),
tb(2, 'De la main à la main', "رِسَالَة, chapitre 34, p. 87. " + B, [
 pt(0, "« de l'or contre de l'or qu'à condition que les deux valeurs soient exactement semblables et que la transaction soit faite de la main à la main »"),
 pt(2, "« Quiconque achète des aliments ne peut les vendre avant d'en avoir pris livraison »")], [
 "Il y a une autre usure. Tu échanges de l'or contre de l'or ? Le même poids, et tout de suite, de la main à la main.",
 "C'est pareil pour le blé contre du blé, ou les dattes contre des dattes.",
 "Et si tu achètes de la nourriture pour la revendre, attends de l'avoir reçue."]),
tb(3, "Savoir ce que l'on achète", C % 88, [
 cit(0, "وَلَا يَجُوزُ بَيْعُ الغَرَرِ وَلَا بَيْعُ شَيْءٍ مَجْهُولٍ", "wa lâ yajoûzou bay‘ou l-gharari wa lâ bay‘ou chay’in majhoûl", "illicite : « la vente de choses aléatoires ou inconnues »"),
 pt(2, "Ni les poissons encore dans la rivière, ni un fruit qui n'est pas mûr")], [
 "Troisième partie. On ne vend pas au hasard. L'objet, le prix et la date sont clairs.",
 "On ne vend pas une boîte fermée, sans dire ce qu'il y a dedans.",
 "On ne vend pas non plus les poissons qui nagent encore dans la rivière, ni des fruits qui n'ont pas commencé à mûrir.",
 "Pourquoi ? Parce que personne ne sait ce qu'il aura. Et après, on se dispute."]),
tb(3, "Ne rien cacher", C % 88, [
 cit(1, "وَلَا يَجُوزُ فِي البُيُوعِ التَّدْلِيسُ وَلَا الغِشُّ", "wa lâ yajoûzou fi l-bouyoû‘i t-tadlîsou wa la l-ghichch", "« la tromperie consistant à cacher les défauts de l'objet vendu »"),
 pt(2, "« le fait de cacher les vices de la marchandise »")], [
 "Tu vends ton vélo, et le frein ne marche plus très bien. Est-ce que tu le dis ?",
 "Oui, tu le dis. On ne trompe pas l'acheteur.",
 "On ne cache pas un défaut, et on ne mélange pas le bon avec le mauvais.",
 "Même si tu le vends moins cher, ton argent sera propre."]),
tb(3, "Un défaut caché", C % 88, [
 cit(1, "أَوْ يَرُدَّهُ وَيَأْخُذَ ثَمَنَهُ", "aw yarouddahou wa ya’khoudha thamanah", "« ou bien le rendre et en recouvrer le prix »")], [
 "Et si c'est toi qui achètes, et que tu trouves un défaut caché ?",
 "Tu as le choix : tu gardes l'objet, ou tu le rends, et on te rend ton argent.",
 "On peut aussi se mettre d'accord avant : je l'essaie deux jours, puis je décide."]),
tb(4, "Prêter, c'est aider", C % 89, [
 cit(0, "وَلَا يَجُوزُ سَلَفٌ يَجُرُّ مَنْفَعَةً", "wa lâ yajoûzou salafoun yajourrou manfa‘a", "« Est illicite le prêt entraînant un profit »")], [
 "Quatrième partie. Quand tu prêtes, tu ne demandes rien en plus. Ni argent, ni service.",
 "Tu prêtes cent, on te rend cent.",
 "Un prêt, c'est une aide. Ce n'est pas un commerce."]),
tb(4, 'Un seul prix', "رِسَالَة, chapitre 34, p. 90. " + B, [
 pt(0, '« On ne peut, non plus, faire deux ventes en une »'),
 pt(2, "« La vente des chiens est interdite, mais il y a divergence d'opinions »")], [
 "On ne dit pas : c'est cinq si tu paies maintenant, ou dix si tu paies plus tard, sans choisir. On se met d'accord sur un seul prix.",
 "On ne vend pas non plus ce que l'on n'a pas.",
 "Et l'on ne vend pas un chien. Pour un chien utile, les savants ont plusieurs avis."]),
tb(4, "Commander à l'avance", "رِسَالَة, chapitre 34, p. 90. " + B, [
 pt(1, "« l'objet du contrat étant nettement défini qualitativement et le terme en étant fixé »")], [
 "Peut-on payer aujourd'hui, et recevoir plus tard ? Oui, si tout est clair.",
 'On décrit bien la chose, on fixe la date, et on paie au début.']),
tb(4, "Ne pas passer devant", C % 91, [
 cit(1, "وَلَا يَسُومُ أَحَدٌ عَلَى سَوْمِ أَخِيهِ", "wa lâ yasoûmou ahadoun ‘alâ sawmi akhîh", "« Nul ne devra surenchérir sur le prix offert par un premier acheteur »")], [
 "Deux personnes discutent un prix, et elles sont presque d'accord.",
 "Alors, un troisième ne vient pas prendre l'affaire.",
 "Tu te rappelles ? C'était pareil pour une demande en mariage."]),
tb(4, 'La vente est faite', "رِسَالَة, chapitre 34, p. 91. " + B, [
 pt(0, '« Le contrat de vente se forme par les paroles de consentement mutuel »')], [
 "À quel moment la vente est-elle faite ? Quand les deux ont dit qu'ils sont d'accord. Une parole donnée compte déjà."]),
tb(5, "Le salaire", C % "91-92", [
 cit(1, "وَالإِجَارَةُ جَائِزَةٌ<br>إِذَا ضَرَبَا لَهَا أَجَلًا وَسَمَّيَا الثَّمَنَ", "wa l-ijâratou jâ’izatoun idhâ darabâ lahâ ajalan wa sammaya th-thaman", "Le travail payé est permis, si l'on fixe la durée et le prix")], [
 "Cinquième partie. Tu fais travailler quelqu'un ?",
 "Avant de commencer, vous fixez deux choses : la durée, et le prix.",
 "Comme cela, à la fin, personne n'est déçu."]),
tb(5, 'Louer, réparer, transporter', "رِسَالَة, chapitre 34, p. 92. " + B, [
 pt(0, '« le louage est annulé pour la valeur correspondant au reste »'),
 pt(2, '« Les artisans sont responsables des objets, à eux confiés »')], [
 "Tu loues une maison, et elle s'écroule avant la fin ? Tu ne paies que le temps passé.",
 "Un professeur peut être payé quand l'élève sait réciter le Coran.",
 "Et l'artisan à qui l'on confie un objet doit le rendre. S'il le perd, il le rembourse."]),
tb(5, "S'associer", C % 92, [
 cit(1, "عَلَى أَنْ يَكُونَ الرِّبْحُ بَيْنَهُمَا<br>بِقَدْرِ مَا أَخْرَجَ كُلُّ وَاحِدٍ مِنْهُمَا", "‘alâ an yakoûna r-ribhou baynahoumâ bi-qadri mâ akhraja koullou wâhidin minhoumâ", "« à condition que le gain de chacune soit proportionnel à son apport »")], [
 "On peut aussi ouvrir un commerce à deux.",
 "Chacun met de l'argent. Les gains se partagent selon ce que chacun a mis.",
 "Si tu as mis la moitié, tu prends la moitié. C'est clair, et c'est juste."]),
tb(5, "L'argent de l'un, le travail de l'autre", "رِسَالَة, chapitre 34, p. 93-94. " + B, [
 pt(0, "« La commandite » est permise avec de l'argent"),
 pt(1, '« Les parties conviennent librement de la répartition des bénéfices. »')], [
 "On peut aussi s'associer autrement : l'un met l'argent, l'autre fait le commerce, et ils partagent le gain.",
 "Pour un jardin, c'est pareil. L'un a les arbres, l'autre les arrose et les soigne, et ils partagent les fruits.",
 "Et si tu as acheté des fruits encore sur l'arbre, et que la grêle en détruit le tiers ou plus, on baisse le prix."]),
*fin(36, 5, "رِسَالَة, chapitre 34, p. 86-93", [
 ("Je prête 100 euros : combien doit-on me rendre ?", "100 euros", "Je prête cent euros. Combien doit-on me rendre ?", "Cent euros, pas plus."),
 ("L'objet a un défaut : que fait-on ?", "On le dit", "Tu vends un objet qui a un défaut. Que fais-tu ?", "Je le dis à l'acheteur."),
 ("Que fixe-t-on avant un travail ?", "La durée et le prix", "Avant un travail payé, quelles sont les deux choses que l'on fixe ?", "La durée et le prix.")],
 [("Rendre une chose empruntée", "As-tu emprunté quelque chose ? Rends-le cette semaine."),
  ("Dire la vérité sur un objet que l'on vend", "Et si tu vends un objet, dis ses défauts en premier.")],
 ("Chapitres 35 et 36 : le testament, les dons et les objets trouvés", "Dans la leçon trente-sept, nous parlerons du testament, des dons, et des objets trouvés."), "رِسَالَة, chapitres 34 à 36, p. 86-100")]
SOURCES = sources("chapitre 34", ["وَالبَيْعُ عَلَى الخِيَارِ جَائِزٌ", "وَلَا يَجُوزُ بَيْعُ مَا فِي الأَنْهَارِ وَالبِرَكِ مِنَ الحِيتَانِ"])
RELECTEUR = '''- **À vérifier en priorité** : le crédit de la banque. La leçon n'en parle pas, mais la question viendra en commentaire. Que faut-il répondre ?
- Le verset : la traduction dit « sourate 2, verset 276 ». C'est le verset 275 dans la numérotation d'aujourd'hui. Il n'est pas récité : c'est un morceau de verset, écrit seulement à l'écran.
- Le défaut caché : le livre donne l'exemple d'un esclave. Le traducteur ajoute « ou autre chose ». La leçon parle d'objets.
- L'exemple du vélo, les cent euros et la boîte fermée sont de nous.
- Non repris : l'or contre l'or, la nourriture contre la nourriture, la vente à livrer (salam), la location d'animaux, le contrat d'investissement (qirâd), l'agriculture partagée, et la vente d'esclaves.''' + REGLES
