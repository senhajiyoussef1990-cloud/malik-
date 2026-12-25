"""2e série de l'épisode 38 : fermière et veilleur sans bras, sans tête, bouches et yeux"""
from fable_dessins import serie, item
TETE_FERMIERE, TETE_VEILLEUR = (225, 55, 416), (240, 15, 400)
def etape2():
    F = serie("fermiere", TETE_FERMIERE, 832, True, habit=", with the dark dress body, the light scarf and the big white apron", cou=" Keep the light scarf around the empty collar.", bouches=("mi", "o", "yeux", "ferme"))
    V = serie("veilleur", TETE_VEILLEUR, 832, habit=", with the dark coat, its two rows of buttons, the short cape on the shoulders and the long cape hanging behind", cou=" Keep the white shirt collar and the dark cape collar.", bouches=("mi", "o", "yeux", "ferme"))
    V[0] = item("nb_veilleur_sansbras", V[0]["refs"][0], "Remove both arms completely: no coat sleeves, no hands, no gloves, no cuffs. His head, his hat, his coat with its two rows of buttons, the short cape on his shoulders and the long cape hanging behind him stay exactly the same. The place where the arms were shows only the coat, the long cape hanging behind and the plain white background.", 832, 832)
    return F + V
