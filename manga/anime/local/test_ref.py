# Test : la fiche (IP-Adapter) garde-t-elle le même personnage ?
import sys,time,json,re,torch
sys.argv=['x','/dev/null','x']
from PIL import Image
from diffusers import StableDiffusionXLPipeline, LCMScheduler
from transformers import CLIPVisionModelWithProjection
src=open('cles.py').read(); exec(re.search(r'PERSOS=\{.*?\n\}',src,re.S).group(0)); 
torch.set_num_threads(4); dt=torch.bfloat16
enc=CLIPVisionModelWithProjection.from_pretrained('h94/IP-Adapter',subfolder='models/image_encoder',torch_dtype=dt)
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',image_encoder=enc,torch_dtype=dt,use_safetensors=True)
pipe.load_lora_weights('tianweiy/DMD2',weight_name='dmd2_sdxl_4step_lora_fp16.safetensors'); pipe.fuse_lora(); pipe.unload_lora_weights()
pipe.scheduler=LCMScheduler.from_config(pipe.scheduler.config)
pipe.load_ip_adapter('h94/IP-Adapter',subfolder='sdxl_models',weight_name='ip-adapter-plus-face_sdxl_vit-h.safetensors')
S=[('RAYAN','close-up, crying, tears, sad, kitchen at night'),('YANIS','laughing, open mouth, street, day, upper body'),('VICTOR','talking, sly smile, holding microphone, stage, dark hall, upper body')]
for k,a in S:
    ref=Image.open(f'../fiches/officielles/{k}_portrait.png').convert('RGB').crop((0,0,768,768))
    for sc in (0.0,0.35,0.6):
        t=time.time(); pipe.set_ip_adapter_scale(sc)
        pipe(f'solo, {PERSOS[k]}, {a}, anime screencap, cel shading',ip_adapter_image=ref,width=768,height=1344,num_inference_steps=4,guidance_scale=0,generator=torch.Generator().manual_seed(11)).images[0].save(f'../fiches/candidats_ref/{k}_{int(sc*100):02d}.png')
        print(k,sc,round(time.time()-t),flush=True)
