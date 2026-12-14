from verify_design import examples,copy,cross,helper,subprocess,s,json
probes=[
 ("returns reset",["budget","returnsUsed"],0),
 ("lookup history cleared",["lookups"],[]),
 ("contradictory changed duty",["input","context","duty"],"Do not give me a signed check sheet. The requirement was cancelled."),
 ("request alone inspected",["review","inspected"],["request"]),
 ("stale revision",["review","revision"],1),
 ("self-review",["review","reviewer"],"collector"),
 ("missing source",["needs",2,"refs"],["ghost"]),
 ("renamed case",["caseId"],"unrelated"),
 ("scope removed",["allowedSources"],["Current request only"]),
 ("no checks on goal",["graph","checks"],[])
]
for name,path,value in probes:
 d=copy.deepcopy(examples[1])
 row=d
 for k in path[:-1]:row=row[k]
 row[path[-1]]=value
 s.validate(d)
 try:cross(d)
 except AssertionError:ok=False
 else:ok=True
 a=subprocess.run(['node',str(helper)],input=json.dumps({k:d[k] for k in ('input','graph')}),text=True,capture_output=True)
 print(name,'schema passed; cross passed',ok,'helper returned',a.returncode)
