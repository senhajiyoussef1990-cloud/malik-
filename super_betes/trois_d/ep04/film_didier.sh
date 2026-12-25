# film2.sh morceau… : monte des morceaux (nom:première-dernière séquence)
for m in "$@"; do n=${m%%:*}; r=${m#*:}; L=$(seq -s, ${r%-*} ${r#*-}); nice -n 15 ../v/bin/python montage_nature.py plan_didier_n rv_n films/didier_$n.mp4 $L && echo "OK $n $(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 films/didier_$n.mp4)"; done
