"""Page des publications YouTube : titre, description, chapitres et mots-clés de chaque leçon, avec boutons « Copier ».
Usage : python publications.py DOSSIER   (DOSSIER/fN/donnees.json : minutages du montage)   -> islam/publications.html"""
import html, json, re, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import formules as F
I = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(I / "cours"))
L = {  # titre YouTube, présentation, ce que l'on apprend, récitation, mots-clés propres
1: ("Apprendre l'islam depuis zéro : par où commencer ? | Leçon 1", "Tu es curieux, tu viens de te convertir, ou tu veux réapprendre ta religion ? Tu es au bon endroit. On commence par le début, doucement.",
    ["Le livre que nous suivons, et son auteur", "Ce que l'on dit, ce que l'on croit, ce que l'on fait", "Deux mots à connaître : l'obligation et la sunna", "Pourquoi apprendre dès l'enfance"], None, "commencer l'islam, apprendre l'islam, obligation en islam, sunna, risala qayrawani"),
2: ("Qui est Allah ? Un Dieu unique, expliqué simplement | Leçon 2", "Le premier chapitre du livre parle de la foi. Que croit le musulman au sujet de Dieu ?",
    ["Ce que le cœur croit et ce que la bouche dit", "Dieu est unique : la sourate 112", "Dieu sait tout, et ses noms sont les plus beaux"], "sourate 112, versets 1 à 4, et sourate 50, verset 16", "tawhid, qui est Allah, unicité de Dieu, sourate al ikhlas, noms d'Allah"),
3: ("Le Coran, le destin et les prophètes, expliqués simplement | Leçon 3", "Dieu a-t-il parlé aux hommes ? Qu'est-ce que le destin ? Et pourquoi Dieu a-t-il envoyé des prophètes ?",
    ["Le Coran, la parole de Dieu", "Le destin : le bien et le mal, le doux et l'amer", "Les prophètes, et le dernier d'entre eux"], "sourate 33, verset 40", "coran parole de Dieu, destin en islam, qadar, mektoub, prophète Mohammed, prophètes en islam"),
4: ("Que se passe-t-il après la mort ? Le Jour Dernier en islam | Leçon 4", "Le retour à la vie, le pardon de Dieu, le Paradis, l'Enfer, la balance et le pont : tout est expliqué, étape par étape.",
    ["L'Heure et le retour à la vie", "Dieu pardonne à celui qui se repent", "Le Paradis et l'Enfer", "La balance, le livre de chacun et le pont"], "sourate 99, verset 7, et sourate 84, versets 7 à 9", "jour dernier, jugement dernier, paradis en islam, enfer islam, tawba, sirat, vie après la mort"),
5: ("La foi en islam : le cœur, la parole et les actes | Leçon 5", "Croire, c'est dans le cœur, dans les mots et dans les actes. Cette leçon explique aussi l'intention, les anges et les compagnons du Prophète.",
    ["Les trois parties de la foi", "L'intention : pourquoi elle compte", "Les âmes après la mort, et les questions de la tombe", "Les anges qui écrivent, et les compagnons"], "sourate 14, verset 27", "foi en islam, iman, intention, niyya, anges en islam, compagnons du prophète, questions de la tombe"),
6: ("L'eau, les vêtements et la propreté avant de prier | Leçon 6", "Avant d'apprendre à prier, on apprend à se purifier : ce qui oblige à refaire ses ablutions, et quelle eau utiliser.",
    ["Ce qui casse l'ablution", "Ce qui oblige au grand lavage", "L'eau que l'on peut utiliser", "Un corps, un vêtement et un endroit propres"], None, "purification islam, tahara, ce qui annule les ablutions, eau pure, impureté, apprendre à prier"),
7: ("Comment faire ses ablutions, geste par geste (école malikite) | Leçon 7", "Tous les gestes de l'ablution (woudou), montrés un par un avec des dessins animés.",
    ["Se nettoyer d'abord", "Les gestes, dans l'ordre", "Ce que l'on dit après", "Trois fois, ou moins ?"], None, "ablution, ablutions, woudou, wudu, comment faire ses ablutions, petites ablutions, apprendre à prier"),
8: ("Le grand lavage (ghousl) : quand et comment le faire ? | Leçon 8", "Le grand lavage, étape par étape, avec des dessins : quand le faire, et comment.",
    ["Quand le grand lavage est obligatoire", "Faut-il aussi l'ablution ?", "Les sept étapes, dans l'ordre", "Les endroits à ne pas oublier"], None, "ghousl, ghusl, grandes ablutions, grand lavage, comment faire le ghusl, nouveau converti"),
9: ("Pas d'eau pour prier ? Le tayammum, geste par geste | Leçon 9", "Pas d'eau, ou une maladie qui empêche de la toucher ? Voici comment se purifier avec la terre, et une facilité pour les chaussures.",
    ["Quand on peut se purifier sans eau", "Les gestes, montrés un par un", "La façon la plus simple de faire les bras", "Passer les mains mouillées sur ses chaussures en cuir (khouff)"], None, "tayammum, tayamoum, ablutions sèches, prier sans eau, ablution malade, khuff, essuyer les chaussures"),
10: ("Les cinq prières : leurs noms et leurs heures | Leçon 10", "Quand commence chaque prière, et quand finit-elle ? Tout est montré avec le ciel, le soleil et une simple ombre.",
    ["Les cinq noms, à écouter et à répéter", "L'heure de chaque prière", "Une astuce : regarder l'ombre"], None, "heures de prière, cinq prières, fajr, sobh, dhuhr, asr, maghrib, isha, horaires prière"),
11: ("L'appel à la prière expliqué, phrase par phrase | Leçon 11", "Que dit l'appel à la prière ? Chaque phrase est traduite, puis tu écoutes l'appel en entier, dans la forme décrite par le livre.",
    ["Le sens de chaque phrase", "L'appel complet, à suivre à l'écran", "Le second appel, juste avant de prier"], None, "adhan, adhane, appel à la prière, iqama, muezzin, adhan malikite, adhan traduction"),
12: ("Apprendre à prier (1) : debout et incliné, école malikite | Leçon 12", "Comment commencer la prière ? Les gestes et les paroles, un par un, avec des dessins simples.",
    ["La phrase qui ouvre la prière", "La première sourate du Coran, à écouter avec sa traduction", "L'inclinaison : la bonne position et les mots", "Se relever, et ce que l'on dit"], "sourate 1, versets 2 à 7", "apprendre à prier, comment prier, salat, prière islam débutant, fatiha, roukou, prière malikite"),
13: ("Apprendre à prier (2) : la prosternation, école malikite | Leçon 13", "La prosternation, geste par geste, le second tour de la prière, et l'invocation de l'aube.",
    ["Se prosterner : le front, le nez, les mains, les pieds", "S'asseoir entre les deux prosternations", "Le second tour", "L'invocation de l'aube (qounout), traduite partie par partie"], None, "prosternation, soujoud, sujud, comment prier, qounout, qunut fajr, prière malikite"),
14: ("Apprendre à prier (3) : terminer la prière et le salut | Leçon 14", "Que dit-on assis, à la fin de la prière ? Et comment faire le salut, seul ou derrière un imam ?",
    ["La position assise et l'index", "Les paroles du tachahhoud, partie par partie", "Un salut ou deux ? Les deux façons montrées", "Ce que l'on dit après la prière"], None, "tachahoud, tashahhud, salam fin de prière, taslim, dhikr après la prière, comment prier"),
15: ("Les cinq prières, une par une : tours, voix haute, voix basse | Leçon 15", "Combien de tours, à voix haute ou à voix basse, quelle sourate ? Les cinq prières, l'une après l'autre.",
    ["Voix haute ou voix basse", "Le nombre de tours de chaque prière", "Un résumé des cinq prières sur une page", "Une sourate courte à écouter"], "sourate 97, versets 1 à 5", "nombre de rakat, rakaat, cinq prières, prière à voix haute, dhuhr, asr, maghrib, isha, sobh"),
16: ("Les prières de la nuit : chaf', witr, et la fin de la nuit | Leçon 16", "Après la dernière prière du jour : combien de tours, quelles sourates, et à quel moment.",
    ["Chaf' et witr, avant de dormir", "Les sourates 113 et 114, à écouter", "Prier à la fin de la nuit", "Que faire en entrant à la mosquée"], "sourate 113, versets 1 à 5, et sourate 114, versets 1 à 6", "prières surérogatoires, nawafil, witr, chaf, prière de nuit, qiyam, tahajjud, salat fajr"),
17: ("Prier derrière un imam : où se placer, que faire ? | Leçon 17", "Tu pries en groupe pour la première fois ? Voici où te placer, quand réciter, et que faire si tu arrives en retard.",
    ["Qui dirige la prière", "Où se placer : homme, femme, enfant", "Suivre l'imam, sans le devancer", "Arriver en retard et compléter sa prière"], None, "prière en groupe, prier à la mosquée, prière derrière imam, jamaa, rattraper une rakaa, retard à la prière"),
18: ("Se tromper dans la prière : que faire ? | Leçon 18", "Tu as oublié quelque chose, ou tu ne sais plus combien de tours tu as faits ? Voici comment réparer ta prière.",
    ["Comment s'habiller pour prier", "Quand on a ajouté, quand on a oublié", "Avant ou après le salut", "Quand on doute"], None, "erreur dans la prière, sujud sahw, prosternation de l'oubli, doute dans la prière, prière oubli"),
19: ("Prière manquée, prière malade : comment faire ? | Leçon 19", "Tu as manqué une prière ? Tu es malade ? Voici comment rattraper, regrouper deux prières, et prier assis ou couché.",
    ["Rattraper une prière manquée", "Regrouper deux prières", "L'ablution et la maladie", "Prier assis ou couché"], None, "rattraper une prière, prière manquée, qada, regrouper les prières, prier assis, prière malade"),
20: ("Prier en voyage : quand raccourcir la prière ? | Leçon 20", "La prosternation du Coran, puis la prière du voyageur : à partir de quelle distance, et comment faire.",
    ["La prosternation du Coran", "Quatre tours qui deviennent deux", "La distance et la durée du voyage"], None, "prière en voyage, raccourcir la prière, qasr, voyageur, sajda tilawa, prosternation du coran"),
21: ("La prière du vendredi expliquée | Leçon 21", "Qui doit y aller, comment se préparer, et ce qui se passe à la mosquée le vendredi.",
    ["Qui doit y aller", "Le discours, puis les deux tours", "Se préparer : lavage, parfum, vêtements", "Prier en cas de danger"], None, "prière du vendredi, jumua, joumou'a, khutba, vendredi islam, mosquée"),
22: ("Les deux fêtes, l'éclipse et la pluie | Leçon 22", "Comment prier le jour de la fête, pendant une éclipse, et quand la pluie ne vient plus.",
    ["Se préparer pour la fête", "La prière de la fête, tour par tour", "La phrase des jours de fête", "L'éclipse et la demande de pluie"], None, "aïd, aid el fitr, aid el adha, prière de l'aïd, takbir aid, prière de l'éclipse, istisqa"),
23: ("Quand quelqu'un meurt : que faire en islam ? | Leçon 23", "Un sujet difficile, expliqué avec douceur : les derniers instants, le chagrin, le lavage et la mise en terre.",
    ["Près de celui qui part", "Peut-on pleurer ?", "Laver et envelopper le corps", "Une tombe simple"], None, "mort en islam, enterrement musulman, toilette mortuaire, ghusl mayyit, linceul, deuil en islam"),
24: ("La prière pour le défunt, étape par étape | Leçon 24", "La prière des funérailles : une prière debout, en quatre étapes, avec des invocations à apprendre.",
    ["Où se placer", "Les quatre étapes", "Des invocations à répéter", "Quand c'est un enfant"], None, "salat janaza, prière mortuaire, prière pour le mort, invocation pour le mort, dua janaza, funérailles islam"),
25: ("Le jeûne du Ramadan expliqué | Leçon 25", "Quand commence le Ramadan, comment se passe une journée, et ce qui casse le jeûne ou non.",
    ["Regarder la lune", "L'intention", "Du repas de la nuit au coucher du soleil", "Ce qui casse le jeûne, ou non"], None, "ramadan, jeûne, comment jeûner, siyam, suhur, iftar, ce qui annule le jeûne, premier ramadan"),
26: ("Ne pas jeûner et rattraper : les règles du Ramadan | Leçon 26", "Malade, en voyage, enceinte, très âgé : qui peut ne pas jeûner, et comment rattraper ses jours ?",
    ["Ceux qui peuvent manger", "Rattraper un jour", "Les jours où le jeûne est interdit", "Les nuits du Ramadan"], None, "rattraper le ramadan, jours manqués ramadan, femme enceinte ramadan, voyage ramadan, kaffara, fidya, tarawih"),
27: ("La retraite à la mosquée, expliquée | Leçon 27", "Passer quelques jours à la mosquée, au calme, pour prier : comment faire, et que faut-il éviter ?",
    ["Les trois conditions", "Quand entrer, quand sortir", "Ce qui fait tout recommencer"], None, "itikaf, i'tikaf, retraite spirituelle islam, retraite mosquée, dix derniers jours ramadan"),
28: ("La zakat expliquée : qui donne, et combien ? | Leçon 28", "La zakat est une part de tes récoltes et de ton argent, qui revient aux pauvres. Pour l'argent, le calcul est simple : on divise par quarante.",
    ["Les récoltes", "À partir de quelle somme", "Le calcul, avec un exemple", "Les dettes, et ce qui ne compte pas"], None, "zakat, calculer la zakat, nissab, zakat al maal, zakat or, aumône obligatoire, pilier de l'islam"),
29: ("La zakat al-fitr, et la zakat des troupeaux | Leçon 29", "Le don de la fin du Ramadan : pour qui, combien, et quand ? Et aussi la part des troupeaux.",
    ["Les troupeaux", "Compter avec honnêteté", "Le don de la fin du Ramadan", "Le bon moment pour donner"], None, "zakat al fitr, zakat el fitr, fin du ramadan, aumône de rupture, zakat bétail"),
30: ("Le pèlerinage (1) : se préparer au hajj et à la omra | Leçon 30", "Qui doit y aller, comment se mettre en état de pèlerin, et la phrase du pèlerin à apprendre.",
    ["Hajj et omra : la différence", "Se mettre en état de pèlerin", "« Labbayka », à répéter", "Arriver à La Mecque : les sept tours, Safa et Marwa"], None, "hajj, omra, umra, ihram, talbiya, labbayk, pèlerinage la mecque, préparer son hajj"),
31: ("Le pèlerinage (2) : jour après jour | Leçon 31", "Suis le pèlerin étape par étape : Mina, Arafat, Mouzdalifa, le jour du sacrifice, et le retour.",
    ["Le jour d'Arafat", "Le jour du sacrifice", "Ce que le pèlerin évite", "La omra, plus courte"], None, "hajj étape par étape, tawaf, sa'i, safa marwa, arafat, mina, muzdalifa, omra comment faire"),
32: ("Le sacrifice, et ce que l'on mange en islam | Leçon 32", "Le mouton de la fête, le mouton de la naissance, et la viande que l'on peut manger.",
    ["Quelle bête, et quand", "Les mots à dire", "La viande permise, et la chasse", "Quand un enfant naît"], None, "aïd el kebir, sacrifice mouton, udhiya, aqiqa, viande halal, manger halal"),
33: ("Tenir sa parole : les serments et les vœux | Leçon 33", "Tu as juré, ou promis quelque chose à Dieu ? Voici ce que cela engage, et comment réparer.",
    ["Jurer", "Quatre serments", "Réparer", "Les vœux"], None, "serment islam, jurer par Allah, kaffara, expiation serment, voeu islam, nadhr, tenir sa parole"),
34: ("Le mariage en islam : ce qu'il faut savoir | Leçon 34", "Les conditions du mariage, expliquées simplement, avec l'accord des deux époux et le respect de la loi.",
    ["Ce qu'il faut", "Ce qui est interdit", "Avec qui ?", "Vivre ensemble"], None, "mariage islam, nikah, dot, mahr, wali, témoins mariage, se marier en islam"),
35: ("Se séparer, et protéger les enfants | Leçon 35", "Le divorce en islam : quand, comment, et ce que l'on doit à l'autre et aux enfants.",
    ["Le divorce", "Des cas particuliers", "Le délai d'attente", "Les enfants et les parents"], None, "divorce islam, talaq, idda, garde des enfants islam, pension, séparation couple"),
36: ("Vendre et acheter avec honnêteté | Leçon 36", "Ce qui est permis et ce qui est interdit dans le commerce et les prêts.",
    ["L'usure", "Être clair et honnête", "Prêter, commander, acheter", "Travailler ensemble"], None, "commerce halal, riba, intérêt islam, vendre en islam, prêt islam, argent halal, usure"),
37: ("Le testament, les dons et les objets trouvés | Leçon 37", "Préparer son testament, donner de son vivant, et que faire quand on trouve un objet.",
    ["Le testament", "Donner", "Ce que l'on te confie", "Ce que tu trouves"], None, "testament islam, wasiya, don islam, waqf, objet trouvé, hiba"),
38: ("Être juste : accuser, témoigner, pardonner | Leçon 38", "La justice entre les gens : les preuves, les voisins et les dettes.",
    ["Accuser quelqu'un", "Témoigner", "Les voisins", "Les dettes"], None, "justice islam, témoignage, dette islam, voisin islam, droits du voisin, hadith darar"),
39: ("Partager un héritage en islam : un exemple simple | Leçon 39", "Qui hérite, dans quel ordre, et comment faire le partage sur un exemple simple.",
    ["Qui hérite ?", "Le mari et la femme", "Les parents et les enfants", "Un exemple"], None, "héritage islam, calcul héritage, succession islam, mirath, parts héritage, coran héritage"),
40: ("Halal et haram : ce qui est permis, ce qui est interdit | Leçon 40", "Ce qui est obligatoire ou recommandé, la langue, l'argent, la nourriture et la boisson.",
    ["Obligatoire, ou recommandé ?", "Son regard et sa langue", "Gagner ce qui est permis", "Manger et boire"], None, "halal haram, médisance islam, ghiba, alcool islam, argent halal, viande halal, nouveau converti"),
41: ("Ses parents, les autres et le pardon en islam | Leçon 41", "Les parents, la famille, de belles paroles du Prophète, et comment revenir vers Dieu quand on s'est trompé.",
    ["Ses parents", "Les croyants entre eux", "Quatre phrases à retenir", "Revenir vers Dieu"], None, "respect des parents islam, tawba, repentir islam, pardon Allah, péchés, hadith, bon comportement"),
42: ("La propreté du corps et les habits | Leçon 42", "Ongles, cheveux, barbe et vêtements : des règles simples de propreté et de pudeur.",
    ["Prendre soin de son corps", "Les cheveux et la barbe", "S'habiller", "Petites habitudes"], None, "fitra, propreté islam, barbe islam, henné, habits islam, pudeur, tatouage islam"),
43: ("Bien manger et bien boire | Leçon 43", "Deux phrases à dire, la main droite, et la règle des trois tiers.",
    ["Deux phrases à dire", "Pendant le repas", "Boire", "Après, et chez les autres"], None, "manger en islam, bismillah, hamdulillah, sunna repas, invocation repas, trois tiers"),
44: ("Saluer, visiter et se souvenir de Dieu | Leçon 44", "Le salut et sa réponse, demander la permission d'entrer, visiter les malades, et les phrases du matin et du soir.",
    ["Saluer", "Qui salue qui ?", "Entrer, et visiter", "Se souvenir de Dieu, le matin et le soir"], None, "salam aleykoum, répondre au salam, politesse islam, visite malade, invocation matin et soir, doua avant de dormir, dhikr"),
45: ("Les invocations, la mosquée et le voyage | Leçon 45", "De petites phrases à dire en sortant, après la prière, quand on a peur et en voyage, et les règles de la mosquée.",
    ["En sortant de chez soi", "Après la prière", "Être protégé", "La mosquée, le Coran et le voyage"], None, "invocations, dhikr, doua, invocation voyage, règles de la mosquée, tasbih après la prière"),
46: ("Se soigner, et rester confiant | Leçon 46", "Les médicaments, la récitation du Coran, le mauvais œil, les étoiles, et la douceur avec les animaux.",
    ["Le Coran et la protection", "Se soigner", "La chance et les étoiles", "Les animaux"], None, "roqya, rouqya, mauvais oeil, se soigner islam, horoscope islam, chien islam, animaux islam"),
47: ("Les rêves, les jeux et la science : la fin du livre | Leçon 47", "La dernière leçon du livre : les rêves, éternuer, les jeux, et le plus beau conseil, apprendre.",
    ["Les rêves", "Bâiller et éternuer", "Les jeux et les animaux", "La science, et la fin du livre"], None, "rêve islam, cauchemar islam, éternuer islam, échecs islam, science islam, chercher la science"),
}
PARTIES = [("La foi", 1, 5), ("Se purifier", 6, 9), ("La prière", 10, 22), ("La mort et l'enterrement", 23, 24), ("Le Ramadan, la zakat et le pèlerinage", 25, 32), ("La famille, l'argent et la justice", 33, 39), ("La vie de tous les jours", 40, 47)]      # les playlists
PART = lambda n: next(f"{i}. {t}" for i, (t, a, b) in enumerate(PARTIES, 1) if a <= n <= b)
COMMUNS = "islam, apprendre l'islam, cours d'islam, islam pour débutants, islam sunnite, école malikite, fiqh malikite, converti islam, Risala, Ibn Abi Zayd al-Qayrawani"
def m(t): return f"{int(t) // 60}:{int(t) % 60:02}"
fiches, sommaire = [], []
MAXI = int(sys.argv[2]) if len(sys.argv) > 2 else max(L)                                  # dernière leçon déjà montée
for n, (titre, intro, points, coran, cles) in L.items():
    if n > MAXI: continue
    ns = {}; exec((I / f"cours/lecon{n:02}/lecon.py").read_text(), ns); d = json.loads((Path(sys.argv[1]) / f"f{n}/donnees.json").read_text()); assert len(ns["T"]) == len(d["scenes"])
    ch, p = [(0, "Bienvenue")], 0
    for t, s in zip(ns["T"], d["scenes"]):
        if t["p"] != p: p = t["p"]; ch.append((s["t"], ns["PLAN"][p - 1]))
    assert all(b[0] - a[0] >= 10 for a, b in zip(ch, ch[1:]))                       # règle de YouTube pour les chapitres
    src = {F.FORMULES[c] for s in json.loads((I / f"cours/lecon{n:02}/segments.json").read_text()) for x in re.findall(r"[\u0600-\u06ff][\u0600-\u06ff\s،]*", s["texte"]) if (c := F.nu(x)) in F.FORMULES}
    cr = ["Livre : la Risâla d'Ibn Abî Zayd al-Qayrawânî, trad. Léon Bercher, revue par Mohammed Zawi (Dar Al-Kotob Al-Ilmiyah). La page est affichée à l'écran."]
    if coran: cr.append(f"Coran : {coran}. " + ("" if n == 9 else "Récitation : Aaqib Azeez, lecture Hafs (Wikimedia Commons, domaine public, CC0). ") + "Traduction : M. Hamidullah.")
    cr.append("Salut du début et de la fin : voix humaine, extrait de youtube.com/watch?v=FsNclDLvupu, licence CC BY (extrait coupé et mis au même volume).")
    if n == 11: src = {x for x in src if x in ("shahada-longue", "tawwabin")}                              # tout l'appel est dit par Aaqib Azeez
    isur = {x for x in src if x.startswith("shahada") and x != "shahada-longue"}
    if src - isur - {F.SALAM}: cr.append("Invocations : Recitation by Muhammad Jumah for OpenDua (opendua.org/licence/audio), licence CC BY 4.0, creativecommons.org/licenses/by/4.0 (extraits coupés et mis au même volume).")
    if isur: cr.append("Shahada : « Shahadah.ogg » par iSurrender, Wikimedia Commons, licence CC BY-SA 3.0, creativecommons.org/licenses/by-sa/3.0 (extraits coupés et mis au même volume). Cette vidéo est partagée sous la même licence, CC BY-SA 3.0.")
    if n == 11: cr.append("Appel à la prière : « The Adhan - Muslim Call to Prayer » par Aaqib Azeez, Wikimedia Commons, domaine public, CC0. Phrases remises dans l'ordre du livre.")
    if re.search("سُبْحَانَهُ|صَلَّى", (I / f"cours/lecon{n:02}/segments.json").read_text()): cr.append("Formules de respect : corpus ClArTTS (Kulkarni et al., MBZUAI), d'après un livre audio LibriVox, licence CC BY 4.0, creativecommons.org/licenses/by/4.0 (extraits coupés, timbre de voix changé).")
    if n == 14: cr.append("Deux saluts à la fin de la prière : hadith rapporté par Mouslim, n° 582.")
    if n in (7, 8, 9): cr.append("Dessins : animation et composition originales. Formes de base : Healthicons (healthicons.org, MIT), Font Awesome Free (fontawesome.com, CC BY 4.0), Game-icons.net (CC BY 3.0), recoloriées et animées.")
    if n == 6 or n > 9: cr.append("Dessins : créations originales.")
    cr.append("Explications en français et autres mots arabes : voix de synthèse.")
    suite = f"Leçon suivante : {ns and L[n + 1][0].split(' | ')[0]}" if n + 1 in L else "Ce livre est terminé. Pour continuer : apprendre à lire l'arabe, sur cette chaîne."
    desc = f"{intro}\n\nDans cette leçon :\n" + "\n".join("• " + x for x in points) + "\n\nChapitres :\n" + "\n".join(f"{m(t)} {x}" for t, x in ch) + f"\n\n{suite}\n\nIslam sunnite, école malikite. Un cours pas à pas, qui suit un vrai livre dans son ordre.\n\nSources et crédits :\n" + "\n".join("- " + x for x in cr) + "\n\n#islam #apprendrelislam #malikite"
    tags = f"{cles}, {COMMUNS}"; com = "Quel point de cette leçon veux-tu que l'on revoie ensemble ? Écris-le ici."
    assert len(titre) <= 100 and len(desc) <= 5000 and len(tags) <= 500 and not re.search("[<>]", titre + desc), (n, len(titre), len(tags))
    e = html.escape
    def bloc(nom, x, gros=""): return f'<section><div class="t"><h3>{nom}</h3><button type="button" class="c" aria-label="Copier : {nom.lower()} de la leçon {n}">Copier</button></div><pre class="{gros}">{e(x)}</pre></section>'
    fiches.append(f'''<details id="l{n}"{" open" if n == 1 else ""}><summary><span class="n">{n}</span><span class="s">{e(ns["TITRE"])}<small>Lecon-{n:02}.mp4 et Miniature-{n:02}.jpg, {m(d["fin"])}</small></span><span class="etat">Publiée</span></summary>
<div class="f">{bloc("Titre", titre, "g")}{bloc("Description", desc)}{bloc("Mots-clés", tags)}{bloc("Commentaire à épingler", com)}
<label class="p"><input type="checkbox" data-k="l{n}"> J'ai publié cette leçon</label></div></details>''')
AVANT = [("a1", f"Un imam ou un professeur malikite a relu les leçons, jusqu'à la {MAXI}."), ("a4", "J'ai vérifié que la voix arabe lente (voix Microsoft) peut servir sur YouTube."), ("a5", "J'ai supprimé les anciennes versions des vidéos.")]
REGL = [("Nom de la chaîne", "Taallam"), ("Logo et couverture", "Dans le dossier « Chaine » : Logo.png pour la photo de profil, Couverture.png pour l'image de la bannière."), ("Playlists", "Sept, dans l'ordre du livre : " + " ; ".join(f"{i}. {t} (leçons {a} à {b})" for i, (t, a, b) in enumerate(PARTIES, 1)) + "."), ("Audience", "« Non, elle n'est pas conçue pour les enfants » : le cours s'adresse à tous, et les leçons 6, 7 et 8 parlent d'intimité."), ("Contenu modifié ou généré par IA", "À déclarer par prudence : la voix du cours est une voix de synthèse."), ("Catégorie", "Éducation"), ("Langue de la vidéo", "Français"), ("Rythme", "Leçons 1 à 3 le premier jour, puis le mardi et le vendredi à 18 h, dans l'ordre. Voir le calendrier.")]
CH = "Taallam, تَعَلَّمْ, veut dire « apprends ».\n\nApprendre l'islam depuis le début, pas à pas. Théorie et pratique, islam sunnite, école malikite.\n\nTu es curieux, tu viens de te convertir, ou tu veux réapprendre ta religion ? Bienvenue. Commence par la leçon 1.\n\nChaque leçon suit un vrai livre, la Risâla d'Ibn Abî Zayd al-Qayrawânî, avec la page affichée à l'écran."
# calendrier voulu par le propriétaire : leçons 1 à 3 le premier jour, puis le mardi et le vendredi à 18 h
DATES = {1: "2026-12-31", 2: "2026-12-31", 3: "2026-12-31", 4: "2027-01-01", 5: "2027-01-05", 6: "2027-01-08", 7: "2027-01-12", 8: "2027-01-15", 9: "2027-01-19", 10: "2027-01-22", 11: "2027-01-26", 12: "2027-01-29", 13: "2027-02-02", 14: "2027-02-05", 15: "2027-02-09", 16: "2027-02-12", 17: "2027-02-16", 18: "2027-02-19", 19: "2027-02-23", 20: "2027-02-26", 21: "2027-03-02", 22: "2027-03-05", 23: "2027-03-09", 24: "2027-03-12", 25: "2027-03-16", 26: "2027-03-19", 27: "2027-03-23", 28: "2027-03-26", 29: "2027-03-30", 30: "2027-04-02", 31: "2027-04-06", 32: "2027-04-09", 33: "2027-04-13", 34: "2027-04-16", 35: "2027-04-20", 36: "2027-04-23", 37: "2027-04-27", 38: "2027-04-30", 39: "2027-05-04", 40: "2027-05-07", 41: "2027-05-11", 42: "2027-05-14", 43: "2027-05-18", 44: "2027-05-21", 45: "2027-05-25", 46: "2027-05-28", 47: "2027-06-01"}
JOURS, MOIS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split(), "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
def jour(d): d = date.fromisoformat(d); return f"{JOURS[d.weekday()].capitalize()} {'1er' if d.day == 1 else d.day} {MOIS[d.month - 1]} {d.year}"
assert list(DATES) == list(L); DATES = {n: d for n, d in DATES.items() if n <= MAXI}
CAL = "".join(f'<li data-l="l{n}"><a href="#l{n}"><b>{jour(d)}{"" if n < 4 else ", 18 h"}</b><span>Leçon {n} : {html.escape(L[n][0].split(" | ")[0])}</span><small>Lecon-{n:02}.mp4 et Miniature-{n:02}.jpg. Playlist : {PART(n)}</small></a><i>Publiée</i></li>' for n, d in DATES.items())
page = '''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Publications de Taallam</title><style>
:root{--f:#0b1615;--p:#12211f;--l:#29403d;--t:#eef3f0;--d:#a9bab5;--o:#dcb96a}
*{box-sizing:border-box}body{margin:0;background:var(--f);color:var(--t);font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}
main{max-width:760px;margin:auto;padding:28px 16px 80px}h1,h2,summary .s{font-family:Georgia,"Times New Roman",serif;font-weight:400}h1{font-size:32px;line-height:1.2;margin:0 0 8px;text-wrap:balance}h2{font-size:24px;margin:44px 0 12px}p{margin:0 0 12px;color:var(--d)}
details{border-top:1px solid var(--l)}details:last-of-type{border-bottom:1px solid var(--l)}summary{display:flex;gap:14px;align-items:center;padding:16px 0;cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}
.n{font:28px Georgia,serif;color:var(--o);width:26px;flex:none}.s{flex:1;font-size:20px;line-height:1.3;min-width:0}.s small{display:block;font:14px system-ui,sans-serif;color:var(--d)}.etat{display:none;color:var(--o);font-size:14px}.ok .etat{display:block}
.f{padding:0 0 22px}section{margin:0 0 18px}.t{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px}h3{font-size:16px;margin:0}
button{min-height:44px;min-width:104px;padding:0 16px;border:1px solid var(--o);border-radius:6px;background:none;color:var(--o);font:600 16px system-ui,sans-serif;cursor:pointer}button.fait{background:var(--o);color:#14201e}
pre{margin:0;padding:14px;background:var(--p);border-radius:6px;white-space:pre-wrap;overflow-wrap:anywhere;font:16px/1.55 system-ui,sans-serif;user-select:text;-webkit-user-select:text}.g{font-size:18px}
label{display:flex;gap:12px;align-items:flex-start;padding:10px 0;cursor:pointer}input{width:22px;height:22px;margin:2px 0 0;accent-color:var(--o);flex:none}
.cal{list-style:none;margin:0;padding:0}.cal li{display:flex;gap:12px;align-items:center;border-top:1px solid var(--l)}.cal a{flex:1;min-width:0;padding:12px 0;color:var(--t);text-decoration:none}.cal b,.cal span,.cal small{display:block}.cal b{color:var(--o);font-weight:600}.cal small{color:var(--d);font-size:14px}.cal i{display:none;font-style:normal;font-size:14px;color:var(--o)}.cal .ok i{display:block}.cal .ok a{opacity:.55}
dl{margin:0}dt{font-weight:600;margin-top:12px}dd{margin:0;color:var(--d)}:focus-visible{outline:2px solid var(--o);outline-offset:3px}
</style></head><body><main><h1>Publications de Taallam</h1><p>Ouvre une leçon, appuie sur « Copier », puis colle dans YouTube.</p>
<h2>Avant de publier</h2>''' + "".join(f'<label><input type="checkbox" data-k="{k}"> <span>{html.escape(x)}</span></label>' for k, x in AVANT) + "<h2>Calendrier</h2><p>Appuie sur une leçon pour ouvrir ses textes. Quand tu coches « J'ai publié cette leçon », elle est marquée ici.</p><ul class=\"cal\">" + CAL + "</ul><h2>Les leçons</h2>" + "".join(fiches) + "<h2>La page de la chaîne</h2>" + '<section><div class="t"><h3>Présentation</h3><button type="button" class="c" aria-label="Copier : présentation de la chaîne">Copier</button></div><pre>' + html.escape(CH) + "</pre></section><h2>Réglages sur YouTube</h2><dl>" + "".join(f"<dt>{html.escape(a)}</dt><dd>{html.escape(b)}</dd>" for a, b in REGL) + '''</dl></main><script>
const garde={get(k){try{return localStorage.getItem('islam-'+k)}catch(e){return null}},set(k,v){try{localStorage.setItem('islam-'+k,v)}catch(e){}}}
document.querySelectorAll('.c').forEach(b=>b.onclick=async()=>{const pre=b.closest('section').querySelector('pre');let ok=false
 try{await navigator.clipboard.writeText(pre.textContent);ok=true}catch(e){const z=document.createElement('textarea');z.value=pre.textContent;z.readOnly=true;z.style.cssText='position:fixed;top:0;opacity:0';document.body.append(z);z.select();z.setSelectionRange(0,z.value.length);try{ok=document.execCommand('copy')}catch(e){}z.remove()}
 if(!ok){const r=document.createRange();r.selectNodeContents(pre);const s=getSelection();s.removeAllRanges();s.addRange(r)}
 b.textContent=ok?'Copié':'Sélectionné';b.classList.add('fait');setTimeout(()=>{b.textContent='Copier';b.classList.remove('fait')},1800)})
document.querySelectorAll('input').forEach(i=>{const d=i.closest('details'),m=()=>d&&(d.classList.toggle('ok',i.checked),document.querySelector('.cal [data-l="'+i.dataset.k+'"]').classList.toggle('ok',i.checked));i.checked=garde.get(i.dataset.k)==='1';m();i.onchange=()=>{garde.set(i.dataset.k,i.checked?'1':'0');m()}})
document.querySelectorAll('.cal a').forEach(a=>a.onclick=()=>{document.querySelector(a.hash).open=true})
</script></body></html>'''
(I / "publications.html").write_text(page); print("publications.html", len(page))
# le calendrier seul, à garder sur le téléphone
lignes = "".join(f'<label><input type="checkbox" data-k="l{n}"><span><b>{jour(d)}{"" if n < 4 else ", 18 h"}</b>Leçon {n} : {html.escape(L[n][0].split(" | ")[0])}<small>Lecon-{n:02}.mp4 et Miniature-{n:02}.jpg. Playlist : {PART(n)}</small></span></label>' for n, d in DATES.items())
(I / "calendrier.html").write_text('''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Calendrier de Taallam</title><style>
*{box-sizing:border-box}body{margin:0;background:#0b1615;color:#eef3f0;font:18px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}main{max-width:640px;margin:auto;padding:28px 16px 60px}
h1{font:400 32px/1.2 Georgia,serif;margin:0 0 8px}p{color:#a9bab5;margin:0 0 20px}label{display:flex;gap:14px;padding:14px 0;border-top:1px solid #29403d;cursor:pointer}input{width:24px;height:24px;margin:2px 0 0;accent-color:#dcb96a;flex:none}
b{display:block;color:#dcb96a;font-weight:600}small{display:block;color:#a9bab5;font-size:15px}label:has(:checked) span{opacity:.5;text-decoration:line-through}label:has(:focus-visible){outline:2px solid #dcb96a;outline-offset:2px}
</style></head><body><main><h1>Calendrier de Taallam</h1><p>Coche une leçon quand elle est publiée.</p>''' + lignes + '''</main><script>
document.querySelectorAll('input').forEach(i=>{const k='islam-'+i.dataset.k;try{i.checked=localStorage.getItem(k)==='1'}catch(e){}i.onchange=()=>{try{localStorage.setItem(k,i.checked?'1':'0')}catch(e){}}})
</script></body></html>''')
