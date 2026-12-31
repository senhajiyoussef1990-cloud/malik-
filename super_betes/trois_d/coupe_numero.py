# coupe_numero.py ep02_les_arnaqueurs dossier_shorts dossier_sortie [liste] : retire « Voici X, numéro N des … » de l'accroche des Shorts déjà montés ; la séquence dit déjà le numéro et le prénom
import json, os, subprocess, sys
SB = os.environ.get('SUPER_BETES', '/home/user/malik-/super_betes') + '/'; NOM, ENT, SOR = sys.argv[1:4]; ET = json.load(open(SB + NOM + '/solos/solos.json')); q = lambda x: round(x * 24) / 24; os.makedirs(SOR, exist_ok=True); CV = dict(gilbert_fait_le_mort_accroche=1.6)
for f in sorted(os.listdir(ENT)):
    if not f.endswith('.mp4'): continue
    i = f[2:-4]; e = ET[i + '_accroche']; cv = CV.get(i + '_accroche', 0); w = e['mots']; k = max(j for j, m in enumerate(w) if m[2].lower().startswith('voici')); da = q(e['duree'] - cv + .75); av, vo = w[k - 1][1] + .4 - cv, w[k][0] + .4 - cv; c = q(min(vo - .05, av + .45)); print(f'{i:<26} mot précédent fini {av:.2f} | coupe {c:.2f} -> {da:.2f} | « {" ".join(m[2] for m in w[k - 3:])} »', flush=True)
    if len(sys.argv) > 4: continue
    fo = min(.25, c - av)
    fc = f'[0:v]split[a][b];[a]trim=0:{c:.4f},setpts=PTS-STARTPTS[a1];[b]trim=start={da:.4f},setpts=PTS-STARTPTS[b1];[a1][b1]concat=n=2:v=1:a=0[v];[0:a]asplit[c][d];[c]atrim=0:{c:.4f},asetpts=PTS-STARTPTS,afade=out:st={c - max(.05, fo):.4f}:d={max(.05, fo):.4f}[c1];[d]atrim=start={da:.4f},asetpts=PTS-STARTPTS,afade=in:d=0.08[d1];[c1][d1]concat=n=2:v=0:a=1[s]'
    subprocess.run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-i', f'{ENT}/{f}', '-filter_complex', fc, '-map', '[v]', '-map', '[s]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '24', '-threads', '2', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{SOR}/{f}'], check=True); print('FAIT', f, flush=True)
