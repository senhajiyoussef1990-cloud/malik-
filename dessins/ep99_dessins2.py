"""2e série (à partir des personnages de la fable) : corps nus pour l'animation, bouches, paupières → ep99_2.json"""
import json, os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); Z, B = f"{ICI}/zones", f"{ICI}/brut"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same black, white and grey colors, same clothes, plain white background."
TETE = {"vendeur": (228, 16, 400, 400), "cliente": (180, 60, 416, 416), "epicier": (220, 40, 400, 400)}
for q, (x, y, l, h) in TETE.items():
    im = Image.open(f"{B}/nb_{q}.png").convert("RGB"); im.crop((x, y, x + l, y + h)).resize((640, 640), Image.LANCZOS).save(f"{Z}/nb_{q}_tete.png"); im.crop((0, 0, 832, 768)).save(f"{Z}/nb_{q}_buste.png")
SANSTETE = "Remove the head completely: no head, no hair, no face, no neck. Only the headless clothes and body remain, with an empty open collar. Plain white background where the head was."
D = [("nb_vendeur_sansbras", f"{Z}/nb_vendeur_buste.png", "Remove both arms completely: no sleeves, no hands, no cuffs. Only his head, neck, bow tie and the sleeveless body of his striped suit jacket and vest remain, with the lapels, buttons and pocket flaps, closed by a complete dark ink outline on both sides from the shoulders down to the hem. Plain white background where the arms were."),
     ("nb_vendeur_corps", f"{B}/nb_vendeur_sansbras.png", SANSTETE + " The bow tie stays."),
     ("nb_cliente_sansbras", f"{Z}/nb_cliente_buste.png", "Remove only the raised arm on the right side of the picture: no sleeve, no cuff, no hand there. The dark jacket is closed on that side by a complete dark ink outline from the shoulder down to the hem. Plain white background where this arm was. The other arm with the basket stays."),
     ("nb_cliente_corps", f"{B}/nb_cliente_sansbras.png", SANSTETE.replace("no hair", "no hat, no feather, no hair") + " The white collar stays."),
     ("nb_epicier_corps", f"{Z}/nb_epicier_buste.png", SANSTETE + " The shirt collar, the apron and both arms stay.")]
def t(q, n, p): D.append((f"nb_{q}_tete_{n}", f"{Z}/nb_{q}_tete.png", p))
for q, lui, moust in (("vendeur", "his", " The thin moustache stays."), ("cliente", "her", "")):
    t(q, "mi", f"Change only the mouth: {lui} smiling mouth is now only slightly open, a small flat opening, as if saying the sound 'eh'.{moust}")
    t(q, "o", f"Change only the mouth: {lui} mouth is now a small round O, as if saying the sound 'oo'.{moust}")
    t(q, "ferme", f"Change only the mouth: {lui} mouth is now closed in a wide cunning smile, lips together.{moust}" if q == "vendeur" else f"Change only the mouth: {lui} mouth is now closed in a happy smile, lips together.")
    t(q, "yeux", f"Change only the eyes: both {lui} eyes are now fully closed, eyelids down, blinking.")
t("epicier", "yeux", "Change only the eyes: both his eyes are now fully closed behind the glasses, eyelids down, blinking.")
L = []
for n, f, p in D:
    l, h = (640, 640) if "_tete" in n else (832, 768); L.append({"nom": n, "refs": [f], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1})
json.dump(L, open(f"{ICI}/ep99_2.json", "w"), indent=1); print(len(L))
