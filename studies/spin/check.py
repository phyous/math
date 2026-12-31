"""Compare independent scans, exact integer derivatives, and exceptional cases."""
import csv
from collections import Counter
from fractions import Fraction as F
from math import factorial,comb,isqrt
from pilot import screen
def rows(stem):
    return list(csv.DictReader(open(stem+'.csv')))
primes=[p for p in range(11,100001) if all(p%d for d in range(2,isqrt(p)+1))]
assert len(primes)==9588
A=rows('scan')
B=rows('center')
col={(int(r['p']),int(r['center'])):tuple(int(r[k]) for k in ('Re_alpha','Im_alpha','Re_beta','Im_beta')) for r in rows('column')}
assert len(col)==2*len(primes)
bench={(int(r['p']),int(r['launch'])):r for r in A if not int(r['parallel'])}
main={int(r['p']):r for r in B if not int(r['parallel'])}
assert sorted(bench)==[(p,u) for p in primes for u in (-2,0,1)]
assert sorted(main)==primes
for label,values in [('offset',[bench[p,0] for p in primes]),('center',list(main.values()))]:
    print(label,Counter(r['status'] for r in values))
    for test in ['nil','zero']:
        print(test,[int(r['p']) for r in values if r['status']==test])
    for r in values:
        p=int(r['p'])
        a,c,minusd,b=col[p,int(label=='center')]
        assert not a
        assert int(r['det'])==(b*b+c*c+minusd*minusd)%p
        if label=='center':
            assert [2*c%p,-2*b%p,0]==[int(r[k]) for k in ('Tx','Tz','Ty')]
            assert minusd==0
            assert int(r['prob_p'])==(-b)%p
            # ad(A(0))^2 with A(0)=(B+2 C)/7, applied to (2 c,-2 b,0).
            assert int(r['prob_p_plus_2'])==4*(2*c+b)*pow(49,-1,p)%p
        else:
            assert [b,c,-minusd%p]==[int(r[k]) for k in 'bcd']
            for t in [-2,1]:
                s=bench[p,t]
                assert r['status']==s['status']
                fg=(t*t+2*t+2)*(t*t-4*t+8)
                assert (int(s['det'])*fg-int(r['det'])*16)%p==0
    print('column and consistency tests passed',len(values))
print('probability first offset',Counter(r['first'] for r in main.values()))
print('delayed two',[p for p,r in main.items() if r['first']=='2'])
for d in [A,B]:
    same=[r for r in d if int(r['parallel'])]
    assert all(r['status']=='zero' for r in same)
    print('parallel controls',len(same))
poly=rows('poly')
assert len(poly)==331
for r in poly:
    p=int(r['p'])
    assert r['status']==(main[p] if r['geometry']=='center' else bench[p,0])['status']
print('whole polynomial checks',len(poly))
for centered in [0,1]:
    params=dict(Q=[16,0,17,0,1],X=[16,0,16],Z=[32,0,2]) if centered else {}
    n=0
    for p,st,b,c,d,D in screen(10000,**params):
        a,C,md,B=col[p,centered]
        assert [b,c,d]==[112*v%p for v in (B,C,-md)]
        n+=1
    print('unreduced integer propagator, through 10000',centered,n)
def exact_probability(N):
    # Derivatives of the real expectation, scaled by 112^j, no reduction.
    ds=[(0,0,1)]
    for j in range(N):
        a,b,c=ds[j]
        xx,yy,zz=64*c,-32*c,32*b-64*a
        if j>=2:
            k=j*(j-1)*112
            x,y,z=ds[j-1]
            u,v,w=ds[j-2]
            xx+=k*(-119*x+112*4*w)
            yy+=k*(-119*y-112*32*w)
            zz+=k*(-119*z+112*(32*v-4*u))
        if j>=4:
            k=j*(j-1)*(j-2)*(j-3)*7*112**3
            x,y,z=ds[j-3]
            xx-=k*x;yy-=k*y;zz-=k*z
        ds.append((xx,yy,zz))
    return ds
ds=exact_probability(10701)
for n in [1,3,5,7,9,11,13]:
    print(n,F(ds[n][1],2*112**n*factorial(n)))
for p in [11,17,53,1009,5351]:
    hit=next((n for n in range(p,2*p) if ds[n][1]%p),None)
    print('first hit in [p,2p)',p,hit)
    assert hit=={11:11,17:17,53:53,1009:1011,5351:None}[p]
    if hit:
        assert F(ds[hit][1],2*112**hit*factorial(hit)).denominator%p==0
# At the offset start, can the fourth test be required?
# Choose a concrete rational linear combination missing orders 11,12,13.
p=11
def mul(y,z):
    a,b,c,d=y;e,f,g,h=z
    return tuple(x%p for x in (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g+c*e+d*f-b*h,a*h+d*e+b*g-c*f))
Y=[(1,0,0,0)]
for n in range(14):
    s=[0]*4
    for j in range(min(n+1,4)):
        v=Y[n-j]
        u=mul((0,[16,16,8,0][j],[16,-8,2,0][j],0),v)
        for k in range(4):s[k]+=comb(n,j)*factorial(j)*(u[k]-(n-j)*[56,14,-14,7][j]*v[k])
    Y.append(tuple(x*pow(112,-1,p)%p for x in s))
for k in range(1,p**4):
    ell=tuple(((k//p**i+p//2)%p)-p//2 for i in range(4))
    test=[sum(a*b for a,b in zip(ell,z))%p for z in Y[11:]]
    if sum(a*a for a in ell)%p and not any(test[:3]) and test[3]:
        print('four terms needed',ell,test,Y[11:])
        break
else:raise AssertionError()
for p in primes:
    h=sum(min(j*pow(7,-1,p)%p,-j*pow(7,-1,p)%p) for j in [2,4])
    assert 2*(h+(p-6+6)//7)>p
print('all checks passed')
