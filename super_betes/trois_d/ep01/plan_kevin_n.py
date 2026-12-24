# Découpage de Kévin l'axolotl, version documentaire (mêmes conventions que plan_gilbert_n)
DOSSIER = 'ep01_les_immortels'; FIN = 109.8
V = [('s5_00', 3.6), ('s5_01', 26.7), ('s5_02', 40.4), ('s5_03', 57.1), ('s5_04', 71.1), ('s5_05', 82.8), ('s5_06', 102.6)]
C = (.5, .5, .985); ACTION = [('Movement Proposition', 4, 33.2, 40.3, -21, 0), ('Volatile Reaction', 24, 51.9, 57.0, -21, 0)]
S = [
 (0.0, 3.6, 'k_nage', 0, 0, 1, C, (.52, .49, .92), dict(noir=1)),
 (3.6, 6.9, 'k_loin', 0, 0, 1, C, (.49, .56, .84), {}),
 (6.9, 10.1, 'k_marche', 0, 0, 1, C, (.52, .53, .92), {}),            # Kévin est un axolotl
 (10.1, 12.4, 'k_sourire', 0, 0, 1, C, (.50, .49, .88), {}),          # oui, il sourit
 (12.4, 14.7, 'k_profil', 8, 0, 1, C, (.54, .53, .90), {}),
 (14.7, 17.0, 'k_nage', 30, 0, 1, (.50, .47, .74), (.60, .47, .70), {}),   # pas un poisson
 (17.0, 19.9, 'k_dessus', 0, 0, 1, C, (.52, .52, .90), {}),           # une salamandre
 (19.9, 22.8, 'k_branchie', 0, 0, 1, C, (.48, .47, .90), {}),         # ne jamais grandir : il garde ses branchies de larve
 (22.8, 26.4, 'k_famille', 0, (0, 60), 1, (.40, .66, .70), (.40, .64, .80), {}),   # vit encore chez sa mère
 (26.4, 29.7, 'k_repousse', 131, (112, 131), .8, (.56, .60, .80), (.52, .64, .66), {}),   # la patte encore entière
 (29.7, 33.6, 'k_moignon', 0, 0, 1, C, (.52, .52, .92), {}),
 (33.6, 40.0, 'k_repousse', 0, 0, .86, C, (.51, .56, .84), {}),
 (40.0, 43.3, 'k_queue', 0, 0, 1, C, (.47, .52, .90), {}),
 (43.3, 46.4, 'k_dessus', 6, 0, 1, (.44, .48, .60), (.40, .45, .52), {}),   # la moelle épinière : le long du dos
 (46.4, 47.7, 'k_dessous', 10, 0, 1, (.52, .45, .80), (.54, .45, .76), {}),
 (47.7, 49.1, 'k_oeil', 4, 0, 1, C, (.45, .50, .90), {}),
 (49.1, 52.3, 'k_sourire', 40, 0, 1, (.50, .50, .72), (.50, .49, .86), {}),
 (52.3, 56.8, 'k_aspire', 0, 0, 1, C, (.45, .52, .86), {}),
 (56.8, 59.6, 'k_repousse', 128, (114, 131), .8, (.52, .70, .56), (.52, .70, .50), {}),   # les doigts
 (59.6, 62.8, 'k_marche', 10, 0, 1, (.46, .56, .72), (.52, .56, .70), {}),
 (62.8, 65.7, 'k_queue', 72, (62, 80), 1, (.42, .50, .84), (.48, .50, .92), {}),   # pas de cicatrice
 (65.7, 68.6, 'k_famille', 20, (0, 60), 1, C, (.51, .54, .90), {}),
 (68.6, 70.8, 'k_profil', 20, 0, 1, (.58, .52, .74), (.60, .51, .68), {}),
 (70.8, 73.4, 'k_oeil', 0, 0, .8, (.40, .52, .82), (.34, .50, .70), {}),   # on l'étudie de près
 (73.4, 76.0, 'k_branchie', 14, 0, .9, (.44, .46, .76), (.52, .46, .80), {}),
 (76.0, 79.3, 'k_repousse', 40, 0, 1.15, (.52, .62, .68), (.52, .66, .58), {}),   # copier un bout de son pouvoir
 (79.3, 82.5, 'k_dessous', 0, 0, 1, C, (.52, .48, .92), {}),
 (82.5, 88.0, ('k_famille', 'k_trouble'), 0, (0, 60), 1, C, (.50, .54, .90), {}),   # presque éteints
 (88.0, 90.8, 'k_pollue', 0, 0, 1, C, (.49, .54, .90), {}),
 (90.8, 93.6, 'k_trouble', 20, (0, 60), 1, (.36, .62, .72), (.42, .62, .66), {}),
 (93.6, 96.4, 'k_marche', 8, 0, 1, (.50, .52, .94), (.53, .54, .82), {}),
 (96.4, 99.2, 'k_pollue', 20, 0, 1, (.44, .56, .72), (.42, .56, .66), {}),
 (99.2, 102.3, 'k_sourire', 30, 0, 1, C, (.50, .48, .82), {}),
 (102.3, 104.6, 'k_nage', 22, 0, 1, (.50, .49, .90), (.54, .48, .84), {}),
 (104.6, 107.0, 'k_profil', 4, 0, 1, (.52, .52, .92), (.54, .52, .84), {}),
 (107.0, 109.8, 'k_loin', 24, 0, 1, (.50, .55, .86), C, {})]
T = [(4.0, 6.4, 'N° 5', ''), (7.3, 10.0, 'KÉVIN', 'Axolotl  ·  canaux de Xochimilco, Mexique'), (20.4, 22.7, 'NE JAMAIS GRANDIR', 'il garde ses branchies toute sa vie'), (37.0, 39.8, 'QUELQUES SEMAINES', 'les os, les muscles et les nerfs'), (85.9, 87.9, 'PRESQUE ÉTEINT', 'dans la nature'), (102.8, 104.5, '7 SUR 10', '')]
MUSIQUES = [('Carefree', 0.0, 33.0, .14), ('Bossa Antigua', 41.0, 70.6, .14), ('Pamgaea', 70.8, 82.4, .058), ('Overcast', 82.6, 102.2, .068), ('Carefree', 102.4, 109.6, .14)]
BOUCLE = {}
EAU = 1; TROUBLE = ('k_trouble', 'k_pollue')   # reflets mouvants et rais de lumière au montage
FOND_TEXTE = ('NE JAMAIS GRANDIR',)
PLUME = {'k_dessus': {'b': .055, 'h': .02}, 'k_dessous': {'g': .035}, 'k_nage': {'b': .035, 'g': .025}, 'k_sourire': {'g': .045}, 'k_famille': {'g': .022}}   # ombre fondue au bord de la zone animée
def besoin():
    N = {}
    for a, b, p, d, m, v, *_ in S:
        for q in (p if isinstance(p, tuple) else (p,)): n = round(b * 24) - round(a * 24); N[q] = max(N.get(q, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
if __name__ == '__main__':
    N = besoin(); print(N); print('TOTAL', sum(N.values()) + len(N), '| plans', len(N), '| continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
