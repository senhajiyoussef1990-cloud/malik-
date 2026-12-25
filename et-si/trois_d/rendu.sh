# rendu complet (reprend où il s'est arrêté), puis montage
cd "$(dirname "$0")"; Z=${Z:-1.674}; mkdir -p clip
for k in 0 1 2;do TH=2 VIS=22 Z=$Z ../3d/env/bin/python -u -W ignore images.py $PWD/clip $k 133 3 .6667 8 > r$k.log 2>&1 </dev/null & done; wait
n=$(ls clip/????.png|wc -l); echo "images $n"; [ $n = 133 ] && ../3d/env/bin/python monte.py
