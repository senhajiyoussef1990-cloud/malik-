# Dessine les images des épisodes à partir des fiches. dessine.py 1 2 … (reprend où il s'est arrêté) [--moitie 0/2]
import torch,time,sys,json,re,os
from PIL import Image
from diffusers import StableDiffusionXLPipeline, StableDiffusionXLImg2ImgPipeline, LCMScheduler
from transformers import CLIPVisionModelWithProjection
P=json.load(open('persos.json')); dt=torch.bfloat16; torch.set_num_threads(os.cpu_count())
enc=CLIPVisionModelWithProjection.from_pretrained('h94/IP-Adapter',subfolder='models/image_encoder',torch_dtype=dt)
pipe=StableDiffusionXLPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0',image_encoder=enc,torch_dtype=dt,use_safetensors=True)
pipe.load_lora_weights('tianweiy/DMD2',weight_name='dmd2_sdxl_4step_lora_fp16.safetensors'); pipe.fuse_lora(); pipe.unload_lora_weights()
pipe.scheduler=LCMScheduler.from_config(pipe.scheduler.config); pipe.set_progress_bar_config(disable=True)
pipe.load_ip_adapter('h94/IP-Adapter',subfolder='sdxl_models',weight_name='ip-adapter-plus-face_sdxl_vit-h.safetensors')
colle=StableDiffusionXLImg2ImgPipeline(**pipe.components); colle.set_progress_bar_config(disable=True)
REF={k:Image.open(f'../fiches/officielles/{k}_portrait.png').convert('RGB').crop((0,0,768,768)) for k in P if os.path.exists(f'../fiches/officielles/{k}_portrait.png')}
def texte(*blocs):   # chaque bloc a droit à 77 mots-clés : rien n'est coupé
    E=[pipe.encode_prompt(b,device='cpu',num_images_per_prompt=1,do_classifier_free_guidance=False) for b in blocs]
    return torch.cat([e[0] for e in E],1),E[0][2]
Q='anime screencap, cel shading, vivid colors, high contrast, cinematic lighting, masterpiece, high score, absurdres'
def duo(j):   # plusieurs personnages : chacun dessiné seul selon sa fiche, puis réunis par une passe légère
    W,H=j['w'],j['h']; L=j['duo']; l=W//len(L); C=Image.new('RGB',(W,H)); f=64
    for i,(k,a) in enumerate(L):
        e,pool=texte(f"solo, {P[k]['desc']}, {a}",f"{j['decor']}, {Q}"); pipe.set_ip_adapter_scale(P[k]['fiche']); w=max(640,l)
        x=pipe(prompt_embeds=e,pooled_prompt_embeds=pool,ip_adapter_image=REF.get(k,REF['RAYAN']),width=w,height=H,num_inference_steps=4,guidance_scale=0,generator=torch.Generator().manual_seed(j['graine']+i)).images[0]
        c=(w-l)//2; b=f if i else 0; x=x.crop((max(0,c-b),0,c+l,H)); m=Image.linear_gradient('L').rotate(90).resize((max(1,2*b),H)) if b else None
        M=Image.new('L',x.size,255); b and M.paste(m.crop((0,0,b,H)),(0,0)); C.paste(x,(i*l-(x.width-l),0),M)
    e,pool=texte(j['action'],f"{j['decor']}, {Q}"); pipe.set_ip_adapter_scale(0.0)
    return colle(prompt_embeds=e,pooled_prompt_embeds=pool,ip_adapter_image=REF['RAYAN'],image=C,strength=j.get('force',.45),num_inference_steps=9,guidance_scale=0,generator=torch.Generator().manual_seed(j['graine'])).images[0]
def suivante():   # relit la liste avant chaque dessin : une image effacée ou modifiée repasse en premier, sans relancer le programme
    for n in sys.argv[1:]:
        ep=f'ep{int(n):02d}' if n.isdigit() else f'ep{n}'; D=f'../{ep}/images'; os.makedirs(D,exist_ok=True)
        for q in range(5):
            try: L=json.load(open(f'../{ep}/images.json')); break
            except ValueError: time.sleep(1)
        for j in L:
            if not os.path.exists(f"{D}/{j['cle']}.jpg"): return ep,D,j
while (s:=suivante()):
    ep,D,j=s; out=f"{D}/{j['cle']}.jpg"; t=time.time(); k=j['perso']
    if j.get('duo'): duo(j).save(out+'.tmp','JPEG',quality=94); os.replace(out+'.tmp',out); print(ep,j['cle'],'DUO',round(time.time()-t),flush=True); continue
    e,pool=texte((f"solo, {P[k]['desc']}, " if k else '')+j['action'],f"{j['decor']}, {Q}")
    pipe.set_ip_adapter_scale(P[k]['fiche'] if k else 0.0)
    im=pipe(prompt_embeds=e,pooled_prompt_embeds=pool,ip_adapter_image=REF.get(k,REF['RAYAN']),width=j['w'],height=j['h'],num_inference_steps=4,guidance_scale=0,generator=torch.Generator().manual_seed(j['graine'])).images[0]
    im.save(out+'.tmp','JPEG',quality=94); os.replace(out+'.tmp',out); print(ep,j['cle'],k,round(time.time()-t),flush=True)
print('TOUT DESSINE',flush=True)
