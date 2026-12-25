import sys,json,time,os;import numpy as np,jouer as J,compose as C
ep='../n/EP065/';n,K,E,caps=J.bouche(ep,'s10.wav',-4,53.75,59.3);P=J.muet(n)
for p in P:p['rg']=[round(p['rg'][0]*2.2-p['tour']*.8,1),round(p['rg'][1]*2.+p['hoche']*.8,1)] # le regard reste sur le spectateur
t=json.load(open(ep+'timing.json'));import wave;w=wave.open(ep+'voix/s10.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16);on=np.argmax(np.abs(x)>.02*32768)/w.getframerate();dec=t['captions'][-4]['s']-53.75-on
if __name__=='__main__':
    if len(sys.argv)>1:
        b=C.Biblio();f=C.cv2.imread('fond2.png').astype(np.float32)
        for i in map(int,sys.argv[1:]):t0=time.time();C.cv2.imwrite(f'q{i}.png',b.image(P[i],f));print(i,round(time.time()-t0,2),P[i]['g'])
    else:C.video(P,'fond2.png',ep+'voix/s10.wav',dec,'rapide.mp4')
