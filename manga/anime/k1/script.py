# Le Manipulateur, version anime : test 1, fiches personnages (Animagine XL 4.0)
import subprocess, sys, os, time
subprocess.run([sys.executable,'-m','pip','install','-q','-U','diffusers','transformers','accelerate'],check=True)
import torch
from diffusers import StableDiffusionXLPipeline, AutoencoderKL, EulerAncestralDiscreteScheduler
t=time.time()
vae=AutoencoderKL.from_pretrained('madebyollin/sdxl-vae-fp16-fix',torch_dtype=torch.float16)
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',vae=vae,torch_dtype=torch.float16,use_safetensors=True).to('cuda')
pipe.scheduler=EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
print('charge',time.time()-t,flush=True)
Q=', anime screencap, cel shading, clean lineart, masterpiece, high score, great score, absurdres'
NEG='lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry, chibi, 3d'
P={
'RAYAN':'1boy, solo, young man, 19 years old, tan skin, black hair, messy hair, swept bangs, amber eyes, scar on eyebrow, burgundy coat, red scarf, serious expression, upper body, looking at viewer, simple background, grey background',
'NADIA':'1girl, solo, mature female, 44 years old, brown hair, hair bun, hazel eyes, tired eyes, light blue nurse uniform, gentle smile, upper body, looking at viewer, simple background, grey background',
'YANIS':'1boy, solo, young man, 19 years old, dark skin, orange hair, messy hair, backwards cap, green hoodie, grin, upper body, looking at viewer, simple background, grey background',
'VICTOR':'1boy, solo, mature male, 47 years old, white hair, slicked back hair, golden eyes, thin glasses, grey suit, dark red necktie, calm smile, upper body, looking at viewer, simple background, grey background',
}
os.makedirs('/kaggle/working/fiches',exist_ok=True)
for n,p in P.items():
    for s in range(4):
        t=time.time()
        im=pipe(p+Q,negative_prompt=NEG,width=832,height=1216,num_inference_steps=28,guidance_scale=5,generator=torch.Generator('cuda').manual_seed(1000+s)).images[0]
        im.save(f'/kaggle/working/fiches/{n}_{s}.png'); print(n,s,round(time.time()-t,1),flush=True)
