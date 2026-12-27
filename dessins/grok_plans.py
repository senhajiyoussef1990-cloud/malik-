"""Plans des épisodes 34 à 41 pour Grok : (image, noir et blanc, titre, jeu, lignes de voix). Les phrases dites viennent de lignes.json, donc elles sont exactes."""
import json
R_ = "/home/user/malik-/"; DOS = {34: "colis", 35: "miroir", 36: "livraison", 37: "salle", 38: "conseiller", 39: "numero", 40: "montre", 41: "rencontre", 42: "pourboire", 43: "roue"}
TITRE = {34: "Le colis bloqué", 35: "L'IA qui te donne toujours raison", 36: "La livraison offerte", 37: "La salle de sport de janvier", 38: "Le faux conseiller bancaire", 39: "Coucou, j'ai changé de numéro", 40: "La montre qui note ton sommeil", 41: "L'appli de rencontre", 42: "Le pourboire sur l'écran", 43: "La roue qui te fait gagner"}
ORDRE = [39, 34, 35, 36, 37, 38, 40, 41]
MUET = " Nobody speaks, all mouths stay closed. No voice."; NARR = " The characters on screen do not speak, their mouths stay closed. Only the off-screen narrator speaks, in French: {%s}"
CHACUN = " Each mouth moves clearly only with its own words."; BOUCHE = " His mouth moves clearly with the words."; ELLE = " Her mouth moves clearly with the words."
FR = "standard French from France, clear pronunciation"
# une voix fixe par personnage, répétée mot pour mot dans chaque consigne : c'est ce qui la garde pareille d'une vidéo à l'autre
VOIX = {"mouton": ("le mouton", f"The SHEEP always has the same voice: a young boy's voice, high, bright, lively and naive, {FR}, medium pace."),
 "renard": ("le renard", f"The FOX always has the same voice: a grown man's voice, medium pitch, warm, smooth, calm and slightly teasing, {FR}, slow pace."),
 "narr": ("le narrateur (hors champ)", f"The NARRATOR always has the same voice, off screen: an old man storyteller, very deep and low male voice, warm and gentle, never a woman and never a young voice, {FR}, slow pace."),
 "facteur34": ("le filou", f"The CROOK has a nasal, honeyed, too polite man's voice, {FR}."), "facteur39": ("le facteur", f"The POSTMAN has an old, hoarse and kind man's voice, {FR}."),
 "cliente": ("la cliente", f"The WOMAN has a lively, cheerful young woman's voice, {FR}."), "grandmere": ("la grand-mère", f"The GRANDMOTHER has a soft, trembling old lady's voice, {FR}."), "petitfils": ("le petit-fils", f"The YOUNG MAN has a bright, joyful young man's voice, {FR}."),
 "roi": ("le roi", f"The KING has a loud, pompous, deep man's voice, {FR}."), "miroir": ("le miroir", f"The MIRROR has a sweet, flattering, slightly echoing voice, {FR}."), "macon": ("le maçon", f"The MASON has a rough, tired, honest man's voice, {FR}."),
 "passeur": ("le passeur", f"The FERRYMAN has a jovial, salesman-like man's voice, {FR}."), "danseuse": ("la danseuse", f"The DANCER has a light, elegant young woman's voice, {FR}."), "professeur": ("le professeur", f"The DANCE TEACHER has a refined, sly man's voice, {FR}."),
 "voleur": ("le voleur", f"The THIEF has a breathless, urgent man's voice, {FR}."), "fermiere": ("la fermière", f"The FARMER WOMAN has an old, strong countrywoman's voice, {FR}."),
 "inspecteur": ("l'inspecteur", f"The INSPECTOR has a cold, dry, severe man's voice, {FR}."), "boulangere": ("la boulangère", f"The BAKER WOMAN has a warm, singing woman's voice, {FR}."),
 "horloger": ("l'horloger", f"The WATCHMAKER has a shy, gentle young man's voice, {FR}."), "marieuse": ("la marieuse", f"The MATCHMAKER has a fast, theatrical older woman's voice, {FR}.")}
def voix(ep, ids):
    """clés des voix entendues dans un plan"""
    Q = {l["id"]: l["who"] for l in json.load(open(f"{R_}{DOS[ep]}/lignes.json"))}; v = ["renard" if i == "fin" else f"facteur{ep}" if Q[i] == "facteur" else Q[i] for i in ids]; return list(dict.fromkeys(v))
# décors partagés, alternés pour que les poses changent d'un épisode à l'autre : (renard, duo après la fable, question, duo des conseils, fin)
SAL = {34: ("gs_ren2", "gs_duo4", "gs_quiz2", "g39_duo2", "gs_fin2"), 35: ("sB3_renard", "g39_duo3", "g39_quiz", "gs_duo4", "g39_fin"), 36: ("gs_ren2", "g39_duo2", "gs_quiz2", "gs_duo4", "gs_fin2"), 37: ("sB3_renard", "gs_duo4", "g39_quiz", "g39_duo2", "g39_fin"), 38: ("gs_ren2", "g39_duo3", "gs_quiz2", "gs_duo4", "gs_fin2"), 40: ("sB3_renard", "g39_duo2", "g39_quiz", "gs_duo4", "g39_fin"), 41: ("gs_ren2", "gs_duo4", "gs_quiz2", "g39_duo2", "gs_fin2"), 42: ("g42_ren", "gs_duo4", "g39_quiz", "g39_duo2", "g39_fin"), 43: ("g43_ren", "g39_duo2", "gs_quiz2", "gs_duo4", "gs_fin2")}
OUV = {34: "While speaking he shakes his phone, then throws up one hand, upset. The fox lowers his newspaper a little more, blinks and raises one eyebrow.",
 35: "While speaking he waves his phone proudly and nods. The fox stops pouring the tea, looks at him and raises one eyebrow.",
 36: "While speaking he shows his striped socks proudly and bounces with joy without lifting his feet. The fox puts his cup down slowly and raises one eyebrow.",
 37: "While speaking he pats his sports bag and raises his fist with energy. The fox slowly closes his book and raises one eyebrow.",
 38: "He keeps the phone near his ear, speaks in panic and waves his free hand. The fox calmly lowers his raised hand and tilts his head.",
 40: "He speaks with a tired voice, yawns a little and shows his watch. The fox lets go of the curtain, turns to him and raises one eyebrow.",
 41: "He sighs with love, then speaks with enthusiasm and scrolls on his phone with his thumb. The fox puts his chess piece down and raises one eyebrow."}
MOU = {34: "He shows the message on his phone, then shrugs and opens his hand as if it were nothing.", 35: "He hugs his phone, then holds it out proudly and closes his eyes with happiness.", 36: "He counts on his fingers, then shakes the striped socks proudly.", 37: "He shows his card, then nods, very sure of himself.", 38: "He taps on his phone with one finger, then nods quickly, anxious.", 40: "He points at his watch, then his shoulders drop and his ears fall.", 41: "He points at his phone, then puts his hand on his heart and smiles."}
FABLE = {34: ([("chapeau", "le filou s'achète une casquette de facteur", "The crook puts the cap on his head, adjusts it in front of the mirror, turns his head left and right and gives himself a sly smile." + NARR % "s03a", "s03a"),
   ("rue", "toutes les portes s'ouvrent", "The crook tips his cap politely in front of one door, then the next one. The villagers smile, nod and hold out a coin." + NARR % "s04a", "s04a"),
   ("porte", "il promet un paquet", "The crook knocks three times in the air with his free hand and says in French, very friendly: {s05a}" + BOUCHE + " The woman listens with her mouth closed, full of hope.", "s05a"),
   ("rue", "la même chose à chaque maison", "The crook walks past the second house, points at his empty bag and nods. A villager waits impatiently at the door and holds out a coin." + NARR % "s06a", "s06a"),
   ("porte", "elle donne un sou", "The woman says in French, happy: {s07a}" + ELLE + " She puts one coin in the crook's hand. The crook smiles with his mouth closed.", "s07a"),
   ("porte", "il demande aussi la clé", "The crook closes his fingers on a coin and says in French, very polite: {s07b}" + BOUCHE + " Then he holds out his hand again. The woman listens with her mouth closed and nods.", "s07b")],
  [("garde", "le même filou, avec une autre casquette", "The crook knocks on the door frame, stands very straight and salutes. The woman is surprised." + NARR % "s11a", "s11a"),
   ("garde", "confiez-moi vos économies", "The crook says in French, very alarmed: {s12a}" + BOUCHE + " He waves one hand, then holds it out. The woman listens with her mouth closed, frightened.", "s12a"),
   ("ecran", "aujourd'hui, la porte, c'est ton téléphone", "The crook steps out of the giant phone screen, shows his small parcel, looks around and smiles slyly. The light of the screen flickers softly." + NARR % "s13a", "s13a"),
   ("ecran", "le message part à des milliers de gens", "The crook leans out of the giant phone screen and waves his small parcel at someone, then at someone else, smiling slyly. Windows light up one by one in the city behind him." + NARR % "s13b", "s13b"),
   ("banque", "le faux conseiller de la banque", "The crook nods politely with the phone at his ear, then covers the phone with one hand and gives the viewer a sly smile." + NARR % "s14a", "s14a")]),
 35: ([("miroir", "le roi admire son miroir", "The king turns left and right in front of the mirror, strokes his moustache and laughs silently with his mouth closed. The face in the mirror nods again and again with admiration." + NARR % "s03a", "s03a"),
   ("miroir", "le miroir dit toujours oui", "First the king asks the mirror in French: {s04a} Then the face in the mirror answers in French, with great admiration: {s05a}" + CHACUN, "s04a s05a"),
   ("miroir", "le roi revient tous les jours", "The king bows to the mirror, takes a new proud pose, then another one, delighted. The face in the mirror nods faster and faster." + NARR % "s06a", "s06a"),
   ("macon", "le roi chasse le maçon", "First the mason says in French, worried: {s07a} Then the king points at the exit and answers in French, angry: {s07b}" + CHACUN, "s07a s07b")],
  [("pont", "le pont s'écroule", "The king walks two steps on the bridge. The crack grows, the middle of the bridge gives way and the king falls into the shallow river with a big funny splash, then sits in the water, unhurt and surprised." + NARR % "s11a", "s11a"),
   ("trempe", "le miroir flatte encore", "First the soaked king shouts in French at the mirror: {s12a} Then the face in the mirror answers in French, delighted: {s12b}" + CHACUN, "s12a s12b"),
   ("poche", "le miroir tient dans ta poche", "The young man taps on his phone. The small face on the screen nods again and again and smiles. The young man smiles, flattered." + NARR % "s13a", "s13a"),
   ("foule", "plus sûrs d'avoir raison", "The two young people look at their own phone, nod, very sure of themselves, then turn their backs on each other a little more. The small faces on the screens nod." + NARR % "s13b", "s13b"),
   ("foule", "moins prêts à s'excuser", "The two young people glance at each other over their shoulder, look away at once, very offended, and cross their arms tighter. The small faces on the screens smile." + NARR % "s14a", "s14a")]),
 36: ([("fleuve", "la traversée coûte un sou", "The woman puts one coin in the ferryman's hand. He tips his straw hat and shows her the boat." + NARR % "s03a", "s03a"),
   ("panneau", "le panneau du passeur", "The ferryman hits the top of the sign twice with his hammer, steps back, looks at it and smiles slyly. The river moves softly." + NARR % "s04a", "s04a"),
   ("vente", "trois fromages, s'il vous plaît", "The ferryman says in French, very friendly: {s05a}" + BOUCHE + " He shows his boat, then his cheeses. The woman listens with her mouth closed, tempted.", "s05a"),
   ("vente", "elle en prend trois", "The woman claps her hands and says in French, delighted: {s06a}" + ELLE + " The ferryman smiles with his mouth closed and pushes three cheeses toward her.", "s06a"),
   ("ravie", "elle est ravie", "The boat moves softly on the water. The woman hugs her cheeses, delighted. Behind her the ferryman pushes his pole and winks at the viewer." + NARR % "s07a", "s07a")],
  [("file", "tout le monde achète trois fromages", "The villagers move forward happily with their cheeses. The ferryman rubs his hands and nods." + NARR % "s11a", "s11a"),
   ("panneau", "maintenant, cinq fromages", "The ferryman points at his sign and announces in French with a big smile: {s12a}" + BOUCHE, "s12a"),
   ("barre", "la petite barre", "The young man looks at the progress bar, hesitates, scratches his head, then clicks. The bar grows a little more." + NARR % "s13a", "s13a"),
   ("barre", "trois personnes sur quatre", "The young man clicks once more, the bar becomes completely full, he raises both arms, happy, then looks at all the parcels around him and scratches his head." + NARR % "s13b", "s13b"),
   ("placard", "les fromages s'entassent", "Two more round cheeses roll out of the cupboard. The woman tries to close the door with her shoulder." + NARR % "s14a", "s14a")]),
 37: ([("salle", "une salle de danse, dix places", "The dance teacher bows and opens his arms. The young woman turns once on herself, delighted. The gramophone record turns." + NARR % "s03a", "s03a"),
   ("vente", "cent abonnements vendus", "The teacher hands out one card after another. The villagers take them, raise them proudly and leave happy. Snow falls behind the door." + NARR % "s04a", "s04a"),
   ("calcul", "vous n'avez que dix places", "First the young woman says in French, worried: {s05a} Then the teacher answers in French, calm and sly: {s06a}" + CHACUN, "s05a s06a"),
   ("vide", "en février, la salle est vide", "The teacher puts one coin on top of the pile, leans back on his chair and smiles, very satisfied. The empty room is still." + NARR % "s07a", "s07a")],
  [("retour", "ils reviennent tous en même temps", "The joyful crowd pushes into the small room, more and more people squeeze in. The teacher is pushed against the wall." + NARR % "s11a", "s11a"),
   ("retour", "pitié !", "The squeezed teacher raises both hands and shouts in French, panicked: {s12a} Only his mouth moves with the words. The crowd keeps pushing happily.", "s12a"),
   ("tapis", "aujourd'hui, on court", "The young man runs on his treadmill with a regular, energetic step. The other treadmills stay empty." + NARR % "s13a", "s13a"),
   ("canape", "ils avaient surestimé leur motivation", "The young man takes some popcorn, looks at his sports bag, feels guilty and pulls the blanket up to his nose. Coins fly out of the wallet one by one toward the window." + NARR % "s13b", "s13b"),
   ("canape", "leur motivation", "The young man looks at his sports bag, reaches out one hand toward it, gives up and lies down again with a silent sigh." + NARR % "s14a", "s14a")]),
 38: ([("ferme", "l'or dans le coffre", "The farmer woman puts one last coin in the chest, closes the lid and pats it. Outside the window the watchman's lantern passes slowly from left to right." + NARR % "s03a", "s03a"),
   ("porte", "on tambourine à la porte", "The man raises his lantern, looks behind him, alarmed, and catches his breath. The woman opens her eyes wide." + NARR % "s04a", "s04a"),
   ("porte", "donnez-moi votre coffre", "The man says in French, very urgently: {s05a}" + BOUCHE + " He points behind him, then holds out his hand. The woman listens with her mouth closed, frightened.", "s05a"),
   ("coffre", "elle donne tout", "The woman says in French, panicked: {s06a}" + ELLE + " She puts the chest in the man's arms. The man keeps his mouth closed.", "s06a"),
   ("fuite", "il disparaît dans la nuit", "The man runs away on tiptoe along the road with the chest under his arm, looks back once with a sly smile and disappears into the dark." + NARR % "s07a", "s07a")],
  [("close", "cette fois, elle ne l'ouvre pas", "Somebody knocks, the door shakes a little. The woman puts her ear against the door, thinks and shakes her head." + NARR % "s11a", "s11a"),
   ("close", "je vais demander au vrai veilleur", "The woman says in French through the closed door, loud and determined: {s12a}" + ELLE + " She raises one finger.", "s12a"),
   ("tel", "aujourd'hui, il téléphone", "The man adjusts his headset, taps on his smartphone and smiles slyly." + NARR % "s13a", "s13a"),
   ("tel", "516 millions d'euros", "The man leans toward the viewer, pretends to be very serious and worried, nods politely, then smiles slyly again." + NARR % "s13b", "s13b"),
   ("tel", "un faux conseiller bancaire", "The man straightens his collar, puts one hand on his heart like a very honest adviser, then rubs his hands with a sly smile." + NARR % "s14a", "s14a")]),
 40: ([("chante", "elle se lève en chantant", "The baker woman sings happily without words, sways gently and puts her tray of bread on the table. Light flour floats in the air. The off-screen narrator speaks at the same time, in French: {s03a}", "s03a"),
   ("lit", "un inspecteur note son sommeil", "The baker woman breathes calmly and turns over in her sleep. The inspector leans forward, looks at her through his monocle and writes in his notebook." + NARR % "s04a", "s04a"),
   ("note", "quatre sur dix", "First the inspector says in French, very severe: {s05a} Then the baker woman answers in French, worried, one hand on her forehead: {s06a}" + CHACUN, "s05a s06a"),
   ("insomnie", "elle a peur de sa note", "The baker woman lies awake, looks at the clock, then pulls the blanket higher. Her eyes stay wide open." + NARR % "s07a", "s07a")],
  [("carnet", "les notes étaient écrites d'avance", "The baker woman turns two pages of the notebook, opens her eyes wide and becomes furious. The inspector looks away, embarrassed." + NARR % "s11a", "s11a"),
   ("carnet", "rendez-moi mes chansons", "The baker woman points at the door and says in French, furious: {s12a}" + ELLE + " The inspector steps back with his mouth closed, embarrassed.", "s12a"),
   ("poignet", "l'inspecteur est à ton poignet", "Inside the watch the tiny inspector writes in his notebook, looks up severely at the viewer and shakes his head." + NARR % "s13a", "s13a"),
   ("labo", "l'expérience d'Oxford", "The young man looks at his watch and yawns. The scientist writes on her clipboard and nods." + NARR % "s13b", "s13b"),
   ("labo", "la note était inventée", "The young man looks at his watch, his shoulders drop and he feels weak. The scientist watches him, surprised, and raises her eyebrows." + NARR % "s14a", "s14a")]),
 41: ([("marieuse", "un sou par rendez-vous", "The matchmaker presents the two shy people to each other with a big gesture. They greet each other shyly. She receives one coin in her hand and closes her fingers on it." + NARR % "s03a", "s03a"),
   ("bureau", "l'horloger demande de l'aide", "The shy watchmaker bows, adjusts his glasses and joins his hands. The matchmaker looks at him from head to toe and nods with interest." + NARR % "s04a", "s04a"),
   ("bureau", "j'en ai cent", "First the watchmaker asks in French, shy: {s05a} Then the matchmaker pats her big notebook and answers in French, enthusiastic: {s06a}" + CHACUN, "s05a s06a"),
   ("carnet", "elle garde la bonne pour la fin", "The matchmaker looks at the portrait, looks around, puts one finger on her lips and slowly closes the notebook with a sly smile." + NARR % "s07a", "s07a")],
  [("banc", "au soixantième rendez-vous", "The young woman plays the violin softly. The tired watchmaker sighs, then hears her and slowly turns his head toward her. Leaves fall gently." + NARR % "s11a", "s11a"),
   ("banc", "vous jouez depuis longtemps ?", "The watchmaker looks at the young woman and says in French, moved: {s12a}" + BOUCHE + " She stops playing, looks at him and smiles with her mouth closed. Leaves fall gently.", "s12a"),
   ("tel", "le carnet tient dans un téléphone", "The young man moves his thumb on the phone. On the screen the tiny matchmaker turns the pages of her notebook and invites him to look again." + NARR % "s13a", "s13a"),
   ("fatigue", "51 minutes par jour", "The two young people scroll with their thumbs, yawn one after the other and sink a little deeper into the sofa, without seeing each other." + NARR % "s13b", "s13b"),
   ("fatigue", "épuisés par ces applis", "The two young people rub their tired eyes, let their phones fall slowly on their knees and stare in front of them, exhausted." + NARR % "s14a", "s14a")])}
# épisodes animés ici, sans Grok : seulement l'image, le titre et les répliques de chaque plan
OUV.update({42: "", 43: ""}); MOU.update({42: "", 43: ""}); _F = lambda *p: [(n, t, "", l) for n, t, l in p]
FABLE[42] = (_F(("boite", "la petite boîte sur le comptoir", "s03a"), ("ardoise", "l'ardoise à la place de la boîte", "s04a"), ("ardoise", "une, deux ou trois pièces ?", "s05a s06a"), ("file", "toute la file regarde", "s07a")),
             _F(("zero", "la petite fille écrit un zéro", "s11a"), ("zero", "merci pour la soupe !", "s12a"), ("terminal", "l'ardoise est un terminal", "s13a"), ("cafe", "les pourboires ont doublé", "s13b"), ("addition", "le service est déjà compris", "s14a")))
FABLE[43] = (_F(("etal", "personne ne s'arrête", "s03a"), ("roue", "un tour gratuit pour tout le monde", "s04a"), ("roue", "j'ai gagné !", "s05a s06a"), ("dame", "on ne laisse pas passer un coup de chance", "s07a")),
             _F(("gamin", "derrière la roue", "s11a"), ("gamin", "tout le monde a gagné !", "s12a"), ("ecran", "la roue sur les sites de vente", "s13a"), ("compteur", "ton adresse contre un tour", "s13b"), ("compteur", "le cadeau, c'est ton adresse", "s14a")))
def plans(ep):
    L = json.load(open(f"{R_}{DOS[ep]}/lignes.json")); X = {l["id"]: '"' + l["text"].replace("’", "'") + '"' for l in L}; ren, d1, qz, d2, fin = SAL[ep]; g = lambda n: f"g{ep}_{n}"
    a, b = FABLE[ep]; f = lambda t: t.format(**X); deux = lambda i, j, p="worried", q="calm and kind", s="": f"First the sheep asks in French, {p}: {X[i]} Then the fox answers in French, {q}: {X[j]}" + CHACUN + s
    P = [(g("ouv"), 0, "le mouton annonce sa nouvelle", f"The young sheep with the cap speaks to the fox in French: {X['s01a']}" + BOUCHE + " " + OUV[ep] + " The fox keeps his mouth closed.", "s01a"),
         (ren, 0, "le renard doute", f"The fox looks at someone outside the picture. He listens, slowly raises one eyebrow, tilts his head and says in French, calm and teasing: {X['s01b']}" + BOUCHE + " Then he closes his mouth in a clever half-smile and blinks.", "s01b"),
         (g("mou"), 0, "le mouton insiste", f"The young sheep is naive and very sure of himself. He speaks to someone outside the picture and says in French: {X['s02a']}" + BOUCHE + " " + MOU[ep] + " His ears bounce softly.", "s02a"),
         ("g39_telec", 0, "le renard prend la télécommande", f"The fox says in French, calm and teasing: {X['s02b']}" + BOUCHE + " At the end he points the remote control toward the right and presses it with his thumb, with a clever half-smile.", "s02b")]
    P += [(g(n), 1, t, f(j), l) for n, t, j, l in a] + [(d1, 0, "le mouton comprend", deux("s08a", "s08b", "shocked", "calm", " The sheep's ears drop."), "s08a s08b"),
         (qz, 0, "la question du renard", f"The fox looks at the viewer and asks in French, teasing: {X['s09a']}" + BOUCHE + " He raises one eyebrow and waits for the answer.", "s09a"),
         (qz, 0, "la réponse du renard", f"The fox looks at the viewer and explains in French: {X['s10a']}" + BOUCHE + " He nods and opens one hand while explaining, then lowers it slowly.", "s10a")]
    P += [(g(n), 1, t, f(j), l) for n, t, j, l in b] + [(d2, 0, "le mouton a compris le piège", f"First the sheep says in French, surprised: {X['s15a']} Then the fox answers in French, calm and kind: {X['s15b']}" + CHACUN, "s15a s15b"),
         *([(d2, 0, "le premier conseil", deux("s16a", "s16b", "curious", "calm and kind", " The fox raises one finger while explaining."), "s16a s16b")] if ep != 34 else [(d2, 0, "et si j'attends vraiment un colis ?", f"The sheep asks in French, curious: {X['s16a']}" + BOUCHE + " The fox listens with his mouth closed and nods.", "s16a"), (d2, 0, "le premier conseil", f"The fox raises one finger and explains in French, calm and kind: {X['s16b']}" + BOUCHE + " The sheep listens with his mouth closed and nods.", "s16b")]),
         (d2, 0, "le deuxième conseil", f"The fox explains in French, serious and kind: {X['s17a']}" + BOUCHE + " He counts on his fingers. The sheep listens with his mouth closed and nods.", "s17a"),
         (d2, 0, "la dernière question", deux("s17b", "s17c", "a little worried", "with a warm smile", " The sheep smiles, relieved."), "s17b s17c"),
         (fin, 0, "le renard seul parle au public", f"The fox is alone. He looks at the viewer and says in French: {X['s18a']}" + BOUCHE + " He opens his hand toward the viewer.", "s18a")]
    if ep == 34: P.append((fin, 0, "la phrase de fin, renard debout", 'The fox is alone. He looks at the viewer and says in French, calm and clever: "Arrête de suivre les moutons. Suis le renard… et pense par toi-même !"' + BOUCHE + " At the end he taps his temple with one finger, gives a small wink, then lowers his hand and keeps smiling at the viewer.", "fin"))      # tournée une fois, reprise dans 36, 38 et 41
    return P
def ordres(ep):
    """plans d'un épisode : consignes envoyées à Grok si elles existent, sinon le découpage ci-dessus (42 et suivants, animés ici)"""
    L = {o["plan"]: o for o in json.load(open(R_ + "Grok/ordres.json")) if o["episode"] == ep}
    return L or {i: dict(episode=ep, plan=i, image=f"images/{im}.png", voix=l.split(), consigne="Black and white" if nb else "") for i, (im, nb, _, _, l) in enumerate(plans(ep), 1)}
def emprunts(ep):
    """plans tournés une seule fois et repris dans les autres épisodes : la télé qui s'allume (39, plan 5), la phrase de fin (39 assis, 34 debout)"""
    return {} if ep == 39 else {90: (39, 5)} if ep == 34 else {90: (39, 5), 91: (34, 25) if SAL[ep][4] == "gs_fin2" else (39, 22)}
