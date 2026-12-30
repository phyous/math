# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Deterministic phase integration in the actual finite collision system (case 1)."""
import csv
from math import gcd
from flint import arb,ctx
from functools import cache
ctx.prec=160
D=512
WIDTH=8
pi=arb.pi()
@cache
def trig(x):
    a,b=x
    t=arb(a)/b
    return t.cos_pi(),t.sin_pi()
def direct(N,r):
    # width 8/512, second hole at r/512. Reflection reduces f to [0,1/2].
    knots={(0,1),(1,2)}
    u=set((i*r+j*WIDTH)%D for i in [-1,0,1] for j in [-1,0,1])
    for n in range(1,N):
        v=D*n
        for t in u:
            for a in range(t,v//2+1,D):
                g=gcd(a,v);knots.add((a//g,v//g))
    # distinct denominators <= N D
    cuts=sorted(knots,key=lambda ab:ab[0]*(N*D)**2//ab[1])
    p=arb(0);last=None
    for a,b in cuts:
        s=0
        # At this frequency, every initial point of an interval and
        # every gap is a rational with denominator bD.
        v=b*D
        z=[k*a*D%v for k in range(N)]
        z=sorted(z+[(j+b*r)%v for j in z])
        for t,y in zip(z,z[1:]+[v]):
            if y-t>b*WIDTH:s+=y-t-b*WIDTH
        if last:
            j,k,h=last
            assert j*b<a*k
            if h or s:
                z1=arb(h)/(D*k);z2=arb(s)/v
                ca,sa=trig((j,k));cb,sb=trig((a,b))
                length=arb(a*k-b*j)/(k*b)
                # Integral with density pi/2 sin(pi f). Reflection doubles it.
                p+=z1*ca-z2*cb+(z2-z1)*(sb-sa)/(pi*length)
        last=(a,b,s)
    return p,len(cuts)

def endpoints(t):
    n=int((t.lower()*10**13).floor().unique_fmpz())-1
    assert arb(n)/10**13<t<arb(n+3)/10**13
    return [f'{n/10**13:.13f}',f'{(n+3)/10**13:.13f}']
if __name__=='__main__':
    rows={int(r['T']):r for r in csv.DictReader(open('particles.csv')) if r['j']=='1'}
    with open('finite.csv','w') as f:
        wr=csv.writer(f)
        wr.writerow(['collisions','knots_A','knots_B','opposite_lo','opposite_hi','offset_lo','offset_hi','reduction_lo','reduction_hi'])
        for n in [4,16,64,128,256]:
            a,ka=direct(n,D//2)
            b,kb=direct(n,D//2-3)
            if n in rows:
                r=rows[n]
                score=(float(a-b)-float(r['paired_difference']))/float(r['paired_se'])
                assert abs(score)<5
            wr.writerow([n,ka,kb,*endpoints(a),*endpoints(b),*endpoints(1-b/a)])
            print(n,ka+kb,float(a),float(b),float(1-b/a),flush=True)
            trig.cache_clear()
