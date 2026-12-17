from packets import *
items={}
for family in F:
 for name in ('f0','f1','native','gall','gv0','gv1','gv2','gv3'):
  ans=read(name)[family]
  if name.startswith('f'):
   ans={k:v for k,v in ans['candidate'].items() if k!='brief'}
  items[name+'-'+family]=dict(family=family,answer=ans)
rng=random.Random(9521)
ids=list(items)
rng.shuffle(ids)
mapping={f'X{i:02d}':v for i,v in enumerate(ids)}
save('mapping',mapping)
for j in ['h','k']:
 order=list(mapping)
 rng.shuffle(order)
 save(j,dict(sources=originals(0),outputs={i:items[mapping[i]] for i in order}))
