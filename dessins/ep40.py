"""Épisode 40 « La montre qui note ton sommeil » : la boulangère et l'inspecteur. usage : python ep40.py --images t1,t2,… sortie.jpg [colonnes] [échelle]
Mise en scène : le mouton est affalé dans le fauteuil (à droite), le renard assis sur le pouf en face, comme un médecin ; à la fin le mouton est debout, léger, et le renard a un pied sur le pouf."""
import sys; ARGS = sys.argv[1:]
from moteur import *
from PIL import Image, ImageDraw
import moteur as MO, accessoires as X, ep40_rig
from ep34_formes import etape
charge("montre", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22), ("s03a", 1.10), ("s04a", .45), ("s05a", .40), ("s06a", .30), ("s07a", .45), ("s08a", .85), ("s08b", .25), ("s09a", .50), ("s10a", 3.12), ("s11a", 1.15),
                  ("s12a", .35), ("s13a", .55), ("s13b", .45), ("s14a", .45), ("s15a", .85), ("s15b", .22), ("s16a", .35), ("s16b", .22), ("s17a", .30), ("s17b", .30), ("s17c", .22), ("s18a", .45), ("fin", .80)], "TA NOTE DE SOMMEIL", "42 sur 100… vraiment ?")
telephone_de("montre"); EP.update(num=40, nom="EP40_La_montre_qui_note_ton_sommeil", titre_fin=T["s02a"] - .30); r = HB.ressort; TOUR = lambda t, k=1., v=4.: k * math.sin(t * v)
def pop(im, c, t, t0, x, y, deg=0., k=1., d=.4, op=1.): HB.tourne(im, c, x, y, k * r(seg(t, t0, t0 + d)), deg, op) if t > t0 else None
XF, XP = 742, 300
CADRES.update({"affale": (1.46, 720, 960), "affale_serre": (1.80, 740, 880), "medecin": (1.62, 356, 960), "medecin_serre": (1.90, 356, 900), "m_debout": (1.60, 770, 900), "r_pas": (1.52, 372, 890), "quiz": (1.04, 540, 850), "deux": (1.04, 540, 850)})
def m_affale(im, m, z, t, c, droite, gauche=None, **o): meuble(im, m, z, "fauteuil", XF); mouton(im, m, z, t, c, droite, gauche, corps="affale", x=XF, y=ep40_rig.YAFF, **o)
def r_pouf(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "pouf", XP); renard(im, m, z, t, c, seq, x=XP, y=SIEGE["pouf"], corps="pouf", gauche=gauche or [(c, "genou")], **o)
def m_leger(im, m, z, t, c, droite, gauche=None, **o): mouton(im, m, z, t, c, droite, gauche or [(c, "hanche")], corps="reveur", **o)
def r_pas(im, m, z, t, c, seq, gauche=None, **o): meuble(im, m, z, "pouf", ep40_rig.XPAS); renard(im, m, z, t, c, seq, corps="pas", x=XP + 60, gauche=gauche or [(c, "hanche")], **o)

# --------------------------------------------------------------- salon : la note
def p_epuise(t):
    """« Je suis épuisé ! Ma montre dit que j'ai très mal dormi : quarante-deux sur cent ! »"""
    c = C["epuise"]; q = "s01a"; im, m, z = salon(t, c, C["crois"] - c, "affale"); mo = mot(q, "montre") - .3; no = mot(q, "quarante-deux") - .15; m_affale(im, m, z, t, c, [(c, "tete"), (mo, "montre"), (no, "ouvre")], [(c, "bas"), (mo, "tel")], k=q, muet="o", yeux=lambda v: "yeux" if v < .5 else "base", amp=1.1, g=10, oreilles_=12)
    pop(im, X.montre(42, 270), t, no, 900, 560, 6 + TOUR(t, 2)); return im
def p_crois(t):
    c = C["crois"]; q = "s01b"; im, m, z = salon(t, c, C["forme"] - c, "medecin_serre"); r_pouf(im, m, z, t, c, [(c, "menton"), (mot(q, "sait") - .3, "paume")], k=q, yeux=lambda v: "sourcil" if v < T[q] + .9 else "camera"); return im
def p_forme(t):
    """« Ce matin, j'étais en pleine forme… et puis j'ai regardé ma note ! »"""
    c = C["forme"]; q = "s02a"; im, m, z = salon(t, c, C["avant"] - c, "affale_serre"); f_ = mot(q, "pleine") - .3; n = mot(q, "note") - .6; m_affale(im, m, z, t, c, [(c, "ouvre"), (f_, "haut"), (n, "tete")], [(c, "genou"), (n, "tel")], k=q, muet=lambda v: "sourire" if f_ < v < n else "o", yeux=lambda v: "choc" if v > n else "base", amp=1.25, g=11); return im
def p_avant(t):
    """« Attends. Tu étais en forme… avant de regarder ? »"""
    c = C["avant"]; q = "s02b"; im, m, z = salon(t, c, C["allons"] - c, "medecin"); a_ = mot(q, "avant") - .2; r_pouf(im, m, z, t, c, [(c, "haut"), (T[q] + .7, "paume"), (a_, "doigt")], k=q, g=12, yeux=lambda v: "sourcil" if v > a_ else "camera"); return im
def p_allons(t): c = C["allons"]; q = "s02b"; return entre(t, c + .72, PLAN2, c + .30, lambda: HB.film(p_chante(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kR=q))
def p_quoi(t): c = C["quoi"]; return sort(t, c, lambda: HB.film(p_peur(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s08a", g=42))
def p_dormait(t): c = C["dormait"]; q = "s08a"; im, m, z = salon(t, c, C["toi_aussi"] - c, "affale_serre"); m_affale(im, m, z, t, c, [(c, "joue"), (T[q] + .4, "ouvre")], [(c, "genou")], k=q, muet="ferme", amp=1.2, g=13); return im
def p_toi_aussi(t):
    c = C["toi_aussi"]; q = "s08b"; im, m, z = salon(t, c, C["quiz"] - c, "medecin"); m0 = mot(q, "montre") - .3; r_pouf(im, m, z, t, c, [(c, "genou"), (T[q], "doigt"), (m0, "menton")], k=q, g=14, yeux=lambda v: "sourcil" if v > m0 else "camera"); pop(im, X.montre(42, 260), t, m0, 830, 420, 5 + TOUR(t, 2)); return im
def p_quiz(t):
    c = C["quiz"]
    def persos(im, m, z, t, c, q0, r0, kR):
        r_pouf(im, m, z, t, c, [(c, "doigt"), (T["s09a"] + .02, "paume"), (q0 + .1, "menton"), (r0 - .05, "haut")], k=kR, yeux=lambda v: "camera" if v < q0 + 1.2 or v > r0 else "sourcil", amp=.8, g=3, fin=r0 + 3)
        m_affale(im, m, z, t, c, [(c, "genou"), (q0, "joue"), (r0 + .5, "tete")], [(c, "genou"), (r0 + .5, "ouvre")], muet="ferme" if t < r0 + .45 else "o", g=4, fin=r0 + 3, base=2 if q0 < t < r0 else 0)
    return quiz(t, c, "s09a", "s10a", "Et si la mauvaise note est fausse ?", ("Ça ne", "change rien"), ("Tu te sens", "plus fatigué"), None, persos=persos)
def p_vraiment(t):
    """« Tu te sens vraiment plus fatigué. Même si tu as bien dormi. »"""
    c = C["vraiment"]; q = "s10a"; im, m, z = salon(t, c, C["entree2"] - c, "medecin"); a_ = mot(q, "Même") - .1; r_pouf(im, m, z, t, c, [(c, "paume"), (a_, "ouvre")], k=q, g=15, yeux="camera")
    pop(im, HB.carte(980, 250, (("UNE FAUSSE NOTE", 100, HB.ENCRE, 76), ("UNE VRAIE FATIGUE", 112, HB.ROUGE, 178))), t, T[q] + .9, 540, 215, -1.5 + TOUR(t, .7)); return im
def p_entree2(t): c = C["entree2"]; return entre(t, c + .14, CARNET, c - .12, lambda: HB.film(p_carnet(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, g=44))

# --------------------------------------------------------------- salon : que faire ?
def p_sortie2(t): c = C["sortie2"]; return sort(t, c, lambda: HB.film(p_soir(t), t), lambda im, v, z: dos_tele(im, v, z, t, c, kM="s15a", g=46))
def p_ordre(t):
    """« Non. Mais change l'ordre : d'abord toi, ensuite la montre. »"""
    c = C["ordre"]; q = "s15b"; im, m, z = salon(t, c, C["moi"] - c, "r_pas"); a_ = mot(q, "toi") - .4; b_ = mot(q, "ensuite") - .1; r_pas(im, m, z, t, c, [(c, "haut"), (a_, "paume"), (b_, "ouvre")], k=q, g=17); pop(im, HB.carte(420, 230, (("1", 110, HB.ROUGE, 68), ("TOI", 100, HB.ENCRE, 170))), t, a_, 300, 230, -3 + TOUR(t)); pop(im, HB.carte(460, 230, (("2", 110, HB.ROUGE, 68), ("TA MONTRE", 92, HB.ENCRE, 170))), t, b_, 790, 230, 3 + TOUR(t + 1)); return im
def p_moi(t): c = C["moi"]; q = "s16a"; im, m, z = salon(t, c, C["matin"] - c, "m_debout"); m_leger(im, m, z, t, c, [(c, "coeur"), (mot(q, "Comment") - .2, "ouvre")], [(c, "hanche")], k=q, muet="ferme", g=18, oreilles_=4); return im
def p_matin(t):
    """« Le matin, demande-toi : est-ce que je me sens reposé ? Et seulement après, tu regardes. »"""
    c = C["matin"]; q = "s16b"; im, m, z = salon(t, c, C["devine"] - c, "r_pas"); a_ = mot(q, "sens") - .5; b_ = mot(q, "après") - .4; r_pas(im, m, z, t, c, [(c, "doigt"), (a_, "moi"), (b_, "paume")], k=q, g=19); pop(im, etape(0, "Est-ce que je me sens reposé ?", "oui"), t, a_, 540, 180, 0, 1, .36); pop(im, etape(1, "Ensuite, je regarde ma note", "oui"), t, b_, 540, 330, 0, 1, .36); return im
def p_devine(t):
    """« Une montre devine ton sommeil, avec tes mouvements et ton cœur. Elle peut se tromper. »"""
    c = C["devine"]; q = "s17a"; im, m, z = salon(t, c, C["tous"] - c, "r_pas"); a_ = mot(q, "devine") - .2; b_ = mot(q, "tromper") - .4; r_pas(im, m, z, t, c, [(c, "ouvre"), (b_, "haut")], k=q, g=20, yeux=lambda v: "camera"); pop(im, X.montre(42, 270), t, a_, 830, 330, 4 + TOUR(t, 1.5)); pop(im, X.tampon("À PEU PRÈS", 110), t, b_, 560, 250, -9, d=.22); return im
def p_tous(t): c = C["tous"]; q = "s17b"; im, m, z = salon(t, c, C["medecin"] - c, "m_debout"); m_leger(im, m, z, t, c, [(c, "joue"), (T[q] + .3, "ouvre")], [(c, "hanche")], k=q, muet="ferme", g=21, oreilles_=9); return im
def p_medecin(t):
    c = C["medecin"]; q = "s17c"; im, m, z = salon(t, c, C["toi"] - c, "r_pas"); b_ = mot(q, "médecin") - .4; r_pas(im, m, z, t, c, [(c, "paume"), (b_, "haut")], k=q, g=22, yeux=lambda v: "camera"); pop(im, HB.carte(960, 240, (("FATIGUÉ TOUS LES JOURS ?", 80, HB.ENCRE, 72), ("PARLES-EN À UN MÉDECIN", 84, (46, 125, 80), 172))), t, b_, 540, 220, -1 + TOUR(t, .7)); return im
def p_toi(t):
    def persos(im, m, z, t, c, t2):
        k = "s18a"; r_pas(im, m, z, t, c, [(c, "menton"), (T[k] - .02, "moi"), (t2 - .02, "ouvre")], k=k, clin=(fin_de(k) - .02, fin_de(k) + .26), g=6)
        m_leger(im, m, z, t, c, [(c, "haut")] + [(c + .5 + .42 * i, ("ouvre", "haut")[i % 2]) for i in range(int((fin_de(k) + .4 - c - .5) / .42))], [(c, "hanche")], muet="sourire", g=8, amp=1.3)
    return commentaire(t, C["toi"], "s18a", persos=persos)

# --------------------------------------------------------------- la fable : la boulangère et l'inspecteur
FOURNIL = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_fournil"), z, cx, cy, t, c, d, zoom)
NUIT = lambda z, cx, cy, t, c, d, zoom=.03: vue_nb(decor_nb("nb_decor_chambre40"), z, cx, cy, t, c, d, zoom)
def boul(im, m, z, t, c, gauche=None, droite=None, x=770, y=1705, e=.92, **o): return ep40_rig.jeu(im, m, z, "boulangere", t, c, gauche, droite, x=x, y=y, e=e, **o)
def insp(im, m, z, t, c, gauche=None, droite=None, x=300, y=1705, e=.92, **o): return ep40_rig.jeu(im, m, z, "inspecteur", t, c, gauche, droite, x=x, y=y, e=e, **o)
@functools.lru_cache(8)
def objet_nb(nom, h, e=0): c = X.reduit(net(nom), h); return X.contour(c, e) if e else c
def carnet(t, t0=None, h=230, dy=-92, deg=-4.):
    """le carnet ouvert, tenu dans la main ; l'écriture apparaît à partir de t0"""
    c = objet_nb("nb_carnet", h).copy(); H_, W_ = c.shape[:2]; o = c.max() <= 1.5
    for i in range(12):
        a = seg(t, t0 + .16 * i, t0 + .16 * i + .16) if t0 is not None else 0
        if a > 0:
            x0 = W_ * (.17 if i < 6 else .56); y0 = H_ * (.24 + .095 * (i % 6)); L = W_ * (.26 if i % 3 != 2 else .17); xs = np.linspace(0, L * a, 14); pts = np.stack([x0 + xs, y0 + H_ * .012 * np.sin(xs * .55 + i)], 1); cv2.polylines(c, [np.round(pts * 8).astype(np.int32)], False, (.22, .22, .22, 1.) if o else (55, 55, 55, 255), 3, cv2.LINE_AA, 3)
    return lambda im, x, y, k: HB.tourne(im, c, x + 26 * k, y + dy * k, k, deg)
def musique(im, t, t0, t1, x, y, n=9):
    """notes de musique qui s'envolent"""
    for i in range(n):
        u = (t - t0 - .42 * i) / 1.5
        if 0 < u < 1 and t0 + .42 * i < t1: HB.tourne(im, X.note_musique(120, double=i % 2 == 1), x - 260 * u + 70 * math.sin(u * 7 + i), y - 430 * u, r(min(1, u * 5)), 12 * math.sin(t * 4 + i), 1 - ss(seg(u, .7, 1)))
def lit(im, m, z, t, dort=True, x=588, y=1640, h=680):
    """la boulangère couchée : sa tête sur l'oreiller, sous la couette"""
    ep40_rig.au_lit(im, m, z, t, dort, x, y, h, objet_nb("nb_lit", h))
def zzz(im, m, z, t, t0, x, y):
    for i in range(6):
        u = ((t - t0) / 2.1 - i / 3) % 2.
        if t - t0 > .7 * i and u < 1: HB.tourne(im, HB.texte("Z", int(70 + 50 * u), (250, 250, 250), 8), *m(x + 130 * u + 24 * math.sin(6 * u), y - 260 * u), z, 10, 1 - ss(seg(u, .65, 1)))
def p_chante(t):
    """« une boulangère se lève chaque matin en chantant. »"""
    c = C["chante"]; q = "s03a"; im, m, z = FOURNIL(1.04, 545, 950, t, PLAN2, 5.); n = int((C["note"] - c) / .55) + 1; boul(im, m, z, t, c, [(c + .55 * i, ("leve", "ouvre")[i % 2]) for i in range(n)], [(c + .55 * i, ("haut", "ouvre")[i % 2]) for i in range(n)], x=560, g=21, amp=1.4, muet=lambda v: ("base", "o", "mi")[int(v * 3.4) % 3]); musique(im, t, c, C["note"], 420, 640); return im
def p_note(t):
    """« un inspecteur s'installe près de son lit, avec un carnet. Il note son sommeil. »"""
    c = C["note"]; q = "s04a"; ca = mot(q, "carnet") - .3; no = mot(q, "note") - .2; im, m, z = NUIT(1.04, 545, 950, t, c, C["douze"] - c); lit(im, m, z, t); zzz(im, m, z, t, c, 730, 1160); insp(im, m, z, t, c, [(c, "bas"), (ca, "hanche")], [(c, "bas"), (ca, "tend")], x=250, g=22, muet="ferme", tenu={1: carnet(t, no)} if t > ca + .12 else None)
    return im
def p_douze(t):
    """« Vous avez bougé douze fois, madame. Quatre sur dix ! »"""
    c = C["douze"]; q = "s05a"; no = mot(q, "Quatre") - .15; im, m, z = NUIT(1.24, 462, 890, t, c, C["faible"] - c, .04); insp(im, m, z, t, c, [(c, "hanche")], [(c, "doigt"), (T[q] + 1.2, "ouvre"), (no, "haut")], k=q, amp=1.2, g=23); boul(im, m, z, t, c, [(c, "basrobe")], [(c, "bas")], x=800, muet="o", g=24); pop(im, X.fiche_note("4 / 10", 460), t, no, 720, 330, 4 + TOUR(t)); return im
def p_faible(t):
    """« Quatre sur dix ? Oh là là… je me sens toute faible ! »"""
    c = C["faible"]; q = "s06a"; fa = mot(q, "faible") - .5; im, m, z = NUIT(1.24, 625, 890, t, c, C["peur"] - c, .04); insp(im, m, z, t, c, [(c, "hanche")], [(c, "ouvre")], x=280, muet="ferme", g=25); boul(im, m, z, t, c, [(c, "ouvre"), (fa, "basrobe")], [(c, "haut"), (fa, "salut")], k=q, amp=1.5, g=26, base=0 if t < fa else 5); return im
def p_peur(t):
    """« elle ne chante plus. Et la nuit suivante, elle a si peur de sa note… qu'elle ne dort pas. »"""
    c = C["peur"]; q = "s07a"; nu = mot(q, "nuit") - .4
    if t < nu: im, m, z = FOURNIL(1.04, 545, 950, t, c, nu - c); boul(im, m, z, t, c, [(c, "basrobe")], [(c, "bas")], x=560, g=27, muet="mi", base=6, yeux="base"); return im
    im, m, z = NUIT(1.04, 545, 950, t, nu, C["quoi"] + .9 - nu); lit(im, m, z, t, False); insp(im, m, z, t, nu, [(nu, "hanche")], [(nu, "tend")], x=250, g=28, muet="ferme", tenu={1: carnet(t, nu + .4)}); pop(im, X.fiche_note("?", 420, "NUIT N° 2"), t, mot(q, "peur") - .1, 760, 480, 4 + TOUR(t, 2, 6)); return im
def p_carnet(t):
    """« la boulangère ouvre le carnet de l'inspecteur. Les notes étaient écrites d'avance. »"""
    c = C["carnet"]; q = "s11a"; ou = mot(q, "ouvre") - .1; no = mot(q, "notes") - .1; im, m, z = NUIT(1.04, 545, 950, t, CARNET, 6.); boul(im, m, z, t, c, [(c, "basrobe"), (ou, "tend")], [(c, "hanche"), (no, "haut")], x=760, g=31, muet=lambda v: "mi" if v < no else "o", tenu={0: carnet(t, 0., 250, -100, 3.)} if t > ou + .12 else None)
    for i in range(4): pop(im, X.fiche_note("4 / 10", 310, f"NUIT N° {i + 1}"), t, no + .22 * i, 230 + 330 * (i % 2), 235 + 275 * (i // 2), (-4, 3, 4, -3)[i])
    return im
def p_dehors(t):
    """« Dehors ! Et rendez-moi mes chansons ! »"""
    c = C["dehors"]; q = "s12a"; im, m, z = FOURNIL(1.12, 545, 980, t, c, C["poignet"] - c, .05); re = mot(q, "rendez-moi") - .2; u = seg(t, T[q] + .5, T[q] + 1.5); boul(im, m, z, t, c, [(c, "doigt"), (re, "leve")], [(c, "hanche"), (re, "haut")], k=q, x=815, amp=1.6, g=32)
    if u < 1: insp(im, m, z, t, c, [(c, "salut")], [(c, "bas")], x=270 - 760 * u * u, y=1705 - 14 * abs(math.sin(u * 18)) * (u > 0), sens=1 if u <= 0 else -1, muet="o", g=33)
    pop(im, HB.texte("DEHORS !", 210, (250, 250, 250), 15), t, T[q], 520, 330, -4 + TOUR(t, 1.4, 8), op=1 - ss(seg(t, re, re + .2))) if t < re + .2 else musique(im, t, re, C["poignet"] + 1, 620, 700); return im

# --------------------------------------------------------------- aujourd'hui
def p_poignet(t):
    """« l'inspecteur est à ton poignet. »"""
    c = C["poignet"]; q = "s13a"; im = rayons(t, 16, 212, 162); m = lambda x, y: (x, y); po = mot(q, "poignet") - .5; u = ss(seg(t, po, po + .5)); insp(im, m, 1., t, c, [(c, "hanche")], [(c, "doigt")], x=540, y=1560 + 0 * u, e=1.0, g=34, muet="ferme") if u < .5 else None; HB.tourne(im, X.montre(42, 640, True), 540, 830, r(u) if u > .02 else 0, TOUR(t, 1.2)) if u >= .5 else None; return im
def p_oxford(t):
    """« des chercheurs ont donné de fausses notes à 63 mauvais dormeurs, avec une montre. »"""
    c = C["oxford"]; q = "s13b"; im = rayons(t, 16, 220, 172); f_ = mot(q, "fausses") - .2; n = mot(q, "63") - .2; mo = mot(q, "montre") - .4; pop(im, HB.carte(960, 220, (("ÉTUDE D’OXFORD", 96, HB.ENCRE, 72), ("Journal of Sleep Research, 2018", 54, (90, 90, 90), 164)), (248, 248, 248)), t, c + .05, 540, 300, -1.5)
    for i, (a_, x) in enumerate(((31, 300), (92, 780))): pop(im, X.montre(a_, 330, True), t, f_ + .25 * i, x, 760, (-4, 4)[i] + TOUR(t + i, 1.2)); pop(im, X.tampon("FAUX", 96, (40, 40, 40)), t, f_ + .6 + .25 * i, x, 760, -12, d=.22)
    for i in range(63): u = seg(t, n + .012 * i, n + .25 + .012 * i); HB.tourne(im, X.bonhomme(86), 540 + (i % 21 - 10) * 45 + (i // 21 % 2) * 12, 1238 + 66 * (i // 21), r(u) if u < 1 else 1, 0) if u > 0 else None
    pop(im, HB.texte("63", 170, (250, 250, 250), 14), t, n, 540, 1100, -3 + TOUR(t)); return im
def p_soir(t):
    """« Ceux qui avaient une mauvaise note se sentaient plus fatigués le soir. La note était inventée. »"""
    c = C["soir"]; q = "s14a"; im = rayons(t, 16, 212, 164); fa = mot(q, "fatigués") - .4; inv = mot(q, "inventée") - .4; HB.tourne(im, X.montre(31, 420, True), 330, 760, r(seg(t, c, c + .4)), -4 + TOUR(t, 1.2)); u = ss(seg(t, fa - .2, fa + 1.2)); HB.tourne(im, X.jauge(round(1 - .82 * u, 3), "FORME", 860), 540, 1240, 1); HB.tourne(im, HB.texte("FORME, LE SOIR", 92, (250, 250, 250), 10), 540, 1130, 1)
    pop(im, HB.texte("ZZZ", 210, (250, 250, 250), 15), t, fa + .3, 760, 640, -8 + TOUR(t, 3, 3)); pop(im, X.tampon("NOTE INVENTÉE", 150, (30, 30, 30)), t, inv, 540, 330, -5, d=.22); return im

# --------------------------------------------------------------- montage
PLAN2 = mot("s02b", "Allons") - .12 + 2.05; CARNET = fin_de("s10a") + .10 + 1.05
prepare([("epuise", 0., p_epuise), ("crois", T["s01b"] - .14, p_crois), ("forme", T["s02a"] - .16, p_forme), ("avant", T["s02b"] - .14, p_avant), ("allons", mot("s02b", "Allons") - .12, p_allons), ("chante", PLAN2, p_chante), ("note", T["s04a"] - .20, p_note), ("douze", T["s05a"] - .16, p_douze), ("faible", T["s06a"] - .16, p_faible),
         ("peur", T["s07a"] - .22, p_peur), ("quoi", T["s08a"] - .60, p_quoi), ("dormait", mot("s08a", "dormait") - .30, p_dormait), ("toi_aussi", T["s08b"] - .14, p_toi_aussi), ("quiz", T["s09a"] - .30, p_quiz), ("vraiment", mot("s10a", "Tu") - .10, p_vraiment), ("entree2", fin_de("s10a") + .10, p_entree2), ("carnet", CARNET, p_carnet), ("dehors", T["s12a"] - .20, p_dehors),
         ("poignet", T["s13a"] - .25, p_poignet), ("oxford", T["s13b"] - .20, p_oxford), ("soir", T["s14a"] - .20, p_soir), ("sortie2", T["s15a"] - .62, p_sortie2), ("ordre", T["s15b"] - .14, p_ordre), ("moi", T["s16a"] - .16, p_moi), ("matin", T["s16b"] - .14, p_matin), ("devine", T["s17a"] - .14, p_devine), ("tous", T["s17b"] - .16, p_tous),
         ("medecin", T["s17c"] - .14, p_medecin), ("toi", T["s18a"] - .20, p_toi), ("fin", T["fin"] - .30, MO.fin)], {"chante", "note", "douze", "faible", "peur", "carnet", "dehors", "poignet", "oxford", "soir"})
def bruits():
    """(nom, instant, volume) ; une seule cloche, sur la bonne réponse"""
    t, M = C, mot; F = [("souffle", .02, .3), ("pop", M("s01a", "quarante-deux") - .1, .45), ("swish", t["crois"], .16), ("swish", t["forme"], .16), ("swish", t["avant"], .16), ("tele", t["allons"] + .15, .5), ("souffle", t["allons"] + .9, .42)] + [("pop", t["note"] + .7 * i, .10) for i in range(0)]
    F += [("swish", t["note"], .18), ("pop", M("s04a", "carnet") - .2, .4)] + [("toc", M("s04a", "note") - .1 + .22 * i, .2) for i in range(5)] + [("swish", t["douze"], .16), ("pop", M("s05a", "Quatre") - .1, .5), ("boing", T["s06a"], .24), ("souffle", M("s07a", "nuit") - .4, .3), ("pop", M("s07a", "peur"), .4), ("souffle", t["quoi"] + .05, .42), ("swish", t["toi_aussi"], .16)]
    F += [("pop", M("s08b", "montre") - .3, .4), ("swish", t["quiz"], .16), ("ding", T["s10a"] + .10, .42), ("pop", T["s10a"] + 1.0, .5), ("tele", t["entree2"] + .02, .4), ("souffle", t["entree2"] + .3, .42), ("swish", M("s11a", "ouvre"), .24)] + [("pop", M("s11a", "notes") - .05 + .22 * i, .36) for i in range(4)] + [("toc", T["s12a"], .6)] + [("pas", T["s12a"] + .55 + .12 * i, .34) for i in range(8)]
    F += [("pop", M("s13a", "poignet") - .25, .5), ("pop", M("s13b", "fausses") - .1, .4), ("pop", M("s13b", "fausses") + .15, .4), ("toc", M("s13b", "fausses") + .45, .5), ("toc", M("s13b", "fausses") + .7, .5), ("pop", M("s13b", "63") - .1, .45), ("pop", M("s14a", "fatigués"), .4), ("toc", M("s14a", "inventée") - .35, .7), ("souffle", t["sortie2"] + .05, .42)]
    return F + [("swish", t["ordre"], .16), ("pop", M("s15b", "toi") - .4, .42), ("pop", M("s15b", "ensuite") - .1, .42), ("swish", t["moi"], .16), ("swish", t["matin"], .16), ("pop", M("s16b", "sens") - .5, .42), ("pop", M("s16b", "après") - .4, .42), ("swish", t["devine"], .16), ("pop", M("s17a", "devine") - .1, .42), ("toc", M("s17a", "tromper") - .4, .6), ("swish", t["tous"], .16), ("swish", t["medecin"], .16), ("pop", M("s17c", "médecin") - .3, .45), ("swish", t["toi"], .16), ("pop", t["toi"] + .25, .4), ("tele", t["fin"] + .3, .35)]
def couverture():
    """le mouton affalé, la note géante"""
    c = C["epuise"]; t = 1.2; im, m, z = salon(t, c, 4., "affale", 0); m_affale(im, m, z, t, -3., [(-3., "tete")], [(-3., "bas")], muet="o", yeux="choc", amp=0, oreilles_=10); g = np.linspace(0, 1, H)[:, None, None]; im *= 1 - .5 * np.clip((.30 - g) / .30, 0, 1); HB.tourne(im, X.montre(42, 400), 850, 400, 1, 7)
    HB.tourne(im, HB.texte("ET SI C’ÉTAIT ELLE", 138, (255, 255, 255), 15), 540, 1345, 1, -3); HB.tourne(im, HB.texte("QUI TE FATIGUE ?", 138, HB.JAUNE, 16), 540, 1485, 1, -3); HB.tourne(im, HB.carte(420, 92, (("ÉPISODE 40", 62, (255, 255, 255), 45),), HB.ROUGE), 540, 1740, 1); return im
if __name__ == "__main__":
    if ARGS[:1] == ["--images"]: planche([float(x) for x in ARGS[1].split(",")], ARGS[2], int(ARGS[3]) if len(ARGS) > 3 else 6, float(ARGS[4]) if len(ARGS) > 4 else .3)
