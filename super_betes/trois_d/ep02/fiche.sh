# bash fiche.sh script.py sortie.png plan:image x4   -> planche 2x2 en qualité finale, sans texte
s=$1; o=$2; shift 2; export REFAIRE=1; n=0; f=""; l=""; i=()
for a in "$@"; do p=${a%%:*}; fr=${a##*:}; [ -n "$GARDE" ] && [ -s tf/$p/$(printf %04d $fr).png ] || ECHELLE=1 SPP=20 timeout 900 ../v/bin/python $s tf/$p $p tout $fr 2>&1 | grep "Error" | grep -v CUEW & i+=(-i tf/$p/$(printf %04d $fr).png); f+="[$n:v]scale=1280:720,eq=contrast=1.08:saturation=1.12:brightness=.03,unsharp=5:5:.6,pad=1288:728:4:4:white[a$n];"; l+="[a$n]"; n=$((n+1)); done; wait
ffmpeg -v error -y "${i[@]}" -filter_complex "$f${l}xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0" -frames:v 1 $o; echo FICHE $o
