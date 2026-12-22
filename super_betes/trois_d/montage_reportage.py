# Montage du reportage : décor fixe animé en 2D (vent, brume, poussières) + zone de l'animal + caméra à l'épaule + titre + son
# python montage_reportage.py dossier_images sortie.mp4 [plan]
import cv2, numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
REP, SORTIE = sys.argv[1:3]; SEUL = sys.argv[3] if len(sys.argv) > 3 else None; W, H, FPS = 1920, 1080, 24
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'
PLANS = [('large', 103, (.41, .715, .14, .80)), ('moyen', 108, (.19, .77, 0, 1)), ('gros', 117, (.05, .85, 0, 1))]
rng = np.random.default_rng(2)
def police(poids, t): f = ImageFont.truetype(SB + 'anim/fonts/Montserrat.ttf', t); f.set_variation_by_axes([dict(Black=900, SemiBold=600)[poids]]); return f
def doux(n, s, g):   # bruit lent, somme de sinus : main de l'opérateur
    r = np.random.default_rng(g); t = np.arange(n) / FPS; return s * sum(a * np.sin(2 * np.pi * f * t + p) for a, f, p in zip((1, .55, .28, .10), (.23, .61, 1.27, 2.9), r.random(4) * 6.28))
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
nuage = cv2.resize(cv2.GaussianBlur(rng.random((40, 120)).astype(np.float32), (0, 0), 3), (W * 3, H), interpolation=cv2.INTER_CUBIC); nuage = (nuage - nuage.min()) / np.ptp(nuage)
NB = 46; PX, PY, PZ, PV = rng.random(NB) * W, rng.random(NB) * H, .4 + rng.random(NB) ** 2 * 2.2, rng.random((NB, 2)) * 6.28
vign = 1 - .34 * np.clip(np.hypot((XX - W / 2) / (W * .62), (YY - H / 2) / (H * .72)) - .35, 0, 1)[..., None] ** 1.5
grains = [rng.normal(size=(H // 2, W // 2, 1)).astype(np.float32) for _ in range(8)]
def titre(k):   # bandeau de documentaire, k = apparition 0..1
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); x, y = 120, 838; a = int(255 * k); d.rectangle((x, y, x + 7, y + 118 * k), fill=(236, 196, 70, a)); dx = int((1 - k) * -26)
    d.text((x + 34 + dx, y - 8), 'PASCAL', font=police('Black', 66), fill=(255, 255, 255, a)); d.text((x + 36 + dx, y + 72), 'Panda géant  ·  montagnes du Sichuan, Chine', font=police('SemiBold', 32), fill=(235, 235, 225, a))
    z = np.array(im).astype(np.float32); return z[..., 2::-1], z[..., 3:] / 255
def logo():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); d.text((W - 90, 62), 'SUPER-BÊTES', font=police('Black', 30), fill=(255, 255, 255, 150), anchor='ra'); z = np.array(im).astype(np.float32); return z[..., 2::-1], z[..., 3:] / 255
LO = logo(); ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', SORTIE], stdin=subprocess.PIPE)
glob = 0
for plan, n, (x0, x1, y0, y1) in PLANS:
    if SEUL and plan != SEUL: glob += n; continue
    fond = cv2.imread(f'{REP}/{plan}/decor/0040.png'); h, w = fond.shape[:2]; X0, Y0 = int(x0 * w), int((1 - y1) * h); fond = fond.astype(np.float32)
    amp = dict(large=3.0, moyen=4.4, gros=5.5)[plan]; sx, sy, sr = doux(n, amp, 1 + len(plan)), doux(n, amp * .8, 7 + len(plan)), doux(n, .05 if plan == 'large' else .08, 3)
    for i in range(n):
        f = f'{REP}/{plan}/animal/{i:04d}.png'
        if not os.path.exists(f): break
        t = (glob + i) / FPS; z = cv2.imread(f).astype(np.float32); zh, zw = z.shape[:2]
        m = np.zeros((h, w), np.float32); m[Y0:Y0 + zh, X0:X0 + zw] = 1; b = int(w * .014); lim = np.zeros_like(m); ya, yb = (Y0 + b if Y0 > 2 else 0), (Y0 + zh - b if Y0 + zh < h - 2 else h); lim[ya:yb, X0 + b:X0 + zw - b] = 1; m = np.minimum(m, cv2.GaussianBlur(lim, (0, 0), b * .5)); 
        # vent : le décor ondule, de plus en plus loin de l'animal
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); loin = np.clip(cv2.GaussianBlur(1 - np.minimum(1, cv2.dilate(m, np.ones((5, 5)))), (0, 0), w * .02) * 1.6 - .6, 0, 1); haut = np.clip(1.1 - yy / h, .15, 1)
        d = w / 1280 * loin * haut * (2.6 * np.sin(t * 1.15 + xx / w * 7) + 1.4 * np.sin(t * 2.3 + xx / w * 19 + yy / h * 3)); e = w / 1280 * loin * .8 * np.sin(t * 1.7 + xx / w * 13)
        im = cv2.remap(fond, xx + d, yy + e, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); c = im.copy(); c[Y0:Y0 + zh, X0:X0 + zw] = z; im = im * (1 - m[..., None]) + c * m[..., None]
        # caméra à l'épaule + très léger zoom
        k = 1.055 + .018 * i / n; k *= W / w; A = cv2.getRotationMatrix2D((w / 2, h / 2), sr[i], k); A[0, 2] += W / 2 - w / 2 + sx[i]; A[1, 2] += H / 2 - h / 2 + sy[i]; im = cv2.warpAffine(im, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if plan == 'gros' and i < 14: im = cv2.GaussianBlur(im, (0, 0), .1 + 9 * (1 - i / 14) ** 2)   # l'opérateur fait le point
        q = cv2.GaussianBlur(im, (0, 0), 1.6); im = im + (im - q) * (.35 if plan != 'large' else .25)
        o = int(t * 26) % (W * 2); br = nuage[:, o:o + W, None] * np.clip(1.15 - np.abs(YY / H - .52) * 2.1, 0, 1)[..., None]; im = im + (np.array([176, 192, 180], np.float32) - im) * br * (.20 if plan == 'large' else .11)
        cal = np.zeros((H // 2, W // 2), np.float32)
        for j in range(NB): px, py = (PX[j] + 22 * t * PZ[j] + 30 * np.sin(t * .7 + PV[j, 0])) % W, (PY[j] + 9 * t + 26 * np.sin(t * .5 + PV[j, 1])) % H; cv2.circle(cal, (int(px / 2 * 16), int(py / 2 * 16)), int(PZ[j] * 1.6 * 16), .30 / PZ[j] * (.6 + .4 * np.sin(t * 2 + j)), -1, cv2.LINE_AA, 4)
        im = im + cv2.resize(cv2.GaussianBlur(cal, (0, 0), 1.3), (W, H))[..., None] * np.array([150, 215, 235], np.float32)
        x = np.clip(im / 255, 0, 1); x = x + .10 * (x - .5) * (1 - np.abs(2 * x - 1)); x = x * np.array([1.09, 1.14, 1.19]); im = x * 255 * vign; im = im + cv2.resize(grains[(glob + i) % 8], (W, H))[..., None] * 2.4
        if plan == 'large': kt = np.clip((i - 16) / 12, 0, 1) * np.clip((n - 6 - i) / 9, 0, 1); kt = kt * kt * (3 - 2 * kt)
        if plan == 'large' and kt > 0: C, a = titre(kt); im = im * (1 - a) + C * a
        im = im * (1 - LO[1]) + LO[0] * LO[1]
        if glob + i < 12: im = im * ((glob + i) / 12)
        ff.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
    glob += n
ff.stdin.close(); ff.wait(); print('monté', glob / FPS, 's')
