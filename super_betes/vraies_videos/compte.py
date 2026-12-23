import json,re,pyarrow.parquet as pq
r=pq.read_table('cat/pexels_400k.parquet',columns=['thumbnail','title','video','duration','view_count']).to_pylist()
X=[((a['thumbnail'].split('/')[-1]+' '+a['title']).lower().replace('-',' '),a) for a in r]
E={1:'wood frog|frog;axolotl;naked mole;greenland shark|shark;tardigrade;jellyfish',2:'opossum|possum;drongo;firefly;orchid mantis;cuckoo;mimic octopus|octopus',3:'flea;ants?;crocodile|alligator;dung beetle;mites?;mantis shrimp',4:'beaver;weaver bird|weaver;spider;termites?;bowerbird;pufferfish|puffer fish',5:'slow loris|loris;pitohui;platypus;bombardier|beetle;cone snail;poison dart|dart frog',6:'sailfish;cheetah;tiger beetle;trap jaw;swift bird|swallow;falcon',7:'kiwi bird;caecilian;suriname toad;penguins?;seahorse;deep sea octopus',8:'moth;rattlesnake;elephants?;barn owl|owl;mole;sea turtle|turtle',9:'panda;silk ?moth|caterpillar;shrew;python;hummingbird;blue whale|whale',10:'stick insect;leaf butterfly|dead leaf;hawk moth|caterpillar;stonefish|scorpionfish;potoo;cuttlefish',11:'giraffe;dolphins?;brown bear|bear;koala;dormouse;bats?',12:'tree frog;cicada;howler;kakapo;pistol shrimp;sperm whale',13:'wildebeest|gnu;eel;monarch;humpback;godwit;tern',14:'frigate ?bird;fiddler crab;manakin;peacock spider|jumping spider;bird of paradise;lyrebird',15:'oxpecker|buffalo;clown ?fish;boxer crab;cleaner wrasse|wrasse;acacia ant;sloth',16:'honey ?bee|bees?;archer ?fish;rats?;cockatoo;chimpanzee|chimp;crow|raven'}
O={}
for e,l in E.items():
    s=[]
    for k in l.split(';'):
        k1=k.split('|')[0]; g=lambda k:[a for t,a in X if re.search(r'\b('+k+r')\b',t)]
        a,b=g(k1),g(k); O[k1]=[(z['title'].split(' ·')[0],z['video'].split('/')[-1],z['duration']) for z in (a or b)]; s.append(f"{k1}:{len(a)}"+(f"({len(b)})" if len(b)>len(a) else ''))
    print(e,'  '.join(s))
json.dump(O,open('par_animal.json','w'))
print(*O['panda'][:70],sep='\n')
