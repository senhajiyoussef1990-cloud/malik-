"""2e série de l'épisode 40 : boulangère et inspecteur sans bras, sans tête, bouches et yeux"""
from fable_dessins import serie, item
TETE_BOULANGERE, TETE_INSPECTEUR = (225, 25, 420), (260, 20, 345)
def etape2():
    G = serie("boulangere", TETE_BOULANGERE, 832, True, habit=", with the dark vest, the white shirt collar, the long white apron with its pocket and the dark skirt", cou=" Keep the white shirt collar around the empty neck opening.", bouches=("mi", "o", "yeux", "ferme"))
    I = serie("inspecteur", TETE_INSPECTEUR, 832, habit=", with the long dark frock coat, its buttons and the striped trousers", cou=" Keep the dark coat collar, the white shirt collar and the tie.", moust=" His dark moustache and his small pointed beard stay exactly the same.", bouches=("mi", "o", "yeux", "ferme"))
    return G + I
