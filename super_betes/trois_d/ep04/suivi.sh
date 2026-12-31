# suivi.sh plan … : avancement, et planche début/milieu/fin des plans donnés
cd /tmp/b3d/a; tail -8 chaine.log; for p in rv_n/d_*; do echo -n "${p#rv_n/} $(ls $p/animal 2>/dev/null | grep -c 'png\|webp'); "; done; L=""
for p in "$@"; do n=$(ls rv_n/$p/animal | grep -c 'png\|webp'); [ $n -gt 0 ] && L="$L $p:1 $p:$((n/3)) $p:$((2*n/3)) $p:$((n-2))"; done; [ -n "$L" ] && ../v/bin/python vu.py $L /tmp/claude-0/s/007560231208/scratchpad/v.jpg; echo; echo $L
