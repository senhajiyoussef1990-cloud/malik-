"""2e série de l'épisode 35 : roi et maçon sans bras, sans tête, bouches et yeux ; visages du miroir ; pont écroulé"""
from ep35_dessins import G, Z, B
from fable_dessins import serie, item
M = "Change only the {0}. Keep everything else exactly identical: same mirror, same frame, same position, same size, same framing, same line style, same black, white and grey colors, plain white background."
def etape2():
    roi = serie("roi", (230, 30, 416), 864, habit=", with the white ermine collar with black spots and the wide belt with its round buckle", cou=" Keep the white ermine collar with black spots.", moust=" Keep the big curled dark moustache and the small pointed beard exactly the same.")
    mac = serie("macon", TETE_MACON, 864, habit=", with the dark leather apron and the light shirt body", cou=" Keep the open shirt collar.", bouches=("mi", "o", "yeux", "base"))
    mir = [{"nom": f"nb_miroir_{n}", "refs": [f"{B}/nb_miroir.png"], "prompt": M.format(p), "l": 640, "h": 1088, "ref_h": 1088, "graine": 1} for n, p in
           (("o", "mouth of the face in the glass: the mouth is now open, a round O, talking"), ("mi", "mouth of the face in the glass: the mouth is now half open, talking happily, with the teeth visible"), ("yeux", "eyes of the face in the glass: both eyes are now fully closed, eyelids down, blinking"), ("vide", "glass: the face has completely disappeared, the glass is empty, plain light grey, with two diagonal light reflections"))]
    pont = [{"nom": "nb_decor_pont_casse", "refs": [f"{B}/nb_decor_pont.png"], "prompt": "The middle of the stone bridge has collapsed: the whole arch in the middle is gone, there is a wide empty gap in the center of the bridge, only two broken stone ends remain on the left and on the right, with jagged broken stones. Behind the gap we see the river and the sky. Keep everything else exactly identical: same castle, same sky, same river, same position, same framing, same line style, same black, white and grey colors.", "l": 832, "h": 1472, "ref_h": 1472, "graine": 1}]
    return roi + mac + mir + pont
TETE_MACON = (215, 30, 384)
