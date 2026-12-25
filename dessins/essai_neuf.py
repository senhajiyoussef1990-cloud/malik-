"""Essai du nouveau rendu : le début de l'épisode 39 en scènes entières. usage : python essai_neuf.py --images t1,t2,… sortie.jpg [colonnes] [échelle]  |  --video t0 t1 sortie.mp4"""
import sys; ARGN = sys.argv[1:]
from moteur import *
import moteur as MO, subprocess
from scene_vivante import Scene, Perso
charge("numero", [("s01a", .30), ("s01b", .20), ("s02a", .24), ("s02b", .22)] + [("fin", .80)], "MON NOUVEAU NUMÉRO", "coucou… c’est qui, « moi » ?")
FORME = {"F": "base", "M": "mi", "I": "mi", "O": "o", "A": "a", None: "base", "R": "base"}
def bouche(k, t): return FORME[PA.forme(LEV[k], t - T[k]) if T[k] - .02 <= t < fin_de(k) + .1 else None]
def jeu(t, c, k=None, g=1, amp=1., base=0., bras=(), regard=None):
    """pose d'un personnage : la tête marque les mots, le menton descend un peu sur les accents, les oreilles suivent avec un retard, l'avant-bras bat la phrase"""
    f = tete(k, c, amp, base, g); o = retard(f, t); ac = accents(k) if k else []
    h = sum(3.2 * amp * math.exp(-((t - a_ - .10) / .10) ** 2) for a_ in ac); b = [kk * sum((1 if i % 2 == 0 else -.7) * math.exp(-((t - a_ - .13) / .16) ** 2) for i, a_ in enumerate(ac)) for kk in bras]
    return dict(bouche=bouche(k, t) if k else "base", yeux="yeux" if bat(t, c, c + 30, g) == "yeux" else (regard(t) if regard else "base"), tete=f(t), hoche=h, oreilles=(-o * .8, -o * .8), membres=b)
A_MOU = Perso("sA_duo", "mouton", (300, 425, 468, 468), [(380, 380), (768, 380), (768, 600), (700, 640), (655, 664), (612, 668), (590, 670), (565, 672), (548, 668), (520, 660), (440, 640), (380, 600)], (576, 684), (440, 435, 270),
              [(512, 632), (540, 632), (548, 645), (545, 658), (520, 656), (508, 646)], [(492, 568), (584, 568), (588, 622), (560, 625), (500, 616)], [([(425, 575), (492, 575), (498, 600), (492, 622), (425, 625)], (496, 598)), ([(630, 570), (720, 580), (720, 640), (626, 625)], (626, 592))],
              [([(370, 700), (470, 700), (500, 745), (512, 770), (505, 815), (470, 815), (440, 790), (370, 795)], (520, 790), 9)])
A_REN = Perso("sA_duo", "renard", (70, 445, 330, 330), [(60, 430), (340, 430), (340, 640), (268, 655), (240, 664), (205, 660), (180, 652), (110, 645), (60, 620)], (222, 690), (100, 452, 230), [(190, 600), (300, 600), (300, 640), (190, 640)], [(190, 545), (280, 545), (280, 592), (190, 592)],
              [([(112, 465), (165, 500), (188, 535), (150, 570), (110, 520)], (165, 545)), ([(205, 450), (262, 450), (262, 530), (205, 525)], (232, 528))])
SA = Scene("sA_duo", A_REN, A_MOU)
C = {"A": 0., "B": T["s01b"] - .14, "C": T["s02a"] - .16, "FIN": T["s02b"] - .14}
def plan_A(t): c, d = C["A"], C["B"] - C["A"]; u = (t - c) / d; return SA.image([jeu(t, c, None, 11, .8), jeu(t, c, "s01a", 10, 1.5, bras=(6.,))], 1.05 + .07 * u, .54, .52 - .01 * u)
ST_ = HB.SousTitres([(T[k], MOTS[k]) for k in ("s01a", "s01b", "s02a")])
def image_(t):
    n = [k for k in ("A", "B", "C") if t >= C[k] - 1e-6][-1]; im = globals()[f"plan_{n}"](t).astype(np.float32); ST_.pose(im, t); return im
def octets(t): return image_(t).clip(0, 255).astype(np.uint8).tobytes()
if __name__ == "__main__":
    if ARGN[0] == "--images":
        ts = [float(x) for x in ARGN[1].split(",")]; n = int(ARGN[3]) if len(ARGN) > 3 else 4; e = float(ARGN[4]) if len(ARGN) > 4 else .4; v = [cv2.resize(image_(t).clip(0, 255).astype(np.uint8), None, fx=e, fy=e, interpolation=cv2.INTER_AREA) for t in ts]
        while len(v) % n: v.append(np.zeros_like(v[0]))
        cv2.imwrite(ARGN[2], np.vstack([np.hstack(v[i:i + n]) for i in range(0, len(v), n)]))
    if ARGN[0] == "--morceau":                                           # --morceau t0 n fps sortie.mp4 : n images muettes
        t0, n, fps, so = float(ARGN[1]), int(ARGN[2]), int(ARGN[3]), ARGN[4]; cv2.setNumThreads(1)
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", so], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(octets(t0 + i / fps))
        p.stdin.close(); p.wait(); print("ok", so)
