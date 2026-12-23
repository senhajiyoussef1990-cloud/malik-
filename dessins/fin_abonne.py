"""Écran de fin YouTube « Abonne-toi » en dessin animé (6 s, 60 i/s) → outils_commun/fin_abonne_da.mp4 ; il enchaîne sur le plan final (même cadrage).
usage : python fin_abonne.py --images t1,t2,.. sortie.jpg | --part w | (rien : rendu)"""
import sys; A2 = sys.argv[1:]; sys.argv = sys.argv[:1]
from ep99_nb import *
D2 = 6.; CLIC = 2.05
@functools.lru_cache(None)
def cloche():
    im, d, k = HB.toile(120, 130); I = HB.ENCRE + (255,); J_ = HB.JAUNE + (255,); d.ellipse([46 * k, 98 * k, 74 * k, 124 * k], fill=J_, outline=I, width=6 * k); d.ellipse([50 * k, 4 * k, 70 * k, 24 * k], fill=J_, outline=I, width=6 * k)
    p = [(60 + 34 * math.sin(a_), 50 - 34 * math.cos(a_)) for a_ in np.linspace(-1.5, 1.5, 20)]; p = p + [(97, 84), (110, 102), (10, 102), (23, 84)]; p = [(x * k, y * k) for x, y in p]; d.polygon(p, fill=J_); d.line(p + p[:2], fill=I, width=6 * k, joint="curve"); return HB.fini(im)
@functools.lru_cache(None)
def curseur():
    im, d, k = HB.toile(76, 100); p = [(8, 6), (8, 78), (26, 62), (38, 92), (52, 86), (40, 57), (64, 55)]; p = [(x * k, y * k) for x, y in p]; d.polygon(p, fill=(255, 255, 255, 255)); d.line(p + p[:2], fill=HB.ENCRE + (255,), width=6 * k, joint="curve"); return HB.fini(im)
@functools.lru_cache(None)
def bouton(fait):
    im, d, k = HB.toile(430, 120); d.rounded_rectangle([6 * k, 6 * k, 424 * k, 114 * k], 30 * k, fill=((46, 125, 80) if fait else (214, 34, 34)) + (255,), outline=HB.ENCRE + (255,), width=7 * k); d.text(((188 if fait else 215) * k, 58 * k), "ABONNÉ" if fait else "S’ABONNER", font=HB.police(HB.OSW, 70 * k), fill=(255, 255, 255, 255), anchor="mm")
    if fait: d.line([(322 * k, 60 * k), (344 * k, 82 * k), (384 * k, 36 * k)], fill=(255, 255, 255, 255), width=12 * k, joint="curve")
    return HB.fini(im)
_acteur = acteur; POSE = {}
def releve():
    """pose des personnages à la dernière image du film (plan « fin » à RACC) : l'écran de fin en part"""
    global acteur
    import ep99_nb as N9; v = N9.acteur; N9.acteur = lambda im, m, z, q, x, y, k, t, L, R, b, e, *a: POSE.__setitem__(q, (L[0], R[0], a))
    try: p_fin(RACC)
    finally: N9.acteur = v
RACC = TOTAL - .45; DEPART = {}
def acteur(im, m, z, q, x, y, k, u, L, R, bouche, yeux, *a):
    """même personnage, mais l'écart avec la pose finale du film s'efface en douceur (aucun saut au raccord)"""
    if not POSE: releve()
    if q not in DEPART:
        if u: image_fin(0.)
        else: DEPART[q] = (L[0], R[0], a)
    e = math.exp(-5 * u) * (1 - ss(seg(u, .6, 1.2))); f = lambda v, p, d: tuple(i + (j - l) * e for i, j, l in zip(v, p, d)); P, D = POSE[q], DEPART[q]
    _acteur(im, m, z, q, x, y, k, u, (f(L[0], P[0], D[0]), L[1]), (f(R[0], P[1], D[1]), R[1]), bouche, yeux, *f(a, P[2], D[2]))
def image_fin(u):
    z = 1 + .012 * (RACC - C["fin"]) + .01 * (1 - math.exp(-1.2 * u)); im, m = cadre_nb(tele(), z, 540, 930); n = rayons(u + RACC, 12, 214, 150, .16); n[:] = n * .92
    if u < .16: [HB.tourne(n, l, 540, 960 + y, 1 - ss(seg(u, 0, .17)), -2) for l, y in logo()]
    im = dans_ecran(im, m, z, HB.film(n, u + RACC), z * (ECRAN[2] - ECRAN[0]) * KT / 1080 * 1.08); X, Y = m((ECRAN[0] + ECRAN[2]) / 2 * KT, (ECRAN[1] + ECRAN[3]) / 2 * KT); ok = u >= CLIC; r = u - CLIC
    HB.tourne(im, HB.texte("ABONNE-TOI !", 104, HB.JAUNE, 12), X, Y - 150, HB.ressort(seg(u, .12, .5)), -2 + .8 * math.sin(u * 4)); k = HB.ressort(seg(u, .45, .85)) * (1 - .10 * math.sin(math.pi * seg(r, -.06, .16)) + .05 * math.sin(math.pi * seg(r, .16, .40))); dx = -44 * ss(seg(r, .02, .3)); HB.tourne(im, bouton(ok), X + dx, Y - 12, k)
    if r > .12: HB.tourne(im, cloche(), X + 232, Y - 12, .92 * HB.ressort(seg(r, .12, .5)), 20 * math.sin((r - .3) * 26) * math.exp(-1.5 * max(0, r - .3)) if r > .3 else 0, 1, None)
    f = lambda v: cles(v, (0, 6), (.4, 1), (.9, 4), (1.5, 0), (CLIC, 2), (CLIC + .25, 7), (CLIC + .7, 3), (3.6, 5), (4.4, 1), (5.2, 5), (6, 3)); g = lambda v: cles(v, (0, 3), (.5, -4), (1.1, 2), (1.8, -4), (CLIC + .1, -5), (CLIC + .4, 6), (CLIC + .8, -3), (CLIC + 1.2, 5), (4, -2), (4.7, 4), (5.4, -2), (6, 3)); o = retard(g, u, g=3); w = 16 * math.sin(u * 8.4) * ss(seg(r, .1, .4))
    acteur(im, m, z, "mouton", 838, 1985, .92, u, (canal(u, [(0, (119, 130, 206, 80, 195)), (CLIC, (119, 130, 206, 80, 195)), (CLIC + .25, (130, 130, 218, 80, 205)), (CLIC + .5, (118, 130, 205, 80, 194)), (CLIC + .8, (128, 130, 215, 80, 203)), (4.0, (120, 130, 207, 80, 196)), (6, (122, 130, 208, 80, 197))]), "m_grille"), ((22 + w * .15, 108, 294 + w, 90, 306 + w * 1.4), "m_ouverte"), "sourire", paupiere(u, .7, 2.0, 3.7, 5.1) or "base", .7 * math.sin(u * 2.4), g(u), o, o)
    Rb = canal(u, [(0, (60, 130, 297, 112, 289)), (.3, (62, 130, 294, 111, 286)), (.55, (46, 130, 284, 118, 276)), (.8, (52, 130, 292, 114, 284)), (CLIC - .1, (50, 130, 289, 115, 281)), (CLIC + .02, (44, 130, 280, 120, 272)), (CLIC + .2, (54, 130, 295, 113, 288)), (3.2, (52, 130, 292, 114, 284)), (4, (56, 130, 296, 112, 288)), (6, (53, 130, 293, 113, 286))]); y = "clin" if .25 < r < .95 else paupiere(u, .9, 3.9, 5.4) and "yeux" or "camera"
    acteur(im, m, z, "renard", 262, 2010, .98, u, ((95, 156, 94, 138, 93), "r_repos"), (Rb, "r_doigt"), "base", y, .5 * math.sin(u * 1.9), f(u))
    if 1.05 < u < 2.75: v = ss(seg(u, 1.05, 1.9)); q = 1 - ss(seg(u, 2.45, 2.75)); HB.tourne(im, curseur(), X + 330 - 235 * v, Y + 300 - 262 * v, 1 - .14 * math.sin(math.pi * seg(r, -.10, .10)), 0, q)
    return im
if __name__ == "__main__":
    if A2[:1] == ["--images"]: cv2.imwrite(A2[2], np.hstack([cv2.resize(image_fin(float(t)).clip(0, 255).astype(np.uint8), None, fx=.33, fy=.33, interpolation=cv2.INTER_AREA) for t in A2[1].split(",")])); sys.exit()
    TM = f"{ICI}/sortie/fin"; os.makedirs(TM, exist_ok=True); N = int(D2 * 60)
    if A2[:1] == ["--part"]:
        cv2.setNumThreads(1); w = int(A2[1]); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "60", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "12", "-pix_fmt", "yuv420p", "-threads", "1", f"{TM}/{w}.mp4"], stdin=subprocess.PIPE)
        for i in range(N * w // 4, N * (w + 1) // 4): p.stdin.write(image_fin(i / 60).clip(0, 255).astype(np.uint8).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "--part", str(w)]) for w in range(4)]; assert not any([p.wait() for p in ps]); open(f"{TM}/l.txt", "w").write("".join(f"file '{w}.mp4'\n" for w in range(4)))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", f"{TM}/l.txt", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{R}/outils_commun/fin_abonne_da.mp4"], check=True)
