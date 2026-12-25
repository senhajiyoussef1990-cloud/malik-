MALIK=dict(graine=4,macros=dict(genre='male',age={'young':.90,'child':.10},ethnie={'caucasian':.5,'african':.35,'asian':.15},muscle=.30,poids=.40,taille=.1,prop=.42),
 details={'eyes/*-eye-scale-incr':.45,'eyes/*-eye-height2-incr':.25,'mouth/mouth-lowerlip-volume-incr':.25,'mouth/mouth-upperlip-volume-incr':.35,'mouth/mouth-angles-up':.18,'nose/nose-width2-decr':.15,'nose/nose-point-up':.10,'head/head-scale-horiz-decr':.12,'torso/measure-shoulder-dist-decr':.55,'arms/*-upperarm-shoulder-muscle-decr':.55,'torso/torso-scale-horiz-decr':.12,'head/head-fat-decr':.15,'chin/chin-prominent-incr':.12},
 peau=dict(clair='#c99a78',fonce='#a9744f',rouge='#b4583f',levres='#9c5c4e',taches=.35,barbe=.10),iris=('#1f0e06','#4a2610','#0c0603'),
 sourcils=dict(n=560,mel=.93,roux=.28,ep=.0044,r=.000055,arc=.0045,haut=.0178),cheveux=dict(style='boucles_courtes',dessus=.030,cote=.0055,mel=.96,roux=.30))
JEUNE={k:MALIK[k] for k in('macros','details')}
