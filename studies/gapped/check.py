"""Exact complex-parameter series test for a spin system with interacting inverse.

All matrix entries in the Taylor coefficients are rational. Cancellations are
tested on both the vacuum row and column for a non-self-adjoint perturbation.
"""
from fractions import Fraction as Q


def zero(n):
    return [[0]*n for _ in range(n)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(x, y):
    return [[sum(a*b for a,b in zip(r,s) if a and b) for s in zip(*y)] for r in x]


def add(x, y, t=1):
    return [[a+t*b for a,b in zip(r,s)] for r,s in zip(x,y)]


def inverse(x):
    m = len(x)
    a = [r+s for r,s in zip(x,eye(m))]
    for j in range(m):
        p = a[j][j]
        assert p > 0, "invertible excited block"
        a[j] = [Q(z,p) for z in a[j]]
        for i in range(m):
            if i != j and a[i][j]:
                a[i] = [z-a[i][j]*u for z,u in zip(a[i],a[j])]
    r = [row[m:] for row in a]
    assert mul(x,r) == eye(m), "inverse contraction"
    return r


def model(n):
    # Bit masks for the active sites. K = 4N + sum_i q_i X_{i+1} >= 3N.
    # V contains both directed single-site flips, at unequal amplitudes.
    m = 2**n
    k,v = zero(m), zero(m)
    for j in range(m):
        k[j][j] = 4*j.bit_count()
        for i in range(n):
            if (j >> i) & 1:
                k[j ^ (1 << ((i+1) % n))][j] += 1
                v[j][j] += i-1
                v[j ^ (1 << i)][j] += i+1
            else:
                v[j ^ (1 << i)][j] += 2-i

    r = inverse([row[1:] for row in k[1:]])
    return k,v,[[0]*m]+[[0]+row for row in r]


ROW_SIGN = 1
COLUMN_SIGN = -1


def dressed(k,v,r,order):
    """Eliminate each degree in succession, keeping all higher terms."""
    m = len(k)
    h = [k,v]+[zero(m) for _ in range(order-1)]
    for d in range(1,order+1):
        s = zero(m)
        s[0] = [ROW_SIGN*t for t in mul(h[d],r)[0]]
        for row, val in zip(s,mul(r,h[d])):
            row[0] = COLUMN_SIGN*val[0]
        assert s[0][0] == 0, "no vacuum entry"
        new = h.copy()
        for a in range(order-d+1):
            x = h[a]
            for i in range(1,(order-a)//d+1):
                x = add(mul(x,s),mul(s,x),-1)
                x = [[Q(t,i) for t in row] for row in x]
                new[a+i*d] = add(new[a+i*d],x)
        h = new
        assert not any(h[d][0][1:]), "vacuum row not decoupled"
        assert not any(row[0] for row in h[d][1:]), "vacuum column not decoupled"
    return [x[0][0] for x in h]


def schur(v,r,order):
    """Schur complement, with coefficient vectors of excited amplitudes."""
    e = [0]
    m = len(v)
    ground = [[int(i==0)] for i in range(m)]
    modes = [ground]
    for d in range(1,order+1):
        y = mul(v,modes[-1])
        e.append(y[0][0])
        for j in range(1,d):
            y = add(y,modes[d-j],-e[j])
        modes.append([[-t] for t, in mul(r,y)])
    return e

# Ground-energy coefficients in this finite example, not bulk quantities.
SECOND = {3: Q(-641,620), 4: Q(-325,18692652)}
THIRD = {3: Q(-199489,576600), 4: Q(-2344202363055601,3494152387931040)}


def residuals(k,v,a):
    # Absolute error in the scalar Schur equation E + t² bR(E)c = 0.
    for l in range(1,13):
        t = Q(l,60)
        row = [float(t)]
        for order in (2,4,6):
            e = sum(z*t**i for i,z in enumerate(a[:order+1]))
            u = add(add(k,v,t),eye(len(k)),-e)
            r = inverse([y[1:] for y in u[1:]])
            b = [u[0][1:]]
            c = [[y[0]] for y in u[1:]]
            err = abs(e + mul(b,mul(r,c))[0][0])
            assert err < t**order, "Schur residual"
            row.append(float(err))
        print("residual",*row)


def run(n,order):
    k,v,r = model(n)
    a = dressed(k,v,r,order)
    b = schur(v,r,order)
    assert a == b, "excited resolvent series"
    assert a[:2] == [0,0]
    assert a[2]==SECOND[n], "quadratic coefficient"
    assert a[3]==THIRD[n], "cubic coefficient"
    print(n,order,[str(x) for x in a[2:]])
    if n==3:
        residuals(k,v,a)


for n in (3,4):
    run(n,6)
