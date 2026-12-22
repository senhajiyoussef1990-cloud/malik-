"""Assemble voix + musique + vidéo -> MP4 final (≈ -14 LUFS, crête ≤ -1 dBTP)."""
import argparse, json, subprocess
from pathlib import Path

ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--music', type=float, default=-27)
ap.add_argument('--duck', action='store_true', help='baisse musique et bruitages quand la voix parle')
a = ap.parse_args()
out = Path(a.out); tm = json.load(open(out / 'timing.json'))
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', str(out / 'video.mp4'), '-i', str(out / 'music_sfx.wav')]
fl = []
for i, s in enumerate(tm['scenes']):
    cmd += ['-i', str(out / 'voix' / s['voix'])]
    ms = int((s['start'] + 0.25) * 1000)
    fl.append(f"[{i+2}:a]aresample=48000,aformat=channel_layouts=mono,adelay={ms}[v{i}]")
n = len(tm['scenes'])
# son 2 (voix jouée) : plus chaud, plus clair, compression légère ; le niveau est réglé d'un seul gain, mesuré avant
VOIX2 = ("highpass=f=75,equalizer=f=170:t=q:w=1:g=2,equalizer=f=420:t=q:w=1.1:g=-2,equalizer=f=3200:t=q:w=1.2:g=1.8,highshelf=f=8500:g=2.5,"
         "deesser=i=0.25:m=0.4:f=0.5,acompressor=threshold=-22dB:ratio=2:attack=15:release=160:knee=6:makeup=1.5,")
if tm.get('son') == 2:
    def niveau(entrees, graphe):
        e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + entrees + ['-filter_complex', graphe + ',ebur128[z]', '-map', '[z]', '-f', 'null', '-'], capture_output=True, text=True).stderr
        return float(e.split('Summary')[-1].split('I:')[1].split('LUFS')[0])
    ent = cmd[4:]
    g = -16 - niveau(ent, ';'.join(fl) + ';' + ''.join(f'[v{i}]' for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{tm['duration']}," + VOIX2.rstrip(','))
    VOIX2 += f"volume={g:.2f}dB,alimiter=limit=0.8:level=false,"
fl.append(''.join(f'[v{i}]' for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{tm['duration']}," +
          (VOIX2 if tm.get('son') == 2 else "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-2:LRA=7,") +
          "aformat=channel_layouts=stereo" + (",asplit=2[voix][vsc]" if a.duck else "[voix]"))
fl.append(f"[1:a]loudnorm=I={a.music}:TP=-6,volume=1" + ("[mus0]" if a.duck else "[mus]"))
if a.duck:
    fl.append("[mus0][vsc]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350:makeup=1[mus]")
fl.append("[voix][mus]amix=inputs=2:normalize=0," + ("volume=2dB,alimiter=limit=0.87:level=false[a]" if tm.get('son') == 2 else "loudnorm=I=-14:TP=-1:LRA=9[a]"))
nom = f"{tm['id']}_{tm['slug']}.mp4"
cmd += ['-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
        '-ar', '48000', '-shortest', '-movflags', '+faststart', str(out / nom)]
subprocess.run(cmd, check=True)
print('final :', out / nom)
