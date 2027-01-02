# Leçon 4. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 4, "Le Jour Dernier"
PLAN = ["Rappel", "L'Heure", "Dieu pardonne", "Le Paradis et l'Enfer", "Le jugement et le pont"]
C1 = "رِسَالَة, chapitre 1, p. %s. " + B
T = debut(4, "quatrième", "Le Jour Dernier", "chapitre 1", [
 "Que se passe-t-il après la mort ? Tout le monde se pose un jour cette question.",
 f"Aujourd'hui, nous allons voir ce que nous promet {DIEU}."]) + [
rappel(4, "رِسَالَة, chapitre 1, p. 17", [
 ("Que veut dire le mot رَسُول ?", "Envoyé, messager", "Que veut dire le mot رَسُول ?", "Envoyé, messager."),
 ("Qui est le dernier des prophètes ?", "Muhammad", "Et qui est le dernier des prophètes ?", "C'est مُحَمَّد صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ.")]),
dict(p=2, h="L'Heure arrive", e=[
 dict(t="cit", q=1, a="وَأَنَّ السَّاعَةَ آتِيَةٌ لَا رَيْبَ فِيهَا", f="« l'Heure arrivera inéluctablement »")],
 s=C1 % 17, d=[
 ("Deuxième partie : l'Heure. C'est un autre nom du Jour Dernier.", 0.6),
 ("Ce jour viendra, c'est sûr. Il n'y a aucun doute.", 0.7),
 ("Et quand viendra-t-il ? Aucune date n'est donnée.", 0.9)]),
dict(p=2, h="Le retour à la vie", e=[
 dict(t="cit", q=1, a="وَأَنَّ اللَّهَ يَبْعَثُ مَنْ يَمُوتُ<br>كَمَا بَدَأَهُمْ يَعُودُونَ", f="« Dieu ressuscitera les morts », « ils redeviendront tels qu'il les avait créés »")],
 s=C1 % 17, d=[
 ("Que se passera-t-il ce jour-là ?", 0.4),
 ("Dieu ressuscitera les morts : ils reviendront à la vie.", 0.7),
 ("Est-ce difficile à croire ? Il nous a créés une première fois. Il nous fera revenir.", 0.9)]),
tb(3, "Les fautes graves", C1 % 17, [
 cit(2, "وَصَفَحَ لَهُمْ بِالتَّوْبَةِ<br>عَنْ كَبَائِرِ السَّيِّئَاتِ", None, "« multiplier pour ses serviteurs Croyants le mérite de leurs bonnes actions », « être indulgent pour leurs fautes graves s'ils s'en repentent »")], [
 "Troisième partie : le pardon. Et si j'ai mal agi ? Est-ce que tout est perdu ?",
 "Non. Dieu multiplie le bien que font les croyants.",
 "Et il pardonne leurs fautes, même graves, s'ils se repentent."]),
tb(3, "Le mot à retenir", "Mot tiré du passage lu, رِسَالَة, chapitre 1", [mot(0, "التَّوْبَة", None, "le repentir"), rep(1)], [
 "Le mot de cette leçon est التَّوْبَة. C'est le repentir : regretter sa faute, et revenir vers Dieu.",
 ("Écoute, puis répète : التَّوْبَة.", 3.0), ("Encore une fois : التَّوْبَة.", 3.0)]),
tb(3, "Les petites fautes, et la plus grave", C1 % 17, [
 cit(0, "وَغَفَرَ لَهُمُ الصَّغَائِرَ<br>بِاجْتِنَابِ الكَبَائِرِ", "wa ghafara lahoumou s-saghâ’ira bi-jtinâbi l-kabâ’ir", "« pardonner entièrement leurs péchés véniels s'ils s'abstiennent des péchés capitaux »"),
 dict(t="cit", q=2, f="« Dieu ne pardonne pas qu'on lui donne des associés, mais il pardonne à qui il veut des manquements moins graves »")], [
 "Celui qui évite les fautes graves, Dieu lui pardonne aussi les petites.",
 "Et celui qui meurt sans s'être repenti d'une faute grave ? C'est Dieu qui décide.",
 "Mais Dieu ne pardonne pas qu'on adore un autre avec lui. Le reste, il le pardonne à qui il veut."]),
tb(3, "Même un atome de bien", "Coran, sourate 99, verset 7. Trad. M. Hamidullah. Cité dans la رِسَالَة, p. 17-18", [
 dict(t="cit", q=2, a="فَمَن يَعۡمَلۡ مِثۡقَالَ ذَرَّةٍ خَيۡرٗا يَرَهُۥ ۝٧", f="« Quiconque fait un bien, fût-ce du poids d'un atome, le verra »", qf=3)], [
 "Un croyant peut être puni par le Feu pour ses fautes. Mais Dieu l'en fera sortir, grâce à sa foi.",
 "Et il le fera entrer dans son Paradis.",
 ("Car aucun bien n'est perdu. Écoute ce verset de la sourate quatre-vingt-dix-neuf.", .9), ("@099007", 1.2),
 "En voici le sens : « Quiconque fait un bien, fût-ce du poids d'un atome, le verra. » Un atome, c'est une chose minuscule."]),
tb(3, "Le Prophète intercède", C1 % 18, [
 cit(1, "وَيَخْرُجُ مِنْهَا بِشَفَاعَةِ النَّبِيِّ", "wa yakhroujou minhâ bi-chafâ‘ati n-nabiyy", "« sur l'intercession du Prophète » sortiront de l'Enfer « ceux d'entre sa nation qui auront commis des péchés capitaux »")], [
 "Le Prophète, lui aussi, aidera les siens. Il demandera pour eux le pardon de Dieu. Cela s'appelle l'intercession.",
 "Grâce à elle, des musulmans qui avaient fait des fautes graves sortiront de l'Enfer."]),
dict(p=4, h="Le Paradis", e=[
 dict(t="cit", q=1, a="خَلَقَ الجَنَّةَ<br>فَأَعَدَّهَا دَارَ خُلُودٍ لِأَوْلِيَائِهِ", f="« a créé le Paradis et l'a réservé comme éternelle demeure pour ses fidèles »")],
 s=C1 % 18, d=[
 ("Quatrième partie. Où va-t-on ensuite ? D'abord, le Paradis.", 0.5),
 ("Dieu l'a créé, et il l'a préparé pour ses fidèles.", 0.6),
 ("En arabe, on dit الجَنَّة. C'est une maison où l'on reste pour toujours.", 0.9)]),
tb(4, "La plus belle récompense", C1 % 18, [
 cit(1, "وَأَكْرَمَهُمْ فِيهَا بِالنَّظَرِ إِلَى وَجْهِهِ الكَرِيمِ", "wa akramahoum fîhâ bi-n-nazari ilâ wajhihi l-karîm", "Il « leur fait grâce d'y contempler son auguste face »"),
 pt(2, "« C'est de ce Paradis qu'il précipita sur la Terre Adam, son Prophète »")], [
 "Et quelle est la plus belle récompense du Paradis ?",
 "Ses habitants verront Dieu.",
 "C'est aussi de ce Paradis qu'Adam, que la paix soit sur lui, est descendu sur la terre."]),
dict(p=4, h="L'Enfer", e=[
 dict(t="cit", q=1, a="وَخَلَقَ النَّارَ فَأَعَدَّهَا دَارَ خُلُودٍ لِمَنْ كَفَرَ بِهِ", f="« a créé l'Enfer », pour « ceux qui ne croient point en Lui et qui s'écartent de la voie droite »")],
 s=C1 % 18, d=[
 ("Il y a aussi l'Enfer.", 0.5),
 ("Dieu l'a créé pour ceux qui ne croient pas en lui, et qui s'écartent de la voie droite.", 0.7),
 ("Mais le juge, c'est Dieu. Ce n'est pas nous.", 0.9)]),
tb(5, "Dieu vient juger", C1 % 19, [
 dict(t="cit", q=1, f="Dieu viendra, « accompagné des anges rangés », « pour inspecter les nations et leur faire rendre leurs comptes »")], [
 "Cinquième partie : le jugement.",
 "Ce jour-là, Dieu viendra, avec les anges, en rangs. Et chacun rendra ses comptes."]),
tb(5, "La balance", C1 % 19, [
 cit(1, "وَتُوضَعُ المَوَازِينُ<br>لِوَزْنِ أَعْمَالِ العِبَادِ", None, "« les balances seront disposées pour peser les actions des hommes »")], [
 "Au marché, on pèse les fruits avec une balance. Et ce jour-là, que va-t-on peser ?",
 "Nos actions. Tout ce que nous avons fait sera pesé.",
 "Si le bien pèse lourd, on a réussi."]),
dict(p=5, h="Le livre de chacun", e=[
 dict(t="cit", q=1, a="وَيُؤْتَوْنَ صَحَائِفَهُمْ بِأَعْمَالِهِمْ", f="« les hommes recevront les feuillets où sont inscrites leurs actions »")],
 s=C1 % 19, d=[
 ("Chacun recevra aussi le compte de sa vie, par écrit.", 0.4),
 ("Il recevra des pages, où ses actions sont inscrites.", 0.9)]),
dict(p=5, h="Dans la main droite", e=[
 dict(t="cit", q=0, a="فَأَمَّا مَنۡ أُوتِيَ كِتَٰبَهُۥ بِيَمِينِهِۦ ۝٧ فَسَوۡفَ يُحَاسَبُ حِسَابٗا يَسِيرٗا ۝٨ وَيَنقَلِبُ إِلَىٰٓ أَهۡلِهِۦ مَسۡرُورٗا ۝٩", f="« Celui qui recevra son livre en sa main droite sera soumis à un jugement facile, et retournera réjoui auprès de sa famille. »", qf=1)],
 s="Coran, sourate 84, versets 7 à 9. Cités en note, رِسَالَة, p. 19", d=[
 ("Et comment recevra-t-on ce livre ? Écoute ces versets de la sourate quatre-vingt-quatre.", 0.9),
 ("@084007-084009", 1.2),
 ("En voici le sens : « Celui qui recevra son livre en sa main droite sera soumis à un jugement facile, et retournera réjoui auprès de sa famille. »", 0.9)]),
tb(5, "Derrière le dos", C1 % 19, [
 dict(t="cit", q=1, f="« ceux qui le recevront par derrière leur dos, seront brûlés »")], [
 "Et les autres ?",
 "Certains recevront leur livre derrière leur dos. Ceux-là iront dans le Feu."]),
tb(5, "Le pont", C1 % 19, [
 cit(0, "وَأَنَّ الصِّرَاطَ حَقٌّ<br>يَجُوزُهُ العِبَادُ بِقَدْرِ أَعْمَالِهِمْ", None, "« son franchissement par les hommes est fonction de leurs œuvres »")], [
 "Il y a enfin un pont que chacun devra franchir. En arabe : الصِّرَاط.",
 "Chacun passera selon ce qu'il a fait.",
 "Les uns passeront vite, et seront sauvés. D'autres tomberont, à cause de leurs fautes."]),
tb(5, "Le bassin du Prophète", C1 % 20, [
 cit(0, "تَرِدُهُ أُمَّتُهُ لَا يَظْمَأُ مَنْ شَرِبَ مِنْهُ", "taridouhou oummatouhou lâ yazma’ou man chariba minh", "« où se rendra sa nation et qui apaisera la soif de ceux qui y auront bu »")], [
 "Et le Prophète aura un bassin, où viendra sa communauté.",
 "Celui qui en boit n'aura plus jamais soif.",
 "Ceux qui ont abandonné ou changé la religion en seront écartés."])] + fin(4, 5, "رِسَالَة, chapitre 1, p. 17-20", [
 ("Que veut dire le mot التَّوْبَة ?", "Le repentir", "Que veut dire le mot التَّوْبَة ?", "Le repentir."),
 ("Que pèseront les balances ?", "Les actions des hommes", "Que pèseront les balances, au Jour Dernier ?", "Les actions des hommes."),
 ("Comment s'appelle le pont ?", "الصِّرَاط", "Comment s'appelle le pont que chacun devra franchir ?", "الصِّرَاط.")],
 [("Répéter le mot التَّوْبَة", "Répète le mot التَّوْبَة."),
  ("Réécouter le verset de l'atome", "Et réécoute le verset de l'atome. Il est très court.")],
 ("Fin du chapitre 1 : la foi, en paroles et en actes", "Dans la leçon cinq, nous terminerons ce chapitre : qu'est-ce que la foi ?"), "رِسَالَة, chapitre 1, p. 20-22")
SOURCES = sources("chapitre 1", ['وَأَنَّ السَّاعَةَ آتِيَةٌ لَا رَيْبَ فِيهَا', 'وَأَنَّ اللَّهَ يَبْعَثُ مَنْ يَمُوتُ كَمَا بَدَأَهُمْ يَعُودُونَ', 'خَلَقَ الجَنَّةَ فَأَعَدَّهَا دَارَ خُلُودٍ لِأَوْلِيَائِهِ', 'وَخَلَقَ النَّارَ فَأَعَدَّهَا دَارَ خُلُودٍ لِمَنْ كَفَرَ بِهِ', 'وَيُؤْتَوْنَ صَحَائِفَهُمْ بِأَعْمَالِهِمْ']) + '''

**Coran 99:7**
> فَمَن يَعۡمَلۡ مِثۡقَالَ ذَرَّةٍ خَيۡرٗا يَرَهُۥ

**Coran 84:7**
> فَأَمَّا مَنۡ أُوتِيَ كِتَٰبَهُۥ بِيَمِينِهِۦ

**Coran 84:8**
> فَسَوۡفَ يُحَاسَبُ حِسَابٗا يَسِيرٗا

**Coran 84:9**
> وَيَنقَلِبُ إِلَىٰٓ أَهۡلِهِۦ مَسۡرُورٗا
'''
RELECTEUR = '''- Les versets 84:7-9 viennent de la note 2 de la page 19 ; le verset 99:7 est repris dans le texte de l'auteur.
- « Dieu ne pardonne pas qu'on adore un autre avec lui » : il s'agit de celui qui meurt sans s'être repenti. Faut-il le préciser ?
- « Ses habitants verront Dieu » et « Dieu viendra » : ce sont les mots du livre, sans explication. Convient-il ?
- « Ceux qui ont abandonné ou changé la religion » pour مَنْ بَدَّلَ وَغَيَّرَ : la formule convient-elle ?''' + REGLES
