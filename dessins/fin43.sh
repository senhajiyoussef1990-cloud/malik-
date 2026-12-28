#!/bin/bash
# épisode 43, après refait43.sh : bouche du marchand et roue qui tourne. usage : fin43.sh 6|7|14 …   (à lancer une seule fois par plan refait)
cd "$(dirname "$0")"; P=/root/venvs/img/bin/python
for n in "$@"; do G=grok/43_plan_$(printf %02d $n)_corrige.mp4; case $n in
 6) $P roue43.py $G 0.22;;
 7) c=$($P -c "
import cv2,numpy as np
v=cv2.VideoCapture('$G'); f=v.get(5); L=[]
while 1:
    o,i=v.read()
    if not o: break
    L.append(cv2.resize(cv2.cvtColor(i,6),(152,272),interpolation=3).astype(float)[120:200])
d=[np.abs(b-a).mean() for a,b in zip(L,L[1:])]; print(round((int(np.argmax(d))+1)/f,3))"); echo "coupe à $c s"; $P bouche43.py $G marchand 0 $c; $P roue43.py $G 0.4 $(python3 -c "print(round($c-.05,3))");;
 14) $P roue43.py $G 0.22 ecran;; esac; done
