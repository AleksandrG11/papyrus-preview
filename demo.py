# Toy provider for a scheduling demonstration, not a trained model.
from math import sin
def provider(tile,view):
    return [sin((tile+1)*(x+1)+view/7) for x in range(64)]
def combine(cache,views):
    return [sum(cache[t,v][x] for v in views)>0 for t in range(8) for x in range(64)]
def stages():
    cache={}
    for views in [(0,4,5,6),range(8)]:
        for t in range(8):
            for v in views:
                if (t,v) not in cache:
                    cache[t,v]=provider(t,v)
        yield len(cache),combine(cache,views)
(n,p),(m,f)=stages()
assert (n,m)==(32,64)
assert f==[sum(provider(t,v)[x] for v in range(8))>0 for t in range(8) for x in range(64)]
print('Toy preview after',n,'calls, exact full result after',m,'calls. Changed pixels:',sum(a!=b for a,b in zip(p,f)))
from statistics import mean
import json,random
rows=json.load(open("measurements.json"))
assert len(set(x["id"] for x in rows))==40
for n in [24,16]:
 a=[x for x in rows if x["series"]==n]
 assert len(a)==n and all(0<x['preview']<x['total'] for x in a)
 if n==24: assert all(x['changed']==0 and x['readback'] for x in a)
 print(n,"preview, total, lead in seconds:",*[round(mean(x[k] for x in a),2) for k in ['preview','total']],round(mean(x['total']-x['preview'] for x in a),2))
def dice(m):return 2*m['tp']/(2*m['tp']+m['fp']+m['fn'])
diff=[dice(x['trial'])-dice(x['control']) for x in a]
assert abs(mean(diff)+0.00146997948949)<1e-10
print('Dice delta',mean(diff),'lower preview Dice:',sum(x<0 for x in diff),'of',len(a))

import zlib,struct,hashlib
transfer=json.load(open('bytes.json'))
assert [r[0] for r in transfer]==[r['id'] for r in rows]
updates,full=[sum(x[i] for x in transfer[24:]) for i in (1,2)]
assert (updates,full)==(4576913,5302113)
print('Second transfer: %.2f%% fewer bytes'%(100*(1-updates/full)))
