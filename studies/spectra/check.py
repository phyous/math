"""Exact minimax design and adversarial data for HD velocity measurements."""
from fractions import Fraction as F
from itertools import combinations

# Malec et al. Table 2 (arXiv:1001.4078), HD J=0, wavelengths in Angstrom.
wave=list(map(F,"1105.840555 1092.001264 1078.831044 1066.27568 1054.29354 "
                "1042.85005 1031.91493 1021.46045 1011.46180 1001.89413 "
                "1007.29020".split()))
sens=[F(k,10000)*F("299.792458") for k in
      (-65,-4,53,106,156,201,244,283,319,353,-39)]
labels=[f"L{i}" for i in range(10)]+["W0"]
# Kosenko et al. Table 2 (arXiv:2103.10676), 2.3 <= z <= 3.1.
z=list(map(F,"2.3377 2.41837 2.5255 2.626443 2.658601 2.68959 "
             "2.786 2.81112 3.09149".split()))
r0,r1=1+z[0],1+z[-1]
S=r0+r1
L=F(1,5)

def secants(cols,E,M,r=S):
    pairs=[]
    for i,j in combinations(cols,2):
        gap=wave[i]-wave[j]
        vector=tuple(F((i==k)-(j==k))/gap for k in range(11))
        pairs.append(((sens[i]-sens[j])/gap,L*r+4*E/abs(gap),
                     vector,labels[i]+"-"+labels[j]))
    if M is not None:
        pairs.append((F(0),M*r,(F(0),)*11,"slope cap"))
    return pairs

def optimum(pairs):
    return min(((a[1]+b[1])/abs(a[0]-b[0]),a,b)
               for a,b in combinations(pairs,2) if a[0]!=b[0])

def example(cols,E,M,verbose=False):
    pairs=secants(cols,E,M)
    R,a,b=optimum(pairs)
    low=max(R*t-r for t,r,_,_ in pairs)
    high=min(R*t+r for t,r,_,_ in pairs)
    assert low<=high
    slope=(low+high)/2
    if M is not None:
        assert abs(slope)<=M*S
    # Construct exact two-sided worst-case data over all sample redshifts.
    y={i:R*sens[i]-slope*wave[i] for i in cols}
    d={i:min(y[j]+2*E+L*S*abs(wave[i]-wave[j]) for j in cols)
       for i in cols}
    # Center the free additive constant to reduce the artificial zero point.
    center=sum(d.values())/len(cols)
    e={i:y[i]-d[i] for i in cols}
    assert max(map(abs,e.values()))<=2*E
    def nuisance(i,r,t):
        a=(t*r1-(1-t)*r0)/S
        linear=a*slope*wave[i]
        cal=a*(d[i]-center)
        resid=(t-F(1,2))*e[i]
        if M is not None:
            assert abs(a*slope)<=M*r
        assert abs(resid)<=E
        return linear+cal+resid+a*center
    for zz in z:
        t=(zz-z[0])/(z[-1]-z[0])
        r=1+zz
        for i,j in combinations(cols,2):
            a0=(t*r1-(1-t)*r0)/S
            assert abs(a0*(d[i]-d[j]))<=L*r*abs(wave[i]-wave[j])
        for i in cols:
            lab=nuisance(i,r0,0)
            assert t*R*sens[i]+lab-nuisance(i,r,t)==0
    # Direct contrast bound with shared points and a piecewise distortion.
    w=[(u-v)/(a[0]-b[0]) for u,v in zip(a[2],b[2])]
    assert sum(w)==0 and sum(u*v for u,v in zip(w,sens))==1
    affine=abs(sum(u*v for u,v in zip(w,wave)))
    if M is None:
        assert affine==0
    left=F(0)
    cost=F(0)
    line_order=sorted(cols,key=wave.__getitem__)
    for i,j in zip(line_order,line_order[1:]):
        left+=w[i]
        cost+=abs(left)*(wave[j]-wave[i])
    assert L*S*cost+2*E*sum(map(abs,w))+(M or 0)*S*affine==R
    # A tiny increase above the radius must make slope intervals disjoint.
    test=R*F(1000001,1000000)
    assert max(test*t-r for t,r,_,_ in pairs)>min(test*t+r for t,r,_,_ in pairs)
    if verbose:
        print("radius",float(R),"ppm, secants",a[3],b[3])
        print("weights",{labels[i]:round(float(w[i]),8) for i in cols if w[i]})
    return R

def perturbed(cols,E,M):
    # Interval test for the optimum when each K may move by 0.00015.
    pairs=secants(cols,E,M)
    delta=F("299.792458")*F(".00015")
    bounds=[]
    for a,b in combinations(pairs,2):
        den=abs(a[0]-b[0])
        de=delta*sum(abs(g-h) for g,h in zip(a[2],b[2]))
        lower=(a[1]+b[1])/(den+de)
        upper=(a[1]+b[1])/(den-de) if den>de else None
        bounds.append((lower,upper))
    return min(v for v,_ in bounds),min(v for _,v in bounds if v is not None)

def run():
    for M in (None,F(1,5),0):
        for E in (0,1,10):
            full=example(range(11),E,M,M is None and E==1)
            lyman=example(range(10),E,M,M is None and E==1)
            print("slope cap",M,"line error",E,
                  "all / Lyman only: %.6f / %.6f ppm"%(full,lyman))
    full=example(range(11),1,None)
    assert F(".9834")<full<F(".9835")
    assert example((8,9,10),1,None)==full
    assert example(range(10),1,None)>141*full
    assert example(range(10),1,F(1,5))>23*full
    # Known laboratory centers give the same result here. The two one-row
    # problems attain their optima on the same contrasts.
    for n in (10,11):
        a,b=(optimum(secants(range(n),F(1,2),None,r))[0] for r in (r0,r1))
        assert a+b==example(range(n),1,None)
        print("sensitivity perturbation enclosure",n,
              tuple(float(x) for x in perturbed(range(n),1,None)))
    # Restrict to the nine transitions also listed in the z=2.34 study.
    print("L1 through L8 and W0",float(example([*range(1,9),10],1,None)))
    for j in (8,9,10):
        print(labels[j],"endpoint wavelengths",float(wave[j]*r0),float(wave[j]*r1))

if __name__=="__main__":
    run()
