"""hab.py EPdossier html sortie fps : habillage transparent de tout l'épisode (4 navigateurs), + aperçu si 'test t1 t2…'"""
import sys,json,base64,os,time,struct
from pathlib import Path
from multiprocessing import get_context
from playwright.sync_api import sync_playwright
FPS=30
ep,html,out=sys.argv[1:4] if __name__=='__main__' and len(sys.argv)>3 else ('../n/EP077','/home/user/malik-/et-si/survie/cine/EP077/3d/habillage.html','ep77/ecr');tm=json.load(open(ep+'/timing.json'));os.makedirs(out,exist_ok=True)
def page(p):
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERREUR',e));g.goto(Path(html).resolve().as_uri());g.wait_for_function('window.READY');g.evaluate('READY');g.evaluate(f"setCaptions({json.dumps(tm['captions'])},{tm['scenes'][-1]['start']})");g.evaluate(f"setCues({json.dumps(tm['cues'])})");g.evaluate(f"setTitre({json.dumps(tm['title'])})");return br,g
def sc(T):
    i=max(k for k,s in enumerate(tm['scenes']) if s['start']<=T+1e-6);return i,T-tm['scenes'][i]['start'],tm['scenes'][i]['dur']
def lot(L):
    with sync_playwright() as p:
        br,g=page(p)
        for k in L:
            T=k/FPS;i,t,d=sc(T);u=g.evaluate(f"habillage({T},{i},{t},{d})");open(f'{out}/h{k:05d}.png','wb').write(base64.b64decode(u.split(',')[1]))
        br.close()
def ecrans(L):
    """L : [(image, nom, T, t)]"""
    with sync_playwright() as p:
        br,g=page(p)
        for k,n,T,t in L:open(f'{out}/e{k}.png','wb').write(base64.b64decode(g.evaluate(f"ecran('{n}',{T},{t})").split(',')[1]))
        br.close()
if __name__=='__main__':
    t0=time.time();N=round(tm['duration']*FPS)
    if sys.argv[4:5]==['test']:lot([round(float(x)*FPS) for x in sys.argv[5:]]);ecrans([(f'_{n}',n,20.,5.) for n in('faux','vrai','vrain','n1','n2','adr','inconnu','alerte')])
    else:
        with get_context('fork').Pool(4) as P:P.map(lot,[range(i,min(N,i+24)) for i in range(0,N,24)],chunksize=1)
    print('habillage',round(time.time()-t0,1),'s')
