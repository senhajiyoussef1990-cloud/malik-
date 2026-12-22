cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep2
un() { [ "$(ls rv/$1/animal/*.png 2>/dev/null | wc -l)" = "$4" ] && return; ECHELLE=$2 ../v/bin/python gilbert.py rv/$1/decor $1 decor 40 2>&1 | grep "Error"; for k in 1 2; do ECHELLE=$2 ../v/bin/python gilbert.py rv/$1/animal $1 animal $3 2>&1 | grep "Error"; done; echo "PLAN $1 FINI $(ls rv/$1/animal/*.png | wc -l)/$4 $(date +%T)"; }
voie() { while read -r a; do un $a; done; }
voie <<F1 &
victime 1 0 1
trot 1.25 0-129 130
reveil .75 0-95 96
gratte .75 0-119 120
renard .75 0-83 84
renifle 1 0-119 120
poche .75 0-107 108
tete .75 0-59 60
sueur .75 0-83 84
digne .75 0-71 72
rappel .75 0-83 84
odeur .75 0-47 48
F1
voie <<F2 &
chute 1 0-95 96
releve 1 0-95 96
dents .75 0-83 84
face 1 0-95 96
part 1 0-109 110
salut 1 0-95 96
loin 1 0-119 120
degout .75 0-83 84
flemme .75 0-95 96
portef .75 0-83 84
notice .75 0-83 84
bave .75 0-47 48
respire .75 0-59 60
queue .75 0-59 60
F2
wait; echo RV_FINI $(date +%T)
