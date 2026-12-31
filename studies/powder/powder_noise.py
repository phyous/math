"""Rational certificate for the censored, position-noise pure phase test.
No study files, LP solver, or numerical library required. Python 3.10+.
"""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product

# Step profile found by linear programming. Values here are exact.
K=[108,118,120,133,153,162,177,180,183,212,243,315,324,354,360,366,432,440,486,532,540,549,589,600]
J=[-272,206,-204,309,-237,-408,444,-204,222,-102,-477,357,408,-444,204,-222,-136,238,408,-444,204,-119,-103,102]
steps=[(F(x,108),F(y,24)) for x,y in zip(K,J)]
M0=F(50,9);R=F(9,4);qmax=F(1,80)
assert len(steps)==24 and steps[-1][0]==M0
assert min(b[0]/a[0] for a,b in zip(steps,steps[1:]))==F(135,133)>1+qmax
assert max(abs(y/x) for x,y in steps)==F(34,3)
def step(x):
    return sum(y for t,y in steps if x<=t)
def ramp(x,q):
    return sum(y*min(1,max(0,(1+q-x/t)/q)) for t,y in steps)

def shells(tri):
    # Extending to |i|, |j|=4 suffices for levels <=6 by positive definiteness.
    counts=[0]*7
    for i,j in product(range(-4,5),repeat=2):
        n=i*i+tri*i*j+j*j
        if 1<=n<=6:counts[n]+=1
    unit=6 if tri else 4
    assert all(c%unit==0 for c in counts)
    return [n for n,c in enumerate(counts) for _ in range(c//unit)]
def certify():
    assert max(abs(step(x)) for x,_ in steps)==F(151,8)
    for tri,expected in [(0,[1,2,4,5,5]),(1,[1,3,4])]:
        ns=shells(tri);assert ns==expected
        low=1/(1+qmax)
        assert 7*low>M0
        b={low,R}|{t/n for t,y in steps for n in ns if low<=t/n<=R}
        # left continuous, so all pieces have these right endpoints
        values=[(1-2*tri)*sum(step(x*n) for n in ns) for x in sorted(b)]
        print('triangle' if tri else 'square','step points',len(b),'margin',min(values))
        assert min(values)==1
        for q in [qmax,F(1,100),F(1,10000)]:
            b={F(1),R}|{t*r/n for t,y in steps for n in ns for r in (F(1),1+q) if 1<=t*r/n<=R}
            assert min((1-2*tri)*sum(ramp(x*n,q) for n in ns) for x in b)==1

def witness():
    # Each moving position a*(1+q) is encoded by its exact two coefficients.
    for q in (qmax,F(1,1000)):
        r=1+q
        s=[(r,1),(F(10,9)*r,2),(F(3,2)*r,1),(F(5,3)*r,2),(R,1)]
        t=s[:2]+[(F(3,2),1)]+s[3:]+[(2*r,1),(F(20,9)*r,2)]
        assert all(1<=u<=R for u,v in s+t)
        assert sum(v for u,v in s)==7 and sum(v for u,v in t)==10
        M=r*M0
        raw=defaultdict(int)
        for tri,data in enumerate([s,t]):
            for a,v in data:
                for m in shells(tri):
                    if a*m<=M:raw[a*m]+=(1-2*tri)*v
        raw={x:y for x,y in raw.items() if y}
        assert raw=={F(3,2):-1,F(3,2)*r:1,M:4}
        L=F(34,3)/q
        err=F(3,2)*q/17
        assert L*err==1
        common=F(3,2)+10*err
        assert common-F(3,2)==10*err and F(3,2)*r-common==7*err
        assert sum(ramp(x,q)*v for x,v in raw.items())==17
        print('M',M,'max cost per source mass',err,'Lipschitz',L,'point tolerance',1/(5*L))

if __name__=='__main__':
    certify()
    witness()
    print('PASS')
