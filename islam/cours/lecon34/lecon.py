# Leçon 34. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 34, "Le mariage"
PLAN = ['Rappel', 'Ce qu\'il faut', 'Ce qui est interdit', 'Avec qui ?', 'Vivre ensemble']
C = "رِسَالَة, chapitre 32, p. %s. " + B
T = [
*debut(34, "trente-quatrième", "Le mariage", "chapitre 32", [
 f"Deux personnes veulent vivre ensemble, devant {DIEU}, et devant les gens. C'est un beau projet, et c'est aussi un contrat.",
 "Que faut-il pour que ce mariage soit valable ?"]),
rappel(34, "رِسَالَة, chapitre 31, p. 74", [
 ("Par qui jure-t-on ?", "Par Dieu, ou on se tait", "Quand on doit jurer, par qui jure-t-on ?", "Par Dieu. Ou bien on se tait."),
 ("Comment réparer un serment ?", "Nourrir dix pauvres", "Et comment répare-t-on un serment ?", "On donne à manger à dix pauvres.")]),
tb(2, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 32, p. 76", [
 mot(1, "النِّكَاح", "an-nikâh", "le mariage"), rep(3)], [
 "Deuxième partie. Le mot du jour.",
 ("C'est النِّكَاح.", .7),
 "Le mariage se fait avec des paroles claires, devant des témoins.",
 ("Répète : النِّكَاح.", 3.0)]),
tb(2, "Ce qu'il faut", C % 76, [
 cit(0, "وَلَا نِكَاحَ إِلَّا بِوَلِيٍّ وَصَدَاقٍ وَشَاهِدَيْ عَدْلٍ", "wa lâ nikâha illâ bi-waliyyin wa sadâqin wa châhiday ‘adl", "« tuteur matrimonial »… « la dot »… « deux témoins »"),
 pt(1, "Le responsable de la mariée"), pt(2, "Un don pour elle"), pt(3, "Deux témoins honnêtes")], [
 "Que faut-il ? Trois choses, en plus de l'accord des deux mariés.",
 "Un : la mariée a un responsable, souvent son père. C'est lui qui conclut le contrat pour elle.",
 "Deux : le mari fait un don à sa femme. Ce don est à elle, à personne d'autre.",
 "Trois : il y a deux témoins honnêtes. Sans eux, les mariés ne vivent pas encore ensemble."]),
tb(2, "Son accord à elle", C % "76-77", [
 cit(2, "إِلَّا بِرِضَاهَا وَتَأْذَنُ بِالقَوْلِ", "illâ bi-ridâhâ wa ta’dhanou bi-l-qawl", "La femme déjà mariée une fois : « qu'avec son consentement explicite »")], [
 "Arrêtons-nous sur l'accord de la femme. On ne marie personne de force.",
 "La jeune fille peut montrer son accord simplement.",
 "Celle qui a déjà été mariée le dit avec des mots.",
 "Et rappelle-toi : dans ton pays, la loi fixe un âge, et elle demande l'accord des deux. On respecte cette loi."]),
tb(3, "Une demande à la fois", C % 77, [
 cit(1, "وَلَا يَخْطُبُ أَحَدٌ عَلَى خِطْبَةِ أَخِيهِ", "wa lâ yakhtoubou ahadoun ‘alâ khitbati akhîh", "« On ne devra pas demander en mariage une femme déjà demandée par un autre Musulman »")], [
 "Troisième partie. Quelqu'un a demandé une femme en mariage, et les deux familles sont presque d'accord.",
 "Alors, un autre ne vient pas faire sa demande par-dessus.",
 "C'est une question de respect."]),
tb(3, "Des mariages interdits", C % 77, [
 cit(1, "وَلَا نِكَاحُ المُتْعَةِ وَهُوَ النِّكَاحُ إِلَى أَجَلٍ", "wa lâ nikâhou l-mout‘ati wa houwa n-nikâhou ilâ ajal", "« ni le mariage à terme »"),
 pt(2, "« ni le mariage sans dot »"), pt(3, "Ni l'échange de deux femmes")], [
 "Certains mariages ne sont pas permis.",
 "Le mariage pour une durée fixée, par exemple un mois, est interdit. On se marie pour rester ensemble.",
 "On ne prive pas la femme de son don.",
 "Et deux hommes ne s'échangent pas leurs filles, sans don. Une femme n'est pas une marchandise."]),
tb(4, "La famille proche", C % 78, [
 cit(0, "سَبْعًا بِالقَرَابَةِ وَسَبْعًا بِالرَّضَاعِ وَالصِّهْرِ", "sab‘an bi-l-qarâbati wa sab‘an bi-r-radâ‘i wa s-sihr", "« sept catégories de femmes, en raison de la parenté »… « en raison de l'allaitement ou de l'alliance »"),
 pt(1, "La mère, la fille, la sœur, la tante, la nièce")], [
 "Quatrième partie. Il y a des personnes que l'on ne peut jamais épouser.",
 "Un homme ne se marie pas avec sa mère, sa fille, sa sœur, ses tantes, ni ses nièces.",
 "Il ne se marie pas non plus avec la mère de sa femme, ni avec deux sœurs en même temps.",
 "Pour une femme, c'est pareil : ni son père, ni son fils, ni son frère, ni ses oncles, ni ses neveux."]),
tb(4, 'Et par le lait ?', "رِسَالَة, chapitre 32, p. 78. " + B, [
 pt(0, '« vos mères qui vous ont allaités et vos sœurs de lait »')], [
 "Une femme qui t'a donné son lait, quand tu étais bébé, est comme une mère pour toi. Ses filles sont comme tes sœurs. Nous verrons les détails dans la prochaine leçon."]),
tb(4, 'Une autre religion ?', "رِسَالَة, chapitre 32, p. 78. " + B, [
 pt(0, '« Les femmes libres appartenant à ces religions peuvent être épousées »')], [
 'Un musulman peut épouser une femme juive ou chrétienne. Mais pas une femme qui adore plusieurs dieux.',
 'La musulmane, elle, se marie avec un musulman.']),
tb(5, "La justice", C % 79, [
 cit(1, "وَلْيَعْدِلْ بَيْنَ نِسَائِهِ", "wa l-ya‘dil bayna nisâ’ih", "« Le mari devra traiter ses épouses avec égalité »")], [
 "En islam, un homme peut avoir jusqu'à quatre femmes.",
 "Mais il y a une condition sérieuse : être juste avec chacune. Le même soin, et le même temps.",
 "Dans beaucoup de pays, la loi n'autorise qu'un seul mariage. Là aussi, on respecte la loi."]),
tb(5, "Ce que le mari doit", C % 79, [
 cit(1, "وَعَلَيْهِ النَّفَقَةُ وَالسُّكْنَى بِقَدْرِ وُجْدِهِ", "wa ‘alayhi n-nafaqatou wa s-souknâ bi-qadri woujdih", "« les aliments et le logement dans la mesure de ses moyens »")], [
 "Et que doit le mari ?",
 "Le mari donne à sa femme un toit et de quoi vivre, selon ses moyens.",
 "Même si elle est riche. Son argent reste à elle."]),
tb(5, 'Devenir musulman quand on est marié', "رِسَالَة, chapitre 32, p. 79. " + B, [
 pt(0, "« Quand deux époux … se convertissent à l'islam, leur mariage est maintenu. »"),
 pt(1, "« Si le mari d'une femme juive ou chrétienne se convertit, le mariage est maintenu. »"),
 pt(2, "« le mari aura un droit de préférence pour la reprendre, s'il se convertit pendant la période de retraite légale »")], [
 'Deux époux deviennent musulmans ensemble ? Ils restent mariés.',
 "Si c'est le mari d'une femme juive ou chrétienne qui devient musulman, ils restent mariés aussi.",
 "Si c'est la femme seule, c'est plus délicat : elle attend un certain temps, et si son mari devient musulman à son tour, ils restent ensemble. Dans ce cas, ne décide rien dans la précipitation. Parle avec un imam."]),
*fin(34, 5, "رِسَالَة, chapitre 32, p. 76-84", [
 ("Combien de témoins ?", "Deux", "Pour un mariage, combien de témoins faut-il ?", "Deux témoins honnêtes."),
 ("À qui est le don du mari ?", "À la femme", "Le don du mari, à qui est-il ?", "À la femme, et à elle seule."),
 ("Peut-on se marier pour un mois ?", "Non", "Peut-on se marier juste pour un mois ?", "Non, c'est interdit.")],
 [("Nommer les trois choses nécessaires", "Redis les trois choses nécessaires, sans regarder l'écran."),
  ("Demander conseil avant un vrai projet de mariage", "Et si tu as un vrai projet de mariage, parle avec un imam, et avec ta mairie.")],
 ("Chapitres 32 et 33 : se séparer, et s'occuper des enfants", "Dans la leçon trente-cinq, nous parlerons d'un sujet plus triste : la séparation."), "رِسَالَة, chapitres 32 et 33, p. 76-86")]
SOURCES = sources("chapitre 32", ["وَلَا نِكَاحٌ بِغَيْرِ صَدَاقٍ", "وَمَنْ أَرْضَعَتْ صَبِيًّا فَبَنَاتُ تِلْكَ المَرْأَةِ وَبَنَاتُ فَحْلِهَا مَا تَقَدَّمَ أَوْ تَأَخَّرَ إِخْوَةٌ لَهُ"])
RELECTEUR = '''- **À vérifier en priorité, le livre dit autre chose** : d'après le livre (p. 76), le père peut marier sa fille jamais mariée sans son accord. La leçon ne l'enseigne pas. Elle dit : « on ne marie personne de force », et renvoie à la loi, qui demande l'accord des deux et un âge minimum. C'est un écart voulu. À faire valider.
- Le livre parle aussi du mariage d'enfants et d'esclaves : la leçon n'en parle pas.
- L'allaitement : le livre ajoute un ou deux mois après les deux ans.
- « Un homme peut avoir jusqu'à quatre femmes » est dans le livre (p. 79). La phrase sur la loi est de nous.
- « La musulmane, elle, se marie avec un musulman » n'est pas écrit mot pour mot p. 78 : c'est la règle connue de l'école. Le mariage de la convertie est résumé, avec un renvoi à un imam.
- « Une femme n'est pas une marchandise », « son argent reste à elle », « c'est une question de respect » sont de nous.
- Les versets cités dans ce chapitre (sourate 4, versets 22 et 23) sont résumés, pas récités.''' + REGLES
