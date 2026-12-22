"""Bouches animées : pour chaque plan où le personnage à l'image parle, redessine le bas du visage bouche fermée / entrouverte / ouverte.
usage : bouches.py NN[:cle,cle] ... -> anime/epNN/bouches/cle_{f,m,o}.png (zone du visage, bords fondus) + bouches.json (position)"""
import sys, json, os, time; os.environ["HF_HUB_DISABLE_XET"] = "1"
import cv2, numpy as np, onnxruntime as ort, torch
from PIL import Image, ImageDraw, ImageFilter
from huggingface_hub import hf_hub_download
S = ort.InferenceSession(hf_hub_download('deepghs/anime_face_detection', 'face_detect_v1.1_s/model.onnx'), providers=['CPUExecutionProvider'])
def visages(im, seuil=.35):
    k = 640 / max(im.size); w, h = [max(32, round(v * k / 32) * 32) for v in im.size]; a = np.asarray(im.resize((w, h)), np.float32).transpose(2, 0, 1)[None] / 255
    o = S.run(None, {S.get_inputs()[0].name: a})[0][0].T; o = o[o[:, 4] > seuil]; o = o[np.argsort(-o[:, 4])]; R = []
    for x, y, bw, bh, s in o[:, :5]:
        b = [(x - bw / 2) * im.width / w, (y - bh / 2) * im.height / h, (x + bw / 2) * im.width / w, (y + bh / 2) * im.height / h]
        if all(max(0, min(b[2], r[2]) - max(b[0], r[0])) * max(0, min(b[3], r[3]) - max(b[1], r[1])) < .3 * (b[2] - b[0]) * (b[3] - b[1]) for r in R): R.append(b)
    return R
def parlants(ep):   # images où l'on voit celui qui parle : [cle, perso, rang du visage ou None]
    J = {j['cle']: j for j in json.load(open(f'../{ep}/images.json'))}; L = []
    for p in json.load(open(f'../../le_manipulateur/{ep}/script.json'))['plans']:
        v = p.get('voix')
        if not v or v.get('off') or p['plan'] == 'planche': continue
        for c in (p['id'], p['id'] + '_2', p['id'] + '_3'):
            j = J.get(c)
            if not j: continue
            if j.get('duo'): r = [d[0] for d in j['duo']]; v['perso'] in r and L.append((c, v['perso'], (r.index(v['perso']) + .5) / len(r), j))
            elif j['perso'] == v['perso']: L.append((c, v['perso'], None, j))
    return L
if __name__ == '__main__':
    from diffusers import StableDiffusionXLInpaintPipeline, LCMScheduler
    dt = torch.bfloat16; torch.set_num_threads(os.cpu_count()); P = json.load(open('persos.json'))
    pipe = StableDiffusionXLInpaintPipeline.from_pretrained('cagliostrolab/animagine-xl-4.0', torch_dtype=dt, use_safetensors=True)
    pipe.load_lora_weights('tianweiy/DMD2', weight_name='dmd2_sdxl_4step_lora_fp16.safetensors'); pipe.fuse_lora(); pipe.unload_lora_weights()
    pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config); pipe.set_progress_bar_config(disable=True); C = {}
    def enc(t):
        if t not in C: C[t] = pipe.encode_prompt(t, device='cpu', num_images_per_prompt=1, do_classifier_free_guidance=False)
        return C[t]
    ETATS = {'f': 'closed mouth, neutral mouth, thin line mouth', 'm': 'slightly open mouth, small mouth, talking', 'o': 'wide open mouth, talking loudly, teeth, tongue'}
    OPT = json.load(open('bouches_opt.json'))   # 'ep:cle' -> 'z' (part du dessin), 'nu' (part d'un menton uni), 'non' (pas de bouche animée)
    for a in sys.argv[1:]:
        n, _, choix = a.partition(':'); ep = f'ep{int(n):02d}'; D = f'../{ep}/bouches'; os.makedirs(D, exist_ok=True); F = f'{D}/bouches.json'; B = json.load(open(F)) if os.path.exists(F) else {}
        for cle, k, rang, j in parlants(ep):
            if choix and cle not in choix.split(',') or cle in B: continue
            if OPT.get(f'{ep}:{cle}') == 'non': B[cle] = None; continue
            t = time.time(); im = Image.open(f'../{ep}/images/{cle}.jpg').convert('RGB'); V = visages(im)
            if rang is not None: V = sorted(V, key=lambda b: abs((b[0] + b[2]) / 2 / im.width - rang))
            if not V: print(ep, cle, k, 'AUCUN VISAGE', flush=True); B[cle] = None; continue
            x0, y0, x1, y1 = V[0]; cote = int(max(x1 - x0, y1 - y0) * 1.5); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + .1 * (y1 - y0); X, Y = int(cx - cote / 2), int(cy - cote / 2)
            z = im.crop((X, Y, X + cote, Y + cote)).resize((640, 640), Image.LANCZOS); e = 640 / cote; w, h = (x1 - x0) * e, (y1 - y0) * e; u, v = (x0 - X) * e, (y0 - Y) * e
            crie = any(q in str(j['action']) + str(j.get('duo', '')) for q in ('open mouth', 'shout', 'laugh', 'yell', 'grin', 'scream')); haut = .54 if crie else .66
            boite = (u + .2 * w, v + haut * h, u + .8 * w, v + .98 * h); m = Image.new('L', (640, 640)); ImageDraw.Draw(m).ellipse(boite, fill=255)
            flou = m.filter(ImageFilter.GaussianBlur(9)); large = m.filter(ImageFilter.MaxFilter(17))
            # pour refermer la bouche, on part d'un menton de peau unie
            petit = Image.new('L', z.size); ImageDraw.Draw(petit).ellipse((u + (.24 if crie else .27) * w, v + (haut + .03) * h, u + (.76 if crie else .73) * w, v + (.88 if crie else .94) * h), fill=255)
            nu = Image.fromarray(cv2.GaussianBlur(cv2.inpaint(np.asarray(z), np.asarray(petit), 9, cv2.INPAINT_TELEA), (0, 0), 3)); nu = Image.composite(nu, z, petit)
            mode = OPT.get(f'{ep}:{cle}', 'nu' if crie else 'z')
            for s, d in ETATS.items():
                if s == ('o' if crie else 'f'): continue   # position déjà donnée par le dessin d'origine
                E = enc(f"solo, {P[k]['desc']}, close-up, portrait, {d}, anime screencap, cel shading, masterpiece, absurdres")
                r = pipe(prompt_embeds=E[0], pooled_prompt_embeds=E[2], image=nu if mode == 'nu' else z, mask_image=large, width=640, height=640, strength=.9 if s == 'o' and mode == 'nu' else .8, num_inference_steps=5, guidance_scale=0, generator=torch.Generator().manual_seed(7)).images[0]
                r = r.filter(ImageFilter.UnsharpMask(2, 60, 2)).convert('RGBA'); r.putalpha(flou); r.save(f'{D}/{cle}_{s}.png')
            B[cle] = [X / im.width, Y / im.height, cote / im.width, cote / im.height, 'o' if crie else 'f']; json.dump(B, open(F, 'w')); print(ep, cle, k, round(time.time() - t), 's', flush=True)
        json.dump(B, open(F, 'w'))
    print('BOUCHES OK')
