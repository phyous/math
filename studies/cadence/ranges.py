# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Construct catalogue error boxes and independently test the enclosure on internal points."""
from decimal import Decimal as D
from pathlib import Path
import csv,hashlib,sys,math
import numpy as np
from catalogue import times,miss
import random
unit=10**11
def units(x,scale=1):
    t=D(x)*unit*scale
    assert t==int(t)
    return int(t)

def read():
    src=Path('ps-errors.csv')
    assert hashlib.sha256(src.read_bytes()).hexdigest()=='fd0458fbb16fcdf5977f8715a55fe545c917e393876a3b987f5c9668dd529623'
    full=list(csv.DictReader(src.open()))
    orig=list(csv.DictReader(open('ps.csv')))
    assert len(full)==len(orig)==4833
    rows=[];a=b=0
    for i,(r,v) in enumerate(zip(full,orig),1):
        assert all(r[k]==x for k,x in v.items())
        if r['pl_orbperlim']!='0' or r['pl_trandurlim']!='0': continue
        if not 1<=D(r['pl_orbper'])<=20 or not 0<D(r['pl_trandur'])<24:continue
        w=[i];mask=0
        for j,(k,count) in enumerate([('pl_orbper',24),('pl_trandur',1)]):
            val=units(r[k],count)
            if r[k+'err1'] and r[k+'err2']:
                mask|=1<<j
                lo=val+units(r[k+'err2'],count)
                hi=val+units(r[k+'err1'],count)
                if lo<0:
                    assert j==1
                    a+=1;lo=0
                if lo==val or hi==val:b+=1
            else:lo=hi=val
            assert 0<=lo<=val<=hi
            w.extend([lo,val,hi])
        assert 24*unit<=w[1] and w[3]<=480*unit and w[6]<=24*unit
        rows.append([*w,mask])
    assert len(rows)==3477
    print('rows',len(rows),'complete',sum(r[-1]==3 for r in rows),'truncated duration minima',a,'at least one zero error in pair',b)
    return rows
def write(rows):
    with open('rectangles.dat','w') as f:
        for t in rows:print(*t,file=f)
def check(rows):
    rng=random.Random(72012)
    obs=list(csv.DictReader(open('ranges.csv')))
    source={int(x['line']):x for x in csv.DictReader(open('checked.csv')) if x['days']=='365'}
    seq=[times(365,t) for t in ('even','shift')]
    modes=['period','duration','joint']
    totals={}
    for mi,mode in enumerate(modes):
        w=[x for x in obs if x['mode']==mode]
        assert len(w)==len(rows)
        for r,x in zip(rows,w):
            i,pl,p,ph,dl,d,dh,mask=r
            assert int(x['line'])==i and int(x['complete'])==int(mask==3)
            a=source[i]
            exact=(int(a['even_3'])-int(a['shift_3']))/int(a['period_units'])
            q=10**9
            assert int(x['nominal'])*1/q-1e-12<=exact<=(int(x['nominal'])+1)/q+1e-12
            assert int(x['lo'])<=int(x['min_witness'])<=int(x['nominal'])<=int(x['max_witness'])<=int(x['hi'])
            if mode=='period':dl=dh=d
            if mode=='duration':pl=ph=p
            # At least one additional point in every nontrivial rectangle.
            if dl!=dh or pl!=ph:
                P=rng.uniform(pl,ph)/(24*unit);H=rng.uniform(dl,dh)/(24*unit)
                v=miss(P,H,seq[0])[1]-miss(P,H,seq[1])[1]
                assert int(x['lo'])/q-2e-11<=v<=int(x['hi'])/q+2e-11
            # Recheck the minimizing witness vertex against a third implementation
            # whenever its effect is nonzero or differs from the nominal by > 0.01%.
            if abs(int(x['min_witness']))>3 or abs(int(x['nominal']))>3:
                j=int(x['argmin'])
                P=[pl,p,ph][j//3]/(24*unit);H=[dl,d,dh][j%3]/(24*unit)
                v=miss(P,H,seq[0])[1]-miss(P,H,seq[1])[1]
                assert int(x['min_witness'])/q-2e-11<=v<=(int(x['min_witness'])+1)/q+2e-11
        for name,subset in [('all',w),('complete',[x for x in w if int(x['complete'])])]:
            f=['lo','min_witness','nominal','max_witness','hi']+[f'v{j}' for j in range(9)]
            v=[sum(int(x[k]) for x in subset)/(q*len(subset)) for k in f]
            totals[mode,name,len(subset)]=v
            print(mode,name,len(subset),'lower, min witness, nominal, max witness, upper in percentage points',*(round(t*100,7) for t in v[:5]),'min/max same vertex for all',round(min(v[5:])*100,7),round(max(v[5:])*100,7))
    with open('sensitivity-box.csv','w') as fp:
        wr=csv.writer(fp);wr.writerow(['varied','group','count',*f])
        for k,v in totals.items():wr.writerow([*k,*v])
if __name__=='__main__':
    r=read()
    if '--check' in sys.argv:check(r)
    else:write(r)
