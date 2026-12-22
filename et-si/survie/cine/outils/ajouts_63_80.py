import json
A={
63:["Contrôle aussi la pression de tes pneus à froid, au moins une fois par mois et avant chaque long trajet.","Utilise la valeur indiquée dans le manuel de ta moto.","Cherche les coupures, les bosses ou les objets plantés dans la gomme.","Au moindre doute, fais examiner tes pneus par un professionnel avant de reprendre la route."],
64:["Traverse sur un passage piéton et choisis un endroit éclairé.","Avant de t’engager, regarde des deux côtés et assure-toi que les voitures s’arrêtent vraiment.","Range ton téléphone et retire tes écouteurs pendant que tu traverses.","Sur une route sans trottoir, une lampe aide aussi les conducteurs à te repérer."],
65:["Garde une lampe et un téléphone chargé à portée de main en cas de coupure de courant.","Ne monte pas sur le toit pendant la tempête, même pour réparer une tuile."],
66:["Si dix secondes ou moins séparent l’éclair du tonnerre, l’orage est dangereusement proche.","Si tu te baignes ou si tu es sur l’eau, rejoins la terre ferme dès les premiers signes d’orage.","Si tu ne trouves aucun abri, accroupis-toi loin des arbres, sans t’allonger au sol."],
67:["Ne traverse jamais une route inondée, à pied ou en voiture : le courant peut t’emporter.","Garde les enfants loin des berges et des bouches d’égout.","Ne descends pas à la cave lorsque l’eau monte."],
68:["Pendant les secousses, ne te précipite pas dehors et n’utilise pas l’ascenseur.","Quand elles s’arrêtent, mets des chaussures solides pour éviter de marcher sur du verre.","Si tu sens une odeur de gaz, sors sans toucher aux interrupteurs et préviens les secours."],
69:["Arrête-toi à distance des bâtiments, des arbres et des lignes électriques.","Ne t’arrête ni sur un pont, ni dessous, ni dans un tunnel.","Attends la fin des secousses avant de descendre du véhicule.","Repars ensuite lentement, car la chaussée peut être abîmée et des répliques sont possibles."],
70:["Ne va pas chercher tes enfants à l’école : ils y sont mis à l’abri.","Évite de téléphoner sans urgence pour laisser les lignes libres aux secours.","Ne cherche pas à t’approcher pour regarder ou filmer la fumée."],
71:["Ferme les volets et les fenêtres la journée, puis aère la nuit quand il fait plus frais.","Prends chaque jour des nouvelles des personnes âgées ou isolées autour de toi.","Ne laisse jamais un enfant ou un animal dans une voiture garée, même quelques minutes.","Si une personne devient confuse ou perd connaissance, appelle le 112."],
72:["Ne t’approche pas de la plage ou des digues pour regarder ou filmer les vagues.","Mets tes papiers, tes médicaments et ton téléphone dans un sac étanche.","Ne marche pas et ne roule pas dans une zone inondée : l’eau cache les dangers.","Suis l’évolution de l’alerte à la radio ou sur les canaux officiels."],
73:["Ajoute une lampe, une radio à piles, une trousse de secours et une batterie pour ton téléphone.","Garde aussi une copie de tes papiers importants et tes médicaments habituels.","Note les numéros utiles sur une feuille de papier, au cas où ton téléphone serait déchargé."],
74:["Si la fumée t’entoure, couvre ton nez et ta bouche avec un tissu et reste près du sol.","Avant de partir en randonnée, renseigne-toi sur le risque d’incendie du jour."],
75:["Ne va pas chercher tes enfants à l’école : ils y sont mis à l’abri.","Évite aussi de téléphoner sans urgence."],
76:["Emporte tes papiers, tes médicaments, un chargeur et des vêtements chauds.","Préviens un proche de l’endroit où tu vas."],
77:["Si tu as un doute, ne clique sur aucun lien et ne rappelle pas le numéro affiché.","Ne transfère pas le message à tes proches."],
78:["Ne le fais pas vomir et ne lui donne rien à boire sans avis médical."],
79:["Garde les restes du repas et des champignons."],
80:["Si de la colle touche l’œil ou colle les paupières, ne force pas et demande vite un avis médical.","N’utilise ni acétone ni dissolvant près du visage."],
}
if __name__=='__main__':
    S='/tmp/claude-0/-home-user-malik-/554346c1-b2c4-5a05-8ac6-a613a159cbda/scratchpad';o=["Et si ? — phrases proposées pour les épisodes 63 à 80 (pour dépasser 1 minute)","À valider avant l'enregistrement de la voix. Elles se placent juste avant la conclusion ; le texte existant ne change pas.",""]
    for n,p in A.items():
        e=f'EP0{n}';k=json.load(open(f'/home/user/malik-/et-si/survie/cine/{e}/kit.json'));t=float(json.load(open(f'{S}/nv/{e}/timing.json'))['duration'])
        u=t-.0+sum(max(2.8,len(x)/15+.6) for x in p);print(e,round(t,1),'->',round(u,1))
        o+=[f"{e} — {k['title']}  ({t:.0f} s aujourd'hui, environ {u:.0f} s avec l'ajout)"]+[f"  {i+1}. {x}" for i,x in enumerate(p)]+['']
    open(S+'/EtSi_phrases_proposees_EP063-EP080.txt','w').write('\n'.join(o))
