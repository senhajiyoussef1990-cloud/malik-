import subprocess,importlib,sys
sys.path.insert(0,'.');M=importlib.import_module('plan_'+sys.argv[2]+'_n');P=[];print(len(M.S))
for k,s in enumerate(M.S):
    P.append(subprocess.Popen(['ffmpeg','-v','error','-y','-ss',f'{(s[0]+s[1])/2 if s[1]>s[0] else s[0]+1:.2f}','-i',sys.argv[1],'-frames:v','1','-vf','scale=320:180',f'films/v/{k:03d}.png']))
    if k%3==2:[p.wait() for p in P]
[p.wait() for p in P]
