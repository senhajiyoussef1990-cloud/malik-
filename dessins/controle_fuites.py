"""Cherche les visages ou vêtements « troués » par le détourage. usage : python controle_fuites.py [nom …]   (sans nom : tous les personnages nb_*)"""
import sys, glob, os; ARGS = sys.argv[1:]; sys.argv = ["x"]
import fable as F, numpy as np, cv2
from scipy import ndimage as ndi
B = f"{F.B1}/nb_"
for f in sorted(glob.glob(B + "*.png")):
    n = os.path.basename(f)[3:-4]
    if "decor" in n or (ARGS and not any(n == a or n.startswith(a + "_") for a in ARGS)): continue
    b = F.lire(f); a0 = F.net_im(b)[..., 3] > 128; a1 = F.net_im(b, serre=True)[..., 3] > 128; d = ndi.binary_opening(a1 & ~a0, iterations=5); s = int(d.sum())
    if s > 900: y, x = np.where(d); print(f"{n:28s} trou de {s:6d} px  x {x.min()}-{x.max()}  y {y.min()}-{y.max()}  {'(détourage serré actif)' if n.split('_')[0] in F.SERRE else ''}")
print("vérifié")
