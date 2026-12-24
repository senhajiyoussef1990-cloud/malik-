"""2e série de dessins pour n'importe quel personnage de fable : buste sans bras, corps sans tête, bouches et paupières.
serie(nom, tete=(x, y, côté), haut, elle, extra) → éléments de la liste pour dessins.py"""
import os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); Z, B = f"{ICI}/zones", f"{ICI}/brut"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same black, white and grey colors, same clothes, plain white background."
def item(n, f, p, l, h, g=1): return {"nom": n, "refs": [f], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": g}
def serie(q, tete, haut=768, elle=False, habit="", cou="", moust="", bouches=("mi", "o", "yeux"), repos=None):
    """habit : ce qui reste du costume ; cou : ce qui reste autour du cou ; moust : ce qui ne bouge pas autour de la bouche"""
    lui, He = ("her", "her") if elle else ("his", "his"); x, y, c = tete; im = Image.open(f"{B}/nb_{q}.png").convert("RGB"); im.crop((x, y, x + c, y + c)).resize((640, 640), Image.LANCZOS).save(f"{Z}/nb_{q}_tete.png"); im.crop((0, 0, 832, haut)).save(f"{Z}/nb_{q}_buste.png")
    L = [item(f"nb_{q}_sansbras", f"{Z}/nb_{q}_buste.png", f"Remove both arms completely: no sleeves, no hands, no gloves, no cuffs. Only {lui} head, neck and the sleeveless body of {lui} clothes remain{habit}, closed by a complete dark ink outline on both sides from the shoulders down. Plain white background where the arms were.", 832, haut),
         item(f"nb_{q}_corps", f"{B}/nb_{q}_sansbras.png", f"Remove the head completely: no head, no hat, no hair, no face, no beard, no neck. Only the headless clothes and body remain, with an empty open collar. Plain white background where the head was.{cou}", 832, haut)]
    T = {"mi": f"Change only the mouth: {lui} mouth is now only slightly open, a small flat opening, as if saying the sound 'eh'.", "o": f"Change only the mouth: {lui} mouth is now a small round O, as if saying the sound 'oo'.", "ferme": f"Change only the mouth: {lui} mouth is now closed in a happy smile, lips together.", "base": f"Change only the mouth: {lui} mouth is now wide open, talking loudly, showing the upper teeth and the tongue.",
         "yeux": f"Change only the eyes: both {lui} eyes are now fully closed, eyelids down, blinking.", "fache": f"Change only the eyebrows and the eyes: {lui} eyebrows are now frowning, very angry eyes."}
    return L + [item(f"nb_{q}_tete_{n}", f"{Z}/nb_{q}_tete.png", T[n] + (moust if n not in ("yeux", "fache") else ""), 640, 640) for n in bouches]
