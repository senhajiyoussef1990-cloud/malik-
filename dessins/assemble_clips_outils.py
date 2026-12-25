"""Agrandit une image de Grok (704×1280) en 1080×1920, avec un peu de netteté"""
import cv2, numpy as np
def agrandi(i):
    h, w = i.shape[:2]; e = max(1080 / w, 1920 / h); g = cv2.resize(i, None, fx=e, fy=e, interpolation=cv2.INTER_LANCZOS4); u, v = (g.shape[0] - 1920) // 2, (g.shape[1] - 1080) // 2; g = g[u:u + 1920, v:v + 1080].astype(np.float32); return np.clip(g + .35 * (g - cv2.GaussianBlur(g, (0, 0), 1.6)), 0, 255)
