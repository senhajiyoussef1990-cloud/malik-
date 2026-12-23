"""Deux séries, mêmes outils : '01' ou 'ep01' -> le_manipulateur/ep01, 'J01' ou 'epJ01' -> trente_jours/ep01 (images dans anime/epJ01)
serie.py NN : dossier de l'épisode et nom de la vidéo, pour les scripts bash"""
import sys
from pathlib import Path
MANGA = Path(__file__).resolve().parents[2]
def dossier(n):
    n = str(n).removeprefix('ep'); return MANGA / ('trente_jours' if n[0] == 'J' else 'le_manipulateur') / f"ep{n.lstrip('J')}"
def video(n):
    n = str(n).removeprefix('ep'); return f'30_JOURS_ANIME_EP{n[1:]}' if n[0] == 'J' else f'LE_MANIPULATEUR_ANIME_EP{n}'
if __name__ == '__main__': print(dossier(sys.argv[1]), video(sys.argv[1]))
