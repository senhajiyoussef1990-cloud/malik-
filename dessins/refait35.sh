#!/bin/bash
# scènes de l'épisode 35 : bouche ou narrateur calés sur la voix (deux à la fois). usage : refait35.sh [numéros…]
cd "$(dirname "$0")"; P=/root/venvs/img/bin/python; N=film/ici/net; V=voix_ici/35; G=grok/35_plan
fait() { case $1 in
 1) $P double.py $N/ouv.mp4 ${G}_01_corrige.mp4 ${V}_s01a.wav;; 3) $P double.py $N/mou.mp4 ${G}_03_corrige.mp4 ${V}_s02a.wav;;
 5) $P narre.py $N/mir_a.mp4 ${G}_05_corrige.mp4 ${V}_s03a.wav;; 6) $P double.py $N/mir_roi.mp4+$N/mir_rep.mp4 ${G}_06_corrige.mp4 ${V}_s04a.wav@a ${V}_s05a.wav@b;;
 7) $P narre.py $N/mir_b.mp4 ${G}_07_corrige.mp4 ${V}_s06a.wav;; 8) $P double.py $N/mac_a.mp4+$N/mac_b.mp4 ${G}_08_corrige.mp4 ${V}_s07a.wav@a ${V}_s07b.wav@b;;
 12) $P narre.py $N/pont.mp4 ${G}_12_corrige.mp4 ${V}_s11a.wav;; 13) $P double.py $N/tre_a.mp4+$N/tre_b.mp4 ${G}_13_corrige.mp4 ${V}_s12a.wav@a ${V}_s12b.wav@b;;
 14) $P narre.py $N/poche.mp4 ${G}_14_corrige.mp4 ${V}_s13a.wav;; 15) $P narre.py $N/fou_a.mp4 ${G}_15_corrige.mp4 ${V}_s13b.wav;; 16) $P narre.py $N/fou_b.mp4 ${G}_16_corrige.mp4 ${V}_s14a.wav;;
 *) $P salon.py 35 $1;; esac; }
for n in ${@:-1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21}; do fait $n & while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; done; wait
