import sys,glob,subprocess,numpy as np,torch,librosa,soundfile as sf; torch.set_num_threads(3)
from chatterbox.models.s3gen import S3Gen; from chatterbox.models.s3tokenizer import S3_SR; sys.path.insert(0,'.'); from meme_voix_ref import REF, son
SR=24000; S='/tmp/claude-0/s/045238460676/scratchpad/'; M=S3Gen(); M.load_state_dict(torch.load(glob.glob("/root/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt")[0],map_location="cpu",weights_only=True),strict=False); M.eval()
D=M.embed_ref(torch.from_numpy(np.concatenate([son(f"../Grok/episode_{f}.mp4",SR,a,d) for f,a,d in REF['narrateur']])[:240000]),SR,device="cpu"); rms=lambda x: float(np.sqrt((x**2).mean())+1e-9)
g=sf.read(S+'g6.wav',dtype='float32')[0]
def nous(a,b,t): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","../colis/voix/s04a.mp3","-af",f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={t}","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
def pose(z,x,t,n): x=x*n/rms(x[abs(x)>.02]); k=int(.02*SR); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); i=int(t*SR); z[i:i+len(x)]+=x[:len(z)-i]
for nom,t1,t2,fin in (('i',.75,.88,1),('j',.8,.85,1),('k',.78,.85,0),('l',.72,.82,0)):
    z=np.zeros(len(g),np.float32); n=.09; pose(z,nous(0,.86,t1),.3,n)
    if fin: pose(z,nous(1.0,2.0,t2),2.0,n); pose(z,g[int(3.8*SR):int(5.4*SR)].copy(),3.5,n)
    else: pose(z,nous(1.0,3.03,t2),2.0,n)
    with torch.inference_mode(): T,_=M.tokenizer(torch.from_numpy(librosa.resample(z,orig_sr=SR,target_sr=S3_SR))[None]); w,_=M.inference(speech_tokens=T,ref_dict=D)
    w=w.squeeze(0).numpy(); w=np.pad(w,(0,max(0,len(g)-len(w))))[:len(g)]; w*=.09/rms(w[abs(w)>.02]); sf.write(S+f'var/34_06_{nom}.wav',w*min(1,.98/abs(w).max()),SR); print(nom,flush=True)
