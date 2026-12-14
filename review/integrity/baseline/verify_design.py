from pathlib import Path
import yaml,re,json,jsonschema,subprocess,copy
p=Path('docs/design')
import os
if not __debug__: raise RuntimeError('Assertions required')
u=Path(os.environ['EJJ_UPSTREAM']).resolve()
sha=subprocess.check_output(['git','rev-parse','HEAD'],cwd=u,text=True).strip()
assert sha=='ae81143adcc08cc6c4d2c0593c2fe85ae66f7463'
helper=u/'src/skills/ejj-intent-recovery/run.mjs'
md=list(Path('docs').rglob('*.md'))+list(Path('research').glob('*.md'))
def meta(f):return yaml.safe_load(f.read_text().split('---\n')[1])
ids={meta(f)['id']: f for f in md}
assert len(ids)==len(md)
n=0
for f in [Path('docs/01-overview.md'),*p.glob('*.md')]:
 t=f.read_text()
 assert len(re.findall(r'^# ',t,re.M))==1 and t.count('```')%2==0
 expected=meta(u/'docs/design/intent-recovery-process-flow.md')
 assert meta(f).keys()==expected.keys()
 assert all(meta(f)[k]==expected[k] for k in ['format_version','kind','category','severity','checks'])
 refs=set()
 for x in re.findall(r'\]\(([^)]+)\)',t):
  n+=1
  if x.startswith('https://'):
   assert sha in x and (u/x.split(sha)[1].lstrip('/')).exists(),x
  elif x.startswith('#'):
   assert ('## '+x[1:].replace('-',' ')) in t.lower(),x
  else:
   file=f.parent/x.split("#")[0]
   if "#" in x: assert ("## "+x.split("#")[1].replace("-"," ")) in file.read_text().lower()
   assert file.is_file(),file
   if file.suffix=='.md':refs.add(meta(file)['id'])
 assert refs==set(meta(f)['references']),(f,refs,meta(f)['references'])
print('EJJ MD, link and ID checks passed for 4 documents and',n,'links')
schema=json.loads((p/'case.schema.json').read_text())
v=jsonschema.Draft202012Validator
v.check_schema(schema)
s=v(schema)
examples=[json.loads(f.read_text()) for f in sorted((p/'examples').glob('*.json'))]
assert len(examples)==3
def cross(d):
 inp=d['input']
 names=['request',*inp.get('context',{}),*inp.get('evidence',{})]
 assert len(names)==len(set(names)) and sorted(names)==sorted(row['id'] for row in d['catalog'])
 needs={r['id'] for r in d['needs']}
 assert len(needs)==len(d['needs']) and all(set(r['refs'])<=set(names) for r in d['needs'])
 b=d['budget']
 assert len(d['lookups'])<=b['maxLookups'] and b['returnsUsed']<=b['maxReturns']
 assert all(r['need'] in needs for r in d['lookups'])
 r=d['review']
 assert r['revision']==d['revision'] and r['reviewer'] not in d['producers']
 assert set(r['affected'])<=needs and set(r['inspected'])<=set(names)
for ex in examples:
 s.validate(ex)
 cross(ex)
 if 'graph' in ex:
  packet={k:ex[k] for k in ('input','graph')}
  r=json.loads(subprocess.check_output(['node',str(helper)],input=json.dumps(packet),text=True))
  print(ex['caseId'], 'graph accepted', r['review']['conditions'],r['review']['intentGaps'])
  if ex['caseId']=='riverside':
   assert r['review']['conditions']==['runs','live'] and r['review']['intentGaps']==['coverage','why']
  else:assert r['review']['conditions']==['ready'] and not r['review']['intentGaps']
assert json.loads(re.search(r'```json\n(.*?)\n```',(p/'02-information-model.md').read_text(),re.S)[1])==examples[1]['input']
print('All three snapshots, schema, field relationships and inline input passed')
def verify_mutation(i,field,val,crossonly=False):
 d=copy.deepcopy(examples[i]);obj=d
 for k in field[:-1]:obj=obj[k]
 if val=='DELETE':del obj[field[-1]]
 else:obj[field[-1]]=val
 if crossonly:
  s.validate(d)
  try:cross(d)
  except AssertionError:return
  raise ValueError(field)
 assert not s.is_valid(d),field
bad=[(0,['input','request'],'  '),(0,['input','metadata'],{}),(0,['input','context','request'],'clash'),(0,['review','next'],'DELETE'),(0,['review','affected'],[]),(0,['needs',2],'DELETE'),(0,['needs',2,'priority'],'should'),(0,['needs',0,'refs'],[]),(0,['catalog',1,'corrects'],['request']),(2,['graph','question'],None),(2,['review','decision'],'FORWARD'),(2,['review','decision'],'RELEASE'),(1,['review','next'],'do more'),(1,['review','inspected'],['brief']),(1,['graph','question'],'Unneeded?'),(1,['graph'],'DELETE')]
for item in bad:verify_mutation(*item)
other=[(1,['review','revision'],1),(0,['review','reviewer'],'collector'),(1,['budget','maxLookups'],1),(0,['needs',0,'refs'],['unknown']),(2,['review','affected'],['undefined']),(0,['catalog',1,'id'],'other')]
for item in other:verify_mutation(*item,True)
print('Rejected',len(bad),'schema violations and',len(other),'cross-record errors')
