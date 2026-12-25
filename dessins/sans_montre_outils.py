"""Courbe lisse passant par des points"""
import numpy as np
def courbe(P, n=12):
    P = np.float32(P); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); R = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; R.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(R + [P[-1]])
