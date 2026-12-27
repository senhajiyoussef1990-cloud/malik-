"""Plans du salon d'un épisode redoublés depuis des plans déjà animés (34, 39) : aucune image à calculer.
usage : /root/venvs/img/bin/python salon.py <épisode> [plan …]      résultat : grok/<ép>_plan_<nn>_corrige.mp4 (repris par assemble_clips.py)"""
import sys, os, subprocess, json
import grok_plans as GP
SOURCES = {35: {2: ("35_02", "s01b"), 4: ("39_04", "s02b"), 9: ("34_11", "s08a@0.3-3.0", "s08b@3.0-5.8"), 10: ("39_11", "s09a"), 11: ("39_12", "s10a@1.2-4.85"), 17: ("39_17", "s15a@0.3-4.2", "s15b@4.2-7.8"), 18: ("39_18", "s16a@0.8-2.6", "s16b@2.6-7.2"), 19: ("39_19", "s17a"), 20: ("39_20", "s17b@0.7-2.9", "s17c@2.9-5.2"), 21: ("39_21", "s18a")},
           36: {2: ("34_02", "s01b"), 4: ("34_04", "s02b"), 10: ("39_10", "s08a@0.3-2.75", "s08b@2.75-6.2"), 11: ("34_12", "s09a"), 12: ("34_13", "s10a"), 18: ("34_19", "s15a@0-4.5", "s15b@4.9-7.6"), 19: ("34_20+34_21", "s16a@a", "s16b@b"), 20: ("34_22", "s17a"), 21: ("34_23", "s17b@0.2-3.1", "s17c@3.1-6"), 22: ("34_24", "s18a")},
           37: {2: ("37_02", "s01b"), 4: ("39_04", "s02b"), 9: ("34_11", "s08a@0.3-3.0", "s08b@3.0-5.8"), 10: ("39_11", "s09a"), 11: ("39_12", "s10a@1.2-4.85"), 17: ("39_17", "s15a@0.3-4.2", "s15b@4.2-7.8"), 18: ("39_18", "s16a@0.8-2.6", "s16b@2.6-7.2"), 19: ("39_19", "s17a"), 20: ("39_20", "s17b@0.7-2.9", "s17c@2.9-5.2"), 21: ("39_21", "s18a")}}
SOURCES[38] = SOURCES[36]                                                             # même découpage en 22 plans
SOURCES[40] = {**SOURCES[37], 2: ("40_02", "s01b")}                                     # même découpage en 21 plans
SOURCES[41] = {2: SOURCES[36][2], 4: SOURCES[36][4], 9: SOURCES[36][10], 10: SOURCES[36][11], 11: SOURCES[36][12], 17: SOURCES[36][18], 18: SOURCES[36][19], 19: SOURCES[36][20], 20: SOURCES[36][21], 21: SOURCES[36][22]}
SOURCES[42] = {k: v for k, v in SOURCES[37].items() if k != 2}; SOURCES[43] = {k: v for k, v in SOURCES[41].items() if k != 2}      # la réponse du renard est dessinée exprès
def clip(c): e, p = c.split("_"); a = f"grok/{e}_plan_{p}_corrige.mp4"; return a if os.path.exists(a) and e != sys.argv[1] else f"../Grok/episode_{e}/videos/plan_{p}.mp4"
if __name__ == "__main__":
    EP = int(sys.argv[1]); V = [int(x) for x in sys.argv[2:]] or sorted(SOURCES[EP])
    for n in V:
        c, *R = SOURCES[EP][n]; print(f"--- plan {n} depuis {c}", flush=True); subprocess.run([sys.executable, "double.py", "+".join(clip(x) for x in c.split("+")), f"grok/{EP}_plan_{n:02d}_corrige.mp4", *(f"voix_ici/{EP}_{r}".replace("@", ".wav@") if "@" in r else f"voix_ici/{EP}_{r}.wav" for r in R)], check=True)
