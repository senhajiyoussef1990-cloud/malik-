# Communs à l'ouverture et à la conclusion (images prises dans les séquences des six animaux)
import re
def lucioles_v(): t = open('plan_vanessa_n.py').read(); import plan_vanessa_n as v; return v.LUCIOLES
def besoin_de(S):
    N = {}
    for a, b, p, d, m, v, *_ in S: n = round(b * 24) - round(a * 24); N[p] = max(N.get(p, -1), m[1] if isinstance(m, tuple) else int(d + (n + 1) * v))
    return N
def controle(S, FIN):   # chaque image demandée doit déjà être calculée par la séquence de l'animal
    import plan_gilbert_n as g, plan_dede_n as k, plan_vanessa_n as v, plan_jessica_n as j, plan_jeanmichel_n as c, plan_mireille_n as m
    D = {}; [D.update({p: max(n, getattr(M, 'BOUCLE', {}).get(p, 0)) for p, n in M.besoin().items()}) for M in (g, k, v, j, c, m)]; print('continuité', all(abs(x[1] - y[0]) < 1e-6 for x, y in zip(S, S[1:])), '| fin', S[-1][1] == FIN)
    for a, b, p, d, mo, vi, *_ in S:
        n = round(b * 24) - round(a * 24)
        if p not in D: print('à calculer :', p, d + n + 1); continue
        if mo == 0 and d + n > D[p] + 1: print('TROP COURT', p, a, 'demande', d + n, 'disponible', D[p])
        if isinstance(mo, tuple) and mo[1] > D[p]: print('TROP COURT', p, mo, D[p])
