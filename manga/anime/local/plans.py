# Transforme script.json en liste d'images à dessiner. plans.py 1 2 … -> ../epNN/images.json
import json, os, sys, hashlib
from serie import dossier
DECOR={
'toit':'city rooftop, orange sunset sky, city skyline','toitNuit':'city rooftop, night sky, city lights',
'cuisine':'small apartment kitchen, indoors, warm evening light, window','cuisineNuit':'small apartment kitchen, indoors, night, dark, dim blue moonlight',
'chambre':'small bedroom, indoors, night, desk, blue light','rue':'european city street, buildings, golden hour',
'seminaire':'luxurious conference hall, purple stage lights, dark background','pont':'under a concrete bridge, riverside, pillars, dusk',
'scene':'school auditorium, theater stage, spotlights, red curtain','bureau':'school principal office, desk, bookshelves, window, daytime','couloirCollege':'school hallway, lockers, windows, afternoon light',
'couloir':'dark apartment hallway, indoors, night, closed door with pink light under the door','studio':'influencer livestream studio, pink neon lights, ring light, purple room, bokeh','prison':'dark prison cell, concrete wall, cold light from above',
'college':'in front of a school building, school gate, daytime'}
# 30 JOURS : les mêmes noms de lieux désignent le lycée
TRENTE={'classe':'high school classroom, school desks, green chalkboard, large windows, daylight','lycee':'in front of a high school building, school gate, trees, morning light','couloir':'high school hallway, lockers, windows, daylight',
'chambre':'teenage bedroom, indoors, night, dark, desk lamp, dim blue moonlight, posters on wall','toit':'school rooftop, chain-link fence, orange sunset sky','toitNuit':'school rooftop, chain-link fence, night sky, city lights','rue':'european city street, evening, street lights',
'gymnase':'high school gymnasium, indoors, wooden floor, high balcony, windows','gymnaseNuit':'dark empty gymnasium, indoors, night, moonlight through high windows, high balcony','gymnaseFete':'school gymnasium decorated for a party, string lights, colorful party lights, crowd in background, night',
'gymnaseCasse':'school gymnasium, high balcony with broken railing, string lights, night, dramatic light','cuisineNuit':DECOR['cuisineNuit']}
DECOR['cuisineSol']=DECOR['cuisine'];DECOR['cuisineNuitSol']=DECOR['cuisineNuit']
SCENE='standing on stage, spotlight, red curtain, luxurious conference hall, purple stage lights'
SALLE='sitting in audience, conference hall seats, blurry crowd behind, purple stage lights'
EXPR={'neutre':'calm expression, closed mouth','sombre':'serious expression, frown, intense stare','fatigue':'exhausted, tired eyes, faint sad smile','inquiet':'worried expression, raised eyebrows, sweatdrop',
'sourireTriste':'gentle sad smile, soft eyes','joie':'happy, bright smile, open mouth','triste':'sad expression, teary eyes, looking down','sceptique':'skeptical, raised eyebrow, frown',
'excite':'excited, big grin, sparkling eyes, open mouth','persuasif':'confident smile, talking, open mouth','charme':'charming warm smile, talking','ruse':'sly smirk, narrowed eyes, sinister, talking',
'choc':'shocked, wide eyes, open mouth, pale face','honte':'ashamed, crying, tears, head down, clenched teeth','determine':'determined expression, sharp glare, intense eyes','presse':'urgent expression, shouting, open mouth','ebloui':'amazed, wide sparkling eyes, parted lips'}
POSE={'mainsPoches':'hands in pockets','teteBasse':'head down','regardeTel':'holding smartphone, looking at phone','brasOuverts':'spread arms','brasCroises':'crossed arms','presente':'open hand gesture, presenting','brasLeves':'arms up, cheering',
'mainsBouche':'hands over own mouth','genoux':'kneeling on floor','accroupie':'squatting','signe':'writing with a pen, paper','sursaut':'startled, stepping back','indexLeve':'index finger raised','mainsHanches':'hands on own hips','poingLeve':'raised fist',
'poingsSerres':'clenched fists','recule':'stepping back','saute':'jumping','telephone':'talking on phone, phone to ear','course':'running','pointe':'pointing at viewer','marche':'walking'}
CAD_GROS=['portrait, head and shoulders, facing viewer','portrait, head and shoulders, three-quarter view','upper body, looking to the side, face visible','upper body, facing viewer','portrait, head and shoulders, from below','upper body, three-quarter view, from above']
CAD_SCENE=['cowboy shot','upper body, three-quarter view','cowboy shot, facing viewer','cowboy shot, from below']
h=lambda s:int(hashlib.md5(s.encode()).hexdigest()[:6],16)
der=lambda e:e if isinstance(e,str) else e[-1][1]
def pose(a):
    L=[a.get('pose')]+[q[1] for q in a.get('pistes',[])]
    L=[x for x in L if x in POSE]
    if len(L)>1 and L[-1] not in('marche','course'): L=L[-1:]
    if a['perso']!='x' and a.get('contacts'): L=[]; return {'dos':'hugging, arms around','epaule':'reaching out hand'}.get(a['contacts'][0].get('ou'),'reaching out hand')
    return ', '.join(POSE[x] for x in dict.fromkeys(L[-2:]))
def lieu(d,perso,scene=False):
    if d!='seminaire': return DECOR.get(d,'simple background')
    if perso=='VICTOR': return SCENE
    return DECOR[d]
def job(cle,perso,expr,cad,extra,decor,w=768,ht=1344):
    return dict(cle=cle,perso=perso,action=', '.join(x for x in [cad,EXPR.get(expr,''),extra] if x),decor=decor,w=w,h=ht,graine=h(cle)%100000)
def construit(n):
    ep=f'ep{int(n):02d}' if n.isdigit() else f'ep{n}'; R=dossier(ep); ep[2]=='J' and DECOR.update(TRENTE); S=json.load(open(f'{R}/script.json'))['plans']; T={p['id']:p for p in json.load(open(f'{R}/travail/episode.json'))['plans']} if os.path.exists(f'{R}/travail/episode.json') else {}
    J=[]
    for p in S:
        i,v=p['id'],p.get('voix') or {}; k=f'{ep}/{i}'
        if p['plan']=='gros': J.append(job(i,p['perso'],p['expr'],CAD_GROS[h(k)%6],'',lieu(p['decor'],p['perso'])+', blurry background'))
        elif p['plan']=='scene':
            A=p['acteurs']; q=None if v.get('off') else v.get('perso')
            A=sorted(A,key=lambda a:a['perso']!=q)
            d=T.get(i,{}).get('duree',4)
            for m,a in enumerate(A[:1 if d<2.6 else 2 if d<5 else 3]):
                J.append(job(i+('' if m==0 else f'_{m+1}'),a['perso'],der(a['expr']),CAD_SCENE[(h(k)+m)%4],pose(a),lieu(p['decor'],a['perso'],True)))
        elif p['plan'] in('planche','photo'):
            C=p['cases'] if p['plan']=='planche' else [dict(scene=p['scene'],poly=[[0,0],[720,680]])]
            for m,c in enumerate(C):
                s=c['scene']; A=s.get('acteurs',[])
                if not A: continue
                xs=[q[0] for q in c['poly']];ys=[q[1] for q in c['poly']]; r=(max(xs)-min(xs))/(max(ys)-min(ys))
                w,ht=(1216,832) if r>1.25 else (1024,1024) if r>.85 else (832,1216)
                a=A[0]; J.append(job(f'{i}_c{m}',a['perso'],der(a['expr']),['upper body','portrait, face','cowboy shot'][(h(k)+m)%3],pose(a),lieu(s.get('decor',p.get('decor')),a['perso']),w,ht))
    F=f'surcharge_{ep}.json'
    if os.path.exists(F):
        O=json.load(open(F)); par={j['cle']:j for j in J}
        for c,o in O.items():
            if o is None: par.pop(c,None)
            elif c in par: par[c].update(o)
            else: par[c]=dict(dict(cle=c,perso='',action='',decor='',w=768,h=1344,graine=h(ep+c)%100000),**o)
        J=list(par.values())
    os.makedirs(f'../{ep}',exist_ok=True); json.dump(J,open(f'../{ep}/images.json','w'),ensure_ascii=False,indent=0); return J
if __name__=='__main__':
    for n in sys.argv[1:]: print(n,len(construit(n)))
