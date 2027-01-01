# finir_didier.sh : monte les 44 prises, assemble, contrôle
[ -n "$SANS" ] || bash /tmp/claude-0/s/010040596427/scratchpad/b3d/ep4d/prises.sh "$(seq -s " " 0 49)"
cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep4d; D=/home/user/malik-
for i in $(seq -w 0 49); do echo "file 'p/$i.mp4'"; done > films/didier_l.txt; F=films/Ep04_n6_Didier_3D.mp4
ffmpeg -v error -y -f concat -i films/didier_l.txt -i son_didier.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart $F
ffprobe -v error -show_entries stream=codec_type,width,height,duration,nb_frames -of csv $F; ls -la $F
ffmpeg -hide_banner -nostats -an -i $F -vf "blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0005:d=0.4" -f null - 2>&1 | grep -E "black_start|freeze_"
ffmpeg -hide_banner -nostats -i $F -vn -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input [ITL]"
../v/bin/python verifie_film.py $F didier 2>&1 | tail -20; echo FILM PRET
