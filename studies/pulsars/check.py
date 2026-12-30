"""Independent polarization response, exact polynomial maps, geometric controls."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, sin, pi, sqrt, prod, radians

# Sparse polynomials in (x,y,z), no reduction by the sphere constraint.
one = {(0, 0, 0): 1}
xyz = [{tuple(int(i==j) for i in range(3)): 1} for j in range(3)]

def mul(*args):
    out = one
    for p in args:
        w = {}
        for m,c in out.items():
            for n,d in p.items():
                r = tuple(i+j for i,j in zip(m,n))
                w[r] = w.get(r,0) + c*d
        out = w
    return out

def lin(*args):
    out = {}
    for c,p in args:
        for k,v in p.items():
            out[k] = out.get(k,0) + c*v
    return out

def odd(n):
    return prod(range(1,n+1,2))

def avg(p):
    return sum(F(c*prod(odd(i-1) for i in m),odd(sum(m)+1))
               for m,c in p.items() if all(i%2==0 for i in m))

def pos(p):
    return lin((1,one),(1,p))

def witness():
    w = mul(*(pos(x) for x in xyz))
    t = lin((5,one),*((-7,x) for x in xyz))
    h = mul(t,w)
    means = [avg(lin((1,one),(F(i,30),h))) for i in (1,-1)]
    assert means == [F(14,15),F(16,15)]
    # h times the cross kernel. The two matching factors of w cancel.
    for i,j in combinations(range(3),2):
        x,y,z = xyz[i],xyz[j],xyz[3-i-j]
        num = lin((2,mul(x,y,x,y)),(-1,mul(
            lin((1,one),(-1,mul(x,x))),lin((1,one),(-1,mul(y,y))))))
        base = mul(num,pos(z))
        assert avg(base)==F(-4,15) and avg(mul(base,t))==0
        # Including one auto correlation must distinguish these maps.
        assert avg(mul(h,lin((1,one),(-1,x)),lin((1,one),(-1,x))))!=0
    print("Same three cross powers, mean powers",*map(str,means))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def add(x,y,r=1.,s=1.):
    return tuple(r*a+s*b for a,b in zip(x,y))

def response(p,n,t,u):
    # Standard two tensor polarizations in orthonormal tangent basis (t,u).
    # Factoring 1-(n.p)^2 avoids subtracting near antipodal directions.
    a,b = dot(p,t),dot(p,u)
    norm = a*a+b*b
    return tuple(v*(1-dot(p,n))/norm for v in (a*a-b*b,2*a*b))

def kernel(p,q,n,t,u):
    return dot(response(p,n,t,u),response(q,n,t,u))

def direct(p,q,n):
    a,b = dot(p,n),dot(q,n)
    return 2*(dot(p,q)-a*b)**2/((1+a)*(1+b))-(1-a)*(1-b)

def simulations():
    axes = [tuple(float(i==j) for j in range(3)) for i in range(3)]
    shift = [add(axes[(i+1)%3], axes[(i+2)%3],1/sqrt(2),-1/sqrt(2))
             for i in range(3)]
    rays = []
    for i in range(8192):
        z = (2*i+1)/8192-1
        a = pi*i*(3-sqrt(5)) + 0.137
        c,s = cos(a),sin(a)
        r = sqrt(1-z*z)
        rays.append(((r*c,r*s,z),(-s,c,0),(-z*c,-z*s,r)))
    for miss in [0,0.2,1,5]:
        b = radians(miss)/2
        c,s = cos(b),sin(b)
        mid = 2-10.5*s*s
        bound = 13.5*s*s/mid
        for balanced in [True,False]:
            pairs = []
            for i,(e,d) in enumerate(zip(axes,shift)):
                a = s if balanced or i else -s
                pairs.append((add(e,d,c,a),add(e,d,-c,a)))
            err = 0
            for n,t,u in rays:
                total = 0
                for p,q in pairs:
                    gamma = kernel(p,q,n,t,u)
                    assert abs(gamma-direct(p,q,n))<1e-9
                    total += gamma
                err = max(err,abs(total/mid-1))
            if balanced:
                assert err < bound+1e-12
                best = err
            elif miss:
                assert err>bound
                print(f"miss {miss:.1f} deg, sampled error {best:.8f},"
                      f" bound {bound:.8f}, reversing one offset {err:.8f}")
    print("Polarization, balanced and broken-symmetry controls passed.")

if __name__=='__main__':
    witness()
    simulations()
