# essai_k.sh "plan:image ..." : essais en parallèle (N) -> nt/<plan>
for x in $1; do echo "${x%:*} ${x#*:}"; done | xargs -P ${N:-2} -L1 bash -c 'QUALITE=${Q:-film} ECHELLE=${EC:-.5} SPP=${SP:-6} DENS=${DE:-.5} REFAIRE=1 OMP_NUM_THREADS=2 timeout 280 ../v/bin/python drongo.py nt/$0 $0 tout $1 2>&1 | grep "IMAGE\|Error\|line [0-9]" | grep -v "CUEW" | tail -4 | cut -c1-260 | sed "s/^/$0 /"'
