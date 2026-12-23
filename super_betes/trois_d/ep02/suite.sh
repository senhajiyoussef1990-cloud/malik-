# après la première passe : refaire les plans de Mireille avec la nouvelle peau, puis remonter
until grep -q MILIEUX_FINI milieux.log; do sleep 5; done
rm -rf ml/mireille_pose ml/mireille_rascasse; ECHELLE=.8 DENS=.6 SPP=6 bash milieux.sh > milieux2.log 2>&1; echo SUITE_FINIE >> milieux2.log
