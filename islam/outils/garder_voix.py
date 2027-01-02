# garde les voix déjà faites quand les tableaux changent de place, même d'une leçon à l'autre : retrouve chaque phrase par son texte
# Usage, depuis la racine du dépôt : python3 islam/outils/garder_voix.py lecon06 lecon07 …
import json,shutil,sys
from pathlib import Path
C=Path('islam/cours'); tout={}; seul={}
for p in sorted(C.glob('lecon*/voix/voix.json')):
    for s in json.loads(p.read_text()):
        x=(s,(p.parent/f"{s['id']}.flac").read_bytes()); l=p.parent.parent.name
        seul.setdefault(l,{}).setdefault(s['texte'],[]).append(x)
        if l!='lecon11': tout.setdefault(s['texte'],x)       # leçon 11 : phrases dites par le muezzin
n=0
for l in sys.argv[1:]:
    d=C/l; v=d/'voix'; segs=json.loads((d/'segments.json').read_text()); tmp=d/'v2'; tmp.mkdir(); out=[]
    for s in segs:
        L=seul.get(l,{}).get(s['texte']); o=(L.pop(0) if len(L)>1 else L[0]) if L else tout.get(s['texte']) if l!='lecon11' else None
        if o: (tmp/f"{s['id']}.flac").write_bytes(o[1]); out.append(dict(o[0],id=s['id'],scene=s['scene'],silence=s['silence']))
    print(l,len(segs),'phrases, gardées',len(out),', à dire',len(segs)-len(out)); n+=len(segs)-len(out)
    (tmp/'voix.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)); v.exists() and shutil.rmtree(v); tmp.rename(v)
print('à dire en tout',n)
