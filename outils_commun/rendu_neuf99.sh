#!/bin/sh
# Refonte verticale de « Le prix en 99 » : attend les voix, minutage, rendu des 9 scènes (CADRE=V), montage, story, zip.
cd /home/user/malik-; E=neuf99; N=NEUF99; A=anim_code; NOM=$(python3 -c "import json;print(json.load(open('$E/specification.json'))['nom'])")
until grep -q "VOIXV $E" travail_voix.log; do sleep 30; done
(cd $E && HF_HUB_DISABLE_XET=1 python3 outils/minutage.py > travail/minutage.log 2>&1) || exit 1
(cd $A && export STYLE=1 DESSIN=1 HD=2 CADRE=V && ls $E/scene0*.js | sed "s/.*scene\([0-9]*\).js/\1/" | grep -E "${SCENES:-.}" | xargs -P 3 -I{} node rendu_scene.js $E {} > travail/${E}_rendu.log 2>&1)
python3 - <<'PY'
import json, subprocess
A="/home/user/malik-/anim_code"; E="/home/user/malik-/neuf99"; plans=[]; t=0.0
with open(f"{A}/travail/NEUF99_liste.txt","w") as f:
    for n in range(1,10):
        j=json.load(open(f"{A}/travail/NEUF99_scene{n:02d}.json")); plans.append({"n":n,"t0":t,"dur":j["dur"],"lignes":j["lignes"]}); t+=j["dur"]
        f.write(f"file '{A}/travail/NEUF99_scene{n:02d}_muet.mp4'\n")
json.dump(plans,open(f"{E}/travail/plans.json","w"),indent=1)
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{A}/travail/NEUF99_liste.txt","-c","copy",f"{E}/travail/bande.mp4"],check=True)
print("bande", round(t,1), "s")
PY
cd $E && python3 outils/montage.py >> travail/montage.log 2>&1 || exit 2
VERTICAL=1 python3 ../outils_commun/story.py sortie/${NOM}_sans_sous_titres.mp4 3 "ÉPISODE 15" "LE PRIX EN 99" "« Un centime pour ton œil »" "9,99 € = 10 € ?" sortie/${NOM}_story.png fonts >> travail/montage.log 2>&1
cd sortie && rm -f $NOM.zip && zip -q -0 $NOM.zip $NOM.mp4 ${NOM}_YouTube.mp4 ${NOM}_publications.txt ${NOM}_story.png ${NOM}_couverture.png
[ -f $NOM.zip ] && rm -f ${NOM}_sans_sous_titres.mp4 ../travail/bande.mp4 ../travail/mix.wav ../../$A/travail/${N}_scene0*_muet.mp4 ../../$A/sortie/${N}_*
echo "RENDUV $E" >> /home/user/malik-/travail_voix.log
