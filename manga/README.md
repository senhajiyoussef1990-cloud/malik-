# Animation manga en code

Tout est généré par du code : dessin (canvas), animation, voix (Chatterbox, open source), musique et bruitages (synthèse numpy).

| Dossier | Contenu |
|---|---|
| `moteur/` | Moteur d'animation : `persos.js` (personnages), `decors.js`, `plans.js` (types de plans), `montage.js` (minutage, lèvres, sous-titres) |
| `outils/` | `voix.py` (Chatterbox) · `verifier.py` (Whisper) · `preparer.py` (minutage) · `son.py` (mixage) · `rendu.js` (vidéo) |
| `refs/` | Voix de référence utilisées par Chatterbox |
| `le_manipulateur/` | La série : `BIBLE.md` + un dossier par épisode (`script.json`, `voix/`) |
| `scene.js`, `index.html`, `rendu.js` | La toute première scène test (12 s) |

## Produire un épisode

```sh
# une fois : environnement des voix
python3 -m venv ~/venv-voix && ~/venv-voix/bin/pip install chatterbox-tts==0.1.7 faster-whisper==1.2.1 "setuptools<81"
EP=le_manipulateur/ep01
HF_HUB_DISABLE_XET=1 ~/venv-voix/bin/python outils/voix.py $EP          # voix manquantes
HF_HUB_DISABLE_XET=1 ~/venv-voix/bin/python outils/verifier.py $EP      # contrôle (refaire : GRAINE=33 ... voix.py $EP p20b)
python3 outils/preparer.py $EP      # minutage + synchro des lèvres
python3 outils/son.py $EP           # bande-son
node outils/rendu.js $EP            # images (ou --images 10,42 pour des captures)
ffmpeg -i $EP/travail/image.mp4 -i $EP/travail/son.wav -c:v copy -c:a aac -shortest $EP/episode.mp4
```

Écrire un nouvel épisode = écrire son `script.json` (liste de plans : `gros`, `duo`, `cases`, `technique`, `sms`…, avec perso, expression, décor et réplique).
