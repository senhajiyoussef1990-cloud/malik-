# Dessine les images des épisodes à partir des fiches. dessine.py 1 2 … (reprend où il s'est arrêté) [--moitie 0/2]
import torch,time,sys,json,re,os
from PIL import Image
from diffusers import StableDiffusionXLPipeline, LCMScheduler
from transformers import CLIPVisionModelWithProjection
P=json.load(open('persos.json')); dt=torch.bfloat16; torch.set_num_threads(os.cpu_count())
enc=CLIPVisionModelWithProjection.from_pretrained('h94/IP-Adapter',subfolder='models/image_encoder',torch_dtype=dt)
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',image_encoder=enc,torch_dtype=dt,use_safetensors=True)
pipe.load_lora_weights('tianweiy/DMD2',weight_name='dmd2_sdxl_4step_lora_fp16.safetensors'); pipe.fuse_lora(); pipe.unload_lora_weights()
pipe.scheduler=LCMScheduler.from_config(pipe.scheduler.config); pipe.set_progress_bar_config(disable=True)
pipe.load_ip_adapter('h94/IP-Adapter',subfolder='sdxl_models',weight_name='ip-adapter-plus-face_sdxl_vit-h.safetensors')
REF={k:Image.open(f'../fiches/officielles/{k}_portrait.png').convert('RGB').crop((0,0,768,768)) for k in P}
def texte(*blocs):   # chaque bloc a droit à 77 mots-clés : rien n'est coupé
    E=[pipe.encode_prompt(b,device='cpu',num_images_per_prompt=1,do_classifier_free_guidance=False) for b in blocs]
    return torch.cat([e[0] for e in E],1),E[0][2]
Q='anime screencap, cel shading, vivid colors, high contrast, cinematic lighting, masterpiece, high score, absurdres'
for n in sys.argv[1:]:
    ep=f'ep{int(n):02d}'; D=f'../{ep}/images'; os.makedirs(D,exist_ok=True)
    for j in json.load(open(f'../{ep}/images.json')):
        out=f"{D}/{j['cle']}.jpg"
        if os.path.exists(out): continue
        t=time.time(); k=j['perso']
        e,pool=texte((f"solo, {P[k]['desc']}, " if k else '')+j['action'],f"{j['decor']}, {Q}")
        pipe.set_ip_adapter_scale(P[k]['fiche'] if k else 0.0)
        im=pipe(prompt_embeds=e,pooled_prompt_embeds=pool,ip_adapter_image=REF[k or 'RAYAN'],width=j['w'],height=j['h'],num_inference_steps=4,guidance_scale=0,generator=torch.Generator().manual_seed(j['graine'])).images[0]
        im.save(out+'.tmp','JPEG',quality=94); os.replace(out+'.tmp',out); print(ep,j['cle'],k,round(time.time()-t),flush=True)
print('TOUT DESSINE',flush=True)
