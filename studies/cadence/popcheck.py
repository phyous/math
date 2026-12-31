# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
import csv
import numpy as np
from fractions import Fraction as F
from collections import Counter
from catalogue import times,miss
def read(stem):return list(csv.DictReader(open(stem+'.csv')))
ps=read('ps')
base={(int(r['days']),r['planet']):r for r in read('population')}
rows=read('checked')
mx=0;delta=[]
keys=set()
for r in rows:
    n=int(r['days'])
    source=ps[int(r['line'])-1]
    name=source['pl_name']
    keys.add((n,name))
    out=base[n,name]
    P=int(r['period_units'])
    assert F(P,24*10**11)==F(source['pl_orbper'])
    for key in ['even','shift','close']:
        for k in [1,3]:
            u=F(int(r[key+'_'+str(k)]),P)
            mx=max(mx,abs(float(u)-float(out[key+'_k'+str(k)])))
    if n==365 and P<=20*24*10**11:
        delta.append((name,F(int(r['even_3'])-int(r['shift_3']),P)))
assert keys==set(base) and len(keys)==len(rows)
print('integer checks',len(rows)*6,'largest error',mx)
assert mx<2e-11
assert len(delta)==3477
print('strict signs',Counter((d>0)-(d<0) for _,d in delta))
print('first 8 contributions',[(x,round(float(y),5)) for x,y in sorted(delta,key=lambda pair:-abs(pair[1]))[:8]])
for k in [0,1,3,5,7,8,9,10,20]:
    drop=sorted([float(d) for _,d in delta],reverse=True)[k:]
    print('drop strongest',k,'percentage point advantage',100*sum(drop)/len(drop))
# Independent orbit-labelled event sweep for a sample of nonuniform visits.
def direct(p,d,t):
    events=[]
    for s in t:
        k=int(s//p)
        for h in [k-1,k]:
            a=max(0,s-d-p*h)
            b=min(p,s-p*h)
            if b>a:events.extend([(a,1,h),(b,-1,h)])
    active=0;last=0;counts=Counter();a=b=0
    for x,v,h in sorted(events):
        if active==0:a+=x-last
        if active<3:b+=x-last
        active-=int(counts[h]>0)
        counts[h]+=v
        active+=int(counts[h]>0)
        last=x
    assert not active
    return np.array([(a+p-last)/p,(b+p-last)/p])
z=0;total=0
for n in [365,1095]:
    t=times(n,'random')
    picks=sorted([v for (d,k),v in base.items() if d==n],key=lambda v:-float(v['random_k3']))
    for r in picks[:40]+picks[40::67]:
        p,d=float(r['period']),float(r['duration_days'])
        expected=direct(p,d,t)
        got=[float(r['random_k1']),float(r['random_k3'])]
        z=max(z,np.max(abs(expected-got)))
        total+=2
print('comparison of jittered values',total,'largest error',float(z))
assert z<5e-10
