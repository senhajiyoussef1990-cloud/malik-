# Ouverture de l'épisode 3, version documentaire (ro_ : Roger, rk_ : Rocky ; h_ombre : l'ombre du champion ; h_tombe : sa barre)
DOSSIER = 'ep03_les_costauds'; FIN = 34.4
V = [('s0_00', 0.5), ('s0_01', 11.1), ('s0_02', 21.7)]
C = (.5, .5, .985)
S = [
 (0.0, 1.9, 'ro_cornes', 0, 0, 1, C, (.51, .48, .92), dict(noir=1)),   # un insecte
 (1.9, 6.4, 'h_ombre', 0, 0, 1, C, (.50, .49, .985), {}),               # va battre ce champion : son ombre soulève 240 kg, puis lâche
 (6.4, 7.9, 'h_tombe', 0, 0, 1, C, (.51, .51, .95), {}),               # la barre s'écrase dans l'herbe : impressionnant
 (7.9, 9.5, 'ro_face', 0, 0, 1, C, (.50, .49, .90), {}),               # il ne le sait pas encore
 (9.5, 11.1, 'ro_tire', 49, 0, 1, (.47, .55, .80), (.46, .56, .74), {}),   # il va perdre
 (11.1, 13.6, 'ro_profil', 0, 0, .9, C, (.52, .52, .92), {}),          # lui, c'est Roger, un bousier
 (13.6, 16.9, 'ro_tire', 0, 0, 1, C, (.52, .52, .90), {}),             # il tirerait six autobus
 (16.9, 18.6, 'ro_tire2', 0, 0, 1, C, (.50, .52, .92), {}),            # sans échauffement
 (18.6, 21.7, 'ro_grimpe', 0, 0, 1, C, (.48, .48, .90), {}),           # ce qu'il tire d'habitude, on y viendra
 (21.7, 23.7, 'b_large', 8, 0, 1, C, (.52, .50, .92), {}),             # les animaux les plus forts
 (23.7, 25.6, 'b_gueule', 14, 0, 1, C, (.52, .48, .90), {}),           # ne sont pas ceux que vous croyez
 (25.6, 28.2, 'b_marche', 0, 0, 1, C, (.50, .50, .93), {}),            # les gros bras ne vont rien gagner
 (28.2, 29.3, 'g_tete', 0, 0, 1, C, (.51, .50, .94), {}),              # bienvenue : les petits
 (29.3, 30.6, 'f_porte', 0, 0, 1, C, (.51, .50, .95), {}),
 (30.6, 34.4, 'ro_arrive', 0, 0, .9, C, (.52, .51, .90), {})]
T = [(2.2, 4.9, 'LE CHAMPION', '120 kg de muscles'), (5.2, 7.7, '240 KILOS', 'deux fois son poids'), (11.4, 13.4, 'ROGER', 'bousier taureau'), (30.9, 34.0, 'LES COSTAUDS', 'Épisode 3')]
MUSIQUES = [('Investigations', 0.0, 10.9, .08), ('Sneaky Adventure', 11.1, 34.4, .09)]
ACTION = [('Stormfront', 32, 0.0, 10.9, -21, 1)]
FOND_TEXTE = ('LE CHAMPION', '240 KILOS')
