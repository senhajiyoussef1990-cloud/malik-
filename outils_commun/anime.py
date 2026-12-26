"""Anime un dessin de départ, ici même, sans service extérieur (Wan 2.2 5B + adaptateurs LongLive-Plug, licences Apache 2.0, sur processeur).
usage : /root/venvs/img/bin/python anime.py textes|bouge|decode <liste.json> <dossier> [noms…]
liste : [{"nom", "image", "prompt", "n" (4k+1 images à 24 i/s), "l", "h" (multiples de 32), "graine", "gris": noir et blanc strict}]
Trois étapes séparées pour tenir dans 15 Go ; tout ce qui est déjà calculé est gardé."""
import sys, os, json, time, gc, hashlib, numpy as np, torch, cv2
M = "/root/modeles/wanturbo"; T = torch.bfloat16; PAS = [1000 * 5 * s / (1 + 4 * s) for s in (1, .75, .5, .25)]
torch.set_num_threads(os.cpu_count()); torch.set_grad_enabled(False)
cle = lambda D, p: f"{D}/textes/{hashlib.md5(p.encode()).hexdigest()}.pt"

def lire_gguf(chemin):
    from gguf import GGUFReader; from gguf.quants import dequantize
    for t in GGUFReader(chemin).tensors:
        a = dequantize(t.data, t.tensor_type) if t.tensor_type.name not in ("F16", "F32", "BF16") else t.data
        x = torch.from_numpy(np.array(a)); yield t.name, (x.view(T) if t.tensor_type.name == "BF16" else x.to(T)), [int(k) for k in reversed(t.shape)]

def textes(L, D):
    """consignes lues par le modèle de texte, une couche en mémoire à la fois (11 Go sinon)"""
    os.makedirs(f"{D}/textes", exist_ok=True); reste = [p for p in dict.fromkeys(x["prompt"] for x in L) if not os.path.exists(cle(D, p))]
    if not reste: return
    from transformers import AutoTokenizer, UMT5Config, UMT5EncoderModel; from gguf import GGUFReader; from gguf.quants import dequantize
    t0 = time.time(); tok = AutoTokenizer.from_pretrained(f"{M}/texte"); G = {t.name: t for t in GGUFReader(f"{M}/texte/umt5_q8.gguf").tensors}
    with torch.device("meta"): enc = UMT5EncoderModel(UMT5Config.from_pretrained(f"{M}/texte")).eval()
    N = {"attn_q": "layer.0.SelfAttention.q", "attn_k": "layer.0.SelfAttention.k", "attn_v": "layer.0.SelfAttention.v", "attn_o": "layer.0.SelfAttention.o", "attn_rel_b": "layer.0.SelfAttention.relative_attention_bias",
         "attn_norm": "layer.0.layer_norm", "ffn_gate": "layer.1.DenseReluDense.wi_0", "ffn_up": "layer.1.DenseReluDense.wi_1", "ffn_down": "layer.1.DenseReluDense.wo", "ffn_norm": "layer.1.layer_norm"}
    def t(n, lignes=None):
        q = G[n]; d = q.data if lignes is None else q.data[lignes]; a = d if q.tensor_type.name in ("F16", "F32") else dequantize(d, q.tensor_type); return torch.from_numpy(np.array(a)).to(T)
    k = tok(reste, padding=True, max_length=512, truncation=True, add_special_tokens=True, return_tensors="pt"); u, inv = np.unique(k.input_ids.numpy(), return_inverse=True); x = t("token_embd.weight", u)[torch.from_numpy(inv.reshape(k.input_ids.shape))]
    def charge(i):
        def f(m, *_): m.load_state_dict({f"{q}.weight": t(f"enc.blk.{i}.{n}.weight") for n, q in N.items()}, strict=True, assign=True)
        return f
    def rend(m, *_): m.to("meta")
    for i, m in enumerate(enc.encoder.block): m.register_forward_pre_hook(charge(i)); m.register_forward_hook(rend)
    enc.encoder.final_layer_norm.load_state_dict({"weight": t("enc.output_norm.weight")}, assign=True); y = enc.encoder(inputs_embeds=x, attention_mask=k.attention_mask).last_hidden_state
    for p, e, m in zip(reste, y, k.attention_mask): n = int(m.sum()); torch.save(torch.cat([e[:n], e.new_zeros(512 - n, e.shape[1])])[None].to(T).clone(), cle(D, p))
    print("textes", len(reste), round(time.time() - t0), "s", flush=True)

def vae():
    from diffusers import AutoencoderKLWan
    v = AutoencoderKLWan.from_pretrained(f"{M}/vae", torch_dtype=T).eval(); c = v.config
    return v, torch.tensor(c.latents_mean).view(1, -1, 1, 1, 1), torch.tensor(c.latents_std).view(1, -1, 1, 1, 1)

def cadre(chemin, l, h, gris=False):
    a = cv2.imread(chemin); a = cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR) if gris else a; k = max(l / a.shape[1], h / a.shape[0]); a = cv2.resize(a, (max(l, round(a.shape[1] * k)), max(h, round(a.shape[0] * k))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    y, x = (a.shape[0] - h) // 2, (a.shape[1] - l) // 2; return a[y:y + h, x:x + l]

def modele():
    from diffusers import WanTransformer3DModel; from diffusers.loaders.single_file_utils import convert_wan_transformer_to_diffusers; from safetensors import safe_open
    t0 = time.time(); S = {n: x.reshape(f) for n, x, f in lire_gguf(f"{M}/base_q8.gguf")}; vus = 0
    for f, w in (("rapide.safetensors", 1.), ("guide.safetensors", .5)):
        with safe_open(f"{M}/{f}", "pt") as z:
            K = list(z.keys()); r = json.load(open(f"{M}/{f.replace('.safetensors', '.json')}")); e = w * r["lora_alpha"] / r["r"]
            for a in (k for k in K if "lora_A" in k):
                n = a.split("lora_A")[0].replace("base_model.model.", "").rstrip(".") + ".weight"; S[n] = (S[n].float() + e * (z.get_tensor(a.replace("lora_A", "lora_B")).float() @ z.get_tensor(a).float())).to(T); vus += 1
    S = convert_wan_transformer_to_diffusers(S); c = json.load(open(f"{M}/transformer_config.json"))
    with torch.device("meta"): tr = WanTransformer3DModel.from_config(c)
    r = tr.load_state_dict(S, strict=False, assign=True); print("modèle : adaptateurs", vus, "manquants", r.missing_keys[:5], "en trop", r.unexpected_keys[:5], round(time.time() - t0), "s", flush=True)
    tr.rope = type(tr.rope)(c["attention_head_dim"], c["patch_size"], c["rope_max_seq_len"])
    for m in tr.modules():                                                      # tables calculées, pas enregistrées dans le fichier
        for k, b in list(m._buffers.items()):
            if b is not None and b.is_meta: raise SystemExit(f"table manquante {k}")
    return tr.eval()

def bouge(L, D):
    A = [x for x in L if not os.path.exists(f"{D}/{x['nom']}.pt")]
    if not A: return
    v, m, s = vae(); Z = {}
    for x in A:
        a = torch.from_numpy(cadre(x["image"], x["l"], x["h"], x.get("gris"))[..., ::-1].copy()).float() / 127.5 - 1
        Z[x["nom"]] = (v.encode(a.permute(2, 0, 1)[None, :, None].to(T)).latent_dist.mode().float() - m) / s
    del v; gc.collect(); tr = modele()
    for x in A:
        l, h, F = x["l"], x["h"], (x["n"] - 1) // 4 + 1; g = torch.Generator().manual_seed(x.get("graine", 1)); E = torch.load(cle(D, x["prompt"]))
        bruit = lambda: torch.randn(1, 48, F, h // 16, l // 16, generator=g); par = (h // 32) * (l // 32); y = bruit(); print(x["nom"], F * par, "cases", flush=True)
        for i, t in enumerate(PAS):
            t0 = time.time(); y[:, :, :1] = Z[x["nom"]]; tt = torch.full((1, F * par), t); tt[:, :par] = 0
            net = y - tr(hidden_states=y.to(T), timestep=tt, encoder_hidden_states=E, return_dict=False)[0].float() * t / 1000
            y = net if i == len(PAS) - 1 else (1 - PAS[i + 1] / 1000) * net + PAS[i + 1] / 1000 * bruit(); print(f"  passe {i + 1}/{len(PAS)} {time.time() - t0:.0f} s", flush=True)
        y[:, :, :1] = Z[x["nom"]]; torch.save(y, f"{D}/{x['nom']}.pt")

def decode(L, D):
    B = [x for x in L if os.path.exists(f"{D}/{x['nom']}.pt") and not os.path.exists(f"{D}/{x['nom']}.mp4")]
    if not B: return
    v, m, s = vae()
    for x in B:
        t0 = time.time(); y = v.decode((torch.load(f"{D}/{x['nom']}.pt") * s + m).to(T), return_dict=False)[0].float()
        y = ((y[0].permute(1, 2, 3, 0).clamp(-1, 1) + 1) * 127.5).round().byte().numpy(); os.makedirs(f"{D}/{x['nom']}", exist_ok=True)
        for i, a in enumerate(y): cv2.imwrite(f"{D}/{x['nom']}/{i:03d}.png", a[..., ::-1])
        os.system(f"ffmpeg -y -v error -framerate 24 -i {D}/{x['nom']}/%03d.png -c:v libx264 -crf 14 -pix_fmt yuv420p {D}/{x['nom']}.mp4"); print("ok", x["nom"], y.shape, f"décodage {time.time() - t0:.0f} s", flush=True)

if __name__ == "__main__":
    L = json.load(open(sys.argv[2])); D = sys.argv[3]; os.makedirs(D, exist_ok=True)
    if sys.argv[4:]: L = [x for x in L if x["nom"] in sys.argv[4:]]
    {"textes": textes, "bouge": bouge, "decode": decode}[sys.argv[1]](L, D)
