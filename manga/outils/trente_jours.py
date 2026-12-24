"""Écrit le script.json des épisodes de « 30 jours » : python3 outils/trente_jours.py 1"""
import json, sys
from pathlib import Path
V = lambda perso, texte, jeu, off=False: dict(perso=perso, texte=texte, jeu=jeu, **({'off': True} if off else {}))
A = lambda perso, expr, x, y, **k: dict(perso=perso, expr=expr, x=x, y=y, **k)
def G(id, decor, perso, expr, amb, texte, jeu, off=False, qui=None, **k):
    return dict(id=id, plan='gros', decor=decor, perso=perso, expr=expr, ambiance=amb, voix=V(qui or (perso if not off else 'NOAH'), texte, jeu, off), **k)
S = lambda id, decor, amb, voix, cam, acteurs, **k: dict(id=id, plan='scene', decor=decor, ambiance=amb, voix=voix, cam=cam, acteurs=acteurs, **k)
SMS = lambda id, heure, date, message, signature, fond='chambre', amb='menace', d=6.0: dict(id=id, plan='sms', ambiance=amb, duree=d, heure=heure, date=date, expediteur='Numéro masqué', fond=fond, message=message, signature=signature, sfx=[dict(nom='vibre', a=.6), dict(nom='vibre', a=1.4)])
TITRE = lambda id, jour: dict(id=id, plan='titre', jour=jour, duree=3.4, ambiance='choc', sfx=[dict(nom='impact', a=1.0)])
FIN = lambda id, perso, expr, jour: dict(id=id, plan='fin', duree=5, ambiance='fin', perso=perso, expr=expr, grand=f'J-{jour}', appel='Abonne-toi à PsychoSaga pour suivre le compte à rebours', sfx=[dict(nom='impact', a=0)])
IMPACT = lambda a=0: [dict(nom='impact', a=a)]
DEUX = [[0, 540, 1060, 1.15], [4.5, 540, 1020, 1.3]]

def ep01():
    return dict(serie='30 JOURS', numero=1, titre='J-30', suivant='Demain · Épisode 2 : J-29', rythme=1.12, plans=[
    S('p01', 'chambre', 'menace', V('NOAH', "Trois heures douze du matin. Je ne dormais pas. Je ne dors jamais vraiment.", '[tired, quiet, narrating]', True),
      [[0, 540, 1040, 1.4], [5, 540, 1000, 1.7]], [A('NOAH', 'fatigue', 540, 1830, pose='regardeTel')]),
    SMS('p02', '03:12', 'lundi 15 décembre', "Dans 30 jours, quelqu'un de ta classe va disparaître.\nToi seul peux l'empêcher.\nNe le dis à personne.", 'J-30', d=9.5),
    G('p03', 'chambre', 'NOAH', 'choc', 'menace', "Une blague. Forcément une blague. Pourtant… je n'ai plus fermé l'œil.", '[inner voice, uneasy]', True, effet='focus', onomato='ドクン'),
    TITRE('p04', 30),
    S('p05', 'lycee', 'calme', V('SARAH', "Noah ! Encore une nuit blanche ? T'as une tête de zombie !", '[cheerful, teasing]'), DEUX,
      [A('NOAH', 'fatigue', 380, 1830, pose='mainsPoches', regard=1), A('SARAH', 'joie', 1180, 1810, pistes=[[0, 'course', [700, 1810], 520, 'brasOuverts']], regard=-1)]),
    G('p06', 'lycee', 'NOAH', 'fatigue', 'calme', "Ça va. J'ai juste… mal dormi.", '[tired, evasive]'),
    G('p07', 'lycee', 'SARAH', 'sceptique', 'calme', "Menteur. Tu me le diras, hein ? Je te connais par cœur.", '[warm, a little worried]', cadrage='contre'),
    G('p07b', 'lycee', 'NOAH', 'sombre', 'tension', "Sarah me croirait. Elle me croit toujours. Et si c'était justement elle… la prochaine ?", '[inner voice, worried]', True),
    S('p08', 'classe', 'calme', V('MOREL', "On se calme ! Je vous présente Jade. Elle arrive en cours d'année, alors soyez sympas.", '[tired teacher, kind]'), [[0, 600, 1060, 1.1], [5, 600, 1030, 1.2]],
      [A('MOREL', 'neutre', 760, 1790, pose='presente', regard=-1), A('JADE', 'neutre', 420, 1810, pose='mainsPoches', regard=1)]),
    G('p09', 'classe', 'JADE', 'neutre', 'tension', "En cours d'année. Le matin même où le message est arrivé.", '[inner voice, suspicious]', True),
    S('p10', 'classe', 'tension', V('JADE', "C'est libre ? Merci… Noah.", '[calm, soft, mysterious]'), DEUX,
      [A('NOAH', 'neutre', 360, 1830, pose='assis', regard=1), A('JADE', 'ruse', 720, 1810, pose='repos', regard=-1)]),
    G('p11', 'classe', 'NOAH', 'choc', 'tension', "Attends. Comment tu connais mon prénom ?", '[surprised, whisper]'),
    G('p12', 'classe', 'JADE', 'ruse', 'tension', "C'est écrit sur ta trousse.", '[amused, cool]', cadrage='contre', onomato='ニヤ'),
    G('p13', 'classe', 'THEO', 'excite', 'famille', "Bienvenue, la nouvelle ! T'es dans la meilleure classe du lycée. Enfin… la plus bruyante !", '[joking, loud, cheerful]', onomato='ワッ'),
    G('p14', 'classe', 'LUCAS', 'ruse', 'tension', "Ferme-la, Théo. Personne ne rit à tes blagues.", '[mocking, cold]', cadrage='contre'),
    G('p15', 'classe', 'THEO', 'joie', 'famille', "Toi non. Mais toi, tu ne souris jamais !", '[laughing it off, cheeky]'),
    G('p15b', 'classe', 'MOREL', 'sceptique', 'tension', "Lucas. Théo. Ça suffit. Ouvrez vos cahiers.", '[firm, weary]'),
    dict(G('p16', 'classe', 'ILYES', 'neutre', 'tension', "Toute la classe a ri. Sauf Ilyès. Lui, il ne rit jamais. Il regarde.", '[inner voice, slow]', True, effet='ombre'), voix=dict(perso='NOAH', texte="Toute la classe a ri. Sauf Ilyès. Lui, il ne rit jamais. Il regarde.", dit="Toute la classe a ri. Sauf Ilyèsse. Lui, il ne rit jamais. Il regarde.", jeu='[inner voice, slow]', off=True)),
    S('p17', 'couloir', 'menace', V('LUCAS', "Tu te crois drôle, devant la nouvelle ?", '[threatening, low]'), [[0, 540, 1050, 1.25], [4, 540, 1020, 1.45]],
      [A('THEO', 'inquiet', 340, 1830, pose='recule', regard=1), A('LUCAS', 'sombre', 700, 1810, pose='pointe', regard=-1)], sfx=[dict(nom='impact', a=.2)], onomato='ガン'),
    G('p18', 'couloir', 'THEO', 'sourireTriste', 'menace', "Relax, Lucas… C'était pour rire.", '[nervous laugh, quiet]'),
    S('p19', 'couloir', 'tension', V('NOAH', "Trente élèves dans le couloir. Trente témoins. Et personne n'a bougé. Moi non plus.", '[inner voice, ashamed]', True), [[0, 540, 1080, 1.0], [5, 540, 1060, 1.1]],
      [A('SARAH', 'inquiet', 150, 1860, pose='mainsBouche', regard=1), A('NOAH', 'honte', 360, 1880, pose='mainsPoches', regard=1), A('THEO', 'inquiet', 560, 1800, pose='teteBasse'),
       A('LUCAS', 'ruse', 760, 1800, pose='brasCroises', regard=-1), A('ILYES', 'neutre', 960, 1860, pose='mainsPoches', regard=-1)]),
    S('p19b', 'couloir', 'tension', V('FAURE', "Qu'est-ce qui se passe, ici ? Tout le monde en cours. Maintenant.", '[stern, cold, authoritative]'), [[0, 540, 1060, 1.1], [4, 540, 1030, 1.25]],
      [A('FAURE', 'sceptique', 1200, 1800, pistes=[[0, 'marche', [720, 1800], 300, 'repos']], regard=-1), A('LUCAS', 'neutre', 380, 1810, pose='mainsPoches', regard=1)]),
    G('p19c', 'couloir', 'FAURE', 'sceptique', 'menace', "Elle n'a rien vu. Ou elle n'a pas voulu voir.", '[inner voice, bitter]', True, cadrage='contre'),
    dict(id='p20', plan='technique', ambiance='calme', etiquette='PSYCHO', numero=1, nom="L'EFFET DU TÉMOIN", illustration='temoin', pad=1.2,
         points=["Plus il y a de témoins, moins chacun se sent responsable.", "Tout le monde attend que quelqu'un d'autre réagisse… et personne ne bouge.", "Pour le briser : agir le premier, ou désigner quelqu'un. « Toi, va chercher un adulte. »"],
         voix=V('NOAH', "Ça s'appelle l'effet du témoin. Plus on est nombreux à voir, moins chacun se sent obligé d'agir. Tout le monde attend… que quelqu'un d'autre le fasse.", '[calm, explanatory]', True)),
    S('p21', 'couloir', 'tension', V('NOAH', "Sarah… Il faut que je te montre un truc. Cette nuit, j'ai reçu…", '[hesitant, low]'), DEUX,
      [A('NOAH', 'inquiet', 380, 1830, pose='regardeTel', regard=1), A('SARAH', 'inquiet', 700, 1810, pose='repos', regard=-1)]),
    SMS('p22', '10:24', 'lundi 15 décembre', "J'ai dit : personne.\nJe te vois, Noah.", 'J-30', fond='couloir', d=8.0),
    G('p23', 'couloir', 'NOAH', 'choc', 'choc', "Il me voyait. Là. Maintenant. Quelqu'un dans ce couloir.", '[inner voice, scared, quick]', True, effet='focus', onomato='ドン', sfx=IMPACT()),
    dict(id='p24', plan='planche', ambiance='menace', voix=V('NOAH', "Jade, sur son téléphone. Ilyès, qui me fixait. Lucas… qui souriait.", '[inner voice, tense]', True), cases=[
        dict(poly=[[30, 140], [1050, 140], [1050, 680], [30, 780]], debut=0, scene=dict(decor='couloir', cam=[[0, 540, 980, 2.2]], acteurs=[A('JADE', 'neutre', 540, 1790, pose='regardeTel')]), dx=-1),
        dict(poly=[[30, 820], [1050, 720], [1050, 1260], [30, 1300]], debut=1.4, scene=dict(decor='couloir', cam=[[0, 540, 960, 2.4]], acteurs=[A('ILYES', 'sombre', 540, 1790)]), dx=1),
        dict(poly=[[30, 1340], [1050, 1300], [1050, 1880], [30, 1880]], debut=2.8, scene=dict(decor='couloir', cam=[[0, 540, 960, 2.4]], acteurs=[A('LUCAS', 'ruse', 540, 1790, pose='brasCroises')]), dy=1, focus=True)]),
    G('p25', 'couloir', 'SARAH', 'inquiet', 'tension', "Noah ? Tu voulais me montrer quoi ?", '[worried, gentle]'),
    G('p26', 'couloir', 'NOAH', 'sombre', 'tension', "Rien. Laisse tomber.", '[cold, scared]'),
    S('p27', 'toitNuit', 'menace', V('NOAH', "Le soir, j'ai regardé la photo de classe. Vingt-huit visages. L'un d'eux allait disparaître.", '[inner voice, quiet, heavy]', True),
      [[0, 540, 1040, 1.2], [5, 540, 1000, 1.45]], [A('NOAH', 'triste', 540, 1830, pose='regardeTel')]),
    dict(id='p28', plan='photo', fond='toitNuit', ambiance='menace', duree=5.0, legende='Terminale B — photo de classe', figee=1.0, sfx=[dict(nom='impact', a=1.0)],
         scene=dict(decor='lycee', cam=[[0, 540, 1080, 1.0]], acteurs=[A('LUCAS', 'ruse', 160, 1830, pose='brasCroises'), A('SARAH', 'joie', 330, 1850), A('NOAH', 'fatigue', 480, 1860, pose='mainsPoches'),
             A('THEO', 'joie', 630, 1850, pose='brasLeves'), A('JADE', 'neutre', 790, 1850, pose='mainsPoches'), A('ILYES', 'neutre', 950, 1840, pose='mainsPoches')])),
    G('p28b', 'toitNuit', 'NOAH', 'determine', 'tension', "Alors j'ai répondu. Trois mots : « Qui es-tu ? »", '[inner voice, determined]', True),
    SMS('p28c', '23:41', 'lundi 15 décembre', "Quelqu'un qui n'a pas su l'empêcher, la dernière fois.", '?', fond='toitNuit', d=9.0),
    G('p28d', 'toitNuit', 'NOAH', 'choc', 'menace', "La dernière fois ? Ça… ça s'était déjà produit ?", '[shocked, whisper]', effet='focus', onomato='ゾク'),
    SMS('p29', '23:59', 'lundi 15 décembre', "Indice n°1 :\ncelui qui va disparaître rit plus fort que tous les autres.", 'J-29', fond='toitNuit', d=9.5),
    G('p30', 'classe', 'THEO', 'joie', 'choc', "Plus fort que tous les autres… Théo ?", '[inner voice, shocked, whisper]', True, effet='focus', final=True, pad=2.2),
    FIN('p31', 'THEO', 'sourireTriste', 29),
    ])


# ---------- outils communs aux épisodes 2 à 30 ----------
import datetime
JOURS_FR = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']; MOIS_FR = ['', 'janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
def date_j(j):
    d = datetime.date(2026, 12, 15) + datetime.timedelta(days=30 - j); return f"{JOURS_FR[d.weekday()]} {d.day} {MOIS_FR[d.month]}"
def N(texte, jeu='[inner voice]'): return V('NOAH', texte, jeu, True)
def D2(id, decor, amb, voix, a, b, cam=None, **k):
    """scène à deux : a à gauche, b à droite ; a/b = (perso, expr, pose)"""
    return S(id, decor, amb, voix, cam or DEUX, [A(a[0], a[1], 380, 1830, pose=a[2] if len(a) > 2 else 'repos', regard=1), A(b[0], b[1], 710, 1810, pose=b[2] if len(b) > 2 else 'repos', regard=-1)], **k)
def SOLO(id, decor, amb, voix, perso, expr, pose='repos', **k):
    return S(id, decor, amb, voix, [[0, 540, 1040, 1.35], [5, 540, 1000, 1.6]], [A(perso, expr, 540, 1830, pose=pose)], **k)
def PSY(id, n, nom, points, texte, illu='mot', symbole='?'):
    return dict(id=id, plan='technique', ambiance='calme', etiquette='PSYCHO', numero=n, nom=nom, illustration=illu, symbole=symbole, pad=1.2, points=points, voix=N(texte, '[calm, explanatory]'))
def MSG(id, j, heure, message, signature=None, fond='chambre', amb='menace', d=8.5):
    m = SMS(id, heure, date_j(j), message, signature or f'J-{j}', fond=fond, amb=amb, d=d)
    if signature == '— Toi.': m['expediteur'] = 'Moi'
    return m
def INDICE(id, n, j, texte, fond='chambre'): return MSG(id, j, '23:59', f"Indice n°{n} :\n{texte}", f'J-{j - 1}', fond=fond, d=9.0)
def EP(j, titre, plans, suivant=None):
    n = 31 - j
    return dict(serie='30 JOURS', numero=n, titre=titre, suivant=suivant or f'Demain · Épisode {n + 1} : J-{j - 1}', rythme=1.0, plans=plans)
def FINJ(id, perso, expr, j): return FIN(id, perso, expr, j - 1)

def ep02():
    j = 29; return EP(j, '10 h 12', [
    MSG('p01', j, '07:02', "Aujourd'hui, 10 h 12.\nLucas renversera son café sur Jade.\nRegarde bien.", d=8.0),
    G('p02', 'chambre', 'NOAH', 'sceptique', 'menace', "Une prédiction. À la minute près. Les voyants, eux, restent toujours vagues.", '[inner voice, uneasy]', True),
    TITRE('p03', j),
    S('p04', 'classe', 'calme', V('MOREL', "Bien. Contrôle surprise ! Sortez une feuille.", '[teacher, dry]'), [[0, 600, 1060, 1.1], [4, 600, 1030, 1.2]], [A('MOREL', 'neutre', 640, 1790, pose='indexLeve')]),
    G('p05', 'classe', 'THEO', 'excite', 'famille', "Une feuille de quoi, monsieur ? De salade ?", '[joking, cheeky]', onomato='ワッ'),
    G('p06', 'classe', 'MOREL', 'sceptique', 'calme', "Très drôle, Théo. Une feuille double.", '[dry, weary]', cadrage='contre'),
    G('p07', 'classe', 'NOAH', 'inquiet', 'tension', "Dix heures dix. Dix heures onze. Je ne quittais plus l'horloge des yeux.", '[inner voice, tense, quick]', True, effet='focus'),
    D2('p08', 'couloir', 'tension', V('LUCAS', "Pousse-toi, la nouvelle.", '[rude, bored]'), ('LUCAS', 'ruse', 'telephone'), ('JADE', 'neutre', 'mainsPoches')),
    G('p09', 'couloir', 'JADE', 'choc', 'choc', "Hé ! Mon pull !", '[shocked, angry]', onomato='バシャ', sfx=IMPACT()),
    G('p10', 'couloir', 'NOAH', 'choc', 'choc', "Dix heures douze. Pile.", "[inner voice, shocked, clearly]", True, effet='focus'),
    G('p11', 'couloir', 'LUCAS', 'ruse', 'tension', "Oups. C'est pas ma faute si t'es dans le passage.", '[mocking, fake innocent]'),
    G('p12', 'couloir', 'JADE', 'sombre', 'tension', "T'as fait exprès.", '[cold, low]', cadrage='contre'),
    G('p13', 'couloir', 'NOAH', 'sombre', 'menace', "Ce n'était pas un hasard. Quelqu'un savait. Avant que ça arrive.", '[inner voice, scared]', True),
    PSY('p14', 2, "L'EFFET BARNUM", ["Une phrase vague semble parler de chacun : « Tu doutes parfois de toi. »", "C'est le truc des horoscopes : c'est nous qui y mettons le sens.", "Pour tester : exiger du précis. Une heure, un nom, un fait vérifiable."],
        "Ça s'appelle l'effet Barnum. Une phrase floue, chacun s'y reconnaît. C'est le secret des horoscopes. Mais ce message-là n'était pas flou. Il donnait l'heure. Et le nom.", symbole='☆'),
    D2('p15', 'couloir', 'tension', V('JADE', "Toi. Pourquoi tu me fixais, juste avant ?", '[suspicious, cold]'), ('NOAH', 'inquiet', 'mainsPoches'), ('JADE', 'sceptique', 'brasCroises')),
    G('p16', 'couloir', 'NOAH', 'inquiet', 'tension', "Moi ? Je… je regardais l'heure.", '[nervous, caught]'),
    G('p17', 'couloir', 'JADE', 'ruse', 'tension', "Tout le monde regarde l'heure, Noah. Mais toi… tu l'attendais.", '[sly, quiet]', cadrage='contre', onomato='ニヤ'),
    INDICE('p18', 2, j, "il ne dort plus."),
    G('p19', 'chambre', 'NOAH', 'fatigue', 'choc', "Il ne dort plus… Ilyès ? Il avait des cernes énormes, ce matin.", '[inner voice, thinking, tense]', True, final=True, pad=2.0),
    FINJ('p20', 'ILYES', 'neutre', j)])

def ep03():
    j = 28; return EP(j, 'Ne le dis à personne', [
    D2('p01', 'toit', 'tension', V('NOAH', "Sarah. Faut que je te montre un truc. Mais tu le gardes pour toi.", '[serious, low]'), ('NOAH', 'sombre', 'regardeTel'), ('SARAH', 'neutre', 'mainsPoches')),
    G('p02', 'toit', 'SARAH', 'joie', 'calme', "Promis. Croix de bois, croix de fer.", '[playful, warm]'),
    TITRE('p03', j),
    G('p04', 'toit', 'SARAH', 'sceptique', 'tension', "« Quelqu'un va disparaître » ? Noah… c'est Théo. C'est forcément une blague de Théo.", '[skeptical, half laughing]'),
    G('p05', 'toit', 'NOAH', 'determine', 'tension', "Et le café sur Jade ? À la minute près ? Théo ne connaît pas l'avenir.", '[firm, intense]', cadrage='contre'),
    G('p06', 'toit', 'SARAH', 'inquiet', 'tension', "Et pourquoi il t'interdit d'en parler ?", '[worried, quiet]'),
    G('p07', 'toit', 'NOAH', 'sombre', 'tension', "Justement. Plus on m'interdisait de parler… plus j'avais envie de le faire.", '[inner voice]', True),
    PSY('p08', 3, "LA RÉACTANCE", ["Quand on nous interdit quelque chose, on le désire encore plus.", "Le cerveau défend sa liberté : « Interdit ? Alors je veux. »", "Se demander : « Est-ce que je le veux vraiment… ou est-ce juste interdit ? »"],
        "Ça s'appelle la réactance. Quand on nous interdit quelque chose, le cerveau se rebelle. Et on le fait… juste pour prouver qu'on est libre.", symbole='✕'),
    D2('p09', 'toit', 'calme', V('SARAH', "D'accord. Alors on cherche ensemble. Mais ce soir, tu dors. Promis ?", '[warm, firm]'), ('NOAH', 'fatigue', 'mainsPoches'), ('SARAH', 'sourireTriste', 'repos')),
    G('p10', 'toit', 'NOAH', 'sourireTriste', 'calme', "Promis.", '[soft, tired]'),
    MSG('p11', j, '16:40', "Elle sait.\nTu viens de changer quelque chose.", fond='toit'),
    G('p12', 'toit', 'NOAH', 'choc', 'choc', "Changer quoi ? Je n'avais rien fait. Juste… parlé.", '[inner voice, shocked]', True, effet='focus', onomato='ドクン'),
    SOLO('p13', 'chambre', 'menace', N("Ce soir-là, je n'ai pas dormi. J'avais promis à Sarah. J'ai menti.", '[inner voice, ashamed, quiet]'), 'NOAH', 'honte', 'regardeTel'),
    INDICE('p14', 3, j, "il ment aux gens qui l'aiment."),
    G('p15', 'chambre', 'NOAH', 'sombre', 'choc', "Il ment… Lucas ment tout le temps. Ça ne pouvait être que lui.", '[inner voice, convinced]', True, final=True, pad=2.0),
    FINJ('p16', 'LUCAS', 'ruse', j)])

def ep04():
    j = 27; return EP(j, 'Tous suspects', [
    G('p01', 'classe', 'NOAH', 'fatigue', 'tension', "Ce matin-là, j'ai eu l'impression que toute la classe me regardait.", '[inner voice, tired]', True),
    TITRE('p02', j),
    G('p03', 'classe', 'THEO', 'excite', 'famille', "Noah ! T'as dormi dans une machine à laver ? T'as la tête toute essorée !", '[joking, loud]', onomato='ワッ'),
    G('p04', 'classe', 'NOAH', 'sombre', 'tension', "Théo savait. Forcément. Sinon, pourquoi parler de ma tête ?", '[inner voice, suspicious]', True),
    G('p05', 'classe', 'JADE', 'sceptique', 'tension', "Un problème, Noah ? Tu me regardes encore.", '[cold, annoyed]'),
    G('p06', 'classe', 'NOAH', 'inquiet', 'tension', "Non. Rien. Désolé.", '[embarrassed, quick]', cadrage='contre'),
    G('p07', 'classe', 'ILYES', 'sombre', 'menace', "Et Ilyès, au fond. Qui écrivait sans arrêt dans un carnet. Sur moi ?", '[inner voice, paranoid]', True, effet='ombre'),
    D2('p08', 'classe', 'calme', V('MOREL', "Noah, tout va bien ? Tu as l'air ailleurs depuis lundi.", '[concerned, gentle]'), ('NOAH', 'fatigue', 'mainsPoches'), ('MOREL', 'inquiet', 'repos')),
    G('p09', 'classe', 'NOAH', 'neutre', 'calme', "Oui, monsieur. Tout va bien.", '[flat, lying]'),
    G('p10', 'classe', 'MOREL', 'sourireTriste', 'calme', "Si un jour ça ne va pas… ma porte est ouverte. D'accord ?", '[kind, sincere]', cadrage='contre'),
    PSY('p11', 4, "L'EFFET PROJECTEUR", ["On croit que tout le monde remarque nos défauts, notre tête, notre gêne.", "En réalité, chacun est bien trop occupé… par son propre projecteur.", "Se rappeler : les autres pensent à nous bien moins qu'on ne le croit."],
        "Ça s'appelle l'effet projecteur. On se croit sous un spot, observé par tout le monde. En vrai… chacun pense surtout à lui.", symbole='◉'),
    G('p12', 'couloir', 'SARAH', 'joie', 'calme', "Noah, personne ne te regarde, je te jure. Ils pensent tous au contrôle de maths.", '[reassuring, light]'),
    G('p13', 'couloir', 'NOAH', 'sceptique', 'tension', "Alors pourquoi Ilyès note tout dans son carnet ?", '[suspicious]'),
    D2('p14', 'couloir', 'tension', V('ILYES', "Tu veux voir ?", '[calm, quiet, soft]'), ('NOAH', 'choc', 'recule'), ('ILYES', 'neutre', 'presente')),
    G('p15', 'couloir', 'NOAH', 'choc', 'calme', "Il n'y avait que des dessins. Des oiseaux. Des dizaines d'oiseaux.", '[inner voice, surprised, soft]', True),
    G('p16', 'couloir', 'ILYES', 'sourireTriste', 'calme', "Ils partent tous l'hiver. Moi, je reste.", '[quiet, melancholic]'),
    INDICE('p17', 4, j, "personne ne le voit vraiment."),
    G('p18', 'chambre', 'NOAH', 'inquiet', 'choc', "Personne ne le voit… Ilyès. Encore. Toujours Ilyès.", '[inner voice, tense whisper]', True, final=True, pad=2.0),
    FINJ('p19', 'ILYES', 'sombre', j)])

def ep05():
    j = 26; return EP(j, 'Le tableau', [
    SOLO('p01', 'chambre', 'tension', N("Vendredi soir. J'ai décroché mes posters. Et j'ai tout mis sur le mur.", '[inner voice, determined]'), 'NOAH', 'determine', 'brasCroises'),
    TITRE('p02', j),
    dict(id='p03', plan='enquete', ambiance='tension', voix=N("Jade, arrivée le jour du message. Lucas, le café. Ilyès, le carnet. Théo, les blagues. Tout se tenait.", '[inner voice, quick, feverish]'),
         photos=[['JADE', 'ruse', 'Jade'], ['LUCAS', 'sombre', 'Lucas'], ['ILYES', 'neutre', 'Ilyès'], ['THEO', 'joie', 'Théo'], ['MOREL', 'inquiet', 'M. Morel'], ['FAURE', 'sceptique', 'Mme Faure']], liens=[['JADE', 'LUCAS'], ['LUCAS', 'ILYES'], ['ILYES', 'THEO'], ['THEO', 'MOREL'], ['MOREL', 'FAURE']], centre='QUI ?'),
    G('p04', 'chambre', 'NOAH', 'excite', 'tension', "Le café… dix heures douze… Lucas est passé devant Ilyès juste avant ! Ils sont liés !", '[excited, feverish]', effet='focus'),
    G('p05', 'chambre', 'NOAH', 'determine', 'tension', "Chaque détail devenait un indice. Chaque hasard, une preuve.", '[inner voice]', True),
    G('p06', 'cuisineNuit', 'SARAH', 'inquiet', 'tension', "Noah, t'as relié la cantine de mardi au bus de Théo ? Tu te rends compte ?", '[worried, on the phone]'),
    G('p07', 'chambre', 'NOAH', 'presse', 'tension', "Tout est lié, Sarah. Tout.", '[intense, fast]', cadrage='contre'),
    G('p08', 'cuisineNuit', 'SARAH', 'triste', 'tension', "Non. Quand tout est lié… c'est que plus rien n'a de sens.", '[soft, sad, phone]'),
    PSY('p09', 5, "L'APOPHÉNIE", ["Le cerveau adore les liens. Il en voit même là où il n'y en a pas.", "Des nuages qui forment un visage, des hasards qui deviennent un complot.", "Se protéger : chercher ce qui contredit son idée, pas seulement ce qui la confirme."],
        "Ça s'appelle l'apophénie. Le cerveau voit des liens partout. Même entre des choses qui n'ont rien à voir. C'est comme ça que naissent les théories du complot.", illu='loupe'),
    SOLO('p10', 'chambre', 'calme', N("Vers deux heures, je me suis endormi. Pour la première fois depuis lundi.", '[inner voice, soft, slow]'), 'NOAH', 'fatigue', 'teteBasse'),
    SOLO('p11', 'chambre', 'menace', N("Au réveil, il y avait une photo de plus sur le mur. Une photo que je n'avais pas mise.", '[inner voice, chilled]'), 'NOAH', 'choc', 'recule', sfx=IMPACT(1.5)),
    dict(id='p12', plan='photo', fond='chambre', ambiance='choc', duree=5.5, legende='Le vieux gymnase', figee=1.0, sfx=[dict(nom='impact', a=1.0)], scene=dict(decor='gymnaseNuit', cam=[[0, 540, 760, 1.25]], acteurs=[])),
    INDICE('p13', 5, j, "il a peur du noir. Depuis toujours."),
    G('p14', 'chambre', 'NOAH', 'choc', 'choc', "Quelqu'un était entré dans ma chambre. Pendant que je dormais.", '[terrified, whisper]', effet='focus', final=True, pad=2.0),
    FINJ('p15', 'NOAH', 'choc', j)])

def ep06():
    j = 25; return EP(j, 'La nouvelle', [
    D2('p01', 'lycee', 'tension', V('JADE', "Noah. Faut qu'on parle. Pas ici.", '[urgent, low]'), ('NOAH', 'fatigue', 'mainsPoches'), ('JADE', 'sombre', 'brasCroises')),
    TITRE('p02', j),
    D2('p03', 'toit', 'menace', V('JADE', "Toi aussi, tu reçois des messages. Numéro masqué. Signés avec un compte à rebours.", '[quiet, serious]'), ('NOAH', 'choc', 'recule'), ('JADE', 'sombre', 'mainsPoches')),
    G('p04', 'toit', 'NOAH', 'choc', 'tension', "Comment tu sais ça ?", '[shocked, defensive]'),
    G('p05', 'toit', 'JADE', 'sombre', 'tension', "Dans mon ancien lycée, un garçon en recevait aussi. Il s'appelait Malo.", '[slow, heavy]', cadrage='contre'),
    G('p06', 'toit', 'NOAH', 'inquiet', 'tension', "Et… il lui est arrivé quoi, à Malo ?", '[worried, quiet]'),
    G('p07', 'toit', 'JADE', 'triste', 'menace', "Le dernier jour, il est tombé. Du balcon du gymnase.", '[sad, barely audible]', effet='focus', onomato='ゾク'),
    G('p08', 'toit', 'NOAH', 'sombre', 'tension', "Une nouvelle mystérieuse, qui sait tout, arrivée le jour même. J'aurais dû la croire. Mais je l'avais déjà jugée.", '[inner voice, regretful]', True),
    PSY('p09', 6, "L'EFFET DE HALO", ["On juge une personne entière à partir d'un seul détail : un style, un regard.", "Un look « mystérieux » ? On lui prête vite de mauvaises intentions.", "Se protéger : séparer ce qu'on voit… de ce qu'on suppose."],
        "Ça s'appelle l'effet de halo. Un seul détail, et on juge toute la personne. Jade avait l'air mystérieuse. Alors pour moi, elle était forcément coupable.", symbole='☼'),
    G('p10', 'toit', 'JADE', 'determine', 'tension', "Je ne suis pas venue ici par hasard. Je suis venue pour que ça n'arrive pas deux fois.", '[determined, firm]'),
    G('p11', 'toit', 'NOAH', 'sceptique', 'tension', "Et si c'était toi, qui envoyais les messages ?", '[suspicious, cold]', cadrage='contre'),
    G('p12', 'toit', 'JADE', 'sourireTriste', 'tension', "Alors je m'en enverrais aussi. Regarde.", '[tired, bitter smile]'),
    MSG('p13', j, '17:05', "Il ne te croit pas.\nC'est normal. La dernière fois, moi non plus, je ne t'ai pas crue.", fond='toit', d=9.5),
    G('p14', 'toit', 'NOAH', 'choc', 'choc', "« Moi non plus. » Celui qui écrivait… avait déjà vécu tout ça.", '[inner voice, stunned]', True, effet='focus', final=True, pad=2.0),
    FINJ('p15', 'JADE', 'sombre', j)])

def ep07():
    j = 24; return EP(j, 'Lucas', [
    D2('p01', 'couloir', 'menace', V('LUCAS', "Ton carnet. Donne-le. Tout de suite.", '[threatening, low]'), ('ILYES', 'sombre', 'brasCroises'), ('LUCAS', 'ruse', 'pointe')),
    G('p02', 'couloir', 'ILYES', 'sombre', 'menace', "Non.", '[calm, firm]'),
    TITRE('p03', j),
    G('p04', 'couloir', 'LUCAS', 'ruse', 'menace', "Non ? Vous avez entendu ? Le muet a parlé !", '[mocking, loud]', onomato='ハハ'),
    G('p05', 'couloir', 'NOAH', 'determine', 'tension', "Lucas. Le café, les menaces, les mensonges. C'était lui. Évidemment.", '[inner voice, certain]', True),
    S('p06', 'couloir', 'tension', V('NOAH', "Lâche-le, Lucas.", '[firm, nervous]'), DEUX,
      [A('NOAH', 'determine', 300, 1830, pose='poingsSerres', regard=1), A('LUCAS', 'sceptique', 620, 1810, pose='brasCroises', regard=-1), A('ILYES', 'neutre', 880, 1840, regard=-1)]),
    G('p07', 'couloir', 'LUCAS', 'sceptique', 'tension', "Sinon quoi, Noah ? Tu vas m'envoyer un SMS ?", '[sneering]'),
    G('p08', 'couloir', 'NOAH', 'choc', 'choc', "Un SMS. Il avait dit : un SMS.", '[inner voice, shocked]', True, effet='focus', onomato='ドン', sfx=IMPACT()),
    PSY('p09', 7, "L'ERREUR D'ATTRIBUTION", ["Quand quelqu'un agit mal, on pense : « Il est comme ça. Il est méchant. »", "Quand c'est nous, on accuse les circonstances : « J'étais fatigué. »", "Se demander : qu'est-ce qui, dans sa vie, pourrait expliquer ça ?"],
        "Ça s'appelle l'erreur fondamentale d'attribution. Quand l'autre agit mal, c'est qu'il est mauvais. Quand c'est nous, c'est la faute des circonstances. Je ne me suis jamais demandé ce que vivait Lucas.", symbole='⚖'),
    D2('p10', 'lycee', 'calme', V('ILYES', "Merci. Mais tu te trompes sur lui.", '[quiet, calm]'), ('NOAH', 'sceptique', 'mainsPoches'), ('ILYES', 'neutre', 'mainsPoches')),
    G('p11', 'lycee', 'NOAH', 'sceptique', 'tension', "Tu le défends ? Il voulait te prendre ton carnet !", '[incredulous]'),
    G('p12', 'lycee', 'ILYES', 'sombre', 'calme', "Ceux qui frappent… ont souvent pris des coups avant.", '[slow, knowing]', cadrage='contre'),
    G('p13', 'lycee', 'NOAH', 'sombre', 'tension', "Je n'ai pas écouté. J'avais trouvé mon coupable. C'était plus simple.", '[inner voice, regretful]', True),
    INDICE('p14', 6, j, "il se croit seul. Il ne l'est pas.", fond='toitNuit'),
    G('p15', 'chambre', 'NOAH', 'determine', 'choc', "Lucas avait parlé de SMS. Il me fallait une preuve. Une seule.", '[inner voice, obsessed]', True, final=True, pad=2.0),
    FINJ('p16', 'LUCAS', 'sombre', j)])

def ep08():
    j = 23; return EP(j, 'Le gymnase fermé', [
    S('p01', 'gymnase', 'tension', V('MOREL', "Je le répète : le vieux gymnase est interdit. Le balcon est dangereux. Personne n'y monte.", '[stern, serious]'), [[0, 540, 1060, 1.0], [5, 540, 1020, 1.15]],
      [A('MOREL', 'sombre', 540, 1790, pose='indexLeve'), A('THEO', 'joie', 200, 1880, regard=1), A('NOAH', 'neutre', 880, 1880, pose='mainsPoches', regard=-1)]),
    G('p02', 'gymnase', 'THEO', 'excite', 'famille', "Même pour une bataille de boules de neige, monsieur ?", '[cheeky, joking]'),
    TITRE('p03', j),
    G('p04', 'gymnase', 'MOREL', 'sombre', 'menace', "Personne, Théo. Je ne plaisante pas.", '[cold, firm, slow]', cadrage='contre'),
    G('p05', 'gymnase', 'NOAH', 'sceptique', 'tension', "Le balcon. Comme dans l'histoire de Jade. Morel savait quelque chose.", '[inner voice, suspicious]', True),
    D2('p06', 'toitNuit', 'menace', V('SARAH', "Noah, il est minuit. Pourquoi on regarde un gymnase vide ?", '[whispering, cold]'), ('NOAH', 'determine', 'mainsPoches'), ('SARAH', 'fatigue', 'brasCroises')),
    G('p07', 'toitNuit', 'NOAH', 'choc', 'choc', "Là ! Une lumière ! Derrière la vitre du balcon !", '[urgent whisper]', effet='focus', onomato='ピカ'),
    G('p08', 'toitNuit', 'SARAH', 'choc', 'menace', "Il y a quelqu'un… Il est fermé depuis des années !", '[scared whisper]', cadrage='contre'),
    PSY('p09', 8, "L'EFFET ZEIGARNIK", ["Une tâche inachevée reste coincée dans notre tête.", "On oublie ce qui est fini. On ressasse ce qui ne l'est pas.", "C'est le secret des séries : couper au pire moment… pour qu'on revienne."],
        "Ça s'appelle l'effet Zeigarnik. Ce qui n'est pas terminé nous obsède. C'est pour ça que les séries coupent toujours au pire moment. Comme… maintenant.", illu='sablier'),
    D2('p10', 'gymnaseNuit', 'menace', V('SARAH', "On ne devrait pas être là…", '[scared whisper]'), ('NOAH', 'inquiet', 'repos'), ('SARAH', 'inquiet', 'mainsBouche')),
    G('p11', 'gymnaseNuit', 'NOAH', 'inquiet', 'menace', "La porte était ouverte. Comme si quelqu'un nous attendait.", '[inner voice, tense]', True),
    G('p12', 'gymnaseNuit', 'MOREL', 'choc', 'choc', "Qu'est-ce que vous faites ici, tous les deux ?!", '[startled, angry, loud]', onomato='ビク', sfx=IMPACT()),
    G('p13', 'gymnaseNuit', 'NOAH', 'choc', 'choc', "Monsieur Morel. Seul. À minuit. Dans le gymnase interdit.", '[inner voice, shocked]', True, effet='focus', final=True, pad=2.0),
    FINJ('p14', 'MOREL', 'sombre', j)])

def ep09():
    j = 22; return EP(j, 'Bloqué', [
    G('p01', 'gymnaseNuit', 'MOREL', 'sombre', 'menace', "Je vérifiais les fenêtres. Rentrez chez vous. Et pas un mot.", '[stern, nervous]'),
    TITRE('p02', j),
    SOLO('p03', 'chambre', 'tension', N("Rentré chez moi, j'ai bloqué les numéros masqués. Tous. Fini.", '[inner voice, determined]'), 'NOAH', 'determine', 'regardeTel'),
    G('p04', 'chambre', 'NOAH', 'ruse', 'tension', "Voilà. C'est moi qui décide, maintenant.", '[satisfied, defiant]'),
    MSG('p05', j, '00:41', "Bloquer ne change rien.\nTu ne contrôles pas tout, Noah."),
    G('p06', 'chambre', 'NOAH', 'choc', 'choc', "Impossible… Je l'ai bloqué !", '[panicked]', effet='focus', onomato='ドン', sfx=IMPACT()),
    G('p07', 'chambre', 'NOAH', 'choc', 'menace', "Puis mon ordinateur s'est allumé tout seul. Le même message. Puis la télé du salon.", '[inner voice, terrified, quick]', True),
    PSY('p08', 9, "L'ILLUSION DE CONTRÔLE", ["On croit maîtriser des choses qui ne dépendent pas de nous.", "Souffler sur les dés, appuyer dix fois sur le bouton de l'ascenseur…", "Se protéger : trier ce qui dépend de nous… et ce qui n'en dépend pas."],
        "Ça s'appelle l'illusion de contrôle. On croit maîtriser ce qui nous échappe. Comme appuyer dix fois sur le bouton de l'ascenseur. Bloquer ce numéro, c'était mon bouton d'ascenseur.", illu='ancre'),
    G('p09', 'lycee', 'SARAH', 'inquiet', 'tension', "Noah, t'as une mine affreuse. Ça a recommencé ?", '[worried]'),
    G('p10', 'lycee', 'NOAH', 'sombre', 'tension', "Il passe par tout. Mon téléphone, mon ordi, la télé. Il est partout.", '[exhausted, scared]', cadrage='contre'),
    G('p11', 'lycee', 'SARAH', 'determine', 'tension', "Alors arrête de le fuir. Écoute ce qu'il essaie de te dire.", '[firm, caring]'),
    G('p12', 'lycee', 'NOAH', 'sceptique', 'tension', "Lui ? Il veut juste me faire peur.", '[bitter]', cadrage='contre'),
    G('p13', 'lycee', 'SARAH', 'sourireTriste', 'calme', "Ou te prévenir. Ça, tu y as pensé ?", '[gentle, soft]'),
    INDICE('p14', 7, j, "il croit que tout dépend de lui."),
    G('p15', 'chambre', 'NOAH', 'determine', 'choc', "Demain, j'allais régler ça. Devant tout le monde.", '[inner voice, cold, decided]', True, final=True, pad=2.0),
    FINJ('p16', 'NOAH', 'determine', j)])

def ep10():
    j = 21; return EP(j, "L'accusation", [
    S('p01', 'classe', 'choc', V('NOAH', "C'est toi, Lucas ! C'est toi qui m'envoies les messages !", '[shouting, furious]'), DEUX,
      [A('NOAH', 'determine', 360, 1830, pose='pointe', regard=1), A('LUCAS', 'choc', 720, 1810, pose='sursaut', regard=-1)], sfx=IMPACT(.2), onomato='ドン'),
    G('p02', 'classe', 'LUCAS', 'choc', 'tension', "Quoi ? De quoi tu parles ?", '[confused, defensive]'),
    TITRE('p03', j),
    G('p04', 'classe', 'NOAH', 'presse', 'tension', "Le café sur Jade. Le SMS. Tu savais tout ! Avoue !", '[intense, shaking]', effet='focus'),
    G('p05', 'classe', 'THEO', 'inquiet', 'tension', "Euh… Noah ? Respire, mec.", '[nervous, worried]'),
    G('p06', 'classe', 'MOREL', 'sceptique', 'tension', "Noah. Lucas. Dehors. Tout de suite.", '[stern, sharp]', cadrage='contre'),
    S('p07', 'couloir', 'menace', V('FAURE', "Lucas, trois jours d'exclusion. Encore une plainte, et c'est le conseil de discipline.", '[cold, authoritative]'), DEUX,
      [A('LUCAS', 'sombre', 360, 1830, pose='poingsSerres', regard=1), A('FAURE', 'sceptique', 720, 1800, pose='brasCroises', regard=-1)]),
    G('p08', 'couloir', 'LUCAS', 'sombre', 'tension', "J'ai rien fait ! Pour une fois, j'ai rien fait !", '[angry, hurt, voice breaking]'),
    G('p09', 'couloir', 'NOAH', 'sombre', 'tension', "Tout le monde le voyait comme un monstre. Moi aussi. Alors il a fini par en devenir un.", '[inner voice, heavy]', True),
    G('p10', 'couloir', 'LUCAS', 'ruse', 'menace', "Tu veux un coupable, Noah ? Très bien. Tu vas en avoir un.", '[cold, threatening, slow]', effet='focus', onomato='ゴゴゴ'),
    PSY('p11', 10, "LA PROPHÉTIE AUTORÉALISATRICE", ["Ce qu'on croit d'une personne change notre façon de la traiter.", "Et notre façon de la traiter… finit par la transformer.", "Se protéger : laisser une porte de sortie. Personne n'est « juste » un méchant."],
        "Ça s'appelle la prophétie autoréalisatrice. Si on traite quelqu'un comme un monstre… il finit par se comporter comme un monstre. J'avais fabriqué mon propre coupable.", illu='escalier'),
    MSG('p12', j, '23:59', "Tu viens de commencer.\nIl reste 20 jours. Ne perds plus de temps.", 'J-20', d=9.0),
    G('p13', 'chambre', 'NOAH', 'honte', 'choc', "Je venais de commencer… quoi ?", '[inner voice, lost, whisper]', True, final=True, pad=2.0),
    FINJ('p14', 'LUCAS', 'sombre', j)])

def ep11():
    j = 20; return EP(j, 'La rumeur', [
    dict(id='p01', plan='feed', ambiance='tension', fond='chambre', perso='LUCAS', compte='@lucas.off', abonnes=[340, 2100], likes=1200, voix=N("Le lendemain, la vidéo tournait partout. Moi, en train de hurler en classe.", '[inner voice, sick]'),
         scene=dict(decor='classe', cam=[[0, 540, 1040, 1.2]], acteurs=[A('NOAH', 'presse', 540, 1830, pose='pointe')]),
         commentaires=[['@kenza_b', 'Noah le parano 😂'], ['@maxou', "il parle à son mur le soir paraît"], ['@ines.l', 'il fait peur sérieux'], ['@tomtom', 'NOAH LE FOU']]),
    TITRE('p02', j),
    G('p03', 'couloir', 'NOAH', 'honte', 'tension', "« Noah le fou. » Le soir, tout le lycée le disait. Même ceux qui ne m'avaient jamais parlé.", '[inner voice, ashamed]', True),
    G('p04', 'couloir', 'THEO', 'sourireTriste', 'tension', "Franchement, Noah… t'aurais vu ta tête. Même moi, j'ai pas osé faire de blague.", '[awkward, uneasy]'),
    G('p05', 'couloir', 'NOAH', 'sombre', 'tension', "Merci, Théo. Ça me rassure.", '[sarcastic, tired]', cadrage='contre'),
    G('p06', 'couloir', 'SARAH', 'determine', 'tension', "C'est une vidéo de dix secondes, Noah. Dans une semaine, plus personne ne s'en souviendra.", '[firm, reassuring]'),
    G('p07', 'couloir', 'NOAH', 'sombre', 'tension', "Sauf qu'à force de l'entendre, je commençais à y croire. Et si j'étais vraiment fou ?", '[inner voice, doubtful]', True),
    PSY('p08', 11, "L'EFFET DE VÉRITÉ ILLUSOIRE", ["Plus on entend une phrase, plus elle nous paraît vraie.", "Même fausse. Même quand on savait au départ qu'elle était fausse.", "Se protéger : se demander « Où est la preuve ? », pas « Combien de fois je l'ai entendu ? »"],
        "Ça s'appelle l'effet de vérité illusoire. Plus une phrase est répétée, plus elle semble vraie. C'est comme ça que les rumeurs gagnent. À force, même moi, je me croyais fou.", symbole='∞'),
    SOLO('p09', 'classe', 'tension', N("À la cantine, j'ai mangé seul. Personne ne voulait s'asseoir avec le fou.", '[inner voice, lonely]'), 'NOAH', 'triste', 'assis'),
    D2('p10', 'classe', 'calme', V('ILYES', "Je peux ?", '[quiet, soft]'), ('NOAH', 'triste', 'assis'), ('ILYES', 'neutre', 'repos')),
    G('p11', 'classe', 'NOAH', 'sceptique', 'calme', "Tu n'as pas peur du fou ?", '[bitter, tired]'),
    G('p12', 'classe', 'ILYES', 'sourireTriste', 'calme', "On a dit de moi que j'étais muet pendant trois ans. Je sais ce que ça fait.", '[calm, gentle]', cadrage='contre'),
    G('p13', 'classe', 'ILYES', 'determine', 'calme', "Et moi, je te crois.", '[simple, sincere]', effet='etoiles'),
    INDICE('p14', 8, j, "tout le monde parle de lui.\nPersonne ne lui parle."),
    G('p15', 'chambre', 'NOAH', 'sourireTriste', 'choc', "Personne ne lui parle… Sauf Ilyès. Aujourd'hui, quelqu'un m'avait parlé.", '[inner voice, moved, quiet]', True, final=True, pad=2.0),
    FINJ('p16', 'ILYES', 'sourireTriste', j)])

def ep12():
    j = 19; return EP(j, 'Le premier qui bouge', [
    S('p01', 'lycee', 'menace', V('LUCAS', "Alors, le muet. On a un nouveau copain ? Le fou ?", '[mocking, cruel]'), DEUX,
      [A('ILYES', 'inquiet', 380, 1830, pose='recule', regard=1), A('LUCAS', 'ruse', 710, 1810, pose='mainsHanches', regard=-1)]),
    G('p02', 'lycee', 'LUCAS', 'ruse', 'menace', "Ton carnet, il va voler. Comme tes petits oiseaux.", '[cruel, smiling]', onomato='バッ', sfx=IMPACT()),
    TITRE('p03', j),
    S('p04', 'lycee', 'tension', N("La cour entière regardait. Comme dans le couloir, le premier jour. Et moi… je ne bougeais pas.", '[inner voice, ashamed]'), [[0, 540, 1080, 1.0], [5, 540, 1060, 1.1]],
      [A('JADE', 'inquiet', 150, 1860, pose='brasCroises', regard=1), A('NOAH', 'honte', 360, 1880, pose='mainsPoches', regard=1), A('ILYES', 'triste', 560, 1830, pose='teteBasse'), A('LUCAS', 'ruse', 760, 1800, pose='brasCroises', regard=-1), A('THEO', 'inquiet', 960, 1860, regard=-1)]),
    S('p05', 'lycee', 'tension', V('SARAH', "Arrête, Lucas. Rends-lui son carnet.", '[firm, steady]'), DEUX,
      [A('SARAH', 'determine', 380, 1830, pose='pointe', regard=1), A('LUCAS', 'sceptique', 710, 1810, pose='brasCroises', regard=-1)]),
    G('p06', 'lycee', 'LUCAS', 'sceptique', 'tension', "Sinon quoi, Sarah ?", '[sneering]'),
    G('p07', 'lycee', 'JADE', 'determine', 'tension', "Sinon on sera deux.", '[cool, calm]', onomato='キッ'),
    G('p08', 'lycee', 'THEO', 'determine', 'tension', "Trois. Et j'ai une très grande bouche, Lucas. Tout le lycée va le savoir.", '[brave, joking but serious]'),
    G('p09', 'lycee', 'NOAH', 'determine', 'tension', "Quatre.", '[firm, finally]', effet='focus'),
    G('p10', 'lycee', 'LUCAS', 'sombre', 'tension', "Vous êtes pathétiques.", '[annoyed, backing off]', cadrage='contre'),
    G('p11', 'lycee', 'NOAH', 'sombre', 'calme', "Il est parti. Il avait suffi que Sarah fasse le premier pas.", '[inner voice, relieved]', True),
    PSY('p12', 12, "LE PREMIER PAS", ["Face à une injustice, chacun attend que quelqu'un d'autre réagisse.", "Mais dès qu'une personne bouge, les autres suivent… très vite.", "Le plus dur, c'est d'être le premier. C'est aussi ce qui compte le plus."],
        "Le premier jour, l'effet du témoin nous avait figés. Mais il a un remède : le premier pas. Dès que quelqu'un bouge, les autres suivent. Le plus dur, c'est d'être le premier.", illu='temoin'),
    MSG('p13', j, '18:12', "Bien.\nLa dernière fois, personne n'avait bougé.", fond='lycee'),
    G('p14', 'lycee', 'NOAH', 'choc', 'choc', "La dernière fois… personne n'avait bougé. Personne… pour qui ?", '[inner voice, chilled]', True, effet='focus', final=True, pad=2.0),
    FINJ('p15', 'SARAH', 'determine', j)])

def ep13():
    j = 18; return EP(j, 'Le carnet de Morel', [
    D2('p01', 'classe', 'tension', V('JADE', "La salle des profs est vide jusqu'à dix heures. Cinq minutes, pas plus.", '[whisper, urgent]'), ('NOAH', 'inquiet'), ('JADE', 'determine', 'mainsHanches')),
    TITRE('p02', j),
    G('p03', 'classe', 'NOAH', 'choc', 'tension', "Le casier de Morel. Un dossier : « Gymnase. Balcon. » Quatre lettres à la mairie.", '[inner voice, reading, quick]', True),
    G('p04', 'classe', 'JADE', 'choc', 'tension', "Quatre signalements. « Rambarde instable. Risque de chute. » Et aucune réponse.", '[reading, shocked]'),
    G('p05', 'classe', 'MOREL', 'sombre', 'menace', "Vous cherchez quelque chose ?", '[cold, calm]', onomato='ゴゴゴ', sfx=IMPACT()),
    G('p06', 'classe', 'NOAH', 'inquiet', 'tension', "Monsieur… Vous saviez. Pour le balcon. Depuis le début.", '[nervous, accusing]', cadrage='contre'),
    G('p07', 'classe', 'MOREL', 'fatigue', 'calme', "J'ai écrit quatre fois. Quatre. À la mairie, au rectorat, à Mme Faure.", '[tired, bitter]'),
    G('p08', 'classe', 'MOREL', 'sourireTriste', 'calme', "Chacun a répondu que quelqu'un d'autre s'en occupait. Et personne ne s'en est occupé.", '[weary, sad]'),
    PSY('p09', 13, "LA DILUTION DE RESPONSABILITÉ", ["Plus il y a de responsables, moins chacun se sent responsable.", "La mairie compte sur le rectorat, qui compte sur le lycée, qui compte sur la mairie…", "Se protéger : demander « Qui, précisément, s'en occupe ? Et quand ? »"],
        "Ça s'appelle la dilution de responsabilité. Quand tout le monde est responsable… plus personne ne l'est. Chacun compte sur l'autre. Et le danger reste là.", symbole='÷'),
    G('p10', 'classe', 'JADE', 'sceptique', 'tension', "Et la nuit ? La lumière dans le gymnase, c'était vous ?", '[suspicious]'),
    G('p11', 'classe', 'MOREL', 'triste', 'calme', "Je passe tous les soirs. Je vérifie que personne n'y monte. Parce que j'ai peur, Jade. Voilà.", '[honest, vulnerable]', cadrage='contre'),
    G('p12', 'classe', 'NOAH', 'sourireTriste', 'calme', "Morel n'était pas un suspect. C'était le seul adulte qui avait essayé.", '[inner voice, warm]', True),
    INDICE('p13', 9, j, "il a peur de tomber.\nDepuis tout petit."),
    G('p14', 'chambre', 'NOAH', 'inquiet', 'choc', "Peur de tomber… Moi aussi, j'ai le vertige. Mais ça, personne ne le sait.", '[inner voice, uneasy]', True, final=True, pad=2.0),
    FINJ('p15', 'MOREL', 'fatigue', j)])

def ep14():
    j = 17; return EP(j, 'Le souvenir', [
    G('p01', 'toit', 'JADE', 'sombre', 'tension', "Malo ? Il est tombé en mars. Il pleuvait. Il voulait récupérer un ballon.", '[quiet, remembering]'),
    G('p02', 'toit', 'NOAH', 'sceptique', 'tension', "En mars ? La semaine dernière, tu m'as dit en hiver. Et qu'il faisait nuit.", '[suspicious, sharp]', cadrage='contre'),
    TITRE('p03', j),
    G('p04', 'toit', 'JADE', 'choc', 'tension', "J'ai dit ça, moi ?", '[confused, shaken]'),
    G('p05', 'toit', 'NOAH', 'presse', 'tension', "Ton histoire change à chaque fois, Jade ! Tu mens !", '[angry, fast]', effet='focus'),
    G('p06', 'toit', 'JADE', 'triste', 'choc', "Je ne mens pas ! Je… je ne sais plus. Plus j'y pense, plus ça change.", '[crying, broken]', effet='larmes'),
    D2('p07', 'toit', 'calme', V('SARAH', "Hé. Doucement. Personne ne se souvient parfaitement, Noah. Personne.", '[gentle, protective]'), ('SARAH', 'sourireTriste', 'repos'), ('JADE', 'triste', 'teteBasse')),
    PSY('p08', 14, "LA MÉMOIRE RECONSTRUCTIVE", ["Un souvenir n'est pas une vidéo. Le cerveau le reconstruit à chaque fois.", "À chaque récit, il comble les trous… avec ce qu'il imagine.", "Se protéger : écrire les faits tôt. Et ne pas traiter de menteur celui qui se trompe."],
        "Ça s'appelle la mémoire reconstructive. Un souvenir n'est pas un film. Le cerveau le refait à chaque fois. Jade ne mentait pas. Elle se souvenait… comme tout le monde.", illu='bulles'),
    G('p09', 'toit', 'NOAH', 'honte', 'calme', "Pardon, Jade. J'avais besoin que quelqu'un soit coupable.", '[ashamed, soft]'),
    G('p10', 'toit', 'JADE', 'sourireTriste', 'calme', "Il y a un truc dont je suis sûre, par contre. J'ai l'article. Je le relis chaque soir.", '[softer, steady]'),
    dict(id='p11', plan='photo', fond='toit', ambiance='choc', duree=6.0, legende="« Malo, 17 ans, rattrapé de justesse »", figee=1.0, sfx=[dict(nom='impact', a=1.0)], voix=N("Malo, dix-sept ans. Rattrapé de justesse par un élève. Il s'en était sorti.", '[inner voice, reading, amazed]'),
         scene=dict(decor='gymnase', cam=[[0, 540, 1000, 1.2]], acteurs=[A('NOAH', 'determine', 540, 1830, pose='brasOuverts')])),
    MSG('p12', j, '19:30', "Malo s'en est sorti.\nGrâce à quelqu'un.\nCette fois, ce sera toi.", fond='toit'),
    G('p13', 'toit', 'NOAH', 'choc', 'choc', "Ce sera moi. Celui qui rattrape… ou celui qui tombe ?", '[inner voice, tense]', True, effet='focus', final=True, pad=2.0),
    FINJ('p14', 'JADE', 'sourireTriste', j)])

def ep15():
    j = 16; return EP(j, 'La photo floue', [
    dict(id='p01', plan='photo', fond='chambre', ambiance='tension', duree=5.5, legende='Terminale B — photo de classe', figee=1.0, voix=N("La photo de classe. Je l'avais regardée cent fois. Mais jamais l'arrière-plan.", '[inner voice, curious]'),
         scene=dict(decor='lycee', cam=[[0, 540, 1080, 1.0]], acteurs=[A('LUCAS', 'ruse', 160, 1830, pose='brasCroises'), A('SARAH', 'joie', 330, 1850), A('NOAH', 'fatigue', 480, 1860, pose='mainsPoches'),
             A('THEO', 'joie', 630, 1850, pose='brasLeves'), A('JADE', 'neutre', 790, 1850, pose='mainsPoches'), A('ILYES', 'neutre', 950, 1840, pose='mainsPoches')])),
    TITRE('p02', j),
    D2('p03', 'classe', 'tension', V('THEO', "Là ! Derrière la vitre du gymnase ! Une silhouette ! C'est un fantôme !", '[excited, spooked, loud]'), ('THEO', 'excite', 'pointe'), ('NOAH', 'choc', 'repos'), onomato='ゾク'),
    G('p04', 'classe', 'SARAH', 'sceptique', 'calme', "Théo, c'est un reflet. Ou une tache. Ou ton imagination.", '[amused, skeptical]'),
    G('p05', 'classe', 'THEO', 'joie', 'famille', "Mon imagination a une capuche, alors.", '[joking]', cadrage='contre'),
    G('p06', 'classe', 'NOAH', 'inquiet', 'tension', "Trois taches. Deux yeux, une bouche. Mon cerveau voyait un visage. Comme toujours.", '[inner voice, doubtful]', True),
    PSY('p07', 15, "LA PARÉIDOLIE", ["Le cerveau voit des visages partout : une prise électrique, un nuage, une tache.", "Pour nos ancêtres, mieux valait voir un ennemi en trop… qu'en moins.", "Se protéger : zoomer. Vérifier. Une forme n'est pas une preuve."],
        "Ça s'appelle la paréidolie. Le cerveau voit des visages partout. Dans une prise, dans un nuage. Pour nos ancêtres, mieux valait voir un ennemi en trop… qu'un ennemi en moins.", symbole='☺'),
    D2('p08', 'classe', 'tension', V('ILYES', "Donne. Je peux nettoyer l'image.", '[calm, focused]'), ('NOAH', 'inquiet', 'regardeTel'), ('ILYES', 'determine', 'regardeTel')),
    G('p09', 'classe', 'ILYES', 'choc', 'choc', "Ce n'est pas une tache, Noah. Il y avait vraiment quelqu'un.", '[quiet, shocked]', effet='focus'),
    G('p10', 'classe', 'NOAH', 'choc', 'choc', "Un sweat gris. Une capuche. Des cordons blancs.", '[inner voice, slow, horrified]', True),
    G('p11', 'classe', 'SARAH', 'choc', 'menace', "Noah… C'est ton sweat. C'est exactement ton sweat.", '[stunned, whisper]', cadrage='contre'),
    G('p12', 'classe', 'NOAH', 'choc', 'choc', "Le jour de la photo, j'étais au premier rang. Pas derrière la vitre.", '[shaken, defensive]'),
    INDICE('p13', 10, j, "il porte toujours le même sweat."),
    G('p14', 'chambre', 'NOAH', 'choc', 'choc', "Le même sweat… Combien de garçons portent un sweat gris, au lycée ? Cent ? Deux cents ?", '[inner voice, in denial]', True, final=True, pad=2.0),
    FINJ('p15', 'NOAH', 'inquiet', j)])

def ep16():
    j = 15; return EP(j, 'Mi-parcours', [
    MSG('p01', j, '06:06', "Quinze jours perdus à chercher un coupable.\nCherche une victime.", d=8.5),
    G('p02', 'chambre', 'NOAH', 'choc', 'tension', "La moitié. Déjà. Et je n'avais rien trouvé.", '[inner voice, panicked]', True),
    TITRE('p03', j),
    dict(id='p04', plan='enquete', ambiance='tension', voix=N("Mon tableau. Quinze jours de suspects. Pas une seule victime.", '[inner voice, bitter]'),
         photos=[['JADE', 'ruse', 'Jade'], ['LUCAS', 'sombre', 'Lucas'], ['ILYES', 'neutre', 'Ilyès'], ['THEO', 'joie', 'Théo'], ['MOREL', 'inquiet', 'M. Morel'], ['FAURE', 'sceptique', 'Mme Faure']], liens=[['JADE', 'LUCAS'], ['LUCAS', 'ILYES'], ['THEO', 'MOREL']], barres=['JADE', 'ILYES', 'MOREL'], centre='COUPABLE ?'),
    G('p05', 'chambre', 'NOAH', 'sombre', 'tension', "J'avais regardé à travers un tuyau. Un seul. Celui du « qui ».", '[inner voice]', True),
    PSY('p06', 16, "LA VISION TUNNEL", ["Quand on se fixe sur un but, on ne voit plus rien autour.", "Les enquêteurs aussi : ils trouvent un suspect… et ignorent tout le reste.", "Se protéger : changer la question. « Et si je regardais le problème à l'envers ? »"],
        "Ça s'appelle la vision tunnel. Concentré sur une seule question, on ne voit plus rien d'autre. Moi, je cherchais qui allait faire du mal. Pas qui allait en subir.", illu='loupe'),
    S('p07', 'toit', 'tension', V('NOAH', "Changement de question. Qui pourrait monter sur ce balcon ? Qui serait assez fou pour ça ?", '[determined, leading]'), [[0, 540, 1080, 1.0], [5, 540, 1050, 1.1]],
      [A('SARAH', 'neutre', 180, 1860, regard=1), A('NOAH', 'determine', 400, 1850, pose='indexLeve', regard=1), A('JADE', 'neutre', 640, 1840, pose='brasCroises', regard=-1), A('THEO', 'neutre', 880, 1860, regard=-1)]),
    G('p08', 'toit', 'THEO', 'sceptique', 'tension', "Quelqu'un qui veut faire le malin. Devant tout le monde.", '[thoughtful, serious for once]'),
    G('p09', 'toit', 'JADE', 'sombre', 'tension', "Quelqu'un qui a besoin qu'on le regarde.", '[quiet, sure]', cadrage='contre'),
    G('p10', 'toit', 'SARAH', 'inquiet', 'tension', "Lucas.", '[certain, worried]', effet='focus'),
    dict(id='p11', plan='feed', ambiance='choc', fond='toit', perso='LUCAS', compte='@lucas.off', abonnes=[2100, 2600], likes=900, sfx=[dict(nom='vibre', a=.3)], voix=N("Et ce soir-là, Lucas a posté une story.", '[inner voice, dread]'),
         scene=dict(decor='gymnase', cam=[[0, 540, 1000, 1.2]], acteurs=[A('LUCAS', 'ruse', 540, 1830, pose='pointe')]),
         commentaires=[['@lucas.off', 'Soirée du 13 : je monte sur le balcon'], ['@lucas.off', 'Vidéo garantie 🔥'], ['@maxou', 'tu vas jamais oser'], ['@kenza_b', 'trop fort 😱']]),
    G('p12', 'toit', 'NOAH', 'choc', 'choc', "Le 13. Le dernier jour. Lucas allait monter sur le balcon.", '[inner voice, horrified]', True, effet='focus', final=True, pad=2.0),
    FINJ('p13', 'LUCAS', 'ruse', j)])

def ep17():
    j = 14; return EP(j, 'Le pari', [
    D2('p01', 'lycee', 'tension', V('NOAH', "Lucas. Ta story. Tu ne montes pas sur ce balcon.", '[serious, urgent]'), ('NOAH', 'determine', 'mainsPoches'), ('LUCAS', 'ruse', 'brasCroises')),
    G('p02', 'lycee', 'LUCAS', 'ruse', 'tension', "Cinquante euros de pari, Noah. Et deux mille vues, minimum.", '[cocky, smug]'),
    TITRE('p03', j),
    G('p04', 'lycee', 'NOAH', 'presse', 'tension', "La rambarde est pourrie. Morel l'a signalé quatre fois !", '[insistent, worried]'),
    G('p05', 'lycee', 'LUCAS', 'joie', 'tension', "Relax. Il m'arrivera rien. Ces trucs-là, ça arrive qu'aux autres.", '[laughing, careless]', cadrage='contre'),
    G('p06', 'lycee', 'NOAH', 'sombre', 'tension', "« Ça n'arrive qu'aux autres. » La phrase que tout le monde se dit. Juste avant.", '[inner voice, grave]', True),
    PSY('p07', 17, "LE BIAIS D'OPTIMISME", ["On pense avoir moins de risques que les autres d'avoir un accident.", "C'est pour ça qu'on roule trop vite, qu'on ne met pas son casque…", "Se protéger : se dire « Si ça arrivait à quelqu'un… pourquoi pas à moi ? »"],
        "Ça s'appelle le biais d'optimisme. On croit que les accidents, ça arrive aux autres. C'est ce qui fait qu'on roule trop vite. Ou qu'on monte sur un balcon pourri.", symbole='☀'),
    G('p08', 'lycee', 'LUCAS', 'sombre', 'tension', "Et depuis quand t'as peur pour moi ? Après m'avoir fait virer trois jours ?", '[bitter, angry]'),
    G('p09', 'lycee', 'NOAH', 'honte', 'calme', "Tu as raison. Je t'ai accusé sans preuve. Je suis désolé, Lucas.", '[sincere, ashamed]', cadrage='contre'),
    G('p10', 'lycee', 'LUCAS', 'choc', 'calme', "… Personne ne m'a jamais dit pardon.", '[surprised, quiet]'),
    G('p11', 'lycee', 'NOAH', 'sourireTriste', 'calme', "Pendant une seconde, il n'était plus le caïd. Juste un garçon. Puis ses potes sont arrivés.", '[inner voice, hopeful then sad]', True),
    G('p12', 'lycee', 'LUCAS', 'ruse', 'tension', "Le 13, je monte. Point.", '[hardened, for the others]'),
    MSG('p13', j, '20:14', "Il ne t'écoutera pas.\nPas encore.", fond='lycee'),
    G('p14', 'chambre', 'NOAH', 'determine', 'choc', "Pas encore. Ça voulait dire qu'il restait une chance.", '[inner voice, determined]', True, final=True, pad=2.0),
    FINJ('p15', 'LUCAS', 'sombre', j)])

def ep18():
    j = 13; return EP(j, 'Le clown', [
    D2('p01', 'classe', 'calme', V('MOREL', "Théo, reste une minute. Ton devoir… c'est le meilleur de la classe.", '[warm, surprised]'), ('THEO', 'choc', 'repos'), ('MOREL', 'joie', 'presente')),
    G('p02', 'classe', 'THEO', 'choc', 'calme', "Le meilleur ? Moi ? Vous vous êtes trompé de copie, monsieur.", '[stunned, half joking]'),
    TITRE('p03', j),
    G('p04', 'classe', 'MOREL', 'sourireTriste', 'calme', "Tu remarques tout, Théo. Tu fais semblant de rien, mais tu vois tout.", '[kind, sincere]', cadrage='contre'),
    G('p05', 'couloir', 'THEO', 'determine', 'tension', "Noah. Les messages. J'ai remarqué un truc. Ils écrivent comme toi.", '[serious, careful]'),
    G('p06', 'couloir', 'NOAH', 'sceptique', 'tension', "Comme moi ?", '[confused]', cadrage='contre'),
    G('p07', 'couloir', 'THEO', 'sceptique', 'tension', "« Pile. » « Ne perds plus de temps. » Et trois points partout. C'est tes mots, mec. Exactement tes mots.", '[analytical, uneasy]'),
    PSY('p08', 18, "L'EFFET PYGMALION", ["Quand on attend beaucoup de quelqu'un, il a tendance à progresser.", "Quand on le prend pour un clown… il finit par jouer le clown.", "Se rappeler : nos attentes sur les autres les changent. Et celles des autres nous changent."],
        "Ça s'appelle l'effet Pygmalion. Ce qu'on attend de quelqu'un le transforme. Tout le monde prenait Théo pour un clown. Il suffisait qu'un prof croie en lui.", illu='escalier'),
    G('p09', 'couloir', 'NOAH', 'sourireTriste', 'calme', "Pourquoi tu fais toujours le clown, Théo ? T'es plus malin que nous tous.", '[gentle, curious]'),
    G('p10', 'couloir', 'THEO', 'sourireTriste', 'calme', "Quand tu fais rire, personne ne te demande comment tu vas. Chez moi, en ce moment… c'est compliqué.", '[quiet, honest]'),
    G('p11', 'couloir', 'THEO', 'joie', 'calme', "Mais j'en ai parlé à Morel, t'inquiète. Ça va mieux. Vraiment.", '[reassuring, smiling]', cadrage='contre'),
    G('p12', 'couloir', 'NOAH', 'inquiet', 'tension', "Le clown avait raison. Celui qui écrivait parlait exactement comme moi.", '[inner voice, uneasy]', True),
    INDICE('p14', 11, j, "il croit encore que ce n'est pas lui."),
    G('p15', 'chambre', 'NOAH', 'choc', 'choc', "Pas lui… Je relisais la phrase. Elle me regardait.", '[inner voice, trembling]', True, effet='focus', final=True, pad=2.0),
    FINJ('p16', 'THEO', 'sourireTriste', j)])

def ep19():
    j = 12; return EP(j, 'Le message effacé', [
    MSG('p01', j, '13:13', "… ce n'est pas un accident …", d=7.0),
    G('p02', 'classe', 'NOAH', 'choc', 'choc', "Le message s'est effacé tout seul. Je n'ai lu que ça : « Ce n'est pas un accident. »", '[inner voice, panicked]', True, effet='focus', onomato='ドクン'),
    TITRE('p03', j),
    G('p04', 'couloir', 'NOAH', 'presse', 'tension', "Quelqu'un va le pousser ! Lucas, sur le balcon… Quelqu'un va le pousser, Sarah !", '[panicking, fast]'),
    G('p05', 'couloir', 'SARAH', 'inquiet', 'tension', "Attends. Il y avait d'autres mots ? Tu as tout lu ?", '[calm, careful]', cadrage='contre'),
    G('p06', 'couloir', 'NOAH', 'sombre', 'tension', "Non. Mais ces mots-là, c'est tout ce que je voyais.", '[inner voice, obsessed]', True),
    PSY('p07', 19, "LE BIAIS DE NÉGATIVITÉ", ["Le cerveau retient le négatif bien plus fort que le positif.", "Dix compliments et une critique ? On ne pense qu'à la critique.", "Se protéger : chercher le reste du message. Le mauvais n'est jamais toute l'histoire."],
        "Ça s'appelle le biais de négativité. Le cerveau s'accroche au pire. Une critique efface dix compliments. Et trois mots inquiétants effacent tout le reste.", symbole='−'),
    D2('p08', 'classe', 'tension', V('ILYES', "Un message effacé, ça laisse des traces. Donne-moi ton téléphone.", '[calm, technical]'), ('NOAH', 'inquiet', 'regardeTel'), ('ILYES', 'determine', 'presente')),
    G('p09', 'classe', 'ILYES', 'determine', 'tension', "Voilà. Le message entier.", '[focused, quiet]'),
    MSG('p10', j, '13:13', "Ce n'est pas un accident si c'est toi qui reçois ces messages.\nTu as été choisi parce que tu peux l'empêcher.", fond='classe', amb='calme', d=10.0),
    G('p11', 'classe', 'NOAH', 'choc', 'calme', "Pas une menace. Une confiance. Je l'avais lu à l'envers.", '[inner voice, relieved, amazed]', True, effet='etoiles'),
    G('p12', 'classe', 'ILYES', 'inquiet', 'tension', "Noah… il y a autre chose. L'expéditeur. Ce n'est pas un numéro masqué.", '[worried, slow]', cadrage='contre'),
    G('p13', 'classe', 'NOAH', 'choc', 'choc', "C'est quoi, alors ?", '[tense whisper]', effet='focus', final=True, pad=2.0),
    FINJ('p14', 'ILYES', 'inquiet', j)])

def ep20():
    j = 11; return EP(j, 'Le numéro', [
    G('p01', 'classe', 'ILYES', 'sombre', 'menace', "Les messages viennent de ton numéro, Noah. Ton propre téléphone.", '[serious, slow]'),
    TITRE('p02', j),
    G('p03', 'classe', 'NOAH', 'sceptique', 'tension', "C'est un piratage. Quelqu'un utilise mon numéro.", '[defensive, quick]'),
    G('p04', 'classe', 'ILYES', 'inquiet', 'tension', "Et la date d'envoi… c'est le 13 janvier. Vingt-trois heures cinquante-neuf. Une date qui n'existe pas encore.", '[uneasy, careful]', cadrage='contre'),
    G('p05', 'classe', 'NOAH', 'presse', 'tension', "Un bug. Une erreur d'horloge. N'importe quoi, mais pas… ça.", '[refusing, agitated]'),
    G('p06', 'classe', 'SARAH', 'triste', 'tension', "Noah. Tout ce qu'Ilyès te montre, tu le jettes. Tu ne gardes que ce qui t'arrange.", '[gentle but firm]'),
    PSY('p07', 20, "LE BIAIS DE CONFIRMATION", ["On garde les preuves qui vont dans notre sens, on rejette les autres.", "Plus une vérité nous fait peur, plus on trouve de raisons de ne pas y croire.", "Se protéger : se demander « Qu'est-ce qui me ferait changer d'avis ? »"],
        "Ça s'appelle le biais de confirmation. On ne garde que les preuves qui nous arrangent. Et plus la vérité fait peur, plus on trouve de raisons de la rejeter.", illu='loupe'),
    SOLO('p08', 'chambre', 'menace', N("Le soir, j'ai ouvert mes messages. Le fil était là. Avec un nom que je n'avais jamais enregistré.", '[inner voice, slow, dread]'), 'NOAH', 'inquiet', 'regardeTel'),
    dict(MSG('p09', j, '23:59', "Tu commences à comprendre.\nIl reste dix jours.", '— Toi.', d=9.0), expediteur='Moi'),
    G('p10', 'chambre', 'NOAH', 'choc', 'choc', "« Moi. » Le contact s'appelait « Moi ». Et c'était signé : « Toi ».", '[inner voice, terrified whisper]', True, effet='focus', onomato='ドン', sfx=IMPACT()),
    G('p11', 'chambre', 'NOAH', 'choc', 'choc', "Celui qui m'écrivait depuis trente jours… c'était moi.", '[stunned, barely audible]', final=True, pad=2.4),
    FINJ('p12', 'NOAH', 'choc', j)])

EQUIPE = lambda id, decor, amb, voix, **k: S(id, decor, amb, voix, [[0, 540, 1080, 1.0], [5, 540, 1050, 1.1]],
    [A('SARAH', 'neutre', 130, 1870, regard=1), A('NOAH', 'sombre', 330, 1850, pose='mainsPoches', regard=1), A('JADE', 'neutre', 540, 1830, pose='brasCroises'), A('THEO', 'neutre', 750, 1850, regard=-1), A('ILYES', 'neutre', 950, 1870, pose='mainsPoches', regard=-1)], **k)

def ep21():
    j = 10; return EP(j, "L'équipe", [
    EQUIPE('p01', 'toit', 'tension', V('NOAH', "Les messages viennent de moi. D'un moi… qui a déjà vécu ces trente jours.", '[serious, hesitant]')),
    G('p02', 'toit', 'THEO', 'choc', 'tension', "Attends. Un toi du futur ? Genre… voyage dans le temps ?", '[stunned, half joking]'),
    TITRE('p03', j),
    G('p04', 'toit', 'NOAH', 'sombre', 'tension', "Je sais que c'est fou. Vous pouvez partir. Je comprendrais.", '[quiet, expecting rejection]'),
    G('p05', 'toit', 'SARAH', 'determine', 'tension', "On ne part pas.", '[firm, immediate]', cadrage='contre'),
    G('p06', 'toit', 'JADE', 'determine', 'tension', "Moi, j'ai changé de lycée pour ça. Je reste.", '[determined]'),
    G('p07', 'toit', 'ILYES', 'sourireTriste', 'calme', "Et moi, je n'avais rien d'autre de prévu.", '[dry humor, soft]'),
    G('p08', 'toit', 'THEO', 'excite', 'famille', "Il nous faut un nom ! Les Gardiens du Balcon ! Les Chevaliers du Compte à Rebours !", '[excited, joking]', onomato='ワッ'),
    G('p09', 'toit', 'SARAH', 'joie', 'famille', "Les Trente. Simple. Ça me va.", '[amused, warm]', cadrage='contre'),
    G('p10', 'toit', 'NOAH', 'sourireTriste', 'calme', "Pour la première fois depuis longtemps, je faisais partie de quelque chose.", '[inner voice, moved]', True, effet='etoiles'),
    PSY('p11', 21, "L'IDENTITÉ DE GROUPE", ["Appartenir à un groupe nous rend plus forts, plus courageux.", "Mais un « nous » très fort crée vite un « eux » à rejeter.", "Le bon groupe : celui qui accueille, pas celui qui exclut."],
        "Ça s'appelle l'identité de groupe. Un « nous » rend plus fort. Mais il crée vite un « eux ». Le piège, c'est d'oublier que les « eux » aussi peuvent avoir besoin d'aide.", symbole='∪'),
    G('p12', 'toit', 'JADE', 'sceptique', 'tension', "Et Lucas ? On le met dans quelle case ? Les « eux » ?", '[pointed]'),
    G('p13', 'toit', 'NOAH', 'determine', 'tension', "Non. Lucas, c'est celui qu'on doit protéger.", '[firm, clear]', cadrage='contre'),
    INDICE('p14', 12, j, "il n'est plus seul.\nC'est un début.", fond='toitNuit'),
    G('p15', 'chambre', 'NOAH', 'joie', 'calme', "Plus seul. Pour une fois, un indice m'apportait une bonne nouvelle.", '[inner voice, warm smile]', True, final=True, pad=2.0),
    FINJ('p16', 'SARAH', 'joie', j)])

def ep22():
    j = 9; return EP(j, 'Après les vacances', [
    S('p01', 'classe', 'tension', V('MOREL', "Madame Faure, ces élèves ont raison. Le balcon doit être fermé avant la soirée.", '[firm, respectful]'), DEUX,
      [A('MOREL', 'determine', 360, 1810, pose='presente', regard=1), A('FAURE', 'sceptique', 720, 1800, pose='brasCroises', regard=-1)]),
    G('p02', 'classe', 'FAURE', 'sceptique', 'tension', "Cette soirée a lieu depuis vingt ans, Monsieur Morel. Il n'y a jamais eu le moindre accident.", '[cold, dismissive]'),
    TITRE('p03', j),
    G('p04', 'classe', 'NOAH', 'presse', 'tension', "Justement ! Jamais… jusqu'au jour où il y en aura un !", '[urgent, frustrated]'),
    G('p05', 'classe', 'FAURE', 'neutre', 'tension', "Nous verrons après les vacances. Les travaux coûtent cher. Les dossiers prennent du temps.", '[bureaucratic, flat]', cadrage='contre'),
    G('p06', 'classe', 'MOREL', 'sombre', 'tension', "Après les vacances, la soirée aura déjà eu lieu.", '[bitter, quiet]'),
    G('p07', 'classe', 'FAURE', 'sceptique', 'menace', "Vous dramatisez. Comme toujours. Bonne journée.", '[icy, final]', onomato='ピシャ'),
    G('p08', 'classe', 'NOAH', 'sombre', 'tension', "« On a toujours fait comme ça. » La phrase la plus dangereuse du monde.", '[inner voice, bitter]', True),
    PSY('p09', 22, "LE BIAIS DU STATU QUO", ["On préfère que rien ne change, même quand changer serait mieux.", "« On a toujours fait comme ça » paraît plus sûr… même quand c'est faux.", "Se demander : « Si on partait de zéro, choisirait-on encore ça ? »"],
        "Ça s'appelle le biais du statu quo. On préfère que rien ne bouge, même quand ça devient dangereux. Changer fait peur. Ne rien faire a l'air plus sûr. Ça ne l'est pas.", symbole='='),
    D2('p10', 'couloir', 'calme', V('MOREL', "Elle ne bougera pas. Alors c'est nous qui bougerons. Je m'occupe des barrières.", '[decided, warm]'), ('NOAH', 'choc', 'repos'), ('MOREL', 'determine', 'poingsSerres')),
    G('p11', 'couloir', 'NOAH', 'joie', 'calme', "Vous êtes avec nous, monsieur ?", '[surprised, hopeful]'),
    G('p12', 'couloir', 'MOREL', 'sourireTriste', 'calme', "J'aurais dû l'être depuis le début.", '[regretful, sincere]', cadrage='contre'),
    MSG('p13', j, '23:59', "Un adulte de plus.\nLa dernière fois, vous étiez seuls.", '— Toi.', amb='calme'),
    G('p14', 'chambre', 'NOAH', 'determine', 'choc', "La dernière fois, on était seuls. Cette fois, non.", '[inner voice, determined]', True, final=True, pad=2.0),
    FINJ('p15', 'FAURE', 'sceptique', j)])

def ep23():
    j = 8; return EP(j, 'Lucas', [
    SOLO('p01', 'rue', 'menace', N("Ce soir-là, j'ai vu Lucas assis seul devant chez lui. Les yeux rouges. Lucas, qui ne pleurait jamais.", '[inner voice, surprised, soft]'), 'LUCAS', 'triste', 'assis'),
    TITRE('p02', j),
    D2('p03', 'rue', 'calme', V('NOAH', "Lucas ? Ça va ?", '[careful, gentle]'), ('NOAH', 'inquiet', 'mainsPoches'), ('LUCAS', 'sombre', 'assis')),
    G('p04', 'rue', 'LUCAS', 'sombre', 'tension', "Laisse-moi tranquille, Noah.", "[tired, hostile]"),
    G('p05', 'rue', 'NOAH', 'neutre', 'calme', "D'accord. Mais je m'assois quand même.", '[calm, stubborn]', cadrage='contre'),
    G('p06', 'rue', 'LUCAS', 'triste', 'calme', "Mon grand frère. À la maison, c'est moi son punching-ball. Depuis toujours.", '[quiet, ashamed]'),
    G('p07', 'rue', 'LUCAS', 'honte', 'calme', "Alors au lycée, c'est moi qui… Ouais. Je sais.", '[ashamed, barely audible]'),
    G('p08', 'rue', 'NOAH', 'sombre', 'calme', "Lucas cognait parce qu'on le cognait. Il passait la douleur au suivant. Comme un colis.", '[inner voice, understanding]', True),
    PSY('p09', 23, "LE BOUC ÉMISSAIRE", ["Quand on souffre sans pouvoir se défendre, on reporte sa colère sur plus faible.", "Le harceleur est souvent… quelqu'un qui est harcelé ailleurs.", "Ça n'excuse rien, mais ça montre où aider. Harcèlement : 3018, gratuit et anonyme."],
        "Ça s'appelle le bouc émissaire. Celui qui souffre sans pouvoir se défendre reporte sa colère sur plus faible. Ça n'excuse rien. Mais ça explique. Et ça montre où il faut aider.", symbole='→'),
    G('p10', 'rue', 'NOAH', 'sourireTriste', 'calme', "Ça ne t'excuse pas. Mais ça explique. Et il y a des gens à qui en parler. Morel, pour commencer.", '[gentle, firm]'),
    G('p11', 'rue', 'LUCAS', 'sceptique', 'calme', "Pourquoi tu m'aides, toi ? Je t'ai traité de fou devant tout le monde.", '[suspicious, softer]', cadrage='contre'),
    G('p12', 'rue', 'NOAH', 'determine', 'calme', "Parce que le 13, je ne veux pas te voir sur ce balcon.", '[sincere]'),
    G('p13', 'rue', 'LUCAS', 'sourireTriste', 'calme', "… On verra.", '[quiet, almost a yes]', cadrage='contre'),
    MSG('p14', j, '23:59', "Il commence à t'écouter.", '— Toi.', fond='rue', amb='calme'),
    G('p15', 'chambre', 'NOAH', 'sourireTriste', 'calme', "« On verra. » Venant de Lucas, c'était presque un oui.", '[inner voice, hopeful]', True, final=True, pad=2.0),
    FINJ('p16', 'LUCAS', 'sourireTriste', j)])

def ep24():
    j = 7; return EP(j, 'La soirée', [
    S('p01', 'gymnase', 'tension', V('FAURE', "La soirée du 13 aura lieu, comme chaque année, dans le vieux gymnase. Fraîchement repeint !", '[proud, official]'), [[0, 540, 1060, 1.0], [5, 540, 1030, 1.15]],
      [A('FAURE', 'joie', 540, 1800, pose='presente'), A('THEO', 'sceptique', 200, 1880, regard=1), A('NOAH', 'inquiet', 880, 1880, pose='mainsPoches', regard=-1)]),
    G('p02', 'gymnase', 'THEO', 'excite', 'famille', "Ils ont repeint la rambarde rouillée ? Génial. Elle est toujours rouillée, mais en joli.", '[sarcastic, joking]'),
    TITRE('p03', j),
    D2('p04', 'gymnase', 'tension', V('MOREL', "Une couche de peinture sur de la rouille. Ça brille. Ça ne tient pas mieux.", '[bitter, low]'), ('NOAH', 'inquiet', 'mainsPoches'), ('MOREL', 'sombre', 'brasCroises')),
    G('p05', 'gymnase', 'NOAH', 'inquiet', 'tension', "Et personne ne s'inquiète ?", '[incredulous]'),
    G('p06', 'gymnase', 'MOREL', 'sombre', 'tension', "Vingt ans sans accident. Alors tout le monde s'est habitué. Même le danger a l'air normal.", '[weary, slow]', cadrage='contre'),
    PSY('p07', 24, "LA NORMALISATION DU DANGER", ["Quand un risque ne cause pas d'accident, on finit par le trouver normal.", "Chaque « ça s'est bien passé » rend le danger un peu plus invisible.", "Se rappeler : « Rien n'est arrivé » ne veut pas dire « c'est sûr »."],
        "Ça s'appelle la normalisation de la déviance. Un risque qui ne fait pas d'accident devient… normal. Chaque fois que ça passe, on regarde un peu moins. Jusqu'au jour où ça ne passe plus.", illu='sablier'),
    D2('p08', 'gymnase', 'tension', V('JADE', "Les vis de la rambarde. Regarde. On peut les tourner avec les doigts.", '[alarmed, quiet]'), ('JADE', 'choc', 'presente'), ('SARAH', 'inquiet', 'mainsBouche')),
    G('p09', 'gymnase', 'SARAH', 'determine', 'tension', "Il faut le prouver. Une vidéo. Maintenant.", '[decisive]'),
    G('p10', 'gymnase', 'ILYES', 'determine', 'tension', "J'ai tout filmé. On l'envoie au rectorat ce soir.", '[calm, efficient]', cadrage='contre'),
    MSG('p11', j, '23:59', "Bien.\nMais une vidéo ne suffira pas. Pas cette fois.", '— Toi.', fond='gymnaseNuit'),
    G('p12', 'chambre', 'NOAH', 'sombre', 'choc', "Pas cette fois… Alors qu'est-ce qui suffira ?", '[inner voice, worried]', True, final=True, pad=2.0),
    FINJ('p13', 'MOREL', 'sombre', j)])

def ep25():
    j = 6; return EP(j, 'Sarah', [
    dict(MSG('p01', j, '07:40', "Prends soin de lui.\nIl ne te le dira pas, mais il a peur.", '— Toi.', fond='lycee'), expediteur='Noah'),
    G('p02', 'lycee', 'SARAH', 'choc', 'tension', "Noah… J'ai reçu un message. De ton numéro.", '[shaken, quiet]'),
    TITRE('p03', j),
    G('p04', 'lycee', 'SARAH', 'triste', 'tension', "« Il a peur. » Tu as peur, Noah ? Tu ne me l'as jamais dit.", '[crying, hurt]', effet='larmes'),
    G('p05', 'lycee', 'NOAH', 'inquiet', 'tension', "Sarah pleurait. Puis Jade s'est mise à trembler. Théo ne faisait plus de blagues. La panique passait de l'un à l'autre.", '[inner voice, fast, anxious]', True),
    G('p06', 'lycee', 'THEO', 'inquiet', 'tension', "Si même Sarah reçoit des messages… on est tous fichus.", '[panicking]'),
    G('p07', 'lycee', 'JADE', 'inquiet', 'tension', "Et si on ne pouvait rien empêcher ? Et si c'était écrit ?", '[anxious, fast]', cadrage='contre'),
    G('p08', 'lycee', 'ILYES', 'neutre', 'calme', "Stop. Respirez. Tous. Inspirez… Expirez.", '[very calm, slow, steady]', effet='etoiles'),
    PSY('p09', 25, "LA CONTAGION ÉMOTIONNELLE", ["Les émotions passent d'une personne à l'autre, comme un virus.", "La panique se propage… mais le calme aussi.", "Se protéger : ralentir sa respiration. Le calme d'une seule personne apaise tout un groupe."],
        "Ça s'appelle la contagion émotionnelle. La peur passe de l'un à l'autre, comme un rhume. Mais le calme aussi. Il avait suffi qu'Ilyès respire lentement… pour que tout le monde respire.", symbole='♡'),
    G('p10', 'lycee', 'NOAH', 'sourireTriste', 'calme', "Oui, Sarah. J'ai peur. Depuis trente jours. Et depuis bien avant, en vrai.", '[honest, vulnerable]'),
    G('p11', 'lycee', 'SARAH', 'sourireTriste', 'calme', "Enfin. Merci de me l'avoir dit.", '[relieved, tender]', cadrage='contre'),
    MSG('p12', j, '23:59', "Tu as dit la vérité.\nLa dernière fois, tu ne l'as jamais dite.", '— Toi.', amb='calme'),
    G('p13', 'chambre', 'NOAH', 'sourireTriste', 'calme', "J'avais dit la vérité. Et le monde ne s'était pas écroulé.", '[inner voice, light]', True, final=True, pad=2.0),
    FINJ('p14', 'SARAH', 'sourireTriste', j)])

def ep26():
    j = 5; return EP(j, 'Le plan', [
    dict(id='p01', plan='enquete', ambiance='tension', voix=N("Cinq jours. On a arrêté de chercher qui. On a décidé comment.", '[inner voice, determined]'),
         photos=[['SARAH', 'determine', 'Sarah : secours'], ['JADE', 'determine', 'Jade : musique'], ['THEO', 'determine', 'Théo : Lucas'], ['ILYES', 'determine', 'Ilyès : vidéo'], ['MOREL', 'determine', 'Morel : barrières'], ['NOAH', 'determine', 'Noah : ?']],
         liens=[['SARAH', 'NOAH'], ['JADE', 'NOAH'], ['THEO', 'NOAH'], ['ILYES', 'NOAH'], ['MOREL', 'NOAH']], centre='LE 13'),
    TITRE('p02', j),
    G('p03', 'toit', 'SARAH', 'determine', 'tension', "Si la rambarde bouge, alors j'appelle les secours. Tout de suite. Sans hésiter.", '[firm, clear]'),
    G('p04', 'toit', 'JADE', 'determine', 'tension', "Si quelqu'un monte, alors je coupe la musique. Tout le monde regardera.", '[cool, decided]', cadrage='contre'),
    G('p05', 'toit', 'THEO', 'determine', 'tension', "Si Lucas s'approche de l'escalier, alors je fais le plus gros scandale de ma vie. Je suis doué pour ça.", '[determined, a little proud]'),
    G('p06', 'toit', 'ILYES', 'determine', 'tension', "Si ça dérape, alors je filme. Personne ne pourra dire qu'il ne savait pas.", '[calm, serious]', cadrage='contre'),
    G('p07', 'gymnase', 'MOREL', 'determine', 'tension', "Et moi, j'installe des barrières et des tapis sous le balcon. Avec ou sans l'accord de Mme Faure.", '[resolute]'),
    PSY('p08', 26, "LE « SI… ALORS »", ["« Je ferai attention » ne marche presque jamais.", "« Si telle chose arrive, alors je fais ça » marche beaucoup mieux.", "Le cerveau a déjà la réponse : il n'a plus qu'à appuyer sur le bouton."],
        "Ça s'appelle l'intention de mise en œuvre. « Je ferai attention », ça ne marche pas. « Si ça arrive, alors je fais ça », ça marche. Le cerveau a déjà la réponse. Il n'hésite plus.", symbole='⇒'),
    G('p09', 'toit', 'SARAH', 'sceptique', 'tension', "Et toi, Noah ? C'est quoi, ton « si… alors » ?", '[curious, worried]'),
    G('p10', 'toit', 'NOAH', 'determine', 'tension', "Si Lucas monte sur le balcon… alors je monte le chercher.", '[quiet, certain]', cadrage='contre', effet='focus'),
    G('p11', 'toit', 'SARAH', 'choc', 'tension', "Noah, non. Tu as le vertige !", '[alarmed]'),
    MSG('p12', j, '23:59', "C'est exactement ce que tu avais dit.\nLa dernière fois.", '— Toi.', fond='toitNuit'),
    G('p13', 'chambre', 'NOAH', 'choc', 'choc', "La dernière fois… j'avais dit la même chose. Mot pour mot.", '[inner voice, chilled]', True, effet='focus', final=True, pad=2.0),
    FINJ('p14', 'NOAH', 'determine', j)])

def ep27():
    j = 4; return EP(j, 'Tu as tout faux', [
    MSG('p01', j, '06:06', "Tu as tout faux.\nCe n'est pas Lucas.", '— Toi.'),
    G('p02', 'chambre', 'NOAH', 'choc', 'choc', "Pas Lucas ? Alors qui ?!", '[panicked, loud]', effet='focus', onomato='ドン', sfx=IMPACT()),
    TITRE('p03', j),
    SOLO('p04', 'chambre', 'menace', N("Tout s'écroulait. Le plan, les barrières, les « si… alors ». Tout reposait sur Lucas.", '[inner voice, crushed]'), 'NOAH', 'triste', 'genoux'),
    G('p05', 'chambre', 'NOAH', 'presse', 'tension', "J'étais tellement sûr de moi. Tellement sûr d'avoir compris.", '[frustrated, broken]'),
    PSY('p06', 27, "L'EXCÈS DE CONFIANCE", ["Plus on croit avoir compris, moins on vérifie.", "Même les experts tombent dans le piège : ils voient ce qu'ils attendent.", "Se protéger : garder un « Et si je me trompais ? » jusqu'au bout."],
        "Ça s'appelle l'excès de confiance. Plus on se croit sûr, moins on vérifie. Même les experts s'y font prendre. J'avais arrêté de douter. C'était ma plus grosse erreur.", symbole='!'),
    D2('p07', 'couloir', 'tension', V('JADE', "Noah. Malo… celui qui l'a rattrapé, d'après toi, il s'appelait comment ?", '[slow, careful]'), ('NOAH', 'fatigue', 'mainsPoches'), ('JADE', 'sombre', 'brasCroises')),
    G('p08', 'couloir', 'NOAH', 'sceptique', 'tension', "Je ne sais pas. L'article ne donnait pas son nom.", '[tired]'),
    G('p09', 'couloir', 'JADE', 'sombre', 'menace', "Ce jour-là, le danger, ce n'était pas pour celui qui était monté. C'était pour celui qui était monté le chercher.", '[grave, slow]', cadrage='contre'),
    G('p10', 'couloir', 'NOAH', 'choc', 'choc', "Celui qui monte… le chercher.", '[whisper, realizing]', effet='focus'),
    G('p11', 'couloir', 'NOAH', 'choc', 'menace', "« Si Lucas monte, alors je monte. » C'était mon plan. Mon propre plan.", '[inner voice, horrified]', True),
    MSG('p12', j, '23:59', "Relis tout.\nDepuis le début.", '— Toi.'),
    G('p13', 'chambre', 'NOAH', 'sombre', 'choc', "Relire tout. Chaque indice.", '[determined whisper]', final=True, pad=2.0),
    FINJ('p14', 'NOAH', 'choc', j)])

def ep28():
    j = 3; return EP(j, 'La liste', [
    SOLO('p01', 'chambre', 'menace', N("Minuit. J'ai relu tous les messages. Un par un.", '[inner voice, slow]'), 'NOAH', 'fatigue', 'regardeTel'),
    TITRE('p02', j),
    dict(id='p03', plan='enquete', ambiance='menace', voix=N("Il ne dort plus. Il ment à ceux qui l'aiment. Personne ne le voit vraiment. Il a peur de tomber. Il porte toujours le même sweat.", '[inner voice, reading slowly, dread]'),
         photos=[['NOAH', 'fatigue', 'Ne dort plus'], ['NOAH', 'honte', 'Ment à Sarah'], ['NOAH', 'triste', 'Invisible'], ['NOAH', 'inquiet', 'Vertige'], ['NOAH', 'sombre', 'Seul'], ['NOAH', 'neutre', 'Sweat gris']], liens=[], centre='MOI'),
    G('p04', 'chambre', 'NOAH', 'choc', 'choc', "C'était moi. Chaque indice. Depuis le premier jour.", '[shocked, quiet]', effet='focus', onomato='ドクン'),
    G('p05', 'chambre', 'NOAH', 'sombre', 'tension', "J'avais vu les défauts de tout le monde. Lucas, Jade, Morel, Ilyès. Jamais les miens.", '[inner voice, humbled]', True),
    PSY('p06', 28, "LA TACHE AVEUGLE", ["On repère facilement les biais… chez les autres.", "Les nôtres restent invisibles, comme une tache au milieu de notre regard.", "Se protéger : demander aux autres. Ils voient ce que nous ne voyons pas."],
        "Ça s'appelle la tache aveugle. On voit les erreurs des autres en un clin d'œil. Les nôtres, jamais. Comme une tache au milieu de notre propre regard.", symbole='●'),
    G('p07', 'chambre', 'NOAH', 'inquiet', 'tension', "Sauf un. L'indice numéro un. « Il rit plus fort que tous les autres. »", '[thinking, uneasy]'),
    G('p08', 'chambre', 'NOAH', 'sourireTriste', 'tension', "Moi, je ne ris jamais. Ça, ça ne pouvait pas être moi.", '[bitter half smile]'),
    MSG('p09', j, '23:59', "Pas encore.", '— Toi.', d=7.0),
    G('p10', 'chambre', 'NOAH', 'choc', 'choc', "Pas encore… ?", '[whisper, stunned]', effet='focus', final=True, pad=2.2),
    FINJ('p11', 'NOAH', 'sourireTriste', j)])

def ep29():
    j = 2; return EP(j, 'Lettre à moi', [
    D2('p01', 'toit', 'calme', V('SARAH', "Si ton meilleur ami vivait tout ça, tu lui dirais quoi ?", '[gentle, thoughtful]'), ('NOAH', 'fatigue', 'mainsPoches'), ('SARAH', 'sourireTriste', 'repos')),
    G('p02', 'toit', 'NOAH', 'sourireTriste', 'calme', "Mon meilleur ami, c'est toi.", '[soft, small smile]'),
    TITRE('p03', j),
    G('p04', 'toit', 'SARAH', 'joie', 'calme', "Alors parle-toi comme tu me parlerais. Écris-toi une lettre. Au Noah d'il y a trente jours.", '[warm, encouraging]', cadrage='contre'),
    SOLO('p05', 'chambre', 'calme', N("Alors j'ai écrit. Pas comme on se parle à soi-même. Comme on parle à quelqu'un qu'on aime.", '[inner voice, tender]'), 'NOAH', 'sourireTriste', 'regardeTel'),
    G('p06', 'chambre', 'NOAH', 'sourireTriste', 'calme', "Salut. Tu ne dors pas, je sais. Tu crois que tu dois tout porter tout seul. Tu as tort.", '[inner voice, writing, gentle]', True),
    G('p07', 'chambre', 'NOAH', 'joie', 'calme', "Parle à Sarah. Écoute Jade. Laisse Ilyès s'asseoir. Et dis pardon à Lucas. Il en a besoin.", '[inner voice, warm, slow]', True, effet='etoiles'),
    PSY('p08', 29, "LA DISTANCIATION", ["On est souvent bien plus dur avec soi-même qu'avec un ami.", "Se parler à la deuxième personne, ou par son prénom, aide à prendre du recul.", "Se demander : « Qu'est-ce que je dirais à mon meilleur ami, à ma place ? »"],
        "Ça s'appelle la distanciation. On est bien plus dur avec soi qu'avec un ami. Se parler comme à quelqu'un qu'on aime aide à y voir clair. Et à se pardonner.", symbole='✉'),
    dict(MSG('p09', j, '01:12', "Programmer l'envoi ?\nDestinataire : Moi\nDate : 15 décembre, 03:12", 'ENVOYER', amb='tension', d=9.0), expediteur='Programmer un message'),
    G('p10', 'chambre', 'NOAH', 'choc', 'tension', "Le 15 décembre. Trois heures douze. La nuit du tout premier message.", '[inner voice, amazed whisper]', True, effet='focus'),
    G('p11', 'chambre', 'NOAH', 'determine', 'choc', "Et j'ai appuyé sur « Envoyer ».", '[inner voice, calm, decided]', True, final=True, pad=2.2, sfx=IMPACT(1.2)),
    FINJ('p12', 'NOAH', 'determine', j) | dict(grand='J-1')], suivant="Demain · L'épisode final : J-1")

def ep30():
    j = 1; return EP(j, 'Le dernier jour', [
    S('p01', 'gymnaseFete', 'famille', N("Le 13 janvier. La soirée. Musique, guirlandes, deux cents élèves. Et un balcon.", '[inner voice, tense]'), [[0, 540, 1080, 1.0], [5, 540, 1050, 1.1]],
      [A('THEO', 'joie', 160, 1870, pose='brasLeves'), A('SARAH', 'joie', 360, 1850), A('NOAH', 'inquiet', 560, 1840, pose='mainsPoches'), A('JADE', 'neutre', 760, 1850, pose='brasCroises'), A('ILYES', 'neutre', 950, 1870, pose='mainsPoches')]),
    TITRE('p02', j),
    G('p03', 'gymnaseFete', 'MOREL', 'determine', 'tension', "Barrières en place. Tapis en place. Personne ne passe.", '[low, focused]'),
    G('p04', 'gymnaseFete', 'THEO', 'excite', 'famille', "Agent Théo en position. Prêt pour le plus gros scandale du siècle.", '[whisper, excited]', cadrage='contre'),
    G('p05', 'gymnaseFete', 'NOAH', 'sourireTriste', 'calme', "Pour la première fois de ma vie, j'étais à une soirée. Avec des amis.", '[inner voice, moved]', True),
    G('p06', 'gymnaseFete', 'LUCAS', 'inquiet', 'tension', "Et puis ses potes ont scandé son nom. Lucas a regardé l'escalier.", '[inner voice, dread]', True),
    G('p07', 'gymnaseFete', 'LUCAS', 'inquiet', 'menace', "Bon… Dix secondes. Juste une vidéo.", '[nervous, forcing himself]'),
    G('p08', 'gymnaseFete', 'JADE', 'determine', 'choc', "Musique coupée !", '[shouting, decisive]', onomato='シーン', sfx=IMPACT()),
    G('p09', 'gymnaseFete', 'THEO', 'presse', 'choc', "Lucas ! Descends ! Tout le monde te regarde, c'est bon, t'as gagné !", '[shouting, desperate]'),
    G('p10', 'gymnaseFete', 'NOAH', 'determine', 'menace', "Il ne descendait pas. Bloqué. Le vertige, comme moi. Si Lucas monte… alors je monte.", '[inner voice, fast, scared but decided]', True, effet='focus'),
    G('p11', 'gymnaseFete', 'NOAH', 'determine', 'menace', "Lucas. Regarde-moi. Donne-moi la main. On descend ensemble.", '[calm, shaking voice]'),
    G('p12', 'gymnaseFete', 'LUCAS', 'triste', 'menace', "J'peux pas bouger, Noah…", '[terrified, small voice]', cadrage='contre'),
    G('p13', 'gymnaseFete', 'NOAH', 'sourireTriste', 'menace', "Si. Un pas. Puis un autre. Je suis là.", '[gentle, steady]'),
    G('p14', 'gymnaseFete', 'NOAH', 'inquiet', 'menace', "Lucas a atteint l'escalier. Et c'est là, sous mes pieds… que la rambarde a cédé.", '[inner voice, slow, dread]', True),
    G('p15', 'gymnaseCasse', 'NOAH', 'choc', 'choc', "Ah… !", '[gasp, falling]', effet='focus', onomato='バキッ', sfx=IMPACT()),
    S('p16', 'gymnaseCasse', 'choc', V('SARAH', "On te tient ! Noah, on te tient !", '[screaming, desperate]'), [[0, 540, 1080, 1.0], [3, 540, 1050, 1.15]],
      [A('SARAH', 'presse', 180, 1860, pose='brasLeves', regard=1), A('LUCAS', 'presse', 380, 1840, pose='brasLeves', regard=1), A('THEO', 'presse', 580, 1850, pose='brasLeves'), A('JADE', 'presse', 780, 1850, pose='brasLeves', regard=-1), A('ILYES', 'presse', 960, 1870, pose='brasLeves', regard=-1)]),
    G('p17', 'gymnaseCasse', 'NOAH', 'choc', 'choc', "Cinq mains. Sarah, Jade, Théo, Ilyès. Et Lucas. Tous ceux qui n'étaient pas là… il y a trente jours.", '[inner voice, overwhelmed]', True),
    G('p18', 'gymnaseCasse', 'MOREL', 'presse', 'choc', "Tirez ! Ensemble ! Maintenant !", '[shouting, commanding]', cadrage='contre'),
    G('p19', 'gymnaseFete', 'NOAH', 'joie', 'famille', "Ha… haha… Je suis vivant… Je suis vivant !", '[laughing, relieved, louder and louder]', effet='etoiles', onomato='ハハ'),
    G('p20', 'gymnaseFete', 'SARAH', 'joie', 'famille', "Tu ris ? Noah… tu ris !", '[laughing through tears]', cadrage='contre'),
    G('p21', 'gymnaseFete', 'NOAH', 'joie', 'calme', "Je riais. Plus fort que tous les autres. Celui qui allait disparaître… c'était le Noah d'avant. Le Noah tout seul.", '[inner voice, warm, emotional]', True),
    PSY('p22', 30, "L'EFFET PAPILLON", ["Un tout petit changement peut transformer toute une histoire.", "Un message, une main tendue, un « pardon »… et le dernier jour n'est plus le même.", "Se rappeler : nos petits gestes comptent plus qu'on ne le croit."],
        "Ça s'appelle l'effet papillon. Un battement d'ailes peut changer la météo à l'autre bout du monde. Un message. Un pardon. Une main tendue. Et le dernier jour… n'est plus le même.", symbole='∞'),
    SOLO('p23', 'chambre', 'calme', N("Cette nuit-là, j'ai dormi. Douze heures d'affilée.", '[inner voice, peaceful]'), 'NOAH', 'fatigue', 'teteBasse'),
    MSG('p24', 0, '06:06', "Merci.\nTu l'as empêché.", '— Toi.', amb='calme'),
    D2('p25', 'lycee', 'calme', V('SARAH', "Alors ? Plus de messages ?", '[playful, light]'), ('NOAH', 'joie', 'mainsPoches'), ('SARAH', 'joie', 'repos')),
    G('p26', 'lycee', 'NOAH', 'joie', 'calme', "Plus jamais. C'est fini.", '[relieved, smiling]'),
    dict(MSG('p27', 30, '08:12', "Dans 30 jours, quelqu'un de ta classe va disparaître.\nToi seule peux l'empêcher.", 'J-30', fond='lycee', d=9.0), date=date_j(0)),
    G('p28', 'lycee', 'SARAH', 'choc', 'choc', "Noah… Mon téléphone vient de vibrer.", '[whisper, frozen]', effet='focus', final=True, pad=2.4, sfx=[dict(nom='vibre', a=0)]),
    dict(FIN('p29', 'SARAH', 'choc', 0), grand='FIN', appel="Merci d'avoir suivi le compte à rebours · PsychoSaga")],
    suivant='Saison 2 · bientôt')

EPISODES = {1: ep01, **{n: globals()[f'ep{n:02d}'] for n in range(2, 31) if f'ep{n:02d}' in globals()}}
if __name__ == '__main__':
    for n in sys.argv[1:]:
        ep = EPISODES[int(n)]()
        for q in ep['plans']:  # prononciation forcée des prénoms difficiles
            v = q.get('voix')
            if v and 'Ilyès' in v['texte'] and 'dit' not in v: v['dit'] = v['texte'].replace('Ilyès', 'Ilyèsse')
        d = Path(__file__).resolve().parent.parent / 'trente_jours' / f'ep{int(n):02d}'; d.mkdir(parents=True, exist_ok=True)
        (d / 'script.json').write_text(json.dumps(ep, ensure_ascii=False, indent=1)); print('ok', d, len(ep['plans']), 'plans')
