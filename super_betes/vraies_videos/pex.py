import pyarrow.parquet as pq,re,json
S={}
for f in ('cat/pexels_400k.parquet','cat/pexels-320k.parquetr'):
    t=pq.read_table(f); print(f,t.num_rows,t.schema.names, t.slice(0,1).to_pylist())
    for r in t.to_pylist():
        r={k:str(v) for k,v in r.items()}; S[' '.join(r.values())]=r
K=dict(gilbert='opossum|possum',dede='drongo|meerkat|suricat|kalahari',vanessa='firefl(y|ies)|glow ?worm|lampyr|beetle at night',jessica='orchid mantis|flower mantis|mantis',jeanmichel='cuckoo|warbler|bird.*(feeding|nest).*(chick|bab)|reed.*bird',mireille='octopus|lionfish|sea snake|sole fish|flounder')
O={}
for a,k in K.items():
    O[a]=[r for s,r in S.items() if re.search(r'\b('+k+r')',s.lower())]; print('##',a,len(O[a]))
    for r in O[a][:28]: print('  ',' | '.join(v[:130] for v in r.values()))
json.dump(O,open('pexels.json','w'),ensure_ascii=False)
