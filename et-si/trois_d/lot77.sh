cd "$(dirname "$0")"; B="../3d/env/bin/python -u -W ignore"; mkdir -p ep77; rm -f bib/MALIK/pov0.png bib/MALIK/pov1.png
t0=$(date +%s); for k in 0 1;do TH=2 $B biblio.py pov $k > ep77/pov$k.log 2>&1 </dev/null & done; wait; t1=$(date +%s); echo "pov $((t1-t0)) s"
(TH=2 $B plan.py cuisine ep77/cuisine.png 1080 40; TH=2 $B plan.py carte ep77/carte.png 1080 48; TH=2 $B plan.py tel ep77/tel.png 1080 32) > ep77/d1.log 2>&1 </dev/null &
(TH=2 $B plan.py mairie ep77/mairie.png 1080 40; TH=2 $B plan.py radio ep77/radio.png 1080 40) > ep77/d2.log 2>&1 </dev/null & wait; t2=$(date +%s); echo "decors $((t2-t1)) s"
bash bib3.sh; echo "geste $(( $(date +%s)-t2 )) s"
