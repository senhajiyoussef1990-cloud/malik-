# prises.sh "0 1 2 …" : une vidéo par prise, 4 à la fois
cd /tmp/b3d/a; mkdir -p films/p; for i in $1; do printf '%s %02d\n' $i $i; done | OMP_NUM_THREADS=1 xargs -P 4 -L1 bash -c '../v/bin/python montage_nature.py plan_monique_n rv_n films/p/$1.mp4 $0 2>&1 | grep -i "error" ; ls films/p/$1.mp4 >/dev/null'; echo PRISES FAITES $(ls films/p | wc -l)
