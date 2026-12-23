# wiki.py dossier Titre… : ouvre la page publique, note licence/auteur, télécharge l'image (un fichier à la fois, sans hâte)
import sys,re,html,json,os,time,urllib.request,urllib.parse
D=sys.argv[1];os.makedirs(D,exist_ok=True);J=D+'/credits.json';C=json.load(open(J)) if os.path.exists(J) else {}
def ouvre(u):
    for k in range(2):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'WildlifeVideoSearch/1.0 (python-urllib; low volume)'}),timeout=60).read()
        except Exception as e: err=e;time.sleep(15+20*k)
    print('échec',u[-60:],err)
for t in sys.argv[2:]:
    n=t.replace(' ','_')
    if n in C: continue
    s=ouvre('https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(n))
    if not s: continue
    s=s.decode(); m=re.search(r'<div class="fullImageLink"[^>]*>.*?href="(https://upload[^"]+)"',s,re.S) or re.search(r'"(https://upload\.wikimedia\.org/wikipedia/commons/[0-9a-f]/[0-9a-f]{2}/[^"?]+)',s)
    if not m: print('pas de lien',n);continue
    l=re.search(r'"wgCategories":\[(.*?)\]',s); l=[None,', '.join(x for x in re.findall('"(.*?)"',l[1]) if re.search('^(CC|PD|Public|GFDL|Copyright)',x))] if l else None; a=re.search(r'fileinfotpl&#95;aut".*?</td>\s*<td>(.*?)</td>',s,re.S); w=re.search(r'fileInfo">\(([\d,]+) × ([\d,]+) pixels',s)
    f=f'{D}/{len(C):02d}'+('.jpg' if n.lower().endswith('jpg') else os.path.splitext(n)[1].lower()); u=html.unescape(m[1]).split('?')[0]; W=int(w[1].replace(',','')) if w else 0
    if n.lower().endswith(('jpg','jpeg','png')):   # tailles standard conseillées par le site
        L=[k for k in (1920,1280,960,500) if k<W]; u=u.replace('/commons/','/commons/thumb/')+f'/{L[0]}px-'+u.split('/')[-1] if L else u
    time.sleep(8); b=ouvre(u)
    if not b: continue
    open(f,'wb').write(b); C[n]=dict(f=f,licence=l and l[1],auteur=a and re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',a[1]))).strip()[:80],taille=w and w[0]); json.dump(C,open(J,'w'),ensure_ascii=False,indent=1); print(n,C[n],flush=True); time.sleep(8)
