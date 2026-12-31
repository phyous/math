"""Worst point-source response for the limiting uniform-disk optimum."""
from fractions import Fraction as F
from check import boundsqrt, coefficients

half = F(1, 2)
a, b, tail = coefficients() # enclosures for a², b² and B
weights = [F(1,180), F(1,80), F(1,5)]
counts = (1,2,2)
edge = (F(1,36), F(1,16), F(1))

def powers(kappa):
    out = []
    for w in weights:
        d0 = a[0]-b[1]-kappa*w
        d1 = a[1]-b[0]-kappa*w
        # d/sqrt(d²+c) increases in d. Enclose c independently.
        e = [d*d+4*a[h]*b[h] for d in (d0,d1) for h in (0,1)]
        lo = boundsqrt(4*a[0]*b[0] if d0*d1<=0 else min(e))[0]
        hi = boundsqrt(max(e))[1]
        out.append((half*(1+d0/(hi if d0>=0 else lo)),
                    half*(1+d1/(lo if d1>=0 else hi))))
    return out

def throughput(kappa):
    rows=powers(kappa)
    assert all(0<x<=y<a[0]/(a[0]+b[1]) for x,y in rows)
    # use enclosure of 1-u independently
    return tuple(tail[i]+sum(c*((a[i]-b[1-i])*u[i]+
        2*boundsqrt(a[i]*b[i]*u[i]*(1-u[1-i]))[i]) for c,u in zip(counts,rows)) for i in (0,1))

left,right=F(1,1000),F(200)
for _ in range(39):
    mid=(left+right)/2
    l,h=throughput(mid)
    if l>half:left=mid
    elif h<half:right=mid
    else:break
assert throughput(left)[0]>half>throughput(right)[1]
low,high=powers(right),powers(left)
def cost(w):
    return [sum(c*p*u[i] for p,c,u in zip(w,counts,r)) for i,r in enumerate((low,high))]
def printbox(name,z):
    print(name,*(float(y) for y in z))
printbox('multiplier', (left,right))
for i in range(3):printbox('u',(low[i][0],high[i][1]))
printbox('mean',cost(weights))
worst=cost(edge)
printbox('worst',worst)
printbox('ratio vs minimax',(worst[0]/F("0.00263182"),worst[1]/F("0.00263179")))

assert F("0.00586842") < worst[0] <= worst[1] < F("0.00586843")
assert F("24.38883") < left < right < F("24.38884")
