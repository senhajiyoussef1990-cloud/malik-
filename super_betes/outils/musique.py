#!/usr/bin/env python3
"""Musique originale de Super-Bêtes, composée par programme (aucun échantillon externe, aucune IA de musique).

  python musique.py ../ep02_les_arnaqueurs

1. compose chaque ambiance en MIDI (progressions d'accords et motifs écrits ici),
2. la joue avec FluidSynth et la banque General MIDI libre FluidR3 (instruments réels échantillonnés),
3. assemble le fond musical de l'épisode section par section (fondus enchaînés),
4. baisse la musique sous la voix (« ducking ») et écrit <ep>/musique/fond.wav.
Le minutage vient de anim/travail/tl_<ep>.json, écrit par rendu_episode.js --tl.
"""
import json, math, os, subprocess, sys
import numpy as np
import mido

ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI)
SF2 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"; SR = 48000
CACHE = os.path.join(RACINE, "anim", "travail", "musique"); os.makedirs(CACHE, exist_ok=True)

class Morceau:
    def __init__(self, bpm): self.bpm, self.ev, self.prog = bpm, [], {}
    def instr(self, ch, prog): self.prog[ch] = prog
    def n(self, ch, note, deb, dur, vel=90):  # deb, dur en temps (noires)
        self.ev.append((deb, 1, ch, note, vel)); self.ev.append((deb + dur * .95, 0, ch, note, 0))
    def ecrire(self, f):
        m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr)
        tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(self.bpm)))
        for ch, p in self.prog.items():
            if ch != 9: tr.append(mido.Message('program_change', channel=ch, program=p))
            tr.append(mido.Message('control_change', channel=ch, control=91, value=50))
        t0 = 0
        for deb, on, ch, note, vel in sorted(self.ev, key=lambda e: (e[0], e[1])):
            tk = int(round(deb * 480)); tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=int(note), velocity=int(vel), time=tk - t0)); t0 = tk
        m.save(f)

NOTES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def accord(nom, oct=4):
    """'Am', 'G7', 'Fmaj7', 'Dm7', 'E7' -> notes MIDI (fondamentale à l'octave donnée)"""
    r = NOTES[nom[0]]; i = 1
    if len(nom) > 1 and nom[1] in '#b': r += 1 if nom[1] == '#' else -1; i = 2
    q = nom[i:]; base = 12 * (oct + 1) + r
    tierce = 3 if q.startswith('m') and not q.startswith('maj') else 4
    iv = [0, tierce, 7]
    if '7' in q: iv.append(11 if 'maj' in q else 10)
    if 'dim' in q: iv = [0, 3, 6, 9]
    return [base + x for x in iv]
KICK, SNARE, HAT, OHAT, RIDE, BRUSH, CLAP, TOM, CRASH, SHAKER, TIMP = 36, 38, 42, 46, 51, 40, 39, 45, 49, 70, 41

# ---------------------------------------------------------------- les ambiances (chaque fonction remplit `mesures` mesures à 4 temps)
def polar(m, mesures):        # série policière : cordes graves en ostinato, pizzicati, timbales, mineur
    m.bpm = 96; m.instr(0, 48); m.instr(1, 45); m.instr(2, 47); m.instr(3, 70); m.instr(9, 0)
    prog = ['Am', 'Am', 'F', 'E']
    for b in range(mesures):
        a = accord(prog[b % 4], 3); t = b * 4
        m.n(0, a[0] - 12, t, 4, 70); m.n(0, a[1], t, 4, 45); m.n(0, a[2], t, 4, 45)
        for k in range(8): m.n(1, a[[0, 2, 1, 2][k % 4]] + 12, t + k * .5, .3, 75 if k % 2 == 0 else 55)
        if b % 2 == 0: m.n(2, 45 if prog[b % 4] != 'E' else 40, t, 1, 100)
        if b % 4 == 3: m.n(3, 64, t + 2, 1, 70); m.n(3, 63, t + 3, 1, 70)
        m.n(9, TIMP, t, .5, 60); m.n(9, SHAKER, t + 1.5, .2, 30); m.n(9, SHAKER, t + 3.5, .2, 30)
def fanfare(m, mesures):      # générique : cuivres et timbales, majeur, court
    m.bpm = 120; m.instr(0, 61); m.instr(1, 56); m.instr(2, 48); m.instr(9, 0)
    mel = [(67, 0, .5), (67, .5, .5), (72, 1, 1), (76, 2, 1.5), (74, 3.5, .5), (72, 4, 1), (79, 5, 3)]
    for p, d, l in mel: m.n(1, p, d, l, 110)
    for b, c in enumerate(['C', 'F', 'G', 'C']):
        a = accord(c, 3); [m.n(0, x, b * 2, 2, 90) for x in a]; [m.n(2, x + 12, b * 2, 2, 70) for x in a]
        m.n(9, TIMP, b * 2, .5, 100); m.n(9, CRASH, b * 2, 1, 70 if b in (0, 3) else 0)
def banjo(m, mesures):        # country folk : banjo en arpèges roulés, contrebasse, balais
    m.bpm = 112; m.instr(0, 105); m.instr(1, 32); m.instr(2, 22); m.instr(9, 0)
    prog = ['G', 'G', 'C', 'G', 'G', 'D', 'C', 'D']
    for b in range(mesures):
        c = prog[b % 8]; a = accord(c, 4); t = b * 4
        roul = [a[0], a[2], a[1] + 12, a[0] + 12, a[2], a[1] + 12, a[0] + 12, a[2]]
        for k in range(16): m.n(0, roul[k % 8], t + k * .25, .25, 70 + (15 if k % 4 == 0 else 0))
        r = a[0] - 24; m.n(1, r, t, 1, 95); m.n(1, r + 7, t + 2, 1, 85)
        if b % 8 in (5, 7): m.n(2, [74, 76, 79, 81][b % 4], t, 2, 60); m.n(2, [72, 74, 76, 79][b % 4], t + 2, 2, 60)
        for k in range(4): m.n(9, BRUSH if k % 2 else KICK, t + k, .2, 50)
def jazz(m, mesures):         # jazz d'arnaque : contrebasse qui marche, vibraphone, trompette bouchée, balais swing
    m.bpm = 132; m.instr(0, 32); m.instr(1, 11); m.instr(2, 59); m.instr(9, 0)
    prog = ['Dm7', 'G7', 'Cmaj7', 'A7']
    riff = [(74, 0, .66), (77, .66, .34), (76, 1, .5), (74, 1.66, .34), (72, 2, 1.5)]
    for b in range(mesures):
        a = accord(prog[b % 4], 3); t = b * 4; r = a[0] - 12
        for k, x in enumerate([r, r + 4, r + 7, r + 9]): m.n(0, x, t + k, .9, 90)
        m.n(1, a[1] + 12, t + .66, .3, 60); m.n(1, a[3] + 12 if len(a) > 3 else a[2] + 12, t + .66, .3, 55); m.n(1, a[1] + 12, t + 2.66, .3, 55)
        if b % 8 in (0, 4): [m.n(2, p + (0 if b % 8 == 0 else -2), t + d, l, 70) for p, d, l in riff]
        for k in range(4): m.n(9, RIDE, t + k, .2, 55); m.n(9, RIDE, t + k + .66, .2, 40)
        m.n(9, 44, t + 1, .2, 45); m.n(9, 44, t + 3, .2, 45)
def slow80(m, mesures):       # slow des années 80 : nappe, piano électrique, saxophone ténor, boîte à rythmes douce
    m.bpm = 74; m.instr(0, 89); m.instr(1, 4); m.instr(2, 66); m.instr(3, 33); m.instr(9, 0)
    prog = ['Fmaj7', 'Em7', 'Dm7', 'Cmaj7']
    sax = [[(76, 0, 1.5), (74, 1.5, .5), (72, 2, 2)], [(74, 0, 1), (72, 1, 1), (71, 2, 2)], [(69, 0, 1.5), (72, 1.5, .5), (74, 2, 2)], [(72, 0, 4)]]
    for b in range(mesures):
        a = accord(prog[b % 4], 4); t = b * 4
        [m.n(0, x, t, 4, 45) for x in a]
        for k in (0, 1.5, 2, 3): [m.n(1, x - 12, t + k, .9, 50) for x in a[1:]]
        m.n(3, a[0] - 24, t, 1.5, 80); m.n(3, a[0] - 24, t + 1.5, .5, 70); m.n(3, a[0] - 17, t + 2, 2, 75)
        if b % 8 >= 4: [m.n(2, p, t + d, l, 75) for p, d, l in sax[b % 4]]
        m.n(9, KICK, t, .2, 60); m.n(9, CLAP, t + 1, .2, 45); m.n(9, KICK, t + 2.5, .2, 50); m.n(9, CLAP, t + 3, .2, 45)
        for k in range(8): m.n(9, HAT, t + k * .5, .1, 30)
def electro(m, mesures):      # défilé de mode : basse synthé, grosse caisse à chaque temps, synthé « pluck »
    m.bpm = 122; m.instr(0, 38); m.instr(1, 81); m.instr(2, 90); m.instr(9, 0)
    prog = ['Am', 'F', 'C', 'G']
    for b in range(mesures):
        a = accord(prog[b % 4], 4); t = b * 4
        for k in range(8): m.n(0, a[0] - 24 + (12 if k % 2 else 0), t + k * .5, .4, 85)
        for k, i in enumerate([0, 2, 1, 2, 0, 2, 1, 2]): m.n(1, a[i] + 12, t + k * .5 + .25, .2, 55)
        [m.n(2, x, t, 4, 35) for x in a]
        for k in range(4): m.n(9, KICK, t + k, .2, 90); m.n(9, OHAT, t + k + .5, .2, 45)
        m.n(9, CLAP, t + 1, .2, 60); m.n(9, CLAP, t + 3, .2, 60)
def casse(m, mesures):        # film de casse : pizzicati sur la pointe des pieds, basson, clarinette, chromatisme
    m.bpm = 104; m.instr(0, 45); m.instr(1, 70); m.instr(2, 71); m.instr(3, 32); m.instr(9, 0)
    prog = ['Em', 'Em', 'C', 'B7']
    for b in range(mesures):
        a = accord(prog[b % 4], 3); t = b * 4
        for k, x in enumerate([a[0], a[2], a[1] + 12, a[2]]): m.n(0, x + 12, t + k, .3, 70)
        m.n(3, a[0] - 12, t, .5, 85); m.n(3, a[0] - 13, t + 1.5, .5, 70); m.n(3, a[0] - 12, t + 2, .5, 85); m.n(3, a[0] - 5, t + 3.5, .5, 70)
        if b % 4 == 1: [m.n(1, p, t + d, .4, 75) for p, d in [(52, 0), (51, .5), (52, 1), (55, 2), (54, 2.5), (55, 3)]]
        if b % 8 == 3: [m.n(2, p, t + d, .5, 70) for p, d in [(71, 0), (70, .5), (71, 1), (74, 1.5), (78, 2), (75, 3)]]
        m.n(9, BRUSH, t + 1, .2, 35); m.n(9, BRUSH, t + 3, .2, 35); m.n(9, SHAKER, t + 2.5, .2, 30)
def espion(m, mesures):       # espionnage : guitare électrique claire en ostinato, cuivres en accents, batterie surf
    m.bpm = 126; m.instr(0, 27); m.instr(1, 33); m.instr(2, 61); m.instr(3, 50); m.instr(9, 0)
    prog = ['Em', 'Em', 'C', 'B7']
    for b in range(mesures):
        a = accord(prog[b % 4], 3); t = b * 4; r = a[0]
        for k, x in enumerate([r, r + 1, r + 2, r + 1] * 2): m.n(0, x + 12, t + k * .5, .4, 80)
        m.n(1, r - 12, t, 1, 90); m.n(1, r - 12, t + 1.5, .5, 80); m.n(1, r - 5, t + 2, 1, 85)
        if b % 4 == 3: [m.n(2, x + 12, t + 3, .8, 100) for x in a[:3]]
        [m.n(3, x + 12, t, 4, 35) for x in a[:3]]
        for k in range(4): m.n(9, RIDE, t + k, .2, 50); m.n(9, RIDE, t + k + .5, .2, 35)
        m.n(9, KICK, t, .2, 80); m.n(9, SNARE, t + 1, .2, 55); m.n(9, KICK, t + 2, .2, 75); m.n(9, SNARE, t + 3, .2, 55)
def theme(m, mesures):        # thème de la série, version héroïque et enjouée
    m.bpm = 116; m.instr(0, 48); m.instr(1, 61); m.instr(2, 73); m.instr(3, 33); m.instr(9, 0)
    prog = ['C', 'Am', 'F', 'G']
    mel = [[(72, 0, 1), (76, 1, 1), (79, 2, 1.5), (77, 3.5, .5)], [(76, 0, 2), (72, 2, 2)], [(74, 0, 1), (77, 1, 1), (81, 2, 1.5), (79, 3.5, .5)], [(79, 0, 3), (74, 3, 1)]]
    for b in range(mesures):
        a = accord(prog[b % 4], 3); t = b * 4
        [m.n(0, x + 12, t, 4, 55) for x in a]; m.n(3, a[0] - 12, t, 1, 90); m.n(3, a[0] - 5, t + 2, 1, 80)
        for k in (0, 2.5): [m.n(1, x + 12, t + k, .4, 70) for x in a]
        [m.n(2, p + 12, t + d, l, 75) for p, d, l in mel[b % 4]]
        for k in range(4): m.n(9, KICK if k % 2 == 0 else SNARE, t + k, .2, 65); m.n(9, HAT, t + k + .5, .1, 40)

AMB = {f.__name__: f for f in (polar, fanfare, banjo, jazz, slow80, electro, casse, espion, theme)}

# ---------------------------------------------------------------- musiques libres de droit (Kevin MacLeod, incompetech.com, CC BY 4.0)
BIBLIO = os.path.join(RACINE, "musique_libre")
LIBRE = {
    "polar": ["Investigations", "Spy Glass", "Mining by Moonlight", "Overcast"],
    "fanfare": ["Monkeys Spinning Monkeys", "Fluffing a Duck"],
    "banjo": ["Hillbilly Swing", "Thatched Villagers"],
    "jazz": ["Hep Cats", "Fig Leaf Rag", "Bossa Antigua"],
    "slow80": ["Smooth Lovin", "Local Forecast - Elevator"],
    "electro": ["Pixelland", "Run Amok", "Pamgaea"],
    "casse": ["Scheming Weasel faster", "Sneaky Adventure"],
    "espion": ["Sneaky Snitch", "Quirky Dog"],
    "theme": ["Carefree", "Merry Go", "Wallpaper"],
}
UTILISES = []
def libre(nom, duree, graine):
    """morceau de la bibliothèque pour l'ambiance `nom` (choisi selon l'épisode), bouclé avec fondu, niveau normalisé"""
    titre = LIBRE[nom][graine % len(LIBRE[nom])]
    if titre not in UTILISES: UTILISES.append(titre)
    f = os.path.join(CACHE, f"libre_{titre}.f32")
    if not os.path.exists(f):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(BIBLIO, titre + ".mp3"), "-ac", "2", "-ar", str(SR), "-f", "f32le", f], check=True)
    x = np.fromfile(f, np.float32).reshape(-1, 2)
    x = x * (.06 / max(1e-4, float(np.sqrt(np.mean(x ** 2)))))
    n = int((duree + 1) * SR); xf = int(2 * SR); out = x.copy()
    while len(out) < n:   # boucle avec fondu enchaîné de 2 s
        r = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
        out = np.concatenate([out[:-xf], out[-xf:] * (1 - r) + x[:xf] * r, x[xf:]])
    return out[:n]

def joue(nom, duree):
    """rend l'ambiance `nom` sur au moins `duree` s, renvoie un tableau stéréo float32"""
    f = os.path.join(CACHE, f"{nom}_{int(duree)}.wav")
    if not os.path.exists(f):
        m = Morceau(100); AMB[nom](m, 1)
        mesures = max(4, math.ceil((duree + 4) * m.bpm / 60 / 4)) if nom != 'fanfare' else 4
        m = Morceau(100); AMB[nom](m, mesures)
        mid = f[:-4] + ".mid"; m.ecrire(mid)
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.8", "-r", str(SR), "-F", f, SF2, mid], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"])
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * .06     # niveau RMS commun (assez bas sous la voix)

# ---------------------------------------------------------------- plan musical par épisode : (début, fin, ambiance, volume)
def plan_ep02(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, R["s0_01"]["t"] - .15, "polar", 1.0),          # la « victime »… coupé net au klaxon
        (R["s0_02"]["t"] + .2, mot("s0_02", "bienvenue") - .1, "polar", .6),
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "banjo", 1.0), (s("s5"), f("s5"), "jazz", 1.0), (s("s4"), f("s4"), "slow80", 1.0),
        (s("s3"), f("s3"), "electro", .9), (s("s2"), f("s2"), "casse", 1.0), (s("s1"), f("s1"), "espion", .95),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]
def plan_ep03(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, R["s0_01"]["t"] - .3, "polar", .9),                # le culturiste… coupé au klaxon de Roger
        (R["s0_01"]["t"] + .3, mot("s0_02", "bienvenue") - .1, "espion", .6),
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "jazz", 1.0), (s("s5"), f("s5"), "casse", 1.0), (s("s4"), f("s4"), "espion", .95),
        (s("s3"), f("s3"), "banjo", 1.0), (s("s2"), f("s2"), "slow80", 1.0), (s("s1"), f("s1"), "electro", .9),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]
def plan_ep04(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, mot("s0_02", "bienvenue") - .1, "jazz", .7),        # la vitrine de l'agence
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "banjo", 1.0), (s("s5"), f("s5"), "polar", .9), (s("s4"), f("s4"), "espion", .95),
        (s("s3"), f("s3"), "electro", .85), (s("s2"), f("s2"), "slow80", 1.0), (s("s1"), f("s1"), "jazz", 1.0),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]
def plan_ep05(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, mot("s0_02", "bienvenue") - .1, "espion", .7),      # la vitrine de la grenouille
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "jazz", .9), (s("s5"), f("s5"), "banjo", 1.0), (s("s4"), f("s4"), "casse", .9),
        (s("s3"), f("s3"), "electro", .85), (s("s2"), f("s2"), "polar", .95), (s("s1"), f("s1"), "espion", 1.0),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]
def plan_ep06(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, mot("s0_02", "bienvenue") - .1, "electro", .7),     # le radar et la voiture de course
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "espion", .95), (s("s5"), f("s5"), "electro", .85), (s("s4"), f("s4"), "banjo", 1.0),
        (s("s3"), f("s3"), "casse", .9), (s("s2"), f("s2"), "slow80", 1.0), (s("s1"), f("s1"), "polar", .95),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]
def plan_ep07(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, mot("s0_02", "bienvenue") - .1, "slow80", .7),      # la maman fatiguée, puis Odette
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "jazz", 1.0), (s("s5"), f("s5"), "casse", .9), (s("s4"), f("s4"), "banjo", 1.0),
        (s("s3"), f("s3"), "espion", .95), (s("s2"), f("s2"), "slow80", 1.0), (s("s1"), f("s1"), "polar", .9),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]
def plan_ep08(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, mot("s0_02", "bienvenue") - .1, "jazz", .7),        # le candidat humain, puis Colette
        (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "espion", .95), (s("s5"), f("s5"), "polar", .9), (s("s4"), f("s4"), "slow80", 1.0),
        (s("s3"), f("s3"), "casse", .9), (s("s2"), f("s2"), "electro", .85), (s("s1"), f("s1"), "banjo", 1.0),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]

# saison 2 : même trame pour tous les épisodes, ambiances choisies par épisode (ouverture, n°6 … n°1)
AMB_S2 = {
    "ep09": ["jazz", "slow80", "banjo", "casse", "polar", "electro", "slow80"],
    "ep10": ["espion", "casse", "banjo", "espion", "polar", "slow80", "casse"],
    "ep11": ["slow80", "slow80", "jazz", "banjo", "slow80", "casse", "polar"],
    "ep12": ["electro", "banjo", "electro", "jazz", "slow80", "casse", "polar"],
    "ep13": ["jazz", "banjo", "polar", "slow80", "electro", "espion", "slow80"],
    "ep14": ["slow80", "electro", "banjo", "jazz", "electro", "slow80", "jazz"],
    "ep15": ["banjo", "jazz", "slow80", "casse", "banjo", "polar", "slow80"],
    "ep16": ["casse", "electro", "polar", "banjo", "casse", "espion", "slow80"],
}
def plan_s2(nom):
    A = AMB_S2[nom]
    def plan(S, R, mot):
        s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
        return [(0, mot("s0_02", "bienvenue") - .1, A[0], .7), (mot("s0_02", "bienvenue") - .1, f("s0") + .5, "fanfare", 1.1)] + \
            [(s(k), f(k), A[i + 1], .9) for i, k in enumerate(["s6", "s5", "s4", "s3", "s2", "s1"])] + [(s("sconclusion"), f("sconclusion") + 3, "theme", 1.0)]
    return plan
def plan_ep01(S, R, mot):
    s = lambda i: S[i]["debut"]; f = lambda i: S[i]["fin"]
    return [
        (0, R["s0_01"]["t"] - .15, "polar", 1.0), (R["s0_02"]["t"], f("s0") + .5, "fanfare", 1.1),
        (s("s6"), f("s6"), "banjo", 1.0), (s("s5"), f("s5"), "electro", .8), (s("s4"), f("s4"), "casse", 1.0),
        (s("s3"), f("s3"), "slow80", 1.0), (s("s2"), f("s2"), "jazz", 1.0), (s("s1"), f("s1"), "espion", .9),
        (s("sconclusion"), f("sconclusion") + 3, "theme", 1.0),
    ]

if __name__ == "__main__":
    ep = os.path.abspath(sys.argv[1]); nom = os.path.basename(ep)
    tl = json.load(open(os.path.join(RACINE, "anim", "travail", f"tl_{nom}.json")))
    S, R, duree = tl["S"], tl["R"], tl["duree"]
    def mot(rid, w):
        import unicodedata
        n = lambda s: "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(ch) != "Mn")
        for a, _, m in R[rid]["mots"]:
            if n(m).strip(".,!?«» :").startswith(n(w)): return R[rid]["t"] + a
        return R[rid]["t"]
    plan = {"ep02": plan_ep02, "ep03": plan_ep03, "ep04": plan_ep04, "ep05": plan_ep05, "ep06": plan_ep06, "ep07": plan_ep07, "ep08": plan_ep08, **{k: plan_s2(k) for k in AMB_S2}}.get(nom[:4], plan_ep01)(S, R, mot)
    N = int((duree + 1) * SR); fond = np.zeros((N, 2), np.float32)
    numero = int(nom[2:4]) if nom[2:4].isdigit() else 1
    for k, (a, b, amb, vol) in enumerate(plan):
        x = libre(amb, b - a + 2, numero + k) if os.environ.get("MUSIQUE") != "synth" else joue(amb, b - a + 2); n = min(int((b - a) * SR), len(x)); i0 = int(a * SR)
        env = np.ones(n, np.float32); fi, fo = int(.4 * SR), int(1.0 * SR)
        env[:fi] = np.linspace(0, 1, fi)[:n]; env[-fo:] *= np.linspace(1, 0, min(fo, n))
        seg = x[:n] * env[:, None] * vol; fond[i0:i0 + n] += seg[:max(0, min(n, N - i0))]
    # ducking : la musique descend de ~14 dB quand le narrateur parle (fenêtres de mots, adoucies)
    voix = np.zeros(N, np.float32)
    for r in R.values():
        for a, b, _ in r["mots"]: voix[int((r["t"] + a) * SR):int((r["t"] + b) * SR)] = 1
    pas = 480; v = np.convolve(voix[::pas], np.ones(12) / 12, mode="same")
    v = np.clip(v * 2, 0, 1); gain = np.interp(np.arange(N), np.arange(len(v)) * pas, 1 - .8 * v).astype(np.float32)
    fond *= gain[:, None]
    os.makedirs(os.path.join(ep, "musique"), exist_ok=True)
    out = os.path.join(ep, "musique", "fond.wav")
    pcm = (np.clip(fond, -1, 1) * 32767).astype(np.int16)
    import wave
    json.dump(UTILISES, open(os.path.join(ep, "musique", "credits.json"), "w"), ensure_ascii=False)
    with wave.open(out, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print("musique :", out, f"{duree:.1f} s", len(plan), "ambiances")
