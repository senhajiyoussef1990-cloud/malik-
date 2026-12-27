# garde les voix déjà faites quand les numéros des tableaux changent : retrouve chaque phrase par son texte
import json,shutil,sys
from pathlib import Path
for l in sys.argv[1:]:
    d=Path('islam/cours')/l; v=d/'voix'; old={}
    for s in json.loads((v/'voix.json').read_text()): old.setdefault(s['texte'],[]).append(s)
    segs=json.loads((d/'segments.json').read_text()); tmp=d/'v2'; tmp.mkdir(); out=[]
    for s in segs:
        L=old.get(s['texte'])
        if L: o=L.pop(0) if len(L)>1 else L[0]; shutil.copy(v/f"{o['id']}.flac",tmp/f"{s['id']}.flac"); out.append(dict(o,id=s['id'],scene=s['scene'],silence=s['silence']))
        else: print('à dire',s['id'],s['texte'][:70])
    print(l,len(segs),'phrases, gardées',len(out)); (tmp/'voix.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)); shutil.rmtree(v); tmp.rename(v)
