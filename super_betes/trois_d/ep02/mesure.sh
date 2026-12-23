# mesure.sh plan image mode ec spp seuil dens : une image finale, temps processeur
d=qt/$1_$3_$4_$5_$6_$7; mkdir -p $d; env QUALITE=${Q:-max} ECHELLE=$4 SPP=$5 SPPD=$5 SEUIL=$6 DENS=$7 REFAIRE=1 nice -n 5 ../v/bin/python gilbert.py $d $1 $3 $2 2>&1 | grep "IMAGE\|processeur\|Error" | sed "s/^/$1 $3 ec$4 spp$5 seuil$6 dens$7 : /"
