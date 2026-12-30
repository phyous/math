# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Finite-time sign tests. Integer prefix moments of the actual orbit weights."""
import math,csv,hashlib
from flint import arb,ctx
ctx.prec=185
S=1<<82
pi=arb.pi()
def sums(ns):
    cuts=sorted(set([(N*h)//m for N in ns for h,m in [(8,11),(4,5),(4,11)]]))
    cap=cuts[-1]
    C=[0,0]
    for i in range(2,cap+1):
        x=S*pi/2*(arb(1)/(2*i)).cot_pi()
        v=int((x+arb('.5')).floor().unique_fmpz())
        assert abs(x-v)<1
        C.append(v)
    print('cotangent enclosure',cap,flush=True)
    # Invert divisor sums exactly at the integer scale. Each exact A(n)
    # lies within n units since there are at most n divisors.
    for i in range(2,cap//2+1):
        v=C[i]
        for j in range(i+i,cap+1,i):C[j]-=v
    pref={}
    a=[[0]*5,[0]*5]
    idx=0
    for n in range(1,cap+1):
        v=C[n]//n
        t=a[n%2]
        for k in range(5):
            t[k]+=v
            v*=n
        if n==cuts[idx]:
            pref[n]=[tuple(r) for r in a]
            idx+=1
    assert idx==len(cuts)
    def moments(n,p):
        val=0
        for h,m,i in [(8,11,0),(4,5,1),(4,11,1)]:
            a=pref[n*h//m][i]
            val+=(n*h)**2*a[p]-2*n*h*m*a[p+1]+m*m*a[p+2]
        # Exact sum A(n)/n times the gap and (n/N)^p. |error| <= 2N/S
        # in unnormalized units because the combined gaps are <=1.
        x=arb(val)/(S*(8*n)**2*n**p)
        return pi**2/(2*n)*(x+arb(0,arb(2*n)/S))
    return {n:[moments(n,p) for p in range(3)] for n in sorted(ns)}
def score(N,v):
    s,a,b=v
    T=N*N
    assert N>10 and b>0
    # Density derivative allowance, including the grazing endpoint.
    R=pi**4*T*(1+arb(N).log())/(12*N*(T-2*N)**2)
    lo=s+a/N+b/T-R
    hi=s+a/N+5*b/(4*(T-2*N))+R
    return lo.union(hi)
def interval(u):
    den=10**9
    a=int((u.lower()*den).floor().unique_fmpz())-1
    b=int((u.upper()*den).ceil().unique_fmpz())+1
    assert arb(a)/den<u<arb(b)/den
    return [f'{a/den:.9f}',f'{b/den:.9f}']
def outwards(x,sign):
    scale=10**20
    w=int(((x*sign).lower()*scale).floor().unique_fmpz())-2
    q=arb(w)/scale
    assert q<sign*x
    return str(w*sign//scale)+'.'+str((w*sign)%scale).zfill(20)
def run():
    raw=open('test_plan.csv','rb').read().replace(b'\r\n',b'\n')
    plan_digest=hashlib.sha256(raw.replace(b'\n',b'\r\n')).hexdigest()
    assert plan_digest=='f3de2c497b242454d475da97d8d3c6379e7eb4028fa679fc6f9bf31327761a7e'
    plan=list(csv.DictReader(open('test_plan.csv')))
    assert len(plan)==44
    checks={int(x['N']):x for x in csv.DictReader(open('finite_rate.csv'))}
    scale={'difference':[(-1,1),(12,2),(-48,4),(64,8)],'raw':[(1,1)]}
    ns=set(checks)
    for row in plan:
        for coeff,l in scale[row['series']]:ns.add(l*int(row['N']))
    D=sums(ns)
    S={n:score(n,u) for n,u in D.items()}
    for N,r in checks.items():
        assert S[N].contains(arb(r['Q_T'],'1e-18'))
        assert abs(D[N][0]-arb(r['Q_infinite']))<arb('1e-18')
    print('pilot scores reproduced',len(checks))
    with open('moments.csv','w') as f:
        w=csv.writer(f);w.writerow(['N','S0','S1','S2','Q_T_lower','Q_T_upper'])
        for N,(a,b,c) in D.items():
            assert max(v.rad() for v in [a,b,c])<arb('1e-20')
            w.writerow([N,*[v.str(20,radius=False) for v in [a,b,c]],outwards(S[N],1),outwards(S[N],-1)])
    def centered(n):return S[n]-arb(24)/55-arb(692)/(9075*n)
    with open('signs.csv','w') as f:
        w=csv.writer(f);w.writerow(['series','index','N','sign','pair','low','high','result'])
        for row in plan:
            N=int(row['N']);test=row['series'];sign=int(row['sign'])
            z=N*arb(N).sqrt()*sum(c*centered(k*N) for c,k in scale[test])
            l,h=interval(z)
            outcome='match' if sign*z>0 else 'miss' if sign*z<0 else 'inconclusive'
            print(test,N,sign,l,h,outcome,flush=True)
            w.writerow([test,row['k'],N,sign,row['predicted'],l,h,outcome])
if __name__=='__main__':run()
