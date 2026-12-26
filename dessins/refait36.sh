#!/bin/bash
# scènes de l'épisode 36 : bouche ou narrateur calés sur la voix (deux à la fois). usage : refait36.sh [numéros…]
cd "$(dirname "$0")"; P=/root/venvs/img/bin/python; N=film/ici/net; V=voix_ici/36; G=grok/36_plan
fait() { case $1 in
 1) $P double.py $N/s36_ouv.mp4 ${G}_01_corrige.mp4 ${V}_s01a.wav;; 3) $P double.py $N/s36_mou.mp4 ${G}_03_corrige.mp4 ${V}_s02a.wav;;
 5) $P narre.py $N/fle.mp4 ${G}_05_corrige.mp4 ${V}_s03a.wav;; 6) $P narre.py $N/pan.mp4 ${G}_06_corrige.mp4 ${V}_s04a.wav;;
 7) $P double.py $N/ven_a.mp4 ${G}_07_corrige.mp4 ${V}_s05a.wav;; 8) $P double.py $N/ven_b.mp4 ${G}_08_corrige.mp4 ${V}_s06a.wav;;
 9) $P narre.py $N/rav.mp4 ${G}_09_corrige.mp4 ${V}_s07a.wav;; 13) $P narre.py $N/fil.mp4 ${G}_13_corrige.mp4 ${V}_s11a.wav;;
 14) $P double.py $N/pan_b.mp4 ${G}_14_corrige.mp4 ${V}_s12a.wav;; 15) $P narre.py $N/bar_a.mp4 ${G}_15_corrige.mp4 ${V}_s13a.wav;;
 16) $P narre.py $N/bar_b.mp4 ${G}_16_corrige.mp4 ${V}_s13b.wav;; 17) $P narre.py $N/pla.mp4 ${G}_17_corrige.mp4 ${V}_s14a.wav;;
 *) $P salon.py 36 $1;; esac; }
for n in ${@:-1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22}; do fait $n & while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; done; wait
