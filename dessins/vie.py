"""Dessins supplémentaires pour donner de la vie (écrit vie.json) : corps sans tête, tête sans oreilles, gestes en plus, regards."""
import json, os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__)); Z = f"{ICI}/zones"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same clothes, plain white background."
def zone(nom, src, x, y, l, h, tl, th):
    f = f"{Z}/{nom}.png"; Image.open(src).convert("RGB").crop((x, y, x + l, y + h)).resize((tl, th), Image.LANCZOS).save(f); return f
mb, rb, mt = f"{Z}/mouton_presente_buste.png", f"{Z}/renard_croise_buste.png", f"{Z}/mouton_presente_tete.png"
md = zone("mouton_doute_buste", f"{ICI}/brut/mouton_presente_buste_doute.png", 0, 0, 832, 768, 832, 768)
mdt = f"{Z}/mouton_doute_tete.png"
D = [
 ("mouton_presente_buste_leve", mb, "Change only the arms: he now lifts the toaster up high with the arm on the left, the toaster is higher than his cap at the left side of the picture, his other hand is open and raised with joy. Same head, same face, same legs."),
 ("mouton_presente_buste_tendu", mb, "Change only the arm on the right: he now stretches this arm forward and his index finger almost touches the toaster."),
 ("mouton_presente_buste_sanstete", mb, "Remove the head completely: no head, no cap, no ears, no wool, no face. Only the headless clothes and arms remain: an empty open shirt collar with the red bow tie, the vest, both arms and the toaster. Plain white background where the head was."),
 ("renard_croise_buste_sanstete", rb, "Remove the head completely: no head, no ears, no neck, no fur. Only the headless suit remains: an empty open shirt collar with the orange tie, the jacket and the crossed arms. Plain white background where the head was."),
 ("mouton_presente_tete_sansoreilles", mt, "Remove only the two ears: he has no ears any more, the cream curly wool continues where the ears were attached."),
 ("mouton_doute_tete_regard", mdt, "Change only the eyes: his pupils now look far to the left side of the picture and up, eyebrows even more worried."),
 ("mouton_presente_tete_joie", mt, "Change only the eyes and the mouth: his eyes are now closed with joy, curved like two happy arches, big open laughing mouth."),
 ("renard_croise_buste_paume", rb, "Change only the arms: he now shrugs, both forearms open on each side of his body at waist height, palms up, elbows close to the body. The hands do not touch or cover his head. Same head, same legs."),
]
L = []
for n, f, p in D:
    l, h = Image.open(f).size; L.append({"nom": n, "refs": [f], "prompt": f"{p} {G}", "l": l, "h": h, "ref_h": h, "graine": 1})
json.dump(L, open(f"{ICI}/vie.json", "w"), indent=1); print([(d["nom"], d["l"], d["h"]) for d in L])
