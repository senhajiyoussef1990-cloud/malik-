# Copie les fiches retenues et assemble la planche officielle
from PIL import Image, ImageDraw, ImageFont
import shutil
F='fiches/'
L=[('RAYAN','Rayan Benali','19 ans · le héros','candidats_bustes/RAYAN-buste_2','candidats_pied/RAYAN_1'),
('NADIA','Nadia Benali','44 ans · la mère','candidats_bustes/NADIA-buste_2','candidats/NADIA_2'),
('INES','Inès Benali','12 ans · la petite sœur','candidats_bustes/INES-buste_3','candidats/INES_3'),
('YANIS','Yanis Diallo','19 ans · le meilleur ami','candidats_yanis/YANIS-a_0','candidats_pied/YANIS_0'),
('LEA','Léa','22 ans · la mentore','candidats_bustes/LEA-buste_1','candidats/LEA_2'),
('VICTOR','Victor Sorel','47 ans · le manipulateur','candidats_bustes/VICTOR-buste_3','candidats/VICTOR_1'),
('FERRAND','Ferrand','','candidats_bustes/FERRAND-buste_3','candidats/FERRAND_1'),
('SYLVIE','Sylvie','','candidats_bustes/SYLVIE-buste_3','candidats/SYLVIE_3'),
('DURAND','Mme Durand','','candidats_bustes/DURAND-buste_3','candidats/DURAND_3')]
f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
cw,ch,m=700,740,20
c=Image.new('RGB',(3*cw+4*m,3*ch+4*m+90),'#14121a'); d=ImageDraw.Draw(c)
d.text((m,24),'LE MANIPULATEUR · personnages version anime',font=f(40),fill='white')
for i,(k,n,r,b,p) in enumerate(L):
    x=m+(i%3)*(cw+m); y=90+m+(i//3)*(ch+m)
    B=Image.open(F+b+'.png').convert('RGB'); P=Image.open(F+p+'.png').convert('RGB')
    B.save(F+f'officielles/{k}_portrait.png'); P.save(F+f'officielles/{k}_pied.png')
    c.paste(B.resize((370,647)),(x,y)); c.paste(P.resize((370,647)).crop((20,0,350,647)),(x+370,y))
    d.text((x+4,y+654),n,font=f(32),fill='white'); d.text((x+4,y+696),r,font=f(22),fill='#e8a0a8')
c.save(F+'PLANCHE_PERSONNAGES_ANIME.jpg',quality=90)
