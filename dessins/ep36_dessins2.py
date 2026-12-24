"""2e série de l'épisode 36 : passeur sans bras, sans tête, bouches et yeux ; la paire de chaussettes (en couleur)"""
from ep35_dessins import B
from fable_dessins import serie
TETE_PASSEUR = (240, 30, 400)                                            # à régler sur le dessin
def etape2():
    return serie("passeur", TETE_PASSEUR, 768, habit=", with the dark striped sailor shirt body and the neck scarf", cou=" Keep the neck scarf.", moust=" Keep the big curled light moustache exactly the same.", bouches=("mi", "o", "yeux", "base")) + [
        {"nom": "chaussettes", "refs": [], "prompt": "Hand-drawn cartoon illustration, clean dark outlines, soft shading. One single object, full object visible, centered, plain pure white background, no shadow on the ground, no people, no text. A pair of thick cozy wool socks lying side by side, bright red with white stripes and white toes, tied together with a small ribbon.", "l": 640, "h": 640, "graine": 57}]
