#!/bin/bash
# ajoute le léger bruit de pièce à un épisode fait des clips de Grok (34, 39) : sans lui, le son tombe à zéro dans les scènes redoublées. usage : fond_piece.sh <entrée.mp4> <sortie.mp4>
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); T=$(python3 -c "print(f'{$D-6:.3f}')")
ffmpeg -y -v error -i "$1" -filter_complex "anoisesrc=color=brown:r=48000:d=$T:seed=7:a=.5,highpass=f=70,lowpass=f=1100,volume=-30dB,afade=t=out:st=$(python3 -c "print(f'{$T-.3:.3f}')"):d=0.3,aformat=channel_layouts=stereo[f];[0:a][f]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"
