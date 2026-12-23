"""Calcule le minutage d'un épisode et l'enveloppe des voix (synchro des lèvres).
usage : python3 outils/preparer.py le_manipulateur/ep01  ->  ep01/travail/episode.json"""
import json, sys, subprocess
from pathlib import Path
import numpy as np
FPS, AVANT, APRES = 30, .3, .5
MUET = '--sans-voix' in sys.argv   # avant-première sans voix : le temps de lire les sous-titres, visages immobiles
ep = Path(sys.argv[1]); (ep / 'travail').mkdir(exist_ok=True)
S = json.loads((ep / 'script.json').read_text()); RYTHME = S.get('rythme', 1)
CAD = Path(__file__).resolve().parents[1] / 'anime/local/cadrages.json'   # recadrages décidés après contrôle des images : {"J01": {"p06": {"mouv": [...]}}}
for p in S['plans']: p.update((json.loads(CAD.read_text()) if CAD.exists() else {}).get(('J' if ep.resolve().parent.name == 'trente_jours' else '') + ep.name[2:], {}).get(p['id'], {}))
AVANT, APRES = (AVANT, APRES) if RYTHME == 1 else (.08, .2)
def lire(f, sr=16000):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(f), '-af', f'atempo={RYTHME}', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def rogner(x, sr=16000, seuil=.012):  # silences en début/fin
    a = np.where(np.abs(x) > seuil)[0]
    return (a[0] / sr, a[-1] / sr) if len(a) else (0, len(x) / sr)
# voix pas encore enregistrée : durée estimée d'après les 400 répliques de la saison 1 (longueur du texte, ponctuation, débit du personnage)
DEBIT = dict(RAYAN=.93, YANIS=.79, INES=.95, NADIA=1.12, LEA=1.22, VICTOR=1.13, MAELLE=1.25)
def estime(v): t = v['texte']; return max(1.5 if MUET else .6, (.037 * len(t) + .406 * sum(t.count(c) for c in '.!?…,:') - .25) * DEBIT.get(v['perso'], 1) * 1.18 / RYTHME)
manque = []; t = 0.0; plans = []
for p in S['plans']:
    q = dict(p)
    if 'voix' not in p and RYTHME != 1 and p['plan'] not in ('fin', 'titre'): q['duree'] = round(p['duree'] * .7, 3)
    if 'voix' in p:
        f = ep / 'voix' / f"{p['id']}.wav"
        if f.exists(): x = lire(f)
        else: manque.append(p['id']); x = np.full(int(estime(p['voix']) * 16000), .1, np.float32)
        d0, d1 = rogner(x)
        x = x[int(d0 * 16000):int(d1 * 16000)]
        n = int(len(x) / 16000 * FPS) + 1
        env = np.array([np.sqrt(np.mean(x[int(i * 16000 / FPS):int((i + 1) * 16000 / FPS)] ** 2) + 1e-9) for i in range(n)])
        env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1) * (not MUET)
        av = p.get('avant', AVANT); q.update(voixDebut=av, voixDuree=round(d1 - d0, 3), voixCoupe=[round(d0, 3), round(d1, 3)], env=[round(float(v), 2) for v in env])
        q['duree'] = round(av + (d1 - d0) + (p.get('pad', APRES) * (.4 if RYTHME != 1 else 1)), 3)
    q['debut'] = round(t, 3); t += q['duree']; plans.append(q)
E = {k: S[k] for k in ('serie', 'numero', 'titre', 'suivant')}; E['rythme'] = RYTHME
E.update(fps=FPS, duree=round(t, 3), plans=plans)
(ep / 'travail' / 'episode.json').write_text(json.dumps(E, ensure_ascii=False))
if manque: print(f"PROVISOIRE : {len(manque)} voix manquantes, durées estimées")
print(f"durée totale : {int(t // 60)} min {t % 60:.1f} s ({len(plans)} plans)")
