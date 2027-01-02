# Leçon 18. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 18, "Se tromper dans la prière"
PLAN = ['Rappel', "S'habiller", 'Réparer un oubli', 'Que faire si…', 'Parler, douter, se lever']
C = "رِسَالَة, chapitre 12, p. %s. " + B
T = [
*debut(18, "dix-huitième", "Se tromper<br>dans la prière", "chapitre 12", [
 f"Tu pries devant {DIEU}, et soudain, tu as oublié quelque chose.",
 "Tout le monde se trompe. Aujourd'hui, tu vas apprendre à réparer ta prière."]),
rappel(18, "رِسَالَة, chapitre 11, p. 39", [
 ("Où se met un homme, seul avec l'imam ?", "À sa droite", "Où se met un homme, quand il est seul avec l'imam ?", "À sa droite."),
 ("Au début de la prière, qui parle en premier ?", "L'imam", "Au début de la prière, qui parle en premier : l'imam, ou toi ?", "L'imam, et toi ensuite.")]),
tb(2, "Les vêtements pour prier", C % 40, [
 pt(1, "L'homme : « un seul vêtement est valable et suffisant »"),
 pt(2, "La femme : une tunique « qui lui couvre le dessus des pieds », et un voile épais"),
 pt(3, "« Il ne se couvrira ni le nez, ni le visage pour prier »")], [
 "Deuxième partie. Avant de prier, on s'habille correctement.",
 "Pour un homme, un seul vêtement suffit, s'il est assez couvrant.",
 "Une femme porte une robe épaisse, qui descend jusque sur les pieds, et un voile.",
 "Et pendant la prière, le nez et le visage restent découverts, pour l'homme comme pour la femme."]),
tb(3, "Le mot à retenir", "Mot tiré du livre, رِسَالَة, chapitre 12, p. 40", [
 mot(1, "السَّهْو", "as-sahw", "l'oubli, l'erreur sans le vouloir"), rep(4)], [
 "Troisième partie. L'erreur que l'on fait sans le vouloir a un nom.",
 ("السَّهْو.", .7),
 "Pour la réparer, on ajoute deux prosternations à la fin de la prière.",
 "Tu connais déjà ce geste. Il faut seulement savoir quand le faire : avant le salut, ou après.",
 ("Répète : السَّهْو.", 3.0)]),
tb(3, "Tu as fait quelque chose en trop", C % 40, [
 geste(1, "وَكُلُّ سَهْوٍ فِي الصَّلَاةِ بِزِيَادَةٍ<br>فَلْيَسْجُدْ لَهُ سَجْدَتَيْنِ بَعْدَ السَّلَامِ", "wa koullou sahwin fi s-salâti bi-ziyâdatin fa-l-yasjoud lahou sajdatayni ba‘da s-salâm", "« par deux prosternations après le salut terminal »"),
 pt(2, "Puis les paroles assises, et un second salut")], [
 "Premier cas : tu as fait quelque chose en trop. Par exemple, une prosternation de plus.",
 "Tu finis ta prière, tu fais le salut, puis tu te prosternes deux fois.",
 "Tu redis les paroles assises, et tu salues de nouveau. C'est réparé."], [["sujudBis", 0]]),
tb(3, "Tu as oublié quelque chose", C % 40, [
 geste(1, "وَكُلُّ سَهْوٍ بِنَقْصٍ<br>فَلْيَسْجُدْ لَهُ قَبْلَ السَّلَامِ", "wa koullou sahwin bi-naqsin fa-l-yasjoud lahou qabla s-salâm", "« avant le salut final quand le tašahhud est terminé »"),
 pt(3, "En trop et en moins : « avant le salut final »")], [
 "Deuxième cas : il manque quelque chose. Par exemple, tu t'es levé après deux tours, sans t'asseoir.",
 "Tu finis ta prière, et tu dis les paroles assises. Avant le salut, tu te prosternes deux fois.",
 "Tu redis les paroles assises, puis tu fais le salut.",
 "Et si tu as fait les deux erreurs, une chose en trop et une chose en moins ? C'est aussi avant le salut."], [["sujud", 0]]),
tb(3, "Une astuce pour retenir", "Résumé de la leçon. رِسَالَة, chapitre 12, p. 40", [
 lig(0, "بَعْدَ السَّلَامِ", "ba‘da s-salâm", "En trop", "après le salut"),
 lig(1, "قَبْلَ السَّلَامِ", "qabla s-salâm", "En moins", "avant le salut")], [
 "En trop : après le salut.",
 "En moins : avant le salut.",
 "Si tu retiens ces deux lignes, tu sais presque tout."]),
tb(3, "Et si tu oublies de te prosterner ?", C % 40, [
 pt(1, "Après le salut : « à quelque moment qu'il se rappelle, même si c'est longtemps après »"),
 pt(2, "Avant le salut : « il les fera s'il se rappelle peu après »"),
 pt(3, "« à moins qu'il ne s'agisse que d'une légère omission »")], [
 "Tu as oublié ces deux prosternations elles-mêmes ?",
 "Celles d'après le salut, tu les fais dès que tu t'en souviens, même longtemps après.",
 "Celles d'avant le salut, tu les fais si tu t'en souviens très vite.",
 "Si c'est trop tard, tu refais ta prière. Sauf si l'oubli était léger, comme la petite sourate : là, tu n'as rien à faire."]),
tb(4, "Ce qui ne se remplace pas", C % "40-41", [
 cit(0, "وَلَا يُجْزِىءُ سُجُودُ السَّهْوِ<br>لِنَقْصِ رَكْعَةٍ وَلَا سَجْدَةٍ", "wa lâ youjzi’ou soujoûdou s-sahwi li-naqsi rak‘atin wa lâ sajda", "Elle « n'est valable, ni suffisante quand il s'agit de l'omission d'une rak'a, d'une prosternation »")], [
 "Quatrième partie. Attention : deux prosternations ne réparent pas tout.",
 "Si tu as oublié un tour entier, ou une prosternation de la prière, il faut les faire. Rien ne les remplace."]),
tb(4, "Oublier de réciter", C % "40-41", [
 pt(0, "« de la récitation à faire au cours de toute la prière ou durant deux des rak'a-s »"),
 pt(1, "« il y a controverse touchant l'omission de la récitation dans une rak'a des autres prières »"),
 pt(2, "« il devra se prosterner avant le salut final, … mais recommencera la prière par précaution »")], [
 "Oublier la première sourate dans toute la prière, ou dans deux tours, cela ne se répare pas non plus. Ni dans un seul tour, à l'aube.",
 "Et dans un seul tour des autres prières ? Les savants ont plusieurs avis.",
 "Le meilleur : tu te prosternes avant le salut, puis tu refais ta prière, par prudence."]),
tb(4, "Les petits oublis", C % 41, [
 pt(1, "Oublier « de dire un takbîr »"),
 pt(2, "« ou, une fois, la formule : \"Allah écoute celui qui le loue\" »"),
 pt(3, "« ou encore le qunût »")], [
 "Et il y a de petits oublis, pour lesquels on ne fait rien du tout.",
 "Oublier une seule fois اللَّهُ أَكْبَرُ, en changeant de position.",
 "Oublier une fois la phrase que l'on dit en se relevant.",
 "Ou oublier l'invocation de l'aube. Ta prière est bonne, continue."]),
tb(4, "Tu as fini, puis tu te souviens", C % 41, [
 cit(1, "فَلْيَرْجِعْ إِنْ كَانَ بِقُرْبِ ذَلِكَ", "fa-l-yarji‘ in kâna bi-qourbi dhâlik", "Il « devra retourner si son omission lui revient à l'esprit peu de temps après »"),
 pt(2, "« s'il est déjà sorti de la mosquée, il recommencera la prière »")], [
 "Ta prière est finie, et tu te rappelles qu'il manque un tour.",
 "Si c'est juste après, tu y retournes. Tu dis اللَّهُ أَكْبَرُ, et tu fais ce qui manque.",
 "Mais si beaucoup de temps est passé, ou si tu es déjà sorti de la mosquée, tu refais toute la prière. C'est pareil si tu as oublié le salut."]),
tb(4, "Trois tours, ou quatre ?", C % 41, [
 cit(1, "وَمَنْ لَمْ يَدْرِ مَا صَلَّى أَثَلَاثَ رَكَعَاتٍ أَمْ أَرْبَعًا<br>بَنَى عَلَى اليَقِينِ", "wa man lam yadri mâ sallâ a-thalâtha raka‘âtin am arba‘â, banâ ‘ala l-yaqîn", "Il « se basera sur le nombre dont il est sûr »")], [
 "Tu ne sais plus si tu as fait trois tours, ou quatre ?",
 "Garde le nombre dont tu es sûr : trois. Tu fais donc le quatrième.",
 "Après le salut, tu te prosternes deux fois, car tu as peut-être fait un tour en trop."]),
tb(5, "Parler sans y penser", C % 41, [
 pt(1, "Parler par oubli : il « se prosternera après le salut final »"),
 pt(2, "« Celui qui ne sait s'il a fait le salut final ou non, le fera »")], [
 "Cinquième partie.",
 "Tu as parlé sans y penser ? Tu te prosternes deux fois après le salut.",
 "Tu ne sais plus si tu as fait le salut ? Fais-le, et c'est tout."]),
tb(5, "Si tu doutes tout le temps", C % 41, [
 cit(1, "وَمَنِ اسْتَنْكَحَهُ الشَّكُّ فِي السَّهْوِ<br>فَلْيَلْهُ عَنْهُ", "wa mani stankahahou ch-chakkou fi s-sahwi fa-l-yalhou ‘anh", "Il « n'aura pas à tenir compte de ce scrupule »")], [
 "Certaines personnes doutent à chaque prière. C'est fatigant, et cela fait perdre la paix.",
 "Si c'est ton cas, n'écoute pas ce doute, et ne refais rien. Tu te prosternes seulement deux fois, après le salut."]),
tb(5, "Se tromper souvent", C % 41, [
 pt(0, "« il réparera sa prière et ne fera point de prosternation réparatoire »")], [
 "Et celui qui se trompe souvent, mais qui en est sûr ? Il répare sa prière, sans ajouter de prosternations."]),
tb(5, "Se lever trop vite", C % 41, [
 pt(1, "« pourvu que ses mains et ses genoux n'aient pas encore quitté le sol »"),
 pt(2, "« sinon, il continuera son mouvement … mais il se prosternera avant le salut final »")], [
 "Après deux tours, tu commences à te lever, et tu te rappelles qu'il fallait t'asseoir.",
 "Tes mains et tes genoux touchent encore le sol ? Rassieds-toi.",
 "Sinon, continue, et prosterne-toi deux fois avant le salut."]),
*fin(18, 5, "رِسَالَة, chapitre 12, p. 40-42", [
 ("Une chose en trop : avant ou après le salut ?", "Après", "Tu as fait une chose en trop. Tu te prosternes avant le salut, ou après ?", "Après le salut."),
 ("Trois tours ou quatre : quel nombre garder ?", "Trois", "Tu ne sais plus si tu as fait trois tours ou quatre. Quel nombre gardes-tu ?", "Trois, car tu en es sûr."),
 ("Tu as parlé sans y penser : que fais-tu ?", "Deux prosternations, après le salut", "Tu as parlé sans y penser pendant la prière. Que fais-tu ?", "Tu te prosternes deux fois, après le salut.")],
 [("Retenir : en trop, après ; en moins, avant", "Retiens la petite règle : en trop, après. En moins, avant."),
  ("Prier sans se presser, pour moins se tromper", "Et prie sans te presser. C'est le meilleur moyen de moins se tromper.")],
 ("Chapitre 12, suite : rattraper, regrouper, prier malade", "Dans la leçon dix-neuf, tu verras comment rattraper une prière, et comment prier quand on est malade."), "رِسَالَة, chapitre 12, p. 40-44")]
SOURCES = sources("chapitre 12", ["وَيُجْزِىءُ الرَّجُلَ فِي الصَّلَاةِ ثَوْبٌ وَاحِدٌ", "وَمَنْ نَقَصَ وَزَادَ سَجَدَ قَبْلَ السَّلَامِ", "وَمَنْ تَكَلَّمَ سَاهِيًا سَجَدَ بَعْدَ السَّلَامِ"])
RELECTEUR = '''- **À vérifier en priorité** : la leçon simplifie le chapitre. Pour l'oubli de la récitation dans un tour, le livre donne trois avis ; la leçon dit seulement le dernier, que le livre préfère.
- « Par exemple, une prosternation de plus » est notre exemple. Est-il juste ?
- Le livre signale un autre avis : après la prosternation faite avant le salut, on ne redit pas les paroles assises. La leçon ne le dit pas.
- « S'il est assez couvrant » est ajouté par nous (voir chapitre 3).''' + REGLES
