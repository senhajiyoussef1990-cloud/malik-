# fonds.py [noms…] : fabrique les images fonds/*.jpg à partir de decors3.js
import sys,base64,re
from pathlib import Path
from playwright.sync_api import sync_playwright
C=Path(__file__).resolve().parent.parent;noms=sys.argv[1:] or re.findall(r'^D3\.(\w+) =',(C/'decors3.js').read_text(),re.M);p0=C/'_t.html';(C/'fonds').mkdir(exist_ok=True)
p0.write_text('<!DOCTYPE html><meta charset=utf-8><style>@font-face{font-family:M;src:url("../../moteur/fonts/Montserrat[wght].ttf");font-weight:100 900}</style><canvas id=c></canvas>'+''.join(f'<script src="{f}"></script>' for f in ['cine.js','perso.js','commun.js','decors.js','decors3.js'])+'<script>const SCENES=[];</script>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(p0.as_uri());g.evaluate('READY')
    for n in noms:
        u=g.evaluate("async n=>{await document.fonts.load('900 44px M');const k=document.createElement('canvas');k.width=DW;k.height=DH;const x=k.getContext('2d');D3[n](x);return k.toDataURL('image/jpeg',.93)}",n);(C/'fonds'/f'{n}.jpg').write_bytes(base64.b64decode(u.split(',')[1]))
    b.close()
p0.unlink();print(len(noms),'fonds')
