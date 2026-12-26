#!/bin/bash
# scènes de l'épisode 41 : bouche ou narrateur calés sur la voix (deux à la fois). usage : refait41.sh [numéros…]
cd "$(dirname "$0")"; P=/root/venvs/img/bin/python; N=film/ici/net; V=voix_ici/41; G=grok/41_plan
fait() { case $1 in
 1) $P double.py $N/s41_ouv.mp4 ${G}_01_corrige.mp4 ${V}_s01a.wav;;
 3) $P double.py $N/s41_mou.mp4 ${G}_03_corrige.mp4 ${V}_s02a.wav;;
 5) $P narre.py $N/mar.mp4 ${G}_05_corrige.mp4 ${V}_s03a.wav;;
 6) $P narre.py $N/bur.mp4 ${G}_06_corrige.mp4 ${V}_s04a.wav;;
 7) $P double.py $N/bur_a.mp4+$N/bur_b.mp4 ${G}_07_corrige.mp4 ${V}_s05a.wav@a ${V}_s06a.wav@b;;
 8) $P narre.py $N/cnt.mp4 ${G}_08_corrige.mp4 ${V}_s07a.wav;;
 12) $P narre.py $N/ban_a.mp4 ${G}_12_corrige.mp4 ${V}_s11a.wav;;
 13) $P double.py $N/ban_b.mp4 ${G}_13_corrige.mp4 ${V}_s12a.wav;;
 14) $P narre.py $N/tph.mp4 ${G}_14_corrige.mp4 ${V}_s13a.wav;;
 15) $P narre.py $N/fat_a.mp4 ${G}_15_corrige.mp4 ${V}_s13b.wav;;
 16) $P narre.py $N/fat_b.mp4 ${G}_16_corrige.mp4 ${V}_s14a.wav;;
 *) $P salon.py 41 $1;; esac; }
for n in ${@:-1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21}; do fait $n & while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; done; wait
