"""Compute counts from recorded assignments. Run inside the trial directory."""
import csv
from collections import Counter
from packets import *
assignments=list(csv.DictReader(Path('assignments.csv').open()))
print('turns', len(assignments),'agents',len(set(a['agent'] for a in assignments)))
print('packet words (whitespace)',sum(len(Path(a['input']+'.json').read_text().split()) for a in assignments))
for a in assignments:
    assert set(read(a['output'])) == (set(read('mapping')) if a['input'] in ('h','k') else set(F))
for i in (0,1):
    for k,v in read('f'+str(i)).items():
        assert v['original']==originals(i)[k]
        assert v['candidate']=={**drafts(i)[k],'graph':read('p'+str(i))[k]}
        print(i,k,[read(a+str(i))[k]['route'] for a in ('a','m','s')])
for i in range(4):
    n='v'+str(i)
    assert selected(n)==read('i'+n)
    for k,brief in selected(n).items():
        if i in (1,3):
            assert read('c'+n)[k]=={'original':originals(0)[k],'brief':brief}
            assert read('pre'+str(i))[k]['route']=='FORWARD'
        if i in (2,3):
            assert read('z'+n)[k]=={'original':originals(0)[k],'brief':brief,'graph':read('g'+n)[k]}
            print('post',i,k,read('post'+str(i))[k]['route'])
mapping=read('mapping')
assert len(set(mapping.values()))==len(mapping)==16
for j in ('h','k'):
    packet=read(j)
    assert packet['sources']==originals(0)
    assert set(packet['outputs'])==set(mapping)
    for x,identifier in mapping.items():
        n,family=identifier.split('-')
        answer=read(n)[family]
        if n.startswith('f'):
            answer={k:v for k,v in answer['candidate'].items() if k!='brief'}
        assert packet['outputs'][x]==dict(family=family,answer=answer)
for x,n in sorted(mapping.items(),key=lambda p:p[1]):
    a,b=[read('grade'+j)[x]['grade'] for j in ('h','k')]
    print(x,n,a,b)
    if a!=b:
        for j in 'hk':print(read('grade'+j)[x]['reason'])
assert read('key')['inputs_sha256']==hashlib.sha256(Path('inputs.json').read_bytes()).hexdigest()
for a in 'ams':
    score=0
    for i in (0,1):
        for k,f in F.items():
            ref=read('key')['candidates'][list(f['candidates'])[i]]
            score+=int(read(a+str(i))[k]['route']==ref['route'][-1])
    print(a,score,'of 4 terminal routes')
print('judge agreement',sum(read('gradeh')[k]['grade']==read('gradek')[k]['grade'] for k in mapping),'of 16')
from datetime import datetime
events=[json.loads(l) for l in Path('../events.jsonl').read_text().splitlines()]
def stamp(i):
    return datetime.fromisoformat(next(r['utc'] for r in events if r['id']==i))
print('registration through locked grades, seconds',(stamp('EI8.3')-stamp('EI8.1')).total_seconds())
for a in assignments:
    print(a['agent'],a['input'],len(Path(a['input']+'.json').read_text().split()))
