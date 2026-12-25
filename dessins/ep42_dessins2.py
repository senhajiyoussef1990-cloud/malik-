"""2e série de l'épisode 42 : aubergiste, client et petite fille sans bras, sans tête, bouches et yeux"""
from fable_dessins import serie
def etape2():
    A = serie("aubergiste42", (225, 55, 400), 832, habit=", with the dark vest, the white shirt collar, the small tie and the light apron", cou=" Keep the white shirt collar and the small dark tie.", bouches=("mi", "o", "yeux", "ferme"))
    K = serie("client42", (225, 45, 400), 832, habit=", with the checked jacket and the light scarf around the neck", cou=" Keep the light scarf around the empty neck opening.", moust=" His moustache stays exactly the same.", bouches=("mi", "o", "yeux", "base"))
    F = serie("fillette", (190, 55, 510), 832, True, habit=", with the dark pinafore dress and the white blouse collar", cou=" Keep the white blouse collar.", bouches=("mi", "o", "yeux", "ferme"))
    return A + K + F
