# essai_n.sh script "plan:image ..." : essais en parallèle (N) -> nt/<plan>
for x in $2; do echo "$1 ${x%:*} ${x#*:}"; done | xargs -P ${N:-2} -L1 bash -c 'QUALITE=${Q:-film} ECHELLE=${EC:-.5} SPP=${SP:-6} DENS=${DE:-.5} REFAIRE=1 OMP_NUM_THREADS=2 timeout 280 ../v/bin/python $0.py nt/$1 $1 tout $2 2>&1 | grep "IMAGE\|Error\|line [0-9]" | grep -v "CUEW" | tail -5 | cut -c1-260 | sed "s/^/$1 /"'
