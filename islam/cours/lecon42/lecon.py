# Leçon 42. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 42, "La propreté du corps et les habits"
PLAN = ['Rappel', 'Prendre soin de son corps', 'Les cheveux et la barbe', "S'habiller", 'Petites habitudes']
C = "رِسَالَة, chapitre 41, p. %s. " + B
T = [
*debut(42, "quarante-deuxième", "La propreté du corps<br>et les habits", "chapitre 41", [
 f"Ton corps est un cadeau de {DIEU}. En prendre soin fait partie de la religion.",
 "Aujourd'hui, nous parlons des ongles, des cheveux, et des habits."]),
rappel(42, "رِسَالَة, chapitre 40, p. 125-127", [
 ("Combien de jours peut-on rester fâché ?", "Trois au plus", "Combien de jours peut-on rester fâché ?", "Trois jours, pas plus."),
 ("Le repentir, en arabe ?", "التَّوْبَة", "Comment s'appelle le repentir, en arabe ?", "C'est التَّوْبَة.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 41, p. 127", [
 mot(1, "الفِطْرَة", "al-fitra", "la nature saine de l'être humain"), rep(3)], [
 "Deuxième partie. Certains gestes vont avec la nature de l'être humain. Il se sent mieux quand il les fait.",
 ("On appelle cela الفِطْرَة.", .7),
 "Ce sont des gestes de propreté.",
 ("Répète : الفِطْرَة.", 3.0)]),
tb(2, "Les gestes", C % 127, [
 cit(0, "قَصُّ الشَّارِبِ", "qassou ch-chârib", "« Se couper la moustache »"),
 cit(1, "وَقَصُّ الأَظْفَارِ", "wa qassou l-azfâr", "« Se couper les ongles »"),
 pt(2, "« S'épiler les aisselles », « Se raser le pubis »")], [
 "Un : on coupe le bord de la moustache, pour qu'elle ne tombe pas dans la bouche.",
 "Deux : on se coupe les ongles.",
 "Trois et quatre : on enlève les poils sous les bras, et ceux du bas du ventre.",
 "Fais-le régulièrement, sans attendre des mois."]),
tb(2, "La circoncision", C % 127, [
 cit(0, "وَالخِتَانُ لِلرِّجَالِ سُنَّةٌ", "wa l-khitânou li-r-rijâli sounna", "La circoncision, pour les garçons et les hommes : une sunna")], [
 "Le cinquième geste ne concerne que les garçons : c'est la circoncision. C'est une sunna.",
 "Tu es adulte, et tu viens de te convertir ? Ce n'est pas une condition pour être musulman. Parles-en calmement avec un médecin.",
 "Pour les filles, il n'y a rien à faire. Couper une fille est dangereux, et c'est interdit par la loi."]),
tb(3, "La barbe", C % 127, [
 cit(1, "أَنْ تُعْفَى اللِّحْيَةُ", "an tou‘fa l-lihya", "« laisser librement pousser la barbe »"),
 pt(2, "On peut la raccourcir, « si elle devient par trop longue »")], [
 "Troisième partie. Parlons de la barbe et des cheveux.",
 "Le Prophète a demandé aux hommes de laisser pousser la barbe.",
 "Si elle devient trop longue, on peut la raccourcir."]),
tb(3, "Les cheveux", C % "127-128", [
 pt(0, "Le henné est permis ; le noir est déconseillé")], [
 "Tu veux colorer tes cheveux ? Avec du henné, c'est permis.",
 "La couleur noire est déconseillée, mais elle n'est pas interdite."]),
tb(4, "Pour les hommes", C % 128, [
 pt(0, "« Le Messager de Dieu a interdit »… la soie, et les « bagues d'or »"),
 cit(2, "فَهُوَ أَنْظَفُ لِثَوْبِهِ وَأَتْقَى لِرَبِّهِ", "fa-houwa anzafou li-thawbihi wa atqâ li-rabbih", "« ce sera plus propre et plus modeste à l'égard du Seigneur »")], [
 "Quatrième partie. Comment s'habiller ? L'homme ne porte ni soie, ni or. Une bague en argent, c'est permis. La femme, elle, peut porter de l'or.",
 "Il ne laisse pas traîner son vêtement par terre, pour se montrer.",
 "Le vêtement s'arrête aux chevilles. C'est plus propre, et plus modeste."]),
tb(4, "Couvrir son corps", C % 128, [
 cit(1, "وَيُؤْمَرُ بِسَتْرِ العَوْرَةِ", "wa you’marou bi-satri l-‘awra", "« Il est ordonné de couvrir les parties honteuses »"),
 pt(3, "Pas d'« étoffes minces » qui montrent les formes")], [
 "Hommes et femmes, on s'habille avec pudeur.",
 "On cache les parties intimes, et la cuisse aussi.",
 "La femme, quand elle sort, se couvre.",
 "Son vêtement n'est pas transparent, et il ne montre pas ses formes."]),
tb(4, 'Aux bains, et aux fêtes', "رِسَالَة, chapitre 41, p. 128-129. " + B, [
 pt(0, "« L'homme n'entrera au ḥammâm que vêtu »"),
 pt(2, '« Exception est faite pour le tambourin »')], [
 "Aux bains publics, l'homme garde un vêtement autour de la taille.",
 'La femme y va seulement si elle en a besoin, pour sa santé par exemple.',
 'Et pour un mariage, on peut jouer du tambourin.']),
tb(5, "Un homme et une femme", C % 129, [
 cit(1, "وَلَا يَخْلُو رَجُلٌ بِامْرَأَةٍ<br>لَيْسَتْ مِنْهُ بِمَحْرَمٍ", "wa lâ yakhloû rajouloun bi-mra’atin laysat minhou bi-mahram", "« L'homme n'aura pas de tête à tête »")], [
 "Une dernière règle de pudeur.",
 "Un homme et une femme qui ne sont ni mariés, ni de la même famille proche, ne s'isolent pas ensemble.",
 "On laisse la porte ouverte, ou l'on reste là où il y a du monde."]),
tb(5, 'Faux cheveux et tatouages', "رِسَالَة, chapitre 41, p. 129. " + B, [
 pt(0, "« Il est interdit aux femmes d'ajouter des cheveux à leur propre chevelure et de se tatouer. »")], [
 "On n'ajoute pas de faux cheveux aux siens, et on ne se fait pas de tatouage.",
 "Tu as déjà un tatouage d'avant ? Ta prière est valable. Ne t'inquiète pas."]),
tb(5, "Petites habitudes", C % 129, [
 cit(0, "بَدَأَ بِيَمِينِهِ وَإِذَا نَزَعَ بَدَأَ بِشِمَالِهِ", "bada’a bi-yamînihi wa idhâ naza‘a bada’a bi-chimâlih", "« commencer par le pied droit »… « par le pied gauche »"),
 pt(2, "Ne pas marcher « avec une seule chaussure »")], [
 "Pour mettre tes chaussures, commence par le pied droit.",
 "Pour les enlever, commence par le pied gauche.",
 "Et ne marche pas avec une seule chaussure. Tu pourrais tomber !"]),
tb(5, 'Les images', "رِسَالَة, chapitre 41, p. 129. " + B, [
 pt(0, '« Sont blâmables les représentations figurées sur les lits … sur les murs et sur les bagues »')], [
 "Une dernière chose. On évite les images d'êtres vivants sur les murs et sur les bagues. Sur un vêtement, c'est moins grave, mais s'en passer est mieux."]),
*fin(42, 5, "رِسَالَة, chapitre 41, p. 127-129", [
 ("Quelle chaussure met-on en premier ?", "La droite", "Quelle chaussure met-on en premier ?", "La droite."),
 ("Un homme peut-il porter une bague en or ?", "Non", "Un homme peut-il porter une bague en or ?", "Non. En argent, oui."),
 ("Teindre ses cheveux au henné ?", "C'est permis", "Peut-on colorer ses cheveux avec du henné ?", "Oui, c'est permis.")],
 [("Se couper les ongles avant vendredi", "Coupe-toi les ongles avant vendredi."),
  ("Commencer par la droite, toute la semaine", "Et toute la semaine, mets ta chaussure droite en premier.")],
 ("Chapitre 42 : bien manger et bien boire", "Dans la leçon quarante-trois, nous passerons à table."), "رِسَالَة, chapitres 41 et 42, p. 127-130")]
SOURCES = sources("chapitre 41", ["وَلَا بَأْسَ بِالأَخْذِ مِنْ طُولِهَا إِذَا طَالَتْ كَثِيرًا", "وَيُنْهَى النِّسَاءُ عَنْ وَصْلِ الشَّعْرِ وَعَنِ الوَشْمِ"])
RELECTEUR = '''- **À vérifier en priorité, le livre dit autre chose** : d'après le livre (p. 127), l'excision des filles est « recommandable ». La leçon dit le contraire : c'est dangereux, et interdit par la loi. C'est un écart voulu.
- **Aussi laissé de côté** : le livre dit que la femme ne sort que voilée, et pour un motif important. La leçon dit seulement : « quand elle sort, elle se couvre ». Le mot « voile », et ce qu'il doit couvrir, ne sont pas précisés. À valider.
- La circoncision pour un converti adulte, et le tatouage d'avant (« ta prière est valable ») ne sont pas dans ce chapitre.
- La bague : le livre préfère la main gauche, et déconseille le fer. La leçon ne le dit pas.
- « D'êtres vivants » (les images) est l'explication habituelle, pas le mot du livre. Non repris : les tissus mélangés avec de la soie, et la façon de se draper.''' + REGLES
