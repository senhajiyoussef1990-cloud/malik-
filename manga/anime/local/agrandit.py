"""Agrandissement propre des images (Real-ESRGAN anime, licence BSD-3) : redessine les traits et enlève la trame, sans changer le dessin."""
import os, urllib.request, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image
M = '/tmp/claude-0/modeles'; URL = 'https://github.com/xinntao/Real-ESRGAN/releases/download/'
class RDB(nn.Module):
    def __init__(s, n=64, g=32):
        super().__init__()
        for i in range(5): setattr(s, f'conv{i + 1}', nn.Conv2d(n + i * g, n if i == 4 else g, 3, 1, 1))
    def forward(s, x):
        L = [x]
        for i in range(4): L.append(F.leaky_relu(getattr(s, f'conv{i + 1}')(torch.cat(L, 1)), .2))
        return x + .2 * s.conv5(torch.cat(L, 1))
class RRDB(nn.Module):
    def __init__(s): super().__init__(); s.rdb1, s.rdb2, s.rdb3 = RDB(), RDB(), RDB()
    def forward(s, x): return x + .2 * s.rdb3(s.rdb2(s.rdb1(x)))
class Grand(nn.Module):   # RRDBNet x4, 6 blocs
    def __init__(s):
        super().__init__(); c = lambda a, b: nn.Conv2d(a, b, 3, 1, 1); s.conv_first = c(3, 64); s.body = nn.Sequential(*[RRDB() for _ in range(6)]); s.conv_body = c(64, 64); s.conv_up1 = c(64, 64); s.conv_up2 = c(64, 64); s.conv_hr = c(64, 64); s.conv_last = c(64, 3)
    def forward(s, x):
        l = lambda v: F.leaky_relu(v, .2); f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        for u in (s.conv_up1, s.conv_up2): f = l(u(F.interpolate(f, scale_factor=2, mode='nearest')))
        return s.conv_last(l(s.conv_hr(f)))
class Leger(nn.Module):   # SRVGGNetCompact x4, 16 couches
    def __init__(s):
        super().__init__(); L = [nn.Conv2d(3, 64, 3, 1, 1), nn.PReLU(64)]
        for _ in range(16): L += [nn.Conv2d(64, 64, 3, 1, 1), nn.PReLU(64)]
        s.body = nn.ModuleList(L + [nn.Conv2d(64, 48, 3, 1, 1)]); s.up = nn.PixelShuffle(4)
    def forward(s, x):
        o = x
        for m in s.body: o = m(o)
        return s.up(o) + F.interpolate(x, scale_factor=4, mode='nearest')
def charge(nom):
    v, f, R = {'grand': ('v0.2.2.4', 'RealESRGAN_x4plus_anime_6B', Grand), 'leger': ('v0.2.5.0', 'realesr-animevideov3', Leger)}[nom]; p = f'{M}/{f}.pth'; os.makedirs(M, exist_ok=True)
    if not os.path.exists(p): urllib.request.urlretrieve(f'{URL}{v}/{f}.pth', p)
    d = torch.load(p, map_location='cpu', weights_only=True); d = d.get('params_ema', d.get('params', d)); r = R(); r.load_state_dict(d); return r.eval().to(memory_format=torch.channels_last)
@torch.inference_mode()
def agrandit(r, im, taille, entree=1., t=256, b=12):   # par carreaux de t pixels, recouvrement b
    if entree != 1: im = im.resize((round(im.width * entree), round(im.height * entree)), Image.LANCZOS)
    x = torch.from_numpy(np.asarray(im.convert('RGB'), np.float32) / 255).permute(2, 0, 1)[None]; H, W = x.shape[2:]; x = F.pad(x, (b, b, b, b), mode='reflect'); S = np.zeros((H * 4, W * 4, 3), np.uint8)
    for y in range(0, H, t):
        for u in range(0, W, t):
            h, w = min(t, H - y), min(t, W - u); o = r(x[:, :, y:y + h + 2 * b, u:u + w + 2 * b].contiguous(memory_format=torch.channels_last))[0, :, b * 4:(b + h) * 4, b * 4:(b + w) * 4]
            S[y * 4:(y + h) * 4, u * 4:(u + w) * 4] = (o.clamp(0, 1) * 255 + .5).byte().permute(1, 2, 0).numpy()
    return Image.fromarray(S).resize(taille, Image.LANCZOS)
