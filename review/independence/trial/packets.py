import json,sys,hashlib,random
from pathlib import Path
F=json.loads(Path("inputs.json").read_text())["families"]
def save(name,x):
 p=Path(name+'.json')
 with p.open('x') as f: json.dump(x,f,ensure_ascii=False,indent=2)
def read(name):return json.loads(Path(name+'.json').read_text())
def originals(rev):
 return {k:dict(request=F[k]['utterance'],context=F[k]['originals']) for k in list(F)[::(-1 if rev else 1)]}
def drafts(i):
 return {k:list(F[k]['candidates'].values())[i] for k in originals(i)}
def selected(n):
 choices=read(n) if n!='all' else {k:list(v['originals']) for k,v in F.items()}
 assert set(choices)==set(F)
 return {k:dict(request=F[k]['utterance'],context={s:F[k]['originals'][s] for s in ids}) for k,ids in choices.items()}
if __name__=='__main__':
 phase=sys.argv[1]
 if phase=='prep':
  for i in (0,1):
   save('d'+str(i),drafts(i))
   save('o'+str(i),originals(i))
 elif phase=='fixed':
  for i in (0,1):
   a=read('p'+str(i))
   assert set(a)==set(F)
   save('f'+str(i),{k:dict(original=orig,candidate={**drafts(i)[k],'graph':a[k]}) for k,orig in originals(1-i).items()})
 elif phase=='select':
  for n in sys.argv[2:]:
   sel=selected(n)
   save('i'+n,sel)
   save('c'+n,{k:dict(original=originals(0)[k],brief=v) for k,v in sel.items()})
 elif phase=='final':
  for n in sys.argv[2:]:
   save('z'+n,{k:dict(original=originals(0)[k],brief=v,graph=read('g'+n)[k]) for k,v in read('i'+n).items()})
