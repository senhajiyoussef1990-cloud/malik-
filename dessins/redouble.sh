#!/bin/bash
# plans de Grok dont un mot avait été recollé et étiré : redoublés d'une seule traite (assemble_clips.py prend grok/<ép>_plan_<nn>_redouble.mp4 en premier). usage : redouble.sh [34_03 …]
cd "$(dirname "$0")"; P=/root/venvs/img/bin/python; V=voix_ici; K=../Grok/episode_
fait() { O=grok/${1/_/_plan_}_redouble.mp4; case $1 in
 34_03) $P double.py ${K}34/videos/plan_03.mp4 $O $V/34_s02a.wav;; 34_08) $P narre.py ${K}34/videos/plan_08.mp4 $O $V/34_s06a.wav;;
 34_12) $P double.py ${K}34/videos/plan_12.mp4 $O $V/34_s09a.wav;; 34_18) $P narre.py ${K}34/videos/plan_18.mp4 $O $V/34_s14a.wav;;
 34_19) $P double.py ${K}34/videos/plan_19.mp4 $O $V/34_s15a.wav@0-4.5 $V/34_s15b.wav@4.9-7.6;; 34_23) $P double.py grok/34_plan_23_corrige.mp4 $O $V/34_s17b.wav@0.2-3.1 $V/34_s17c.wav@3.1-6;;
 34_13) $P double.py ${K}34/videos/plan_13.mp4 $O $V/34_s10a.wav;; 34_20) $P double.py ${K}34/videos/plan_20.mp4 $O $V/34_s16a.wav;; 34_22) $P double.py ${K}34/videos/plan_22.mp4 $O $V/34_s17a.wav;;
 39_04) $P double.py ${K}39/videos/plan_04.mp4 $O $V/39_s02b.wav;; 39_12) $P double.py ${K}39/videos/plan_12.mp4 $O $V/39_s10a.wav;; 39_19) $P double.py grok/39_plan_19_corrige.mp4 $O $V/39_s17a.wav;;
 34_24) $P double.py ${K}34/videos/plan_24.mp4 $O $V/34_s18a.wav;; 39_01) $P double.py $([ -f grok/39_plan_01_corrige.mp4 ] && echo grok/39_plan_01_corrige.mp4 || echo ${K}39/videos/plan_01.mp4) $O $V/39_s01a.wav;;
 39_11) $P double.py ${K}39/videos/plan_11.mp4 $O $V/39_s09a.wav;; 39_21) $P double.py ${K}39/videos/plan_21.mp4 $O $V/39_s18a.wav;; esac; }
for n in ${@:-34_03 34_08 34_12 34_18 34_19 34_23 34_24 39_01 39_11 39_21}; do fait $n & while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; done; wait
