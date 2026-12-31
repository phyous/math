"""Independent rational upper and lower certificates, Python standard library only.
Run with assertions on in the same directory as mixtures.csv, pair.csv and essential.csv.
"""
from fractions import Fraction as Q
from math import comb
import csv
assert __debug__
def add(a,b,k=1):
    return [(a[j] if j<len(a) else 0)+k*(b[j] if j<len(b) else 0)
            for j in range(max(len(a),len(b)))]
def mul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):r[j+k]+=x*y
    return r
def nonnegative(p,T):
    # Bernstein coefficients on [0,T], with exact de Casteljau bisections.
    n=len(p)-1
    w=[sum(Q(comb(k,j),comb(n,j))*p[j]*T**j for j in range(k+1)) for k in range(n+1)]
    def recurse(u,dep=0):
        if min(u)>=0:return 1
        assert dep<70 and min(u[0],u[-1])>=0
        a=[u[0]];b=[u[-1]]
        while len(u)>1:
            u=[(x+y)/2 for x,y in zip(u,u[1:])];a.append(u[0]);b.append(u[-1])
        return recurse(a,dep+1)+recurse(b[::-1],dep+1)
    return recurse(w)
def upper(D,N,T,cost,weights):
    err=cost-sum(abs(k) for k in weights)/1000
    assert err>0
    return sum(nonnegative(add([err*k for k in D],N,sign),T) for sign in [1,-1])
def m(y,j):return y**j/(1-y**j)
def compare(p,q,skip=0):
    for a in (p,q):
        assert all(0<=y<=Q(1,2) and z>=0 for y,z in a)
        assert sum(z for y,z in a)==1
    val=lambda f:sum(z*f(y) for y,z in p)-sum(z*f(y) for y,z in q)
    for k in range(1,9):
        if k!=skip:assert abs(val(lambda y:m(y,k)))<=Q(2,1000)
    assert Q(1,511)<Q(2,1000)
    return abs(val(lambda y:y))/2
def main():
    a=Q('.6528425691431696');b=Q('.02131668213471375')
    D=[1,1,1,1]
    N=add(mul([b,-1],D),[0,a,2*a,3*a])
    pair_high=Q('.024580894981')
    print('pair upper verified on',upper(D,N,Q(1),pair_high,[a,-4*a]),'pieces')
    for r in csv.DictReader(open('pair.csv')):
        if Q(r['noise'])==Q(1,1000) and Q(r['hot_y'])>Q('0.999999999'):
            u,v,t,p,q=[Q(r[k]) for k in ['u','v','hot_y','hot_prob','v_prob']]
            assert all(0<z<1 for z in [u,v,t,p,q])
            for j in [1,4]:
                assert abs((1-p)*m(u,j)+p*m(t,j)-q*m(v,j))<=Q(1,500)
            pair_low=((1-p)*u+p*t-q*v)/2
    assert Q('.024580894980')<pair_low<pair_high
    print('pair bracket',float(pair_low),float(pair_high))
    b=Q('.00008534707865997')
    weights=list(map(Q,['.998451455537392','-1.015400478936117','-.769415902051168','-.751021076842072']))
    # Use the full product, independently of the reduced denominators used in bounded.py.
    qq=[[1]+[0]*(i-1)+[-1] for i in range(1,5)]
    D=[1]
    for f in qq:D=mul(D,f)
    N=mul([b,-1],D)
    for k in range(4):
        addend=[0]*(k+1)+[weights[k]]
        for j,f in enumerate(qq):
            if j!=k:addend=mul(addend,f)
        N=add(N,addend)
    ceiling=Q('.003619635993')
    print('bounded upper verified on',upper(D,N,Q('0.5'),ceiling,weights),'pieces')
    # Round each printed witness towards an identical dark component. This
    # gives strict slack for the measurement constraints in exact arithmetic.
    w={1:[],-1:[]}
    for r in csv.DictReader(open('mixtures.csv')):
        w[int(r['source'])].append((Q(r['y']),Q(r['weight'])*(1-Q('1e-17'))))
    for row in w.values():row.append((Q(0),1-sum(prob for _,prob in row)))
    lower=compare(w[1],w[-1])
    assert Q('.003619635992')<lower<ceiling
    print('bounded bracket',float(lower),float(ceiling))
    rows=list(csv.DictReader(open('essential.csv')))
    for j in range(1,5):
        f=lambda t:[(Q(r['y']),Q(r['probability'])) for r in rows if int(r['dropped'])==j and int(r['distribution'])==t]
        v=compare(f(0),f(1),skip=j)
        assert v>Q('.003620')
        print('omission',j,'forces error',float(v))
    y=Q('.99')
    assert y-Q('.02131668213471375')-Q('.6528425691431696')*(m(y,1)*Q('.999')-4*m(y,4)*Q('1.001'))>Q('.125')
if __name__=='__main__':main()
