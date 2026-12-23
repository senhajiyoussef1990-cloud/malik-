# Outils communs aux petites bêtes à carapace (épisode 3)
from base1 import *
normales = lambda V, F: studio.normales(V, studio.oriente(V, F))   # toujours vers l'extérieur
def carapace(nom, rug=.30, vernis=.45, contraste=.25, relief=.30, taches=7, fin=45, pores=120, **k): return realiste(matiere_attr(nom, rug, Coat_Weight=vernis, Coat_Roughness=.16, **k), taches, fin, pores, contraste, relief, rug=rug)
def segs(P, R, g=1.):   # patte articulée : un tube par article, renflé au milieu, pincé aux articulations
    P = [V3(*p) for p in P]; S = []
    for a, b, r in zip(P, P[1:], R): w = (b - a) / (np.linalg.norm(b - a) + 1e-9) * r; a, b = a - w * .55, b + w * .45; S.append(([tuple(a), tuple((a + b) / 2), tuple(b)], ([0, .10, .30, .70, .90, 1], [r * .55, r * .86, r * 1.04 * g, r * .92, r * .78, r * .50]), (1, 1)))
    return S
def foulee(ph, A, H): ph = ph % 1; return (-A + 2 * A * ph / .62, 0.) if ph < .62 else (A * math.cos(math.pi * (ph - .62) / .38), H * math.sin(math.pi * (ph - .62) / .38))
def genou(h, p, c, haut, sortie, k=.5): return h * (1 - k) + p * k + V3(c * sortie, 0, haut)
def soies(parent, P, D, L, r, mat, courbe=.25, nom='soies'):   # poils raides : base, direction, longueur
    P, D = np.asarray(P, float), np.asarray(D, float); D = D / (np.linalg.norm(D, axis=1, keepdims=True) + 1e-9); n = len(P); u = np.linspace(0, 1, 5)[None, :, None]; X = P[:, None] + D[:, None] * np.reshape(L, (-1, 1, 1)) * u - np.array([0, 0, 1.]) * courbe * np.reshape(L, (-1, 1, 1)) * u ** 2; h = bpy.data.hair_curves.new(nom); h.add_curves([5] * n); h.position_data.foreach_set('vector', X.ravel().astype(np.float32)); h.points.foreach_set('radius', np.tile(r * (1 - .85 * u.ravel()), n).astype(np.float32)); h.materials.append(mat); o = bpy.data.objects.new(nom, h); col.objects.link(o); o.parent = parent; return o
def bouge_soies(o, X): o.data.position_data.foreach_set('vector', X.ravel().astype(np.float32)); o.data.update_tag()
M_SOIE = matiere('soie', (.10, .050, .022), .35)
def sphere_q(n=48, m=64):   # sphère en quadrilatères, axe Z
    t = np.linspace(1e-3, np.pi - 1e-3, n); p = np.linspace(0, 2 * np.pi, m, endpoint=False); W = np.stack([np.sin(t)[:, None] * np.cos(p), np.sin(t)[:, None] * np.sin(p), np.tile(np.cos(t)[:, None], (1, m))], -1).reshape(-1, 3); return W, np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n - 1) for j in range(m)])
def anneaux(ns, na): return np.array([(i * na + j, (i + 1) * na + j, (i + 1) * na + (j + 1) % na, i * na + (j + 1) % na) for i in range(ns - 1) for j in range(na)])
