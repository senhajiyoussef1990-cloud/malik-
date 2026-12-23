"""Épisodes de la saison 2 : scénario compact -> le_manipulateur/epNN/script.json
usage : python3 outils/saison2.py 11 [12 ...]   puis outils/preparer.py (durées estimées tant que les voix manquent)"""
import json, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent / 'le_manipulateur'
def v(perso, texte, jeu, off=False, **k): d = dict(perso=perso, texte=texte, jeu=f'[{jeu}]', **k); return {**d, 'off': True} if off else d
def gros(id, decor, perso, expr, voix, amb='calme', **k): return dict(id=id, plan='gros', decor=decor, perso=perso, expr=expr, ambiance=amb, voix=voix, **k)
def scene(id, decor, acteurs, voix, amb='calme', **k): return dict(id=id, plan='scene', decor=decor, ambiance=amb, voix=voix, acteurs=[dict(perso=p, expr=e, x=540, y=1830, **({'pose': q[0]} if q else {})) for p, e, *q in acteurs], **k)
P3 = [[[30, 130], [555, 130], [505, 810], [30, 810]], [[590, 130], [1050, 130], [1050, 810], [540, 810]], [[30, 845], [1050, 845], [1050, 1390], [30, 1390]]]   # deux cases hautes, une large ; le sous-titre a le papier du bas pour lui
def planche(id, cases, voix, debuts, amb='calme', **k): return dict(id=id, plan='planche', ambiance=amb, voix=voix, cases=[dict(poly=p, debut=d, scene=dict(decor=c[0], acteurs=[dict(perso=c[1], expr=c[2], x=540, y=1800)]), **({'dx': [-1, 1, 0][i]} if i < 2 else {'dy': 1})) for i, (p, c, d) in enumerate(zip(P3, cases, debuts))], **k)
IMP = [dict(nom='impact', a=0)]; ROSE = dict(toile=True, couleur='#e0408a', yeux='#ff8ad0', yeuxHalo='#ff4fb0', kanji='蜘蛛の巣')
E = {}
E['11'] = dict(numero=1, titre='Ici, tu es chez toi', suivant='Épisode 2 : La porte fermée', plans=[
 # --- accroche
 scene('p01', 'chambre', [('INES', 'ebloui', 'regardeTel')], v('RAYAN', "Ma petite sœur a disparu. Pourtant, elle est dans sa chambre.", 'inner voice, low, haunted', True), 'toile'),
 gros('p02', 'chambre', 'INES', 'joie', v('RAYAN', "Elle a douze ans. Et quelqu'un est en train de me la voler.", 'inner voice, tense', True), 'toile', pad=.8),
 dict(id='p03', plan='titre', duree=3.2, ambiance='choc', sfx=[dict(nom='impact', a=.1)], ligne='SAISON 2 · ÉPISODE 1', **ROSE),
 # --- la chaîne
 scene('p04', 'toit', [('YANIS', 'excite', 'pointe'), ('RAYAN', 'joie', 'mainsPoches')], v('YANIS', "Ça tourne, frère ! Trois, deux, un… Vas-y !", 'excited, playful'), 'famille'),
 gros('p05', 'toit', 'RAYAN', 'determine', v('RAYAN', "Salut, moi, c'est Rayan. Un homme nous a volé dix-huit mille euros. Et je vais vous montrer comment.", 'confident, to camera'), 'famille'),
 planche('p06', [('prison', 'VICTOR', 'sombre'), ('pont', 'LEA', 'neutre'), ('toit', 'YANIS', 'joie')], v('RAYAN', "Victor en prison, Léa partie avec son carnet… Yanis et moi, on avait ouvert une chaîne. Pour que plus personne ne se fasse avoir.", 'calm, narrating', True), [0, 1.3, 2.6], 'famille', decor='toit'),
 gros('p07', 'toit', 'YANIS', 'excite', v('YANIS', "Cent mille abonnés, Rayan ! Cent mille ! On est des stars !", 'overjoyed, shouting'), 'famille'),
 gros('p08', 'toit', 'RAYAN', 'sourireTriste', v('RAYAN', "J'apprenais aux autres à se protéger. Et je n'ai rien vu chez moi.", 'inner voice, regretful', True), 'calme', pad=.7),
 # --- la maison
 scene('p09', 'cuisine', [('NADIA', 'neutre'), ('INES', 'neutre', 'regardeTel')], v('NADIA', "Inès, pose ce téléphone. On mange.", 'gentle, tired'), 'famille'),
 gros('p10', 'cuisine', 'INES', 'neutre', v('INES', "Deux minutes, maman. C'est important.", 'distracted'), 'famille', mouv=[[1.38, 1.46, .5, .5, .76, .74]]),
 gros('p11', 'cuisine', 'RAYAN', 'joie', v('RAYAN', "Plus important que les pâtes de maman ? Impossible.", 'teasing, warm'), 'famille'),
 gros('p12', 'cuisine', 'INES', 'sombre', v('INES', "De toute façon, vous ne comprenez jamais rien.", 'annoyed, hurt'), 'calme'),
 scene('p13', 'cuisine', [('NADIA', 'triste')], v('NADIA', "Avant, elle me racontait tout.", 'sad, quiet'), 'calme', pad=.9),
 # --- la voix derrière la porte
 scene('p14', 'couloir', [('RAYAN', 'inquiet')], v('RAYAN', "Cette nuit-là, il y avait de la lumière sous sa porte. Et une voix. Une voix que je ne connaissais pas.", 'inner voice, whispering, suspense', True), 'toile'),
 dict(id='p15', plan='feed', ambiance='toile', fond='chambre', fondImage='p01', basCom=1335, compte='@maelle.ardent', abonnes=[2013400, 2013900], likes=126000, commentaires=[['@lilou.13', 'Tu es ma lumière 💖'], ['@noa_', 'Je me sens moins seul ici'], ['@ines.b', 'Coucou Maëlle !! 🌟']], sfx=[dict(nom='vibre', a=.2)],
      scene=dict(decor='studio', acteurs=[dict(perso='MAELLE', expr='joie', x=540, y=1740)]), voix=v('MAELLE', "Coucou, mes étoiles ! Ici, personne ne te juge. Ici, tu es chez toi.", 'soft, warm, smiling, intimate')),
 gros('p16', 'studio', 'MAELLE', 'joie', v('MAELLE', "Oh ! Inès est là ! Ma petite étoile ! Tu m'as manqué !", 'delighted, affectionate'), 'toile'),
 gros('p17', 'chambre', 'INES', 'ebloui', v('INES', "Elle a dit mon prénom… Devant tout le monde !", 'amazed, breathless'), 'toile'),
 gros('p18', 'studio', 'MAELLE', 'charme', v('MAELLE', "Toi, tu n'es pas comme les autres. Je l'ai vu tout de suite.", 'gentle, slow, intimate'), 'toile'),
 planche('p19', [('chambre', 'INES', 'joie'), ('studio', 'MAELLE', 'joie'), ('chambre', 'INES', 'ebloui')], v('RAYAN', "En dix secondes, elle a reçu deux cents cœurs. Deux cents inconnus, pour lui dire qu'elle était géniale.", 'uneasy, narrating', True), [0, 1.2, 2.6], 'toile', decor='chambre'),
 # --- choisie
 scene('p20', 'chambre', [('RAYAN', 'inquiet')], v('RAYAN', "Inès ? À qui tu parles ?", 'worried'), 'calme'),
 gros('p21', 'chambre', 'INES', 'sceptique', v('INES', "À Maëlle. Elle, au moins, elle m'écoute.", 'defensive'), 'calme'),
 gros('p22', 'chambre', 'RAYAN', 'sceptique', v('RAYAN', "Maëlle qui ?", 'suspicious'), 'calme'),
 gros('p23', 'chambre', 'INES', 'joie', v('INES', "Maëlle Ardent ! Deux millions d'abonnés. Et c'est moi qu'elle a choisie.", 'proud, dreamy'), 'calme'),
 gros('p24', 'chambre', 'RAYAN', 'choc', v('RAYAN', "Choisie. C'était le mot de Victor.", 'inner voice, chilled', True), 'menace', effet='focus', onomato='ゴゴゴ', sfx=IMP, pad=.8),
 # --- la technique
 scene('p25', 'toit', [('YANIS', 'sceptique', 'regardeTel'), ('RAYAN', 'sombre', 'brasCroises')], v('YANIS', "J'ai tout regardé, frère. Elle ne dit que des gentillesses. C'est quoi, le problème ?", 'puzzled'), 'calme'),
 gros('p26', 'toit', 'RAYAN', 'determine', v('RAYAN', "Justement. C'est trop. Trop gentil, trop vite, pour quelqu'un qu'elle n'a jamais vu.", 'serious'), 'calme'),
 dict(id='p27', plan='technique', ambiance='calme', numero=11, nom='LE LOVE BOMBING', illustration='coeurs', pad=1.4, points=["Le « bombardement d'amour » : trop de compliments, trop vite.", "Tu t'y habitues… puis on te les retire, pour te faire obéir.", "Se protéger : un vrai lien prend du temps. Trop, trop vite : méfie-toi."],
      voix=v('RAYAN', "Ça s'appelle le love bombing. On te couvre de compliments, très vite, très fort. Et quand tu ne peux plus t'en passer… on te les retire.", 'calm, explanatory', True)),
 # --- le manque
 scene('p28', 'chambre', [('INES', 'triste', 'regardeTel')], v('RAYAN', "Le lendemain, Maëlle n'a pas répondu. Pas un cœur. Pas un mot.", 'inner voice, sad', True), 'calme'),
 gros('p29', 'chambre', 'INES', 'triste', v('INES', "J'ai dû dire quelque chose de mal…", 'crying softly'), 'calme', effet='larmes'),
 gros('p30', 'chambre', 'RAYAN', 'inquiet', v('RAYAN', "Inès, regarde-moi. Tu n'as rien fait.", 'gentle, worried'), 'calme'),
 gros('p31', 'chambre', 'INES', 'honte', v('INES', "Si ! C'est à cause de toi ! Elle dit que tu es jaloux !", 'angry, crying'), 'choc'),
 gros('p32', 'chambre', 'RAYAN', 'choc', v('RAYAN', "Elle t'a parlé… de moi ?", 'stunned, low'), 'menace', pad=.7),
 dict(id='p33', plan='sms', ambiance='menace', duree=7.4, heure='22:14', date='jeudi 11 mars', expediteur='Maëlle ♥', message="Je te pardonne, mon étoile.\nMais n'en parle pas à ton frère.\nC'est notre secret.", signature='♥', sfx=[dict(nom='vibre', a=.6)]),
 gros('p34', 'chambre', 'RAYAN', 'determine', v('RAYAN', "Un adulte qui demande un secret à un enfant, ce n'est jamais un cadeau.", 'inner voice, firm', True), 'menace'),
 # --- le colis
 scene('p35', 'cuisine', [('NADIA', 'neutre')], v('NADIA', "Inès ? Il y a un colis pour toi.", 'surprised'), 'famille'),
 scene('p36', 'cuisine', [('INES', 'joie')], v('INES', "Des boucles d'oreilles en cœur ! Les mêmes que Maëlle !", 'overjoyed'), 'famille'),
 gros('p37', 'cuisine', 'NADIA', 'inquiet', v('NADIA', "Qui lui a donné notre adresse ?", 'alarmed'), 'menace'),
 gros('p38', 'cuisine', 'INES', 'inquiet', v('INES', "Personne… Je te jure, maman.", 'small voice, scared'), 'menace', mouv=[[1.38, 1.46, .5, .5, .8, .78]]),
 dict(id='p39', plan='carte', ambiance='menace', titre='Pour Inès', lignes=['Bienvenue', 'à la maison.'], signature='M.', pad=1.6, voix=v('RAYAN', "Dans la boîte, une carte. Signée d'une seule lettre.", 'inner voice, tense', True)),
 gros('p40', 'cuisine', 'RAYAN', 'choc', v('RAYAN', "M… Comme dans le carnet de Léa.", 'realizing, breathless'), 'menace', effet='focus', sfx=IMP),
 dict(id='p41', plan='carnet', ambiance='menace', titre='Le Cercle', entoure=1, onomato='ゴゴゴ', pad=.8, lignes=['V. Sorel — Paris — arrêté.', 'M. — Lyon — 40 recrues.', 'K. — Marseille — 65 recrues.', 'Tout en haut : ???'], reprise='ep10/voix/p34.wav', voix=v('LEA', "Victor n'était qu'un étage, Rayan. Il y en a d'autres. Dans d'autres villes.", 'low, serious', True)),
 gros('p42', 'cuisine', 'RAYAN', 'determine', v('RAYAN', "Le Cercle n'a pas disparu. Il a changé de visage.", 'low, determined'), 'menace', pad=.8),
 # --- dans le studio
 scene('p43', 'studio', [('MAELLE', 'neutre')], v('MAELLE', "C'est bien elle ? La sœur de Rayan ?", 'calm, cold, quiet'), 'toile'),
 gros('p44', 'studio', 'FERRAND', 'ruse', v('FERRAND', "C'est elle. Et lui, il viendra la chercher.", 'cold, low, sure'), 'toile', sfx=IMP),
 gros('p45', 'studio', 'MAELLE', 'ruse', v('MAELLE', "Parfait. C'est lui que je veux.", 'soft, sweet, menacing'), 'toile', effet='focus', onomato='ゾクッ', final=True, pad=2.6),
 dict(id='p46', plan='fin', duree=4.5, ambiance='fin', perso='MAELLE', sfx=IMP)])
if __name__ == '__main__':
    for n in sys.argv[1:]:
        S = dict(serie='LE MANIPULATEUR', saison=2, rythme=1.18, **E[n]); D = R / f'ep{n}'; (D / 'voix').mkdir(parents=True, exist_ok=True)
        for p in S['plans']:
            if 'reprise' in p: shutil.copy(R / p['reprise'], D / 'voix' / f"{p['id']}.wav"); (D / 'voix' / f"{p['id']}.eleven").write_text('reprise ' + p['reprise'])
        (D / 'script.json').write_text(json.dumps(S, ensure_ascii=False, indent=1)); V = [p['voix'] for p in S['plans'] if 'voix' in p and 'reprise' not in p]
        print('ep', n, len(S['plans']), 'plans |', len(V), 'répliques à enregistrer |', sum(len(x['jeu'] + ' ' + x['texte']) for x in V), 'crédits de voix')
