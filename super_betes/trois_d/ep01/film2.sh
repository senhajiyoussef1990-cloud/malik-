# film2.sh morceau… : monte des morceaux (nom:première-dernière séquence)
for m in "$@"; do n=${m%%:*}; r=${m#*:}; L=$(seq -s, ${r%-*} ${r#*-}); nice -n 8 ../v/bin/python montage_nature.py plan_bernard_n rv_n films/bernard_$n.mp4 $L && echo "OK $n $(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 films/bernard_$n.mp4)"; done
