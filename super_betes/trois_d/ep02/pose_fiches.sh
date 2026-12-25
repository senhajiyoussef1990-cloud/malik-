# fiches.sh animal nom lettre : pose les fiches puis encode pour l'épisode
../v/bin/python fiches.py films/$2.mp4 $1 films/fiches/$2.mp4 && bash ep/enc.sh $3 fiches/$2.mp4
