set -e; cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep2
f() { bash ep/fiches.sh $1 $2 $3; }
(set -e; f gilbert Ep02_n6_Gilbert_3D b; f dede Ep02_n5_Dede_3D c; f vanessa Ep02_n4_Vanessa_3D d) & A=$!
(set -e; f jeanmichel Ep02_n2_Jean-Michel_3D f; f mireille Ep02_n1_Mireille_3D g; f jessica Ep02_n3_Jessica_3D e) & B=$!
wait $A; wait $B; echo FICHES_OK
for x in a b c d e f g h; do echo "file '$x.mp4'"; ffprobe -v error -show_entries stream=duration -of csv=p=0 ep/$x.mp4 >&2; done > ep/liste.txt; S=films/Ep02_Les_Arnaqueurs_3D.mp4
ffmpeg -v error -y -f concat -safe 0 -i ep/liste.txt -i ep/son.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 256k -movflags +faststart $S; ls -la $S; ffprobe -v error -show_entries stream=codec_type,duration -of csv $S
(ffmpeg -hide_banner -nostats -i $S -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2) & (ffmpeg -hide_banner -nostats -i $S -an -vf "scale=320:-1,blackdetect=d=0.3,freezedetect=n=0.0003:d=1.5" -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)" || true) & wait
rm -rf ep/v; mkdir ep/v; for i in $(seq 0 59); do echo $((i*16+3)); done | xargs -P4 -I{} sh -c "ffmpeg -v error -y -ss {} -i $S -frames:v 1 -vf scale=320:-1 ep/v/\$(printf %04d {}).png"
../v/bin/python -c "
import glob;from PIL import Image
L=sorted(glob.glob('ep/v/*.png'));P=Image.new('RGB',(1920,1800))
for i,f in enumerate(L): P.paste(Image.open(f),(i%6*320,i//6*180))
P.save('ep/v.jpg')"; echo EPISODE_PRET
