# Gilbert l'opossum (et le renard), façon reportage : python gilbert.py sortie/ plan decor|animal|tout images
from studio import *
import studio
# g : acteurs (A Gilbert assis/couché, Q Gilbert à quatre pattes, R renard) ; l : lieu ; cl : finesse du poil ; caméra p -> c, focale f, ouverture d, point net fl
PLANS = dict(
 victime=dict(g='A', l='route', cl='large', p=(.6, -10.6, 2.5), c=(-.15, .2, .95), f=43, d=.05, fl=(0, -.5, .6), dev=(), s=3),
 reveil=dict(g='A', l='route', cl='gros', p=(-1.7, -7.8, 1.30), c=(-1.10, -.1, .88), f=78, d=.06, fl=(-1.5, -.6, .7), dev=(), s=4),
 releve=dict(g='A', l='route', cl='moyen', p=(.9, -10.8, 1.6), c=(-.2, .1, 1.18), f=54, d=.06, fl=(0, -.5, 1.0), dev=(), s=5),
 flemme=dict(g='A', l='route', cl='moyen', p=(-1.2, -9.4, 1.5), c=(.05, 0, 1.38), f=66, d=.075, fl=(0, -.6, 1.5), dev=(), s=6),
 portef=dict(g='A', l='route', cl='moyen', p=(1.2, -9.4, 1.35), c=(0, 0, 1.30), f=62, d=.075, fl=(0, -.6, 1.4), dev=(), s=7),
 trot=dict(g='Q', l='bord', cl='marche', p=(.6, -11.6, 1.15), c=(.1, 0, 1.0), f=46, d=.07, fl=(0, -.4, .8), dev=((1.05, .95, 3.0, 8, .10, .5),), s=8, cap=66, dep=(-3.7, 1.2)),
 loin=dict(g='Q', l='bord', cl='marche', p=(-1.0, -9.6, 1.5), c=(.5, 1.0, 1.0), f=46, d=.07, fl=(0, 1, .8), dev=((-1.0, -1.0, 2.6, 9, .15, .5),), s=9, cap=166, dep=(-.7, -2.6)),
 respire=dict(g='A', l='herbe', cl='moyen', p=(1.0, -9.6, 1.35), c=(-.35, 0, .72), f=60, d=.075, fl=(-.4, -.6, .7), dev=((1.05, -.9, 2.8, 8, .13, .5),), s=10),
 gratte=dict(g='A', l='herbe', cl='gros', p=(-2.2, -8.0, 1.1), c=(-1.15, -.2, .74), f=82, d=.075, fl=(-1.4, -.6, .75), dev=((-1.1, .9, 2.8, 7, .13, .5), (1.05, -.95, 2.8, 7, .13, .5)), s=11),
 salut=dict(g='A', l='herbe', cl='large', p=(1.5, -11.0, 1.35), c=(.30, 0, 1.30), f=50, d=.07, fl=(0, -.5, 1.3), dev=((-1.03, -.9, 3.0, 9, .15, .5),), s=12),
 tete=dict(g='A', l='herbe', cl='gros', p=(-4.9, -7.4, 1.75), c=(-.02, -.42, 1.70), f=112, d=.09, fl=(-.1, -.6, 1.72), dev=((1.1, .8, 2.8, 7, .13, .5),), s=13),
 queue=dict(g='A', l='herbe', cl='moyen', p=(5.2, -6.3, 1.05), c=(1.28, .25, .46), f=88, d=.075, fl=(1.3, -.2, .15), dev=((-1.05, .9, 2.8, 7, .13, .5),), s=14),
 poche=dict(g='A', l='herbe', cl='moyen', p=(-.8, -9.6, 1.25), c=(0, 0, 1.28), f=62, d=.08, fl=(0, -.6, 1.3), dev=((1.05, -.95, 2.8, 8, .13, .5),), s=15),
 notice=dict(g='A', l='herbe', cl='moyen', p=(.9, -9.6, 1.55), c=(0, 0, 1.32), f=62, d=.08, fl=(0, -.9, 1.3), dev=((-1.05, -.95, 2.8, 8, .13, .5),), s=16),
 dents=dict(g='A', l='herbe', cl='gros', p=(1.1, -9.0, 1.45), c=(.06, -.4, 1.66), f=112, d=.085, fl=(.05, -.85, 1.6), dev=((-1.1, -.9, 2.8, 7, .13, .5),), s=17),
 sueur=dict(g='A', l='herbe', cl='gros', p=(.5, -9.2, 1.75), c=(.02, -.4, 1.72), f=118, d=.085, fl=(.02, -.7, 1.75), dev=((1.1, .8, 2.8, 7, .13, .5),), s=18),
 face=dict(g='QR', l='herbe', cl='large', p=(1.0, -13.2, 1.7), c=(1.35, .2, 1.62), f=47, d=.06, fl=(.6, -.2, 1.0), dev=((-1.03, -.95, 3.0, 9, .14, .5),), s=19, ren=(3.55, .30, -74)),
 portrait=dict(g='Q', l='herbe', cl='gros', p=(1.9, -8.6, 1.15), c=(.35, -.9, .80), f=88, d=.075, fl=(.5, -1.5, .85), dev=((-1.05, -.95, 2.8, 7, .13, .5),), s=30, dep=(-.1, .2), cap=38),
 marche=dict(g='Q', l='bord', cl='moyen', p=(.4, -9.2, 1.0), c=(.25, 0, .72), f=66, d=.06, fl=(.6, -.5, .7), dev=((-1.05, -1.0, 2.8, 7, .13, .5),), s=31, cap=58, dep=(-1.3, .75)),
 renard=dict(g='R', l='herbe', cl='gros', p=(-2.6, -9.6, 1.9), c=(-.95, -.55, 2.72), f=92, d=.085, fl=(-1.0, -1.0, 2.7), dev=((-1.1, -.9, 2.8, 7, .13, .5),), s=20, ren=(0, .6, -42)),
 degout=dict(g='R', l='herbe', cl='gros', p=(-2.9, -9.4, 1.9), c=(-1.02, -.5, 2.62), f=86, d=.085, fl=(-1.0, -1.0, 2.6), dev=((1.1, .8, 2.8, 7, .13, .5),), s=21, ren=(0, .6, -48)),
 chute=dict(g='A', l='herbe', cl='large', p=(.3, -11.2, 1.5), c=(-.55, 0, 1.18), f=46, d=.065, fl=(-.2, -.5, 1.1), dev=((1.03, -.95, 3.0, 9, .14, .5),), s=22),
 bave=dict(g='A', l='herbe', cl='gros', p=(-1.2, -8.6, .85), c=(-1.42, -.4, .66), f=108, d=.08, fl=(-1.45, -.75, .66), dev=((1.1, .85, 2.8, 7, .13, .5),), s=23),
 odeur=dict(g='A', l='herbe', cl='moyen', p=(4.6, -8.2, 1.3), c=(-.15, 0, .74), f=62, d=.07, fl=(.3, -.3, .5), dev=((-1.05, .9, 2.8, 8, .13, .5),), s=24),
 renifle=dict(g='AR', l='herbe', cl='large', p=(-.6, -12.6, 1.6), c=(.45, .1, 1.45), f=48, d=.06, fl=(0, -.3, 1.0), dev=((-1.03, -.95, 3.0, 9, .14, .5),), s=25, ren=(2.35, .75, -80)),
 part=dict(g='AR', l='herbe', cl='large', p=(-1.6, -11.8, 1.2), c=(.35, .2, 1.45), f=44, d=.065, fl=(-1.0, -.4, .8), dev=((-1.05, -.95, 3.0, 9, .14, .5),), s=26, ren=(1.6, 1.7, 112), vit=1.45),
 rappel=dict(g='A', l='herbe', cl='gros', p=(-.4, -8.8, 1.0), c=(-1.30, -.3, .70), f=96, d=.08, fl=(-1.45, -.7, .7), dev=((-1.1, -.9, 2.8, 7, .13, .5),), s=27),
 digne=dict(g='A', l='herbe', cl='moyen', p=(-1.6, -9.0, 1.05), c=(0, 0, 1.42), f=66, d=.08, fl=(0, -.6, 1.6), dev=((1.05, -.95, 2.8, 8, .13, .5),), s=28))
# plans naturels (gilbert_nature.py) : m moment, co couloirs dégagés (x, y, rayon), l lieu
PLANS.update(
 n_marche=dict(g='Q', l='bois', m='jour', cl='moyen', p=(.6, -9.6, 1.05), c=(.15, 0, .80), f=62, d=.050, fl=(.5, -.4, .7), co=((0, 0, 2.7), (2.4, .2, 1.6), (-2.4, 0, 1.6)), dev=((-1.05, -1.0, 2.6, 3, .12, .40),), s=31, cap=78, dep=(-1.6, .25)),
 n_portrait=dict(g='Q', l='bois', m='matin', cl='gros', p=(2.0, -8.6, 1.10), c=(.30, -.8, .82), f=84, d=.055, fl=(.5, -1.5, .85), co=((.1, -.3, 2.2),), dev=((-1.08, -.9, 2.6, 3, .12, .45),), s=30, dep=(-.1, .2), cap=38),
 n_mort=dict(g='Q', l='bois', m='jour', cl='moyen', p=(-.5, -9.4, 2.3), c=(-.15, -.1, .30), f=60, d=.055, fl=(-.6, -.5, .4), co=((0, -.1, 2.4),), dev=((1.05, -1.0, 2.6, 3, .12, .4),), s=33),
 n_gros=dict(g='Q', l='bois', m='soir', cl='gros', p=(-2.3, -7.6, 1.15), c=(-1.25, -.35, .36), f=100, d=.060, fl=(-1.4, -.6, .4), co=((-.2, -.2, 2.3),), dev=(), s=34, bave=1),
 n_route=dict(g='Q', l='route', m='nuit', cl='large', p=(1.0, -10.4, 2.6), c=(-.05, .2, .50), f=46, d=.050, fl=(-.4, -.5, .4), co=((0, 0, 2.2),), dev=(), s=35),
 n_routeg=dict(g='Q', l='route', m='nuit', cl='gros', p=(-2.6, -7.8, 1.5), c=(-1.10, -.3, .40), f=88, d=.055, fl=(-1.3, -.6, .4), co=((0, 0, 2.2),), dev=(), s=35),
 n_route2=dict(g='Q', l='route', m='nuit', cl='large', p=(-.6, -10.8, 1.5), c=(.1, .2, .85), f=46, d=.050, fl=(0, -.4, .7), co=((0, 0, 2.2),), dev=(), s=37, cap=84, dep=(-3.4, .1)),
 n_flanc=dict(g='Q', l='bois', m='jour', cl='gros', p=(.7, -7.8, 1.9), c=(.18, -.1, .40), f=86, d=.055, fl=(.1, -.45, .45), co=((0, -.1, 2.4),), dev=((-1.1, -.95, 2.6, 3, .12, .4),), s=38),
 n_dessus=dict(g='Q', l='bois', m='soir', cl='large', p=(.3, -5.4, 6.6), c=(.05, .1, .2), f=44, d=.050, fl=(0, 0, .4), co=((0, -.1, 2.4),), dev=(), s=39, lac=.35),
 n_nez=dict(g='Q', l='route', m='nuit', cl='gros', p=(-2.0, -7.8, 1.5), c=(-.85, -.3, .42), f=80, d=.060, fl=(-1.2, -.6, .4), co=((-.2, -.2, 2.3),), dev=(), s=40),
 n_profil=dict(g='Q', l='bois', m='matin', cl='gros', p=(.2, -8.6, 1.15), c=(1.25, 0, .92), f=98, d=.060, fl=(1.3, -.3, .9), co=((0, 0, 2.6),), dev=((1.1, .9, 2.6, 3, .12, .4),), s=41, dep=(-.2, .1), cap=78),
 n_queue=dict(g='Q', l='bois', m='jour', cl='moyen', p=(-2.6, -7.2, .85), c=(-1.15, 0, .46), f=86, d=.055, fl=(-1.5, -.2, .35), co=((0, 0, 2.8), (2, 0, 1.6)), dev=((-1.05, -1.0, 2.6, 3, .12, .40),), s=42, cap=82, dep=(-.7, .1)),
 n_fouille=dict(g='Q', l='bois', m='soir', cl='moyen', p=(2.4, -8.2, 1.35), c=(.45, -.75, .55), f=76, d=.055, fl=(.7, -1.4, .5), co=((0, -.1, 1.9),), dev=((-1.08, .95, 2.6, 3, .12, .4),), s=43, dep=(-.1, .3), cap=46),
 n_gueule=dict(g='Q', l='bois', m='jour', cl='gros', p=(3.4, -8.2, 1.0), c=(.78, -.62, .86), f=104, d=.060, fl=(1.0, -1.2, .85), co=((0, 0, 2.4),), dev=((-1.1, -.9, 2.6, 3, .12, .4),), s=44, dep=(-.2, .1), cap=58, lace=-.05),
 n_recule=dict(g='Q', l='bois', m='jour', cl='moyen', p=(1.4, -9.0, 1.2), c=(.1, -.1, .72), f=66, d=.055, fl=(.4, -.5, .7), co=((0, 0, 2.7), (-1.5, .3, 1.8)), dev=((1.06, -.95, 2.6, 3, .12, .4),), s=45, dep=(.5, -.1), cap=74),
 n_chute=dict(g='Q', l='bois', m='jour', cl='moyen', p=(-.4, -10.2, 1.5), c=(-.10, 0, .62), f=58, d=.055, fl=(-.3, -.4, .6), co=((0, 0, 2.5),), dev=((1.06, -1.0, 2.6, 3, .12, .4),), s=36),
 n_reveil=dict(g='Q', l='bois', m='matin', cl='moyen', p=(-1.0, -9.6, 1.45), c=(-.30, 0, .62), f=60, d=.055, fl=(-.7, -.4, .6), co=((0, 0, 2.5),), dev=((1.06, -1.0, 2.6, 3, .12, .4),), s=46),
 n_loin=dict(g='Q', l='bois', m='soir', cl='large', p=(-1.2, -9.6, 1.3), c=(.6, 1.0, .85), f=44, d=.055, fl=(.4, 1.0, .7), co=((-.2, -.6, 2.0), (.5, 1.6, 1.7), (.9, 3.6, 1.6)), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=47, cap=166, dep=(-.4, -1.6)))
PLANS.update(
 n_renard=dict(g='R', l='bois', m='jour', cl='large', p=(-1.0, -13.6, 1.9), c=(.2, .0, 1.55), f=50, d=.060, fl=(-.6, -.4, 1.6), co=((0, 0, 3.4),), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=50, ren=(.1, .1, -62)),
 n_renardg=dict(g='R', l='bois', m='jour', cl='gros', p=(-3.4, -9.6, 2.3), c=(-1.25, -1.1, 2.52), f=94, d=.070, fl=(-1.4, -1.6, 2.6), co=((0, 0, 3.0),), dev=((1.08, -.9, 2.6, 3, .12, .4),), s=51, ren=(0, .1, -46)))
PLANS.update(
 n_approche=dict(g='R', l='bois', m='jour', cl='large', p=(.8, -13.8, 1.6), c=(-.1, .0, 1.62), f=48, d=.060, fl=(.3, -.4, 1.5), co=((0, 0, 3.4), (3, .2, 2.2), (-3, 0, 2.2)), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=52, ren=(4.6, .4, -82), vit=1.55),
 n_face=dict(g='QR', l='bois', m='jour', cl='large', p=(-.6, -13.4, 1.5), c=(.55, .1, 1.45), f=48, d=.060, fl=(-.5, -.3, 1.0), co=((-1.6, 0, 2.4), (2.4, .2, 2.8)), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=53, ren=(3.35, .35, -84), dep=(-1.9, -.05), cap=80),
 n_degout=dict(g='R', l='bois', m='matin', cl='gros', p=(-3.6, -9.4, 1.9), c=(-1.15, -1.1, 2.12), f=88, d=.070, fl=(-1.4, -1.6, 2.1), co=((0, 0, 3.0),), dev=((1.06, -1.0, 2.6, 3, .12, .4),), s=54, ren=(0, .1, -50)),
 n_renifle=dict(g='QR', l='bois', m='matin', cl='large', p=(-.4, -13.0, 1.7), c=(.75, .1, 1.18), f=50, d=.060, fl=(-.2, -.3, .8), co=((-.3, 0, 2.5), (3.4, .3, 2.6)), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=55, ren=(3.05, .75, -86), dx=-.9),
 n_part=dict(g='QR', l='bois', m='matin', cl='large', p=(-2.2, -12.4, 1.5), c=(.5, .5, 1.18), f=45, d=.060, fl=(-1.0, -.4, .6), co=((-.6, 0, 2.5), (3.0, 1.2, 2.4), (5.5, 2.6, 2)), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=56, ren=(2.6, 1.0, 112), vit=1.50, dx=-1.1))
PLANS.update(
 n_vient=dict(g='Q', l='bois', m='soir', cl='moyen', p=(1.7, -10.4, .95), c=(.35, 0, .72), f=66, d=.055, fl=(.5, -.9, .75), co=((0, 1.0, 2.0), (.4, -1.2, 2.0), (.9, -3.2, 1.8)), dev=((-1.05, -1.0, 2.6, 3, .12, .4),), s=60, cap=17, dep=(-.55, 3.1)),
 n_arriere=dict(g='Q', l='bois', m='matin', cl='moyen', p=(6.6, -6.2, 1.25), c=(.85, -.05, .42), f=72, d=.055, fl=(1.2, -.2, .4), co=((.2, -.1, 2.7),), dev=((1.06, -1.0, 2.6, 3, .12, .4),), s=61),
 n_mouches=dict(g='Q', l='bois', m='matin', cl='moyen', p=(-1.6, -8.4, 1.5), c=(-.55, -.2, .44), f=74, d=.060, fl=(-.8, -.6, .45), co=((0, -.1, 2.4),), dev=((1.06, -1.0, 2.6, 3, .12, .4),), s=62, mouches=5),
 n_oeil=dict(g='Q', l='bois', m='soir', cl='gros', p=(-2.5, -7.4, 1.35), c=(-1.38, -.35, .40), f=116, d=.065, fl=(-1.5, -.6, .4), co=((-.2, -.2, 2.3),), dev=(), s=34),
 n_morts=dict(g='Q', l='bois', m='soir', cl='moyen', p=(-.5, -9.4, 2.3), c=(-.15, -.1, .30), f=60, d=.055, fl=(-.6, -.5, .4), co=((0, -.1, 2.4),), dev=((1.05, -1.0, 2.6, 3, .12, .4),), s=33),
 n_mortn=dict(g='Q', l='bois', m='nuit', cl='moyen', p=(-.5, -9.4, 2.3), c=(-.15, -.1, .30), f=60, d=.055, fl=(-.6, -.5, .4), co=((0, -.1, 2.4),), dev=((1.05, -1.0, 2.6, 3, .12, .4),), s=33),
 n_dessusn=dict(g='Q', l='bois', m='nuit', cl='large', p=(.3, -5.4, 6.6), c=(.05, .1, .2), f=44, d=.050, fl=(0, 0, .4), co=((0, -.1, 2.4),), dev=(), s=39, lac=.35),
 n_grosn=dict(g='Q', l='bois', m='nuit', cl='gros', p=(-2.3, -7.6, 1.15), c=(-1.25, -.35, .36), f=100, d=.060, fl=(-1.4, -.6, .4), co=((-.2, -.2, 2.3),), dev=(), s=34, bave=1),
 n_degoutn=dict(g='R', l='bois', m='nuit', cl='gros', p=(-3.6, -9.4, 1.9), c=(-1.15, -1.1, 2.12), f=88, d=.070, fl=(-1.4, -1.6, 2.1), co=((0, 0, 3.0),), dev=((1.06, -1.0, 2.6, 3, .12, .4),), s=54, ren=(0, .1, -50)))
PC = PLANS[PLAN]; ETAT['cl'] = PC['cl']; ROUTE, BORD = PC['l'] == 'route' and not PLAN.startswith('n_'), PC['l'] == 'bord'; ACT = PC['g']
NUIT = ROUTE

# ============================================================ GILBERT
hz = lambda P: rng.random(len(P))
def gris(P):   # pelage : jarres blancs, bourre grise, pointes charbon
    r = hz(P)[:, None]; c = np.where(r < .46, np.array([[.80, .77, .71]]), np.where(r < .74, np.array([[.33, .315, .30]]), np.array([[.085, .078, .075]]))); return c * (1 + .18 * bruit(P, 5, 2))[:, None]
CREME, ANTH, ROSE = np.array([.88, .855, .80]), np.array([.045, .040, .040]), np.array([.72, .33, .31])
mix = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]
M_ROSE = matiere('rose', (.70, .31, .29), .5, Subsurface_Weight=.25, Subsurface_Radius=(.06, .025, .02)); grain(M_ROSE, 45, .22)
M_QUEUE = matiere_attr('mq', .6, Specular_IOR_Level=.35); grain(M_QUEUE, 60, .5)
def teinte_queue(o, n=48, m=16):
    u = np.repeat(np.linspace(0, 1, n), m); k = lisse(.26, .40, u + .03 * np.sin(np.tile(np.arange(m), n) * 2.1)); cc = np.array([[.040, .034, .034]]) * (1 - k[:, None]) + np.array([[.62, .40, .36]]) * k[:, None]; at = o.data.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.c_[cc, np.ones(len(u))].ravel().astype(np.float32)); return o
M_NEZ = matiere('nez', (.78, .30, .30), .28, Coat_Weight=.6, Coat_Roughness=.15, Subsurface_Weight=.2, Subsurface_Radius=(.05, .02, .02)); grain(M_NEZ, 95, .3)
M_LG = matiere('langue2', (.72, .27, .27), .38, Coat_Weight=.45, Coat_Roughness=.18, Subsurface_Weight=.3, Subsurface_Radius=(.05, .02, .02)); grain(M_LG, 70, .45); M_DT = matiere('dents', (.93, .90, .80), .2, Coat_Weight=.4)
M_BAVE = matiere('bave', (.93, .97, .98), .04, Coat_Weight=1., Transmission_Weight=.75, IOR=1.33)
M_OG = m_iris('oeil_g', (.016, .009, .006), (.006, .004, .003), pup=.60, blanc=(.030, .020, .018))
YE, RE = np.array([.205, -.40, .085]), .078
def f_tete(P):
    Q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
    d = ell(P, (0, .08, .02), (.36, .48, .34)); d = smin(d, ell(Q, (.20, -.10, -.10), (.20, .34, .20)), .14); d = smin(d, ell(P, (0, -.46, -.08), (.215, .42, .185)), .16); d = smin(d, ell(P, (0, -.84, -.125), (.120, .30, .100)), .12)
    d = smin(d, ell(Q, (.18, -.30, .165), (.08, .12, .035)), .07)
    d = np.maximum(d, -(np.linalg.norm(Q - YE, axis=-1) - RE * .93))
    return np.maximum(d, -np.maximum(ell(P, (0, -.62, -.28), (.145, .50, .15)), P[..., 2] + .195))
def pres(P, y): Q = P.copy(); Q[:, 0] = np.abs(Q[:, 0]); return np.linalg.norm(Q - y, axis=1)
def tc_tete(P):
    c = np.tile(CREME, (len(P), 1)) * (.93 + .1 * hz(P))[:, None]; b = bruit(P, 9) * .03
    c = mix(c, np.array([.055, .048, .046]), (1 - lisse(.095, .165, np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - YE) * np.array([1, .62, 1.05]), axis=1) + b)) * .92)
    c = mix(c, np.array([.30, .285, .275]), lisse(.16, .04, np.abs(P[:, 0]) + b) * lisse(.10, .30, P[:, 2]) * lisse(-.50, -.22, P[:, 1]) * .8); c = mix(c, gris(P), lisse(.10, .34, P[:, 1] + b)); return mix(c, ROSE, lisse(-.93, -1.03, P[:, 1]) * .8)
def sens_tete(P): q = P - V3(0, -1.08, -.12); q /= np.linalg.norm(q, axis=1, keepdims=True); return q + V3(0, .5, -.10)
def long_tete(P): m = lisse(-.35, -.85, P[:, 1]); e = lisse(.20, .09, pres(P, YE)); j = lisse(.30, .50, np.abs(P[:, 0])) * lisse(.10, -.25, P[:, 2]) * lisse(-.6, -.2, P[:, 1]); return .088 * (1 - .74 * np.maximum(m, e)) + .05 * j
def griffes_main(parent, L):
    for p, r in L: g = griffe(parent); g.location = p; g.rotation_euler = r; g.scale = (.55, .55, .55); g.data.materials[0] = M_OS
M_OS = matiere('os', (.62, .55, .45), .4)
def dents(parent, pts, hauteur, sens):   # 25 dents : pointues, crocs devant
    n1 = 7; V, F = [], []
    for k, (p, h) in enumerate(zip(pts, hauteur)):
        b = len(V); r = .0125 + .10 * max(0, h - .05)
        for z, q in ((-.02, 1.), (h * .45, .82), (h * .8, .42)): V += [(p[0] + r * q * math.cos(a), p[1] + r * q * math.sin(a), p[2] + sens * z) for a in np.linspace(0, 6.283, n1, endpoint=False)]
        V.append((p[0], p[1], p[2] + sens * h)); F += [(b + i * n1 + j, b + i * n1 + (j + 1) % n1, b + (i + 1) * n1 + (j + 1) % n1, b + (i + 1) * n1 + j) for i in range(2) for j in range(n1)] + [(b + 2 * n1 + j, b + 2 * n1 + (j + 1) % n1, b + 3 * n1) for j in range(n1)]
    return maille('dents', np.array(V), F, M_DT, parent)
def arc_dents(y0, y1, w0, w1, z, n=25):
    s = np.linspace(-1, 1, n); a = np.abs(s); t = np.clip(a / .30, 0, 1); x = np.sign(s) * np.where(a < .30, w1 * np.sin(t * np.pi / 2), w1 + (w0 - w1) * ((a - .30) / .70) ** .85); y = np.where(a < .30, y1 + .07 * (1 - np.cos(t * np.pi / 2)), y1 + .07 + (y0 - y1 - .07) * (a - .30) / .70); return np.c_[x, y, np.full(n, z)]
H_D = np.array([(.050 if k in (0, 1, 23, 24) else .058) - .008 * (k % 2) + (.066 if k in (8, 16) else 0) - (.028 if 9 <= k <= 15 else 0) - (.010 if k in (7, 17) else 0) for k in range(25)])
def tete_gilbert(racine):
    T = vide('tete', racine); V, F = sculpte(f_tete, (-.75, -1.25, -.6), (.75, .7, .65), .024)
    peau = Piece('tete_g', V, F, tc_tete, 62000, long_tete, sens_tete, T, chauve=lambda P: (pres(P, YE) < RE * 1.03) | (P[:, 1] < -1.075), meche=.6)
    nez = bosse('nez', (.064, .056, .050), M_NEZ, T, (0, -1.115, -.112), extra=f_nez); OR = []
    for c in (-1, 1):   # grandes oreilles nues, noires à pointe rose
        e = vide('oreille', T); e.location = (c * .27, .12, .27); Vo, Fo = sculpte(lambda P: np.maximum(smin(ell(P, (0, 0, .17), (.165, .048, .195)), ell(P, (0, .02, -.02), (.12, .08, .12)), .06), -ell(P, (0, -.085, .18), (.122, .070, .150))), (-.3, -.2, -.2), (.3, .2, .5), .016)
        t_or = lambda P: (1 + .45 * bruit(P, 11, 2) + .30 * bruit(P, 34, 5))[:, None] * mix(np.tile(np.array([.050, .036, .038]), (len(P), 1)), np.array([1.15, .72, .66]), lisse(.300, .345, P[:, 2] + .22 * np.abs(P[:, 0])) * .85) ; Piece('oreille_m', Vo, Fo, t_or, 5000, .014, lambda P: np.c_[P[:, 0], P[:, 0] * 0 + .2, P[:, 0] * 0 + .5], e, ray=.0018); OR.append((e, c))
    J = vide('machoire', T); J.location = (0, -.16, -.20)
    Vj, Fj = sculpte(lambda P: np.maximum(np.maximum(smin(ell(P, (0, -.38, -.05), (.132, .500, .068)), ell(P, (0, -.02, -.06), (.19, .24, .11)), .08), P[..., 2] + .012), -np.maximum(ell(P, (0, -.40, .0), (.115, .36, .045)), -.2 - P[..., 1] * 0 - 1)), (-.35, -.95, -.3), (.35, .3, .1), .017)
    def tj(P): k = lisse(-.040, -.018, P[:, 2]); return mix(np.tile(CREME * .95, (len(P), 1)), np.array([.55, .11, .11]), k)
    Piece('mach', Vj, Fj, tj, 15000, .036, (0, .6, -.4), J, chauve=lambda P: P[:, 2] > -.022)
    DH = dents(T, arc_dents(-.36, -1.035, .128, .058, -.190), H_D, -1); DB = dents(J, arc_dents(-.20, -.835, .115, .052, -.014), H_D * .92, 1)
    M_GO = matiere('gorge', (.20, .035, .035), .45, Coat_Weight=.4, Coat_Roughness=.2, Subsurface_Weight=.2, Subsurface_Radius=(.04, .01, .01)); grain(M_GO, 40, .5); gu = bosse('gueule', (.118, .44, .09), M_GO, T, (0, -.50, -.215)); lg = bosse('langue', (.070, .34, .024), M_LG, J, (0, -.38, -.004), extra=lambda V: np.c_[V[:, 0] * (1 - .25 * np.clip(-V[:, 1], 0, 1) ** 2), V[:, 1], V[:, 2] - .75 * np.exp(-(V[:, 0] / .16) ** 2) * (V[:, 2] > 0) + 1.6 * np.clip(-V[:, 1] - .55, 0, 1) ** 1.5])
    M_GE = matiere('gencive', (.50, .17, .165), .34, Coat_Weight=.5, Coat_Roughness=.15, Subsurface_Weight=.2, Subsurface_Radius=(.04, .015, .012)); grain(M_GE, 60, .3)
    for D_, A_, r_ in ((DH, arc_dents(-.30, -1.030, .124, .054, -.186, 25), .022), (DB, arc_dents(-.16, -.830, .112, .048, -.022, 25), .018)): maille('gencive', tuyau([tuple(p) for p in A_], ([0, .06, .94, 1], [.004, r_, r_, .004]), 70, 10), f_tuyau(70, 10), M_GE, D_)
    M = m_vibs(T); YX = [oeil(T, (c * YE[0], YE[1], YE[2]), RE, M_OG, c, .52, (.09, .08, .078), 1500, .014) for c in (-1, 1)]
    LD = maille('langue_pend', tuyau([(0, -.8, -.24), (0, -.9, -.27), (0, -.95, -.3), (0, -1, -.4)], ([0, 1], [.05, .05])), f_tuyau(), M_LG, T); LD.hide_render = True
    return dict(T=T, V=V, P=peau, nez=nez, OR=OR, J=J, gu=gu, lg=lg, YX=YX, LD=LD, DH=DH, DB=DB)
def f_nez(V): V = V.copy(); n_ = np.exp(-(((np.abs(V[:, 0]) - .55) / .20) ** 2 + ((V[:, 2] + .10) / .22) ** 2)) * (V[:, 1] < 0); V[:, 1] += .55 * n_; V[:, 1] += .25 * np.exp(-(V[:, 0] / .10) ** 2) * (V[:, 1] < 0); return V
def m_vibs(T):
    rv = np.random.default_rng(9)
    for c in (-1, 1):
        for k in range(11): a0 = V3(c * (.10 + .06 * rv.random()), -.80 + .16 * rv.random(), -.12 - .05 * rv.random()); d0 = V3(c * (.9 + .3 * rv.random()), .10 + .5 * rv.random(), -.35 + .7 * rv.random()); l0 = .24 + .26 * rv.random(); tube('vib', [a0, a0 + d0 * l0 * .5, a0 + d0 * l0 + V3(0, .04, -.05)], .0010, M_VIB if k % 3 else M_LEVRE, T)
def expression(G, t, sortie=(0, -.26, -.03), ouvre=0, lat=0, joie=0, peur=0, clig=0, lx=0, lz=0, vitreux=0, langue=0, grav=(0, 0, -1), oreille=0, plisse=0, bave=0, gauche=None):
    T, V0, YX = G['T'], G['V'], G['YX']; V = V0.copy(); s = np.sign(V[:, 0]); Q = np.abs(V[:, 0])
    g = np.exp(-(((Q - .21) / .14) ** 2 + ((V[:, 1] + .22) / .22) ** 2 + ((V[:, 2] + .12) / .14) ** 2)); V[:, 2] += g * .055 * joie; V[:, 0] += s * g * .035 * joie
    b = np.exp(-(((Q - .20) / .12) ** 2 + ((V[:, 2] - .20) / .08) ** 2)) * (V[:, 1] < 0); V[:, 2] += b * (.05 * peur - .045 * plisse); mu = lisse(-.35, -.9, V[:, 1]); V[:, 2] += mu * (.050 * ouvre + .02 * plisse); V[:, 0] += mu * .02 * lat; G['P'].pose(V)
    G['nez'].location = (.02 * lat, -1.115, -.112 + .050 * ouvre + .02 * plisse); G['J'].rotation_euler = (-.028 + .65 * ouvre, 0, .05 * lat); G['gu'].scale = (1, 1 - .62 * ouvre, .5 + 1.1 * ouvre); G['gu'].location = (0, -.50 + .24 * ouvre, -.215 - .09 * ouvre)
    G['lg'].rotation_euler = (-.12 * ouvre, 0, 0); kd = .12 + .88 * float(lisse(.03, .20, ouvre))
    for o, z0 in ((G['DH'], -.200), (G['DB'], -.014)): o.scale = (1, 1, kd); o.location = (0, 0, z0 * (1 - kd))   # les dents ne sortent que gueule ouverte
    G['DH'].rotation_euler = (-.058 * ouvre - .02 * plisse, 0, 0)   # la gencive suit le museau qui se relève
    for o, c in G['OR']: k = E(oreille, (0, 0), (.1, 1), (.22, -.3), (.35, .5), (.5, 0)) if oreille > 0 else 0; o.rotation_euler = (.10 + .25 * k - .55 * peur + .04 * math.sin(2.5133 * t + c), c * (.50 + .25 * peur), c * .42)
    for O in YX:
        c = O[3]; cl = clig if gauche is None or c > 0 else gauche; h = (1 + .10 * peur - .10 * joie - .45 * plisse) * (1 - cl); regard(O, lx - c * .10, lz + vitreux * .55, max(0, h * (1 - .30 * vitreux)), (1 - .34 * joie - .3 * plisse) * (1 - .55 * cl))
    if langue > .01:
        gr = V3(*grav); p0 = V3(.03 * lat, -.72, -.215); sort = V3(*sortie) - V3(0, 0, .10 * ouvre); lat_ = gr - V3(0, gr[1], 0); L = langue; tr = .02 * math.sin(2.5133 * t); P = [p0, p0 + sort * .55 * L + lat_ * .015, p0 + (sort + V3(tr, 0, 0)) * L + lat_ * .10 * L, p0 + (sort * 1.05) * L + lat_ * .24 * L + V3(0, tr, 0), p0 + sort * 1.0 * L + lat_ * .36 * L + V3(0, tr, 0)]
        P = G['langue_sol'](P, L) if G.get('langue_sol') else P
        ax = np.cross(lat_, V3(0, -1, 0)); n_ = np.linalg.norm(ax); bouge(G['LD'], tuyau(P, ([0, .3, .75, .93, 1], [.045, .054, .058, .042, .01]), ecr=(1, .26), up=V3(0, -1, 0) * .4 + V3(*(-lat_)) * .9)); G['LD'].hide_render = False; G['lg'].hide_render = True; G['bout'] = P[-1]
    else: G['LD'].hide_render = True; G['lg'].hide_render = False

def main_rose(parent, taille=1., pied=False):   # paume et cinq doigts nus
    dg = [(-.075, -.02, -.75, .10), (-.045, -.085, -.28, .135), (0, -.10, 0, .145), (.045, -.085, .28, .135), (.075, -.02, .75, .10)]
    def f(P):
        d = ell(P, (0, -.01, 0), (.088, .105, .042))
        for x, y, a, l in dg:
            u = V3(math.sin(a), -math.cos(a), 0); a0 = V3(x, y, 0); m_ = a0 + u * l * .55 + V3(0, 0, .018); b0 = a0 + u * l + V3(0, 0, -.022)
            for p, q, r0, r1 in ((a0, m_, .030, .026), (m_, b0, .026, .022)): pa, ba = P - p, q - p; h = np.clip((pa @ ba) / (ba @ ba), 0, 1); d = smin(d, np.linalg.norm(pa - h[..., None] * ba, axis=-1) - (r0 + (r1 - r0) * h), .022)
        return d
    if 'main' not in SPH: SPH['main'] = sculpte(f, (-.28, -.32, -.12), (.28, .16, .12), .0105)
    V, F = SPH['main']; e = vide('main', parent); o = maille('main_m', V * taille, F, M_ROSE, e)
    for x, y, a, l in dg: g = griffe(e); u = V3(math.sin(a), -math.cos(a), 0); g.location = (V3(x, y, 0) + u * (l + .012) + V3(0, 0, -.018)) * taille; g.rotation_euler = (.5, 0, a); g.scale = (.62 * taille,) * 3; g.data.materials[0] = M_OS
    return e
def repere(av, dess):   # matrice : -Y vers av, Z vers dess
    y = -V3(*av) / np.linalg.norm(av); z = V3(*dess) - y * np.dot(dess, y); z /= np.linalg.norm(z); x = np.cross(y, z); return Matrix((x, y, z)).transposed()
RBg, RJg = ([0, .25, .6, .85, 1], [.17, .145, .105, .080, .070]), ([0, .4, .7, .88, 1], [.27, .235, .155, .100, .085])
def noir_g(P): return np.tile(ANTH, (len(P), 1)) * (.8 + .9 * hz(P) ** 3 * 2)[:, None]
def f_corps(P):
    return smin(smin(ell(P, (0, .06, .56), (.70, .66, .60)), ell(P, (0, .04, 1.06), (.47, .43, .46)), .28), ell(P, (0, -.10, .60), (.52, .56, .44)), .2)
def tc_corps(P): k = lisse(.95, 1.35, P[:, 2] + bruit(P, 6) * .05) * lisse(.15, -.15, P[:, 1]) * .8 + lisse(-.30, -.55, P[:, 1]) * lisse(.35, .1, np.abs(P[:, 0])) * .45; return mix(gris(P), CREME * .92, np.clip(k, 0, 1))
class Gilbert:   # assis, debout sur ses fesses, ou couché : tout le corps tourne autour de « racine »
    def __init__(s):
        s.r = vide('racine'); s.G = tete_gilbert(s.r); s.Vc, Fc = sculpte(f_corps, (-1.05, -1.05, -.35), (1.05, 1.05, 1.8), .038)
        s.C = Piece('corps_g', s.Vc, Fc, tc_corps, 60000, lambda P: .175 - .05 * lisse(.9, 1.4, P[:, 2]) - .05 * lisse(-.3, -.6, P[:, 1]), lambda P: np.c_[P[:, 0] * .6, P[:, 1] * .4, np.full(len(P), -1.)], s.r, meche=1.25, couche=.68, sale=.4)
        s.B = [Piece('bras_g', membre((c * .36, -.05, 1.20), (c * .60, -.40, .95), (c * .2, -.7, 1.0), RBg), FM, noir_g, 11000, .062, (0, -.6, -.5), s.r) for c in (-1, 1)]; s.M = [main_rose(s.r, 1.12) for c in (-1, 1)]
        s.L = [Piece('jambe_g', membre((c * .34, -.10, .30), (c * .56, -.52, .34), (c * .52, -.86, .16), RJg), FM, lambda P: mix(gris(P), noir_g(P), lisse(-.35, -.60, P[:, 1])), 13000, .085, (0, -.5, -.6), s.r) for c in (-1, 1)]; s.F = [main_rose(s.r, 1.45) for c in (-1, 1)]
        s.Q = maille('queue_g', tuyau([(0, .5, .2), (0, 1, .1), (1, 1, .1), (1, 0, .1)], ([0, 1], [.1, .03])), f_tuyau(), M_QUEUE); teinte_queue(s.Q); s.brosse = 0
    def pose(s, t, q, pos=(0, 0), mains=None, pieds=None, tete=None, queue='sol', souffle=1., expr={}, leve=0, penche=0, amp=.014, pieds_rot=0, long=0):
        """q : quaternion du corps ; mains : cibles (g, d) dans le repère du corps ; tete : (position, rotation)"""
        re = math.sin(2 * math.pi * t / 2.5) * souffle; V = s.Vc.copy(); g_ = np.exp(-(((V[:, 2] - .62) / .38) ** 2)); V[:, :2] *= 1 + (amp * re * g_)[:, None]; V[:, 0] += penche * V[:, 2] ** 1.5 * .25
        etire = lambda z: z * (1 + .52 * long)   # couché : le corps s'allonge et s'amincit
        if long: zz = V[:, 2].copy(); fin = 1 - long * (.36 * np.exp(-((zz - .50) / .55) ** 2) + .10); V[:, 0] *= fin; V[:, 1] = V[:, 1] * fin + .05 * long; V[:, 2] = etire(zz) - .10 * long * lisse(.35, 0, zz)
        s.C.pose(V)
        mains = mains or ((-.22, -.62, .92), (.22, -.62, .92)); loc, rot = tete or ((0, -.12, 1.60), (0, 0, 0)); loc = V3(loc[0], loc[1], etire(loc[2]) - .06 * long) + V3(penche * .5, 0, .012 * re); s.G['T'].location = loc; s.G['T'].scale = (.84,) * 3; s.G['T'].rotation_euler = rot
        for i, c in enumerate((-1, 1)):
            m = V3(mains[i][0], mains[i][1], etire(mains[i][2])); ep = V3(c * (.34 - .06 * long) + penche * .3, -.06, etire(1.17) + .008 * re); mil = (ep + m) / 2 + V3(c * .20, .10, -.16); D = np.linalg.norm(m - ep); mil = mil if D < .95 else (ep + m) / 2 + V3(c * .08, .03, -.05); s.B[i].pose(membre(ep, mil, m, RBg)); av = m - mil; av /= np.linalg.norm(av); dess = V3(*mains[i][3:6]) if len(mains[i]) > 3 else V3(0, -.3, 1); s.M[i].matrix_basis = Matrix.Translation(Vector(m + av * .05)) @ repere(av, dess).to_4x4()
            p = V3(*(pieds[i] if pieds else (c * .50, -.88, .15))); h = V3(c * (.34 - .10 * long), -.10, .30); mi = (h + p) / 2 + V3(c * .12, .02 - .16 * long, .12 * (1 - long)); s.L[i].pose(membre(h, mi, p, RJg)); a_ = V3(c * .20, -.75 + .25 * long, .62 * (1 - long) - .75 * long - pieds_rot * (1 - long)); s.F[i].matrix_basis = Matrix.Translation(Vector(p + a_ * .10)) @ repere(a_ + V3(0, 0, .04 * math.sin(5.0265 * t + c)), (0, .7, .75)).to_4x4()
        s.r.rotation_mode = 'QUATERNION'; s.r.rotation_quaternion = q; R = np.array(q.to_matrix()); bas = min((np.vstack([V[::7] * .98, s.G['V'][::9] @ np.array(Euler(rot).to_matrix()).T + loc, V3(*(pieds[0] if pieds else (0, -.88, .08))) [None], np.array([V3(m_[0], m_[1], etire(m_[2])) for m_ in mains])]) @ R.T)[:, 2]); sol = float(relief(pos[0], pos[1])); s.r.location = (pos[0], pos[1], sol - bas - .035 + leve); M = Matrix.Translation(s.r.location) @ q.to_matrix().to_4x4(); s.mat = M
        g3 = np.array(q.to_matrix().transposed() @ Vector((0, 0, -1))); g3 = np.array(Euler(rot).to_matrix().transposed() @ Vector(g3)); expression(s.G, t, grav=g3, **expr)
        # queue : part du corps puis traîne par terre
        b = np.array(M @ Vector((0, .46, .22))); b1 = np.array(M @ Vector((0, .82, .16))); couche = min(1, max(0, (1 - (M.to_3x3() @ Vector((0, 0, 1))).z)))
        w = .10 * math.sin(2.5133 * t); as_ = [(.55, 1.12, 0), (1.12, .92, 0), (1.46, .32, 0), (1.42, -.30 + w, .02), (1.12, -.58 + 1.4 * w, .10 + .05 * math.sin(2.5133 * t + 1))]; co_ = [(.45, .95, 0), (.95, 1.0, 0), (1.55, .70, 0), (2.05, .75, 0), (2.45, .45, .0)]
        P = [b, b1 * (1 - .5 * couche) + .5 * couche * np.array([b[0] + .2, b[1] + .45, max(.09, b[2] * .5)])]
        for k, (u, v) in enumerate(zip(as_, co_)): x, y, z = np.array(u) * (1 - couche) + np.array(v) * couche; x, y = x + pos[0], y + pos[1]; P.append(np.array([x, y, float(relief(x, y)) + .085 - .012 * k + z]))
        P[1][2] = max(P[1][2], float(relief(P[1][0], P[1][1])) + .11); bouge(s.Q, tuyau(P, ([0, .1, .4, .75, 1], [.115, .098, .070, .044, .016])))
qz = lambda a: Matrix.Rotation(a, 3, 'Z').to_quaternion()
Q_COTE = lambda lacet=0: qz(lacet) @ Matrix.Rotation(-math.pi / 2, 3, 'Y').to_quaternion()
Q_DOS = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0))).to_quaternion()   # sur le dos, la tête à gauche, les pattes en l'air

# ============================================================ QUATRE PATTES (Gilbert et renard)
class Quad:
    def __init__(s, sp):
        s.sp = sp; s.q = vide('quad'); s.V, F = sculpte(sp['f'], *sp['boite'], sp['pas']); s.C = Piece('corps_q', s.V, F, sp['teinte'], sp['nb'], sp['long'], lambda P: np.c_[P[:, 0] * .4, np.full(len(P), .75), -.50 - .3 * (P[:, 2] < sp['zb'])], s.q, couche=.72, meche=1.15, sale=.35); s.J = []
        for x, y, z, ph, av in sp['hanches']:
            J = Piece('patte_q', sp['jambe'](V3(x, y, z), V3(x, y - .04, sp['zp']), av) if 'jambe' in sp else membre((x, y, z), (x, y + (.07 if av else -.10), z * .5), (x, y - .04, sp['zp']), sp['ra'] if av else sp['rr']), FM, sp['tp'], 9000, sp['lp'], (0, .35, -.7), s.q); s.J.append((J, sp['pied'](), x, y, z, ph, av))
        s.tete = None
    def pose(s, t, dep, cap, vit, tete_l, bouge_corps=1.):
        sp = s.sp; CY, AP = sp['cycle'], .64; CAP = math.radians(cap); DIR = V3(math.sin(CAP), -math.cos(CAP), 0); q0 = V3(*dep, 0) + DIR * vit * t; ph = t / CY if vit else 0; w = 2 * math.pi * ph; k_ = 1 if vit else 0; sol = float(relief(q0[0], q0[1])); q0 = q0 + V3(0, 0, sol + sp['haut']); PAS = vit * CY
        def monde(p, q): c_, s_ = math.cos(CAP), math.sin(CAP); return V3(p[0] * c_ - p[1] * s_, p[0] * s_ + p[1] * c_, p[2]) + q
        haut = sp['ec'] * .022 * math.sin(2 * w + .6) * k_; lac = .05 * math.sin(w - .5) * k_; re = math.sin(2 * math.pi * t / 1.9); s.q.location = q0 + V3(0, 0, haut); s.q.rotation_euler = (.018 * math.sin(2 * w) * k_, .06 * math.sin(w + .4) * k_, CAP + lac)
        V = s.V.copy(); V[:, 0] += k_ * .05 * sp['ec'] * np.sin(w - V[:, 1] * 1.1) * lisse(-1.2, 1.0, V[:, 1]); V[:, 0] *= 1 + .012 * re * np.exp(-((V[:, 1]) / .5) ** 2); s.C.pose(V); s.q.update_tag(); cq, sq = math.cos(-CAP - lac), math.sin(-CAP - lac)
        for J, e_, x, y, z, f, av in s.J:
            k = (ph + f) % 1; n_ = math.floor(ph + f)
            au_sol = lambda nn: monde((x * .88, y - .05, 0), V3(*dep, 0) + DIR * vit * ((nn + AP / 2 - f) * CY))
            if not k_: p = monde((x * .95, y - .03 + (.10 if x > 0 else -.05) * sp['ec'], 0), V3(*dep, 0)); lev = bas = 0
            elif k < AP: p = au_sol(n_); lev = 0; bas = lisse(.80 * AP, AP, k) * .55
            else: u = (k - AP) / (1 - AP); m_ = u * u * (3 - 2 * u); p = au_sol(n_) * (1 - m_) + au_sol(n_ + 1) * m_; lev = math.sin(math.pi * u) ** .9 * sp['lev']; bas = .55 * (1 - u) - .35 * math.sin(math.pi * u) * (1 - u)
            p = p + V3(0, 0, float(relief(p[0], p[1])) + lev + .03 * bas); e_.location = p; e_.rotation_euler = (bas, 0, CAP); l = p - np.array(s.q.location); lo = V3(l[0] * cq - l[1] * sq, l[0] * sq + l[1] * cq, l[2]) + V3(0, .04, sp['zp']); a = V3(x, y, z); fl = lev * 1.1; mil = (a + lo) / 2 + V3(0, (sp['ec'] * .08 + fl) if av else -(sp['ec'] * .16 + fl), .02); J.pose(sp['jambe'](a, lo, av, bas, lev) if 'jambe' in sp else membre(a, mil, lo, sp['ra'] if av else sp['rr']))
        s.monde = lambda p: monde(p, q0 + V3(0, 0, haut)); s.w, s.CAP, s.lac = w, CAP, lac; s.tete_l = tete_l
def pied_rose(ech):
    def f(): e = vide('pas'); m = main_rose(e, ech); m.location = (0, 0, .045); return e
    return f
cote_ = lambda P: np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
SP_G = dict(f=lambda P: smin(smin(smin(smin(smin(ell(P, (0, .16, .70), (.40, .80, .36)), ell(P, (0, .60, .68), (.40, .42, .39)), .2), ell(P, (0, -.42, .66), (.32, .46, .33)), .2), ell(P, (0, -.84, .72), (.23, .38, .235)), .18), ell(cote_(P), (.23, -.44, .52), (.13, .18, .24)), .12), ell(cote_(P), (.25, .60, .50), (.15, .25, .26)), .12), boite=((-.8, -1.4, .05), (.8, 1.3, 1.3)), pas=.036, teinte=lambda P: mix(gris(P), CREME * .9, np.clip(lisse(-.62, -.95, P[:, 1]) + lisse(.5, .3, P[:, 2]) * .4, 0, 1)), nb=62000, long=.165, zb=.5,
 hanches=((-.25, -.42, .52, .25, 1), (.25, -.42, .52, .75, 1), (-.29, .62, .50, 0, 0), (.29, .62, .50, .5, 0)), zp=.09, ra=([0, .4, .8, 1], [.17, .13, .085, .065]), rr=([0, .4, .8, 1], [.24, .17, .09, .07]), tp=noir_g, lp=.055, pied=pied_rose(1.15), cycle=.80, haut=.03, ec=.7, lev=.11)

# ============================================================ RENARD
ORANGE = np.array([.60, .195, .036]); NOIRR = np.array([.028, .020, .018])
def roux(P): return ORANGE * (.72 + .5 * hz(P))[:, None] * (1 + .15 * bruit(P, 6))[:, None]
YR, RR = np.array([.175, -.365, .070]), .070
def f_tr(P):
    Q = np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1); d = ell(P, (0, .06, .02), (.37, .44, .33)); d = smin(d, ell(Q, (.24, .0, -.12), (.20, .28, .19)), .14); d = smin(d, ell(P, (0, -.46, -.11), (.155, .40, .140)), .14); d = smin(d, ell(P, (0, -.80, -.145), (.088, .25, .080)), .10)
    d = smin(d, ell(Q, (.155, -.27, .145), (.07, .10, .030)), .06)
    d = np.maximum(d, -(np.linalg.norm(Q - YR, axis=-1) - RR * .93)); return np.maximum(d, -np.maximum(ell(P, (0, -.60, -.28), (.105, .42, .12)), P[..., 2] + .215))
def tc_tr(P): c = roux(P); b = bruit(P, 9) * .03; k = np.maximum(lisse(-.09, -.16, P[:, 2] + b - .10 * lisse(-.3, -.8, P[:, 1])), 0) * lisse(.35, .0, P[:, 1]); c = mix(c, CREME, k); return mix(mix(c, np.array([.030, .018, .014]), lisse(.115, .080, pres(P, YR)) * .95), np.array([.10, .050, .030]), lisse(.10, .04, np.abs(np.abs(P[:, 0]) - .10 - .10 * lisse(-.75, -.45, P[:, 1]))) * lisse(-.80, -.62, P[:, 1]) * lisse(-.40, -.52, P[:, 1]) * lisse(-.18, -.08, P[:, 2]) * .55)
class Renard(Quad):
    def __init__(s):
        def teinte(P): return mix(roux(P), CREME * .95, np.clip(lisse(1.62, 1.40, P[:, 2] - .15 * (P[:, 1] < -.7)) * .8 * np.maximum(lisse(.30, .12, np.abs(P[:, 0])), lisse(-.92, -1.05, P[:, 1])) + lisse(-1.02, -1.22, P[:, 1]) * lisse(2.1, 1.9, P[:, 2]), 0, 1))
        def tp(P): return mix(roux(P), np.tile(NOIRR, (len(P), 1)), lisse(1.05, .80, P[:, 2]))
        def pied(): e = vide('pas'); V, F = sculpte(lambda P: np.maximum(smin(ell(P, (0, -.05, .07), (.13, .19, .09)), ell(P, (0, .03, .14), (.11, .12, .13)), .06), -P[..., 2]), (-.25, -.35, -.05), (.25, .3, .35), .02); Piece('pied_r', V, F, lambda P: np.tile(NOIRR, (len(P), 1)), 5000, .04, (0, -.4, -.4), e); return e
        cote_ = lambda P: np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
        super().__init__(dict(f=lambda P: smin(smin(smin(smin(ell(P, (0, .0, 1.72), (.42, .95, .42)), ell(P, (0, -.72, 1.74), (.41, .44, .50)), .2), ell(P, (0, .72, 1.70), (.40, .42, .42)), .2), ell(cote_(P), (.225, -.68, 1.28), (.185, .23, .44)), .14), ell(cote_(P), (.25, .74, 1.26), (.20, .30, .46)), .14), boite=((-.8, -1.4, .7), (.8, 1.4, 2.5)), pas=.044, teinte=teinte, nb=62000, long=.16, zb=1.5, hanches=((-.23, -.70, 1.45, .25, 1), (.23, -.70, 1.45, .75, 1), (-.25, .74, 1.50, 0, 0), (.25, .74, 1.50, .5, 0)), zp=.12, ra=([0, .3, .6, .85, 1], [.24, .17, .11, .095, .09]), rr=([0, .3, .6, .85, 1], [.32, .22, .12, .095, .09]), tp=tp, lp=.055, pied=pied, cycle=1.05, haut=0., ec=1.3, lev=.24))
        T = s.T = vide('tete_r'); s.Vt, F = sculpte(f_tr, (-.75, -1.15, -.6), (.75, .7, .6), .024); s.TP = Piece('tete_r', s.Vt, F, tc_tr, 56000, lambda P: .078 * (1 - .74 * np.maximum(lisse(-.3, -.75, P[:, 1]), lisse(.22, .11, pres(P, YR)))) + .13 * lisse(.30, .50, np.abs(P[:, 0])) * lisse(.12, -.15, P[:, 2]) * lisse(-.35, -.05, P[:, 1]), lambda P: (P - V3(0, -.95, -.05)) + V3(0, .45, -.12), T, chauve=lambda P: (pres(P, YR) < RR * 1.03) | (np.linalg.norm(P - V3(0, -1.045, -.115), axis=1) < .055), meche=.6)
        s.nez = bosse('truffe', (.058, .050, .045), M_TRUFFE, T, (0, -1.045, -.115), extra=lambda V: V); s.O = []
        for c in (-1, 1):
            e = vide('oreille', T); e.location = (c * .235, .10, .26); Vo, Fo = sculpte(lambda P: np.maximum(np.maximum(ell(P, (0, 0, .0), (.215, .085, .60)), -P[..., 2] - .10), -ell(P, (0, -.095, .02), (.150, .085, .46))), (-.3, -.2, -.2), (.3, .2, .7), .018)
            Piece('oreille_r', Vo, Fo, lambda P: mix(mix(roux(P), np.tile(CREME * .8, (len(P), 1)), (P[:, 1] < -.015) * lisse(.19, .10, np.abs(P[:, 0]))), np.tile(NOIRR, (len(P), 1)), lisse(.30, .42, P[:, 2]) * (P[:, 1] > -.03)), 8000, .055, (0, .1, 1), e); s.O.append((e, c))
        J = s.MJ = vide('mach_r', T); J.location = (0, -.16, -.21); Vj, Fj = sculpte(lambda P: np.maximum(smin(ell(P, (0, -.36, -.04), (.090, .44, .052)), ell(P, (0, -.0, -.07), (.17, .24, .11)), .08), P[..., 2] + .012), (-.35, -.85, -.3), (.35, .3, .1), .018); Piece('mach', Vj, Fj, lambda P: mix(np.tile(CREME, (len(P), 1)), np.array([.03, .02, .02]), lisse(-.03, -.014, P[:, 2])), 13000, .038, (0, .6, -.4), J, chauve=lambda P: P[:, 2] > -.02)
        bosse('gueule', (.085, .38, .06), M_BOUCHE, T, (0, -.46, -.23)); mi = m_iris('oeil_r', (.34, .150, .028), (.050, .022, .008), pup=.44, blanc=(.05, .03, .02)); s.YX = [oeil(T, (c * YR[0], YR[1], YR[2]), RR, mi, c, .50, (.05, .030, .020), 1600, .012) for c in (-1, 1)]
        rv = np.random.default_rng(4)
        for c in (-1, 1):
            for k in range(8): a0 = V3(c * (.08 + .05 * rv.random()), -.74 + .1 * rv.random(), -.15 - .04 * rv.random()); d0 = V3(c, .1 + .4 * rv.random(), -.3 + .6 * rv.random()); l0 = .2 + .2 * rv.random(); tube('vib', [a0, a0 + d0 * l0 * .5, a0 + d0 * l0 + V3(0, .03, -.05)], .0009, M_LEVRE, T)
        s.RC = ([0, .35, .7, 1], [.40, .335, .29, .30]); s.N = Piece('cou_r', membre((0, .25, 0), (0, 0, .5), (0, -.2, 1), s.RC), FM, lambda P: mix(roux(P), CREME * .95, lisse(-.05, -.22, P[:, 1] - .0) * 1.), 26000, .15, (0, .3, -1.), None)
        s.RQ = ([0, .15, .45, .8, .93, 1], [.10, .17, .27, .24, .14, .03]); s.K = Piece('queue_r', s.tq(0, 0, 0), FM, lambda P: roux(P), 26000, .17, (0, .9, -.3), None); u_ = np.repeat(U, NV)   # panache : bout blanc
        k_ = lisse(.74, .84, (u_[s.K.F[s.K.tri]] * s.K.bar).sum(1) + .03 * rng.normal(size=s.K.n)); c = mix(roux(s.K.R0), CREME, k_); s.K.h.attributes['teinte'].data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(s.K.n)].ravel().astype(np.float32))
    def tq(s, x, y, z): return membre((0, 0, 0), (.1, .7, -.3), (.2, 1.3, -.7), s.RQ)
    def joue(s, t, dep, cap, vit, tl=(0, -1.18, 2.72), rot=(0, 0, 0), lx=0, lz=0, clig=0, plisse=0, ouvre=0, oreille=0, abaisse=0):
        s.pose(t, dep, cap, vit, tl); T = s.T; p = s.monde(tl) + V3(0, 0, .02 * math.sin(2 * s.w - .6) * (vit > 0)); T.location = p; T.rotation_mode = 'XYZ'; T.rotation_euler = (Euler((0, 0, s.CAP + s.lac)).to_matrix() @ Euler(rot).to_matrix()).to_euler(); M = np.array(T.rotation_euler.to_matrix())
        b = s.monde((0, -.62, 1.86)); h = p + M @ V3(0, .17, -.10); s.N.ho.location = s.N.obj.location = (0, 0, 0); s.N.pose(cou(b, h, s.monde((0, -.98, 2.0 + .5 * (tl[2] - 2.72))), s.RC, s.monde((0, 1, 0)) - s.monde((0, 0, 0))))
        q0 = s.monde((0, 1.02, 1.86)); q1 = s.monde((.12 * math.sin(s.w) + .06 * math.sin(1.6 * t), 1.55, 1.30)); q2 = s.monde((.25 * math.sin(s.w - .8) + .16 * math.sin(1.6 * t - .7), 2.35, .72 + .06 * math.sin(1.6 * t))); s.K.pose(membre(q0, q1, q2, s.RQ))
        V = s.Vt.copy(); Q = np.abs(V[:, 0]); mu = lisse(-.40, -.85, V[:, 1]); V[:, 2] += mu * (.035 * plisse + .03 * ouvre); br = np.exp(-(((Q - .20) / .13) ** 2 + ((V[:, 2] - .23) / .09) ** 2)) * (V[:, 1] < 0); V[:, 2] -= br * .05 * plisse; ri = np.exp(-((Q / .10) ** 2 + ((V[:, 1] + .55) / .16) ** 2)) * (V[:, 2] > -.1); V[:, 2] += ri * .022 * plisse * np.sin(V[:, 1] * 46); s.TP.pose(V)
        s.nez.location = (0, -1.045, -.115 + .035 * plisse + .03 * ouvre); s.MJ.rotation_euler = (.01 + .45 * ouvre, 0, 0)
        for o, c in s.O: k = E(oreille, (0, 0), (.1, 1), (.22, -.3), (.35, .5), (.5, 0)) if oreille > 0 else 0; o.rotation_euler = (.05 + .2 * k - .75 * abaisse, c * (.20 + .45 * abaisse), c * (-.12 + .4 * abaisse))
        for O in s.YX: c = O[3]; regard(O, lx - c * .08, lz, max(0, (.80 - .40 * plisse) * (1 - clig)), (.55 - .35 * plisse) * (1 - .5 * clig))
def cou(p0, p2, p1, ray, arr):   # cou du renard : le repère reste stable quand il baisse la tête
    u = U[:, None]; pc = 2 * p1 - (p0 + p2) / 2; pc = p1; C = (1 - u) ** 2 * p0 + 2 * u * (1 - u) * pc + u * u * p2; T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); B = np.tile(arr / np.linalg.norm(arr), (NU, 1)); B -= (B * T_).sum(1, keepdims=True) * T_; B /= np.linalg.norm(B, axis=1, keepdims=True) + 1e-9; A = np.cross(T_, B); r = np.interp(U, *ray); r = np.maximum(r * np.sqrt(np.clip(1 - (np.clip(.10 - U, 0, 1) / .10) ** 2, 0, 1)) * np.sqrt(np.clip(1 - (np.clip(U - .9, 0, 1) / .1) ** 2, 0, 1)), .004); a = np.linspace(0, 2 * np.pi, NV, endpoint=False)
    return (C[:, None] + r[:, None, None] * (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None])).reshape(-1, 3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gilbert_nature.py' if PLAN.startswith('n_') else 'gilbert_scene.py')).read())
