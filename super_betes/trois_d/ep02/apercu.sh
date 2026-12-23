m(){ ../v/bin/python montage_nature.py plan_$1_n rv_n ap/$2.mp4 $3 && echo "$2 ok $(date +%T)"; }
m gilbert g1 0,1,2,3,4 & (m gilbert g2 7,8,9,10,11; m gilbert g3 36,37) & (m dede d1 0,1,2,3,4,5; m vanessa v1 0,1) & (m dede d2 18,19,20,21,22,23; m vanessa v2 16,17,18,19; m jeanmichel j1 39; m jeanmichel j2 45,46) & wait; echo FINI
