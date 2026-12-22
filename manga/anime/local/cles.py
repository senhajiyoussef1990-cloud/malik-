# Images-clés anime en local (Animagine XL 4.0 + DMD2 4 pas, CPU bf16). cles.py plans.json DOSSIER [n_graines]
import torch, time, sys, json, os
from diffusers import StableDiffusionXLPipeline, LCMScheduler
torch.set_num_threads(os.cpu_count())
PERSOS={
"RAYAN": "1boy, young man, 19 years old, tan skin, black hair, messy hair, swept bangs, amber eyes, small scar on left eyebrow, burgundy coat, red scarf, black t-shirt, dark jeans",
"NADIA": "1girl, mature female, 44 years old, tan skin, brown hair, hair bun, hazel eyes, tired eyes, light blue nurse scrubs",
"INES": "1girl, little girl, 12 years old, tan skin, brown hair, twintails, brown eyes, yellow hoodie, jeans",
"YANIS": "1boy, young man, 19 years old, light brown skin, orange hair, messy hair, plain black backwards hat, hair tuft through hat, brown eyes, green hoodie, grey sweatpants",
"VICTOR": "1boy, mature male, 47 years old, pale skin, white hair, slicked back hair, golden eyes, thin rectangular glasses, clean-shaven, grey suit, dark red necktie, white shirt",
"LEA": "1girl, young woman, 22 years old, pale skin, long black hair, hair over one eye, purple eyes, single red earring, black leather jacket, black turtleneck",
"FERRAND": "1boy, mature male, 50 years old, tan skin, black hair, slicked back hair, grey eyes, short black beard, square jaw, black suit, black necktie",
"SYLVIE": "1girl, mature female, 40 years old, fair skin, blonde hair, bob cut, blue eyes, pink blouse",
"DURAND": "1girl, mature female, 45 years old, fair skin, red hair, bob cut, green eyes, beige business suit"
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
