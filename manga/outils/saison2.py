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
E['12'] = dict(numero=2, titre='La porte fermée', suivant='Épisode 3 : La coach', plans=[
 planche('r01', [('studio', 'MAELLE', 'joie'), ('chambre', 'INES', 'ebloui'), ('cuisine', 'RAYAN', 'choc')], v('RAYAN', "Maëlle a choisi ma petite sœur. Et sa lettre est dans le carnet noir : M.", 'calm, quick, narrating', True), [0, 1.2, 2.6], 'tension', decor='studio', recap=True, pad=2, sfx=[dict(nom='glitch', a=0)]),
 # --- accroche
 scene('p01', 'couloir', [('RAYAN', 'inquiet')], v('RAYAN', "Inès, ouvre. S'il te plaît.", 'soft, worried'), 'calme'),
 gros('p02', 'chambre', 'INES', 'sombre', v('INES', "Laisse-moi tranquille !", 'shouting, angry'), 'calme'),
 gros('p03', 'couloir', 'RAYAN', 'sourireTriste', v('RAYAN', "Toute sa vie, ma sœur a rêvé d'une porte qui ferme. Maintenant qu'elle l'a, elle la ferme sur nous.", 'inner voice, sad', True), 'calme', pad=.8),
 dict(id='p04', plan='titre', duree=3.2, ambiance='choc', sfx=[dict(nom='impact', a=.1)], ligne='SAISON 2 · ÉPISODE 2', **ROSE),
 # --- l'interdiction
 scene('p05', 'cuisine', [('RAYAN', 'determine'), ('NADIA', 'inquiet')], v('RAYAN', "Maman, cette femme est dangereuse. Elle fait partie du Cercle.", 'urgent, serious'), 'tension'),
 gros('p06', 'cuisine', 'NADIA', 'determine', v('NADIA', "Alors c'est simple. Je lui prends son téléphone.", 'firm'), 'tension'),
 gros('p07', 'cuisine', 'RAYAN', 'sombre', v('RAYAN', "On croyait la protéger. C'était exactement ce que Maëlle attendait.", 'inner voice, ominous', True), 'tension', pad=.7),
 scene('p08', 'chambre', [('NADIA', 'determine')], v('NADIA', "Donne-moi ça, Inès. C'est pour ton bien.", 'firm, tired'), 'calme'),
 gros('p09', 'chambre', 'INES', 'honte', v('INES', "Elle avait raison ! Elle m'avait dit que vous feriez ça !", 'crying, shouting'), 'choc'),
 gros('p10', 'chambre', 'RAYAN', 'choc', v('RAYAN', "Elle t'avait dit quoi ?", 'shocked, low'), 'menace'),
 dict(id='p11', plan='feed', ambiance='toile', fond='chambre', fondImage='p02', basCom=1335, compte='@maelle.ardent', abonnes=[2041200, 2041600], likes=141000, commentaires=[['@noa_', 'Ma famille, c\'est vous 💖'], ['@lilou.13', 'Tellement vrai 😭'], ['@ines.b', 'Je ne partirai jamais 🌟']],
      scene=dict(decor='studio', acteurs=[dict(perso='MAELLE', expr='triste', x=540, y=1740)]), voix=v('MAELLE', "Un jour, ta famille voudra nous séparer, ma petite étoile. Ce jour-là, tu sauras qui t'aime vraiment.", 'soft, sad, intimate')),
 gros('p12', 'chambre', 'RAYAN', 'sombre', v('RAYAN', "Elle avait tout prévu. Chaque fois qu'on protégeait Inès, on lui donnait raison.", 'inner voice, chilled', True), 'menace', effet='focus', sfx=IMP),
 # --- les amies
 scene('p13', 'cuisineNuit', [('RAYAN', 'inquiet', 'regardeTel')], v('RAYAN', "Cette nuit-là, son téléphone a vibré dans le tiroir de la cuisine.", 'inner voice, quiet', True), 'calme'),
 dict(id='p14', plan='sms', ambiance='calme', duree=7.4, fond='cuisineNuit', heure='23:06', date='mercredi 17 mars', expediteur='Lina 🌻', message="Inès ? C'est mon 14e message.\nJ'ai fait quelque chose ?\nTu me manques…", signature='💔', doux=True, sfx=[dict(nom='vibre', a=.6)]),
 scene('p15', 'toit', [('YANIS', 'inquiet')], v('YANIS', "Lina ? Mais c'est sa meilleure amie depuis la maternelle !", 'surprised'), 'calme'),
 gros('p16', 'toit', 'RAYAN', 'sombre', v('RAYAN', "Elle ne lui répond plus depuis trois semaines. Ni à Lina, ni à personne.", 'low, worried'), 'calme'),
 gros('p17', 'studio', 'MAELLE', 'charme', v('MAELLE', "Une vraie amie comprendrait, Inès. Les autres… elles sont juste jalouses de ta lumière.", 'gentle, slow, sweet'), 'toile'),
 dict(id='p18', plan='technique', ambiance='calme', numero=12, nom="L'ISOLEMENT", illustration='fils', pad=1.4, points=["On te répète que les autres ne te comprennent pas.", "Tu t'éloignes d'eux… et il ne reste qu'une seule voix.", "Se protéger : qui t'aime ne te demande jamais de choisir."],
      voix=v('RAYAN', "Ça s'appelle l'isolement. On coupe les fils, un par un. Les amis. Le frère. La mère. Et quand tu es seul… tu n'écoutes plus qu'une seule voix.", 'calm, explanatory', True)),
 # --- le deuxième téléphone
 scene('p19', 'couloir', [('RAYAN', 'inquiet')], v('RAYAN', "On avait pris son téléphone. Pourtant, la lumière rose est revenue sous sa porte.", 'inner voice, suspense', True), 'toile'),
 scene('p20', 'chambre', [('INES', 'ebloui', 'regardeTel')], v('RAYAN', "Dans le colis, il n'y avait pas que des boucles d'oreilles.", 'inner voice, realizing', True), 'toile', effet='focus', sfx=IMP, pad=.8),
 # --- l'anniversaire
 scene('p21', 'cuisine', [('NADIA', 'joie')], v('RAYAN', "Le samedi, c'était l'anniversaire de maman.", 'inner voice, tender', True), 'famille'),
 gros('p22', 'cuisine', 'YANIS', 'excite', v('YANIS', "Joyeux anniversaire, Nadia ! Il a l'air trop bon, ce gâteau !", 'cheerful, loud'), 'famille'),
 gros('p23', 'cuisine', 'NADIA', 'sourireTriste', v('NADIA', "On attend encore un peu. Elle va venir.", 'hopeful, soft'), 'famille'),
 scene('p24', 'couloir', [('RAYAN', 'inquiet')], v('RAYAN', "Inès ? Maman va souffler ses bougies.", 'gentle, through a door'), 'calme'),
 gros('p25', 'chambre', 'INES', 'sombre', v('INES', "Chut ! Je suis en live !", 'whispering, annoyed'), 'toile'),
 gros('p26', 'couloir', 'RAYAN', 'triste', v('RAYAN', "C'est son anniversaire, Inès.", 'quiet, hurt'), 'calme'),
 gros('p27', 'chambre', 'INES', 'choc', v('INES', "C'est… aujourd'hui ?", 'small voice, shocked'), 'calme', pad=.7),
 gros('p28', 'studio', 'MAELLE', 'ruse', v('MAELLE', "Inès, ma puce ? Tu nous quittes ? Maintenant ?", 'sweet, hurt, manipulative'), 'toile'),
 gros('p29', 'chambre', 'INES', 'triste', v('INES', "Non… Non, je reste.", 'torn, very quiet'), 'toile', pad=.8),
 scene('p30', 'cuisine', [('NADIA', 'triste')], v('NADIA', "Ce n'est pas grave, mon chéri. Ce n'est pas grave.", 'holding back tears, tender'), 'calme'),
 scene('p31', 'cuisineNuit', [('NADIA', 'triste')], v('RAYAN', "Elle a soufflé ses bougies sans elle. Et de l'autre côté du mur, ma sœur riait.", 'inner voice, heartbroken', True), 'calme', effet='larmes', pad=1),
 # --- derrière la porte
 scene('p32', 'couloir', [('RAYAN', 'triste')], v('RAYAN', "Je ne viens pas te gronder. Je reste là, c'est tout. Même si tu ne dis rien.", 'very gentle, sitting against a door'), 'calme', pad=1),
 gros('p33', 'chambre', 'INES', 'triste', v('INES', "Rayan… Tu te souviens, quand on dormait tous dans la même chambre ?", 'small voice, nostalgic'), 'calme'),
 gros('p34', 'couloir', 'RAYAN', 'sourireTriste', v('RAYAN', "Bien sûr. Tu ronflais.", 'smiling, tender'), 'famille'),
 gros('p35', 'chambre', 'INES', 'joie', v('INES', "C'est toi qui ronflais !", 'laughing through tears'), 'famille'),
 gros('p36', 'couloir', 'RAYAN', 'joie', v('RAYAN', "Pendant une minute, j'ai retrouvé ma sœur.", 'inner voice, moved', True), 'famille', pad=.9),
 # --- la chute
 dict(id='p37', plan='sms', ambiance='menace', duree=7.4, fond='chambre', heure='21:48', date='samedi 20 mars', expediteur='Maëlle ♥', message="Il est derrière ta porte, hein ?\nC'est comme ça qu'ils font.\nEux ou nous, mon étoile.", signature='♥', sfx=[dict(nom='vibre', a=.6)]),
 gros('p38', 'chambre', 'INES', 'inquiet', v('INES', "Mais… c'est ma famille.", 'trembling, whispering'), 'menace'),
 gros('p39', 'studio', 'MAELLE', 'joie', v('MAELLE', "Non, Inès. Ta famille, c'est nous.", 'soft, warm, chilling'), 'toile'),
 dict(id='p40', plan='contacts', ambiance='menace', duree=9.2, noms=['Lina 🌻', 'Rayan', 'Maman ♥'], reste='Maëlle ♥', sfx=[dict(nom='impact', a=1.09), dict(nom='impact', a=2.06), dict(nom='impact', a=3.54)]),
 gros('p41', 'chambre', 'INES', 'honte', v('INES', "Pardon, maman…", 'crying, whispering'), 'calme', effet='larmes'),
 scene('p42', 'couloir', [('RAYAN', 'inquiet')], v('RAYAN', "Inès ? Tu es toujours là ?", 'worried, soft'), 'calme', pad=1),
 gros('p43', 'couloir', 'RAYAN', 'choc', v('RAYAN', "Elle n'a pas répondu. Et sous la porte… la lumière s'est éteinte.", 'inner voice, haunted', True), 'menace', final=True, onomato='シーン', coupes=[1.9, 3.1], mouv=[None, [1.02, 1.07, .5, .5, .5, .5], [1.07, 1.14, .5, .5, .5, .5]], pad=4.2),
 dict(id='p44', plan='fin', duree=4.5, ambiance='fin', perso='INES', expr='triste', sfx=IMP)])
if __name__ == '__main__':
    for n in sys.argv[1:]:
        S = dict(serie='LE MANIPULATEUR', saison=2, rythme=1.18, **E[n]); D = R / f'ep{n}'; (D / 'voix').mkdir(parents=True, exist_ok=True)
        for p in S['plans']:
            if 'reprise' in p: shutil.copy(R / p['reprise'], D / 'voix' / f"{p['id']}.wav"); (D / 'voix' / f"{p['id']}.eleven").write_text('reprise ' + p['reprise'])
        (D / 'script.json').write_text(json.dumps(S, ensure_ascii=False, indent=1)); V = [p['voix'] for p in S['plans'] if 'voix' in p and 'reprise' not in p]
        print('ep', n, len(S['plans']), 'plans |', len(V), 'répliques à enregistrer |', sum(len(x['jeu'] + ' ' + x['texte']) for x in V), 'crédits de voix')
