#!/bin/bash
# enc.sh nom fichier : encode une séquence pour l'épisode complet (H.265, tient sous 400 Mo au total)
ffmpeg -v error -y -i films/$2 -an -vf "hqdn3d=1:1:2:2" -c:v libx265 -tag:v hvc1 -preset fast -b:v 3150k -maxrate 9000k -bufsize 18000k -x265-params "log-level=error:keyint=96:open-gop=0:pools=4" -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 ep/$1.mp4 && echo "$1 $(ffprobe -v error -show_entries stream=duration,nb_frames,bit_rate -of csv=p=0 ep/$1.mp4)"
