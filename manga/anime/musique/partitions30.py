"""Partitions originales de 30 JOURS, dans l'esprit de celles de partitions.py : horloge (enquête), masque (le numéro masqué), course (action), pluie (flûte triste), trente (l'amitié), vent (voix aérienne, moments tristes).
usage : partitions30.py [nom ...] -> partitions/<nom>.flac ; REPERES : temps (s) où entre la mélodie et où tombe le sommet"""
import sys
from partitions import *
from partitions import Morceau, chant, motif, tenu, basse, frappe, oct_, duree, ICI
def dure(txt, n): s = sum(float(w.split(':')[1]) for w in txt.split()); assert abs(s - n) < 1e-6, (s, n, txt[:40]); return txt
REPERES = {}
def reperes(nom, M, melodie, sommet): REPERES[nom] = {'~': round(duree(M.bpm, M.rub, melodie), 2), '^': round(duree(M.bpm, M.rub, sommet), 2)}

def horloge():   # tic-tac, pizzicatos, clavecin ; la mélodie enquête, puis tout l'orchestre comprend
    M = Morceau(120, 36, 2.8); reperes('horloge', M, 16, 80); I = 'Gm Gm Eb D'.split(); A = 'Gm Gm Eb D Gm Bb Cm D'.split(); B = 'Eb F Gm Gm Cm Cm D D7'.split(); C = 'Gm F Eb D Cm Gm Ab D'.split(); E = 'Gm F Eb D Cm Gm D Gm'.split()
    a = chant(dure('r:.5 G4:.5 A4:.5 Bb4:.5 D5:1.5 C5:.5 Bb4:1 A4:.5 G4:.5 D4:2 r:.5 G4:.5 Bb4:.5 Eb5:.5 D5:1 Bb4:1 A4:1.5 Bb4:.5 F#4:2 r:.5 G4:.5 A4:.5 Bb4:.5 D5:1 G5:1 F5:1.5 Eb5:.5 D5:2 Eb5:1 D5:.5 C5:.5 G4:1 Eb5:1 D5:1 C5:.5 A4:.5 F#4:2', 32), 16, 94, 12)
    t6 = 'D5:1.5 G5:.5 G5:1 A5:.5 Bb5:.5 A5:1.5 F5:.5 C5:2 G5:1.5 Eb5:.5 Bb5:1 G5:1 F#5:1.5 G5:.5 A5:2 C6:1.5 Bb5:.5 G5:1 Eb5:1 D5:1 G5:1 Bb5:2 '
    c1, c2 = chant(dure(t6 + 'C6:1 Bb5:.5 Ab5:.5 Eb5:2 F#5:1 A5:1 D6:2', 32), 80, 104), chant(dure(t6 + 'C6:1 Bb5:.5 A5:.5 F#5:2 G5:4', 32), 112, 112)
    p = chant(dure('r:1 Bb4:.5 Eb5:.5 G5:1 F5:1 r:1 A4:.5 C5:.5 F5:1 Eb5:1 r:1 Bb4:.5 D5:.5 G5:1.5 F5:.5 D5:3 r:1 r:1 C5:.5 Eb5:.5 G5:1 Bb5:1 Ab5:1.5 G5:.5 Eb5:2 r:1 A4:.5 D5:.5 F#5:1 A5:1 C6:2 A5:2', 32), 48, 82)
    M.piste([(t * .5, .2, 76 if t % 2 else 81, 92 if t % 4 == 0 else 66) for t in range(0, 32 * 5)], 115, -5, .3, .3); M.piste([(t, .2, 84, 62) for t in range(0, 144)], 13, -9, -.3, .4)   # l'horloge
    M.piste(motif(I + A, 0, 43, [0, None, 2, 0, 1, None, 2, 0], .5, 84, tenue=.4) + motif(C + E, 80, 43, [0, 0, 2, 0, 1, 0, 2, 1], .5, 96, tenue=.4), 45, 0, .35, .3)
    M.piste(motif(A, 16, 55, [0, 2, 3, 2, 4, 2, 3, 2], .25, 78) + motif(C + E, 80, 55, [0, 2, 3, 4, 5, 4, 3, 2], .25, 90), 6, -4.5, -.35, .25)
    M.piste(a, 40, .5, .1, .45, jeu='archet'); M.piste(a + oct_(c1) + oct_(c2), 48, 0, .15, .4, jeu='archet'); M.piste(oct_(a, -12), 42, -4, .25, .4, jeu='archet')
    M.piste(p, 0, 0, -.1, .45, echo=.75); M.piste(motif(B, 48, 67, [0, 1, 2, 3, 4, 3, 2, 1], .5, 62, tenue=1.4), 10, -6, .4, .6)
    M.piste(tenu(B, 48, 50, 62) + tenu(C + E, 80, 55, 84), 52, 0, 0, .6, jeu='archet'); M.piste(oct_(c1, -12) + oct_(c2, -12), 52, -1, 0, .6, jeu='archet')
    M.piste(tenu(C + E, 80, 48, 82) + basse(C + E, 80, 31, [(0, 4, 0)], 88) + [(0, 16, 31, 60), (0, 16, 43, 54)], 19, -5.5, 0, .5)
    M.piste(motif(C + E, 80, 43, [0, 0, 1, 0, 2, 0, 1, 0], .25, 92, tenue=.45), 48, -3, .4, .25)
    r = [(i * .5, .42, 12 if i in (3, 6) else 0) for i in range(8)]; M.piste(basse(A, 16, 31, [(0, 1.4, 0), (1.5, .4, 0), (2.5, .9, 0), (3.5, .4, 12)], 94) + basse(B, 48, 31, [(0, 3.8, 0)], 80) + basse(C + E, 80, 31, r, 108), 34, 0, 0, .06)
    for pan, h in ((-.75, .01), (.75, -.01)): g = basse(C + E, 80, 43, [(0, 1.4, 0), (1.5, .45, 0), (2, 1.4, 0), (3.5, .45, 0)], 102); M.piste([(t + h, d, n + k, v) for t, d, n, v in g for k in (0, 7, 12)], 27, -5, pan, .12, amp=True)
    k = frappe('x.....x.', 36, 16, 8, 96, .5) + frappe('....x...', 37, 16, 8, 80, .5) + frappe('xoooxoooxoooxooo', 42, 16, 8, 54) + frappe('x.......', 36, 48, 8, 88, .5) + frappe('xxxxxxxxxxxxxxxx', 38, 76, 1, 90)
    k += frappe('x..xx.x.', 36, 80, 16, 112, .5) + frappe('..x...x.', 38, 80, 16, 110, .5) + frappe('xoxoxoxo', 42, 80, 16, 78, .5) + [(t, 1, 49, 112) for t in (80, 96, 112, 128, 140)] + [(140, 1, 36, 120)]
    M.piste(k, 0, .5, 0, .14, True); M.piste([(t, 4, n, 100) for t, n in ((0, 55), (48, 55), (80, 62), (96, 58), (112, 62), (128, 58), (140, 55))], 14, -5, 0, .7)
    M.piste([(t, 2, n, 108) for t in (48, 80, 96, 112, 128, 140) for n in (43, 38)] + [(76 + i * .25, .25, 43, 58 + 3 * i) for i in range(16)], 47, -2, 0, .45); return M

def masque():   # boîte à musique bancale, cœur qui bat, puis le chœur et l'orgue : quelqu'un te regarde
    M = Morceau(92, 24, 3.6); reperes('masque', M, 16, 48); A = 'Cm Ab Fm G Cm Ab Db G'.split(); C = 'Cm Ab Fm Db Cm Ab G7 Cm'.split(); q = 'G5:.5 Eb5:.5 C5:.5 Eb5:.5 G5:.5 Eb5:.5 B4:.5 Eb5:.5 F#5:.5 Eb5:.5 C5:.5 Eb5:.5 G5:1 r:1'
    bo = [n for t in (0, 8, 80) for n in chant(dure(q, 8), t, 78)] + [n for t in range(16, 48, 8) for n in chant(q, t, 60)]
    a = chant(dure('C5:3 B4:1 Eb5:2 D5:2 C5:2 Ab4:2 G4:4 C5:3 D5:1 Eb5:2 F5:1 Eb5:1 Db5:3 F5:1 D5:2 B4:2', 32), 16, 84); c = chant(dure('G5:2 C6:2 Eb6:3 D6:1 C6:2 Ab5:1 C6:1 Db6:2 F5:2 G5:2 Eb6:1 D6:1 C6:2 Eb6:1 Ab5:1 B5:2 D6:1 G5:1 C6:4', 32), 48, 104)
    M.piste(bo, 10, 0, .15, .6, echo=1.5); M.piste([(t, d, n + 12, v - 14) for t, d, n, v in bo], 8, -8, -.3, .7)
    M.piste(a, 41, 1, -.1, .5, jeu='archet'); M.piste(oct_(a, -12), 42, -2, .15, .5, jeu='archet')
    M.piste(tenu(A, 16, 48, 56) + tenu(C, 48, 60, 88), 44, -4, .3, .5); M.piste(tenu(A[4:], 32, 48, 50) + tenu(C, 48, 48, 88) + oct_(c, -12), 52, 0, 0, .65, jeu='archet')
    M.piste(oct_(c, -12), 48, .5, -.1, .5, jeu='archet'); M.piste(tenu(C, 48, 48, 88) + basse(C, 48, 24, [(0, 4, 0)], 96), 19, -3, 0, .6)
    M.piste(basse(A, 16, 36, [(0, 1.5, 0), (2, .9, 0), (3, .9, 0)], 78) + motif(C, 48, 36, [0, 2, 3, 2, 1, 2, 3, 2], .5, 90, tenue=1.2) + [(t, 3.5, n, 70) for t in (0, 8, 80, 88) for n in (24, 36)], 0, -1, .05, .45)
    M.piste(motif(C, 48, 48, [0, 0, 2, 0, 1, 0, 2, 0], .25, 92, tenue=.45), 48, -2.5, .35, .3); M.piste(basse(A, 16, 24, [(0, 3.9, 0)], 74) + basse(C, 48, 24, [(0, 3.9, 0)], 92) + [(0, 15.8, 24, 60), (80, 15.5, 24, 64)], 43, -2, 0, .4, jeu='archet')
    M.piste([(b + x, .6, 36, v) for b in range(0, 96, 2) for x, v in ((0, 96), (.42, 70)) if not 48 <= b < 80], 116, -2, 0, .35)   # le cœur
    M.piste([(b + x, .8, n, v) for b in range(48, 80, 4) for x, n, v in ((0, 36, 116), (1.5, 36, 86), (2, 43, 104), (3, 36, 92), (3.5, 43, 90))], 116, 1, 0, .4); M.piste([(44 + i * .25, .25, 43, 40 + 4 * i) for i in range(16)] + [(t, 2, 36, 112) for t in (48, 56, 64, 72, 76)], 47, -2, 0, .5)
    M.piste([(t, 5, n, 96) for t, n in ((0, 60), (16, 60), (32, 60), (48, 72), (56, 65), (64, 72), (72, 67), (76, 60))], 14, -3.5, 0, .8); return M

def course():   # cordes en galop, tambours, cuivres et guitare : on court contre la montre
    M = Morceau(152, 38, 2.4); reperes('course', M, 16, 80); A = 'Em Em C D Em G Am B'.split(); B = 'C D Em Em Am Bm C B7'.split(); C = 'Em C G D Em C Am B'.split(); E = 'Em C G D Am C B Em'.split(); T = 2
    h = chant(dure('E4:1.5 B4:.5 B4:2 A4:1 G4:.5 F#4:.5 E4:2 G4:1.5 C5:.5 B4:1 G4:1 A4:1.5 F#4:.5 D4:2 E4:1.5 B4:.5 E5:2 D5:1.5 B4:.5 G4:2 A4:1 C5:1 E5:1 C5:1 B4:2 D#5:2', 32), 16, 100)
    b = chant(dure('G5:3 E5:1 F#5:2 D5:2 B4:4 E5:2 G5:2 A5:3 G5:1 F#5:2 D5:2 E5:2 G5:2 B5:4', 32), 48, 88); t4 = 'E5:1.5 F#5:.5 G5:1 B5:1 A5:1 G5:.5 F#5:.5 E5:2 D5:1.5 G5:.5 B5:2 A5:1.5 G5:.5 F#5:1 D5:1 '
    c1 = chant(dure(t4 + 'E5:1.5 F#5:.5 G5:1 B5:1 C6:1.5 B5:.5 G5:2 A5:1 C6:1 E6:1 C6:1 B5:2 D#6:2', 32), 80, 110); c2 = chant(dure(t4 + 'A5:1.5 B5:.5 C6:1 E6:1 D6:1 C6:.5 B5:.5 G5:2 F#5:1 B5:1 D#6:1 F#6:1 E6:4', 32), 112, 116, T); fin = [(144, 5)]
    o = [0, 0, 0, 1, 0, 0, 2, 0, 0, 0, 3, 0, 2, 0, 1, 0]
    M.piste(motif(['Em'] * 2, 8, 40, o, .25, 84, tenue=.5) + motif(A, 16, 40, o, .25, 92, tenue=.5) + motif(C, 80, 40, o, .25, 102, tenue=.5) + motif(E, 112, 40, o, .25, 106, tr=T, tenue=.5), 48, -.5, .3, .22)
    M.piste(motif(C, 80, 64, [0, 1, 2, 3, 2, 1, 2, 1], .25, 84, tenue=.5) + motif(E, 112, 64, [0, 1, 2, 3, 2, 1, 2, 1], .25, 90, tr=T, tenue=.5), 48, -4.5, -.4, .3)
    M.piste(h + [(t, d, n - 12, v) for t, d, n, v in c1 + c2] + [(144, 5, n, 116) for n in (54, 61, 66)], 60, 1.5, -.25, .45, jeu='archet'); M.piste(c1 + c2 + [(144, 5, n, 114) for n in (66, 69, 73)], 56, 0, .2, .35, jeu='archet')
    M.piste(b + oct_(c1) + oct_(c2), 48, 0, -.15, .4, jeu='archet'); M.piste(tenu(B, 48, 55, 70) + tenu(C, 80, 55, 92) + tenu(E, 112, 55, 100, tr=T), 52, -1, 0, .6, jeu='archet'); M.piste(motif(B, 48, 52, [0, 2, 3, 4, 5, 4, 3, 2], .5, 80, tenue=1.2), 27, -2.5, .35, .35, echo=.75)
    M.piste(tenu(C, 80, 47, 92) + tenu(E, 112, 47, 98, tr=T), 57, -4, .35, .3, jeu='archet')
    r = [(i * .5, .42, 0) for i in range(8)]; M.piste(basse(A, 16, 28, r, 100) + basse(B, 48, 28, [(0, 3.8, 0)], 84) + basse(C, 80, 28, r, 110) + basse(E, 112, 28, r, 112, tr=T) + [(144, 5, 30, 116)], 34, .5, 0, .06)
    ch = [(0, .9, 0), (1, .45, 0), (1.5, .9, 0), (2.5, .45, 0), (3, .9, 0)]
    for pan, d_ in ((-.8, .01), (.8, -.01)): g = basse(A[4:], 32, 40, [(0, 3.8, 0)], 92) + basse(C, 80, 40, ch, 104) + basse(E, 112, 40, ch, 106, tr=T); M.piste([(t + d_, d, n + k, v) for t, d, n, v in g for k in (0, 7, 12)], 27, -3, pan, .12, amp=True)
    M.piste([(t + x, .5, n, v) for t in list(range(0, 48, 4)) + list(range(80, 144, 4)) for x, n, v in ((0, 40, 122), (.75, 40, 86), (1.5, 45, 104), (2, 40, 112), (2.75, 45, 90), (3, 45, 104), (3.5, 45, 96))] + [(144, 2, 40, 127)], 116, 1.5, 0, .4)
    M.piste([(76 + k * .25, .2, 47, 56 + 4 * k) for k in range(16)] + [(t, 1, 40, 112) for t in (16, 48, 80, 96, 112, 128, 144)], 47, -1, 0, .4)
    k = frappe('x.x...x.', 36, 16, 8, 108, .5) + frappe('..x...x.', 38, 16, 8, 104, .5) + frappe('xoxoxoxo', 42, 16, 8, 74, .5) + frappe('x...o...', 36, 48, 8, 84, .5) + frappe('xxxxxxxxxxxxxxxx', 38, 76, 1, 92)
    k += frappe('x.xx..x.', 36, 80, 16, 114, .5) + frappe('..x...x.', 38, 80, 16, 114, .5) + frappe('xoxoxoxo', 46, 80, 16, 66, .5) + [(t, 2, 49, 114) for t in (16, 48, 80, 96, 112, 128, 144)]; M.piste(k, 0, .5, 0, .15, True); return M

def pluie():   # flûte de bambou, koto et piano feutré, puis le violon ; très peu de notes
    M = Morceau(56, 18, 4.2, (.09, 16)); reperes('pluie', M, 8, 40); I = 'Gm Ebmaj7'.split(); A = 'Gm Dm Ebmaj7 Bb Cm Gm Cm D'.split(); C = 'Cm F Bbmaj7 Ebmaj7 Cm D Gm Gm'.split()
    a = chant(dure('D5:3 C5:.5 Bb4:.5 A4:3 r:1 G4:1 Bb4:1 D5:2 F5:1.5 D5:.5 D5:2 Eb5:2 D5:1 C5:1 D5:1 Bb4:1 G4:2 C5:1.5 D5:.5 Eb5:1 G5:1 F#5:1 D5:2 r:1', 32), 8, 86)
    c = chant(dure('G5:1 Eb5:1 C6:2 C6:1 Bb5:.5 A5:.5 F5:2 D6:1.5 C6:.5 Bb5:1 F5:1 G5:3 r:1 Eb6:1.5 D6:.5 C6:1 G5:1 A5:1 Bb5:.5 A5:.5 F#5:2 G5:1.5 F5:.5 D5:1 Bb4:1 G4:4', 32), 40, 98)
    M.piste(motif(I + A, 0, 43, [0, 2, 3, None, 4, None, 3, None], .5, 58, tenue=2.8) + motif(C[:-1], 40, 43, [0, 2, 3, 4, 5, 4, 3, 2], .5, 68, tenue=2.4) + [(68 + k * .25, 4, n, 54) for k, n in enumerate((31, 43, 50, 55, 58, 62))], 0, -.5, -.15, .45, hi=5000)
    M.piste(motif(I, 0, 55, [0, None, 2, None, 3, None, None, 4], .5, 74, tenue=1.6) + motif(A[4:], 24, 55, [0, None, 2, None, 3, None, None, 4], .5, 66, tenue=1.6) + motif(C[4:7], 56, 55, [0, None, 2, None, 3, None, 4, None], .5, 66, tenue=1.6), 107, -4, .4, .5)
    M.piste(a + [(t, d, n - 12, v) for t, d, n, v in c if t >= 56], 77, 2.5, .05, .65, jeu='souffle'); M.piste(c, 40, 1, -.1, .6, jeu='archet'); M.piste(c, 48, .5, -.2, .6, jeu='archet'); M.piste([(t, d, n - 12, v - 4) for t, d, n, v in c], 42, -3, .2, .5, jeu='archet')
    M.piste(tenu(A[4:], 24, 53, 40) + tenu(C, 40, 53, 62), 48, -6, .25, .6, jeu='archet'); M.piste(basse(C, 40, 36, [(0, 3.9, 0)], 66), 43, -6, 0, .35, jeu='archet'); return M

def trente():   # guitare, piano et flûte, puis les cordes : on n'est plus seul
    M = Morceau(92, 20, 2.8, (.05, 16)); reperes('trente', M, 8, 40); I = 'D G'.split(); A = 'D A Bm G D A G A'.split(); C = 'G A F#m Bm G A D D'.split(); O = 'G D'.split()
    a = chant(dure('F#5:1 E5:.5 D5:.5 A4:2 r:.5 C#5:.5 E5:1 A5:1 E5:1 F#5:1.5 E5:.5 D5:2 B4:1 D5:1 G5:1 F#5:1 F#5:1 E5:.5 D5:.5 A5:2 r:.5 G5:.5 F#5:.5 E5:.5 C#5:2 B4:1.5 C#5:.5 D5:1 G5:1 E5:3 r:1', 32), 8, 86)
    c = chant(dure('B5:1.5 A5:.5 G5:1 D6:1 C#6:1.5 B5:.5 A5:2 A5:1 C#6:1 F#6:1.5 E6:.5 D6:3 r:1 B5:1 D6:1 G6:1 F#6:1 E6:1.5 D6:.5 C#6:1 E6:1 D6:4 r:1 F#5:1 E5:.5 D5:.5 A4:1', 32), 40, 102); f = chant('B4:1 D5:1 F#5:2 D5:4', 72, 70)
    M.piste(motif(I + A, 0, 50, [0, 2, 3, 4, 3, 2, 4, 2], .5, 70, tenue=2) + motif(C, 40, 50, [0, 2, 3, 4, 5, 4, 3, 2], .5, 78, tenue=1.8) + motif(O[:1], 72, 50, [0, 2, 3, 4, 3, 2, 4, 2], .5, 60, tenue=2) + [(76 + k * .12, 4, n, 60) for k, n in enumerate((38, 50, 57, 62, 66))], 25, -1, -.3, .35)
    M.piste([(t, d, n - 12, v - 16) for t, d, n, v in a] + tenu(A, 8, 50, 50) + tenu(C, 40, 50, 66) + c + f, 0, -1, .1, .4)
    M.piste(a + f, 73, 1, .1, .5, jeu='souffle'); M.piste(oct_(c, -12), 48, 1.5, -.1, .5, jeu='archet'); M.piste(c, 40, -3, -.2, .5, jeu='archet'); M.piste(tenu(A[4:], 24, 54, 44) + tenu(C, 40, 54, 70) + tenu(O, 72, 54, 44), 48, -5, .25, .55, jeu='archet')
    M.piste(basse(A[4:], 24, 38, [(0, 1.9, 0), (2, 1.9, 7)], 70) + basse(C, 40, 38, [(0, 1.4, 0), (1.5, .4, 0), (2, 1.9, 7)], 84), 32, -2, 0, .15); M.piste(motif(C, 40, 69, [None, 2, None, 3], .5, 66, tenue=.8), 9, -9, .4, .6)
    M.piste(frappe('x.....x.', 36, 40, 7, 78, .5) + frappe('....x...', 37, 40, 7, 66, .5) + frappe('xoxoxoxo', 69, 40, 7, 58, .5) + [(40, 2, 49, 70)], 0, -6, 0, .3, True); return M
def vent():   # voix seule, puis piano et koto, puis cordes et tambours ; la voix reste seule à la fin (moments tristes qui s'ouvrent)
    M = Morceau(76, 26, 4.4, (.07, 16)); reperes('vent', M, 0, 64); T = -2; tr = lambda L, k=0: [(t, d, n + T + k, v) for t, d, n, v in L]
    A = 'Bm G Bm F#m G Bm Em Bm'.split(); P = 'G A F#m Bm'.split(); C = 'Gmaj7 A F#m Bm Em F#m Em Bm'.split(); sc = lambda L: [(t, d, n + T, v) for t, d, n, v in L]
    i = chant(dure('F#4:1 B4:1.5 C#5:.5 D5:2 C#5:.5 B4:.5 G4:2 F#4:1 B4:1 D5:1 F#5:2.5 D5:.5 C#5:2', 16), 0, 82)
    a = chant(dure('F#4:1 B4:1.5 C#5:.5 D5:2 C#5:.5 B4:.5 G4:2 F#4:1 B4:1 D5:1 F#5:2.5 D5:.5 C#5:2 G5:1.5 F#5:.5 D5:1 C#5:1 B4:1 C#5:.5 D5:.5 F#4:2 G4:1 B4:1 D5:1 C#5:1 B4:3 r:1', 32), 16, 88)
    p = chant(dure('B4:1 D5:1 G5:2 F#5:1 E5:.5 C#5:.5 A4:2 A4:1 C#5:1 F#5:1.5 E5:.5 D5:3 r:1', 16), 48, 84)
    c = chant(dure('B4:.5 D5:.5 F#5:2 A5:1 B5:2.5 A5:.5 F#5:1 D6:1.5 C#6:.5 A5:1 F#5:1 B5:3 r:1 G5:.5 A5:.5 B5:2 D6:1 C#6:1.5 B5:.5 A5:1 F#5:1 E5:1 G5:1 F#5:1 D5:1 C#5:1 B4:3', 32), 64, 106); f = chant('F#4:1 B4:1.5 C#5:.5 D5:2 C#5:1 B4:2', 96, 72)
    M.piste(sc(i + a + p + c + f), 53, 3, 0, .75, jeu='archet'); M.piste(sc(c), 52, -4, 0, .8, jeu='archet')   # la voix, puis le chœur derrière elle
    M.piste(sc([(0, 15.8, 35, 50), (0, 15.8, 47, 46)] + tenu(['Bm'], 96, 47, 44, bat=8)), 89, -9, 0, .8)
    M.piste(sc(motif(A, 16, 47, [0, 2, 3, 4, 5, 4, 3, 2], .5, 58, tenue=2.6) + motif(P, 48, 47, [0, 2, 3, 4, 5, 4, 3, 2], .5, 66, tenue=2.4) + motif(C, 64, 47, [0, 2, 3, 5, 4, 3, 5, 4], .5, 80, tenue=2.2) + basse(C, 64, 35, [(0, 3.9, 0)], 84)), 0, -1, -.15, .45, hi=6500)
    M.piste(sc(motif(A[4:], 32, 59, [None, 2, None, 3, None, None, 4, None], .5, 64, tenue=1.6) + motif(P, 48, 59, [0, None, 2, 3, None, 4, None, 5], .5, 70, tenue=1.6)), 107, -4.5, .4, .55, echo=.75)
    M.piste(sc(chant('r:2 F#5:1 G5:1 F#5:2 D5:2', 24, 66) + chant('r:1 F#5:.5 G5:.5 B5:2 A5:1 F#5:3', 40, 70)), 77, -3, .3, .7, jeu='souffle')
    M.piste(sc(tenu(A[4:], 32, 57, 40) + tenu(P, 48, 57, 58) + tenu(C, 64, 57, 88)), 48, -3.5, .2, .6, jeu='archet'); M.piste(sc(oct_(c, 0)), 48, 0, -.2, .5, jeu='archet'); M.piste(sc(oct_(c, -12)), 42, -2, .2, .45, jeu='archet')
    M.piste(sc(chant('B3:2 D4:2 C#4:2 E4:2 C#4:2 A3:2 B3:2 F#4:2', 48, 72)), 42, -2.5, .2, .5, jeu='archet'); M.piste(sc(basse(P, 48, 35, [(0, 3.9, 0)], 62) + basse(C, 64, 35, [(0, 3.9, 0)], 88)), 43, -3.5, 0, .35, jeu='archet')
    M.piste([(t + x, .8, n, v) for t in range(64, 96, 4) for x, n, v in ((0, 38, 112), (1.5, 38, 74), (2, 45, 96), (3, 38, 84), (3.5, 45, 82))] + [(60 + k * .25, .25, 45, 34 + 5 * k) for k in range(16)], 116, -1.5, 0, .5); M.piste([(t, 3, 49, v) for t, v in ((64, 92), (80, 84))] + [(62 + k * .25, .25, 49, 24 + 6 * k) for k in range(8)], 0, -9, 0, .5, True)
    return M
if __name__ == '__main__':
    import json; D = ICI / 'partitions'
    for n in sys.argv[1:] or ('horloge', 'masque', 'course', 'pluie', 'trente', 'vent'): print(n, round(globals()[n]().rend(D / f'{n}.flac'), 1), 's', flush=True)
    print(json.dumps(REPERES))
