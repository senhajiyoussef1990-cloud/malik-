"""dessins de départ des plans (sans titre ni sous-titres), tirés de la scène v2 : film/cles/*.png"""
import sys, os; sys.argv = ["x"]; I = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(I))
import essai2 as v, cv2, numpy as np
v.camera = lambda plan, t: v.CAM[plan]                                  # caméra fixe : départ et arrivée se superposent
for nom, t in (("p1", 0.), ("p1b", 2.95), ("p2", 3.3), ("p3", 4.97), ("p3b", 6.6), ("p4", 7.5), ("p5", 9.02), ("p5b", 9.9)): cv2.imwrite(f"{I}/cles/{nom}.png", v.image(t).clip(0, 255).astype(np.uint8)); print(nom)
