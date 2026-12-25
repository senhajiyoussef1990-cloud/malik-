"""Plans des épisodes 34 à 41 pour Grok : (image, noir et blanc, titre, jeu, lignes de voix). Les phrases dites viennent de lignes.json, donc elles sont exactes."""
import json
R_ = "/home/user/malik-/"; DOS = {34: "colis", 35: "miroir", 36: "livraison", 37: "salle", 38: "conseiller", 39: "numero", 40: "montre", 41: "rencontre"}
TITRE = {34: "Le colis bloqué", 35: "L'IA qui te donne toujours raison", 36: "La livraison offerte", 37: "La salle de sport de janvier", 38: "Le faux conseiller bancaire", 39: "Coucou, j'ai changé de numéro", 40: "La montre qui note ton sommeil", 41: "L'appli de rencontre"}
ORDRE = [39, 34, 35, 36, 37, 38, 40, 41]
MUET = " Nobody speaks, all mouths stay closed. No voice."; CHACUN = " Each mouth moves clearly only with its own words."; BOUCHE = " His mouth moves clearly with the words."; ELLE = " Her mouth moves clearly with the words."
# décors partagés, alternés pour que les poses changent d'un épisode à l'autre : (renard, duo après la fable, question, duo des conseils, fin)
SAL = {34: ("gs_ren2", "gs_duo4", "gs_quiz2", "g39_duo2", "gs_fin2"), 35: ("sB3_renard", "g39_duo3", "g39_quiz", "gs_duo4", "g39_fin"), 36: ("gs_ren2", "g39_duo2", "gs_quiz2", "gs_duo4", "gs_fin2"), 37: ("sB3_renard", "gs_duo4", "g39_quiz", "g39_duo2", "g39_fin"), 38: ("gs_ren2", "g39_duo3", "gs_quiz2", "gs_duo4", "gs_fin2"), 40: ("sB3_renard", "g39_duo2", "g39_quiz", "gs_duo4", "g39_fin"), 41: ("gs_ren2", "gs_duo4", "gs_quiz2", "g39_duo2", "gs_fin2")}
OUV = {34: "While speaking he shakes his phone, then throws up one hand, upset. The fox lowers his newspaper a little more, blinks and raises one eyebrow.",
 35: "While speaking he waves his phone proudly and nods. The fox stops pouring the tea, looks at him and raises one eyebrow.",
 36: "While speaking he shows his striped socks proudly and bounces with joy without lifting his feet. The fox puts his cup down slowly and raises one eyebrow.",
 37: "While speaking he pats his sports bag and raises his fist with energy. The fox slowly closes his book and raises one eyebrow.",
 38: "He keeps the phone near his ear, speaks in panic and waves his free hand. The fox calmly lowers his raised hand and tilts his head.",
 40: "He speaks with a tired voice, yawns a little and shows his watch. The fox lets go of the curtain, turns to him and raises one eyebrow.",
 41: "He sighs with love, then speaks with enthusiasm and scrolls on his phone with his thumb. The fox puts his chess piece down and raises one eyebrow."}
MOU = {34: "He shows the message on his phone, then shrugs and opens his hand as if it were nothing.", 35: "He hugs his phone, then holds it out proudly and closes his eyes with happiness.", 36: "He counts on his fingers, then shakes the striped socks proudly.", 37: "He shows his card, then nods, very sure of himself.", 38: "He taps on his phone with one finger, then nods quickly, anxious.", 40: "He points at his watch, then his shoulders drop and his ears fall.", 41: "He points at his phone, then puts his hand on his heart and smiles."}
FABLE = {34: ([("chapeau", "le filou s'achète une casquette de facteur", "The crook puts the cap on his head, adjusts it in front of the mirror, turns his head left and right and gives himself a sly smile." + MUET, "s03a"),
   ("rue", "toutes les portes s'ouvrent", "The crook tips his cap politely in front of one door, then the next one. The villagers smile, nod and hold out a coin." + MUET, "s04a s06a"),
   ("porte", "il promet un paquet", "The crook knocks three times in the air with his free hand and says in French, very friendly: {s05a}" + BOUCHE + " The woman listens with her mouth closed, full of hope.", "s05a"),
   ("porte", "elle donne un sou, puis la clé", "First the woman says in French, happy: {s07a} and gives a coin. Then the crook answers in French, very polite: {s07b} and holds out his hand." + CHACUN, "s07a s07b")],
  [("garde", "le même filou, avec une autre casquette", "First the crook knocks on the door frame and salutes, silent, for three seconds. Then he says in French, very alarmed: {s12a}" + BOUCHE + " The woman listens with her mouth closed, frightened.", "s11a s12a"),
   ("ecran", "aujourd'hui, la porte, c'est ton téléphone", "The crook steps out of the giant phone screen, shows his small parcel, looks around and smiles slyly. The light of the screen flickers softly." + MUET, "s13a s13b"),
   ("banque", "le faux conseiller de la banque", "The crook nods politely with the phone at his ear, then covers the phone with one hand and gives the viewer a sly smile." + MUET, "s14a")]),
 35: ([("miroir", "le roi admire son miroir", "The king turns left and right in front of the mirror, strokes his moustache and laughs silently with his mouth closed. The face in the mirror nods again and again with admiration." + MUET, "s03a s06a"),
   ("miroir", "le miroir dit toujours oui", "First the king asks the mirror in French: {s04a} Then the face in the mirror answers in French, with great admiration: {s05a}" + CHACUN, "s04a s05a"),
   ("macon", "le roi chasse le maçon", "First the mason says in French, worried: {s07a} Then the king points at the exit and answers in French, angry: {s07b}" + CHACUN, "s07a s07b")],
  [("pont", "le pont s'écroule", "The king walks two steps on the bridge. The crack grows, the middle of the bridge gives way and the king falls into the shallow river with a big funny splash, then sits in the water, unhurt and surprised." + MUET, "s11a"),
   ("trempe", "le miroir flatte encore", "First the soaked king shouts in French at the mirror: {s12a} Then the face in the mirror answers in French, delighted: {s12b}" + CHACUN, "s12a s12b"),
   ("poche", "le miroir tient dans ta poche", "The young man taps on his phone. The small face on the screen nods again and again and smiles. The young man smiles, flattered." + MUET, "s13a"),
   ("foule", "plus sûrs d'avoir raison", "The two young people look at their own phone, nod, very sure of themselves, then turn their backs on each other a little more. The small faces on the screens nod." + MUET, "s13b s14a")]),
 36: ([("fleuve", "la traversée coûte un sou", "The woman puts one coin in the ferryman's hand. He tips his straw hat and shows her the boat." + MUET, "s03a"),
   ("panneau", "le panneau du passeur", "The ferryman hits the top of the sign twice with his hammer, steps back, looks at it and smiles slyly. The river moves softly." + MUET, "s04a"),
   ("vente", "trois fromages, s'il vous plaît", "First the ferryman says in French, very friendly: {s05a} Then the woman claps her hands and answers in French, delighted: {s06a}" + CHACUN, "s05a s06a"),
   ("ravie", "elle est ravie", "The boat moves softly on the water. The woman hugs her cheeses, delighted. Behind her the ferryman pushes his pole and winks at the viewer." + MUET, "s07a")],
  [("file", "tout le monde achète trois fromages", "The villagers move forward happily with their cheeses. The ferryman rubs his hands and nods." + MUET, "s11a"),
   ("panneau", "maintenant, cinq fromages", "The ferryman points at his sign and announces in French with a big smile: {s12a}" + BOUCHE, "s12a"),
   ("barre", "la petite barre", "The young man looks at the progress bar, hesitates, scratches his head, then clicks. The bar grows a little more. He smiles." + MUET, "s13a s13b"),
   ("placard", "les fromages s'entassent", "Two more round cheeses roll out of the cupboard. The woman tries to close the door with her shoulder." + MUET, "s14a")]),
 37: ([("salle", "une salle de danse, dix places", "The dance teacher bows and opens his arms. The young woman turns once on herself, delighted. The gramophone record turns." + MUET, "s03a"),
   ("vente", "cent abonnements vendus", "The teacher hands out one card after another. The villagers take them, raise them proudly and leave happy. Snow falls behind the door." + MUET, "s04a"),
   ("calcul", "vous n'avez que dix places", "First the young woman says in French, worried: {s05a} Then the teacher answers in French, calm and sly: {s06a}" + CHACUN, "s05a s06a"),
   ("vide", "en février, la salle est vide", "The teacher puts one coin on top of the pile, leans back on his chair and smiles, very satisfied. The empty room is still." + MUET, "s07a")],
  [("retour", "ils reviennent tous en même temps", "First the joyful crowd pushes into the room for four seconds. Then the squeezed teacher shouts in French, panicked: {s12a} Only the teacher's mouth moves with the words.", "s11a s12a"),
   ("tapis", "aujourd'hui, on court", "The young man runs on his treadmill with a regular, energetic step. The other treadmills stay empty." + MUET, "s13a"),
   ("canape", "ils avaient surestimé leur motivation", "The young man takes some popcorn, looks at his sports bag, feels guilty and pulls the blanket up to his nose. Coins fly out of the wallet one by one toward the window." + MUET, "s13b s14a")]),
 38: ([("ferme", "l'or dans le coffre", "The farmer woman puts one last coin in the chest, closes the lid and pats it. Outside the window the watchman's lantern passes slowly from left to right." + MUET, "s03a"),
   ("porte", "on tambourine à la porte", "The man raises his lantern, looks behind him, alarmed, and catches his breath. The woman opens her eyes wide." + MUET, "s04a"),
   ("porte", "donnez-moi votre coffre", "The man says in French, very urgently: {s05a}" + BOUCHE + " He points behind him, then holds out his hand. The woman listens with her mouth closed, frightened.", "s05a"),
   ("coffre", "elle donne tout", "The woman says in French, panicked: {s06a}" + ELLE + " She puts the chest in the man's arms. The man keeps his mouth closed.", "s06a"),
   ("fuite", "il disparaît dans la nuit", "The man runs away on tiptoe along the road with the chest under his arm, looks back once with a sly smile and disappears into the dark." + MUET, "s07a")],
  [("close", "cette fois, elle ne l'ouvre pas", "First somebody knocks, the door shakes a little and the woman listens, silent, for five seconds. Then she says in French, loud and determined: {s12a}" + ELLE, "s11a s12a"),
   ("tel", "aujourd'hui, il téléphone", "The man adjusts his headset, taps on his smartphone and smiles slyly." + MUET, "s13a s14a"),
   ("tel", "516 millions d'euros", "The man leans toward the viewer, pretends to be very serious and worried, nods politely, then smiles slyly again." + MUET, "s13b")]),
 40: ([("chante", "elle se lève en chantant", "The baker woman sings happily without words, sways gently and puts her tray of bread on the table. Light flour floats in the air. No music.", "s03a"),
   ("lit", "un inspecteur note son sommeil", "The baker woman breathes calmly and turns over in her sleep. The inspector leans forward, looks at her through his monocle and writes in his notebook." + MUET, "s04a"),
   ("note", "quatre sur dix", "First the inspector says in French, very severe: {s05a} Then the baker woman answers in French, worried, one hand on her forehead: {s06a}" + CHACUN, "s05a s06a"),
   ("insomnie", "elle a peur de sa note", "The baker woman lies awake, looks at the clock, then pulls the blanket higher. Her eyes stay wide open." + MUET, "s07a")],
  [("carnet", "les notes étaient écrites d'avance", "First the baker woman turns two pages of the notebook, silent, and becomes furious, for four seconds. Then she says in French, pointing at the door: {s12a} Only her mouth moves with the words. The inspector steps back, embarrassed.", "s11a s12a"),
   ("poignet", "l'inspecteur est à ton poignet", "Inside the watch the tiny inspector writes in his notebook, looks up severely at the viewer and shakes his head." + MUET, "s13a"),
   ("labo", "l'expérience d'Oxford", "The young man looks at his watch and yawns. The scientist writes on her clipboard and nods." + MUET, "s13b"),
   ("labo", "la note était inventée", "The young man looks at his watch, his shoulders drop and he feels weak. The scientist watches him, surprised, and raises her eyebrows." + MUET, "s14a")]),
 41: ([("marieuse", "un sou par rendez-vous", "The matchmaker presents the two shy people to each other with a big gesture. They greet each other shyly. She receives one coin in her hand and closes her fingers on it." + MUET, "s03a"),
   ("bureau", "l'horloger demande de l'aide", "The shy watchmaker bows, adjusts his glasses and joins his hands. The matchmaker looks at him from head to toe and nods with interest." + MUET, "s04a"),
   ("bureau", "j'en ai cent", "First the watchmaker asks in French, shy: {s05a} Then the matchmaker pats her big notebook and answers in French, enthusiastic: {s06a}" + CHACUN, "s05a s06a"),
   ("carnet", "elle garde la bonne pour la fin", "The matchmaker looks at the portrait, looks around, puts one finger on her lips and slowly closes the notebook with a sly smile." + MUET, "s07a")],
  [("banc", "au soixantième rendez-vous", "First the young woman plays the violin softly and the tired watchmaker sighs, then hears her and slowly turns his head toward her, for six seconds. Then he says in French, moved: {s12a} Only his mouth moves with the words. Leaves fall gently.", "s11a s12a"),
   ("tel", "le carnet tient dans un téléphone", "The young man moves his thumb on the phone. On the screen the tiny matchmaker turns the pages of her notebook and invites him to look again." + MUET, "s13a"),
   ("fatigue", "51 minutes par jour", "The two young people scroll with their thumbs, yawn one after the other and sink a little deeper into the sofa, without seeing each other." + MUET, "s13b s14a")])}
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
         (d2, 0, "le premier conseil", deux("s16a", "s16b", "curious", "calm and kind", " The fox raises one finger while explaining."), "s16a s16b"),
         (d2, 0, "le deuxième conseil", f"The fox explains in French, serious and kind: {X['s17a']}" + BOUCHE + " He counts on his fingers. The sheep listens with his mouth closed and nods.", "s17a"),
         (d2, 0, "la dernière question", deux("s17b", "s17c", "a little worried", "with a warm smile", " The sheep smiles, relieved."), "s17b s17c"),
         (fin, 0, "le renard seul parle au public", f"The fox is alone. He looks at the viewer and says in French: {X['s18a']}" + BOUCHE + " He opens his hand toward the viewer.", "s18a")]
    return P
