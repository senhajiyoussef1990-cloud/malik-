# recup.sh branche plan … : récupère des plans calculés ailleurs (n'écrase jamais un plan présent)
cd /home/user/malik-; git fetch -q origin $1 2>/dev/null; b=$1; shift
for p in "$@"; do [ -d /tmp/b3d/a/rv_n/$p ] && { echo "$p déjà là"; continue; }; f=$(git ls-tree --name-only origin/$b rendus/ | grep "rendus/$p.tar" | sort); [ -z "$f" ] && { echo "$p absent"; continue; }
rm -rf /tmp/b3d/rc_$p; mkdir /tmp/b3d/rc_$p; for x in $f; do git show origin/$b:$x; done | tar x --no-same-owner -C /tmp/b3d/rc_$p; mv /tmp/b3d/rc_$p/$p /tmp/b3d/a/rv_n/$p; echo "$p $(ls /tmp/b3d/a/rv_n/$p/animal | grep -c webp) images"; done
