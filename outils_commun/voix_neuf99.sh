#!/bin/sh
# Voix de l'épisode vertical « Le prix en 99 » (refonte) : prises, choix Whisper, reprises, tempo (+ narrateur un peu plus vif).
cd /home/user/malik-; LOG=travail_voix.log; e=neuf99
faibles() { python3 - "$1" <<'P'
import sys,re
for l in open(f"{sys.argv[1]}/travail/choix.log"):
    p=l.split()
    if len(p)<3 or not re.match(r"s\d\d[a-z]$",p[0]): continue
    sc=float(p[1]); txt=l.split("|",1)[1] if "|" in l else ""
    if p[0] in ("s14a","s16a"): continue
    seuil=.45 if "mille" in txt else .86          # Whisper écrit les années en chiffres : faux négatif
    if sc<seuil: print(p[0])
P
}
tempo() { e=$1; shift; for f in "$@"; do w=$(python3 -c "import json;print(next(l['who'] for l in json.load(open('$e/lignes.json')) if l['id']=='$f'))"); [ "$w" = narr ] && continue
  ffmpeg -y -v error -i $e/voix/$f.mp3 -af atempo=1.07 -c:a libmp3lame -q:a 2 $e/voix/$f.t.mp3 && mv $e/voix/$f.t.mp3 $e/voix/$f.mp3; done; }
reprises() { e=$1; refaits=""
  for G in 1941,1942,1943 1951,1952,1953; do bad=$(faibles $e | tr '\n' ' '); [ -z "$bad" ] && break
    echo "$(date +%H:%M) $e reprises ($G) : $bad"; refaits="$refaits $bad"
    GRAINES=$G HF_HUB_DISABLE_XET=1 /root/venvs/cb/bin/python outils_commun/prises.py $e $bad >> $e/travail/prises.log 2>&1
    HF_HUB_DISABLE_XET=1 python3 outils_commun/choix_prises.py $e > $e/travail/choix.log 2>&1; done
  echo "$refaits"; }
fini() { e=$1; cp outils_commun/phrase_finale.mp3 $e/voix/s16a.mp3; echo "$(date +%H:%M) $e restent faibles : $(faibles $e | tr '\n' ' ')"; }
ids=$(python3 -c "import json;print(' '.join(l['id'] for l in json.load(open('$e/lignes.json')) if l['id']!='s16a'))")
echo "$(date +%H:%M) voix $e"
HF_HUB_DISABLE_XET=1 /root/venvs/cb/bin/python outils_commun/prises.py $e $ids >> $e/travail/prises.log 2>&1
HF_HUB_DISABLE_XET=1 python3 outils_commun/choix_prises.py $e > $e/travail/choix.log 2>&1; reprises $e > /dev/null
tempo $e $ids
for f in s03b s06b s07a; do ffmpeg -y -v error -i $e/voix/$f.mp3 -af atempo=1.05 -c:a libmp3lame -q:a 2 $e/voix/$f.t.mp3 && mv $e/voix/$f.t.mp3 $e/voix/$f.mp3; done
fini $e; echo "VOIXV $e" >> $LOG
