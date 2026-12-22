import torch, time, sys
from diffusers import StableDiffusionXLPipeline, LCMScheduler
torch.set_num_threads(4)
t=time.time()
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',torch_dtype=torch.bfloat16,use_safetensors=True)
pipe.load_lora_weights('tianweiy/DMD2',weight_name='dmd2_sdxl_4step_lora_fp16.safetensors'); pipe.fuse_lora()
pipe.scheduler=LCMScheduler.from_config(pipe.scheduler.config)
print('charge',round(time.time()-t),flush=True)
P='1boy, solo, young man, tan skin, black hair, messy hair, swept bangs, amber eyes, scar on eyebrow, burgundy coat, red scarf, serious expression, upper body, rooftop, night city, anime screencap, cel shading, masterpiece, high score, great score, absurdres'
for s in range(2):
    t=time.time()
    im=pipe(P,negative_prompt='',width=768,height=1344,num_inference_steps=4,guidance_scale=0,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f'{sys.argv[1]}/rayan_{s}.png'); print('image',s,round(time.time()-t),flush=True)
