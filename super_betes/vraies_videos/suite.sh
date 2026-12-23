until grep -q FINI /tmp/claude-0/-home-user-malik-/a084b6a3-c022-5c94-8816-8addf309195e/tasks/bp6xkpus6.output; do sleep 5; done
v/bin/python film.py 0 8 q0.mp4 & v/bin/python film.py 8 16 q1.mp4 & v/bin/python film.py 16 24 q2.mp4 & v/bin/python film.py 24 32 q3.mp4 & wait
printf "file 'q0.mp4'\nfile 'q1.mp4'\nfile 'q2.mp4'\nfile 'q3.mp4'\n" > q.txt
ffmpeg -v error -y -f concat -i q.txt -i son.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart Essai_Mireille_vraies_images.mp4
ffprobe -v error -show_entries stream=codec_type,duration -of csv Essai_Mireille*.mp4; ls -la Essai_Mireille*.mp4 photos/hd
