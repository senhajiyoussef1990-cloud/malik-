"""reperes.py EP043 '[[2,"rester","rester"],…]' : ajoute (ou remplace) des repères de voix dans cues.json"""
import json, sys
p = f'{sys.argv[1]}/cues.json'; c = json.load(open(p)); n = json.loads(sys.argv[2]); k = {(x[0], x[1]) for x in n}
json.dump([x for x in c if (x[0], x[1]) not in k]+n, open(p, 'w'), ensure_ascii=False)
