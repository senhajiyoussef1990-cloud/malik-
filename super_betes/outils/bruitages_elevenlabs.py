#!/usr/bin/env python3
"""Génère des bruitages réalistes avec l'API d'effets sonores d'ElevenLabs (jamais pour la musique).

  python bruitages_elevenlabs.py            # génère ceux qui manquent dans anim/sons/
  python bruitages_elevenlabs.py croa fusee # (re)génère seulement ceux-là

La clé est ajoutée par le proxy ; sinon mettre ELEVENLABS_API_KEY.
"""
import json, os, subprocess, sys, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__)); SONS = os.path.join(os.path.dirname(ICI), "anim", "sons")
# nom : (description, durée s, boucle d'ambiance ?)
BRUITAGES = {
    # --- ambiances de l'épisode 1 (bouclées par le mixage)
    "hiver": ("Cold winter wind blowing gently through a snowy forest, soft and calm ambience, no music", 12, True),
    "lac": ("Calm underwater ambience in a freshwater lake, gentle bubbles, muffled water, peaceful, no music", 12, True),
    "terrier": ("Underground burrow ambience, muffled earth, faint distant scratching and digging, low soft rumble, no music", 12, True),
    "abysses": ("Deep dark arctic ocean ambience underwater, very low rumble, distant ice creaking, slow, no music", 14, True),
    "mousse": ("Tiny microscopic world ambience, soft water droplets dripping on wet moss in a quiet garden, no music", 12, True),
    "ocean": ("Open ocean underwater ambience near the surface, light shimmering bubbles, gentle current, no music", 12, True),
    # --- bruitages ponctuels de l'épisode 1
    "croa": ("A single funny cartoon frog croak", 1.2, False),
    "couine": ("Small rodent squeaking twice, cute, cartoon", 1.0, False),
    "fusee": ("Rocket launch roaring and taking off, fading into the distance", 4.0, False),
    "foule": ("Small crowd cheering and applauding enthusiastically", 3.0, False),
    "ronfle": ("A tiny cute creature snoring softly, cartoon", 2.5, False),
    # --- épisode 3
    "public": ("Large indoor sports arena crowd murmuring with anticipation, ambience, no music", 12, True),
    "ronronne": ("A cat purring loudly and steadily, close up, ambience", 12, True),
    "foret_jour": ("Forest floor ambience in daytime, birds in the distance, light breeze in leaves, no music", 12, True),
    "mangrove": ("Hot tropical mangrove swamp ambience, water lapping, insects buzzing, distant birds, no music", 12, True),
    "prairie": ("Sunny countryside meadow ambience, birds singing, a cow mooing far away, flies buzzing, no music", 12, True),
    "cloche": ("Boxing ring bell ringing three times", 2.0, False),
    "poing": ("A powerful cartoon punch impact, heavy whoosh and smack", 1.2, False),
    "verre": ("Thick glass cracking sharply", 1.5, False),
    "vent": ("A strong gust of wind blowing hard, whoosh", 3.0, False),
    "centrifugeuse": ("Laboratory centrifuge machine spinning up faster and faster, whirring", 4.0, False),
    "plouf": ("A big crocodile splashing in water", 1.5, False),
    "machoire": ("Huge jaws snapping shut with a loud clack", 1.0, False),
    "ressort": ("A cartoon metal spring being compressed slowly, creaking", 1.5, False),
}

def genere(nom):
    texte, duree, boucle = BRUITAGES[nom]
    corps = {"text": texte, "duration_seconds": duree, "prompt_influence": .5}
    if boucle: corps["loop"] = True
    req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation", data=json.dumps(corps).encode(),
                                 headers={"Content-Type": "application/json", "xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "x")})
    mp3 = os.path.join(SONS, nom + ".mp3")
    open(mp3, "wb").write(urllib.request.urlopen(req, timeout=120).read())
    wav = os.path.join(SONS, nom + ".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "44100", wav], check=True); os.remove(mp3)
    print(nom, "ok")

if __name__ == "__main__":
    noms = sys.argv[1:] or [n for n in BRUITAGES if not os.path.exists(os.path.join(SONS, n + ".wav"))]
    for n in noms: genere(n)
