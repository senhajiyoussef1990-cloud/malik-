"""2e série de l'épisode 37 : professeur et danseuse sans bras, sans tête, bouches et yeux ; bonnet de la fermière (épisode 38)"""
from fable_dessins import serie, item, B
TETE_PROF, TETE_DANSEUSE = (215, 10, 400), (230, 0, 416)
def etape2():
    L = serie("professeur", TETE_PROF, 768, habit=", with the black tailcoat body, the light waistcoat and the white bow tie", cou=" Keep the white shirt collar and the white bow tie.", moust=" Keep the thin pointed dark moustache exactly the same.", bouches=("mi", "o", "yeux", "ferme"))
    D = serie("danseuse", TETE_DANSEUSE, 768, True, cou=" Keep the long pearl necklace and the two short puffed sleeves.", bouches=("mi", "o", "yeux", "ferme"))
    D[0] = item("nb_danseuse_sansbras", D[0]["refs"][0], "Remove both bare arms, both gloves and both bracelets completely. Her head, her neck, her pearl necklace, her dress and the two short puffed sleeves on her shoulders stay exactly the same; the two short sleeves are empty, nothing comes out of them, closed by a complete dark ink outline. Plain white background where the arms were.", 832, 768)
    return L + D
