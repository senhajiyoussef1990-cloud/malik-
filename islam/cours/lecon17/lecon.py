# Leçon 17. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Formules : voix libres (outils/formules_libres.py). Places et gestes : dessins sans visage (cours/dessins.js).
from communs import *
neuf()
NUMERO, TITRE = 17, "Prier derrière un imam"
PLAN = ['Rappel', "L'imam", 'Arriver en retard', 'Où se placer', "Suivre l'imam"]
B, R = "Trad. L. Bercher, revue par M. Zawi", "رِسَالَة"
C = "رِسَالَة, chapitre 11, p. %s. " + B
SAL, BI = "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
T = [
dict(p=0, e=[dict(t="mot", q=0, a=BI, f="Bienvenue dans la dix-septième leçon")], d=[
 (SAL + ".", .5),
 ("Bienvenue dans cette dix-septième leçon.", .8)]),
dict(p=0, e=[dict(t="titre", q=0, n="Leçon 17", x="Prier derrière un imam", s="Lecture guidée de la رِسَالَة, chapitre 11")], d=[
 ("Tu sais prier seul. Aujourd'hui, tu vas apprendre à prier avec les autres, devant اللَّه, سُبْحَانَهُ وَتَعَالَى.", .5),
 ("Où te placer ? Que faire, et à quel moment ? Voyons cela, pas à pas.", .9)]),
dict(p=1, h="Rappel de la leçon 16", e=[
 dict(t="qu", q=1, r=2, x="Quelle prière a un seul tour ?", y="الوِتْر"),
 dict(t="qu", q=3, r=4, x="Que fait-on en entrant à la mosquée, avant de s'asseoir ?", y="Deux tours de prière")],
 s="رِسَالَة, chapitre 10, p. 38", d=[
 ("D'abord, deux questions sur la leçon précédente.", .5),
 ("Quelle prière a un seul tour ?", 4.0), ("C'est الوِتْر.", .8),
 ("Que fait-on en entrant à la mosquée, avant de s'asseoir ?", 4.0), ("On prie deux tours.", .9)]),
dict(p=2, h="Deux mots à retenir", e=[
 dict(t="lig", q=1, a="الإِمَام", f="L'imam", s="celui qui dirige la prière"),
 dict(t="lig", q=2, a="الجَمَاعَة", f="Le groupe", s="ceux qui prient ensemble"), dict(t="rep", q=4)],
 s="Mots tirés du livre, رِسَالَة, chapitre 11, p. 39", d=[
 ("Quand on prie ensemble, une seule personne dirige la prière, et les autres la suivent.", .5),
 ("Celui qui dirige s'appelle الإِمَام.", .7),
 ("Et le groupe s'appelle الجَمَاعَة.", .7),
 ("Prier en groupe a un mérite en plus.", .6),
 ("Répète : الإِمَام.", 3.0), ("الجَمَاعَة.", 3.0)]),
dict(p=2, h="Qui dirige la prière ?", e=[
 dict(t="cit", q=0, a="وَيَؤُمُّ النَّاسَ أَفْضَلُهُمْ وَأَفْقَهُهُمْ", f="« La direction de la prière des fidèles est confiée au meilleur et au plus versé dans le fiqh parmi eux. »"),
 dict(t="pt", q=3, x="« La femme ne dirige ni prière d'obligation divine, ni prière surérogatoire, ni les hommes, ni les femmes. »")],
 s=C % 39, d=[
 ("Qui choisit-on ? Le meilleur du groupe, et celui qui connaît le mieux les règles de la religion.", .6),
 ("Ce n'est donc pas le plus riche, ni le plus fort. C'est celui qui a appris.", .6),
 ("Tu vois encore une fois la place du savoir.", .6),
 ("Dans l'école malikite, c'est un homme qui dirige la prière, même pour un groupe de femmes.", .6),
 ("Il existe un autre avis : pour d'autres savants, une femme peut diriger la prière d'un groupe de femmes.", .9)]),
dict(p=2, h="Réciter, ou écouter ?", e=[
 dict(t="cit", q=1, a="وَيَقْرَأُ مَعَ الإِمَامِ فِيمَا يُسِرُّ فِيهِ<br>وَلَا يَقْرَأُ مَعَهُ فِيمَا يَجْهَرُ فِيهِ", f="Le fidèle fera avec l'imam « les récitations que celui-ci fait à voix basse ; mais il ne récite pas avec lui ce qu'il dit à voix haute »")],
 s=C % 39, d=[
 ("Et le Coran, faut-il le réciter ?", .5),
 ("Quand l'imam récite à voix basse, comme à midi, tu récites aussi, à voix basse.", .7),
 ("Quand il récite à voix haute, comme à l'aube, tu ne récites pas. Tu écoutes.", .9)]),
dict(p=3, h="Tu arrives en retard", e=[
 dict(t="cit", q=1, a="وَمَنْ أَدْرَكَ رَكْعَةً فَأَكْثَرَ فَقَدْ أَدْرَكَ الجَمَاعَةَ", f="« Celui qui arrive assez à temps à la prière pour faire une rak'a ou plus est considéré comme ayant assisté à la prière en commun. »")],
 s=C % 39, d=[
 ("Troisième partie. La prière a déjà commencé, et tu arrives.", .5),
 ("Si tu fais au moins un tour complet avec l'imam, tu as eu la prière en groupe.", .6),
 ("Entre dans la prière, et suis l'imam là où il en est.", .9)]),
dict(p=3, h="Compléter ce qui manque", e=[
 dict(t="cit", q=0, a="فَلْيَقْضِ بَعْدَ سَلَامِ الإِمَامِ مَا فَاتَهُ", f="« après le salut final dit par l'imam, il devra refaire, à titre compensatoire, ce qu'il a manqué »"),
 dict(t="pt", q=1, x="Exemple, à l'aube : 1 tour avec l'imam, puis 1 tour seul")],
 s=C % 39, d=[
 ("Quand l'imam fait le salut, toi, tu ne salues pas encore. Tu te lèves, et tu fais les tours qui te manquent.", .7),
 ("Un exemple. À l'aube, il y a deux tours. Tu arrives, et l'imam commence le second.", .6),
 ("Tu fais ce tour avec lui. Il salue. Toi, tu te lèves, tu fais le tour qui manque, tu t'assois, et tu salues à ton tour.", .7),
 ("Dans ce tour, tu récites comme l'imam l'a fait : la première sourate, puis une autre.", .9)]),
dict(p=3, h="Tu as déjà prié seul ?", e=[
 dict(t="cit", q=0, a="وَمَنْ صَلَّى وَحْدَهُ فَلَهُ أَنْ يُعِيدَ فِي الجَمَاعَةِ", f="« Celui qui prie seul a licence [et avantage] de recommencer en commun la prière qu'il a déjà faite »"),
 dict(t="pt", q=1, x="« Seule, la prière du maġrib ne devra pas être ainsi recommencée. »")],
 s=C % 39, d=[
 ("Tu as prié seul, puis tu trouves un groupe qui prie la même prière ? Tu peux la refaire avec lui, pour gagner ce mérite.", .7),
 ("Une seule ne se refait pas : celle du coucher du soleil, المَغْرِب.", .9)]),
tb(3, "Et si tu as déjà prié en groupe ?", C % 39, [
 pt(0, "« ne recommencera pas sa prière dans un autre groupe priant en commun »"),
 pt(1, "« qui n'est arrivé qu'au moment du tašahhud ou de la prosternation » : il « est autorisé à refaire sa prière »")], [
 "Tu as déjà fait au moins un tour avec un groupe ? Alors, tu ne recommences pas avec un autre groupe.",
 "Mais si tu es arrivé tout à la fin, quand les gens étaient déjà prosternés ou assis, tu peux la refaire avec un autre groupe."]),
dict(p=4, h="Tu es seul avec l'imam", g=[["place1", 0]], e=[
 dict(t="geste", q=1, a="وَالرَّجُلُ الوَاحِدُ مَعَ الإِمَامِ<br>يَقُومُ عَنْ يَمِينِهِ", f="« L'homme qui est seul avec l'imam se tiendra debout à la droite de celui-ci »")],
 s=C % 39, d=[
 ("Quatrième partie. Où se placer ? Regarde le dessin : on voit le groupe d'en haut.", .6),
 ("Un homme seul avec l'imam se met à sa droite.", .9)]),
dict(p=4, h="Vous êtes deux, ou plus", g=[["place2", 0]], e=[
 dict(t="geste", q=0, a="وَيَقُومُ الرَّجُلَانِ فَأَكْثَرُ خَلْفَهُ", f="« s'ils sont deux hommes et plus »… « ils se tiendront derrière lui »")],
 s=C % 39, d=[
 ("S'il y a deux hommes, ou plus, ils se mettent en ligne derrière l'imam.", .6),
 ("C'est ce que tu verras à la mosquée.", .9)]),
dict(p=4, h="Avec une femme", g=[["place3", 0], ["place4", 2]], e=[
 dict(t="geste", q=0, a="صَلَّى عَنْ يَمِينِ الإِمَامِ<br>وَالمَرْأَةُ خَلْفَهُمَا", f="« il priera à la droite de l'imam et la femme derrière eux deux »"),
 dict(t="pt", q=2, x="« Quand un homme prie avec son épouse, celle-ci se tient derrière lui. »")],
 s=C % 39, d=[
 ("Avec l'imam, il y a un homme et une femme ? L'homme se met à droite de l'imam, et la femme derrière eux.", .7),
 ("Et à la maison ?", .4),
 ("Quand un homme prie avec sa femme, elle se place derrière lui.", .9)]),
dict(p=4, h="Avec un enfant", g=[["place5", 0]], e=[
 dict(t="geste", q=0, a="قَامَا خَلْفَهُ إِنْ كَانَ الصَّبِيُّ يَعْقِلُ", f="« ils se tiendront tous les deux derrière celui-ci »"),
 dict(t="pt", q=1, x="« à condition que l'impubère comprenne la portée de ce qu'il fait »")],
 s=C % 39, d=[
 ("Un enfant peut prier à côté d'un homme, tous les deux derrière l'imam.", .6),
 ("Il faut seulement qu'il comprenne ce qu'il fait, et qu'il reste à sa place jusqu'à la fin.", .9)]),
tb(4, "Une seule fois par mosquée", C % 39, [
 pt(0, "« L'imam régulièrement en charge, s'il prie seul, est considéré assimilé à un groupe entier. »"),
 pt(1, "« Il est réprouvable … de faire deux fois la prière en commun »"),
 pt(2, "« ne peut servir d'imam à personne dans cette prière »")], [
 "L'imam d'une mosquée est venu, mais personne d'autre ? Il prie seul, et cela compte comme une prière en groupe.",
 "Dans une mosquée qui a son imam, on ne refait pas la même prière en groupe une seconde fois. Ce n'est pas bien vu.",
 "Et celui qui refait sa prière ne peut pas être l'imam des autres."]),
tb(5, "L'imam se trompe", C % 39, [
 pt(0, "« les fidèles dirigés par lui devront l'imiter, même s'ils n'ont rien omis »")], [
 "Cinquième partie : suivre l'imam. L'imam oublie quelque chose, et il se prosterne pour le réparer ? Tu te prosternes avec lui, même si toi, tu n'as rien oublié."]),
dict(p=5, h="La règle d'or", g=[["suivre", 0]], e=[
 dict(t="geste", q=1, a="وَلَا يَرْفَعُ أَحَدٌ رَأْسَهُ قَبْلَ الإِمَامِ", f="« Personne ne devra relever la tête avant l'imam »"),
 dict(t="pt", q=2, x="« il vaut mieux qu'il le fasse après »")],
 s=C % 39, d=[
 ("Pour bien prier en groupe, retiens une seule règle : l'imam d'abord, toi ensuite.", .6),
 ("Il s'incline, puis tu t'inclines. Il se relève, puis tu te relèves. Jamais avant lui.", .6),
 ("Tu ne fais pas la course avec lui. Tu le suis, tranquillement.", .9)]),
dict(p=5, h="Trois moments importants", e=[
 dict(t="lig", q=1, a="وَيَفْتَتِحُ بَعْدَهُ", f="La phrase qui ouvre la prière", s="après l'imam"),
 dict(t="lig", q=2, a="وَيَقُومُ مِنَ اثْنَتَيْنِ بَعْدَ قِيَامِهِ", f="Se lever après deux tours", s="quand l'imam est debout"),
 dict(t="lig", q=3, a="وَيُسَلِّمُ بَعْدَ سَلَامِهِ", f="Le salut de la fin", s="après le sien")],
 s=C % 39, d=[
 ("À trois moments, fais bien attention d'attendre.", .5),
 ("Au début : l'imam dit اللَّهُ أَكْبَرُ, puis tu le dis.", .7),
 ("Au milieu : il se lève après deux tours. Quand il est debout, tu te lèves.", .7),
 ("À la fin : il fait le salut, puis tu fais le tien.", .9)]),
tb(5, "Si c'est toi qui te trompes", C % "39-40", [
 pt(0, "« L'imam porte la responsabilité de toute omission des fidèles qu'il dirige »"),
 pt(1, "« sauf » : un tour, une prosternation, la phrase du début, le salut, l'intention")], [
 "Si c'est toi qui fais un petit oubli, ne t'inquiète pas : l'imam le porte pour toi.",
 "Mais il ne porte pas tout. Il reste cinq choses que tu dois faire toi-même : chaque tour, chaque prosternation, la phrase qui ouvre la prière, le salut de la fin, et l'intention."]),
tb(5, "Après le salut", C % 40, [
 pt(0, "« il ne doit point garder l'attitude de l'officiant ; il devra s'éloigner »")], [
 "Après le salut, l'imam ne reste pas à sa place. Il se déplace, sauf s'il est chez lui."]),
dict(p=5, h="Vérifions", e=[
 dict(t="qu", q=1, r=2, x="Tu es un homme, seul avec l'imam : de quel côté te mets-tu ?", y="À sa droite"),
 dict(t="qu", q=3, r=4, x="L'imam récite à voix haute : que fais-tu ?", y="J'écoute"),
 dict(t="qu", q=5, r=6, x="Peut-on relever la tête avant l'imam ?", y="Non, jamais")],
 s="Réponses : رِسَالَة, chapitre 11, p. 39", d=[
 ("Terminons par trois questions.", .5),
 ("Première question. Un homme est seul avec l'imam. De quel côté se met-il ?", 4.0), ("À sa droite.", .8),
 ("Deuxième question. L'imam récite à voix haute. Que fais-tu ?", 4.0), ("Tu écoutes.", .8),
 ("Troisième question. Peut-on relever la tête avant l'imam ?", 4.0), ("Non, jamais.", .9)]),
dict(p=5, h="Pour la prochaine fois", e=[
 dict(t="pt", q=1, x="Prier une fois en groupe, à la mosquée ou en famille"),
 dict(t="pt", q=2, x="S'entraîner à attendre l'imam avant chaque geste"),
 dict(t="suite", q=3, n="Leçon 18", x="Chapitre 12 : se tromper dans la prière")],
 s="رِسَالَة, chapitres 11 et 12, p. 39-42. " + B, d=[
 ("Pour la prochaine fois, voici ton travail.", .4),
 ("Essaie de prier une fois en groupe, à la mosquée ou en famille.", .5),
 ("Et entraîne-toi à attendre l'imam avant chaque geste.", .6),
 ("Dans la leçon dix-huit, tu verras que faire quand on se trompe dans la prière.", .6),
 ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)])]
# Contrôlé lettre pour lettre par outils/verifier_sources.py
SOURCES = '''**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).

**Risâla, chapitre 11**
> وَيَؤُمُّ النَّاسَ أَفْضَلُهُمْ وَأَفْقَهُهُمْ وَلَا تَؤُمُّ المَرْأَةُ فِي فَرِيضَةٍ وَلَا نَافِلَةٍ لَا رِجَالًا وَلَا نِسَاءً
> وَيَقْرَأُ مَعَ الإِمَامِ فِيمَا يُسِرُّ فِيهِ وَلَا يَقْرَأُ مَعَهُ فِيمَا يَجْهَرُ فِيهِ
> وَمَنْ أَدْرَكَ رَكْعَةً فَأَكْثَرَ فَقَدْ أَدْرَكَ الجَمَاعَةَ
> فَلْيَقْضِ بَعْدَ سَلَامِ الإِمَامِ مَا فَاتَهُ
> وَمَنْ صَلَّى وَحْدَهُ فَلَهُ أَنْ يُعِيدَ فِي الجَمَاعَةِ
> وَالرَّجُلُ الوَاحِدُ مَعَ الإِمَامِ يَقُومُ عَنْ يَمِينِهِ وَيَقُومُ الرَّجُلَانِ فَأَكْثَرُ خَلْفَهُ
> صَلَّى عَنْ يَمِينِ الإِمَامِ وَالمَرْأَةُ خَلْفَهُمَا
> قَامَا خَلْفَهُ إِنْ كَانَ الصَّبِيُّ يَعْقِلُ
> وَلَا يَرْفَعُ أَحَدٌ رَأْسَهُ قَبْلَ الإِمَامِ
> وَيَفْتَتِحُ بَعْدَهُ وَيَقُومُ مِنَ اثْنَتَيْنِ بَعْدَ قِيَامِهِ وَيُسَلِّمُ بَعْدَ سَلَامِهِ'''
RELECTEUR = '''- **À vérifier en priorité** : celui qui arrive en retard. Le livre distingue la récitation (on la refait comme l'imam l'a faite) et les positions (on continue comme celui qui prie seul). La leçon prend seulement l'exemple de l'aube, avec un tour manqué. Elle ne dit pas non plus à quel moment un tour est « attrapé » (avant que l'imam se relève de l'inclinaison), car le chapitre ne le précise pas. Faut-il l'ajouter ?
- L'invocation de l'aube (القُنُوت) dans le tour refait : la leçon n'en parle pas.
- « Pour d'autres savants, une femme peut diriger la prière d'un groupe de femmes » n'est pas dans le livre : c'est ajouté par nous comme un autre avis.
- Réciter derrière l'imam à voix haute : d'autres écoles demandent la première sourate. La leçon donne seulement la règle du livre.
- Refaire la prière en groupe : le livre excepte seulement celle du coucher du soleil. Des commentateurs ajoutent celle de la nuit, si l'on a déjà fait الوِتْر. Faut-il le dire ? Le livre ajoute que celui qui a déjà fait un tour en groupe ne refait pas la prière, et que celui qui refait ne peut pas être imam ; la leçon ne le dit pas.
- Le livre dit aussi qu'il est mal vu de faire deux fois la prière en groupe dans une mosquée qui a son imam, et que l'imam quitte sa place après le salut ; la leçon ne le dit pas.
- « Ce n'est donc pas le plus riche, ni le plus fort » et « tu ne fais pas la course avec lui » sont de nous.
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?'''
