cd "$(dirname "$0")"; while pgrep -f lot77.sh >/dev/null;do sleep 3;done
mv bib/MALIK/pov0.png bib/MALIK/pov1.png vieux/; for k in 0 1;do TH=2 ../3d/env/bin/python -u -W ignore biblio.py pov $k > ep77/pov$k.log 2>&1 </dev/null & done; wait; tail -qn1 ep77/pov?.log; ls bib/MALIK/l_* | wc -l
