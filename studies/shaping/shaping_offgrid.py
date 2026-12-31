# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Unique fastest off-grid shapers. Verify a root by a contracting Newton
map on a box. Certify the dual function positive except at the root nodes.
See the detuning theorem in paper.md.
"""
from flint import arb, acb, arb_mat, ctx
from math import comb
ctx.prec=180
def vec(t):return arb_mat([[v]for v in t])
def value(v):return [v[i,0]for i in range(v.nrows())]
def I(n):return arb_mat([[int(i==j)for j in range(n)]for i in range(n)])
def im(z):return (z.real,z.imag)
def certify(spec,m=2,show=False):
    # (decay rate, angular frequency) pairs are exact thousandths.
    D=len(spec)*m
    lambdas=[acb(arb(a)/1000,arb(w)/1000)for a,w in spec]
    dimension=2*D+1
    def moment(t,j):
        out=[arb(j==0)]
        for z in lambdas:
            V=(z*t).exp()
            for h in range(m):
                u=sum(comb(j,k)*comb(h,k)*(2 if k==2 else 1)*z**(j-k)*t**(h-k)for k in range(min(j,h)+1))
                out.extend(im(V*u))
        return out
    def evaluate(x):
        ws=x[:D+1];ts=[arb(0)]+x[D+1:]
        cols=[moment(t,0)for t in ts]
        f=arb_mat(cols).transpose()*vec(ws)-vec([1]+[0]*(dimension-1))
        cols+=[[ws[i]*v for v in moment(ts[i],1)]for i in range(1,D+1)]
        J=arb_mat(cols).transpose()
        return f,J
    step=2*arb.pi()/(len(spec)+1)
    poly=[1]
    for _ in range(m):
        temp=[0]*(len(poly)+len(spec))
        for i,c in enumerate(poly):
            for j in range(len(spec)+1):temp[i+j]+=c
        poly=temp
    x=vec([arb(c)/sum(poly)for c in poly]+[i*step for i in range(1,D+1)]).mid()
    for _ in range(14):
        f,J=evaluate(value(x))
        x=(x-J.solve(f)).mid()
    f,J=evaluate(value(x))
    C=J.inv().mid()
    # The same fixed matrix C is used everywhere on this box.
    rad=arb('1e-32')
    box=[t+arb(0,rad)for t in value(x)]
    _,M=evaluate(box)
    DF=I(dimension)-C*M
    lip=max(sum(DF[i,j].abs_upper() for j in range(dimension)) for i in range(dimension))
    shift=max(t.abs_upper() for t in value(C*f))
    assert lip<arb('0.01') and shift<rad/4
    # The fixed point is an exact root, and the Jacobian is invertible there.
    Jt=M.transpose()
    y=value(Jt.solve(vec([0]*(dimension-1)+[-1])))
    assert y[0].contains(0)
    y[0]=arb(0)
    ws=box[:D+1];nodes=[arb(0)]+box[D+1:]
    assert all(w>0 for w in ws)
    assert all(a<b for a,b in zip(nodes,nodes[1:]))
    def g(t,k):return sum(a*b for a,b in zip(y,moment(t,k)))
    assert all(g(t,0).contains(0)for t in nodes)
    assert all(g(t,1).contains(0)and g(t,2)>0 for t in nodes[1:-1])
    assert g(nodes[0],1)>0 and g(nodes[-1],1)<0
    count=[0,0,0]
    def interval(lo,hi):
        return (lo+hi)/2+arb(0,(hi-lo).abs_upper()/2)
    def cover(i,u,v,level):
        assert level<=24
        a,b=nodes[i],nodes[i+1];dt=b-a
        lo=a+u*dt;hi=a+v*dt
        t=interval(lo,hi)
        # Positivity up to the exact nodes. Use explicit slope constraints
        # only at the first and last endpoints, convexity at a double zero.
        if u<arb('.35'):
            left=interval(a,hi)
            if (g(left,2)>0 if i else g(left,1)>0):
                count[0]+=1;return
        if v>arb('.65'):
            right=interval(lo,b)
            if (g(right,2)>0 if i<D-1 else g(right,1)<0):
                count[1]+=1;return
        c=(lo+hi)/2
        delta=arb(0,(hi-lo).abs_upper()/2)
        if g(c,0)+g(c,1)*delta+g(t,2)*delta*delta/2>0:
            count[2]+=1;return
        mid=(u+v)/2
        cover(i,u,mid,level+1);cover(i,mid,v,level+1)
    for i in range(D):cover(i,arb(0),arb(1),0)
    solo=sum(m*arb.pi()/z.imag for z in lambdas)
    gap=[b-a for a,b in zip(nodes,nodes[1:])]
    if spec!=[(0,1000*j)for j in range(1,len(spec)+1)]:
        assert max(gap)-min(gap)>arb('0.001')
    print('modes',spec,'order',m,'duration',nodes[-1].str(17),'fraction saved',(1-nodes[-1]/solo).str(14),
        'minimum weight',min(ws).str(9),'certified intervals',sum(count),flush=True)
    if show:
        for t,w in zip(nodes,ws):print(t.str(14),w.str(14))
if __name__=='__main__':
    certify([(0,1000*j)for j in range(1,5)])
    certify([(9,1020),(17,1950),(21,3070),(5,4120)],2,True)
    certify([(45,990),(20,2100),(60,2940),(33,3930)],2)
    certify([(40,1000),(30,1910),(2,3330)],1)
