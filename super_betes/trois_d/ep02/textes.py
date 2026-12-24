import sys,re,glob,subprocess,importlib; sys.path.insert(0,'.')
from credits import SOURCES
src=open('action.py').read(); i=src.index('C ='); C=eval(src[i+3:src.index('def melange')].strip())
R='/home/user/malik-/super_betes/'; V=R+'anim/sortie/verticales/ep02_les_arnaqueurs/'
ph='Photos des fenêtres (Wikimedia Commons, recadrées) : '+' · '.join(f"{dict(kangourou='kangourou',rascasse='rascasse',serpent='serpent de mer',aigle='aigle martial',plat='poisson plat',orchidee='orchidée')[k[:-4]]}, {a} ({l})" for k,(a,l,p) in SOURCES.items())+'. Licences : creativecommons.org/licenses/by/4.0 et /by/2.0.'
f=R+'ep02_les_arnaqueurs/youtube.md'; s=open(f).read()
if 'Photos des fenêtres' not in s: s=s.replace('Narration : voix de synthèse (ElevenLabs).',ph+'\nNarration : voix de synthèse (ElevenLabs).'); open(f,'w').write(s)
for a,g in dict(gilbert='gilbert_fait',dede='dede',vanessa='vanessa',jessica='jessica',jeanmichel='jean_michel',mireille='mireille').items():
    t=glob.glob(V+f'texte_{g}*.md')[0]; m=glob.glob(f'vert/sortie/*{g}*.mp4')[0]; d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',m],capture_output=True,text=True).stdout)
    M=importlib.import_module(f'plan_{a}_n'); A=C[dict(gilbert='g',dede='d',vanessa='v',jessica='j',jeanmichel='m',mireille='p')[a]]; mus=sorted({x[0] for x in M.MUSIQUES}|{x[0] for x in A}); s=open(t).read()
    s=re.sub(r'vertical \(\d:\d\d\)',f'vertical ({int(d//60)}:{int(d%60):02d})',s); s=re.sub(r'(Animation originale|Images 3D originales)\. Musique : .*? de Kevin','Images 3D originales. Musique : '+', '.join(f'« {x} »' for x in mus)+' de Kevin',s).replace('Allongé sur le dos. ','Couché par terre. '); open(t,'w').write(s); print(a,round(d,1),mus)
print(ph)
