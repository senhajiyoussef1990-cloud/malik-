import sys; sys.path.insert(0,'../ep2')
import cv2, glob, os, numpy as np
from PIL import Image, ImageDraw, ImageEnhance
from fiches import police, OR
C=dict(b=('bernard_b_face',.56,.50,.62),n=('ep2_n_portrait',.62,.42,.50),k=('ep2_k_face',.50,.36,.48),m=('ep2_m_gros',.49,.42,.55),x=('kevin_k_sourire',.50,.50,.74),s=('sandrine_s_face',.50,.42,.62),r=('jeanclaude_jc_face',.47,.50,.52),g=('gerard_g_gros',.50,.50,.72),j=('josiane_jo_nage',.40,.50,.60),
 J=('ep2_j_portrait',.40,.45,.62),c=('ep2_c_portrait',.52,.34,.50),f=('ep2_n_renardg',.52,.40,.55),d=('ep2_k_portrait',.48,.36,.50),v=('ep2_v_face',.52,.48,.66),t=('josiane_jo_tortue',.62,.50,.70),p=('ep2_m_poisson',.52,.50,.62),B=('bruno_b_plage',.52,.45,.74),F=('fabrice_f_miette',.46,.52,.72),G=('ginette_g_vol',.52,.50,.56),
 N=('ep2_n_vient',.60,.46,.45),a=('ep2_j_butine',.63,.60,.45),u=('ep2_c_nid',.55,.42,.42),V=('ep2_v_araignee',.32,.48,.50),T=('bernard_b_tas',.50,.48,.80),o=('josiane_jo_banc',.62,.55,.75),R=('ep2_m_rascg',.52,.46,.90),q=('gerard_g_tete',.62,.45,.62),S=('bruno_s_profil',.62,.45,.62),D=('sandrine_s_degel_p',.68,.50,.55),
 K=('ep2_k_alerte',.45,.42,.45),A=('ep2_j_face',.45,.42,.60),h=('ep2_n_face',.72,.45,.55),l=('fabrice_f_pendu',.52,.50,.60),X=('kevin_k_profil',.38,.50,.72),y=('ep2_c_geant',.45,.40,.55),M=('ep2_m_face',.50,.42,.70),z=('jeanclaude_jc_jeune',.42,.33,.72),i=('josiane_jo_dessous',.48,.42,.62),H=('gerard_g_marche',.50,.55,.62),P=('panda',.50,.40,.60),Z=('ginette_g_detente',.42,.50,.60))
IM={}; ZO=.84
def tuile(k,w,h):
    n,cx,cy,l=C[k]; m=IM.setdefault(n,Image.open(f'brut/{n}.png').convert('RGB')); W,H=m.size; cw=l*ZO*W; ch=cw*h/w
    if ch>H: ch=H; cw=ch*w/h
    x=min(max(0,cx*W-cw/2),W-cw); y=min(max(0,cy*H-ch/2),H-ch); t=m.resize((w,h),Image.LANCZOS,(x,y,x+cw,y+ch))
    g=np.asarray(t.convert('L')).mean(); t=ImageEnhance.Brightness(t).enhance(min(1.75,max(1.04,104/max(g,20)))**.8); return ImageEnhance.Contrast(ImageEnhance.Color(t).enhance(1.12)).enhance(1.05)
def mosaique(W,H,y0,hl,tw,L,plaque,pen=44,gap=7,x0=0):   # L : lignes de lettres ; plaque : (ligne haut, ligne bas, colonne g, colonne d)
    K=2; im=Image.new('RGB',(W*K,H*K),(12,18,15))
    for r,li in enumerate(L):
        y=y0+r*hl
        for c,k in enumerate(li):
            if k==' ': continue
            x=x0+c*tw; t=tuile(k,tw+pen,hl); ma=Image.new('L',((tw+pen)*K,hl*K)); g=gap/2; ImageDraw.Draw(ma).polygon([((pen+g)*K,g*K),((tw+pen-g)*K,g*K),((tw-g)*K,(hl-g)*K),(g*K,(hl-g)*K)],fill=255); im.paste(t.resize(ma.size,Image.LANCZOS),(int((x-pen/2)*K),int(y*K)),ma)
    return im.resize((W,H),Image.LANCZOS)
def titre(im,cx,cy,q):
    d=ImageDraw.Draw(im); f=police('Black',int(118*q)); d.text((cx,cy-44*q),'SUPER-BÊTES',font=f,fill=(255,255,255),anchor='mm'); d.rounded_rectangle((cx-62*q,cy+32*q,cx+62*q,cy+40*q),4,fill=OR[:3])
    d.text((cx,cy+82*q),'Les vrais super-pouvoirs des animaux',font=police('SemiBold',int(37*q)),fill=(232,236,230),anchor='mm'); d.text((cx,cy+134*q),'UN ÉPISODE CHAQUE DIMANCHE',font=police('Black',int(27*q)),fill=OR[:3],anchor='mm')

L=['uKoqSNlzAhVyiT','mXDpHJaRfZtEcb'.replace('E','P'),'SvgojTuKBdwXhp'.replace('w','q'),'AtJkn    xmfcV','FGrPb    sgjdv','lKaMiNoVDzyBqR','XuTfpHZJScRnKG','hBqdtUAjXmFPso'.replace('U','e')]
C['e']=C['l']
b=mosaique(2560,1440,720-633,211,215,L[1:],None,x0=-225); b=np.asarray(b).copy(); im=Image.new('RGB',(2560,1440),(12,18,15)); im.paste(Image.fromarray(b))
h=mosaique(2560,211,0,211,215,[L[0]],None,x0=-225); im.paste(h.crop((0,124,2560,211)),(0,0)); h=mosaique(2560,211,0,211,215,['oxRgkVPrNbtJcf'],None,x0=-225); im.paste(h.crop((0,0,2560,1440-1353-211+124)),(0,1354)) if 1354<1440 else 0
o=np.asarray(im).astype(float); Yy=np.arange(1440)[:,None,None]; o*=1-.32*np.clip((abs(Yy-720)-205)/60,0,1); im=Image.fromarray(o.astype(np.uint8))   # la bande visible ressort
titre(im,1280,706,.88); im.save('banniere_youtube_3D.jpg',quality=93); im.crop((0,508,2560,931)).save('t_ordi.png'); im.crop((507,508,2053,931)).resize((780,213),Image.LANCZOS).save('t_tel.png')
F=['tJkPnaRgf','rBb    sxd'[:0]+'bm     xs','jcgVFfvBp']
f=mosaique(1640,624,0,208,205,['DtJkPnRgfu','qcm    xsd','zjrvFabVpB'],None,x0=-205); titre(f,812,300,.73); f.save('couverture_facebook_3D.png')

from PIL import ImageFilter
PR=dict(mireille=('ep2_m_gros',.515,.36,.205),kevin=('kevin_k_sourire',.50,.50,.275),renard=('ep2_n_renardg',.505,.36,.20),gilbert=('ep2_n_portrait',.60,.42,.21))
pl=Image.new('RGB',(1640,520),(24,24,24))
for i,(n,(f_,cx,cy,r)) in enumerate(PR.items()):
    m=Image.open(f'brut/{f_}.png').convert('RGB'); R_=min(r*1920,539); X=min(max(R_,cx*1920),1920-R_); Y_=min(max(R_,cy*1080),1080-R_); p=m.resize((1024,1024),Image.LANCZOS,(X-R_,Y_-R_,X+R_,Y_+R_))
    p=ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(p).enhance(1.18)).enhance(1.08)).enhance({'kevin':1.45}.get(n,1.12)); d=ImageDraw.Draw(p); d.ellipse((0,0,1023,1023),outline=OR[:3],width=36); p.save(f'profil_{n}.png')
    for t,y in ((330,30),(90,390)):
        k=p.resize((t,t),Image.LANCZOS); a=Image.new('L',(t*4,t*4)); ImageDraw.Draw(a).ellipse((0,0,t*4,t*4),fill=255); pl.paste(k,(40+i*400+(330-t)//2,y),a.resize((t,t)))
pl.save('profils_choix.png')
