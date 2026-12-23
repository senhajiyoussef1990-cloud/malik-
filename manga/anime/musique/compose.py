"""Compose les thèmes de la saison (ACE-Step 1.5 XL turbo, licence MIT) -> themes/*.flac
usage : compose.py [nom ...]   (reprend où il s'est arrêté)"""
import sys, time, torch, soundfile as sf
from pathlib import Path
from diffusers import AceStepPipeline
T = {  # nom : (description, bpm, tonalité, secondes, graine)
 'calme':     ("melancholic anime soundtrack, solo felt piano, soft sustained strings, rain-like texture, introspective, sparse, cinematic, instrumental, no drums", 72, 'D minor', 60, 11),
 'famille':   ("tender warm anime soundtrack, gentle acoustic guitar and piano, light strings, hopeful, cozy family kitchen, slice of life, instrumental, no drums", 84, 'F major', 60, 12),
 'tension':   ("suspense anime thriller soundtrack, pulsing staccato strings, ticking percussion, deep synth bass, building tension, investigation, cinematic, instrumental", 112, 'D minor', 60, 13),
 'tension2':  ("dark psychological thriller score, muted pizzicato strings, heartbeat low drum, uneasy piano ostinato, mystery, cinematic, instrumental", 96, 'D minor', 60, 14),
 'seminaire': ("grand charismatic motivational show music, confident orchestral electronic, driving drums, brass, triumphant but slightly sinister, stage spotlight, anime soundtrack, instrumental", 118, 'C minor', 60, 15),
 'menace':    ("villain theme anime soundtrack, low cello, dark brass, ominous choir, slow taiko drums, elegant and sinister, cinematic, instrumental", 80, 'D minor', 60, 16),
 'choc':      ("tragic emotional anime soundtrack, dramatic piano and soaring violins, heartbreak, betrayal revealed, swelling orchestra, instrumental", 76, 'D minor', 60, 17),
 'heros':     ("epic heroic anime soundtrack, determined rising strings, electric guitar, powerful drums, comeback, resolve, hopeful, instrumental", 140, 'D minor', 60, 18),
 'calme2':    ("curious thoughtful anime soundtrack, soft marimba and felt piano, light pizzicato strings, gentle upright bass, brushed percussion, intelligent, explaining a mystery, warm, cinematic, instrumental", 88, 'G minor', 60, 41),
 # thèmes demandés pour les moments forts : morceaux originaux, deux versions chacun
 'strategie1': ("dark gothic psychological thriller anime soundtrack, solemn low latin choir, pipe organ, harpsichord ostinato, staccato strings, driving electric bass and rock drums, genius mind game, sinister, dramatic, instrumental", 126, 'C minor', 90, 31),
 'strategie2': ("suspenseful gothic anime score, solo piano motif with ticking clock, cold string quartet, whispering choir, church bell, creeping distorted bass, tense intellectual duel, mysterious, instrumental", 96, 'E minor', 90, 32),
 'larmes1':   ("heartbreaking emotional anime soundtrack, solo shakuhachi bamboo flute melody, gentle piano, slow warm strings, sorrow, loneliness, memories, nostalgic japanese, instrumental, no drums", 66, 'A minor', 90, 33),
 'larmes2':   ("tragic beautiful japanese anime soundtrack, koto and piano, soft wordless female vocalise, weeping erhu, soaring strings, sacrifice, tears, farewell, cinematic, instrumental, no drums", 70, 'D minor', 90, 34),
 'action1':   ("epic triumphant anime battle soundtrack, huge taiko drums, tribal percussion, heroic brass fanfare, soaring strings, choir, slow build then explosive climax, the hero strikes back, adventurous, instrumental", 100, 'D minor', 90, 35),
 'action2':   ("powerful hype anime comeback soundtrack, pounding war drums, bold french horns, fast staccato strings, electric guitar, epic choir, unstoppable, victory is near, cinematic trailer, instrumental", 140, 'E minor', 90, 36),
}
D = Path(__file__).parent / 'themes'; D.mkdir(exist_ok=True)
noms = [n for n in (sys.argv[1:] or T) if not (D / f'{n}.flac').exists()]
torch.set_num_threads(4)
p = AceStepPipeline.from_pretrained('ACE-Music/acestep-v15-xl-turbo-diffusers', torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
for n in noms:
    d, bpm, ton, sec, g = T[n]; t = time.time()
    with torch.inference_mode():
        a = p(prompt=d, lyrics='[Instrumental]', audio_duration=float(sec), num_inference_steps=8, guidance_scale=1.0, shift=3.0, bpm=bpm, keyscale=ton, timesignature='4', generator=torch.Generator().manual_seed(g)).audios[0]
    sf.write(D / f'{n}.flac', a.float().cpu().numpy().T, 48000); print('THEME', n, tuple(a.shape), round(time.time() - t), 's', flush=True)
print('TOUT COMPOSE')
