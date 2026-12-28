#!/bin/bash
# scène de la boîte : une fois la main posée (image 42), les images 42 à 76 repassent en aller-retour ; la pièce ne remonte pas. À lancer après retouche.py … boi
cd "$(dirname "$0")/film/ici/net"; ffmpeg -y -v error -i boi.mp4 -filter_complex "split=3[a][b][c];[b]trim=start_frame=43:end_frame=76,reverse,setpts=PTS-STARTPTS[r];[c]trim=start_frame=43:end_frame=77,setpts=PTS-STARTPTS[s];[a][r][s]concat=n=3" -r 24 -c:v libx264 -crf 10 -pix_fmt yuv420p boi_long.mp4 && mv boi_long.mp4 boi.mp4; ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 boi.mp4
