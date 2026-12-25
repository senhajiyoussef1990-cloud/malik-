# prend.sh "branche plan nom" … : extrait les plans disponibles dans oc/rv_n/<nom>, sans télécharger le reste des branches
cd /tmp/claude-0/s/010040596427/scratchpad/b3d/ep3b/oc; mkdir -p rv_n; G=../../films_depot.git
while read b p n; do [ -d rv_n/$n/decor ] && continue; rm -rf t_$n; mkdir t_$n
 git -C $G cat-file blob rendu-temp-$b:$(git -C $G ls-tree -r --name-only rendu-temp-$b | grep "rendus/$p.tar$") | tar x -C t_$n && d=$(dirname "$(find t_$n -type d -name decor | head -1)") && mv $d rv_n/$n && echo "$n $(ls rv_n/$n/animal | grep -c txt) $(du -sm rv_n/$n | cut -f1)M"; rm -rf t_$n; done
