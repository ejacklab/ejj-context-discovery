from packets import read, F
import subprocess,json,sys
from pathlib import Path
for n in sys.argv[2:]:
    assert set(read('g'+n)) == set(F)
    for family,g in read('g'+n).items():
        packet={'input':read('i'+n)[family],'graph':g}
        p=subprocess.run(['node',str(Path(sys.argv[1])/'src/skills/ejj-intent-recovery/run.mjs')],input=json.dumps(packet),text=True,capture_output=True)
        print(n,family,'OK' if p.returncode==0 else p.stderr[:500],g.get('question'))
        if p.returncode:sys.exit(1)
