"""Nouveaux corps du renard et du mouton (assis, debout, accoudé…), dessinés sans tête ni bras : la tête, les bras et les mains animés sont posés dessus.
usage : python corps.py  → écrit corps.json, puis  dessins.py corps.json brut"""
import sys, os, json
sys.argv = sys.argv[:1]
import cv2, numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)); Z = f"{ICI}/zones"
def modele(q):
    """le corps actuel, sans tête ni bras, sur fond blanc (dessin de référence)"""
    f = f"{Z}/nu_{q}.png"
    if not os.path.exists(f):
        import moteur as M; n = M.nu(q); a = n[..., 3:] / 255.; v = n[..., :3]; cv2.imwrite(f, (v + 255 * (1 - a)).clip(0, 255).astype(np.uint8))
    return f
ST = "Same hand-drawn cartoon style as the reference image, same clean dark outlines, same soft shading, same colors, same fabric. Full costume visible, plain pure white background, no shadow on the ground, no text."
RN = "A tailor's display costume with no head, no neck, no arms and no hands, exactly like the reference image: dark brown pinstripe three-piece suit without sleeves, white shirt collar, orange tie, white pocket square, gold watch chain, long trousers and brown leather shoes."
MT = "A tailor's display costume with no head, no neck, no arms and no hands, exactly like the reference image: orange herringbone vest without sleeves, empty cream shirt collar, red bow tie, orange herringbone trousers with rolled-up cuffs, brown leather lace-up shoes."
CUBE = "a plain flat bright green box"
D = [
 ("corps_renard_assis", "renard", f"{RN} The costume is now posed sitting down on {CUBE}, seen from the front in slight three-quarter view, torso upright, legs elegantly crossed, one knee over the other knee. {ST}"),
 ("corps_renard_appuye", "renard", f"{RN} The costume is now posed standing casually, the weight on one leg, the other leg crossed in front of it at the ankle with the tip of the shoe touching the ground, relaxed elegant attitude. {ST}"),
 ("corps_mouton_assis", "mouton", f"{MT} The costume is now posed sitting on {CUBE}, seen from the front in slight three-quarter view turned toward the left, torso upright, knees bent at right angle, both feet flat on the ground. {ST}"),
 ("corps_mouton_debout", "mouton", f"{MT} The costume is now posed standing upright and straight, both legs straight, feet slightly apart, proud attitude. {ST}"),
 ("corps_mouton_tailleur", "mouton", f"{MT} The costume is now posed sitting cross-legged on the floor, knees wide apart, both shoes in front, torso upright. {ST}")]
L = [{"nom": n, "refs": [modele(q)], "prompt": p, "l": 832, "h": 1216, "ref_h": 1024, "graine": 1} for n, q, p in D]
OB = "Hand-drawn 2D cartoon style, clean dark outlines, soft shading, warm colors, one single object centered, seen from the front, plain pure white background, no shadow on the ground, no people, no text."
L += [{"nom": "meuble_fauteuil", "refs": [], "prompt": f"An old empty English leather armchair, burgundy red buttoned leather, high back, wide rounded armrests, small wooden legs, seen exactly from the front. {OB}", "l": 832, "h": 832, "graine": 2},
      {"nom": "meuble_pouf", "refs": [], "prompt": f"A round low upholstered footstool, dark green velvet with golden fringe at the bottom, seen from the front. {OB}", "l": 640, "h": 512, "graine": 2}]
json.dump(L, open(f"{ICI}/corps.json", "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": print(len(L), [d["nom"] for d in L if not os.path.exists(f"{ICI}/brut/{d['nom']}.png")])
