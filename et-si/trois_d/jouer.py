"""jouer.py prepare|images|fond … : bouche d'après la voix, gestes, contrôles, rendu"""
import os
for _v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ.setdefault(_v,'1') # sinon les processus se gênent (5 fois plus lent)
import sys,os,json,math,time,wave,numpy as np
N0=30;F=24
def lisse(x,s=1.):
    k=np.exp(-(np.arange(-6,7)/s)**2/2);k/=k.sum();return np.convolve(np.pad(x,6,'edge'),k,'valid')
def bouche(ep,wavn,ncap,T0,T1):
    t=json.load(open(ep+'timing.json'));w=wave.open(ep+'voix/'+wavn);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;sr=w.getframerate();caps=t['captions'][ncap:];dec=caps[0]['s']-np.argmax(np.abs(x)>.02)/sr;n=round((T1-T0)*F);S=4;m=n*S
    def env(s):i=int((s-dec)*sr);a=x[max(0,i-int(.018*sr)):max(0,i+int(.018*sr))];return math.sqrt((a**2).mean()) if len(a) else 0
    E=np.array([env(T0+i/F/S) for i in range(m)]);E=np.clip(E/np.percentile(E,90),0,1.25)
    K={k:np.zeros(m) for k in('jawOpen','mouthFunnel','mouthPucker','mouthClose','mouthStretch','mouthSmile','mouthLowerDown','mouthUpperUp','mouthRollLower','mouthPress')}
    # découpe grossière en sons, étalée sur la durée de chaque mot
    G=[('eau',dict(mouthFunnel=.45,mouthPucker=.35,jawOpen=.16)),('au',dict(mouthFunnel=.45,mouthPucker=.35,jawOpen=.16)),('ou',dict(mouthPucker=.75,mouthFunnel=.30,jawOpen=.08)),('oi',dict(jawOpen=.34,mouthFunnel=.2)),('on',dict(mouthFunnel=.45,mouthPucker=.40,jawOpen=.14)),('an',dict(jawOpen=.36,mouthFunnel=.1)),('en',dict(jawOpen=.34,mouthFunnel=.08)),('in',dict(jawOpen=.26,mouthStretch=.2)),('ai',dict(jawOpen=.24,mouthStretch=.2)),('eu',dict(mouthFunnel=.4,mouthPucker=.2,jawOpen=.16)),('ch',dict(mouthFunnel=.55,jawOpen=.05))]
    U=dict(a=dict(jawOpen=.42,mouthLowerDown=.1),à=dict(jawOpen=.42),é=dict(jawOpen=.18,mouthStretch=.28,mouthSmile=.12),è=dict(jawOpen=.27,mouthStretch=.2),ê=dict(jawOpen=.27,mouthStretch=.2),e=dict(jawOpen=.15,mouthFunnel=.12),i=dict(jawOpen=.09,mouthStretch=.35,mouthSmile=.18),y=dict(jawOpen=.09,mouthStretch=.35),o=dict(mouthFunnel=.42,mouthPucker=.28,jawOpen=.2),u=dict(mouthPucker=.75,mouthFunnel=.2,jawOpen=.06),m=dict(mouthPress=.35),b=dict(mouthPress=.35),p=dict(mouthPress=.35),f=dict(mouthRollLower=.45,mouthUpperUp=.12,jawOpen=.05),v=dict(mouthRollLower=.4,mouthUpperUp=.12,jawOpen=.05),l=dict(jawOpen=.16),r=dict(jawOpen=.15),j=dict(mouthFunnel=.45,jawOpen=.06))
    C=dict(jawOpen=.09,mouthLowerDown=.08)
    for c in caps:
        tx=' '.join(k['w'] for k in c['toks']).lower();L=[];i=0
        while i<len(tx):
            for g,v in G:
                if tx.startswith(g,i):L.append((v,1.25));i+=len(g);break
            else:
                ch=tx[i];i+=1
                if ch in " '’!?.,…:;-":L.append(({},.35))
                elif ch in 'hst' and i<len(tx) and tx[i:i+1]==' ':continue
                else:L.append((U.get(ch,C),1. if ch in 'aàeéèêiouy' else .7))
        d=sum(q for _,q in L);p=0
        for v,q in L:
            a=c['s']+(c['e']-c['s'])*p/d;p+=q;b=c['s']+(c['e']-c['s'])*p/d;i0,i1=int((a-T0)*F*S),int((b-T0)*F*S)
            for k,z in v.items():K[k][max(0,i0):max(0,i1)]=z
    en=lisse(np.pad(E,0),2.2);R={}
    for k,v in K.items():
        q=lisse(v,2.4);q=q*(np.clip(.25+1.05*en,0,1.2) if k in('jawOpen','mouthLowerDown') else np.clip(en*2.2,0,1));R[k]=lisse(q,1.0)[::S][:n]*(1.42 if k in('jawOpen','mouthLowerDown') else 1.15)
    return n,R,en[::S][:n],caps
def cloche(u,c,d):return math.exp(-((u-c)/d)**2)
def rampe(u,a,b):t=min(1,max(0,(u-a)/(b-a)));return t*t*t*(t*(6*t-15)+10)
def partition(n,K,E,geste=(1.45,2.60)):
    """tout ce que fait le personnage, image par image"""
    P=[];blk=[.62,2.35,4.45]
    acc=lisse(E,3.5)
    for i in range(n):
        u=i/F;m=dict((k,float(v[i])) for k,v in K.items());g=rampe(u,*geste)
        b=max([(1-abs(d)/.075 if d<0 else 1-d/.15) for c in blk for d in [u-c] if -.075<d<.15]+[0]);m['eyeBlink']=min(1,b*1.15)
        m['mouthSmile']+=.16+.16*g+.30*rampe(u,n/F-.75,n/F-.3);m['cheekSquint']=.12+.25*g;m['eyeSquint']=.05+.06*g;m['browInnerUp']=.10*cloche(u,.5,.4)+.30*cloche(u,2.0,.45)+.18*cloche(u,3.5,.4);m['browOuterUp']=.18*cloche(u,2.0,.45)+.12*cloche(u,3.5,.4)
        P.append(dict(m=m,g=g,gl=min(1.,max(0.,(u-geste[0])/(geste[1]-geste[0]))),resp=.9*math.sin(2*math.pi*u/3.6),tour=2.2*math.sin(u*1.15+.4)-1.5*g,pen=1.6*math.sin(u*.9+1.2)+1.8*g,hoche=1.2*math.sin(u*1.9)+2.4*(float(acc[i])-.4)+2.8*cloche(u,geste[1]+.05,.22),bal=math.sin(u*1.05+.5),torse=2.0*math.sin(u*.8)+1.2*g,pt=1.2*math.sin(u*.7+.6),rg=[1.2*(1 if (u*0.8)%1>.55 else 0)-.4,.5*(1 if (u*.55)%1>.5 else -.3)]))
    for k in(0,1):
        a=lisse(np.array([p['rg'][k] for p in P]),.6)
        for p,v in zip(P,a):p['rg'][k]=float(v)
    return P
def muet(n,geste=(1.45,2.60),clins=(.62,2.35,4.45),sourire=(.10,.30)):
    """le personnage ne parle jamais : bouche fermée, il écoute, réagit et agit pendant la voix off"""
    P=[]
    for i in range(n):
        u=i/F;g=rampe(u,*geste);s=rampe(u,geste[0]-.1,geste[1]+.3);b=max([(1-abs(u-c)/.075 if u<c else 1-(u-c)/.15) for c in clins if -.075<u-c<.15]+[0])
        m=dict(mouthSmile=round(sourire[0]+(sourire[1]-sourire[0])*s,2),cheekSquint=round(.06+.20*s,2),eyeSquint=round(.03+.07*s,2),browInnerUp=round(.10*cloche(u,.7,.5)+.14*cloche(u,geste[1],.5),2),browOuterUp=round(.14*cloche(u,geste[1],.5),2),eyeBlink=min(1,b*1.15))
        P.append(dict(m=m,g=g,gl=min(1.,max(0.,(u-geste[0])/(geste[1]-geste[0]))),resp=.9*math.sin(2*math.pi*u/3.6),tour=2.0*math.sin(u*.95+.4)-1.5*g,pen=1.4*math.sin(u*.8+1.2)+1.8*g,hoche=.9*math.sin(u*1.3)+2.6*cloche(u,geste[1]+.10,.24)+1.6*cloche(u,geste[1]+.75,.24),bal=math.sin(u*1.05+.5),torse=1.8*math.sin(u*.7)+1.2*g,pt=1.1*math.sin(u*.6+.6)))
        P[-1]['rg']=[.6*(1 if (u*.45)%1>.6 else 0)-.2,.3*(1 if (u*.35)%1>.5 else -.3)]
    for k in(0,1):
        a=lisse(np.array([p['rg'][k] for p in P]),.6)
        for p,v in zip(P,a):p['rg'][k]=round(float(v),2)
    return P
def poser(P,q):
    import pose
    P.raz();P.torse(penche=q['pt'],tourne=q['torse'],respire=q['resp']);pose.jambes(P);pose.bras_repos(P,'R',q['bal'])
    pose.pouce_leve(P,'L',q['g'],-q['bal']*.7) if q['g']>0 else pose.bras_repos(P,'L',-q['bal']*.7)
    P.tete(q['tour'],q['pen'],q['hoche'])
