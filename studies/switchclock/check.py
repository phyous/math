"""Finite generator and dynamic programming tests. Uses only Python 3 stdlib."""
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log, sqrt

def two():
    # Solve a tilted-generator eigenpair through second order, on four states.
    # Complementary check on the corrected increments used in the proof.
    states = list(product((0, 1), repeat=2))
    q = [[F(0)] * 4 for _ in states]
    for i, x in enumerate(states):
        for j, y in enumerate(states):
            if sum(a != b for a, b in zip(x, y)) == 1:
                q[i][j] = F(1) if sum(y) > sum(x) else {1:F(10, 3),2:F(3, 2)}[sum(x)]
        q[i][i] = -sum(q[i])
    def solve(A, b):
        m = [list(row)+[v] for row,v in zip(A,b)]
        for j in range(len(A)):
            i = next(i for i in range(j,len(A)) if m[i][j])
            m[i], m[j] = m[j], m[i]
            m[j] = [v/m[j][j] for v in m[j]]
            for i in range(len(A)):
                if i != j:
                    m[i] = [x-m[i][j]*y for x,y in zip(m[i],m[j])]
        return [row[-1] for row in m]
    p = solve([*list(zip(*q))[:-1],[F(1)]*4], [0,0,0,1])
    k = -sum(p[i]*q[i][i] for i in range(4))
    y = solve(q[:-1]+[p], [k+q[i][i] for i in range(3)]+[0])
    d = k+2*sum(p[i]*q[i][j]*y[j] for i in range(4) for j in range(4) if i!=j)
    assert k*k/d == F(351, 140) and k*k/d > 1+sqrt(2)
    print('two clocks, equal weights', p, k*k/d)

def bellman(g, cap, c, keep=False):
    # The value increments z_n = h(n+1)-h(n) solve
    # c = min_d [1/(u+d) - d*z_(n-1)] + u*z_n, u=G-n.
    # Invert the minimum at each state, starting from the top.
    z = 0.
    path = []
    for n in range(g, 0, -1):
        u = g-n
        y = c-u*z
        d = n*cap
        if y >= 1/(u+n)+n/(u+n)**2:
            d = n
        elif y > 1/(u+d)+d/(u+d)**2:
            d = (1+sqrt(max(0,1-u*y)))/y-u
        z = (1/(u+d)-y)/d
        if keep:
            path.append((d,z))
    return 1/g + g*z-c, path[::-1]

def feedback(g, cap):
    low, high = .5/g, 1./g
    for _ in range(53):
        mid = (low+high)/2
        if bellman(g,cap,mid)[0] > 0:
            low = mid
        else:
            high = mid
    _, path = bellman(g,cap,low,True)
    d = [0.]+[row[0] for row in path]
    z = [row[1] for row in path]+[0.]
    floor = 1/g + g*z[0]
    w = [0.]
    for n in range(1,g+1):
        u = g-n
        assert n-1e-10 <= d[n] <= cap*n+1e-10
        # Independently minimize using the derivative in d.
        a = z[n-1]
        b = cap*n if a>=0 else min(cap*n,max(n,1/sqrt(-a)-u))
        floor = min(floor, 1/(u+b)-a*b+u*z[n])
        w.append(w[-1]+log((1+u)/d[n]))
    mode = max(w)
    p = [exp(v-mode) for v in w]
    c = fsum(x/(g-n+d[n]) for n,x in enumerate(p))/fsum(p)
    # Any policy has cost >= floor by stationary averaging. The chosen
    # policy has directly computed cost c. This is a floating residual test.
    assert abs((c-floor)*g)<1e-8, (g, c, floor)
    return 1/c

def fixed(g,r):
    # Equal rates, memory-assisted readout, evaluated by the exact birth/death law.
    l = [0.]
    for n in range(1,g+1):
        l.append(l[-1]+log((g+1-n)/(r*n)))
    a = max(l)
    w = [exp(x-a) for x in l]
    return fsum(w)/fsum(x/(g+(r-1)*n) for n,x in enumerate(w))

def fixed_best(g):
    # The weighted binomial odds in the proof imply unimodality.
    a,b = 1+sqrt(2*g), 1+2*sqrt(g)
    start,end = a,b
    for _ in range(47):
        x = (2*a+b)/3
        y = (a+2*b)/3
        if fixed(g,x) < fixed(g,y):
            a=x
        else:
            b=y
    best = fixed(g,(a+b)/2)
    assert all(fixed(g,t) <= best+g*1e-11 for t in (start, end))
    return best

if __name__=='__main__':
    two()
    assert abs(feedback(1,5)-(1+sqrt(2))/2)<1e-11
    print('G,feedback S,equal fixed rates with readout S,(2G-Sfb)/G^(1/3),(2G-Sfix)/sqrt(G)')
    for g in [2,8,27,125,512,4096,32768]:
        f = feedback(g,5*g)
        v = fixed_best(g)
        if g==2:
            assert 2.5973 < f < 2.5974 and 2.5947 < v < 2.5948
        assert 2*g > f > v > g*(1+sqrt(2))/2
        print(f'{g},{f:.9f},{v:.9f},{(2*g-f)/g**(1/3):.7f},{(2*g-v)/sqrt(g):.7f}')
    assert 4.4 < (2*g-f)/g**(1/3) < 4.7 and 1.95 < (2*g-v)/sqrt(g) < 2.05
    # A cap well below the fixed-rates optimum, with a moving left endpoint.
    for g in (512,4096):
        r = g**.5
        assert fixed(g,r) < feedback(g,r) < 2*g*r/(1+r)
