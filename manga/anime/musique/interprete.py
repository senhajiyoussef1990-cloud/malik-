"""Fait rejouer une partition de partitions/ par le modèle de musique : même mélodie, mêmes accords, son de vrai orchestre.
usage : interprete.py DOSSIER_SORTIE nom:liberté[:graine] ...   (liberté : 0.5 fidèle, 0.75 libre, 0.9 très libre)"""
import sys, time, torch, numpy as np, soundfile as sf
from pathlib import Path
from diffusers import AceStepPipeline
ICI = Path(__file__).resolve().parent; S = Path(sys.argv[1]); S.mkdir(parents=True, exist_ok=True)
T = {
 'strategie': ("dark gothic anime soundtrack, psychological thriller, solemn latin choir, church organ, harpsichord, distorted electric guitar riffs, picked bass, live rock drums, dramatic strings, bells, japanese anime score, studio recording, instrumental", 132, 'D minor'),
 'larmes':    ("sad emotional japanese anime soundtrack, expressive shakuhachi flute melody, koto, soft piano, weeping violins, cello, nostalgic, heartbreaking, live orchestra, studio recording, instrumental", 70, 'A minor'),
 'adieu':     ("sad lonely japanese anime soundtrack, solo bamboo flute, nylon guitar arpeggio, sparse, slow, melancholic, childhood memories at sunset, soft strings, live recording, intimate, instrumental, no drums", 60, 'D minor'),
 'priere':    ("heartbreaking japanese anime ballad soundtrack, tender female vocalise, soft piano, swelling violins, shakuhachi, tears, farewell to the family, live string orchestra, instrumental, no drums", 84, 'E minor'),
 'souvenir':  ("very sad intimate anime soundtrack, felt piano, expressive solo cello, crying solo violin, rain, regret, close microphone, live recording, instrumental, no drums", 62, 'A minor'),
 'horloge':   ("dark suspense anime soundtrack, detective investigation, ticking clock, pizzicato strings, harpsichord, solemn choir, church organ, tense violins, picked bass, live rock drums, distorted guitar, dramatic, japanese anime score, studio recording, instrumental", 120, 'G minor'),
 'masque':    ("eerie psychological thriller anime soundtrack, detuned music box, celesta, heartbeat drum, tremolo strings, ominous choir, church organ, tubular bells, someone is watching, dark and elegant, japanese anime score, studio recording, instrumental", 92, 'C minor'),
 'course':    ("intense heroic anime action soundtrack, race against time, galloping staccato strings, thunderous taiko drums, bold french horns and trumpets, distorted electric guitar, live rock drums, choir, japanese anime score, studio recording, instrumental", 152, 'E minor'),
 'pluie':     ("sad lonely japanese anime soundtrack, expressive shakuhachi bamboo flute, koto, felt piano, crying solo violin, cello, rain, regret, sparse, slow, melancholic, intimate, live recording, instrumental, no drums", 56, 'G minor'),
 'trente':    ("warm hopeful anime soundtrack, friendship, acoustic guitar arpeggio, gentle flute, piano, soaring strings, sunset on the school rooftop, tender, uplifting, japanese anime score, live recording, instrumental", 92, 'D major'),
 'vent':      ("ethereal emotional japanese anime film soundtrack, solo female vocalise, breathy airy delicate young woman voice, wide cathedral reverb, soft felt piano, koto, shakuhachi, then soaring string orchestra and deep taiko drums, longing, tears, sky and wind, fantasy, cinematic, live orchestra, studio recording", 76, 'A minor'),
 'action':    ("epic heroic shonen anime battle soundtrack, thunderous taiko and war drums, bold french horns and trumpets, galloping strings, choir, triumphant, live orchestra, studio recording, instrumental", 100, 'D minor')}
PAROLES = {'vent': '[Intro]\nla la la, la, la la la\nah, ah, ah\n\n[Verse]\nla la la, la, la la la\nla la la, la, ah\nah, la la, la la\nla la la, la\n\n[Bridge]\nah, ah, ah\nah, ah\n\n[Chorus]\nah, la la, ah\nah, la la, ah\nah, la la, ah\nla la la, ah\n\n[Outro]\nla la la, la, ah'}   # voix sans vraies paroles
PAS = [1.0, .9545, .9, .8333, .75, .6429, .5, .3]   # les huit pas du modèle
torch.set_num_threads(4)
p = AceStepPipeline.from_pretrained('ACE-Music/acestep-v15-xl-turbo-diffusers', torch_dtype=torch.bfloat16, low_cpu_mem_usage=True); lat = {}
for q in sys.argv[2:]:
    n, f, g = (q.split(':') + ['5'])[:3]; f, g = float(f), int(g); d, bpm, ton = T[n]; t = time.time(); f_out = S / f'{n}_{f:g}_{g}.flac'
    if f_out.exists(): continue
    with torch.inference_mode():
        if n not in lat:
            x, sr = sf.read(ICI / 'partitions' / f'{n}.flac', always_2d=True); x = x[:len(x) // sr * sr] * .89
            lat[n] = (p.vae.encode(torch.from_numpy(x.T.copy())[None].to(p.vae.dtype)).latent_dist.mode().transpose(1, 2), len(x) / sr); print('lu', n, tuple(lat[n][0].shape), round(time.time() - t), 's', flush=True)
        z, sec = lat[n]; pas = [f] + [s for s in PAS if s < f - .02]; b = torch.randn(z.shape, generator=torch.Generator().manual_seed(g)).to(z.dtype)
        a = p(prompt=d, lyrics=PAROLES.get(n, '[Instrumental]'), vocal_language='ja' if n in PAROLES else 'en', audio_duration=float(sec), guidance_scale=1.0, bpm=bpm, keyscale=ton, timesignature='3' if n == 'priere' else '4', latents=(1 - f) * z + f * b, timesteps=pas, num_inference_steps=len(pas), generator=torch.Generator().manual_seed(g)).audios[0]
    sf.write(f_out, a.float().cpu().numpy().T, 48000); print('JOUE', f_out.name, len(pas), 'pas', round(time.time() - t), 's', flush=True)
