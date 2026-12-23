# planche : python fiche.py sortie.jpg "Titre" "image|n° prénom|espèce" x6
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
F = lambda k: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', k); W, H, g = 960, 540, 14; P = Image.new('RGB', (2 * W + 3 * g, 3 * H + 4 * g + 84), (18, 20, 18)); d = ImageDraw.Draw(P); d.text((g + 6, 22), sys.argv[2], font=F(40), fill=(245, 240, 225))
for i, a in enumerate(sys.argv[3:]):
    f, n, e = a.split('|'); I = cv2.resize(cv2.imread(f), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; I = I + .35 * (I - cv2.GaussianBlur(I, (0, 0), 1.2)); I = I + .10 * (I - .5) * (1 - np.abs(2 * I - 1)); m = I.mean(2, keepdims=True); I = np.clip(m + (I - m) * 1.08, 0, 1); I = Image.fromarray((I[..., ::-1] * 255).astype(np.uint8)); x, y = g + (i % 2) * (W + g), 84 + g + (i // 2) * (H + g); P.paste(I, (x, y)); k = d.textlength(n, font=F(28)); k2 = d.textlength(e, font=F(20)); d.rounded_rectangle((x + 14, y + H - 84, x + 40 + max(k, k2), y + H - 14), 12, fill=(12, 14, 12)); d.text((x + 27, y + H - 78), n, font=F(28), fill=(255, 214, 90)); d.text((x + 27, y + H - 44), e, font=F(20), fill=(240, 240, 235))
P.save(sys.argv[1], quality=92)
