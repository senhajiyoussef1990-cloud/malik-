"""Ajoute des scènes aux épisodes 1 à 6 pour atteindre ~2 min 30 (idempotent : les plans déjà présents sont ignorés)."""
import json
from pathlib import Path
V=lambda perso,texte,jeu,off=False: dict(perso=perso,texte=texte,jeu=jeu,**({'off':True} if off else {}))
A=lambda perso,expr,x,y,**k: dict(perso=perso,expr=expr,x=x,y=y,**k)
G=lambda id,decor,perso,expr,amb,texte,jeu,off=False,**k: dict(id=id,plan='gros',decor=decor,perso=perso,expr=expr,ambiance=amb,voix=V(perso if not off else 'RAYAN',texte,jeu,off),**k)
S=lambda id,decor,amb,voix,cam,acteurs,**k: dict(id=id,plan='scene',decor=decor,ambiance=amb,voix=voix,cam=cam,acteurs=acteurs,**k)
AJOUTS = {
 1: {
  'p08b': [S('p08c','chambre','calme',V('RAYAN',"Moi, je bossais au fast-food le week-end. Trois cents euros par mois. À ce rythme-là, la maison, c'était dans vingt ans.","[bitter, quiet]",True),
            [[0,540,1080,1.1],[5,540,1040,1.25]],[A('RAYAN','fatigue',540,1810,pose='regardeTel',regard=1)])],
  'p11': [G('p11b','rue','RAYAN','sceptique','famille',"Et ça coûte combien, ta soirée ?","[suspicious]"),
          G('p11c','rue','YANIS','joie','famille',"Rien ! C'est gratuit, frère. Y a même un buffet !","[excited, laughing]")],
  'p13b': [dict(id='p13c',plan='planche',ambiance='seminaire',voix=V('RAYAN',"Il parlait de liberté. De sa mère qu'il avait sortie de la galère. Il racontait mon rêve.","[quiet, hypnotized]",True),
            cases=[dict(poly=[[30,140],[1050,140],[1050,880],[30,980]],debut=0,dx=-1,scene=dict(decor='seminaire',cam=[[0,540,980,1.6],[4,540,960,1.75]],acteurs=[A('VICTOR','charme',540,1720,pose='brasOuverts')])),
                   dict(poly=[[30,1020],[1050,920],[1050,1880],[30,1880]],debut=2.2,dy=1,focus=True,scene=dict(decor='seminaire',cam=[[0,540,980,2.5]],acteurs=[A('RAYAN','ebloui',540,1800)]))])],
  'p17': [G('p17b','seminaire','RAYAN','inquiet','tension',"Dix-huit mille… C'est tout ce qu'on a.","[hesitant, whisper]",True),
          G('p17c','seminaire','VICTOR','charme','seminaire',"Dans trois mois, vous en aurez trente-six mille. Qui parierait contre lui-même ?","[warm, smiling, persuasive]",effet='focus')],
  'p20b': [S('p20c','cuisineSol','famille',V('RAYAN',"Maman, bientôt, tu pourras arrêter les nuits. Promis.","[proud, happy]"),
             [[0,560,1080,1.1],[4,560,1040,1.25]],[A('RAYAN','joie',380,1810,pose='brasOuverts',regard=1),A('NADIA','fatigue',700,1790,pose='repos',regard=-1)]),
           G('p20d','cuisine','NADIA','sourireTriste','famille',"Qu'est-ce que tu racontes encore, mon chéri ?","[tired, tender]")],
  'p21': [S('p21b','rue','choc',V('RAYAN',"J'ai couru jusqu'à leur adresse. Un local vide. Avec une affiche : « À louer ».","[out of breath, panicked]",True),
             [[0,540,1100,1.0],[4,540,1040,1.2]],[A('RAYAN','choc',-150,1820,pistes=[[0,'course',[560,1820],520,'sursaut']],vent=.6)],sfx=[dict(nom='swish',a=0)])],
  'p23b': [G('p23c','cuisineNuit','NADIA','triste','choc',"Quinze ans, Rayan. Quinze ans de nuits.","[broken, crying quietly]",pad=.8)],
 },
 2: {
  'p08b': [G('p08c','pont','RAYAN','sceptique','calme',"Et pourquoi tu m'aiderais, toi ?","[suspicious]"),
           G('p08d','pont','LEA','sombre','menace',"Parce que j'ai des comptes à régler avec lui. Comme toi.","[cold, determined]",cadrage='contre')],
  'p13': [G('p13b','pont','RAYAN','triste','calme',"Et à la fin… dix-huit mille euros.","[quiet, bitter]")],
  'p20': [G('p20b','pont','RAYAN','sceptique','calme',"Comment tu sais tout ça, toi ?","[impressed, suspicious]"),
          G('p20c','pont','LEA','ruse','tension',"Parce que le discours de Victor… c'est moi qui l'ai écrit.","[slow, cold smile]",onomato='キッ',pad=.6)],
  'p25': [G('p25b','pont','LEA','sombre','menace',"Elle date d'il y a deux semaines. Avant ton séminaire.","[low, ominous]",effet='focus')],
 },
 3: {
  'p11e': [S('p11f','cuisineNuitSol','famille',V('INES',"Tu fais des devoirs, toi ? T'es malade ou quoi ?","[sleepy, teasing]"),
              [[0,560,1080,1.1],[4,560,1050,1.2]],[A('RAYAN','fatigue',380,1810,pose='regardeTel',regard=1),A('INES','joie',1100,1860,pistes=[[0,'marche',[680,1860],220,'mainsHanches']],regard=-1)]),
           G('p11g','cuisineNuit','RAYAN','sourireTriste','famille',"C'est pour mon pote Yanis. Il a raté des cours.","[soft, tired]"),
           G('p11h','cuisineNuit','INES','sceptique','famille',"T'es trop gentil avec lui, toi.","[pouting, sleepy]")],
  'p14': [G('p14b','rue','YANIS','sourireTriste','famille',"Tu sais… personne fait jamais ce genre de truc pour moi.","[touched, quiet]")],
  'p19b': [G('p19c','rue','RAYAN','sombre','calme',"Le pire, c'est que ça avait été facile. Beaucoup trop facile.","[inner voice, disturbed]",True)],
  'p24': [G('p24b','college','YANIS','choc','choc',"Rayan ?! Qu'est-ce que tu fais là ?","[caught, surprised]",onomato='ギクッ',sfx=[dict(nom='swish',a=0)]),
          G('p24c','college','RAYAN','sombre','menace',"Je viens chercher ma sœur. Et toi ?","[cold, controlled]"),
          G('p24d','college','YANIS','persuasif','menace',"Moi ? Je… je rends service, c'est tout.","[nervous, forced smile]")],
 },
 4: {
  'p02': [dict(id='p02b',plan='planche',ambiance='calme',voix=V('RAYAN',"Yanis, c'est le seul qui était venu à l'enterrement de mon père. Il avait douze ans. Il n'avait rien dit. Il était juste resté.","[quiet, emotional]",True),
            cases=[dict(poly=[[30,140],[1050,140],[1050,880],[30,980]],debut=0,dx=-1,nb=True,scene=dict(decor='toit',cam=[[0,540,1060,1.25]],acteurs=[A('RAYAN','triste',400,1810,pose='teteBasse',regard=1),A('YANIS','triste',680,1800,regard=-1,contacts=[dict(de=0,a=9,vers='RAYAN',ou='epaule',main='d')])])),
                   dict(poly=[[30,1020],[1050,920],[1050,1880],[30,1880]],debut=3.0,dy=1,nb=True,scene=dict(decor='toit',cam=[[0,540,980,2.4]],acteurs=[A('YANIS','sourireTriste',540,1800)]))])],
  'p11': [G('p11b','toit','RAYAN','determine','tension',"Appelle-le, alors ! Appelle ton Victor, devant moi !","[angry, challenging]"),
          G('p11c','toit','YANIS','sombre','tension',"Il est en déplacement. Mais il me rappelle toujours.","[stubborn, avoiding]")],
  'p19c': [G('p19d','pont','LEA','sombre','menace',"Et une dernière chose. Ne montre jamais ta colère. Victor s'en nourrit.","[cold, warning]")],
  'p22': [G('p22b','cuisineNuit','NADIA','fatigue','calme',"Il m'a dit que Victor aidait les familles comme nous. Il avait l'air d'y croire, ce petit.","[tired, gentle]"),
          G('p22c','cuisineNuit','RAYAN','triste','calme',"Il y croit, maman. C'est bien ça le pire.","[quiet, sad]")],
  'p25': [S('p25b','seminaire','seminaire',V('DURAND',"Oh, un petit nouveau ! Vous allez voir, Victor a changé ma vie !","[overly cheerful, fake]"),
             [[0,560,1060,1.2],[3.5,560,1040,1.3]],[A('RAYAN','sceptique',420,1800,pose='mainsPoches',regard=1),A('DURAND','excite',1150,1830,pistes=[[0,'marche',[720,1830],300,'brasOuverts']],regard=-1)]),
          G('p25c','seminaire','RAYAN','sombre','tension',"Madame Durand. Celle qui avait gagné quarante-deux mille euros. Une complice de Victor.","[inner voice, cold]",True)],
 },
 5: {
  'p02b': [G('p02c','seminaire','VICTOR','charme','menace',"Yanis est un garçon formidable. Fidèle. J'aime beaucoup la fidélité.","[smooth, subtle threat]")],
  'p05': [G('p05b','seminaire','VICTOR','persuasif','menace',"Je ne suis pas ton ennemi, Rayan. Les marchés ont été cruels avec tout le monde.","[gentle, fake sympathy]"),
          G('p05c','seminaire','RAYAN','sombre','tension',"Il mentait avec une telle douceur… qu'on avait envie de le croire.","[inner voice, troubled]",True)],
  'p08': [G('p08b','seminaire','RAYAN','sceptique','tension',"Ambassadeur ? Ça veut dire quoi ?","[cautious]"),
          G('p08c','seminaire','VICTOR','charme','seminaire',"Ça veut dire que tu amènes des gens. Et que tu touches dix pour cent de ce qu'ils placent.","[smooth, tempting]")],
  'p14': [S('p14b','seminaire','seminaire',V('DURAND',"Acceptez, jeune homme ! Moi aussi j'ai hésité. Et regardez-moi aujourd'hui !","[overly enthusiastic]"),
             [[0,560,1060,1.2],[3.5,560,1040,1.3]],[A('RAYAN','sceptique',420,1800,pose='mainsPoches',regard=1),A('DURAND','excite',720,1830,pose='brasOuverts',regard=-1)])],
  'p16c': [S('p16d','seminaire','tension',V('YANIS',"Tu pars déjà ? T'as signé, au moins ?","[worried, grabbing]"),
              [[0,540,1060,1.25],[3,540,1040,1.35]],[A('RAYAN','neutre',420,1800,pose='repos',regard=1),A('YANIS','inquiet',700,1790,regard=-1,contacts=[dict(de=.4,a=9,vers='RAYAN',ou='epaule',main='g')])]),
           G('p16e','seminaire','RAYAN','neutre','tension',"Pas encore.","[flat]"),
           G('p16f','seminaire','YANIS','triste','tension',"Me lâche pas, frère. J'ai dit à Victor que t'étais sûr.","[pleading, scared]",pad=.6)],
 },
 6: {
  'p02': [G('p02b','seminaire','FERRAND','sombre','menace',"Elle nous a volé quelque chose. Un carnet noir. Tu sais où elle se cache ?","[cold, interrogating]",cadrage='contre'),
          G('p02c','seminaire','RAYAN','inquiet','menace',"Non. Je vous jure.","[nervous]")],
  'p08': [G('p08b','seminaire','VICTOR','ruse','menace',"Et Rayan… Si tu me mens, Ferrand le saura. Il sait toujours.","[soft, deadly]",effet='focus')],
  'p13': [G('p13b','pont','LEA','sombre','menace',"Il ne t'a pas acheté pour cinq cents euros. Il a acheté ton premier oui.","[cold, precise]")],
  'p15c': [S('p15d','pont','calme',V('LEA',"Prends ce téléphone. Ne m'appelle plus jamais avec l'autre.","[serious, quiet]"),
              [[0,540,1050,1.3],[3.5,540,1020,1.45]],[A('LEA','neutre',680,1770,pose='presente',regard=-1),A('RAYAN','determine',380,1830,pose='mainsPoches',pistes=[[1.0,'presente']],regard=1,contacts=[dict(de=1.2,a=9,vers='LEA',ou='main',main='d')])])],
  'p19': [S('p19b','chambre','calme',V('RAYAN',"Cette nuit-là, je n'ai pas dormi. Je comptais. Cinq cents euros. Et la prochaine fois… combien ?","[inner voice, anxious]",True),
             [[0,540,1060,1.1],[5,540,1020,1.25]],[A('RAYAN','inquiet',540,1810,pose='regardeTel',regard=1)])],
  'p23': [G('p23b','seminaire','RAYAN','determine','tension',"Je ne ferai jamais ça. Pas à quelqu'un que ma mère connaît.","[firm, angry]"),
          G('p23c','seminaire','VICTOR','ruse','menace',"Tu as déjà signé, Rayan. Tu es des nôtres. Et les nôtres… obéissent.","[slow, cold]",onomato='ゴゴゴ')],
 },
}

AJOUTS2 = {
 1: {'p06': [G('p06b','cuisine','NADIA','sourireTriste','famille',"Je dormirai quand ta sœur aura sa porte qui ferme.","[tired, tender smile]")],
     'p19b': [G('p19c','seminaire','RAYAN','sombre','tension',"Dix-huit mille euros. Je les ai virés le soir même.","[inner voice, flat]",True)]},
 2: {'p04b': [G('p04c','pont','RAYAN','sceptique','menace',"T'es qui, toi ?","[defensive]"),
              G('p04d','pont','LEA','ruse','menace',"Quelqu'un qui le connaît mieux que personne.","[calm, mysterious]")],
     'p21b': [G('p21c','pont','RAYAN','determine','menace',"D'accord. Je ferai ce que tu dis.","[firm]")]},
 3: {'p06': [G('p06b','pont','LEA','charme','calme',"Tout le monde a quelque chose à offrir. Même toi.","[gentle, knowing]")],
     'p13': [S('p13c','rue','famille',V('RAYAN',"Il a tout mangé en deux minutes. Il n'avait rien avalé depuis le matin.","[inner voice, soft]",True),
              [[0,560,1060,1.25],[4,560,1040,1.35]],[A('YANIS','joie',700,1810,pose='mainsBouche',regard=-1),A('RAYAN','sourireTriste',380,1820,pose='mainsPoches',regard=1)])],
     'p16': [G('p16b','rue','RAYAN','neutre','tension',"Ça marchait. La dette faisait son travail.","[inner voice, cold]",True)],
     'p21': [G('p21b','rue','RAYAN','inquiet','menace',"Léa ne disait jamais rien au hasard.","[inner voice, worried]",True)],
     'p26': [G('p26b','college','INES','neutre','menace',"Il a dit que c'était gratuit. Et qu'il y aurait un cadeau.","[innocent]")]},
 4: {'p13b': [G('p13c','toit','RAYAN','triste','calme',"Mon meilleur ami venait de partir. Pour un homme qu'il n'avait vu que trois fois.","[inner voice, sad]",True)]},
 5: {'p06': [G('p06b','seminaire','RAYAN','inquiet','menace',"Ferrand. Il ne souriait jamais. Même ses yeux avaient l'air froids.","[inner voice, uneasy]",True)],
     'p11': [G('p11b','seminaire','VICTOR','charme','seminaire',"Alors ? On se serre la main, et c'est réglé.","[warm, pushing]")],
     'p13': [G('p13b','seminaire','VICTOR','sceptique','menace',"Réfléchir… Les gens qui réfléchissent restent pauvres, Rayan.","[amused, condescending]")],
     'p20': [G('p20b','seminaire','RAYAN','inquiet','menace',"Mon cœur battait si fort que j'étais sûr qu'il l'entendait.","[inner voice, panicked]",True)],
     'p23': [G('p23b','seminaire','RAYAN','inquiet','menace',"Je… je ne connais pas de Léa.","[nervous, lying]"),
             G('p23c','seminaire','FERRAND','ruse','menace',"Bien sûr. Et elle t'écrit à onze heures du soir.","[cold, sarcastic]")]},
 6: {'p05': [G('p05b','seminaire','FERRAND','sombre','menace',"Il raconte des histoires, patron.","[flat, cold]",cadrage='contre'),
             G('p05c','seminaire','VICTOR','ruse','menace',"Tout le monde raconte des histoires. Ce qui compte, c'est pourquoi.","[calm, philosophical]")],
     'p18': [G('p18b','cuisine','NADIA','joie','famille',"Arrête, toi ! Ta porte qui ferme… tu ne penses qu'à ça !","[laughing, warm]")]},
}
for n, aj in AJOUTS2.items():
    for k, v in aj.items(): AJOUTS.setdefault(n, {}).setdefault(k, []).extend(v)
import sys
for n, aj in AJOUTS.items():
    f = Path(f'le_manipulateur/ep0{n}/script.json'); d = json.loads(f.read_text()); P = d['plans']; ids = {p['id'] for p in P}
    for apres, nouveaux in aj.items():
        idx = [q['id'] for q in P].index(apres)
        for k, p in enumerate([p for p in nouveaux if p['id'] not in ids]): P.insert(idx + 1 + k, p)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(n, len(P))
