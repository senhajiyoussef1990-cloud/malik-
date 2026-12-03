"""Crée des propositions de voix ElevenLabs (Voice Design) à partir d'une description.
usage : python3 outils/design_voix.py [PERSO ...]  ->  voix_design/<PERSO>_<n>.mp3 + voix_design/propositions.json"""
import json, sys, base64, urllib.request
from pathlib import Path
ICI = Path(__file__).resolve().parent.parent; D = ICI / 'voix_design'; D.mkdir(exist_ok=True)
FICHES = {
 'RAYAN': ("Young French man, 19 years old, native French speaker from the Paris suburbs, standard French accent. Medium pitch with a slight warm grain. "
           "Natural, sincere, introspective, like an intimate film voice-over narrator carrying guilt. Calm, close to the microphone, clear studio quality.",
           "Il y a trois semaines, j'ai fait la pire erreur de ma vie. Ma mère m'avait fait confiance… et moi, j'ai tout perdu. Mais je vais le récupérer. Je te le jure."),
 'VICTOR': ("French man, 47 years old, native French speaker, standard Parisian accent. Deep, warm, velvety baritone voice. Extremely calm, smooth and charming, "
            "smiling, reassuring, slow and deliberate delivery with calculated pauses, subtly menacing like a charismatic cult leader or seminar guru. Studio quality.",
            "Bonsoir à tous. Regardez autour de vous… Chaque personne ici a fait un choix. Le bon. Il y a dix ans, je n'avais rien. Aujourd'hui, je suis libre."),
 'NADIA': ("French woman, 44 years old, native French speaker, standard accent. Medium-low, soft and warm voice, tired but dignified, very tender motherly tone, "
           "a night-shift nurse who still reassures her children. Gentle, slightly weary delivery. Studio quality.",
           "Je reprends de nuit cette semaine, mon chéri. Tu surveilles ta sœur, d'accord ? Ne t'inquiète pas pour moi. Encore un an, peut-être deux, et on l'aura, notre maison."),
 'INES': ("French girl, 12 years old, native French speaker. Clear, bright, high-pitched child voice, bubbly, funny and spontaneous, fast when excited, "
          "very expressive and natural like a cheeky little sister. Studio quality.",
          "Et moi, j'aurai ma chambre ! Avec une porte qui ferme ! Et je mettrai une pancarte : interdit aux grands frères ! C'est trop bien, maman !"),
 'YANIS': ("Young French man, 19 years old, native French speaker from the Paris suburbs, casual street French. Slightly higher and more nasal than an average male voice, "
           "energetic, enthusiastic, talks fast, excited, sincere and friendly, a hype best friend who always has a crazy plan. Studio quality.",
           "Rayan ! Frère, écoute-moi, j'ai trouvé un truc de fou ! Mon cousin, il a doublé son argent en un mois, je te jure ! Viens juste écouter, une seule soirée !"),
 'LEA': ("Young French woman, 22 years old, native French speaker, standard accent. Low, calm, slightly husky voice. Cold, ironic, confident and mysterious, "
         "short sentences, slow delivery, like a film noir detective or a fearless hacker. Studio quality.",
         "Tu veux savoir comment il t'a eu ? C'est simple. Tu as regardé les autres, et tu as fait comme eux. Moi, je vais t'apprendre à voir ce que les autres ne voient pas."),
 'DURAND': ("French woman, 52 years old, native French speaker. Loud, bright, over-the-top enthusiastic voice, exaggerated like a fake testimonial in a TV commercial. Studio quality.",
            "Quarante-deux mille euros ! Je n'en reviens toujours pas ! Merci Victor, merci, vous avez changé ma vie ! Franchement, tout le monde devrait faire comme moi !"),
}
props = json.loads((D / 'propositions.json').read_text()) if (D / 'propositions.json').exists() else {}
for nom in (sys.argv[1:] or FICHES):
    desc, texte = FICHES[nom]
    corps = json.dumps({'voice_description': desc, 'text': texte, 'model_id': 'eleven_ttv_v3', 'guidance_scale': 5, 'loudness': 0.5}).encode()
    req = urllib.request.Request('https://api.elevenlabs.io/v1/text-to-voice/design', data=corps, headers={'xi-api-key': 'proxy', 'Content-Type': 'application/json'})
    rep = json.loads(urllib.request.urlopen(req, timeout=300).read())
    props[nom] = []
    for i, p in enumerate(rep['previews'], 1):
        (D / f'{nom}_{i}.mp3').write_bytes(base64.b64decode(p['audio_base_64']))
        props[nom].append({'n': i, 'generated_voice_id': p['generated_voice_id'], 'description': desc})
    print(nom, len(rep['previews']), 'propositions')
    (D / 'propositions.json').write_text(json.dumps(props, indent=1, ensure_ascii=False))
