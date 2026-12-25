"""Fin des épisodes animés par Grok : titre de la série dans la télé (plan final) et écran YouTube « Abonne-toi » (6 s), le renard seul devant la télé.
usage : /root/venvs/img/bin/python fin_grok.py <épisode> <vidéo.mp4> <vidéo_YouTube.mp4>      | --images <épisode> t1,t2,… sortie.jpg"""
import sys; A2 = sys.argv[1:]; sys.argv = sys.argv[:1]
import math, os, json, subprocess, functools, cv2, numpy as np
from moteur import HB, ss, seg, W, H
D2, CLIC = 6., 2.05
# selon le dessin de fin : centre de l'écran de télé ; « Abonne-toi » (x, y, taille) ; bouton (x, y, échelle) ; cloche (x, y)
LIEU = {"fin": ((910, 955), (540, 215, 150), (500, 395, 1.), (815, 392)), "fin2": ((874, 1062), (540, 165, 140), (800, 345, .86), (1003, 470))}
@functools.lru_cache(None)
def dessin(ep):
    """« fin » (renard assis) ou « fin2 » (renard debout), selon le plan qui porte la phrase de fin"""
    import grok_plans as GP; L = json.load(open("../Grok/ordres.json")); e, n = GP.emprunts(ep).get(91) or max((o["episode"], o["plan"]) for o in L if o["episode"] == ep); return next(o for o in L if (o["episode"], o["plan"]) == (e, n))["image"].split("/")[-1][:-4]
def lieu(ep): return LIEU[dessin(ep)]
def titre_tv(im, u, ep):
    """« Ne suis pas les moutons » s'allume dans la télé, u secondes après le début de la phrase"""
    (TVX, TVY), *_ = lieu(ep)
    for l, y, d in ((texte_tv("NE SUIS PAS"), -23, .1), (texte_tv("LES MOUTONS"), 23, .24)): HB.tourne(im, l, TVX, TVY + y, HB.ressort(seg(u, d, d + .4)), -2)
@functools.lru_cache(None)
def texte_tv(m): return HB.texte(m, 37, (250, 250, 250), 6)
@functools.lru_cache(None)
def cloche():
    im, d, k = HB.toile(120, 130); I = HB.ENCRE + (255,); J_ = HB.JAUNE + (255,); d.ellipse([46 * k, 98 * k, 74 * k, 124 * k], fill=J_, outline=I, width=6 * k); d.ellipse([50 * k, 4 * k, 70 * k, 24 * k], fill=J_, outline=I, width=6 * k)
    p = [(60 + 34 * math.sin(a), 50 - 34 * math.cos(a)) for a in np.linspace(-1.5, 1.5, 20)] + [(97, 84), (110, 102), (10, 102), (23, 84)]; p = [(x * k, y * k) for x, y in p]; d.polygon(p, fill=J_); d.line(p + p[:2], fill=I, width=6 * k, joint="curve"); return HB.fini(im)
@functools.lru_cache(None)
def curseur():
    im, d, k = HB.toile(76, 100); p = [(8, 6), (8, 78), (26, 62), (38, 92), (52, 86), (40, 57), (64, 55)]; p = [(x * k, y * k) for x, y in p]; d.polygon(p, fill=(255, 255, 255, 255)); d.line(p + p[:2], fill=HB.ENCRE + (255,), width=6 * k, joint="curve"); return HB.fini(im)
@functools.lru_cache(None)
def bouton(ok): return HB.carte(470, 124, (("ABONNÉ" if ok else "S’ABONNER", 74, (255, 255, 255), 61),), (46, 125, 80) if ok else HB.ROUGE)
def suite(I, ep=39):
    """après la dernière image du film : le renard repose la main, attend, refait son clin d'œil, puis attend encore"""
    N = len(I) - 1
    if dessin(ep) == "fin2":                                                                                  # debout : clignement (172), puis il se touche la tempe (95) et baisse le bras (130)
        g = list(range(N, 171, -1)) + list(range(172, N + 1)); t = [130] * 3 + list(range(130, 98, -1)) + [98] * 8 + list(range(98, 131)) + [130] * 4; return N, g + t + g + t
    p = lambda i: cv2.resize(i, (176, 320), interpolation=cv2.INTER_AREA).astype(np.float32); r = min(range(118, 152), key=lambda k: np.abs(p(I[k]) - p(I[N])).mean()); b = r - 22
    return r, [N] + list(range(r, b, -1)) + list(range(b, N + 1)) + (list(range(r, b, -1)) + list(range(b, r))) * 3
def panneau(im, u, ep):
    _, (ax, ay, at), (bx, by, be), (cx, cy) = lieu(ep); r = u - CLIC; HB.tourne(im, HB.texte("ABONNE-TOI !", at, HB.JAUNE, 17), ax, ay, HB.ressort(seg(u, .12, .5)), -2 + .8 * math.sin(u * 4)); k = HB.ressort(seg(u, .45, .85)) * (1 - .10 * math.sin(math.pi * seg(r, -.06, .16)) + .05 * math.sin(math.pi * seg(r, .16, .40)))
    if k > .02: HB.tourne(im, bouton(r >= 0), bx, by, k * be, 0)
    if r > .12: HB.tourne(im, cloche(), cx, cy, .95 * HB.ressort(seg(r, .12, .5)), 20 * math.sin((r - .3) * 26) * math.exp(-1.5 * (r - .3)) if r > .3 else 0)
    if 1.05 < u < 2.75: v = ss(seg(u, 1.05, 1.9)); HB.tourne(im, curseur(), bx + 460 - 330 * v, by + 305 - 265 * v, 1 - .14 * math.sin(math.pi * seg(r, -.10, .10)), 0, 1 - ss(seg(u, 2.45, 2.75)))
if __name__ == "__main__":
    from assemble_clips_outils import agrandi
    import grok_plans as GP
    im_ = A2[0] == "--images"; ep = int(A2[im_]); e_, n_ = GP.emprunts(ep).get(91) or max((o["episode"], o["plan"]) for o in json.load(open("../Grok/ordres.json")) if o["episode"] == ep); f = next(x for x in (f"grok/{e_}_plan_{n_:02d}_corrige.mp4", f"../Grok/episode_{e_}/videos/plan_{n_:02d}.mp4") if os.path.exists(x)); c = cv2.VideoCapture(f); I = []
    while True:
        ok, i = c.read()
        if not ok: break
        I.append(i)
    r, S = suite(I, ep); print(f, len(I), "images, raccord sur", r); G = {}
    def image(u):
        q = u * 24; i = int(q); n = S[min(i, len(S) - 1)]
        if n not in G: G[n] = agrandi(I[n])
        o = G[n].copy()
        for j in range(max(1, i - 4), i + 1):                                                                 # raccords de pose fondus sur 5 images
            if abs(S[j] - S[j - 1]) > 1: a = (q - j + 1) / 6; b = min(S[j - 1] + 0, len(I) - 1); G.setdefault(b, agrandi(I[b])); o = o * a + G[b] * (1 - a)
        titre_tv(o, 9, ep); panneau(o, u, ep); return o
    if im_: cv2.imwrite(A2[3], np.hstack([cv2.resize(image(float(t)).clip(0, 255).astype(np.uint8), None, fx=.33, fy=.33, interpolation=cv2.INTER_AREA) for t in A2[2].split(",")])); sys.exit()
    E = f"/tmp/claude-0/s/045238460676/scratchpad/abonne{ep}.mp4"; w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "60", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-qp", "12", "-pix_fmt", "yuv420p", E], stdin=subprocess.PIPE)
    for k in range(int(D2 * 60)): w.stdin.write(image(k / 60).clip(0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); assert w.wait() == 0; st = "aformat=channel_layouts=stereo:sample_rates=48000"
    fc = (f"[0:v]fps=60,format=yuv420p,setsar=1[v0];[1:v]fps=60,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];[0:a]{st}[a0];[2:a]volume=.5,adelay=2050:all=1,{st}[d];[3:a]volume=.35,adelay=100:all=1,{st}[s];[d][s]amix=inputs=2:normalize=0,apad,atrim=0:{D2}[a1];[a0][a1]concat=n=2:v=0:a=1[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", A2[1], "-i", E, "-i", "../outils_commun/sfx_pop.wav", "-i", "../neuf99/audio/sfx_swish.wav", "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-maxrate", "8M", "-bufsize", "14M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", A2[2]], check=True)
