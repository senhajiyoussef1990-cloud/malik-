# bash eb.sh script:plan:image x4 -> pl.png (brouillon étalonné)
i=(); f=""; l=""; n=0; export OMP_NUM_THREADS=2 REFAIRE=1
for a in "$@"; do IFS=: read s p fr <<< "$a"; (ECHELLE=${EC:-.5} DENS=${DN:-.35} SPP=${SP:-8} timeout 280 ../v/bin/python $s.py n/$s$p $p tout $fr 2>&1 | grep "Error\|line" | grep -v "CUEW\|curve" | sed "s/^/$s $p /") & i+=(-i n/$s$p/$(printf %04d $fr).png); f+="[$n:v]scale=960:540[a$n];"; l+="[a$n]"; n=$((n+1)); done; wait
ffmpeg -v error -y "${i[@]}" -filter_complex "$f${l}xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0" -frames:v 1 pl.png
