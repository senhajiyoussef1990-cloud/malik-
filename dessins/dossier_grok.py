"""Dossier d'échange avec Grok : images de référence, images de départ, ordres à suivre, place des vidéos. À relancer quand de nouveaux dessins sont prêts ou quand des vidéos arrivent.
usage : /root/venvs/img/bin/python dossier_grok.py [dossier de sortie, par défaut ../Grok]"""
import sys, os, json, hashlib
SOR_ = sys.argv[1] if len(sys.argv) > 1 else None
import cv2
import grok_plans as GP
ICI = os.path.dirname(os.path.abspath(__file__)); SOR = SOR_ or os.path.dirname(ICI) + "/Grok"
C = "2D hand-drawn cartoon animation, same drawing style, same characters, same clothes, same room as the image. Fixed camera, one continuous shot, no cut, no zoom."
N = "Black and white 1930s cartoon animation, strictly black, white and grey, same drawing style, same characters, same clothes, same place as the image. Fixed camera, one continuous shot, no cut, no zoom."
F = "Smooth, expressive cartoon acting. Feet stay on the floor and every leg stays joined to its shoe. Hands keep a normal shape with five fingers. When a hand points, only the index finger is raised and the little finger stays folded. The fox and the sheep never show a tail, and the fox has bare wrists with no watch. No background music, only the voice and light natural sounds. No text on screen, no new character."
MUET = GP.MUET
T39 = {l["id"]: l["text"].replace("’", "'") for l in json.load(open(f"{GP.R_}{GP.DOS[39]}/lignes.json"))}
NARR39 = lambda *k: GP.NARR.replace("{%s}", '"' + " ".join(T39[i] for i in k) + '"')
P = [ # numéro, image, durée, noir et blanc, titre, jeu
 (1, "sA_duo", 6, 0, "le mouton annonce que son frère a changé de numéro", "The young sheep with the cap is worried and speaks to the fox in French: \"Mon frère a changé de numéro ! Il a un gros problème, je dois lui envoyer de l'argent !\" His mouth moves clearly with the words. While speaking he shows his phone, then raises his free hand in alarm, and his ears bounce softly. The fox stays seated in the armchair with his mouth closed. He listens calmly, blinks, tilts his head slightly and slowly raises one eyebrow."),
 (2, "sB3_renard", 6, 0, "le renard doute", "The fox looks at someone on the right, outside the picture. He listens, slowly raises one eyebrow, tilts his head and says in French, calm and teasing: \"Ah, tu crois que c'est ton frère ?\" His mouth moves clearly with the words. Then he closes his mouth in a clever half-smile and blinks."),
 (3, "sC_mouton", 8, 0, "le mouton montre le message", "The young sheep is naive and enthusiastic. He speaks to someone on the left, outside the picture, and says in French: \"Bien sûr ! Il m'a écrit : coucou, mon téléphone est cassé, voici mon nouveau numéro !\" His mouth moves clearly with the words. He nods, points at his phone with his free hand, then smiles proudly. His ears bounce softly."),
 (4, "g39_telec", 6, 0, "le renard prend la télécommande", "The fox says in French, calm and teasing: \"Et il a signé de son prénom ? Non ? Allons voir.\" His mouth moves clearly with the words. At the end he points the remote control toward the right and presses it with his thumb, with a clever half-smile."),
 (5, "g39_dos", 6, 0, "la télé s'allume", "The fox and the sheep are seen from behind and look at the television. The fox presses the remote control, the empty grey television screen flickers softly and becomes brighter. The sheep leans forward with curiosity, his ears bounce softly. The screen stays empty." + MUET),
 (6, "g39_lettre", 6, 1, "la grand-mère reçoit une lettre", "The postman tips his cap politely. The grandmother opens her letter with joy, reads it, then her smile fades and she becomes worried." + NARR39("s03a")),
 (7, "g39_voleur", 6, 1, "le voleur écrit la fausse lettre", "The crook writes with his feather pen, stops, looks around suspiciously, then smiles slyly and goes on writing. The candle flame moves softly." + NARR39("s04a")),
 (8, "g39_bourse", 10, 1, "la grand-mère donne l'argent au facteur", "First the worried grandmother says in French: \"Mon pauvre petit ! Vite, facteur, portez-lui cet argent !\" and puts the purse in the postman's hand. Then the postman, puzzled, scratches his head and answers in French: \"Bien, madame ! Mais… lequel de vos petits-fils ?\" Each mouth moves clearly only with its own words."),
 (9, "g39_doute", 6, 1, "la lettre n'a pas de prénom", "The grandmother slides the magnifying glass slowly along the letter, close to the table, finds nothing, looks up with wide eyes and slowly shakes her head, very worried. The magnifying glass always stays in her hand, never on her face." + NARR39("s07a")),
 (10, "g39_duo2", 8, 0, "et le vrai petit-fils ?", "First the seated sheep asks in French, worried: \"Mais… et le vrai petit-fils ?\" Then the standing fox answers in French, calm: \"Il n'a jamais déménagé. Il vient tous les dimanches.\" Each mouth moves clearly only with its own words. The sheep's ears drop."),
 (11, "g39_quiz", 6, 0, "la question du renard", "The fox looks at the viewer and asks in French, teasing: \"À ton avis : pourquoi le message ne donne pas de prénom ?\" His mouth moves clearly with the words. He slowly moves his raised finger, raises one eyebrow and waits for the answer."),
 (12, "g39_quiz", 8, 0, "la réponse du renard", "The fox looks at the viewer and explains in French: \"Réponse B. Tu demandes : c'est toi, Paul ? Et le voleur n'a plus qu'à répondre oui.\" His mouth moves clearly with the words. He nods, opens his raised hand, then lowers it slowly."),
 (13, "g39_porte", 6, 1, "la grand-mère frappe à l'ancienne porte", "The grandmother walks two small steps with her stick to the door, knocks three times and waits, leaning her head to listen." + NARR39("s11a")),
 (14, "g39_fils", 6, 1, "le vrai petit-fils ouvre", "The young man opens his arms and says in French, full of joy: \"Grand-mère ! Quelle bonne surprise !\" His mouth moves clearly with the words. The grandmother puts one hand on her heart, relieved, and smiles with her mouth closed."),
 (15, "g39_milliers", 6, 1, "le message part chez des milliers de gens", "The crook taps on his phone. More and more small envelopes fly out of the phone through the window toward the city. He smiles slyly, one hand stays on the letter." + NARR39("s13a")),
 (16, "g39_chut", 8, 1, "il ne peut jamais parler au téléphone", "The phone rings and shakes in the crook's hand. He looks at it, panics, holds it away from him, then looks at the viewer and puts his finger on his lips." + NARR39("s13b", "s14a")),
 (17, "g39_duo3", 8, 0, "comment savoir si c'est lui ?", "First the sheep asks in French, worried: \"Alors, comment je sais si c'est vraiment mon frère ?\" Then the fox answers in French, calm and kind: \"Appelle son ancien numéro. S'il décroche, tu as ta réponse.\" Each mouth moves clearly only with its own words."),
 (18, "g39_duo3", 8, 0, "une question que lui seul connaît", "First the sheep asks in French: \"Et s'il ne répond pas ?\" Then the fox uncrosses his arms, raises one finger and answers in French: \"Pose une question que lui seul connaît. Et tant que tu doutes, tu ne paies rien.\" Each mouth moves clearly only with its own words."),
 (19, "g39_duo3", 8, 0, "bloquer, appeler la banque, porter plainte", "The fox explains in French, serious and kind, counting on his fingers: \"Ensuite, bloque le numéro. Et si tu as déjà payé, appelle ta banque, puis porte plainte.\" His mouth moves clearly with the words. The sheep listens with his mouth closed and nods."),
 (20, "g39_duo3", 6, 0, "et si c'était vraiment lui ?", "First the sheep asks in French: \"Et si c'était vraiment lui ?\" Then the fox answers in French with a warm smile: \"Alors, il sera content que tu te méfies.\" Each mouth moves clearly only with its own words. The sheep smiles, relieved."),
 (21, "g39_fin", 6, 0, "le renard seul parle au public", "The fox is alone. He looks at the viewer and says in French: \"Et toi, tu as déjà reçu ce message ? Dis-le en commentaire !\" His mouth moves clearly with the words. He opens his hand toward the viewer."),
 (22, "g39_fin", 8, 0, "la phrase de fin, le renard seul", "The fox is alone. He looks at the viewer and says in French, calm and clever: \"Arrête de suivre les moutons. Suis le renard… et pense par toi-même !\" His mouth moves clearly with the words. At the end he taps his temple with one finger and gives a small wink.")]
L39 = {1: 's01a', 2: 's01b', 3: 's02a', 4: 's02b', 5: '', 6: 's03a', 7: 's04a', 8: 's05a s06a', 9: 's07a', 10: 's08a s08b', 11: 's09a', 12: 's10a', 13: 's11a', 14: 's12a', 15: 's13a', 16: 's13b s14a', 17: 's15a s15b', 18: 's16a s16b', 19: 's17a', 20: 's17b s17c', 21: 's18a', 22: 'fin'}
RACINE = """# Ordres pour Grok

Grok anime les images **et fait toutes les voix**. Claude fait les sous-titres et le montage. Tout ce qu'il faut est dans ce dossier. **Ne rien modifier en dehors de `Grok/`.**

## Ce que Grok doit faire
1. Suivre les épisodes dans l'ordre de la liste ci-dessous, et les plans dans l'ordre de leur numéro.
2. Ouvrir le dossier de l'épisode, puis son fichier `README.md`. Faire seulement les plans marqués **à faire** ou **à refaire** (dans ce cas, remplacer la vidéo, sous le même nom).
3. Prendre l'image indiquée comme **première image** de la vidéo (image vers vidéo).
4. Suivre la consigne du plan **telle quelle**. Les phrases en français sont dites en français.
5. Réglages : format vertical 9:16, meilleure qualité possible, durée indiquée, son et voix activés, pas de musique. Si la phrase ne tient pas dans la durée, prendre la durée au-dessus.
6. Déposer la vidéo dans le dossier `videos` de l'épisode, sous le nom exact indiqué (par exemple `videos/plan_02.mp4`), sur la branche `claude/wonderful-sagan-3cr70a`.
7. Ne modifier ni les images, ni les consignes, ni les autres fichiers.

## Les voix : toujours les mêmes
**Le mouton, le renard et le narrateur gardent exactement la même voix dans toutes les vidéos et dans tous les épisodes.** Les voix de Grok sont celles des épisodes finis, on ne les remplace pas.

- Garder dans chaque vidéo la description des voix écrite à la fin de la consigne, mot pour mot.
- Voix de référence à imiter : `voix/mouton_reference.mp3`, `voix/renard_reference.mp3` et `voix/narrateur_reference.mp3`.
- Si l'outil permet de choisir ou d'enregistrer une voix, choisir une fois pour toutes une voix pour le mouton, une pour le renard et une pour le narrateur, puis toujours les réutiliser.
- Dans une fable, chaque personnage garde aussi la même voix pendant tout l'épisode.
- Tout est dit en français, avec le texte exact, sans mot ajouté ni enlevé, et la phrase doit être finie avant la fin de la vidéo.
- Si une voix ne ressemble pas à la référence, refaire la vidéo.

| Personnage | Sa voix |
|---|---|
{V}

## Les personnages
Les images de référence sont dans `references/` : le renard et le mouton, de face et de dos. Ils doivent toujours leur ressembler. Elles servent de modèle, elles ne sont pas à animer.

Le renard n'a jamais de montre au poignet, seulement la chaîne dorée de son gilet. On ne voit jamais sa queue ni celle du mouton, comme sur les images de référence. Quand il montre du doigt, seul l'index est levé : jamais l'index et l'auriculaire ensemble.

## À vérifier avant de déposer une vidéo
- mêmes personnages, mêmes vêtements et même décor que sur l'image ;
- mains à cinq doigts, dans le bon sens ; chaque pied relié à sa jambe ;
- un seul plan, sans coupure, sans texte et sans personnage ajouté ;
- la phrase est complète, en français, avec la bonne voix ;
- quand un personnage ne parle pas, ou quand le narrateur parle, sa bouche reste fermée ;
- la fable (images en noir et blanc) reste en noir et blanc.

Si un point n'est pas bon, refaire la vidéo avant de la déposer.

## Épisodes, dans l'ordre
| Ordre | Épisode | À faire maintenant | Vidéos reçues | Images en cours |
|---|---|---|---|---|
{T}

La même liste, faite pour être lue par un programme, est dans `ordres.json`.
"""
os.makedirs(SOR + "/references", exist_ok=True)
for q in ("renard_face", "renard_dos", "mouton_face", "mouton_dos"): cv2.imwrite(f"{SOR}/references/{q}.jpg", cv2.imread(f"{os.path.dirname(ICI)}/anim_code/ref/{q}.png"), [cv2.IMWRITE_JPEG_QUALITY, 94])
# vidéos reçues mais à refaire : (épisode, plan) : (empreinte de la vidéo refusée, raison). Une nouvelle vidéo a une autre empreinte, elle est donc acceptée d'office.
VUS = set(json.load(open(ICI + "/vus.json")))      # dessins que j'ai regardés et validés : les seuls envoyés à Grok
REFAIRE = {(34, 5): ("25802f61e4", "le chapeau doit être une casquette de facteur, comme le dit le narrateur ; repartir de la nouvelle image")}      # (39, 2) réglé ici avec meme_voix.py ; (39, 9) réparé ici avec loupe_video9.py
def etat(ep, i, f, ok):
    if not os.path.exists(f): return "**à faire**" if ok else "image en cours, attendre"
    e, pq = REFAIRE.get((ep, i), ("", ""))
    if e and hashlib.md5(open(f, "rb").read()).hexdigest()[:10] == e: return f"**à refaire** : {pq}" if ok else "image en cours, attendre"
    return "vidéo reçue"
def image(n, s, gris=False):
    f = f"{ICI}/brut/{n}.png"
    if not os.path.exists(f) or (n not in VUS and "episode_39" not in s):
        if os.path.exists(s): os.remove(s)                                                                       # jamais d'image pas encore contrôlée chez Grok
        return False
    if os.path.exists(s) and os.path.getmtime(s) >= os.path.getmtime(f): return True
    b = cv2.imread(f); h, w = b.shape[:2]
    if gris: b = cv2.cvtColor(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)      # la fable reste en noir et blanc pur
    k = int(round(h * 9 / 16)); x = (w - k) // 2; cv2.imwrite(s, cv2.resize(b[:, x:x + k], (1080, 1920), interpolation=cv2.INTER_LANCZOS4), [cv2.IMWRITE_JPEG_QUALITY, 95]); return True
def duree(ep, l):
    """assez long pour nos voix : Grok parle un peu plus lentement que nous"""
    if l == "fin": return 8, 5.1                                                                                # le temps du clin d'œil
    D = json.load(open(f"{GP.R_}{GP.DOS[ep]}/durees.json")); d = sum(D[i] for i in l.split()) * 1.2 + 1; return next((x for x in (6, 8, 10) if d <= x + .3), 10), round(d, 1)
FNB = F.replace(" The fox and the sheep never show a tail, and the fox has bare wrists with no watch.", "")        # la fable n'a ni renard ni mouton
O, T = [], []
for rang, ep in enumerate(GP.ORDRE, 1):
    if ep == 39: Q = [(n, nb, ti, jeu, L39[i], d if L39[i] in ("", "fin") else duree(ep, L39[i])[0]) for i, n, d, nb, ti, jeu in P]
    else: Q = [(n, nb, ti, jeu, l, duree(ep, l)[0]) for n, nb, ti, jeu, l in GP.plans(ep)]
    D = f"{SOR}/episode_{ep}"; os.makedirs(D + "/images", exist_ok=True); os.makedirs(D + "/videos", exist_ok=True); open(D + "/videos/.gitkeep", "a").close(); A, B, E = [], [], []
    for i, (n, nb, ti, jeu, l, d) in enumerate(Q, 1):
        s = f"plan_{i:02d}"; img = n.split("_", 1)[1] if n[0] == "g" else n; ok = image(n, f"{D}/images/{img}.jpg", nb); e = etat(ep, i, f"{D}/videos/{s}.mp4", ok); E.append(e)
        vx = GP.voix(ep, l.split()); t = f"{N if nb else C}\n\n{jeu}\n\n{FNB if nb else F}" + ("\n\nVOICES, always identical in every video: " + " ".join(GP.VOIX[v][1] for v in vx) if vx else ""); A.append(f"| {i} | {ti} | `images/{img}.jpg` | {d} s | `videos/{s}.mp4` | {e} |"); B.append(f"## Plan {i} : {ti}\n\n- Image : `images/{img}.jpg`\n- Durée : {d} secondes\n- Fichier à déposer : `videos/{s}.mp4`\n\n```\n{t}\n```\n")
        O.append(dict(ordre=rang, episode=ep, plan=i, etat=e.replace("*", ""), image=f"Grok/episode_{ep}/images/{img}.jpg", duree_secondes=d, format="9:16", video_a_deposer=f"Grok/episode_{ep}/videos/{s}.mp4", consigne=t, voix=l.split()))
    commun = "" if ep == 39 else ("\nLa télé qui s'allume est la même pour tous les épisodes : elle est déjà faite, dans l'épisode 39.\n" + ("La phrase de fin avec le renard debout est faite ici une seule fois (plan 25) : elle servira aussi aux épisodes 36, 38 et 41.\n" if ep == 34 else f"La phrase de fin est déjà prévue dans l'épisode {GP.emprunts(ep)[91][0]} : il n'y a pas à la refaire ici.\n"))
    open(D + "/README.md", "w").write(f"# Épisode {ep} : « {GP.TITRE[ep]} »\n\nLes règles générales et les voix sont dans le [README principal](../README.md), le texte complet est dans [texte.md](texte.md). Faire les plans dans l'ordre, et seulement ceux marqués **à faire** ou **à refaire**.\n{commun}\n| Plan | Ce qui se passe | Image de départ | Durée | Vidéo à déposer | État |\n|---|---|---|---|---|---|\n" + "\n".join(A) + "\n\n" + "\n".join(B))
    X = {l["id"]: l for l in json.load(open(f"{GP.R_}{GP.DOS[ep]}/lignes.json"))}; X["fin"] = dict(who="renard", text="Arrête de suivre les moutons. Suis le renard… et pense par toi-même !")
    open(D + "/texte.md", "w").write(f"# Texte complet de l'épisode {ep} : « {GP.TITRE[ep]} »\n\n| Plan | Qui parle | Ce qu'il dit |\n|---|---|---|\n" + "\n".join(f"| {i} | {GP.VOIX[GP.voix(ep, [k])[0]][0]} | {X[k]['text']} |" for i, q_ in enumerate(Q, 1) for k in q_[4].split()) + "\n")
    n = [sum(k in e for e in E) for k in ("**à", "reçue", "attendre")]; T.append(f"| {rang} | [Épisode {ep} : « {GP.TITRE[ep]} »](episode_{ep}/README.md) | {n[0]} | {n[1]} | {n[2]} |"); print(ep, len(Q), "plans :", n)
open(SOR + "/README.md", "w").write(RACINE.replace("{T}", "\n".join(T)).replace("{V}", "\n".join(f"| {a} | {b} |" for a, b in GP.VOIX.values()))); json.dump(O, open(SOR + "/ordres.json", "w"), ensure_ascii=False, indent=1); print("total", len(O))
