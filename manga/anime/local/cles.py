# Images-clés anime en local (Animagine XL 4.0 + DMD2 4 pas, CPU bf16). cles.py plans.json DOSSIER [n_graines]
import torch, time, sys, json, os
from diffusers import StableDiffusionXLPipeline, LCMScheduler
torch.set_num_threads(os.cpu_count())
PERSOS={
'RAYAN':'1boy, young man, tan skin, black hair, messy hair, swept bangs, amber eyes, scar on eyebrow, burgundy coat, red scarf',
'NADIA':'1girl, mature female, brown hair, hair bun, hazel eyes, light blue nurse uniform',
'INES':'1girl, little girl, brown hair, twintails, yellow hoodie',
'YANIS':'1boy, young man, dark skin, orange hair, messy hair, backwards baseball cap, green hoodie',
'VICTOR':'1boy, mature male, old man, white hair, slicked back hair, golden eyes, thin glasses, grey suit, dark red necktie',
'LEA':'1girl, young woman, long black hair, hair over one eye, purple eyes, red earring, black coat',
}
Q=', anime screencap, cel shading, clean lineart, cinematic lighting, masterpiece, high score, great score, absurdres'
plans=json.load(open(sys.argv[1])); D=sys.argv[2]; N=int(sys.argv[3]) if len(sys.argv)>3 else 3
os.makedirs(D,exist_ok=True)
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',torch_dtype=torch.bfloat16,use_safetensors=True)
pipe.load_lora_weights('tianweiy/DMD2',weight_name='dmd2_sdxl_4step_lora_fp16.safetensors'); pipe.fuse_lora()
pipe.scheduler=LCMScheduler.from_config(pipe.scheduler.config)
for p in plans:
    pr=p['image']
    for k,v in PERSOS.items(): pr=pr.replace('{'+k+'}',v)
    for s in range(N):
        out=f"{D}/{p['id']}_{s}.png"
        if os.path.exists(out): continue
        t=time.time()
        im=pipe(pr+Q,width=768,height=1344,num_inference_steps=4,guidance_scale=0,generator=torch.Generator().manual_seed(p.get('graine',100)+s)).images[0]
        im.save(out); print(p['id'],s,round(time.time()-t),flush=True)
