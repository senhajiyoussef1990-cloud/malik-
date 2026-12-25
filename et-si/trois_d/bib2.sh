cd "$(dirname "$0")"; for k in 0 1;do TH=2 ../3d/env/bin/python -u -W ignore biblio.py visage $k 2 > bibv$k.log 2>&1 </dev/null & done; wait; ls bib/MALIK/b_*.png | wc -l
