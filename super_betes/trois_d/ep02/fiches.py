"""fiches.py film.mp4 animal sortie.mp4 [début fin] : pose la fiche d'identité et les cases « Le saviez-vous ? » sur un film déjà monté.
FICHES[animal] = [(début, fin, x, y, 'fiche', titre, latin, [(rubrique, valeur)…]) ou (début, fin, x, y, 'info', titre, texte)]"""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'
def police(p, t): f = ImageFont.truetype(SB + 'anim/fonts/Montserrat.ttf', t); f.set_variation_by_axes([dict(Black=900, SemiBold=600)[p]]); return f
def lis(a, b, x): k = min(1, max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k)
OR = (240, 200, 74, 255); BL = (255, 255, 255, 255); GR = (205, 212, 205, 255); K = 2; FPS = 24
from fiches_textes import FICHES
def coupe(d, s, f, l):
    L = ['']
    for m in s.split(' '):
        if d.textlength((L[-1] + ' ' + m).strip(), font=f) > l: L.append(m)
        else: L[-1] = (L[-1] + ' ' + m).strip()
    return L
def carte(x):   # rend [(image RVBA, instant d'apparition)] : fond + lignes
    if x[4] == 'fenetre': return None
    d0 = ImageDraw.Draw(Image.new('L', (8, 8))); P = lambda p, t: police(p, t * K); W = 500 * K; M = 30 * K; C = []; y = 24 * K
    if x[4] == 'fiche':
        C.append((.15, [((M, y), "FICHE D'IDENTITÉ", P('Black', 21), OR)])); y += 38 * K; C.append((.25, [((M, y), x[5], P('Black', 36), BL), ((M, y + 46 * K), x[6], P('SemiBold', 21), GR)])); y += 92 * K; tr = y; y += 18 * K
        for i, (a, b) in enumerate(x[7]):
            L = coupe(d0, b, P('SemiBold', 27), W - M * 2 - 128 * K); C.append((.55 + .35 * i, [((M, y + 6 * K), a, P('Black', 19), OR)] + [((M + 128 * K, y + 34 * K * j), l, P('SemiBold', 27), BL) for j, l in enumerate(L)])); y += 34 * K * len(L) + 14 * K
    else:
        C.append((.15, [((M, y), x[5], P('Black', 22), OR)])); y += 40 * K; tr = None; L = coupe(d0, x[6], P('SemiBold', 29), W - 2 * M); C.append((.35, [((M, y + 38 * K * j), l, P('SemiBold', 29), BL) for j, l in enumerate(L)])); y += 38 * K * len(L)
    H = y + 16 * K; f = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(f); d.rounded_rectangle((0, 0, W - 1, H - 1), 18 * K, fill=(14, 22, 18, 205)); d.rounded_rectangle((0, 18 * K, 6 * K, H - 18 * K), 3 * K, fill=OR)
    if tr: d.line((M, tr, W - M, tr), fill=(255, 255, 255, 70), width=2 * K)
    R = [(0, f)]
    for t, l in C:
        m = Image.new('RGBA', (W, H)); e = ImageDraw.Draw(m)
        for p, s, q, c in l: e.text(p, s, font=q, fill=c)
        R.append((t, m))
    return [(t, np.asarray(m.resize((W // K, H // K), Image.LANCZOS)).astype(np.float32)) for t, m in R]
def pose(im, x, C, t):   # t : temps depuis l'apparition ; glisse doucement depuis le bord
    if C is None: from fenetres import pose_fenetre; return pose_fenetre(im, x, t)
    dur = x[1] - x[0]; s = lis(dur - .45, dur, t); X = int(x[2] + (60 if x[2] > 900 else -60) * (1 - lis(0, .45, t))); Y = x[3]
    for t0, m in C:
        k = lis(t0, t0 + .4, t) * (1 - s)
        if k > 0: h, w = m.shape[:2]; X = max(0, min(X, 1920 - w)); a = m[..., 3:] / 255 * k; z = im[Y:Y + h, X:X + w]; z[:] = z * (1 - a) + m[..., :3] * a
if __name__ == '__main__':
    film, animal, out = sys.argv[1:4]; deb, fin = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0, None); F = [(x, carte(x)) for x in FICHES[animal]]; c = ['-ss', str(deb)] + (['-t', str(fin - deb)] if fin else [])
    E = subprocess.Popen(['ffmpeg', '-v', 'error', *c, '-i', film, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); S = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '24', '-i', '-', *c, '-i', film, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE); i = 0
    while True:
        b = E.stdout.read(1920 * 1080 * 3)
        if len(b) < 1920 * 1080 * 3: break
        t = deb + i / FPS; i += 1; A = [(x, q) for x, q in F if x[0] <= t <= x[1]]
        if A:
            im = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3).astype(np.float32)
            for x, q in A: pose(im, x, q, t - x[0])
            b = im.clip(0, 255).astype(np.uint8).tobytes()
        S.stdin.write(b)
    S.stdin.close(); r = S.wait(); assert r == 0 and i > 100, 'sortie incomplète'; print('FICHES', out, i)
