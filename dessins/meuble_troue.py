"""Meuble à jour (tabouret, guéridon) : le blanc enfermé entre les pieds devient transparent. usage : python meuble_troue.py tabouret [surface mini]"""
import sys, cv2, numpy as np, os
from scipy import ndimage as ndi
from corps_regle import decoupe
I = os.path.dirname(os.path.abspath(__file__)); n = sys.argv[1]; mini = int(sys.argv[2]) if len(sys.argv) > 2 else 60; b = cv2.imread(f"{I}/brut/meuble_{n}.png"); c = decoupe(b, False).astype(np.float32); a = b.astype(int)
blanc = (a.min(2) > 205) & (a.max(2) - a.min(2) < 14); lab, k = ndi.label(blanc); t = ndi.sum(blanc, lab, range(1, k + 1)); z = np.isin(lab, 1 + np.where(t > mini)[0]); z = ndi.binary_dilation(z, iterations=2)
al = 1 - cv2.GaussianBlur(z.astype(np.float32), (0, 0), .8); g = a.mean(2); c[..., :3] = np.where((ndi.binary_dilation(z, iterations=2) & (g > 120))[..., None], 40, c[..., :3]); c[..., 3] = np.minimum(c[..., 3], 255 * al); cv2.imwrite(f"{I}/zones/meuble_{n}.png", c.clip(0, 255).astype(np.uint8)); print(n, "trous", int(z.sum()))
