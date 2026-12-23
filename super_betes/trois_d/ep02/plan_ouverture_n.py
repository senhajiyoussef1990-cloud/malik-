# Ouverture de l'épisode 2, version documentaire
from commun_oc import *
DOSSIER = 'ep02_les_arnaqueurs'; FIN = 41.9
V = [('s0_00', 0.5), ('s0_01', 12.0), ('s0_02', 26.2)]
C = (.5, .5, .985)
S = [
 (0.0, 3.4, 'n_mortn', 0, 1, 1, C, (.48, .52, .88), dict(noir=1)),
 (3.4, 5.0, 'n_dessusn', 0, 1, 1, C, (.49, .50, .92), {}),
 (5.0, 7.0, 'n_grosn', 0, 1, 1, C, (.47, .52, .88), {}),
 (7.0, 9.1, 'n_mortn', 10, 1, 1, (.56, .53, .62), (.56, .53, .54), {}),
 (9.1, 12.0, 'n_degoutn', 0, 0, 1, C, (.49, .49, .90), {}),
 (12.0, 15.8, 'n_portrait', 0, 0, 1, C, (.51, .48, .90), {}),
 (15.8, 19.4, 'n_oeil', 0, 0, 1, C, (.45, .52, .84), {}),
 (19.4, 22.9, 'n_chute', 0, 0, 1, C, (.48, .54, .92), {}),
 (22.9, 26.1, 'n_flanc', 0, 1, 1, C, (.50, .50, .84), {}),
 (26.1, 27.9, 'c_guette', 6, 0, 1, C, (.50, .49, .93), {}),
 (27.9, 28.9, 'v_lanterne', 20, 0, 1, C, (.52, .50, .92), {}),
 (28.9, 29.8, 'c_pond', 20, 0, 1, C, (.49, .50, .95), {}),
 (29.8, 30.9, 'k_ramasse', 20, 0, 1, C, (.48, .51, .95), {}),
 (30.9, 32.4, 'm_rasc', 16, 0, 1, C, (.50, .50, .94), {}),
 (32.4, 34.1, 'n_recule', 20, 0, 1, C, (.48, .52, .92), {}),
 (34.1, 36.2, 'j_frappe', 0, 0, 1, C, (.49, .50, .94), {}),
 (36.2, 38.1, 'm_fuite', 22, 0, 1, C, (.51, .50, .95), {}),
 (38.1, 41.9, 'm_yeux', 0, 0, 1, C, (.49, .53, .80), {})]
T = [(0.5, 3.1, '22 H 40', 'une victime'), (12.3, 15.4, 'GILBERT', 'vivant'), (34.2, 38.0, 'LES ARNAQUEURS', 'Épisode 2')]
MUSIQUES = [('Investigations', 0.0, 25.6, .08), ('Sneaky Adventure', 26.0, 41.9, .10)]
BOUCLE = {}; LUCIOLES = lucioles_v(); SANS_POUSSIERE = tuple(LUCIOLES) + ('n_dessusn', 'n_grosn', 'n_degoutn')
def besoin(): return dict(n_dessusn=57, n_grosn=62, n_degoutn=72)   # le reste vient des séquences
if __name__ == '__main__': controle(S, FIN)
