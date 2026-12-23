import importlib,sys,subprocess,os
sys.path.insert(0,'.')
P=[('g1','gilbert','g',1,4),('g2','gilbert','g',7,11),('g3','gilbert','g',36,37),('d1','dede','d',0,5),('d2','dede','d',18,23),('v1','vanessa','v',0,1),('v2','vanessa','v',16,19),('j1','jeanmichel','m',39,39),('j2','jeanmichel','m',45,46)]
Q=[]
for n,m,x,a,b in P:
    S=importlib.import_module(f'plan_{m}_n').S;t0=round(S[a][0]*24)/24;d=round(S[b][1]*24)/24-t0
    Q.append(subprocess.Popen(['ffmpeg','-v','error','-y','-i',f'ap/{n}.mp4','-ss',str(t0),'-t',str(d),'-i',f'son_{x}.wav','-map','0:v','-map','1:a','-af',f'afade=t=in:d=0.15,afade=t=out:st={d-.25}:d=0.25','-c:v','copy','-c:a','pcm_s16le','-ar','48000',f'ap/{n}.mov']))
[q.wait() for q in Q]
open('ap/l.txt','w').write(''.join(f"file '{p[0]}.mov'\n" for p in P))
subprocess.run('ffmpeg -v error -y -f concat -i ap/l.txt -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart ap/Apercu_3D_episode_2.mp4',shell=True)
