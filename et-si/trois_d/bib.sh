cd "$(dirname "$0")"; B="../3d/env/bin/python -u -W ignore biblio.py"
for k in 0 1;do (TH=2 $B visage $k 2; TH=2 $B corps pouce $k 2) > bib$k.log 2>&1 </dev/null & done; wait; ls bib/MALIK/*.png | wc -l; grep -h Error bib?.log
