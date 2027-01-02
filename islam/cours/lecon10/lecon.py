# Leçon 10. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 10, "Les cinq prières et leurs heures"
PLAN = ["Rappel", "Les cinq noms", "Le jour", "Le soir", "Pratique et révision"]
C8 = "رِسَالَة, chapitre 8, p. 31. " + B
C82 = "رِسَالَة, chapitre 8, p. 31-32. " + B
T = debut(10, "dixième", "Les cinq prières<br>et leurs heures", "chapitre 8", [
 "Tu sais maintenant te purifier. Il est temps de parler de la prière.",
 "Aujourd'hui, tu vas apprendre le nom des cinq prières, et l'heure de chacune."]) + [
rappel(10, "رِسَالَة, chapitre 6, p. 29", [
 ("Que veut dire le mot التَّيَمُّم ?", "Se purifier avec la terre, sans eau", "Que veut dire le mot التَّيَمُّم ?", "Se purifier avec la terre, sans eau."),
 ("Combien de fois pose-t-on les mains sur la terre ?", "Deux fois", "Et combien de fois pose-t-on les mains sur la terre ?", "Deux fois.")]),
dict(p=2, h="Les cinq noms", e=[
 dict(t="lig", q=1, a="الصُّبْح", f="À l'aube"), dict(t="lig", q=2, a="الظُّهْر", f="Au milieu du jour"),
 dict(t="lig", q=3, a="العَصْر", f="L'après-midi"), dict(t="lig", q=4, a="المَغْرِب", f="Au coucher du soleil"), dict(t="lig", q=5, a="العِشَاء", f="La nuit")],
 s=C8, d=[
 ("Deuxième partie. Il y a cinq prières dans une journée. Voici leurs noms, dans l'ordre de la journée. Écoute, puis répète après moi.", .6),
 ("À l'aube, c'est الصُّبْح.", 3.0), ("Au milieu du jour, c'est الظُّهْر.", 3.0), ("L'après-midi, c'est العَصْر.", 3.0),
 ("Au coucher du soleil, c'est المَغْرِب.", 3.0), ("Et la nuit, c'est العِشَاء.", 3.0)]),
dict(p=3, h="1. La prière de l'aube", g=[["aube", 2], ["aubeFin", 3]], e=[
 dict(t="pt", q=0, x="« considérée comme la prière centrale [dont parle le Coran] chez les gens de Médine »"),
 dict(t="geste", q=2, a="فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ", f="Début : « quand l'aurore fend [les ténèbres] en répandant de la lumière à l'extrême Est »"),
 dict(t="pt", q=3, x="Fin : « la clarté brillante qui … accompagne l'apparition du bord du disque solaire »")],
 s=C8, d=[
 ("Troisième partie : les prières du jour. La première est الصُّبْح, la prière de l'aube.", 0.6),
 ("Pour les savants de Médine, la ville du Prophète, c'est la prière du milieu, celle dont parle le Coran.", 0.7),
 ("Il fait encore nuit. Puis une première lumière apparaît dans le ciel, vers l'est. Le temps de la prière commence.", 1),
 ("Il se termine quand il fait bien clair, et que le bord du soleil va se montrer.", 0.8),
 ("Mais le mieux, c'est de prier au début.", 0.9)]),
dict(p=3, h="Une astuce : regarder l'ombre", g=[["midi", 1], ["ombre1", 3]], e=[
 dict(t="pt", q=1, x="Plante un bâton dans le sol : il fait une ombre"),
 dict(t="pt", q=2, x="Au milieu du jour, l'ombre est très courte"),
 dict(t="pt", q=3, x="Puis le soleil descend, et l'ombre grandit")],
 s="Exemple de la chaîne, pour comprendre l'ombre dont parle la رِسَالَة, chapitre 8, p. 31", d=[
 ("Pour les deux prières suivantes, on regarde l'ombre. Voici un exemple, pour bien comprendre.", 0.5),
 ("Imagine un bâton planté dans le sol. Avec le soleil, il fait une ombre.", 0.7),
 ("Au milieu du jour, le soleil est tout en haut. L'ombre est alors très courte.", 0.7),
 ("Ensuite, le soleil descend, et l'ombre grandit.", 2.4)]),
dict(p=3, h="2. La prière du milieu du jour", g=[["midi", 0], ["ombre1", 1]], e=[
 dict(t="geste", q=1, a="إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ", f="Début : « le moment où le soleil décline du milieu du ciel et où l'ombre commence à augmenter »")],
 s=C8, d=[
 ("La deuxième prière est الظُّهْر, la prière du milieu du jour.", 0.5),
 ("Le soleil est tout en haut. Dès qu'il commence à descendre, l'ombre commence à grandir. C'est l'heure de prier.", 2.4)]),
dict(p=3, h="Et en été ?", g=[["midi", 0]], e=[
 dict(t="cit", q=1, f="« En été, il est recommandé de retarder cette prière jusqu'au moment où l'ombre de chaque chose a augmenté d'un quart »"),
 dict(t="pt", q=3, x="Un autre avis : seulement « dans les mosquées, pour permettre aux fidèles d'arriver à temps »"),
 dict(t="pt", q=4, x="Un autre avis : « même s'il est seul »")],
 s=C8, d=[
 ("Et en été ?", 0.5),
 ("En été, il est recommandé de prier un peu plus tard, quand l'ombre a grandi d'un quart du bâton.", 0.7),
 ("Un quart, c'est un petit morceau : quatre quarts font un bâton entier.", 0.7),
 ("Il existe un autre avis : on attend seulement à la mosquée, pour que les gens aient le temps de venir.", 0.7),
 ("Et selon un autre encore : quand il fait très chaud, il vaut mieux attendre la fraîcheur, même quand on prie seul.", 0.9)]),
tb(3, "La fin de ce temps", C8, [
 pt(0, "« le moment où l'ombre de chaque objet devient égale à cet objet »")], [
 "Ce temps se termine quand l'ombre a grandi de la taille du bâton.",
 "On ne compte donc pas la petite ombre du milieu du jour."], [["ombre1", 0]]),
dict(p=3, h="3. La prière de l'après-midi", g=[["ombre1", 0], ["ombre2", 2]], e=[
 dict(t="geste", q=1, a="وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ", f="Début : la fin du temps de la prière précédente"),
 dict(t="pt", q=2, x="Fin : « le moment où l'ombre de chaque objet devient égale à deux fois celui-ci »")],
 s=C8, d=[
 ("La troisième prière est العَصْر, la prière de l'après-midi.", 0.5),
 ("Son temps commence quand celui de la prière précédente se termine. L'une finit, et l'autre commence.", 0.8),
 ("Il se termine quand l'ombre a grandi de deux fois la taille du bâton.", 2)]),
tb(3, "3. Deux autres avis", C8, [
 pt(0, "« faisant face au soleil, debout, sans baisser légèrement ni incliner totalement la tête, le fidèle aperçoit le soleil du regard »"),
 pt(2, "L'avis de Malik : « tant que le soleil ne pâlit pas »")], [
 "Il existe un autre avis pour le début. Mets-toi debout, face au soleil, la tête droite. Si ton regard tombe sur le soleil, le temps a commencé. Si le soleil est encore trop haut, attends.",
 ("Mais attention : ne fixe jamais le soleil, c'est dangereux pour les yeux.", .7),
 "Et pour la fin, مَالِك dit que ce temps dure tant que le soleil ne pâlit pas. Pâlir, c'est devenir moins brillant."]),
dict(p=4, h="4. La prière du coucher du soleil", g=[["couchant", 1]], e=[
 dict(t="geste", q=1, a="فَوَقْتُهَا غُرُوبُ الشَّمْسِ", f="« … son temps, c'est le coucher du soleil. »"),
 dict(t="pt", q=2, x="« Quand donc le soleil se cache derrière le voile [de la nuit tombante] cette prière est obligatoire et on ne peut la retarder. »"),
 dict(t="pt", q=3, x="« le voyageur ne peut l'abréger »")],
 s=C8, d=[
 ("Quatrième partie : les prières du soir. La quatrième prière est المَغْرِب.", 0.5),
 ("Son temps, c'est le coucher du soleil.", 1.8),
 ("Quand le soleil se cache, cette prière est obligatoire, et on ne la retarde pas. On la fait donc tout de suite.", 0.7),
 ("Même en voyage, on ne raccourcit pas cette prière.", 0.9)]),
dict(p=4, h="5. La prière de la nuit", g=[["rouge", 0], ["nuit", 2]], e=[
 dict(t="geste", q=1, a="غَيْبُوبَةُ الشَّفَقِ", f="Début : quand « disparaît la lueur crépusculaire du soir »"),
 dict(t="pt", q=3, x="Jusqu'au « premier tiers de la nuit pour ceux qui veulent la différer en raison d'une occupation ou d'une excuse »"),
 dict(t="pt", q=4, x="« Mais il vaut mieux faire cette prière tout au début de son temps. »")],
 s=C82, d=[
 ("La cinquième prière est العِشَاء, la prière de la nuit.", 0.5),
 ("Après le coucher du soleil, il reste une lueur rouge dans le ciel. Il faut attendre qu'elle disparaisse.", 0.8),
 ("Quand il n'y a plus de rouge, le temps de la prière commence.", 1.6),
 ("Tu as une occupation, ou une excuse ? Tu peux attendre jusqu'à la fin du premier tiers de la nuit. On coupe la nuit en trois parts, et on prend la première.", 0.8),
 ("Mais il vaut mieux prier tout au début.", 0.9)]),
dict(p=4, h="Avant et après cette prière", e=[
 dict(t="pt", q=0, x="« Ceux qui prient dans les mosquées, pourront sans inconvénients la retarder un peu »"),
 dict(t="cit", q=1, f="« Il est réprouvable de dormir avant et, après, de s'entretenir de choses qui n'ont point un caractère d'occupation [sérieuse]. »")],
 s="رِسَالَة, chapitre 8, p. 32. " + B, d=[
 ("À la mosquée, on peut attendre un peu, pour que les gens se rassemblent.", 0.7),
 ("Encore un conseil pour le soir : ne dors pas avant d'avoir fait cette prière. Ce n'est pas bien vu.", 0.6),
 ("Et après la prière, évite de discuter sans raison sérieuse.", 0.9)]),
dict(p=5, h="On recommence ensemble", e=[
 dict(t="gril", q=0, m=[["aube", 1, 0, "L'aube"], ["midi", 2, 0, "Milieu du jour"], ["ombre1", 3, 0, "L'après-midi"], ["couchant", 4, 0, "Coucher du soleil"], ["nuit", 5, 0, "La nuit"]])],
 s="رِسَالَة, chapitre 8, p. 31-32. Dessins de la chaîne", d=[
 ("Cinquième partie. Reprenons la journée, du matin au soir. Répète chaque nom avec moi.", .8),
 ("C'est l'aube : الصُّبْح.", 3.0), ("C'est le milieu du jour : الظُّهْر.", 3.0), ("C'est l'après-midi : العَصْر.", 3.0),
 ("C'est le coucher du soleil : المَغْرِب.", 3.0), ("C'est la nuit : العِشَاء.", 3.0)]),
dict(p=5, h="Dans la vie de tous les jours", e=[
 dict(t="pt", q=1, x="Beaucoup de mosquées donnent un calendrier avec les heures de prière"),
 dict(t="pt", q=2, x="Les heures changent un peu chaque jour, car elles suivent le soleil")],
 s="Conseil pratique de la chaîne, qui ne vient pas du livre", d=[
 ("Dois-tu planter un bâton dans ton jardin ? Non, rassure-toi.", .5),
 ("Beaucoup de mosquées donnent un calendrier, avec les heures de prière de ta ville.", .7),
 ("Ces heures changent un peu chaque jour, car elles suivent le soleil. Maintenant, tu sais pourquoi.", .9)]),
]
T += fin(10, 5, "رِسَالَة, chapitre 8, p. 31", [
 ("Comment s'appelle la prière de l'aube ?", "الصُّبْح", "Comment s'appelle la prière de l'aube ?", "C'est الصُّبْح."),
 ("Quelle prière fait-on au coucher du soleil ?", "المَغْرِب", "Quelle prière fait-on au coucher du soleil ?", "C'est المَغْرِب."),
 ("Comment s'appelle la prière de la nuit ?", "العِشَاء", "Comment s'appelle la prière de la nuit ?", "C'est العِشَاء.")], [
 ("Apprendre les cinq noms, dans l'ordre", "Apprends les cinq noms, dans l'ordre."),
 ("Regarder le ciel à l'aube, au milieu du jour et au coucher du soleil", "Et regarde le ciel à l'aube, au milieu du jour, et au coucher du soleil.")],
 ("Chapitre 9 : l'appel à la prière", "Dans la leçon onze, tu apprendras l'appel à la prière."), "رِسَالَة, chapitres 8 et 9, p. 31-32")

SOURCES = sources("chapitre 8", ["فَأَوَّلُ وَقْتِهَا انْصِدَاعُ الفَجْرِ", "إِذَا زَالَتِ الشَّمْسُ عَنْ كَبِدِ السَّمَاءِ", "وَأَوَّلُ وَقْتِ العَصْرِ آخِرُ وَقْتِ الظُّهْرِ", "فَوَقْتُهَا غُرُوبُ الشَّمْسِ", "غَيْبُوبَةُ الشَّفَقِ"])
RELECTEUR = """- **À vérifier en priorité** : le début et la fin de chaque heure. La leçon donne l'heure « de choix » que décrit le chapitre ; elle ne parle pas de l'heure « de nécessité » (ضَرُورِي), qui n'est pas dans ce chapitre. Faut-il l'ajouter ?
- L'ombre : la leçon dit « l'ombre a grandi d'une fois, puis de deux fois, la taille du bâton, à partir de l'ombre de midi » (مِثْلَهُ, مِثْلَيْهِ بَعْدَ ظِلِّ نِصْفِ النَّهَارِ). Est-ce assez clair ?
- En été : le texte arabe dit que l'ombre augmente « d'un quart » de chaque chose ; la traduction dit un quart de l'ombre de midi. La leçon suit l'arabe (un quart du bâton).
- Les deux tableaux « Une astuce » et « Dans la vie de tous les jours » sont de nous, et signalés comme tels. La phrase « ne fixe jamais le soleil » est aussi de nous, par prudence.""" + REGLES
