# Bande-son du reportage : narration réelle, forêt, mastication calée sur l'image
import subprocess, sys, os
B = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; S = B + 'anim/sons/'; V = B + 'ep09_les_gloutons/voix/'; D = 19.2; F = 'aresample=48000,aformat=channel_layouts=stereo'
P1, P2, P3 = 120 / 24, 216 / 24, 324 / 24; croc = [(P2 + 1.40, .95)]
k = [(j + .5) / 1.9 for j in range(20)]
croc += [(P1 + t, .06) for t in k if .2 < t < 3.9] + [(P2 + t, .17) for t in k if 1.9 < t < 4.4] + [(P3 + t - 2.2, .22) for t in k if 2.3 < t < 5.3]
E = [('10.0', '2.45', V + 's6_00.mp3'), ('13.12', '2.8', V + 's6_00.mp3'), ('0', '3.85', V + 's6_01.mp3'), ('4.38', '2.5', V + 's6_01.mp3'), ('5.62', '3.62', V + 's6_04.mp3')]; I = [x for a, d, f in E for x in ('-ss', a, '-t', d, '-i', f)] + ['-i', S + 'foret_jour.wav', '-i', S + 'crunch.wav', '-i', S + 'vent.wav']
f = [f'[{i}]{F},volume=1.5,adelay={int(t * 1000)}|{int(t * 1000)}[v{i}]' for i, t in enumerate((.5, 2.95, 6.0, 10.95, 13.5))]
f += [f'[5]aloop=-1:2e8,atrim=0:{D},{F},volume=0.55[a]', f'[7]aloop=-1:2e8,atrim=0:{D},{F},volume=0.12[w]', f'[6]{F},asplit={len(croc)}' + ''.join(f'[k{i}]' for i in range(len(croc)))]
f += [f'[k{i}]atrim=0:{.6 if v > .5 else .28},afade=t=out:st={.4 if v > .5 else .15}:d=0.13,asetrate={48000 * (1 if v > .5 else (.86 + .05 * (i % 4)))},aresample=48000,volume={v},adelay={int(t * 1000)}|{int(t * 1000)}[c{i}]' for i, (t, v) in enumerate(croc)]
# pas feutrés dans les feuilles mortes : bruit filtré, calé sur les poses de pattes
CY, AP = 1.22, .66; poses = sorted(((n + 0) - ph) * CY for ph in (.25, .75, 0, .5) for n in range(1, 6)); poses = [p for p in poses if .1 < p < P1 - .1]
import numpy as np, wave
sr = 48000; x = np.zeros(int(D * sr)); g = np.random.default_rng(3)
for p in poses:
    n = int(.22 * sr); b = g.normal(size=n); b = np.convolve(b, np.ones(5) / 5, 'same') - np.convolve(b, np.ones(60) / 60, 'same'); b *= np.exp(-np.arange(n) / sr * 22) * (1 + 1.6 * (g.random(n) > .992)); i = int(p * sr); x[i:i + n] += b[:len(x[i:i + n])] * (.75 + .4 * g.random())
w = wave.open('pas.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x * .35, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
I += ['-i', 'pas.wav']; f.append(f'[8]{F},volume=0.55[pas]')
f.append('[v0][v1][v2][v3][v4][a][w][pas]' + ''.join(f'[c{i}]' for i in range(len(croc))) + f'amix=inputs={8 + len(croc)}:normalize=0:duration=longest,atrim=0:{D},loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.5,afade=t=out:st={D - .5}:d=0.5[o]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-filter_complex', ';'.join(f), '-map', '[o]', '-ar', '48000', sys.argv[1]], check=True)
