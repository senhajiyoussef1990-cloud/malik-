# mesure2.sh nom Q spp seuil dens plan image [mode]
mkdir -p qt/$1; QUALITE=$2 ECHELLE=1.5 SPP=$3 SPPD=$3 SEUIL=$4 DENS=$5 REFAIRE=1 OMP_NUM_THREADS=${TH:-3} ../v/bin/python gilbert.py qt/$1 $6 ${8:-animal} $7 2>&1 | grep "IMAGE\|Error:" | grep -v CUEW | sed "s/^/$1 : /"
