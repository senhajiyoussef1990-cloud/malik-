"""Expressions intermédiaires (bouches et paupières) → visages.json"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); Z = f"{ICI}/zones"
G = "Keep everything else exactly identical: same drawing, same position, same size, same framing, same line style, same colors, same clothes, plain white background."
D = [("mouton_presente_tete_sourire", "mouton_presente_tete", "Change only the mouth and the eyebrows: a big joyful open smile showing the upper teeth and the tongue, eyebrows raised happily."),
     ("mouton_presente_tete_mipaupiere", "mouton_presente_tete", "Change only the eyes: both upper eyelids are now half lowered, covering the upper half of each eye, the pupils still visible below."),
     ("mouton_presente_tete_i", "mouton_presente_tete", "Change only the mouth: he pronounces the sound 'ee', mouth stretched wide and thin, showing both rows of clenched teeth."),
     ("mouton_presente_tete_a", "mouton_presente_tete", "Change only the mouth: he is speaking, mouth half open in a medium rounded shape, a bit of tongue visible, lower jaw slightly lowered."),
     ("renard_croise_tete_i", "renard_croise_tete", "Change only the mouth: he pronounces the sound 'ee', mouth stretched, slightly open, showing a row of small teeth."),
     ("mouton_doute_tete_mipaupiere", "mouton_doute_tete", "Change only the eyes: both upper eyelids are now half lowered, sad, covering the upper half of each eye, the pupils still visible below.")]
L = [{"nom": n, "refs": [f"{Z}/{f}.png"], "prompt": f"{p} {G}", "l": 640, "h": 640, "ref_h": 640, "graine": 1} for n, f, p in D]
print([os.path.exists(x["refs"][0]) for x in L]); json.dump(L, open(f"{ICI}/visages.json", "w"), indent=1)
