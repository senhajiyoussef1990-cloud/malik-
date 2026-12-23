# bash et.sh script:plan:image x4 -> pl.png (mini-essai de basse priorité)
export OMP_NUM_THREADS=1 REFAIRE=1; i=(); n=0
for a in "$@"; do IFS=: read s p fr <<< "$a"; (ECHELLE=${EC:-.3} DENS=.3 SPP=${SP:-5} nice -n 12 timeout 150 ../v/bin/python $s.py n/t$s$p $p tout $fr 2>&1 | grep "Error\|line [0-9]" | grep -v CUEW | sed "s/^/$s $p /") & i+=(-i n/t$s$p/$(printf %04d $fr).png); done; wait
ffmpeg -v error -y "${i[@]}" -filter_complex "xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0,scale=1920:-1" -frames:v 1 ${O:-pl.png}
