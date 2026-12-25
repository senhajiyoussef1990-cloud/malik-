cd "$(dirname "$0")"; B="../3d/env/bin/python -u -W ignore"
(TH=2 $B biblio.py visage 0 2; for g in tel pouce;do TH=2 $B biblio.py corps $g 0 2;done) > bibt0.log 2>&1 </dev/null &
(TH=2 $B biblio.py visage 1 2; for g in tel pouce;do TH=2 $B biblio.py corps $g 1 2;done) > bibt1.log 2>&1 </dev/null & wait
ls bib/MALIK/l_*.png | wc -l
