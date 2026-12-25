#!/usr/bin/env python3
"""Fabrique une vidéo de bruit blanc (son, image, miniature, textes YouTube).

  python bruits/fabriquer.py --liste
  python bruits/fabriquer.py lune-bebe                 # vidéo complète (8 h)
  python bruits/fabriquer.py lune-bebe --duree 2m      # extrait
  python bruits/fabriquer.py --miniatures              # toutes les miniatures

Tout est synthétisé ici : aucun enregistrement ni image de tiers.
"""
import argparse, json, re, subprocess, sys, wave, zlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ICI = Path(__file__).resolve().parent
SR = 48000
BOUCLE_SON = 600            # s ; doit rester un multiple de 60
L, H, IPS, N = 1920, 1080, 20, 1920   # N images = 96 s : 1 px de nuage par image
SONIE = -23.0               # LUFS visés


# ---------------------------------------------------------------- son
# Le bruit est mis en forme par FFT : le signal est donc périodique et la
# boucle se referme sans aucun raccord audible.
def filtrer(x, gain):
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(np.fft.rfft(x) * gain(np.maximum(f, 1.0)), len(x)).astype(np.float32)


def norme(x):
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-12)


def pb(f, fc, n=2): return 1 / np.sqrt(1 + (f / fc) ** (2 * n))
def ph(f, fc, n=2): return 1 / np.sqrt(1 + (fc / f) ** (2 * n))


def poser(piste, i, grain):
    piste[(i + np.arange(len(grain))) % len(piste)] += grain


def son_canal(nom, n, r, commun):
    """Un canal ; `commun` est un tirage partagé (événements identiques à G et D)."""
    b = lambda g: norme(filtrer(r.standard_normal(n).astype(np.float32), g))
    t = np.arange(n) / SR
    duree = n / SR
    if nom == "blanc":
        return b(lambda f: ph(f, 40) * pb(f, 12000))
    if nom == "blanc-doux":
        return b(lambda f: ph(f, 400, 3) * pb(f, 3000, 1) * pb(f, 8000))
    if nom == "rose":
        return b(lambda f: f ** -0.5 * ph(f, 35) * pb(f, 12000))
    if nom == "brun":
        return b(lambda f: f ** -1.0 * ph(f, 45) * pb(f, 5000))
    if nom == "ventilateur":
        souffle = b(lambda f: f ** -0.7 * ph(f, 50) * pb(f, 3500))
        pale = 1 + 0.10 * np.sin(2 * np.pi * 24 * t)
        moteur = sum(a * np.sin(2 * np.pi * h * t) for h, a in ((100, .10), (200, .05), (300, .02)))
        return souffle * pale + moteur
    if nom == "pluie":
        fond = b(lambda f: f ** -0.35 * ph(f, 250, 1) * pb(f, 9000))
        lent = 1 + 0.12 * norme(filtrer(r.standard_normal(n), lambda f: (f <= 1.0) * 1.0)).clip(-2, 2)
        gouttes = np.zeros(n)
        for _ in range(int(duree * 14)):
            d = r.uniform(.004, .02); g = np.arange(int(d * 5 * SR)) / SR
            poser(gouttes, r.integers(n), r.lognormal(0, .6) * np.sin(2 * np.pi * r.uniform(700, 3800) * g)
                  * np.exp(-g / d) * np.minimum(g / .001, 1))
        return fond * lent + 0.35 * norme(gouttes)
    if nom == "vagues":
        env = np.zeros(n)
        i = 0.0
        while i < duree - 5:
            monte, tombe = commun.uniform(2.5, 4), commun.uniform(5, 8)
            g = np.arange(int((monte + tombe) * SR)) / SR
            e = np.where(g < monte, np.sin(np.pi / 2 * g / monte) ** 2, np.cos(np.pi / 2 * (g - monte) / tombe) ** 2)
            poser(env, int(i * SR), e * commun.uniform(.6, 1))
            i += commun.uniform(7, 11)
        grave = b(lambda f: f ** -0.8 * ph(f, 45) * pb(f, 900))
        ecume = b(lambda f: f ** -0.25 * ph(f, 300, 1) * pb(f, 7000))
        return grave * (.35 + .5 * env) + ecume * (.04 + .8 * env ** 1.8)
    if nom == "cocon":
        fond = b(lambda f: f ** -0.9 * ph(f, 45) * pb(f, 500))
        coeur = np.zeros(n); flux = np.zeros(n)
        g = np.arange(int(.35 * SR)) / SR
        for k in range(int(duree * 66 / 60)):       # 66 battements/min
            i = round(k * 60 / 66 * SR)
            for dec, amp, fr in ((0, 1, 58), (.30, .65, 75)):
                poser(coeur, i + int(dec * SR), amp * np.sin(2 * np.pi * fr * g) * np.exp(-g / .06) * np.minimum(g / .012, 1))
            poser(flux, i, np.sin(np.pi * g / g[-1]) ** 2)
        souffle = b(lambda f: ph(f, 120) * pb(f, 420))
        return fond * .8 + 3.0 * coeur + .35 * souffle * flux
    raise SystemExit(f"Son inconnu : {nom}")


def sonie(x):
    """Sonie approchée (pondération K dans le domaine fréquentiel)."""
    f = np.maximum(np.fft.rfftfreq(len(x), 1 / SR), 1)
    k2 = (ph(f, 38) * (1 + .585 * f ** 2 / (f ** 2 + 1500 ** 2))) ** 2
    p = sum(2 * np.sum(np.abs(np.fft.rfft(c)) ** 2 * k2) / len(c) ** 2 for c in x.T)
    return -0.691 + 10 * np.log10(p)


def ecrire_son(nom, chemin):
    graine = zlib.crc32(nom.encode())
    n = BOUCLE_SON * SR
    x = np.stack([son_canal(nom, n, np.random.default_rng([graine, c]), np.random.default_rng(graine))
                  for c in (0, 1)], 1)
    x *= 10 ** ((SONIE - sonie(x)) / 20)
    crete = np.abs(x).max()
    if crete > .85:
        x *= .85 / crete
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).round().astype("<i2").tobytes())


# ---------------------------------------------------------------- image
# Tout mouvement fait un nombre entier de cycles en N images : boucle parfaite.
Y, X = np.mgrid[0:H, 0:L].astype(np.float32)
TAU = 2 * np.pi


def rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)


def degrade(haut, bas, p=1.0):
    return rgb(haut) + (rgb(bas) - rgb(haut)) * ((Y / H) ** p)[..., None]


def lueur(cx, cy, s): return np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * s * s))


def disque(cx, cy, r): return np.clip(r - np.hypot(X - cx, Y - cy) + .5, 0, 1)


def texture(r, ex, ey):
    """Texture nuageuse, périodique horizontalement."""
    fy, fx = np.fft.fftfreq(H)[:, None], np.fft.rfftfreq(L)[None]
    k = np.sqrt((fx * ex) ** 2 + (fy * ey) ** 2)
    s = np.fft.irfft2(np.fft.rfft2(r.standard_normal((H, L))) / (1 + k ** 2) ** 1.4, (H, L))
    return np.clip((s - s.mean()) / s.std() * .35 + .25, 0, 1).astype(np.float32)


class Etoiles:
    def __init__(self, r, nb, ymax):
        self.p = [(int(r.uniform(4, L - 5)), int(r.uniform(4, ymax)), r.uniform(.5, 1.5), r.uniform(50, 200),
                   int(r.integers(4, 16)), r.uniform(0, TAU)) for _ in range(nb)]
        g = np.mgrid[-4:5, -4:5]
        self.g = {i: np.exp(-(g[0] ** 2 + g[1] ** 2) / (2 * (i / 10) ** 2))[..., None] for i in range(5, 16)}

    def poser(self, im, k, masque=None):
        for x, y, s, a, c, ph0 in self.p:
            if masque is not None and masque[y, x] > .3: continue
            v = a * (.6 + .4 * np.sin(TAU * c * k / N + ph0))
            im[y - 4:y + 5, x - 4:x + 5] += v * self.g[max(5, int(s * 10))] * np.array([.9, .95, 1])


def scene_lune(r, c):
    ciel = degrade(c[0], c[1], 1.3)
    cx, cy = 1370, 360
    croissant = disque(cx, cy, 135) * (1 - disque(cx - 62, cy - 34, 122))
    halo = lueur(cx, cy, 300)
    ciel += halo[..., None] * rgb(c[2]) * .22
    et = Etoiles(r, 170, H * .8)
    zone = disque(cx, cy, 160)
    nuage = texture(r, 1100, 200) * np.clip((Y / H - .45) / .5, 0, 1)
    teinte = rgb(c[2]) * .42
    def image(k):
        im = ciel.copy()
        et.poser(im, k, zone)
        im += croissant[..., None] * (rgb(c[2]) - im) * (.94 + .04 * np.sin(TAU * 8 * k / N))
        n = np.roll(nuage, k, 1)[..., None]
        return im + n * (teinte - im * .3)
    return image


def scene_mer(r, c):
    hz = int(H * .58)
    cx, cy = 960, 330
    base = degrade(c[0], c[1], .9)
    base += lueur(cx, cy, 330)[..., None] * rgb(c[2]) * .25
    lune = disque(cx, cy, 92)[..., None]
    base += lune * (rgb(c[2]) * .95 - base)
    prof = np.clip((Y - hz) / (H - hz), 0, 1)
    eau = (Y >= hz)[..., None]
    mer = rgb(c[1]) * .55 * (1 - prof[..., None]) + rgb(c[0]) * .8 * prof[..., None]
    base = np.where(eau, mer, base)
    et = Etoiles(r, 120, hz - 20)
    zone = disque(cx, cy, 120)
    refl = []
    for _ in range(520):
        p = r.uniform(0, 1) ** 1.5
        refl.append((cx + r.normal(0, 45 + 210 * p), hz + 3 + p * (H - hz - 12), 10 + 65 * p * r.uniform(.4, 1),
                     1 + 3.2 * p, int(r.integers(10, 34)), r.uniform(0, TAU), r.uniform(.3, 1), int(r.integers(3, 9))))
    def image(k):
        im = base.copy()
        et.poser(im, k, zone)
        cal = Image.new("L", (L, H - hz)); d = ImageDraw.Draw(cal)
        for x, y, w, h, cyc, p0, a, lent in refl:
            v = max(0, np.sin(TAU * cyc * k / N + p0)) * a
            if v < .03: continue
            x += 14 * np.sin(TAU * lent * k / N + p0); yy = y - hz
            d.ellipse((x - w, yy - h, x + w, yy + h), fill=int(210 * v))
        m = np.asarray(cal.filter(ImageFilter.GaussianBlur(1.6)), np.float32)[..., None] / 255
        im[hz:] += m * (rgb(c[2]) - im[hz:]) * .85
        return im
    return image


def scene_pluie(r, c):
    fond = degrade(c[0], c[1])
    couleurs = [rgb(x) for x in c[2:]]
    for _ in range(26):                        # lumières de ville floues
        x, y, ray = r.uniform(0, L), r.uniform(H * .42, H * .95), r.uniform(28, 85)
        d = np.hypot(X - x, Y - y)
        m = np.clip((ray - d) / 9, 0, 1) * (.75 + .25 * np.clip(d / ray, 0, 1))
        fond += m[..., None] * couleurs[int(r.integers(len(couleurs)))] * r.uniform(.12, .38)
    perles = Image.new("L", (L, H)); d = ImageDraw.Draw(perles)
    for _ in range(420):                       # gouttes posées sur la vitre
        x, y, s = r.uniform(0, L), r.uniform(0, H), r.lognormal(.9, .5)
        d.ellipse((x - s, y - s * 1.2, x + s, y + s * 1.2), fill=int(r.uniform(35, 110)))
    fond += np.asarray(perles.filter(ImageFilter.GaussianBlur(.9)), np.float32)[..., None] * .55
    traits = [(r.uniform(0, L), r.uniform(0, 1), int(r.integers(70, 120)), r.uniform(35, 90), int(r.uniform(18, 60)))
              for _ in range(130)]
    coule = [(r.uniform(0, L), r.uniform(0, 1), int(r.integers(2, 7)), r.uniform(2.5, 4.5), r.uniform(0, TAU)) for _ in range(22)]
    def image(k):
        cal = Image.new("L", (L, H)); d = ImageDraw.Draw(cal)
        for x, p0, cyc, lg, a in traits:
            y = ((p0 + cyc * k / N) % 1) * (H + 200) - 100
            d.line((x, y, x - lg * .08, y + lg), fill=a, width=2)
        for x, p0, cyc, s, q in coule:
            y = ((p0 + cyc * k / N) % 1) * (H + 400) - 100
            dx = 5 * np.sin(y / 70 + q)
            d.line((x + dx, y - 110, x + dx, y), fill=26, width=int(s))
            d.ellipse((x + dx - s, y - s * 1.4, x + dx + s, y + s * 1.4), fill=130)
        return fond + np.asarray(cal.filter(ImageFilter.GaussianBlur(1)), np.float32)[..., None] * .6
    return image


def scene_halo(r, c, cycles=16):
    fond = degrade(c[0], c[1])
    d = np.hypot(X - L / 2, Y - H / 2)
    poussiere = [(r.uniform(0, L), r.uniform(0, 1), int(r.integers(1, 4)), r.uniform(1, 3), r.uniform(0, TAU), int(r.integers(60, 170)))
                 for _ in range(70)]
    def image(k):
        s = .5 - .5 * np.cos(TAU * cycles * k / N)
        ray = 205 + 45 * s
        im = fond + (np.exp(-(d / (ray * 2)) ** 2) * (.38 + .16 * s))[..., None] * rgb(c[2])
        coeur = 1 / (1 + np.exp((d - ray) / 16))
        im += (coeur * (.30 + .28 * np.clip(d / ray, 0, 1) ** 2))[..., None] * rgb(c[3])
        cal = Image.new("L", (L, H)); t = ImageDraw.Draw(cal)
        for x, p0, cyc, sz, q, a in poussiere:
            y = H + 20 - ((p0 + cyc * k / N) % 1) * (H + 40)
            xx = x + 30 * np.sin(TAU * 2 * k / N + q)
            t.ellipse((xx - sz, y - sz, xx + sz, y + sz), fill=a)
        return im + np.asarray(cal.filter(ImageFilter.GaussianBlur(1.3)), np.float32)[..., None] / 255 * rgb(c[3]) * .7
    return image


def scene_ventilateur(r, c):
    cx, cy, ray = 960, 500, 330
    fond = degrade(c[0], c[1]) + lueur(cx, cy, 480)[..., None] * rgb(c[2]) * .20
    d, th = np.hypot(X - cx, Y - cy), np.arctan2(Y - cy, X - cx)
    pied = ((np.abs(X - cx) < 15) & (Y > cy + ray) & (Y < 980)).astype(np.float32)
    pied = np.maximum(pied, np.clip(1 - np.hypot((X - cx) / 190, (Y - 985) / 24), 0, .08) / .08)
    cadre = np.exp(-((d - ray) / 7) ** 2)
    for q in (.42, .62, .82): cadre = np.maximum(cadre, .32 * np.exp(-((d - ray * q) / 2) ** 2))
    fils = np.exp(-(np.sin(th * 18) * d / 18 / 1.6) ** 2) * (d < ray) * (d > 60) * .30
    cadre = np.maximum(np.maximum(cadre, fils), pied * .55)[..., None]
    moyeu = disque(cx, cy, 58)[..., None]
    zone = np.clip((ray - 18 - d) / 6, 0, 1) * np.clip((d - 40) / 30, 0, 1)
    def image(k):
        a = th - TAU * 40 * k / N + d / ray * .9        # 25 tours/min
        pale = zone * np.clip(.5 + 1.6 * np.cos(3 * a), 0, 1)
        im = fond + pale[..., None] * rgb(c[2]) * .42
        im += cadre * (rgb(c[3]) - im) * .75
        return im + moyeu * (rgb(c[3]) * .8 - im)
    return image


SCENES = {"lune": scene_lune, "mer": scene_mer, "pluie": scene_pluie, "halo": scene_halo, "ventilateur": scene_ventilateur}


def scene(v):
    r = np.random.default_rng(zlib.crc32(v["id"].encode()))
    f = SCENES[v["scene"]](r, v["couleurs"], **v.get("reglages", {}))
    trame = r.random((H, L, 1), np.float32)     # trame fixe : évite les bandes dans les sombres
    return lambda k: np.clip(f(k) + trame, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- montage
def ff(*a, **k): return subprocess.run(["ffmpeg", "-hide_banner", "-v", "error", "-y", *map(str, a)], check=True, **k)


X264 = ["-c:v", "libx264", "-preset", "medium", "-crf", "25", "-pix_fmt", "yuv420p", "-r", IPS,
        "-g", IPS * 8, "-maxrate", "1500k", "-bufsize", "3000k", "-video_track_timescale", 10240,
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
VERS709 = "scale=out_color_matrix=bt709:out_range=tv"


def ecrire_images(v, tmp):
    img = scene(v)
    p = subprocess.Popen(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{L}x{H}", "-r", str(IPS), "-i", "-", "-vf", VERS709, *map(str, X264), str(tmp / "scene.mp4")],
                         stdin=subprocess.PIPE)
    for k in range(N):
        p.stdin.write(img(k).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit("Échec de l'encodage de l'image")
    d = N / IPS
    ff("-i", tmp / "scene.mp4", "-vf", f"fade=t=out:st={d - 30}:d=30", *X264, tmp / "fondu.mp4")
    ff("-f", "lavfi", "-i", f"color=black:s={L}x{H}:r={IPS}:d={d}", *X264, tmp / "noir.mp4")


def monter(v, duree, noir, tmp, sortie):
    d = N / IPS
    total = int(-(-duree // d))
    avant = min(total, max(1, round(noir / d))) if noir else total
    suite = ["scene"] * avant + ["noir"] * (total - avant)
    if avant < total: suite[avant - 1] = "fondu"
    (tmp / "liste.txt").write_text("".join(f"file '{s}.mp4'\n" for s in suite))
    fin = min(60, duree / 6)
    ff("-f", "concat", "-i", tmp / "liste.txt", "-stream_loop", -1, "-i", tmp / "son.wav", "-map", "0:v", "-map", "1:a",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-af", f"afade=t=in:d=6,afade=t=out:st={duree - fin}:d={fin}",
       "-t", duree, "-movflags", "+faststart", sortie)


def police(taille, gras=True):
    for nom in (["Inter-Bold.otf", "Inter-Bold.ttf"] if gras else ["Inter-Medium.otf", "Inter-Medium.ttf"]) + \
               ["DejaVuSans-Bold.ttf" if gras else "DejaVuSans.ttf"]:
        try: return ImageFont.truetype(nom, taille)
        except OSError: pass
    raise SystemExit("Installez les polices : apt-get install fonts-inter fonts-dejavu")


def miniature(v, sortie):
    a = scene(v)(int(N * .53)).astype(np.float32)
    if v["scene"] in ("halo", "mer", "ventilateur"):       # sujet central : on le décale à droite du texte
        a = np.pad(a, ((0, 0), (460, 0), (0, 0)), "reflect")[:, :L]
    a = 255 * (a / 255) ** .78                             # plus lisible en petit
    a *= (1 - .62 * np.clip(1 - X / (L * .62), 0, 1) ** .8)[..., None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((1280, 720), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    lignes = v["miniature"]
    t = 270
    while max(d.textlength(l, font=police(t)) for l in lignes) > 760: t -= 4
    y = 360 - (len(lignes) * t * 1.08 + 100) / 2
    for l in lignes:
        d.text((64, y), l, font=police(t), fill="#ffffff"); y += t * 1.08
    d.text((68, y + 22), v["sous_titre"], font=police(72, False), fill=v["couleurs"][2])
    d.text((68, 640), "Lunora", font=police(34, False), fill="#ffffff")
    im.save(sortie, quality=92)


def secondes(s):
    m = re.fullmatch(r"(\d+(?:\.\d+)?)([hms])", s)
    if not m: raise argparse.ArgumentTypeError("exemples : 8h, 30m, 90s")
    return float(m[1]) * {"h": 3600, "m": 60, "s": 1}[m[2]]


def main():
    cat = json.loads((ICI / "catalogue.json").read_text())
    videos = {v["id"]: v for v in cat["videos"]}
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("video", nargs="?", choices=list(videos))
    a.add_argument("--duree", type=secondes, default=secondes("8h"))
    a.add_argument("--noir", type=secondes, default=None, help="passage à l'écran noir après cette durée (0s = jamais)")
    a.add_argument("--sortie", type=Path, default=Path("sortie"))
    a.add_argument("--liste", action="store_true"); a.add_argument("--miniatures", action="store_true")
    o = a.parse_args()
    if o.liste:
        for v in videos.values(): print(f"{v['id']:18} {v['titre']}")
        return
    o.sortie.mkdir(parents=True, exist_ok=True)
    if o.miniatures:
        for v in videos.values(): miniature(v, o.sortie / f"{v['id']}.jpg")
        return
    if not o.video: a.error("indiquez une vidéo, ou --liste")
    if o.duree < 10: a.error("durée minimale : 10s")
    v = videos[o.video]
    noir = secondes(v.get("noir", "5m")) if o.noir is None else o.noir
    tmp = o.sortie / f".travail-{v['id']}"; tmp.mkdir(exist_ok=True)
    print("1/4 son", flush=True); ecrire_son(v["son"], tmp / "son.wav")
    print("2/4 image (l'étape la plus longue)", flush=True); ecrire_images(v, tmp)
    print("3/4 montage", flush=True); monter(v, o.duree, noir, tmp, o.sortie / f"{v['id']}.mp4")
    print("4/4 miniature et textes", flush=True); miniature(v, o.sortie / f"{v['id']}.jpg")
    (o.sortie / f"{v['id']}.txt").write_text(
        f"TITRE\n{v['titre']}\n\nDESCRIPTION\n{v['description']}\n\n{cat['pied'][v['public']]}\n\n"
        f"TITRE (ANGLAIS)\n{v['titre_en']}\n\nDESCRIPTION (ANGLAIS)\n{v['description_en']}\n\n{cat['pied_en'][v['public']]}\n\nTAGS\n{', '.join(v['tags'])}\n")
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    print("Terminé :", o.sortie / f"{v['id']}.mp4")


if __name__ == "__main__":
    main()
