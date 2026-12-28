#!/bin/bash
# scènes de l'épisode 42 : bouche ou narrateur calés sur la voix (deux à la fois). usage : refait42.sh [numéros…] Avant : net42.py, retouche.py film/ep42.json film/ici, rallonge.py boi 43, rallonge.py zer_b 36
cd "$(dirname "$0")"; P=/root/venvs/img/bin/python; N=film/ici/net; V=voix_ici/42; G=grok/42_plan
fait() { case $1 in
 1) $P double.py $N/s42_ouv.mp4 ${G}_01_corrige.mp4 ${V}_s01a.wav;;
 2) $P double.py $N/s42_ren.mp4 ${G}_02_corrige.mp4 ${V}_s01b.wav;;
 3) $P double.py $N/s42_mou.mp4 ${G}_03_corrige.mp4 ${V}_s02a.wav;;
 5) $P narre.py $N/boi.mp4 ${G}_05_corrige.mp4 ${V}_s03a.wav;;
 6) $P narre.py $N/ard.mp4 ${G}_06_corrige.mp4 ${V}_s04a.wav;;
 7) $P double.py $N/ard_a.mp4+$N/ard_b.mp4 ${G}_07_corrige.mp4 ${V}_s05a.wav@a ${V}_s06a.wav@b;;
 8) $P narre.py $N/filc.mp4 ${G}_08_corrige.mp4 ${V}_s07a.wav;;
 12) $P narre.py $N/zer_a.mp4 ${G}_12_corrige.mp4 ${V}_s11a.wav;;
 13) $P double.py $N/zer_b.mp4 ${G}_13_corrige.mp4 ${V}_s12a.wav@0.65-3.0;;
 14) $P narre.py $N/ter2.mp4 ${G}_14_corrige.mp4 ${V}_s13a.wav;;
 15) $P narre.py $N/caf.mp4 ${G}_15_corrige.mp4 ${V}_s13b.wav;;
 16) $P narre.py $N/add.mp4 ${G}_16_corrige.mp4 ${V}_s14a.wav;;
 *) $P salon.py 42 $1;; esac; }
for n in ${@:-1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21}; do fait $n & while [ $(jobs -rp | wc -l) -ge 2 ]; do wait -n; done; done; wait
