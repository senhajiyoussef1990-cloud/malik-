# Leçon 5. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 5, "La foi, en paroles et en actes"
PLAN = ["Rappel", "Qu'est-ce que la foi ?", "La vie après la mort", "Les anges et les compagnons", "Suivre et réviser"]
C1 = "رِسَالَة, chapitre 1, p. %s. " + B
T = debut(5, "cinquième", "La foi,<br>en paroles et en actes", "fin du chapitre 1", [
 "Avec cette leçon, nous terminons la première partie de notre cours : la foi.",
 "À la fin, tu sauras ce qu'est la foi, et ce qui la fait grandir."]) + [
rappel(5, "رِسَالَة, chapitre 1, p. 17 et 19", [
 ("Que veut dire le mot التَّوْبَة ?", "Le repentir", "Que veut dire le mot التَّوْبَة ?", "Le repentir."),
 ("Que pèseront les balances, au Jour Dernier ?", "Les actions des hommes", "Et que pèseront les balances, au Jour Dernier ?", "Les actions des hommes.")]),
dict(p=2, h="Trois parties", e=[
 dict(t="tri", q=0, m=[("قَوْلٌ بِاللِّسَانِ", "« en paroles »", 1), ("إِخْلَاصٌ بِالقَلْبِ", "« en dévotion<br>du cœur »", 2), ("عَمَلٌ بِالجَوَارِحِ", "« en actes<br>des membres »", 3)])],
 s=C1 % 20, d=[
 ("Deuxième partie : qu'est-ce que la foi ? Ce sont trois choses.", 0.6),
 ("Des paroles. C'est ce que dit ta langue.", 0.5),
 ("Un cœur sincère. C'est-à-dire que tu crois pour de vrai.", 0.5),
 ("Et des actes. C'est ce que fait ton corps.", 0.7),
 ("Tu reconnais ces trois mots : la langue, le cœur, les membres. C'était déjà le plan de la leçon un.", 0.9)]),
dict(p=2, h="Elle augmente, elle diminue", e=[
 dict(t="cit", q=1, a="يَزِيدُ بِزِيَادَةِ الأَعْمَالِ<br>وَيَنْقُصُ بِنَقْصِهَا", f="« elle augmente ou diminue en proportion des œuvres »")],
 s=C1 % 20, d=[
 ("La foi reste-t-elle toujours la même ? Non.", 0.4),
 ("Quand on fait le bien, la foi grandit. Quand on le fait moins, elle baisse. Ne t'étonne donc pas de la sentir changer.", 0.9)]),
tb(2, "L'un ne va pas sans l'autre", C1 % 20, [
 cit(0, "وَلَا قَوْلٌ وَعَمَلٌ إِلَّا بِنِيَّةٍ", None, "« aucune parole et aucun acte ne valent que par l'intention »"),
 pt(3, "« paroles, actes et intentions ne valent que si elles sont conformes à la Sunna »")], [
 "Dire que l'on croit, c'est bien. Mais il faut aussi agir.",
 "Ce que tu dis et ce que tu fais ne valent que par ton intention.",
 "L'intention, c'est ce que tu veux vraiment, au fond de toi.",
 "Et tout cela doit suivre la سُنَّة, l'exemple du Prophète."]),
dict(p=2, h="Une parole du Prophète", e=[
 dict(t="cit", q=1, a="", f="« Les actions ne valent que par les intentions qui les motivent. Chacun ne sera rétribué que selon son intention. »")],
 s="Hadith rapporté par al-Boukhari et Mouslim, cité en note, رِسَالَة, p. 20", d=[
 ("Deux personnes font le même geste. L'une le fait pour اللَّه, سُبْحَانَهُ وَتَعَالَى, l'autre pour être vue. Est-ce la même chose ?", 0.8),
 ("Non. Le Prophète nous a appris que chacun reçoit selon son intention.", 0.9)]),
dict(p=2, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="نِيَّة", f="l'intention"), dict(t="rep", q=1)],
 s="Mot tiré du passage lu, رِسَالَة, chapitre 1", d=[
 ("Le mot de cette leçon est نِيَّة. C'est l'intention.", .8),
 ("Écoute, puis répète : نِيَّة.", 3.0), ("Encore une fois : نِيَّة.", 3.0)]),
tb(2, "La faute n'efface pas la foi", C1 % 20, [
 cit(1, "وَأَنَّهُ لَا يَكْفُرُ أَحَدٌ بِذَنْبٍ<br>مِنْ أَهْلِ القِبْلَةِ", None, "« le péché ne suffit point à rendre les Musulmans infidèles »")], [
 "Voici une chose qui rassure beaucoup de monde.",
 "Un musulman fait un péché, c'est-à-dire une faute. Est-il encore musulman ? Oui.",
 "Il lui reste à se repentir, comme nous l'avons vu dans la leçon quatre."]),
tb(3, "Où vont les âmes ?", C1 % 20, [
 pt(1, "« les martyrs sont vivants auprès de leur Seigneur »"),
 pt(2, "« les âmes des croyants fidèles demeurent et sont dans la béatitude »"),
 pt(3, "« les âmes des réprouvés sont tourmentées jusqu'au jour de la résurrection »")], [
 "Troisième partie : après la mort, avant le Jour Dernier. Que deviennent les âmes ?",
 "Les martyrs, ceux qui sont morts pour Dieu, sont vivants auprès de leur Seigneur.",
 "Les âmes des croyants sont heureuses, jusqu'au jour où ils reviendront à la vie.",
 "Les âmes de ceux qui ont refusé Dieu souffrent, jusqu'à ce jour."]),
tb(3, "Les questions de la tombe", "رِسَالَة, chapitre 1, p. 20, et note 8. " + B, [
 cit(0, "وَأَنَّ المُؤْمِنِينَ يُفْتَنُونَ فِي قُبُورِهِمْ وَيُسْأَلُونَ", "wa anna l-mou’minîna youftanoûna fî qouboûrihim wa yous’aloûn", "« les croyants seront mis à l'épreuve dans leurs tombeaux et subiront un interrogatoire »"),
 pt(1, "« au sujet de Dieu, de la religion et du prophète »")], [
 "Dans sa tombe, le croyant sera interrogé.",
 "On lui posera des questions sur Dieu, sur sa religion et sur son prophète."]),
dict(p=3, h="La parole ferme", e=[
 dict(t="cit", q=0, a="يُثَبِّتُ ٱللَّهُ ٱلَّذِينَ ءَامَنُواْ بِٱلۡقَوۡلِ ٱلثَّابِتِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا وَفِي ٱلۡأٓخِرَةِۖ وَيُضِلُّ ٱللَّهُ ٱلظَّـٰلِمِينَۚ وَيَفۡعَلُ ٱللَّهُ مَا يَشَآءُ ۝٢٧", f="« Allah affermit les croyants par une parole ferme, dans la vie présente et dans l'au-delà. Tandis qu'Il égare les injustes. Et Allah fait ce qu'Il veut. »", qf=1)],
 s="Coran, sourate 14, verset 27. Trad. M. Hamidullah. Cité dans la رِسَالَة, p. 20-21, et note 2", d=[
 ("Et qu'est-ce qui rend le croyant solide ? Écoute ce verset de la sourate quatorze.", 0.9),
 ("@014027", 1.2),
 ("En voici le sens : « اللَّه affermit les croyants par une parole ferme, dans la vie présente et dans l'au-delà. »", 0.6),
 ("Affermir, c'est rendre solide. Et quelle est cette parole ferme ? Il n'y a d'autre divinité que Dieu.", 0.9)]),
tb(4, "Les anges qui écrivent", C1 % 21, [
 cit(1, "وَأَنَّ عَلَى العِبَادِ حَفَظَةً<br>يَكْتُبُونَ أَعْمَالَهُمْ", None, "« toutes créatures ont des gardiens qui enregistrent leurs actions »"),
 pt(3, "« l'ange de la mort prend possession des âmes par l'ordre de son Seigneur »")], [
 "Quatrième partie. Le croyant sait aussi qu'il n'est jamais seul.",
 "Chacun a des anges gardiens, qui écrivent ce qu'il fait.",
 "Ce qu'ils écrivent, c'est le livre que chacun recevra au Jour Dernier.",
 "Et un autre ange prend les âmes, sur l'ordre de Dieu. C'est l'ange de la mort."]),
tb(4, "La meilleure génération", C1 % 21, [
 dict(t="cit", q=1, f="« la meilleure génération est celle qui a vu le Messager de Dieu et a cru en lui, puis celle qui l'a suivie, puis encore la suivante »")], [
 "Quels sont les meilleurs des musulmans ?",
 "Ceux qui ont vu le Prophète et ont cru en lui. Ce sont les compagnons.",
 "Puis ceux qui sont venus après eux. Puis ceux qui sont venus encore après."]),
dict(p=4, h="Les compagnons du Prophète", e=[
 dict(t="lig", q=1, a="أَبُو بَكْرٍ", f="Le premier calife", s=""),
 dict(t="lig", q=2, a="عُمَرُ", f="Le deuxième calife", s=""),
 dict(t="lig", q=3, a="عُثْمَانُ", f="Le troisième calife", s=""),
 dict(t="lig", q=4, a="عَلِيٌّ", f="Le quatrième calife", s="")],
 s=C1 % 21, d=[
 ("Voici les quatre meilleurs compagnons, dans l'ordre.", 0.5),
 ("أَبُو بَكْرٍ.", 0.5),
 ("ثُمَّ عُمَرُ.", 0.5),
 ("ثُمَّ عُثْمَانُ.", 0.5),
 ("ثُمَّ عَلِيٌّ.", 0.7),
 ("Ce sont les quatre premiers califes : ceux qui ont dirigé les musulmans après le Prophète. Que Dieu les garde tous.", 0.5),
 ("Des compagnons, on ne parle qu'en bien, et avec respect.", 0.7),
 ("Et s'ils n'étaient pas d'accord entre eux, on n'en parle pas.", 0.9)]),
tb(5, "Obéir et suivre", "رِسَالَة, chapitre 1, p. 21, et note 5. " + B, [
 cit(1, "وَالطَّاعَةُ لِأَئِمَّةِ المُسْلِمِينَ<br>مِنْ وُلَاةِ أُمُورِهِمْ وَعُلَمَائِهِمْ", "wa t-tâ‘atou li-a’immati l-mouslimîna min woulâti oumoûrihim wa ‘oulamâ’ihim", "« tant à ceux qui sont chargés de les gouverner qu'à leurs savants »"),
 pt(2, "« tant qu'il ne lui est pas ordonné de commettre un péché »")], [
 "Cinquième partie. Qui faut-il suivre ?",
 "Le musulman obéit à ceux qui dirigent les musulmans, et à leurs savants.",
 "Mais si quelqu'un lui demande de faire un péché, il n'obéit pas.",
 "Il suit aussi les premiers musulmans, et il demande à Dieu de leur pardonner."]),
tb(5, "Ne pas se disputer", C1 % 21, [
 cit(0, "وَتَرْكُ المِرَاءِ وَالجِدَالِ فِي الدِّينِ", "wa tarkou l-mirâ’i wa l-jidâli fi d-dîn", "« on doit éviter les disputes de mauvaise foi »"),
 pt(1, "« l'on doit s'abstenir des innovations des novateurs »")], [
 "En religion, on ne se dispute pas pour avoir raison.",
 "Et on n'invente rien. On garde ce que le Prophète nous a appris.",
 "Bravo ! Tu as maintenant les bases de la foi."])] + fin(5, 5, "رِسَالَة, chapitre 1, p. 20-21", [
 ("Quelles sont les trois parties de la foi ?", "La parole, le cœur, les actes", "Quelles sont les trois parties de la foi ?", "La parole, le cœur et les actes."),
 ("Que veut dire le mot نِيَّة ?", "L'intention", "Que veut dire le mot نِيَّة ?", "L'intention."),
 ("Une faute fait-elle sortir de l'islam ?", "Non", "Une faute fait-elle sortir de l'islam ?", "Non. Il faut se repentir.")],
 [("Retenir le mot نِيَّة", "Retiens le mot نِيَّة."),
  ("Avant une bonne action, penser à son intention", "Et avant une bonne action, demande-toi : pour qui est-ce que je la fais ?")],
 ("Chapitres 2 et 3 : se préparer à prier", "Dans la leçon six, nous passons à la pratique : comment se préparer à prier."), "رِسَالَة, chapitres 2 et 3, p. 22-26")
SOURCES = sources("chapitre 1", ['يَزِيدُ بِزِيَادَةِ الأَعْمَالِ وَيَنْقُصُ بِنَقْصِهَا', 'وَأَنَّ الإِيمَانَ قَوْلٌ بِاللِّسَانِ وَإِخْلَاصٌ بِالقَلْبِ وَعَمَلٌ بِالجَوَارِحِ', 'أَبُو بَكْرٍ ثُمَّ عُمَرُ ثُمَّ عُثْمَانُ ثُمَّ عَلِيٌّ']) + '''

**Coran 14:27**
> يُثَبِّتُ ٱللَّهُ ٱلَّذِينَ ءَامَنُواْ بِٱلۡقَوۡلِ ٱلثَّابِتِ فِي ٱلۡحَيَوٰةِ ٱلدُّنۡيَا وَفِي ٱلۡأٓخِرَةِۖ وَيُضِلُّ ٱللَّهُ ٱلظَّـٰلِمِينَۚ وَيَفۡعَلُ ٱللَّهُ مَا يَشَآءُ
'''
RELECTEUR = '''- وَلَا قَوْلٌ وَعَمَلٌ إِلَّا بِنِيَّةٍ : nous avons mis les voyelles en pensant au verbe sous-entendu (« ne sont complets »). Est-ce la bonne lecture ?
- « La faute n'efface pas la foi » : la leçon ne parle pas du péché que l'on tient pour permis. Faut-il le préciser ?
- L'obéissance aux dirigeants : la limite (« tant qu'il ne lui est pas ordonné de commettre un péché ») vient de la note 5 de la page 21.
- « Ceux qui ont refusé Dieu » pour أَهْلِ الشَّقَاوَةِ : la formule convient-elle ?
- La parole ferme vient de la note 2 de la page 21 ; le hadith de l'intention, de la note 4 de la page 20.
- لَا يَكْفُرُ : nous avons suivi la traduction. Faut-il lire لَا يُكَفَّرُ (« n'est déclaré mécréant ») ?''' + REGLES
