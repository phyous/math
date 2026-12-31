"""Exact checks of deterministic trade with a two-point production cost.

The allocation search uses differences of interim utilities, separately from
the vertex-cover argument in the paper. Run with Python 3.10 or newer.
"""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def hard(n, edges, k, r, a, b):
    """High cost probability a/(a+b), low probability b/(a+b).
    Variant 0 denotes no trade. Variant 1 is special.
    """
    A = 2*n + len(edges)
    R = A-k if n else 1
    B = 2*max(A, 2)*factorial(r+1)*a
    y = [B//j for j in range(2, r+2)]
    U = sum(y)
    M = B+U+R
    assert b*U % a == 0
    H = M+b*U//a
    vals = [[0, v]+[0]*n for v in [H]+y]
    for j in range(n):
        vals.append([0, 0]+[2*int(j == i) for i in range(n)])
    for e in edges:
        vals.append([0, 0]+[int(i in e) for i in range(n)])
    assert H>M and all(0<x<M for x in y)
    return vals, M, U, y[-1]


def fb(v, M, a, b, w):
    # Total of gains weighted by b and a, omitting the common denominator.
    return sum(m*(b*max(x)+a*max(max(x)-M, 0)) for m,x in zip(w,v))


def assess(v, M, a, b, mechanism, w=None):
    """Each report maps to two (equiprobable list of outcomes, price) pairs.
    Prices go directly from the buyer to the seller in each realization.
    """
    w = w or [1]*len(v)
    assert len(w)==len(v)==len(mechanism)
    weights = [b, a]
    welfare = 0
    buyer_slack = None
    for i, row in enumerate(mechanism):
        def utility(r):
            ans = Fraction()
            for (options, price), weight in zip(r, weights):
                ans += weight*(Fraction(sum(v[i][j] for j in options), len(options))-price)
            return ans
        truth = utility(row)
        for r in mechanism:
            diff = truth-utility(r)
            if buyer_slack is None or diff < buyer_slack:
                buyer_slack = diff
        for (options, price), weight, cost in zip(row, weights, (0, M)):
            for j in options:
                assert v[i][j] >= price >= cost*(j != 0)
                welfare += Fraction(w[i]*weight*(v[i][j]-cost*(j != 0)), len(options))
    for c, cost in enumerate((0, M)):
        def seller(report):
            return sum(m*(price-cost*Fraction(sum(j != 0 for j in opts), len(opts)))
                       for m,row in zip(w,mechanism) for opts,price in [row[report]])
        assert seller(c) >= seller(1-c)
    return welfare, buyer_slack


def beta(w, a, b):
    total = 0
    D = Fraction(-1)
    for x in sorted(w):
        total += x
        D += Fraction(x, total)
    return 1-D/(1+(3+Fraction(b,a))*D)


def menus(v, M, a, b, w):
    no = ([0],0)
    values = [max(x) for x in v]
    high = sum(m for x,m in zip(values,w) if x>=M)
    proposals = [None, (M,0)]
    if high:
        W = high
        for z,m in sorted(zip(values,w),reverse=True):
            if 0<z<M:
                W += m
                proposals.append((z,max(0,M-Fraction(z*W,high))))
    best = 0
    for proposal in proposals:
        rows = []
        for x,V in zip(v,values):
            j = x.index(V)
            if proposal is None:
                row = (([j],0),no)
            else:
                z,f = proposal
                if V<z:
                    row = (no,no)
                elif a*(V-M)<b*f:
                    row = (([j],z),no)
                else:
                    row = (([j],z+f),([j],M))
            rows.append(row)
        value,slack = assess(v,M,a,b,rows,w)
        assert slack==0
        best=max(best,value)
    assert best >= beta(w,a,b)*fb(v,M,a,b,w)
    return best


def contract(n, edges, r, M, U, z, cover=None):
    no = ([0], 0)
    rows = [(([1], z+U), ([1], M))]+[(([1], z), no)]*r
    rows += [(([i+2], 1 if cover is not None and i in cover else 2), no)
             for i in range(n)]
    for e in edges:
        if cover is None:
            opts = [i+2 for i in e]
        else:
            opts = [next(i+2 for i in e if i in cover)]
        rows.append(((opts, 1), no))
    return rows


def covers(n, edges):
    for size in range(n+1):
        for s in combinations(range(n), size):
            if all(x in s or y in s for x, y in edges):
                return set(s)
    raise AssertionError


def rent_test(v, M, a, b, rows, gain, w):
    """Max-plus relaxation for interim rationality and truthfulness.

    Buyer utilities are multiplied by a+b. A deviation i -> j requires
    U_i >= U_j plus the weighted value difference at report j. A positive
    cycle forbids any transfers. The smallest feasible utilities are the
    longest path weights from a zero source. Seller types have the same
    test with two vertices. The rents compete for the same total gains.
    """
    L = len(v)
    sales = [sum(m*(t[c] != 0) for m,t in zip(w,rows)) for c in range(2)]
    if sales[1] > sales[0]:
        return False
    # High seller can have rent zero. Low seller then needs M*sales[1].
    remaining = gain-b*M*sales[1]
    if remaining < 0:
        return False
    u = [0]*L
    for _ in range(L):
        changed = False
        for j, (x, y) in enumerate(rows):
            base = u[j]-b*v[j][x]-a*v[j][y]
            for i, vals in enumerate(v):
                new = base+b*vals[x]+a*vals[y]
                if new>u[i]:
                    remaining -= w[i]*(new-u[i])
                    if remaining<0:
                        return False
                    u[i] = new
                    changed = True
        if not changed:
            return True
    return False


def optimize(v, M, a, b, w):
    """Search every deterministic pair of columns, pruning by gross value.
    This uses the weaker interim participation and expected budget constraints.
    No assumption about trade thresholds or the special buyers' actions.
    """
    D = len(v[0])
    bounds = [0]*(len(v)+1)
    choices = []
    for m,row in zip(w,v):
        choices.append(sorted(((m*(b*row[i]+a*(row[j]-M*(j!=0))), i, j)
                               for i,j in product(range(D), repeat=2)), reverse=True))
    for i in range(len(v)-1, -1, -1):
        bounds[i] = bounds[i+1]+choices[i][0][0]
    assert bounds[0] == fb(v, M, a, b, w)
    best = menus(v, M, a, b, w)
    counted = [0, 0]
    def visit(stack, gain):
        nonlocal best
        i = len(stack)
        if gain+bounds[i] <= best:
            counted[0] += D**(2*(len(v)-i))
            return
        if i == len(v):
            counted[1] += 1
            if rent_test(v, M, a, b, stack, gain, w):
                best = gain
            return
        for award, x, y in choices[i]:
            visit(stack+[(x,y)], gain+award)
    visit([], 0)
    assert sum(counted) == D**(2*len(v))
    return best, counted


def weighted_example(w, a, b):
    assert sorted(w)==w and w[0]==1
    prefix = [sum(w[:i+1]) for i in range(1,len(w))]
    B = 8*a*prod(prefix)
    ys = [B//x for x in prefix]
    U = sum(m*y for m,y in zip(w[1:],ys))
    M = B+U+1
    assert U*b % a==0
    H = M+U*b//a
    v = [[0,x] for x in [H]+ys]
    first = fb(v,M,a,b,w)
    opt, counts = optimize(v,M,a,b,w)
    assert opt==first-b*U
    # Exact scalar lottery with a price paid only upon delivery.
    t = Fraction(B, B+1)
    z = ys[-1]
    low = [(1,z+t*U)]+[(1,z)]*len(ys)
    high = [(t,M)]+[(0,0)]*len(ys)
    for i,row in enumerate(v):
        def value(j):
            return (b*low[j][0]*(row[1]-low[j][1])+
                    a*high[j][0]*(row[1]-M))
        assert value(i)==max(map(value,range(len(v))))
        assert row[1]>=low[i][1]>=0
        if high[i][0]:
            assert row[1]>=high[i][1]>=M
    def seller(c,report):
        return sum(m*tau*(price-c) for m,(tau,price) in zip(w,report))
    assert seller(0,low)==seller(0,high)
    assert seller(M,high)==0>=seller(M,low)
    lottery = sum(m*(b*row[1]*low[i][0]+a*(row[1]-M)*high[i][0])
                  for i,(m,row) in enumerate(zip(w,v)))
    assert lottery==first-b*(1-t)*U
    assert beta(w,a,b)<=Fraction(opt,first)<=opt/lottery
    assert opt/lottery-beta(w,a,b) <= Fraction(2,B)
    return opt, first, counts


def scalar_sorted(values, w, M, a, b):
    # Independently enumerate all sorted cuts, never a high-only half sale.
    v = [[0,x] for x in values]
    pairs = [(0,0),(1,0),(1,1)]
    if a!=b:
        pairs.append((0,1))
    pairs.sort(key=lambda pair:b*pair[0]+a*pair[1])
    from itertools import combinations_with_replacement
    best = 0
    for stack in combinations_with_replacement(pairs,len(v)):
        gain = sum(m*(b*x*i+a*(x-M)*j) for m,x,(i,j) in zip(w,values,stack))
        if gain>best and rent_test(v,M,a,b,stack,gain,w):
            best = gain
    return best


def main():
    rng = Random(7319)
    for _ in range(150):
        n = rng.randrange(1, 12)
        a, b, M = [rng.randint(1, 8) for _ in range(3)]
        v = [[0]+[rng.randrange(28) for _ in range(n)]
             for _ in range(rng.randint(2, 10))]
        menus(v,M,a,b,[rng.randint(1,15) for _ in v])

    exact = alloc = tested = 0
    def verify(n, edges, k, r, a, b, feasible):
        nonlocal exact, alloc, tested
        v, M, U, _ = hard(n, edges, k, r, a, b)
        w = [1]*len(v)
        res, (dropped, tried) = optimize(v, M, a, b, w)
        assert res == fb(v, M, a, b, w)-(0 if feasible else b*U)
        exact += 1
        alloc += tried+dropped
        tested += tried
    for a,b in [(1,7), (1,1), (2,1), (9,1)]:
        for r in range(1,7):
            verify(0, [], 0, r, a, b, False)
        for r in (1,2):
            for k in (0,1):
                verify(2, [(0,1)], k, r, a, b, k==1)
        for k in (1,2):
            verify(3, [(0,1),(1,2),(0,2)], k, 1, a, b, k==2)
    for a,b in [(1,7),(1,1),(2,1),(9,1)]:
        for w in ([1,100],[1,1,5],[1,3,4,17],[1,1,1,2,3,5],[1,2,4,8,16,32,64]):
            opt, first, (dropped, tried) = weighted_example(w,a,b)
            if w==[1,100] and a==b:
                assert opt < beta([1,1],a,b)*first  # ignoring weights fails
            exact += 1
            alloc += dropped+tried
            tested += tried
    for j in range(90):
        a,b = [(1,1),(2,3),(3,2)][j%3]
        vals=sorted(rng.sample(range(35),rng.randint(2,7)))
        M=rng.randint(2,34)
        w=[rng.randint(1,9) for _ in vals]
        expect=scalar_sorted(vals,w,M,a,b)
        res,(dropped,tried)=optimize([[0,x] for x in vals],M,a,b,w)
        assert expect==res
        exact += 1
        alloc += dropped+tried
        tested += tried
    print(exact, "transfer feasibility searches,", tested, "complete tables tested")
    print(alloc, "tables covered including pruning by gross value")

    runs = negative = 0
    for n in (2,3,4):
        es = list(combinations(range(n), 2))
        for mask in range(1<<len(es)):
            edges = [e for j,e in enumerate(es) if mask>>j&1]
            C = covers(n, edges)
            for a,b in [(1,5), (1,1), (5,1)]:
                for k in (0,len(C)):
                    r = 3
                    v,M,U,z = hard(n, edges, k, r, a,b)
                    first = fb(v,M,a,b,[1]*len(v))
                    lottery = contract(n, edges, r, M,U,z)
                    assert assess(v,M,a,b,lottery) == (first,0)
                    runs += 1
                    if k>=len(C):
                        rule = contract(n, edges, r, M,U,z,C)
                        assert assess(v,M,a,b,rule) == (first,0)
                        runs += 1
                    if edges:
                        # Deterministically resolve one fair lottery. This
                        # preserves gross welfare and exact budget but creates
                        # a profitable deviation by an endpoint buyer.
                        lottery[-1] = (([edges[-1][0]+2],1),([0],0))
                        value, slack = assess(v,M,a,b,lottery)
                        assert value==first and slack<0
                        negative += 1
    print(runs, "exact contract tests,", negative, "negative controls")
    print("150 independent heterogeneous markets passed the finite guarantee")
    print("Two uniform scalar types and equal seller probabilities")
    v,M,U,_=hard(0,[],0,1,1,1)
    print("Values", [row[1] for row in v], "cost",M,"efficiency",
          Fraction(fb(v,M,1,1,[1,1])-U,fb(v,M,1,1,[1,1])))

if __name__ == "__main__":
    main()
