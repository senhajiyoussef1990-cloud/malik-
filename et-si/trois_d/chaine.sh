cd "$(dirname "$0")"; ../3d/env/bin/python -u -W ignore prepare.py > pr.log 2>&1 </dev/null; grep -q ^fini pr.log || { echo "Error sim"; exit 1; }
grep "après lissage" pr.log; rm -rf clip; mkdir clip
for k in 0 1 2;do TH=2 Z=1.674 ../3d/env/bin/python -u -W ignore images.py $PWD/clip $k 133 3 .6667 10 > r$k.log 2>&1 </dev/null & done; wait; echo "images $(ls clip/????.png|wc -l)"
