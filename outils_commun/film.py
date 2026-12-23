"""Mouvement dessiné image par image à partir d'un dessin clé (modèle libre FastWan2.2-TI2V-5B, Apache 2.0, sur processeur).
usage : /root/venvs/img/bin/python film.py <liste.json> <dossier> [noms…]
liste : [{"nom", "image", "fin" (facultatif : dessin d'arrivée), "prompt", "n" (4k+1 images à 24 i/s), "l", "h" (multiples de 32), "graine"}]
Avec "source" (dossier d'images 000.png…) et "pas" (1 = redessin léger, 2 = plus libre), le mouvement suit une animation existante, qui est redessinée.
Étapes séparées (texte, image, mouvement, décodage) pour tenir dans 15 Go ; tout ce qui est déjà calculé est repris."""
import sys, os, json, time, gc, hashlib, numpy as np, torch, cv2
M = "/root/modeles/fastwan"; T = torch.bfloat16; PAS = (1000, 757, 522)
torch.set_num_threads(os.cpu_count()); torch.set_grad_enabled(False)

def textes(L, D):
    os.makedirs(f"{D}/textes", exist_ok=True); f = lambda p: f"{D}/textes/{hashlib.md5(p.encode()).hexdigest()}.pt"
    reste = [p for p in {x["prompt"] for x in L} if not os.path.exists(f(p))]
    if reste:
        from transformers import AutoTokenizer, UMT5EncoderModel
        t0 = time.time(); tok = AutoTokenizer.from_pretrained(f"{M}/tokenizer"); enc = UMT5EncoderModel.from_pretrained(f"{M}/text_encoder", dtype=T).eval()
        for p in reste:
            k = tok(p, padding="max_length", max_length=512, truncation=True, add_special_tokens=True, return_attention_mask=True, return_tensors="pt"); n = int(k.attention_mask.sum())
            e = enc(k.input_ids[:, :n], k.attention_mask[:, :n]).last_hidden_state[0]; torch.save(torch.cat([e, e.new_zeros(512 - n, e.shape[1])])[None].to(T).clone(), f(p))
        del enc; gc.collect(); print("textes", round(time.time() - t0), "s", flush=True)
    return f

def vae():
    from diffusers import AutoencoderKLWan
    v = AutoencoderKLWan.from_pretrained(f"{M}/vae", torch_dtype=T).eval(); c = v.config
    return v, torch.tensor(c.latents_mean).view(1, -1, 1, 1, 1), torch.tensor(c.latents_std).view(1, -1, 1, 1, 1)

def latent(v, m, s, chemin, l, h, n=1):
    a = cv2.resize(cv2.imread(chemin), (l, h), interpolation=cv2.INTER_AREA)[..., ::-1].copy()
    x = (torch.from_numpy(a).float() / 127.5 - 1).permute(2, 0, 1)[None, :, None].repeat(1, 1, n, 1, 1)
    return ((v.encode(x.to(T)).latent_dist.mode().float() - m) / s)

def latent_film(v, m, s, dossier, l, h, n):
    a = np.stack([cv2.resize(cv2.imread(f"{dossier}/{i:03d}.png"), (l, h), interpolation=cv2.INTER_AREA)[..., ::-1] for i in range(n)])
    return (v.encode((torch.from_numpy(a.copy()).float() / 127.5 - 1).permute(3, 0, 1, 2)[None].to(T)).latent_dist.mode().float() - m) / s

def mouvement(tr, x, E, z0, z1, src=None):
    """3 passes ; la première tranche (dessin de départ) et, si demandé, la dernière (dessin d'arrivée) restent fixes"""
    l, h, n = x["l"], x["h"], x["n"]; F = (n - 1) // 4 + 1; g = torch.Generator().manual_seed(x.get("graine", 1))
    bruit = lambda: torch.randn(1, 48, F, h // 16, l // 16, generator=g)
    fixe = torch.zeros(1, 1, F, 1, 1); c = torch.zeros(1, 48, F, h // 16, l // 16); fixe[:, :, 0] = 1; c[:, :, :1] = z0
    if z1 is not None: fixe[:, :, -1] = 1; c[:, :, -1:] = z1
    par = (h // 32) * (l // 32); y = bruit(); P = PAS if src is None else PAS[3 - x.get("pas", 1):]
    if src is not None: y = (1 - P[0] / 1000) * src + P[0] / 1000 * y
    for i, t in enumerate(P):
        t0 = time.time(); y = y * (1 - fixe) + c * fixe; tt = (t * (1 - fixe[0, 0, :, 0, 0])).repeat_interleave(par)[None]
        v = tr(hidden_states=y.to(T), timestep=tt, encoder_hidden_states=E, return_dict=False)[0].float(); net = y - v * t / 1000
        y = net if i == len(P) - 1 else (1 - P[i + 1] / 1000) * net + P[i + 1] / 1000 * bruit()
        print(f"  passe {i + 1}/{len(P)} {time.time() - t0:.0f} s", flush=True)
    return y * (1 - fixe) + c * fixe

if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); D = sys.argv[2]; os.makedirs(D, exist_ok=True)
    if sys.argv[3:]: L = [x for x in L if x["nom"] in sys.argv[3:]]
    f = textes(L, D); A = [x for x in L if not os.path.exists(f"{D}/{x['nom']}.pt")]
    if A:
        v, m, s = vae(); Z = {}
        for x in A:
            if x.get("source"):
                t0 = time.time(); w = latent_film(v, m, s, x["source"], x["l"], x["h"], x["n"]); Z[x["nom"]] = (w[:, :, :1], w[:, :, -1:] if x.get("ferme") else None, w); print("lecture", x["nom"], round(time.time() - t0), "s", flush=True); continue
            z0 = latent(v, m, s, x["image"], x["l"], x["h"]); z1 = latent(v, m, s, x["fin"], x["l"], x["h"], 9)[:, :, -1:] if x.get("fin") else None; Z[x["nom"]] = (z0, z1)
        del v; gc.collect(); from diffusers import WanTransformer3DModel
        t0 = time.time(); tr = WanTransformer3DModel.from_pretrained(f"{M}/transformer", torch_dtype=T, low_cpu_mem_usage=True).eval(); print("modèle", round(time.time() - t0), "s", flush=True)
        for x in A: print(x["nom"], flush=True); torch.save(mouvement(tr, x, torch.load(f(x["prompt"])), *Z[x["nom"]]), f"{D}/{x['nom']}.pt")
        del tr; gc.collect()
    B = [x for x in L if not os.path.exists(f"{D}/{x['nom']}.mp4")]
    if B:
        v, m, s = vae()
        for x in B:
            t0 = time.time(); y = v.decode((torch.load(f"{D}/{x['nom']}.pt") * s + m).to(T), return_dict=False)[0].float()
            y = ((y[0].permute(1, 2, 3, 0).clamp(-1, 1) + 1) * 127.5).round().byte().numpy(); os.makedirs(f"{D}/{x['nom']}", exist_ok=True)
            for i, a in enumerate(y): cv2.imwrite(f"{D}/{x['nom']}/{i:03d}.png", a[..., ::-1])
            os.system(f"ffmpeg -y -v error -framerate 24 -i {D}/{x['nom']}/%03d.png -c:v libx264 -crf 14 -pix_fmt yuv420p {D}/{x['nom']}.mp4"); print("ok", x["nom"], y.shape, f"décodage {time.time() - t0:.0f} s", flush=True)
