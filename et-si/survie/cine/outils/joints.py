# joints.py EP055 [pas] : contrôle des articulations sur tout l'épisode + sauts de coude/main d'une image à l'autre
import json,sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
S=Path('/tmp/claude-0/-home-user-malik-/554346c1-b2c4-5a05-8ac6-a613a159cbda/scratchpad');C=Path('/home/user/malik-/et-si/survie/cine')
ep=sys.argv[1];pas=float(sys.argv[2]) if len(sys.argv)>2 else 1/15
subprocess.run(['python3','mkanim.py',ep],cwd=C,check=True,capture_output=True);tm=json.load(open(S/'n'/ep/'timing.json'))
JS='''([k,st,dur,p])=>{const out=[];const r=HTMLCanvasElement.prototype.toDataURL;HTMLCanvasElement.prototype.toDataURL=()=>'';for(const X of [CanvasRenderingContext2D,window.OffscreenCanvasRenderingContext2D])if(X)for(const f of ['fill','stroke','drawImage','fillRect','fillText','strokeText','strokeRect','clearRect','clip','putImageData'])X.prototype[f]=function(){};
for(let t=0;t<dur;t+=p){JOINTS3=[];render(st+t,k,t,dur);out.push([t,JOINTS3]);}JOINTS3=null;HTMLCanvasElement.prototype.toDataURL=r;return out;}'''
def lot(ks):
    r=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
        g.goto((C/ep/'anim.html').as_uri());g.evaluate('READY');g.evaluate(f"setCaptions({json.dumps(tm['captions'])});setCues({json.dumps(tm['cues'])});setTitre({json.dumps(tm['title'])})")
        for k in ks:
            s=tm['scenes'][k];r.append((k,g.evaluate(JS,[k,s['start'],s['dur'],pas])))
        b.close()
    return r
n=len(tm['scenes'])
with ThreadPoolExecutor(3) as ex:R=sorted(x for l in ex.map(lot,[list(range(j,n,3)) for j in range(3)]) for x in l)
nb=0
for k,fr in R:
    prev=None;st=tm['scenes'][k]['start'];vu={}
    for t,J in fr:
        nb+=len(J)
        for i,j in enumerate(J):
            e=[]
            if abs(j['voulu'])>50.5:e.append(f"main voulue cassée de {j['voulu']:.0f}° (ramenée à 50)")
            if j['hors']>.03:e.append(f"cible hors de portée {j['hors']:.2f}")
            if j['av']<.45:e.append(f"avant-bras raccourci {j['av']:.2f}")
            if j['epaule']>120:e.append(f"épaule {j['epaule']:.0f}°")
            if prev and len(prev)==len(J) and prev[i]['side']==j['side']:
                d=max(((j[q][0]-prev[i][q][0])**2+(j[q][1]-prev[i][q][1])**2)**.5 for q in 'EW')
                if d>.45:e.append(f"saut {d:.2f}")
            for x in e:
                c=(i,j['side'],x.split(' ')[0]+x.split(' ')[1][:4]);v=vu.setdefault(c,[t,t,x]);v[1]=t
        prev=J
    for (i,sd,_),v in vu.items():print(f"scène {k+1} t={v[0]:.2f}-{v[1]:.2f} (abs {st+v[0]:.1f}) bras {i} {'G' if sd>0 else 'D'} : {v[2]}")
print('poses contrôlées',nb)
