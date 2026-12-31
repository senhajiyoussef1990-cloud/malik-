# livre.sh animal Nom_film nb_seq son.wav : monte (4 morceaux, 2 à la fois), assemble, contrôle ; ex. livre.sh didier Ep04_n6_Didier_3D 50 d_son.wav
cd /tmp/b3d/a; a=$1; f=films/$2.mp4; n=$3; w=$4; q=$(( (n+3)/4 )); L=()
for k in 0 1 2 3; do d=$((k*q)); e=$(( d+q-1<n-1 ? d+q-1 : n-1 )); L+=("$k:$d-$e"); done
printf '%s\n' "${L[@]}" | xargs -P 2 -I{} bash -c 'x={}; k=${x%%:*}; r=${x#*:}; ../v/bin/python montage_nature.py plan_'$a'_n rv_n films/'$a'_$k.mp4 $(seq -s, ${r%-*} ${r#*-}) 2>&1 | tail -2'
for k in 0 1 2 3; do echo "file '${a}_$k.mp4'"; done > films/$a.txt
ffmpeg -v error -y -f concat -safe 0 -i films/$a.txt -i $w -map 0:v -map 1:a -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart $f
ls -la $f; ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,nb_frames -of csv=p=0 $f
ffmpeg -hide_banner -i $f -vf "blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0008:d=0.7" -af ebur128=peak=true -f null - 2>&1 | grep "black_start\|freeze_\|    I:\|Peak:"
