"""Anime un dessin de départ, ici même, sans service extérieur (Wan 2.2 5B + adaptateurs LongLive-Plug, licences Apache 2.0, sur processeur).
usage : /root/venvs/img/bin/python anime.py textes|bouge|apercu|decode <liste.json> <dossier> [noms…]
liste : [{"nom", "image", "prompt", "n" (4k+1 images à 24 i/s), "l", "h" (multiples de 32), "graine", "gris": noir et blanc strict}]
Trois étapes séparées pour tenir dans 15 Go ; tout ce qui est déjà calculé est gardé."""
import sys, os, json, time, gc, hashlib, resource, numpy as np, torch, cv2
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
    from diffusers import AutoencoderKLWan; import diffusers.models.autoencoders.autoencoder_kl_wan as W; CL = torch.channels_last_3d
    def conv(self, x, cache_x=None):                                            # même calcul, moins de copies en mémoire
        p = self._padding; t = p[4]
        if cache_x is not None and t > 0: x = torch.cat([cache_x, x], 2); t -= cache_x.shape[2]
        return torch.nn.functional.conv3d((torch.nn.functional.pad(x, (0, 0, 0, 0, t, 0)) if t > 0 else x).contiguous(memory_format=CL), self.weight, self.bias, self.stride, (0, p[2], p[0]), self.dilation, self.groups)
    W.WanCausalConv3d.forward = conv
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

def leger(tr):
    """même calcul, sans recopier les réglages de temps pour chaque case : il n'y en a que deux, l'image de départ (déjà nette) et les autres. Près de 3 Go de moins et plus rapide."""
    ce = tr.condition_embedder; vieux = ce.forward; P = {}
    def embed(t, e, ei=None, timestep_seq_len=None):
        P["n"] = timestep_seq_len; P["p"] = int((t == t[0]).sum()) if t[0] != t[-1] else timestep_seq_len; te, tp, e, ei = vieux(torch.stack([t[0], t[-1]]), e, ei, timestep_seq_len=2)
        return torch.cat([te[:, :1].expand(-1, P["p"], -1), te[:, 1:].expand(-1, P["n"] - P["p"], -1)], 1), tp, e, ei
    ce.forward = embed
    def bloc(self, h, e, temb, rot):
        m = (self.scale_shift_table.unsqueeze(0) + temb.float())[0]; p = P["p"]                                    # 2 réglages x 6 x largeur
        def regle(x, a, b): x[:, :p].mul_(1 + m[0, b]).add_(m[0, a]); x[:, p:].mul_(1 + m[1, b]).add_(m[1, a]); return x.type_as(h)
        def ajoute(h, y, g): y = y.float(); y[:, :p].mul_(m[0, g]); y[:, p:].mul_(m[1, g]); return y.add_(h).type_as(h)
        h = ajoute(h, self.attn1(regle(self.norm1(h.float()), 0, 1), None, None, rot), 2); h = h + self.attn2(self.norm2(h.float()).type_as(h), e, None, None)
        x = regle(self.norm3(h.float()), 3, 4); return ajoute(h, torch.cat([self.ffn(c) for c in x.split(4096, 1)], 1), 5)
    for b in tr.blocks: b.forward = bloc.__get__(b)
    return tr

def verifie(tr, D):
    """le calcul allégé doit redonner le calcul d'origine (petite image)"""
    g = torch.Generator().manual_seed(0); y = torch.randn(1, 48, 4, 16, 12, generator=g).to(T); tt = torch.full((1, 4 * 48), 833.3); tt[:, :48] = 0; e = torch.load(f"{D}/textes/" + sorted(os.listdir(f"{D}/textes"))[0])
    f = lambda: tr(hidden_states=y, timestep=tt, encoder_hidden_states=e, return_dict=False)[0].float()
    t0 = time.time(); a = f(); t1 = time.time(); leger(tr); b = f(); print(f"vérification : écart {float((a - b).abs().mean() / a.abs().mean()):.2%}, {t1 - t0:.1f} s puis {time.time() - t1:.1f} s", flush=True)

def bouge(L, D):
    A = [x for x in L if not os.path.exists(f"{D}/{x['nom']}.pt")]
    if not A: return
    v, m, s = vae(); Z = {}
    for x in A:
        a = torch.from_numpy(cadre(x["image"], x["l"], x["h"], x.get("gris"))[..., ::-1].copy()).float() / 127.5 - 1
        Z[x["nom"]] = (v.encode(a.permute(2, 0, 1)[None, :, None].to(T)).latent_dist.mode().float() - m) / s
    del v; gc.collect(); tr = modele(); verifie(tr, D) if os.environ.get("VERIF") else leger(tr)
    for x in A:
        l, h, F = x["l"], x["h"], (x["n"] - 1) // 4 + 1; g = torch.Generator().manual_seed(x.get("graine", 1)); E = torch.load(cle(D, x["prompt"]))
        bruit = lambda: torch.randn(1, 48, F, h // 16, l // 16, generator=g); par = (h // 32) * (l // 32); y = bruit(); print(x["nom"], F * par, "cases", flush=True)
        for i, t in enumerate(PAS):
            t0 = time.time(); y[:, :, :1] = Z[x["nom"]]; tt = torch.full((1, F * par), t); tt[:, :par] = 0
            net = y - tr(hidden_states=y.to(T), timestep=tt, encoder_hidden_states=E, return_dict=False)[0].float() * t / 1000
            y = net if i == len(PAS) - 1 else (1 - PAS[i + 1] / 1000) * net + PAS[i + 1] / 1000 * bruit(); print(f"  passe {i + 1}/{len(PAS)} {time.time() - t0:.0f} s, mémoire {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} Go", flush=True)
        y[:, :, :1] = Z[x["nom"]]; torch.save(y, f"{D}/{x['nom']}.pt")

def petit(y):
    """images approchées, une case de 16 pixels par point, une image sur quatre : couleurs déduites directement du calcul (coefficients appris sur nos premiers essais)"""
    W = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "apercu_rgb.npy")); return (y[0].float().permute(1, 2, 3, 0).numpy() @ W[:-1] + W[-1]).clip(0, 255)

def zone(y):
    """partie de l'image qui bouge, en cases de 16 pixels : (haut, bas, gauche, droite), marge comprise. Seuil fin d'abord, plus large si presque toute l'image frémit."""
    a = petit(y)[1:]; d = np.abs(a - np.median(a[:2], 0)).max(3); d = cv2.blur(d.max(0), (3, 3)); h, l = d.shape; g = 4; pair = lambda a, b, n: (max(0, int(a) - g) // 2 * 2, min(n, (int(b) + 2 + g) // 2 * 2)); z = (0, h, 0, l)
    for s in (17, 21, 26, 32, 38):
        m = d > max(s, np.percentile(d, 10) * 1.6); li, co = np.flatnonzero(m.sum(1) >= 2), np.flatnonzero(m.sum(0) >= 2)
        if len(li) and len(co): z = (*pair(li[0], li[-1], h), *pair(co[0], co[-1], l))
        if (z[1] - z[0]) * (z[3] - z[2]) < .5 * h * l: break
    return z

def apercu(L, D):
    """petit film flou mais immédiat (une image sur quatre) : sert à juger le geste avant le long décodage."""
    for x in L:
        if os.path.exists(f"{D}/{x['nom']}.pt"):
            y = torch.load(f"{D}/{x['nom']}.pt"); a = petit(y).astype(np.uint8); z = zone(y); V = [cv2.resize(i, None, fx=8, fy=8, interpolation=cv2.INTER_CUBIC) for i in a]
            for i in V: cv2.rectangle(i, (z[2] * 8, z[0] * 8), (z[3] * 8 - 1, z[1] * 8 - 1), (0, 200, 0), 1)
            V += [V[0] * 0] * (-len(V) % 7); cv2.imwrite(f"{D}/{x['nom']}_apercu.png", np.vstack([np.hstack(V[k:k + 7]) for k in range(0, len(V), 7)])); print(x["nom"], "zone", z, f"{(z[1] - z[0]) * (z[3] - z[2]) / a.shape[1] / a.shape[2]:.0%} de l'image", flush=True)

def decode(L, D):
    """seule la zone qui bouge est décodée, puis reposée sur le dessin de départ : deux fois moins de calcul et un décor parfaitement fixe"""
    B = [x for x in L if os.path.exists(f"{D}/{x['nom']}.pt") and not os.path.exists(f"{D}/{x['nom']}.mp4")]
    if not B: return
    v, m, s = vae(); Z = [None]
    v.decoder.mid_block.register_forward_hook(lambda q, i, o: o[..., Z[0][0]:Z[0][1], Z[0][2]:Z[0][3]].clone())        # le milieu du décodeur voit toute l'image, la suite seulement la zone
    for x in B:
        t0 = time.time(); y = torch.load(f"{D}/{x['nom']}.pt"); fond = cadre(x["image"], x["l"], x["h"], x.get("gris")).astype(np.float32); z = Z[0] = (0, y.shape[3], 0, y.shape[4]) if x.get("entier") else tuple(x["zone"]) if x.get("zone") else zone(y)
        y = v.decode((y * s + m).to(T), return_dict=False)[0].float(); y = ((y[0].permute(1, 2, 3, 0).clamp(-1, 1) + 1) * 127.5).numpy()[..., ::-1]; os.makedirs(f"{D}/{x['nom']}", exist_ok=True); h, b, g, d = (k * 16 for k in z)
        M = np.ones((b - h, d - g), np.float32); R = 28                                                              # bord fondu, sauf contre le bord de l'image
        for k in range(R):
            f = (k + .5) / R; f = f * f * (3 - 2 * f)
            if h > 0: M[k] = np.minimum(M[k], f)
            if b < x["h"]: M[-1 - k] = np.minimum(M[-1 - k], f)
            if g > 0: M[:, k] = np.minimum(M[:, k], f)
            if d < x["l"]: M[:, -1 - k] = np.minimum(M[:, -1 - k], f)
        F = cv2.GaussianBlur(fond[h:b, g:d], (0, 0), 3); G = []
        for a in y:                                                                                                 # même lumière que le dessin : gain mesuré sur ce qui ne bouge pas
            a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 3); q = (np.abs(a - F).max(2) < 22) & (F.max(2) > 25); G.append([(F[q][:, c] * a[q][:, c]).sum() / max(1., (a[q][:, c] ** 2).sum()) for c in range(3)])
        G = np.stack([np.convolve(np.pad(np.array(G)[:, c], 4, "edge"), np.ones(9) / 9, "valid") for c in range(3)], 1)
        for i, a in enumerate(y):
            a = np.clip(a * G[i].astype(np.float32), 0, 255); a = np.repeat(a.mean(2, keepdims=True), 3, 2) if x.get("gris") else a; o = fond.copy(); o[h:b, g:d] = o[h:b, g:d] * (1 - M[..., None]) + a * M[..., None]; cv2.imwrite(f"{D}/{x['nom']}/{i:03d}.png", o.round().astype(np.uint8))
        os.system(f"ffmpeg -y -v error -framerate 24 -i {D}/{x['nom']}/%03d.png -c:v libx264 -crf 12 -pix_fmt yuv420p {D}/{x['nom']}.mp4"); print("ok", x["nom"], y.shape, "zone", z, f"lumière corrigée de {np.abs(G - 1).max():.1%}, décodage {time.time() - t0:.0f} s", flush=True)

if __name__ == "__main__":
    L = json.load(open(sys.argv[2])); D = sys.argv[3]; os.makedirs(D, exist_ok=True)
    if sys.argv[4:]: L = [x for x in L if x["nom"] in sys.argv[4:]]
    {"textes": textes, "bouge": bouge, "apercu": apercu, "decode": decode}[sys.argv[1]](L, D)
