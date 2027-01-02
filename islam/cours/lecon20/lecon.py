# Leçon 20. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 20, "La prosternation du Coran, et la prière en voyage"
PLAN = ['Rappel', 'La prosternation du Coran', 'Comment la faire', 'La prière en voyage', 'Quand raccourcir']
C13, C14 = "رِسَالَة, chapitre 13, p. %s. " + B, "رِسَالَة, chapitre 14, p. %s. " + B
T = [
*debut(20, "vingtième", "Le Coran, et le voyage", "chapitres 13 et 14", [
 f"Certains versets du Coran nous invitent à nous prosterner devant {DIEU}, à l'instant même.",
 "Voyons cela. Puis tu apprendras à prier en voyage, car la prière devient plus courte."]),
rappel(20, "رِسَالَة, chapitre 12, p. 41-44", [
 ("Quand rattraper une prière oubliée ?", "Dès que l'on s'en souvient", "Quand rattrapes-tu une prière oubliée ?", "Dès que tu t'en souviens."),
 ("Peut-on prier assis ?", "Oui, quand on est malade", "Quand peut-on faire sa prière assis ?", "Quand on est malade, et que l'on ne peut pas rester debout.")]),
tb(2, "Onze endroits dans le Coran", C13 % 45, [
 cit(1, "وَسُجُودُ القُرْآنِ إِحْدَى عَشْرَةَ سَجْدَةً", "wa soujoûdou l-qour’âni ihdâ ‘achrata sajda", "« La récitation du Coran comporte onze prosternations »")], [
 "Deuxième partie. Quand on récite le Coran, on rencontre des versets qui parlent de prosternation.",
 "À ces endroits, on s'arrête, et on se prosterne une fois. Dans l'école malikite, il y en a onze.",
 "Il existe un autre avis : d'autres écoles en comptent davantage.",
 "Dans beaucoup de Corans, un petit signe les montre, au bord de la page."]),
tb(2, "Un exemple", "Coran, sourate 7, verset 206, cité dans la رِسَالَة, chapitre 13, p. 45. " + B, [
 verset(0, "7:206", "وَيُسَبِّحُونَهُ وَلَهُ يَسْجُدُونَ", "wa yousabbihoûnahou wa lahou yasjoudoûn", "« et ils proclament Sa gloire et se prosternent devant Lui »", "وَيُسَبِّحُونَهُۥ وَلَهُۥ يَسۡجُدُونَ")], [
 "Voici le premier endroit. C'est le tout dernier verset de la sourate sept.",
 "Il parle des anges : ils disent la gloire de Dieu, et se prosternent devant lui.",
 "Alors, celui qui récite se prosterne aussi."]),
tb(2, "Les autres endroits", "رِسَالَة, chapitre 13, p. 45-46. " + B, [
 pt(0, "Sourates 7, 13, 16, 17 et 19"),
 pt(1, "Sourates 22, 25, 27, 32, 38 et 41")], [
 "Voici les sourates où ils se trouvent : la sept, la treize, la seize, la dix-sept et la dix-neuf.",
 "Puis la vingt-deux, la vingt-cinq, la vingt-sept, la trente-deux, la trente-huit et la quarante et un."]),
tb(3, "Une seule prosternation", C13 % 46, [
 geste(1, "وَلَا يَسْجُدُ السَّجْدَةَ فِي التِّلَاوَةِ<br>إِلَّا عَلَى وُضُوءٍ وَيُكَبِّرُ لَهَا وَلَا يُسَلِّمُ مِنْهَا", "wa lâ yasjoudou s-sajdata fi t-tilâwati illâ ‘alâ woudoû’in wa youkabbirou lahâ wa lâ yousallimou minhâ", "« mais il ne dira pas le salut final après »"),
 pt(2, "« il est préférable » de dire aussi le takbîr en se relevant")], [
 "Troisième partie. Comment faire ?",
 "Il faut avoir ses ablutions. Tu dis اللَّهُ أَكْبَرُ, et tu te prosternes une seule fois.",
 "Tu te relèves en disant encore اللَّهُ أَكْبَرُ, c'est mieux. Et c'est fini : il n'y a pas de salut."], [["sujud", 0]]),
tb(3, "Pendant la prière, et en dehors", C13 % 46, [
 pt(0, "« au cours d'une prière obligatoire ou surérogatoire »"),
 pt(1, "Après l'aube : « tant que la lumière du jour n'a pas encore apparu »"),
 pt(2, "Après « le ʿaṣr » : tant que le soleil « n'a pas commencé à pâlir »")], [
 "Tu peux la faire pendant ta prière, si tu récites un de ces versets, ou en dehors.",
 "Après la prière de l'aube, tu la fais tant qu'il ne fait pas encore clair.",
 "Après celle de l'après-midi, tu la fais tant que le soleil n'a pas pâli."]),
tb(4, "La prière devient plus courte", C14 % 46, [
 cit(1, "فَعَلَيْهِ أَنْ يَقْصُرَ الصَّلَاةَ<br>فَيُصَلِّيهَا رَكْعَتَيْنِ إِلَّا المَغْرِبَ", "fa-‘alayhi an yaqsoura s-salâta fa-yousallîhâ rak‘atayni illa l-maghrib", "Il « devra écourter la prière et la faire en deux rak'a-s, sauf pour celle du maġrib »")], [
 "Quatrième partie. Tu pars loin de chez toi.",
 "Les prières de quatre tours n'en ont plus que deux. C'est un allègement pour le voyageur."], [["route", 0]]),
tb(4, "Ce qui change, ce qui ne change pas", "Résumé de la leçon. رِسَالَة, chapitre 14, p. 46", [
 lig(0, "الظُّهْر", "adh-dhouhr", "Midi", "4 tours : on en fait 2"),
 lig(0, "العَصْر", "al-‘asr", "L'après-midi", "4 tours : on en fait 2"),
 lig(0, "العِشَاء", "al-‘ichâ’", "La nuit", "4 tours : on en fait 2"),
 lig(1, "المَغْرِب", "al-maghrib", "Le coucher du soleil", "3 tours, comme d'habitude"),
 lig(2, "الصُّبْح", "as-soubh", "L'aube", "2 tours, comme d'habitude")], [
 "Midi, l'après-midi et la nuit : deux tours au lieu de quatre.",
 "Le coucher du soleil garde ses trois tours.",
 "Et l'aube garde ses deux tours."]),
tb(4, "Quelle distance ?", C14 % 46, [
 cit(1, "وَمَنْ سَافَرَ مَسَافَةَ أَرْبَعَةِ بُرُدٍ<br>وَهِيَ ثَمَانِيَةٌ وَأَرْبَعُونَ مِيلًا", "wa man sâfara masâfata arba‘ati bouroudin wa hiya thamâniyatoun wa arba‘oûna mîlâ", "« quatre barīd », « soit quarante-huit milles »"),
 pt(2, "Aujourd'hui : environ 80 kilomètres")], [
 "Pas pour un petit trajet. Il faut un vrai voyage.",
 "Autrefois, on comptait quarante-huit milles.",
 "Aujourd'hui, on dit environ quatre-vingts kilomètres."]),
tb(5, "Quand commencer, quand finir", C14 % 46, [
 cit(1, "وَلَا يَقْصُرُ حَتَّى يُجَاوِزَ بُيُوتَ المِصْرِ<br>وَتَصِيرَ خَلْفَهُ", "wa lâ yaqsourou hattâ youjâwiza bouyoûta l-misri wa tasîra khalfah", "« après avoir dépassé les maisons de l'agglomération et les avoir laissées derrière soi »")], [
 "Cinquième partie. À partir de quand raccourcir ?",
 "Pas à la maison. Tu commences quand tu as quitté ta ville, et que ses maisons sont derrière toi.",
 "Et tu reprends la prière complète quand tu reviens, tout près de chez toi."]),
tb(5, "Si tu restes quatre jours", C14 % 46, [
 cit(1, "وَإِنْ نَوَى المُسَافِرُ إِقَامَةَ أَرْبَعَةِ أَيَّامٍ بِمَوْضِعٍ", "wa in nawa l-mousâfirou iqâmata arba‘ati ayyâmin bi-mawdi‘", "« Le voyageur qui a projeté de séjourner quatre jours en un endroit donné »… « fera les prières complètes »")], [
 "Tu arrives, et tu as prévu de rester.",
 "Si tu restes quatre jours ou plus au même endroit, tu pries comme chez toi, avec tous les tours.",
 "Si tu restes moins, tu continues à raccourcir.",
 "Un exemple. Tu pars deux jours dans une ville lointaine : tu raccourcis. Tu pars dix jours : tu pries en entier sur place, et tu raccourcis seulement sur la route."]),
tb(5, "Partir ou rentrer au milieu de la journée", "رِسَالَة, chapitre 14, p. 46-47. " + B, [
 pt(1, "« assez de temps diurne pour faire trois rak'a-s » : « ces deux prières écourtées »"),
 pt(2, "De retour : « il les fera toutes deux normalement »")], [
 "Tu n'as pas encore prié, et tu pars en voyage.",
 "S'il reste assez de temps, tu fais les prières raccourcies, en chemin.",
 "Et si tu rentres chez toi avant la fin de l'heure, tu les fais en entier. Ce qui compte, c'est donc l'endroit où tu es quand l'heure se termine."]),
*fin(20, 5, "رِسَالَة, chapitres 13 et 14, p. 45-46", [
 ("Prosternation du Coran : y a-t-il un salut à la fin ?", "Non", "Après la prosternation du Coran, y a-t-il un salut ?", "Non, pas de salut."),
 ("En voyage, combien de tours à midi ?", "Deux", "En voyage, combien de tours a la prière de midi ?", "Deux tours."),
 ("Et la prière du coucher du soleil ?", "Trois", "Et celle du coucher du soleil ?", "Trois tours, comme d'habitude.")],
 [("Chercher un signe de prosternation dans un Coran", "Ouvre un Coran, et cherche un signe de prosternation au bord d'une page."),
  ("Retenir : en voyage, quatre tours deviennent deux", "Et retiens ceci : en voyage, quatre tours deviennent deux.")],
 ("Chapitre 15 : la prière du vendredi", "Dans la leçon vingt et un, nous verrons la prière du vendredi."), "رِسَالَة, chapitres 13 à 15, p. 45-47")]
SOURCES = sources("chapitres 13 et 14")
RELECTEUR = '''- **À vérifier en priorité** : la distance. Le livre dit quarante-huit milles. « Environ 80 kilomètres » est ajouté par nous. Est-ce la bonne conversion ?
- « Dans beaucoup de Corans, un petit signe les montre » est de nous.
- Le verset 7:206 parle des anges : le livre ne le dit pas ici, c'est l'explication habituelle du verset. Il est affiché, pas dit en arabe, car nous n'avons pas la récitation.
- Le livre compte vingt prières ou quatre jours. L'exemple des dix jours est de nous : raccourcir sur la route, prier en entier sur place.
- Le livre donne aussi les cas de celui qui part ou rentre à la fin d'une heure de prière : la leçon ne les dit pas.
- Les numéros de versets de l'édition imprimée ne sont pas toujours ceux d'aujourd'hui.''' + REGLES
