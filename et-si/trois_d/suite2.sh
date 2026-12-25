cd "$(dirname "$0")"; export TETE=15; B="../3d/env/bin/python -u -W ignore"
TH=2 $B biblio.py geo > ep77/geop.log 2>&1 </dev/null; while pgrep -f "lot77.sh|suite.sh" >/dev/null;do sleep 3;done; t=$(date +%s)
for k in 0 1;do TH=2 $B biblio.py visage $k 2 > ep77/vp$k.log 2>&1 </dev/null & done; wait; echo "tete penchee $(( $(date +%s)-t )) s"; ls bib/MALIK_penche
