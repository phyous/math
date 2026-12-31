"""Nine synthetic snapshots with no directional data. Exact model up to decimal roundoff."""
from decimal import Decimal as D, getcontext
from math import cos, sin, pi
getcontext().prec=60
N,M=D(122),D(100)
A,B=D("29.79"),D(".35")
days=[0,23.23,62.71,112.18,144.58,198.22,244.61,302.14,351.81]
example=[(2,35,-62,198),(5,56,42,302),(4,-103,36,269),
         (4,128,-170,237),(3,83,97,-235),(2,35,-126,-348)]
cloud=[(D(k)/20,tuple(map(D,(x,y,z)))) for k,x,y,z in example]
assert sum(p for p,_ in cloud)==1


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def dist(v,w):
    return sum((a-b)**2 for a,b in zip(v,w)).sqrt()


def place(t,spin=B):
    # Illustrative solar days. Sidereal phase includes orbital phase.
    a=2*pi*t/365.256
    b=a+2*pi*t
    tilt=23.44*pi/180
    return (A*D(cos(a))+spin*D(cos(b)),
            A*D(sin(a))+spin*D(cos(tilt))*D(sin(b)),
            spin*D(sin(tilt))*D(sin(b)))


def measure(c,source=cloud,m=M):
    # Build a staircase of differential rates, then integrate its intervals.
    edges=[]
    for p,v in source:
        r=dist(v,c)
        edges.append((r/(1+N/m),p/r))
    level=sum(q for _,q in edges)
    start=D(0)
    J=[D(0)]*3
    for end,drop in sorted(edges):
        for k in range(3):
            J[k]+=level*(end**(2*k+1)-start**(2*k+1))
        start=end
        level-=drop
    return J[1]/J[0],J[2]/J[0]


def solve(rows):
    n=len(rows)
    for j in range(n):
        k=max(range(j,n),key=lambda i:abs(rows[i][j]))
        rows[j],rows[k]=rows[k],rows[j]
        assert rows[j][j]
        rows[j]=[v/rows[j][j] for v in rows[j]]
        for i in range(n):
            if i!=j:
                rows[i]=[a-rows[i][j]*b for a,b in zip(rows[i],rows[j])]
    return [r[-1] for r in rows]


def infer(data):
    row=[]
    for c,l,h in data[:5]:
        row.append([dot(c,c),*c,D(1),l])
    q,*lin,e=solve(row)
    mass=N/(1/q.sqrt()-1)
    mean=[-x/(2*q) for x in lin]
    trace=e/q
    row=[]
    for c,l,h in data:
        x,y,z=c
        r=dot(c,c)
        rhs=h/q**2-r*r+4*r*dot(c,mean)-2*r*trace-4*trace*z*z
        row.append([D(1),x,y,z,4*(x*x-z*z),4*(y*y-z*z),8*x*y,8*x*z,8*y*z,rhs])
    *_,xx,yy,xy,xz,yz=solve(row)
    return mass,mean,[xx,yy,trace-xx-yy,xy,xz,yz]


def main():
    data=[(place(t),*measure(place(t))) for t in days]
    mass,mean,matrix=infer(data)
    truth=[sum(p*v[i] for p,v in cloud) for i in range(3)]
    truth2=[sum(p*v[i]*v[j] for p,v in cloud)
            for i,j in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]]
    err=max(abs(x-y) for x,y in zip([mass]+mean+matrix,[M]+truth+truth2))
    assert err<D('1e-43')
    print(f"mass {mass:.4f}  mean",*[f"{v:.3f}" for v in mean],f" maximum moment error {err:.2e}")
    # Perturb one measured first moment. Conditioning is part of the question.
    c,l,h=data[0]
    bad=infer([(c,l*D("1.00001"),h)]+data[1:])[0]
    print(f"10 ppm on the first snapshot moves recovered mass to {bad:.4f}")
    assert abs(bad-M)>D(".02")
    # Same complete recoil edges under two masses for orbital motion alone.
    other=D(50)
    ratio=(1+N/other)/(1+N/M)
    def relative_edge(t,spin):
        c=place(t,spin)
        r1=dist((0,0,A/ratio),c)/(1+N/M)
        r2=dist((0,0,A*ratio),c)/(1+N/other)
        return abs(r1/r2-1)
    pure=max(relative_edge(d,D(0)) for d in days)
    mixed=max(relative_edge(d,B) for d in days)
    assert pure<D("1e-15") and mixed>D(".001")
    print(f"annual-only relative alias {pure:.3g}  adding spin {mixed:.3g}")
    # At 1 keV on a 122 GeV nucleus, a ball of unobservable speeds remains.
    threshold=D("299792.458")*(D("1e-6")/(2*N)).sqrt()*(1+N/M)
    radius=threshold-(A+B)
    assert radius>D(12)
    print(f"1 keV unseen ball radius {radius:.3f} km/s")


if __name__=="__main__":
    main()
