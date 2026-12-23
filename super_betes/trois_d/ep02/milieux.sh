# séquence documentaire de présentation : décor + zone animale par plan -> milieux.mp4 (reprend là où il en était)
export ECHELLE=${ECHELLE:-1} DENS=${DENS:-.7} SPP=${SPP:-8} SPPD=40 OMP_NUM_THREADS=1; R=ml; mkdir -p $R
cl() { s=$1; p=$2; d=$R/${s}_$p; [ -f $d/decor/0040.png ] || ../v/bin/python $s.py $d/decor $p decor 40 2>&1 | grep "Error" | grep -v CUEW; ../v/bin/python $s.py $d/animal $p animal $3 > $d.log 2>&1; echo "CLIP $s $p $(ls $d/animal/*.png | wc -l) $(date +%T)"; }
export -f cl; export R
printf '%s\n' "gilbert marche 0-71" "mireille pose 0-61" "jeanmichel nid 0-64" "dede suri 0-61" "mireille rascasse 0-57" "jessica frappe 0-50" "dede perche 0-71" "vanessa pose 0-71" "jeanmichel perche 0-71" "jessica pose 0-67" "vanessa vol 0-57" "gilbert portrait 0-47" "dede vol 0-14" | xargs -P 4 -L 1 bash -c 'cl $0 $1 $2'
../v/bin/python montage.py plan_milieux $R milieux.mp4; echo MILIEUX_FINI
