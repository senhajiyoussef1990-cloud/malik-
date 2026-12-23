# Tubes à section libre (anneaux, plaques, ventouses) le long d'une courbe, avec repère qui ne vrille pas
from arthro import *
LI = lambda P, a, b, k: mx(T1(a, len(P)), T1(b, len(P)), np.clip(k, 0, 1) * np.ones(len(P)))
def repere(C, up=(0, 0, 1)):
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; A = np.zeros_like(C); a = V3(*up)
    for i in range(len(C)): a = a - T[i] * (a @ T[i]); a = a / (np.linalg.norm(a) + 1e-9); A[i] = a
    return T, A, np.cross(T, A)
def gaine(C, R, m=24, up=(0, 0, 1)):   # R : (n,) ou (n, m) ; angle 0 = direction 'up'
    T, A, B = repere(C, up); a = np.linspace(0, 2 * np.pi, m, endpoint=False); R = np.asarray(R, float); R = R[:, None] * np.ones(m) if R.ndim == 1 else R
    return (C[:, None] + R[..., None] * (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None])).reshape(-1, 3), (T, A, B)
def grille(n, m): return np.array([(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)])
def ik2(a, b, l1, l2, sens): d = b - a; L = min(np.linalg.norm(d), (l1 + l2) * .995); u = d / (np.linalg.norm(d) + 1e-9); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(0, l1 * l1 - x * x)); s = V3(*sens); s = s - u * (s @ u); s /= np.linalg.norm(s); return a + u * x + s * h, a + u * L
def boutons(V, N, K, h, r):   # verrues : bosses centrées sur les points K
    from scipy.spatial import cKDTree
    d, i = cKDTree(K).query(V); q = d / np.asarray(r)[i] if np.ndim(r) else d / r; return V + N * (np.asarray(h)[i] if np.ndim(h) else h * np.ones(len(V)))[:, None] * np.exp(-q ** 2)[:, None], np.exp(-q ** 2), i
