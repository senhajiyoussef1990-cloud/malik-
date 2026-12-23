"""La porte d'Inès : un seul dessin (p19_2 de l'épisode 12), lumière rose allumée puis éteinte -> p03_2, p19_2, p43_2 (allumée), p43_3 (éteinte)"""
import cv2, numpy as np, os, sys
D = '../ep12/images'
if sys.argv[1:] == ['nettes']:   # après nettete.py, qui éclaircit trop la porte éteinte : on lui rend sa noirceur
    a, f = cv2.imread(f'{D}/p43_3.jpg').astype(np.float32), '../ep12/nettes/p43_3.jpg'; b = cv2.imread(f).astype(np.float32); cv2.imwrite(f, np.clip(b * 1.15 * a.mean() / b.mean(), 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95]); sys.exit()
src = f'{D}/porte_brute.png'
if not os.path.exists(src): cv2.imwrite(src, cv2.imread(f'{D}/p19_2.jpg'))
A = cv2.imread(src); H, W = A.shape[:2]; hsv = cv2.cvtColor(A, cv2.COLOR_BGR2HSV)
m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(.507 * W), int(.286 * H)), (int(.075 * W), int(.04 * H)), 0, 0, 360, 255, -1)   # pastille rose sur la porte
A = cv2.inpaint(A, m, 9, cv2.INPAINT_TELEA).astype(np.float32)
x0, x1, y = [float(v) for v in sys.argv[1:4]] if len(sys.argv) > 3 else (.25 * W, .78 * W, .885 * H); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); ROSE = np.array([200, 90, 255], np.float32)
bord = np.clip((X - x0) / 30, 0, 1) * np.clip((x1 - X) / 30, 0, 1); large = np.clip(1 - np.abs(X - (x0 + x1) / 2) / (W * .62), 0, 1)
fente = np.exp(-((Y - y) / 5) ** 2) * bord; sol = np.where(Y > y, np.exp(-(Y - y) / 95), np.exp(-(y - Y) / 28)) * large
A *= np.where(Y < .14 * H, .15 + .85 * Y / (.14 * H), 1)[..., None]   # pas de lampe au plafond
allume = np.clip(A * .8 + (sol * .75 + fente * 1.6)[..., None] * ROSE, 0, 255)
gris = cv2.cvtColor(A.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None]; eteint = np.clip((gris * .75 + A * .25) * np.array([1.0, .72, .6]), 0, 255)
for n, im in (('p03_2', allume), ('p19_2', allume), ('p43_2', allume), ('p43_3', eteint)): cv2.imwrite(f'{D}/{n}.jpg', im.astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
