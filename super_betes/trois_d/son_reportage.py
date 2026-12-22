# Bande-son du reportage : narration réelle, forêt, mastication calée sur l'image
import subprocess, sys, os
B = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; S = B + 'anim/sons/'; V = B + 'ep09_les_gloutons/voix/'; D = 13.6; F = 'aresample=48000,aformat=channel_layouts=stereo'
P2, P3 = 103 / 24, 211 / 24; croc = [(P2 + 1.40, .95)]
k = [(j + .5) / 1.9 for j in range(20)]
croc += [(t, .05) for t in k if .2 < t < P2] + [(P2 + t, .17) for t in k if 1.9 < t < 4.4] + [(P3 + t - 3.15, .22) for t in k if 3.2 < t < 5.3]
E = [('0', '3.95', V + 's6_00.mp3'), ('4.5', '1.2', V + 's6_00.mp3'), ('5.62', '3.62', V + 's6_04.mp3')]; I = [x for a, d, f in E for x in ('-ss', a, '-t', d, '-i', f)] + ['-i', S + 'foret_jour.wav', '-i', S + 'crunch.wav', '-i', S + 'vent.wav']
f = [f'[{i}]{F},volume=1.5,adelay={int(t * 1000)}|{int(t * 1000)}[v{i}]' for i, t in enumerate((.7, 6.12, 7.72))]
f += [f'[3]aloop=-1:2e8,atrim=0:{D},{F},volume=0.55[a]', f'[5]aloop=-1:2e8,atrim=0:{D},{F},volume=0.12[w]', f'[4]{F},asplit={len(croc)}' + ''.join(f'[k{i}]' for i in range(len(croc)))]
f += [f'[k{i}]atrim=0:{.6 if v > .5 else .28},afade=t=out:st={.4 if v > .5 else .15}:d=0.13,asetrate={48000 * (1 if v > .5 else (.86 + .05 * (i % 4)))},aresample=48000,volume={v},adelay={int(t * 1000)}|{int(t * 1000)}[c{i}]' for i, (t, v) in enumerate(croc)]
f.append('[v0][v1][v2][a][w]' + ''.join(f'[c{i}]' for i in range(len(croc))) + f'amix=inputs={5 + len(croc)}:normalize=0:duration=longest,atrim=0:{D},loudnorm=I=-15:TP=-1.5,afade=t=in:d=0.5,afade=t=out:st={D - .5}:d=0.5[o]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-filter_complex', ';'.join(f), '-map', '[o]', '-ar', '48000', sys.argv[1]], check=True)
