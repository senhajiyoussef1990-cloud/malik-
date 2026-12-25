"""Détourage des dessins en couleur sur fond blanc (calque BGRA prémultiplié), avec les outils existants"""
from fable import net_im
from ep99_plus import rot
def detoure_(b, trous=()): return net_im(b, tuple(trous))
