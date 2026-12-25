# assemble_rocky.sh : monte les morceaux du crabe puis assemble le film avec le son
cd /tmp/b3d/a
while pgrep -f "[c]haine.py rv_n 2" >/dev/null; do sleep 5; done
[ $(ls rv_n/r_crabe/animal | grep -c txt) = 59 ] && [ $(ls rv_n/r_crabeg/animal | grep -c txt) = 60 ] || { echo CRABE INCOMPLET; exit 1; }
bash film3.sh c03:3-3 c10:10-10 c17:17-17 c23:23-23
rm -f films/rocky_l.txt; for n in a00 c03 a04 b05 a06 b09 c10 b11 a12 b16 c17 a18 c23 a24 b32 a34 b42; do echo "file 'rocky_$n.mp4'" >> films/rocky_l.txt; done
ffmpeg -v error -y -f concat -i films/rocky_l.txt -i films/rocky.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart films/Ep03_n1_Rocky_3D.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration,nb_frames -of csv films/Ep03_n1_Rocky_3D.mp4; ls -la films/Ep03_n1_Rocky_3D.mp4; echo MONTE
