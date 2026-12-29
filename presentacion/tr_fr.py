import json,os,sys
B='/tmp/claude-0/s/532014116860/scratchpad/deck'
from fr_pairs import T
out=sys.argv[1]; os.makedirs(out+'/slides',exist_ok=True); bad=0
for k,pairs in T.items():
    h=open(f'{B}/project/slides/{k}.html').read()
    for a,b in pairs:
        if a not in h: print('MISSING',k,a[:60]); bad+=1
        h=h.replace(a,b)
    h=h.replace('aria-label="AquaCore logo"','aria-label="Logo AquaCore"')
    open(f'{out}/slides/{k}.html','w').write(h)
print('bad',bad)
