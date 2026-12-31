# Leçon 18. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 18, "Rattraper, regrouper, prier malade"
PLAN = ['Rappel', 'Rattraper une prière', 'Regrouper deux prières', 'Quand on est malade', 'Petits accidents']
C = "رِسَالَة, chapitre 12, p. %s. " + B
T = debut(18, "dix-huitième", "Rattraper, regrouper,<br>prier malade", "chapitre 12", [
 f"La vie n'est pas toujours simple. On oublie, on voyage, on tombe malade. Mais on garde toujours son lien avec {DIEU}.",
 "Aujourd'hui, tu vas voir que la prière s'adapte à toi."]) + [
rappel(18, "رِسَالَة, chapitre 12, p. 40-41", [
 ("Une chose en moins : avant ou après le salut ?", "Avant", "Il manque une chose dans ta prière. Tu te prosternes avant le salut, ou après ?", "Avant le salut."),
 ("Tu as ri : que fais-tu ?", "Je recommence", "Tu as ri pendant la prière. Que fais-tu ?", "Tu recommences ta prière.")]),
tb(2, "Tu as oublié une prière", C % 41, [
 cit(1, "مَنْ ذَكَرَ صَلَاةً<br>صَلَّاهَا مَتَى مَا ذَكَرَهَا", "man dhakara salâtan sallâhâ matâ mâ dhakarahâ", "Il « la refera à quelque moment qu'il se la rappelle et dans les mêmes conditions »")], [
 "Deuxième partie. L'heure est passée, et tu n'as pas prié.",
 "Dès que tu t'en souviens, tu pries.",
 "Tu la fais comme elle était : le même nombre de tours, et la même voix, haute ou basse."]),
tb(2, "Tu en as plusieurs en retard", C % "41-42", [
 cit(0, "وَكَيْفَمَا تَيَسَّرَ لَهُ", "wa kayfamâ tayassara lah", "« comme cela l'arrangera le mieux »"),
 pt(1, "« à tout moment de la nuit ou du jour »"),
 pt(2, "Moins de cinq : « il commencera par elles »"),
 pt(3, "Beaucoup : d'abord « celle dont il craint de dépasser le temps »")], [
 "Tu as beaucoup de prières en retard ? Rattrape-les peu à peu, comme c'est le plus facile pour toi.",
 "Le jour ou la nuit, à n'importe quelle heure.",
 "S'il y en a moins de cinq, commence par elles, avant la prière du moment.",
 "S'il y en a beaucoup, fais d'abord la prière du moment, pour ne pas la manquer aussi."]),
tb(3, "Regrouper deux prières", "Résumé de la leçon. رِسَالَة, chapitre 12, p. 42-43", [
 lig(1, "الظُّهْر", "adh-dhouhr", "Midi", "avec celle de l'après-midi"),
 lig(2, "المَغْرِب", "al-maghrib", "Le coucher du soleil", "avec celle de la nuit")], [
 "Troisième partie. Parfois, on a le droit de faire deux prières l'une après l'autre.",
 "Celle de midi va avec celle de l'après-midi.",
 "Celle du coucher du soleil va avec celle de la nuit.",
 "On ne regroupe jamais celle de l'aube. Et il faut une vraie raison. Voyons lesquelles."]),
tb(3, "La pluie et le voyage", C % 42, [
 cit(0, "وَرُخِّصَ فِي الجَمْعِ بَيْنَ المَغْرِبِ وَالعِشَاءِ<br>لَيْلَةَ المَطَرِ", "wa roukhkhisa fi l-jam‘i bayna l-maghribi wa l-‘ichâ’i laylata l-matar", "« les soirs de pluie »"),
 pt(2, "« Le voyageur qui doit hâter sa marche a la faculté de cumuler les deux prières »")], [
 "Première raison : la pluie. Le soir, à la mosquée, on peut faire la prière du coucher du soleil, puis celle de la nuit.",
 "Ainsi, les gens ne ressortent pas sous la pluie, dans le noir.",
 "Deuxième raison : le voyage, quand on doit avancer vite."]),
tb(3, "La maladie", C % "42-43", [
 cit(0, "وَلِلْمَرِيضِ أَنْ يَجْمَعَ", "wa li-l-marîdi an yajma‘", "« Le malade a la faculté de cumuler les prières »")], [
 "Troisième raison : la maladie.",
 "Si tu crains de perdre connaissance, ou si regrouper les prières est plus facile pour toi, tu peux le faire."]),
tb(4, "Je ne peux pas rester debout", C % 44, [
 geste(1, "إِنْ لَمْ يَقْدِرْ عَلَى القِيَامِ صَلَّى جَالِسًا", "in lam yaqdir ‘ala l-qiyâmi sallâ jâlisâ", "« Quant au malade qui ne peut se mettre debout, il priera assis »")], [
 "Quatrième partie. Quand on est malade, on prie comme on peut.",
 "Tu ne peux pas rester debout ? Prie assis, les jambes croisées si tu y arrives.",
 "Tu ne peux pas te prosterner ? Penche-toi un peu pour l'inclinaison, et un peu plus pour la prosternation."], [["assisF", 0]]),
tb(4, "Je ne peux pas m'asseoir", C % 44, [
 pt(0, "« il priera sur son flanc droit en faisant les signes voulus »"),
 pt(1, "Sur le dos : « il agira de même »"),
 cit(2, "وَلَا يُؤَخِّرُ الصَّلَاةَ إِذَا كَانَ فِي عَقْلِهِ", "wa lâ you’akhkhirou s-salâta idhâ kâna fî ‘aqlih", "« dans la mesure de ses moyens »")], [
 "Tu ne peux pas t'asseoir ? Prie allongé sur le côté droit, avec des signes.",
 "Et si tu ne peux rester que sur le dos, tu fais la même chose.",
 "Tant que tu as toute ta raison, tu ne laisses pas la prière. Tu fais ce que tu peux, et Dieu ne te demande pas plus."]),
tb(4, "Je ne peux pas toucher l'eau", C % 44, [
 pt(1, "« il fera le tayammum »"),
 pt(2, "Avec le mur, « si ce mur est en terre ou revêtu de terre »")], [
 "Et les ablutions ?",
 "Si l'eau est mauvaise pour ta santé, ou si personne ne peut t'en apporter, tu fais le tayammum, comme dans la leçon huit.",
 "Personne pour t'apporter de la terre ? Un mur en terre, à côté du lit, suffit."]),
tb(5, "Je me suis trompé de direction", C % 42, [
 cit(1, "وَمَنْ أَخْطَأَ القِبْلَةَ أَعَادَ فِي الوَقْتِ", "wa man akhta’a l-qiblata a‘âda fi l-waqt", "Il « recommencera la prière pendant le temps voulu pour celle-ci »")], [
 "Cinquième partie. Trois petits accidents.",
 "Le premier : tu as prié, et tu découvres que ce n'était pas la bonne direction. Si l'heure de cette prière n'est pas passée, tu la refais."]),
tb(5, "Ai-je encore mes ablutions ?", C % 43, [
 cit(0, "وَمَنْ أَيْقَنَ بِالوُضُوءِ وَشَكَّ فِي الحَدَثِ<br>ابْتَدَأَ الوُضُوءَ", "wa man ayqana bi-l-woudoû’i wa chakka fi l-hadathi btada’a l-woudoû’", "Il « recommencera l'ablution »")], [
 "Le deuxième : tu as fait tes ablutions, mais tu ne sais plus si tu les as perdues. Tu les refais, et ton cœur est tranquille.",
 "Il existe un autre avis : pour d'autres savants, un simple doute n'annule pas les ablutions."]),
tb(5, "Mon nez saigne", C % 44, [
 cit(0, "وَلَا يَنْصَرِفُ لِدَمٍ خَفِيفٍ", "wa lâ yansarifou li-damin khafîf", "« Il ne quittera pas la prière pour un léger saignement de nez »")], [
 "Le troisième : ton nez saigne un tout petit peu pendant la prière. Tu ne t'arrêtes pas. Tu essuies avec le bout des doigts, et tu continues."]),
] + fin(18, 5, "رِسَالَة, chapitre 12, p. 41-44", [
 ("Quand rattraper une prière oubliée ?", "Dès que l'on s'en souvient", "Quand rattrapes-tu une prière oubliée ?", "Dès que tu t'en souviens."),
 ("Avec quelle prière regrouper celle de midi ?", "Celle de l'après-midi", "Avec quelle prière peut-on regrouper celle de midi ?", "Avec celle de l'après-midi."),
 ("Un malade ne peut pas se lever : comment prie-t-il ?", "Assis", "Un malade ne peut pas se mettre debout. Comment prie-t-il ?", "Il prie assis.")],
 [("Une prière en retard ? La rattraper cette semaine", "Si tu as une prière en retard, rattrape-la cette semaine."),
  ("Penser à une personne malade, et l'aider à prier", "Et pense à une personne malade de ta famille : tu peux l'aider à prier.")],
 ("Chapitres 13 et 14 : la prosternation du Coran, et le voyage", "Dans la leçon dix-neuf, tu apprendras à prier en voyage."), "رِسَالَة, chapitres 12 à 14, p. 41-47")
SOURCES = sources("chapitre 12", ["وَإِذَا جَدَّ السَّيْرُ بِالمُسَافِرِ فَلَهُ أَنْ يَجْمَعَ بَيْنَ الصَّلَاتَيْنِ"])
RELECTEUR = '''- **À vérifier en priorité** : la leçon ne parle pas des prières de la femme dont les règles commencent ou s'arrêtent près de la fin d'une heure de prière, ni de celui qui s'est évanoui. Le livre donne des règles précises. Faut-il une leçon à part ?
- Le livre dit aussi que celui qui se souvient d'une prière manquée pendant une autre prière doit arrêter celle-ci. La leçon ne le dit pas.
- « Moins de cinq » : le livre écrit « moins que les prières d'un jour et d'une nuit ». Est-ce bien cela ?
- « On ne regroupe jamais celle de l'aube » n'est pas écrit dans le chapitre : c'est une conséquence.
- Le regroupement au pèlerinage sera vu avec le pèlerinage.
- « Il existe un autre avis : un simple doute n'annule pas les ablutions » est ajouté par nous.
- « Dieu ne te demande pas plus » est de nous.
- Celui qui se convertit : faut-il dire qu'il ne rattrape pas les prières d'avant sa conversion ? Le chapitre n'en parle pas, la leçon non plus.''' + REGLES
