# miniature_3d.py : miniature YouTube de l'épisode 3 à partir d'une image 3D
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = '/home/user/malik-/super_betes/anim/fonts/Montserrat.ttf'; W, H = 1280, 720
def pol(t): f = ImageFont.truetype(F, t); f.set_variation_by_axes([900]); return f
im = Image.open(sys.argv[1]).convert('RGB'); x, y, l = map(float, sys.argv[3:6]); w = im.width * l; h = w * 9 / 16; im = im.crop((int(x * im.width), int(y * im.height), int(x * im.width + w), int(y * im.height + h))).resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(float) / 255; a = np.clip((a ** .82 - .5) * 1.12 + .52, 0, 1); g = a.mean(2, keepdims=True); a = np.clip(g + (a - g) * 1.25, 0, 1); d = np.clip(1 - np.linspace(0, 2.2, H), 0, 1)[:, None, None] * .55; im = Image.fromarray((a * (1 - d) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2, 60, 2))
def txt(im, xy, t, s, c, cont=12, ang=0, anc='mm', bc=(44, 20, 8)):
    o = Image.new('RGBA', im.size); D = ImageDraw.Draw(o); D.text(xy, t, font=pol(s), fill=c, anchor=anc, stroke_width=cont, stroke_fill=bc); o = o.rotate(ang, center=xy, resample=Image.BICUBIC); om = Image.new('RGBA', im.size, (0, 0, 0, 0)); om.putalpha(o.getchannel('A').filter(ImageFilter.GaussianBlur(12))); b = im.convert('RGBA'); b.alpha_composite(om, (0, 8)); b.alpha_composite(o); return b.convert('RGB')
im = txt(im, (222, 372), 'ELLE BOXE', 70, (255, 246, 220), 13, 2); im = txt(im, (222, 500), 'À 80', 150, (255, 205, 45), 15, 2); im = txt(im, (222, 628), 'KM/H !', 104, (255, 205, 45), 14, 2)
o = Image.new('RGBA', im.size); D = ImageDraw.Draw(o); D.rounded_rectangle((40, 40, 410, 140), 12, fill=(255, 255, 255, 245), outline=(214, 32, 48), width=9); D.text((225, 91), 'LA PLUS FORTE ?', font=pol(36), fill=(214, 32, 48), anchor='mm'); o = o.rotate(5, center=(225, 90), resample=Image.BICUBIC); im = im.convert('RGBA'); im.alpha_composite(o); D = ImageDraw.Draw(im); D.rounded_rectangle((1010, 28, 1250, 84), 28, fill=(214, 32, 48), outline=(44, 20, 8), width=4); D.text((1130, 57), 'SUPER-BÊTES', font=pol(28), fill='white', anchor='mm')
im.convert('RGB').save(sys.argv[2], quality=93)
