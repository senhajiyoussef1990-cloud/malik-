cd "$(dirname "$0")"; Z=${Z:-1.674}; ../3d/env/bin/python -u -W ignore prepare.py > pr.log 2>&1 </dev/null; grep -q ^fini pr.log || { echo "Error sim"; exit 1; }
grep "après lissage" pr.log; bash rendu.sh
