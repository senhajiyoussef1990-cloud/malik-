# brouillon.sh "plan:image plan:image…" : essais rapides, deux à la fois
printf '%s\n' $1 | xargs -P ${N:-2} -I{} bash -c 'a={}; p=${a%%:*}; i=${a##*:}; ECHELLE=${EC:-.45} DENS=${DE:-.35} SPP=${SP:-6} REFAIRE=1 OMP_NUM_THREADS=2 timeout 280 ../v/bin/python ${SC:-gilbert}.py nt/$p $p tout $i 2>&1 | grep "Error\|line [0-9]\|IMAGE" | grep -v "CUEW\|line 84" | sed "s/^/$p /"'
