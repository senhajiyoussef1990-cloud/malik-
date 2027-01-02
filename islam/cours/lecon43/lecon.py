# Leçon 43. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 43, "Bien manger et bien boire"
PLAN = ['Rappel', 'Deux phrases à dire', 'Pendant le repas', 'Boire', 'Après, et chez les autres']
C = "رِسَالَة, chapitre 42, p. %s. " + B
T = [
*debut(43, "quarante-troisième", "Bien manger<br>et bien boire", "chapitre 42", [
 f"Trois fois par jour, tu peux penser à {DIEU}, sans te lever de ta chaise. Comment ? En mangeant !",
 "Cette leçon est facile, et tu peux l'appliquer dès ton prochain repas."]),
rappel(43, "رِسَالَة, chapitre 41, p. 128-129", [
 ("Quelle chaussure met-on en premier ?", "La droite", "Quelle chaussure met-on en premier ?", "La droite."),
 ("Un homme peut-il porter une bague en or ?", "Non", "Un homme peut-il porter une bague en or ?", "Non.")]),
tb(2, "Au nom de Dieu", C % 129, [
 cit(1, "بِسْمِ اللَّهِ", "bismi Llâh", "« au nom de Dieu »"), rep(3)], [
 "Deuxième partie. Avant la première bouchée, on dit deux mots.",
 ("بِسْمِ اللَّهِ.", 1.0),
 "Au nom de Dieu.",
 ("Répète : بِسْمِ اللَّهِ.", 3.5),
 "Et on mange avec la main droite."]),
tb(2, "Dire merci", C % 129, [
 cit(1, "الحَمْدُ لِلَّهِ", "al-hamdou li-Llâh", "« Louanges à Dieu »"), rep(3)], [
 "Et quand le repas est fini ? On remercie Dieu.",
 ("الحَمْدُ لِلَّهِ.", 1.0),
 "Louange à Dieu.",
 ("Répète : الحَمْدُ لِلَّهِ.", 3.5),
 "Ces deux phrases, tu peux les dire dès aujourd'hui."]),
tb(3, "Trois tiers", C % 129, [
 cit(1, "ثُلُثًا لِلطَّعَامِ وَثُلُثًا لِلشَّرَابِ وَثُلُثًا لِلنَّفَسِ", "thoulouthan li-t-ta‘âmi wa thoulouthan li-ch-charâbi wa thoulouthan li-n-nafas", "« un tiers pour la nourriture, un tiers pour la boisson et un tiers pour la respiration »")], [
 "Troisième partie. Jusqu'où peut-on manger ? Il y a une belle règle.",
 "Imagine ton ventre en trois parties. Un tiers pour la nourriture, un tiers pour la boisson, et un tiers pour respirer.",
 "On s'arrête donc avant d'avoir mal au ventre."]),
tb(3, "Manger avec les autres", C % "129-130", [
 cit(0, "وَإِذَا أَكَلْتَ مَعَ غَيْرِكَ أَكَلْتَ مِمَّا يَلِيكَ", "wa idhâ akalta ma‘a ghayrika akalta mimmâ yalîk", "On se sert dans la « partie du plat la plus proche »"),
 pt(1, "Une bouchée après l'autre"), pt(2, "Bien mâcher")], [
 "Quand tout le monde mange dans le même plat, tu prends devant toi, pas devant ton voisin.",
 "Tu finis ta bouchée avant d'en prendre une autre.",
 "Tu mâches bien. Et tu ne souffles pas sur la nourriture."]),
tb(4, "Boire doucement", C % 129, [
 cit(1, "وَلَا تَعُبَّ المَاءَ عَبًّا وَلْتَمُصَّهُ مَصًّا", "wa lâ ta‘oubba l-mâ’a ‘abban wa l-tamoussahou massâ", "« par petites gorgées »"),
 pt(2, "On éloigne le verre pour respirer")], [
 "Quatrième partie. Et pour boire ?",
 "Tu bois par petites gorgées, pas d'un seul coup.",
 "Pour respirer, tu éloignes le verre de ta bouche. Puis tu recommences, si tu veux.",
 "Boire debout est permis."]),
tb(4, "Passer le verre", C % 129, [
 pt(0, "« tu passeras le verre à ton voisin de droite »"),
 pt(1, "Pas de « vases d'or ou d'argent »")], [
 "Tu partages une boisson ? Après toi, tu passes le verre à ton voisin de droite.",
 "Et on ne boit pas dans un verre en or, ou en argent."]),
tb(5, "Avant d'aller à la mosquée", C % 130, [
 pt(0, "Ni ail, ni oignon, ni poireau crus")], [
 "Cinquième partie. Tu vas à la mosquée ? Ne mange pas d'ail, d'oignon ou de poireau cru juste avant.",
 "L'odeur gênerait les autres. Cuits, il n'y a pas de problème."]),
tb(5, "Les mains propres", C % 130, [
 pt(0, "Se laver les mains avant, si elles sont sales"),
 pt(1, "Se laver les mains et la bouche après")], [
 "Si tes mains sont sales, lave-les avant de manger.",
 "Après le repas, lave-toi les mains, et rince ta bouche, pour enlever le gras. Nettoie aussi tes dents.",
 "On ne se lave pas les mains avec de la nourriture."]),
tb(5, "Une invitation de mariage", C % 130, [
 cit(1, "وَلْتُجِبْ إِذَا دُعِيتَ إِلَى وَلِيمَةِ المُعْرِسِ", "wa l-toujib idhâ dou‘îta ilâ walîmati l-mou‘ris", "« Il faut accepter les invitations aux repas de noces »")], [
 "Une dernière chose.",
 "Quelqu'un se marie, et il t'invite au repas ? Tu y vas.",
 "Sauf s'il y a là-bas des choses clairement interdites. Et une fois sur place, tu manges si tu en as envie."]),
*fin(43, 5, "رِسَالَة, chapitre 42, p. 129-130", [
 ("Que dit-on avant de manger ?", "بِسْمِ اللَّهِ", "Que dit-on avant de manger ?", "On dit : بِسْمِ اللَّهِ."),
 ("Avec quelle main mange-t-on ?", "La droite", "Avec quelle main mange-t-on ?", "Avec la main droite."),
 ("Que dit-on après ?", "الحَمْدُ لِلَّهِ", "Et que dit-on après le repas ?", "On dit : الحَمْدُ لِلَّهِ.")],
 [("Dire les deux phrases à chaque repas", "Dis ces deux phrases à chaque repas, jusqu'à la prochaine leçon."),
  ("S'arrêter avant d'être trop plein", "Et arrête-toi de manger avant d'être trop plein.")],
 ("Chapitre 43 : saluer, entrer et visiter", "Dans la leçon quarante-quatre, tu apprendras à bien saluer, et à entrer chez les gens."), "رِسَالَة, chapitres 42 et 43, p. 129-134")]
SOURCES = sources("chapitre 42", ["وَإِذَا أَكَلْتَ أَوْ شَرِبْتَ فَوَاجِبٌ عَلَيْكَ أَنْ تَقُولَ بِسْمِ اللَّهِ", "وَلَا بَأْسَ بِالشُّرْبِ قَائِمًا"])
RELECTEUR = '''- **À vérifier en priorité** : boire debout. Le livre le permet. D'autres savants le déconseillent.
- Ne pas souffler sur la nourriture, ne pas boire dans l'or ou l'argent : le livre le dit.
- « Cuits, il n'y a pas de problème » (ail, oignon) : le livre dit « crus ».
- « On s'arrête avant d'avoir mal au ventre » est de nous.
- Non repris : se lécher la main avant de l'essuyer (le livre le recommande), ne pas manger appuyé sur le coude, prendre deux dattes à la fois, et l'absence permise quand il y a trop de monde.''' + REGLES
