# final.sh : épisode 3 complet à partir des films avec fiches
set -e; cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep3b; ../v/bin/python publie_3d.py
E="bash ep/enc.sh"
($E a Ep03_ouverture_3D.mp4; $E b fiches/Ep03_n6_Ginette_3D.mp4; $E c fiches/Ep03_n5_Fabrice_3D.mp4; $E d fiches/Ep03_n4_Bruno_3D.mp4) & A=$!
($E h Ep03_fin_3D.mp4; $E e fiches/Ep03_n3_Roger_3D.mp4; $E f fiches/Ep03_n2_Mimi_3D.mp4; $E g fiches/Ep03_n1_Rocky_3D.mp4) & B=$!
wait $A; wait $B; for x in a b c d e f g h; do echo "file '$x.mp4'"; done > ep/liste.txt; S=films/Ep03_Les_Costauds_3D.mp4
ffmpeg -v error -y -f concat -safe 0 -i ep/liste.txt -i ep/son.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 256k -movflags +faststart $S; rm -f ep/?.mp4; ls -la $S; ffprobe -v error -show_entries stream=codec_type,duration -of csv $S
(ffmpeg -hide_banner -nostats -i $S -vn -af loudnorm=print_format=json -f null - 2>&1 | grep -E "input_(i|tp)") & (ffmpeg -hide_banner -nostats -i $S -an -vf "scale=320:-1,blackdetect=d=0.3,freezedetect=n=0.0003:d=1.5" -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)" || true) & wait
rm -rf ep/v; mkdir ep/v; seq 0 59 | xargs -P4 -I{} sh -c "ffmpeg -v error -y -ss \$(({}*13+5)) -i $S -frames:v 1 -vf scale=320:-1 ep/v/\$(printf %04d {}).png"
../v/bin/python -c "
import glob;from PIL import Image
L=sorted(glob.glob('ep/v/*.png'));P=Image.new('RGB',(1920,1800))
for i,f in enumerate(L): P.paste(Image.open(f),(i%6*320,i//6*180))
P.save('ep/v.jpg')"; echo EPISODE_PRET
