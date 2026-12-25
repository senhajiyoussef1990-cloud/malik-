"""2e série de l'épisode 43 : forain, dame et gamin sans bras, sans tête, bouches et yeux"""
from fable_dessins import serie
def etape2():
    from ep43_rig import TETE as T
    A = serie("forain", T["forain"], 832, habit=", with the striped jacket, the white shirt and the big polka dot bow tie", cou=" Keep the white shirt collar and the big polka dot bow tie.", moust=" His dark moustache stays exactly the same.", bouches=("mi", "o", "yeux", "ferme"))
    D = serie("dame43", T["dame43"], 832, True, habit=", with the dark coat and its big light buttons", cou=" Keep the coat collar.", bouches=("mi", "o", "yeux", "ferme")) if "dame43" in T else []
    G = serie("gamin", T["gamin"], 832, habit=", with the patched light shirt and the dark suspenders", cou=" Keep the light shirt collar.", bouches=("mi", "o", "yeux", "ferme")) if "gamin" in T else []
    return A + D + G
