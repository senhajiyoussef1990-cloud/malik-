"""2e série de l'épisode 39 : grand-mère, facteur et petit-fils sans bras, sans tête, bouches et yeux ; bourse sans visage"""
from fable_dessins import serie, item
TETE_GRANDMERE, TETE_FACTEUR, TETE_PETITFILS = (205, 40, 430), (220, 20, 360), (220, 25, 380)
def etape2():
    G = serie("grandmere", TETE_GRANDMERE, 832, True, habit=", with the light buttoned cardigan and the dark skirt", cou=" Keep the white lace collar around the empty neck opening.", bouches=("mi", "o", "yeux", "ferme"))
    F = serie("facteur", TETE_FACTEUR, 832, habit=", with the dark uniform jacket, its light buttons, the strap across the chest and the leather mail bag", cou=" Keep the dark jacket collar and the tie.", moust=" His long light moustache stays exactly the same.", bouches=("mi", "o", "yeux", "ferme"))
    P = serie("petitfils", TETE_PETITFILS, 832, habit=", with the light shirt, the dark suspenders and the checked trousers", cou=" Keep the light shirt collar.", bouches=("mi", "o", "yeux", "ferme"))
    F[0] = item("nb_facteur_sansbras", F[0]["refs"][0], "Remove both arms completely: no jacket sleeves, no hands, no cuffs. His head, his cap, his moustache, his dark uniform jacket with its light buttons, the strap across the chest and the leather mail bag on his hip stay exactly the same, closed by a complete dark ink outline on both sides from the shoulders down. The place where the arms were shows only the plain white background.", 832, 832)
    B = item("nb_bourse_nue", "/home/user/malik-/dessins/brut/nb_bourse.png", "Remove the face completely: no eyes, no eyebrows, no nose, no mouth. The front of the purse is plain smooth grey leather. Everything else stays exactly the same: the purse, its metal clasp, the coins. The coins are light grey. Strictly black, white and grey.", 832, 832)
    return [B] + G + F + P
