#!/usr/bin/env python3
"""Pousse/suit un kernel Kaggle via l'API REST (le proxy injecte l'authentification).
kaggle.py push DIR SLUG | status SLUG | output SLUG DEST | log SLUG"""
import sys, json, urllib.request, os
U='papisrieux'; B='https://www.kaggle.com/api/v1'
def req(path, data=None):
    r=urllib.request.Request(B+path, data=json.dumps(data).encode() if data is not None else None, headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=300))
cmd=sys.argv[1]
if cmd=='push':
    d,slug=sys.argv[2],sys.argv[3]
    body=dict(slug=f'{U}/{slug}',newTitle=slug,text=open(os.path.join(d,'script.py')).read(),language='python',kernelType='script',
      isPrivate=True,enableGpu=True,enableTpu=False,enableInternet=True,datasetDataSources=[],competitionDataSources=[],kernelDataSources=[],modelDataSources=[],categoryIds=[],machineShape='NvidiaTeslaP100')
    print(req('/kernels/push',body))
elif cmd=='status':
    print(req(f'/kernels/status?userName={U}&kernelSlug={sys.argv[2]}'))
elif cmd in('output','log'):
    o=req(f'/kernels/output?userName={U}&kernelSlug={sys.argv[2]}')
    if cmd=='log': print(o.get('log','')[-6000:]); sys.exit()
    dest=sys.argv[3]; os.makedirs(dest,exist_ok=True)
    for f in o.get('files',[]):
        p=os.path.join(dest,os.path.basename(f['fileName']))
        urllib.request.urlretrieve(f['url'],p); print(p)
