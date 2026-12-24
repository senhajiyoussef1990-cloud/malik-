# publie_3d.py : épisode 1 en 3D : son complet (pris dans les films), sous-titres, chapitres et liste des musiques
import importlib, json, re, subprocess, sys, wave, numpy as np
sys.path.insert(0, '.')
SB = '/home/user/malik-/super_betes/'; EP = SB + 'ep01_les_immortels/'; M_ = json.load(open(EP + 'voix/repliques.json')); sr = 48000
O = [('ouverture1', 'films/Ep01_ouverture_3D.mp4', 'Gérard, l\'increvable'), ('sandrine', 'films/fiches/Ep01_n6_Sandrine_3D.mp4', 'N°6 · Sandrine, la grenouille surgelée'), ('kevin', 'films/fiches/Ep01_n5_Kevin_3D.mp4', 'N°5 · Kévin, l\'axolotl'),
     ('bernard', 'films/fiches/Ep01_n4_Bernard_3D.mp4', 'N°4 · Bernard, le rat-taupe nu'), ('jeanclaude', 'films/fiches/Ep01_n3_Jean-Claude_3D.mp4', 'N°3 · Papy Jean-Claude, le requin du Groenland'), ('gerard', 'films/fiches/Ep01_n2_Gerard_3D.mp4', 'N°2 · Gérard, le tardigrade'),
     ('josiane', 'films/fiches/Ep01_n1_Josiane_3D.mp4', 'N°1 · Josiane, la méduse immortelle'), ('fin1', 'films/Ep01_fin_3D.mp4', 'Le bilan (et ton pouvoir préféré)')]
t0 = 0; W = []; X = []; CH = []; mus = set()
for a, f, nom in O:
    M = importlib.import_module(f'plan_{a}_n'); n = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(',')); d = n / 24; CH.append((t0, nom)); mus |= {m[0] for m in M.MUSIQUES} | {m[0] for m in getattr(M, 'ACTION', [])}
    for k, t in M.V: W += [(t0 + t + x, t0 + t + y, m) for x, y, m in M_[k]['mots']]
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 's16le', '-ac', '2', '-ar', str(sr), '-'], capture_output=True, check=True).stdout, np.int16).reshape(-1, 2).astype(np.float32)
    N = round((t0 + d) * sr) - round(t0 * sr); x = np.vstack([x, np.zeros((max(0, N - len(x)), 2), np.float32)])[:N].copy(); k = 960; x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]; X.append(x.astype(np.int16)); print(a, round(d, 2), 'plan', round(M.S[-1][1], 2)); t0 += d
w = wave.open('ep/son.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.vstack(X).tobytes()); w.close(); print('durée', t0)
W = [w for w in sorted(W) if not w[2].startswith(('(', '['))]; B = []; c = []
for w in W:
    if c and (len(' '.join(x[2] for x in c + [w])) > 74 or re.search(r'[.!?…]$', c[-1][2]) or w[0] - c[-1][1] > .9): B.append(c); c = []
    c.append(w)
B.append(c); f = lambda x: f'{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x % 1 * 1000):03d}'
def t_(b): s = ' '.join(x[2] for x in b).replace('Kevin', 'Kévin'); return s if len(s) < 42 else (lambda i: s[:i] + '\n' + s[i + 1:])(min((m.start() for m in re.finditer(' ', s)), key=lambda i: abs(i - len(s) / 2)))
open(EP + 'sous_titres.srt', 'w').write('\n'.join(f'{i + 1}\n{f(max(0, b[0][0] - .05))} --> {f(min(b[-1][1] + .25, B[i + 1][0][0] - .06 if i + 1 < len(B) else 1e9))}\n{t_(b)}\n' for i, b in enumerate(B)))
# texte YouTube
from credits import SOURCES
nom = dict(papillon='papillon', chenille='chenille', coccinelle='coccinelle', grues='grues', mousse='mousse'); ph = 'Photos des fenêtres (Wikimedia Commons, recadrées) : ' + ' · '.join(f'{nom.get(k[:-4], k[:-4])}, {a} ({l})' for k, (a, l, p) in SOURCES.items() if k[:-4] in open('fiches_textes.py').read() + open('schemas1.py').read()) + '. Licence CC BY : creativecommons.org/licenses/by/4.0.'
ch = '\n'.join(f'{int(c // 60)}:{int(c % 60):02d} {n}' for c, n in CH); m = 'Images 3D originales. Musique : ' + ', '.join(f'« {x} »' for x in sorted(mus)) + ' de Kevin MacLeod (incompetech.com), licence Creative Commons Attribution 4.0 (creativecommons.org/licenses/by/4.0/).'
s = open(EP + 'youtube.md').read(); s = re.sub(r'0:00 Gérard.*?\n\n', lambda _: ch + '\n\n', s, flags=re.S); s = re.sub(r'(Animation et musique originales\.|Images 3D originales\..*?\n)(.*?)Narration', lambda _: m + '\n' + ph + '\nNarration', s, flags=re.S); s = s.replace('dessin animé', 'animation 3D').replace('`anim/sortie/miniature_ep01.jpg`', '`Ep01_miniature.jpg` (version 3D)'); open(EP + 'youtube.md', 'w').write(s); print(ch); print(m); print(ph)
