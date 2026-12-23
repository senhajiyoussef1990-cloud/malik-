#!/bin/bash
# film.sh animal lettre_du_son nom : monte la séquence complète (3 morceaux en parallèle) et pose le son
N=$(../v/bin/python -c "import plan_$1_n as M; print(len(M.S))"); rm -f films/$1_l.txt
for k in 0 1 2 3; do L=$(seq -s, $((N*k/4)) $((N*(k+1)/4-1))); echo "file '$1_$k.mp4'" >> films/$1_l.txt; ../v/bin/python montage_nature.py plan_$1_n rv_n films/$1_$k.mp4 $L & done; wait
ffmpeg -v error -y -f concat -i films/$1_l.txt -i son_$2.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart films/$3.mp4
ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv films/$3.mp4; ls -la films/$3.mp4; echo MONTE
