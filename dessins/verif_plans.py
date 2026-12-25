"""Contrôle des ordres de Grok : chaque phrase de l'épisode est dite une seule fois, dans l'ordre, avec le bon texte"""
import json
import grok_plans as g
for e in g.SAL:
    P=g.plans(e); L=json.load(open(g.R_+g.DOS[e]+'/lignes.json')); ids=[l['id'] for l in L]; dit=' '.join(p[4] for p in P).split(); D=json.load(open(g.R_+g.DOS[e]+'/durees.json')); T={l['id']:l['text'].replace('’',"'") for l in L}
    f=[(i,k) for i,p in enumerate(P,1) for k in p[4].split() if k != "fin" and T[k] not in p[3]]
    print(e,len(P),'ordre ok' if [k for k in dit if k!='fin']==ids else ('ORDRE',[(a,b) for a,b in zip(dit,ids) if a!=b][:3]),'| texte absent',f,'| long',[(i,round(sum(D.get(k,0) for k in p[4].split()),1)) for i,p in enumerate(P,1) if sum(D.get(k,0) for k in p[4].split())>7.8],'| accolades',[i for i,p in enumerate(P,1) if '{' in p[3] or '%s' in p[3]],'|',[g.VOIX[v][0] for v in g.voix(e,ids)])
