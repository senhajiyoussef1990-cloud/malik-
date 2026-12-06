# Le Manipulateur, version anime : test 2, images-clés (Animagine XL 4.0 + IP-Adapter) puis animation (Wan 2.2 TI2V-5B)
import subprocess, sys, os, time, base64, io, json
subprocess.run([sys.executable,'-m','pip','install','-q','-U','diffusers','transformers','accelerate','ftfy','imageio','imageio-ffmpeg'],check=True)
import torch
from PIL import Image
REFS=__REFS__
PLANS=__PLANS__
W='/kaggle/working'; os.makedirs(W+'/cles',exist_ok=True); os.makedirs(W+'/clips',exist_ok=True)
refs={k:Image.open(io.BytesIO(base64.b64decode(v))).convert('RGB') for k,v in REFS.items()}
from diffusers import StableDiffusionXLPipeline, AutoencoderKL, EulerAncestralDiscreteScheduler
from transformers import CLIPVisionModelWithProjection
t=time.time()
enc=CLIPVisionModelWithProjection.from_pretrained('h94/IP-Adapter',subfolder='models/image_encoder',torch_dtype=torch.float16)
vae=AutoencoderKL.from_pretrained('madebyollin/sdxl-vae-fp16-fix',torch_dtype=torch.float16)
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',vae=vae,image_encoder=enc,torch_dtype=torch.float16,use_safetensors=True).to('cuda')
pipe.scheduler=EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
pipe.load_ip_adapter('h94/IP-Adapter',subfolder='sdxl_models',weight_name='ip-adapter-plus_sdxl_vit-h.safetensors')
print('sdxl charge',round(time.time()-t),flush=True)
Q=', anime screencap, cel shading, clean lineart, cinematic lighting, masterpiece, high score, great score, absurdres'
NEG='lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry, chibi, 3d, speech bubble'
blanc=Image.new('RGB',(224,224),(128,128,128))
for p in PLANS:
    for s in range(2):
        t=time.time(); r=p.get('ref')
        pipe.set_ip_adapter_scale(p.get('ipa',0.45) if r else 0.0)
        im=pipe(p['image']+Q,negative_prompt=NEG,ip_adapter_image=refs[r] if r else blanc,width=768,height=1344,num_inference_steps=28,guidance_scale=5,
                generator=torch.Generator('cuda').manual_seed(2000+s)).images[0]
        im.save(f"{W}/cles/{p['id']}_{s}.png"); print('cle',p['id'],s,round(time.time()-t),flush=True)
del pipe; torch.cuda.empty_cache()
if not __ANIMER__: sys.exit()
from diffusers import WanImageToVideoPipeline
from diffusers.utils import export_to_video
t=time.time()
DT=torch.float16
vp=WanImageToVideoPipeline.from_pretrained('Wan-AI/Wan2.2-TI2V-5B-Diffusers',torch_dtype=DT)
vp.enable_model_cpu_offload()
print('wan charge',round(time.time()-t),flush=True)
NEGV='static, frozen, blurry, low quality, distorted face, deformed, extra limbs, text, watermark, 3d render, realistic photo'
for p in PLANS:
    if not p.get('animer'): continue
    im=Image.open(f"{W}/cles/{p['id']}_{p.get('choix',0)}.png").resize((__VW__,__VH__))
    t=time.time()
    fr=vp(image=im,prompt=p['mouvement']+', anime style, 2d animation, smooth motion',negative_prompt=NEGV,height=__VH__,width=__VW__,num_frames=__NF__,
          num_inference_steps=__ST__,guidance_scale=5.0,generator=torch.Generator('cpu').manual_seed(7)).frames[0]
    export_to_video(fr,f"{W}/clips/{p['id']}.mp4",fps=24); print('clip',p['id'],round(time.time()-t),flush=True)
