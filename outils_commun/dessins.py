"""Génère de vrais dessins (poses, expressions, décors) sur cette machine, à partir des fiches du renard et du mouton.
Modèle : FLUX.2 [klein] 4B (licence Apache 2.0), dans /root/modeles/klein ; environnement /root/venvs/img.
usage : /root/venvs/img/bin/python dessins.py <liste.json> <dossier_sortie> [nom ...]
liste.json : [{"nom", "prompt", "refs": [chemins], "l": 832, "h": 1216, "graine": 1, "ref_h": 768}]
Deux temps pour tenir en mémoire : d'abord les textes (encodeur 8 Go, puis libéré), ensuite les images."""
import sys, os, json, gc, time, hashlib, torch
from PIL import Image
M = os.environ.get("KLEIN", "/root/modeles/klein"); torch.set_num_threads(os.cpu_count())
liste = json.load(open(sys.argv[1])); out = sys.argv[2]; seuls = sys.argv[3:]; os.makedirs(f"{out}/textes", exist_ok=True)
liste = [d for d in liste if (not seuls or d["nom"] in seuls) and not os.path.exists(f"{out}/{d['nom']}.png")]
cle = lambda p: f"{out}/textes/{hashlib.md5(p.encode()).hexdigest()}.pt"
from diffusers import Flux2KleinPipeline
manque = [p for p in dict.fromkeys(d["prompt"] for d in liste) if not os.path.exists(cle(p))]
if manque:
    t = time.time(); P = Flux2KleinPipeline.from_pretrained(M, transformer=None, vae=None, torch_dtype=torch.bfloat16)
    for p in manque:
        with torch.no_grad(): e = P.encode_prompt(prompt=p, device="cpu")
        torch.save(e[0], cle(p))
    del P; gc.collect(); print(f"textes : {len(manque)} en {time.time() - t:.0f} s", flush=True)
P = Flux2KleinPipeline.from_pretrained(M, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
def ref(f, h):
    a = Image.open(f).convert("RGB"); l = round(a.width * h / a.height / 16) * 16; return a.resize((l, h // 16 * 16), Image.LANCZOS)
for d in liste:
    t = time.time(); ims = [ref(f, d.get("ref_h", 768)) for f in d.get("refs", [])]
    with torch.no_grad():
        im = P(prompt_embeds=torch.load(cle(d["prompt"])), image=ims or None, width=d.get("l", 832), height=d.get("h", 1216), guidance_scale=1.0,
               num_inference_steps=d.get("pas", 4), generator=torch.Generator("cpu").manual_seed(d.get("graine", 1))).images[0]
    im.save(f"{out}/{d['nom']}.png"); print(f"ok {d['nom']} {time.time() - t:.0f} s", flush=True)
