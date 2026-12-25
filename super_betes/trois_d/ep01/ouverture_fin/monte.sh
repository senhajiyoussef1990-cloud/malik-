cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep1/oc
m(){ N=$(../../v/bin/python -c "import plan_$1_n as M; print(len(M.S))"); rm -f $1_l.txt; for k in 0 1; do echo "file '$1_$k.mp4'" >> $1_l.txt; ../../v/bin/python montage_nature.py plan_$1_n ../rv_n $1_$k.mp4 $(seq -s, $((N*k/2)) $((N*(k+1)/2-1))) & done; wait
ffmpeg -v error -y -f concat -i $1_l.txt -i $2.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart ../films/$3.mp4; rm -f $1_[01].mp4; ffprobe -v error -show_entries stream=codec_type,duration -of csv ../films/$3.mp4; }
m ouverture1 so Ep01_ouverture_3D & m fin1 sf Ep01_fin_3D & wait; echo OC_PRETS
