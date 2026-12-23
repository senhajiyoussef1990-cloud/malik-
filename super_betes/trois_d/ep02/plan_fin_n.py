# Conclusion de l'épisode 2, version documentaire ; trois plans annoncent l'épisode 3
from commun_oc import *
DOSSIER = 'ep02_les_arnaqueurs'; FIN = 58.8
V = [('sconclusion_00', 0.5), ('sconclusion_01', 21.8), ('sconclusion_02', 31.4), ('sconclusion_03', 42.2)]
C = (.5, .5, .985)
S = [
 (0.0, 2.1, 'm_large', 20, 0, 1, C, (.49, .51, .92), dict(noir=1)),
 (2.1, 3.7, 'n_dessus', 0, 1, 1, C, (.50, .50, .92), {}),
 (3.7, 5.6, 'k_cri', 4, 0, 1, C, (.51, .46, .88), {}),
 (5.6, 7.8, 'v_lanterne', 0, 0, 1, C, (.53, .50, .90), {}),
 (7.8, 10.5, 'j_fleur', 0, (0, 72), 1, C, (.56, .50, .86), {}),
 (10.5, 13.5, 'c_geant', 10, 0, 1, C, (.49, .49, .92), {}),
 (13.5, 17.9, 'm_enfouit', 0, 0, 1, C, (.50, .50, .90), {}),
 (17.9, 21.6, 'k_ramasse', 4, 0, 1, C, (.48, .51, .92), {}),
 (21.6, 23.6, 'n_renardg', 12, 0, 1, C, (.48, .48, .92), {}),
 (23.6, 25.0, 'n_gueule', 20, 0, 1, C, (.53, .47, .92), {}),
 (25.0, 28.3, 'j_portrait', 36, 0, 1, C, (.49, .48, .88), {}),
 (28.3, 31.2, 'c_bec', 0, (0, 90), 1, C, (.50, .49, .90), {}),
 (31.2, 34.2, 'm_gros', 0, 0, 1, C, (.50, .48, .90), {}),
 (34.2, 35.0, 'n_portrait', 44, 0, 1, C, C, {}),
 (35.0, 35.9, 'k_portrait', 40, 0, 1, C, C, {}),
 (35.9, 36.9, 'm_face', 16, 0, 1, C, C, {}),
 (36.9, 38.1, 'v_face', 10, 0, 1, C, (.50, .50, .93), {}),
 (38.1, 42.0, 'c_guette', 0, 0, 1, C, (.50, .46, .74), {}),
 (42.0, 46.0, 'porte', 0, 0, 1, C, (.50, .50, .92), {}),
 (46.0, 48.8, 'frappe', 0, 0, 1, C, (.52, .50, .92), {}),
 (48.8, 52.1, 'berge', 0, 0, 1, C, (.54, .48, .90), {}),
 (52.1, 54.3, 'k_portrait', 0, 0, 1, C, (.50, .48, .92), {}),
 (54.3, 56.9, 'k_cri', 0, 0, 1, C, (.52, .45, .82), {}),
 (56.9, 58.8, 'k_fuite', 0, 0, 1, C, (.48, .51, .95), {})]
T = [(25.4, 28.0, 'LA RUSE', "l'arme secrète"), (35.9, 38.0, 'TON PRÉFÉRÉ ?', 'dis-le en commentaire'), (43.4, 48.4, 'LES COSTAUDS', 'Épisode 3'), (52.2, 54.8, 'ABONNE-TOI', '')]
MUSIQUES = [('Sneaky Adventure', 0.0, 41.6, .08), ('Run Amok', 42.0, 58.8, .08)]
BOUCLE = {}; LUCIOLES = lucioles_v(); SANS_POUSSIERE = tuple(LUCIOLES)
def besoin(): return {}
if __name__ == '__main__': controle(S, FIN)
