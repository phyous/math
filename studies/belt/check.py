"""Offline replay of derived Gram matrices and signed radial strips.
Python 3.11+. Full orbit reconstruction is optional and separate.
"""
from pathlib import Path
from math import atan, cos, sin, sqrt, pi, fsum, exp, log1p
from statistics import NormalDist
import csv
import json
import sys

ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
SCALE=10**10
COMMON=9998/10000

def dot(x,y):
    return fsum(a*b for a,b in zip(x,y))

def solve(A,y):
    p=len(y)
    a=[list(row)+[v] for row,v in zip(A,y)]
    for k in range(p):
        j=max(range(k,p),key=lambda i:abs(a[i][k]))
        a[j],a[k]=a[k],a[j]
        f=a[k][k]
        assert abs(f)>1.e-13
        a[k]=[x/f for x in a[k]]
        for i in range(p):
            if i==k:continue
            f=a[i][k]
            a[i]=[x-f*t for x,t in zip(a[i],a[k])]
    return [r[-1] for r in a]

def nearest(G,ix):
    # Add one violating coordinate at a time. Certify all inequalities.
    J=[ix[0],ix[-1]]
    def rows(K):
        return [[G[r][j] for j in J] for r in K]
    for _ in range(20):
        a=solve(rows(J),[1.]*len(J))
        j=min(range(len(a)),key=a.__getitem__)
        if a[j]<-1.e-11:
            J.pop(j)
            continue
        v=[dot(a,r) for r in rows(ix)]
        if min(v)>=1.-1.e-10:break
        J.append(ix[v.index(min(v))])
    else:raise ValueError('search failure')
    assert min(a)>0.
    assert max(abs(v[ix.index(j)]-1.) for j in J)<1.e-10
    assert min(v)>=1.-1.e-10
    total=fsum(a)
    score=dot(a,[G[0][j] for j in J])
    assert abs(total-dot(a,[dot(row,a) for row in rows(J)]))<1.e-10
    probes=[dot(row,a) for row in rows([17,18,19,20])]
    return score,sqrt(total),dict(zip(J,[x/total for x in a])),probes

def student_cdf(x,nu):
    # t=sqrt(nu)*tan(theta). Integrate cos(theta)^(nu-1) by parts.
    theta=atan(x/sqrt(nu))
    s=sin(theta)
    c=cos(theta)
    n=nu-1
    start=n%2
    if start:p,q,d=s,1.,s*c*c
    else:p,q,d=theta,pi/2,s*c
    for j in range(start+2,n+1,2):
        p=((j-1)*p+d)/j
        q=(j-1)*q/j
        d*=c*c
    return .5*(1+p/q)

def strip_bound(rows,col,knots,probes):
    # Integers are downward-rounded strip integrals in units 1e-10.
    tail=rows[-1][col]
    values={rows[-1][0]:tail}
    assert rows[-1][col+2]==0
    floor=tail
    for row in rows[-2::-1]:
        full,lower=row[col],row[col+2]
        assert lower<=min(0,full)
        floor=min(floor,tail+lower)
        tail+=full
        values[row[0]]=tail
    for r,v in zip(knots,probes):
        p=values[round((r-1.5)*16384)]/SCALE
        assert -2.e-8<=v-p<=len(rows)/SCALE+2.e-8
    return floor/SCALE,min(values.values())/SCALE,max(values.values())/SCALE,values

def nested(models):
    # Removing additional nuisance columns lowers every squared projected
    # norm. Check the full Gram difference, including the data column.
    # The sampled 21-column differences here have strictly positive pivots.
    for parent,child in (('main','timing'),('main','extra'),
                         ('timing','combined'),('extra','combined')):
        P,C=models[parent]['gram'],models[child]['gram']
        A=[[p-c for p,c in zip(r,s)] for r,s in zip(P,C)]
        for k in range(21):
            pivot=A[k][k]
            assert pivot>0., 'nested model projection violates Gram order'
            for i in range(k+1,21):
                z=A[i][k]/pivot
                for j in range(k+1,21):
                    A[i][j]-=z*A[k][j]


def volume_check(rows,col,values,G,b,norm):
    # (5) averages a thin response uniformly in radius cubed. Integrate
    # BOTH strip envelopes (6) in that variable and compare each of the
    # 16 forward bin responses. Radii are (index+24576)/16384.
    # Each rounded T has absolute error below one integer unit.
    lo=[0]*16
    hi=[0]*16
    widths=[0]*16
    for j,(left,right) in enumerate(zip(rows,rows[1:])):
        x,y=left[0],right[0]
        k=x//2048
        assert y<=(k+1)*2048
        w=(y+24576)**3-(x+24576)**3
        widths[k]+=w
        lo[k]+=w*(values[y]+left[col+2])
        hi[k]+=w*(values[x]-left[col+2]+len(rows)-j)
    for k,volume in enumerate(widths):
        val=norm**2*fsum(w*G[i][k+1] for i,w in b.items())
        assert lo[k]/(SCALE*volume)-2.e-7<=val<=hi[k]/(SCALE*volume)+2.e-7, (
            'volume column inconsistent with thin-shell strip envelopes'
        )


def model(name,item,rows,index,unit,knots):
    G=item['gram']
    nu=item['nu']
    assert len(G)==21
    assert student_cdf(1.64485,nu)<.95<student_cdf(1.64486,nu)
    d=G[0][1:]
    beta=solve([row[1:] for row in G[1:]],d)
    s=sqrt((G[0][0]-dot(d,beta))/nu)
    assert 1.09<s<1.12
    print(name,'nu',nu,'s',round(s,8),'solar error','%.3g'%item['solar_check'])
    outputs=[]
    for k,ix in enumerate((list(range(1,17)),[17,18,19,20])):
        score,norm,b,probes=nearest(G,ix)
        floor,vmin,vmax,vals=strip_bound(rows,1+4*index+k,knots,probes)
        if k:
            assert vmin+len(rows)/SCALE+2.e-7>=COMMON, 'one partition value refutes the claimed shell floor'
            assert floor>=COMMON and vmin<=1., 'thin-shell response below promised floor'
            den=COMMON
        else:
            assert .734<floor<.744 and vmin<.745
            den=int(floor*10000)/10000
        volume_check(rows,1+4*index+k,vals,G,b,norm)
        sigma=s*norm
        ceiling=max(0.,(score+1.64486*sigma)/den)
        # Invert the mass formula independently. For these ten data
        # fits the maximum with zero is inactive. Check both the nominal
        # coverage and the stated precision of the rounded-up cutoff.
        cdf=student_cdf((den*ceiling-score)/sigma,nu)
        assert .95<cdf<.950001, 'reported limit fails Student quantile inversion'
        cl=item['diagnostics'][k]
        tw=sqrt(cl['object']**2+cl['week']**2-cl['intersection']**2)
        assert abs(tw-cl['two_way'])<1.e-10
        motion=sum(abs(x) for x in cl['motion'])
        assert len(cl['motion'])==55
        if name in ('timing','combined'):assert motion<1.e-7
        print('   contacts',[(j,round(p,7)) for j,p in sorted(b.items())])
        print('   %.7f +/- %.7f, two-way %.7f, strip floor %.8f, upper %.6f x10^21 kg'%(
            score,sigma,tw,floor,unit*ceiling))
        outputs.append(dict(floor=floor,norm=norm,sigma=sigma,score=score,upper=unit*ceiling,
                            probes=probes,s=s,motion=motion,values=vals))
    return outputs

def coverage(nu,shift,cut,N):
    # z = sqrt(2) (chi_nu - sqrt(nu)). Constants cancel by normalization.
    p,q=[],[]
    for j in range(N+1):
        z=-12.+24.*j/N
        r=z/sqrt(2*nu)
        w=(1 if j in (0,N) else 2 if j%2==0 else 4)
        v=w*exp((nu-1)*log1p(r)-nu*r-z*z/4)
        q.append(v)
        p.append(v*NormalDist().cdf(cut*(1+r)-shift))
    return fsum(p)/fsum(q)

def main():
    data=json.loads((ROOT/'gravity.json').read_text())
    names=list(data['models'])
    assert names==['main','timing','extra','combined','half']
    with (ROOT/'strips.csv').open() as file:
        reader=csv.reader(file)
        labels=next(reader)
        rows=[list(map(int,row)) for row in reader]
    assert labels==['index']+[n+'_'+k for n in names for k in ('bins','atoms','bins_lower','atoms_lower')]
    assert rows[0][0]==0 and rows[-1][0]==32768
    assert all(a[0]<b[0] for a,b in zip(rows,rows[1:]))
    assert len(rows)==6999 and all(len(x)==len(labels) for x in rows)
    unit=data['unit_kg']/1.e21
    assert 1.98840<unit<1.98842
    knots=data['knots']
    nested(data['models'])
    out={n:model(n,data['models'][n],rows,k,unit,knots) for k,n in enumerate(names)}
    base,atoms=out['main']
    assert 2.96<atoms['upper']<2.98
    assert 4.52<base['upper']<4.54
    assert 3.56<out['timing'][1]['upper']<3.59
    assert 4.67<out['extra'][1]['upper']<4.71
    assert 5.21<out['combined'][1]['upper']<5.26
    assert .13<atoms['motion']<.14
    for i in range(2):
        for field in ('sigma','upper','score','floor'):
            assert abs(out['half'][i][field]-out['main'][i][field])<.001
    # Independent integrations on the same nominal sample. Agreement
    # is a numerical sensitivity test and does not certify the envelopes.
    for i in range(2):
        coarse=out['main'][i]['values']
        fine=out['half'][i]['values']
        assert max(abs(coarse[j]-fine[j]) for j in coarse)<2.e-6*SCALE, (
            'half-step thin-shell response differs at a partition radius'
        )
    print('Base worst signed timing sensitivity per ms',round(atoms['motion'],6))
    x=4.43/unit
    z=NormalDist().inv_cdf(.95)
    raw_coverage=NormalDist().cdf(z-(1-base['probes'][0])*x/base['sigma'])
    assert .84<raw_coverage<.86
    print('Known-scale coverage at inner endpoint, unadjusted 16 bins',round(raw_coverage,5))
    shift=(1-base['probes'][0])*x/base['sigma']
    nu=data['models']['main']['nu']
    c1=coverage(nu,shift,1.64486,512)
    c2=coverage(nu,shift,1.64486,1024)
    assert abs(c1-c2)<1.e-10 and .85268<c2<.85271
    print('Studentized coverage at inner endpoint',round(c2,7))
    robust=max(0.,(atoms['score']+2*1.64486*atoms['sigma'])*unit/COMMON)
    assert 6.86<robust<6.89
    print('Ratio-two bound in 1e21 kg',round(robust,6))
    dense=data['dense']
    assert abs(dense['norm'][0]-base['norm'])<1.e-8
    assert abs(dense['lower'][0]-base['floor'])<1.e-6
    for m,L,c,d,v in zip((16,32,64,128,256),dense['norm'],dense['lower'],dense['minimum'],dense['panels']):
        assert 0<c<=d<1. and d<=min(v)+1.e-8
        assert L/c>=atoms['norm']-1.e-7
        cov=NormalDist().cdf(z-(1-d)*x/(L*base['s']))
        print('Dense',m,'worst probe %.8f, adjusted length %.7f, nominal coverage %.5f'%(d,L/c,cov))
    print('Four atoms, adjusted length %.7f'%(atoms['norm']/COMMON))
    print('Base response samples at 0.125 au spacing, bins then atoms')
    for a in (base,atoms):
        print(' '.join('%.4f'%(a['values'][i]/SCALE) for i in range(0,32769,2048)))

if __name__=='__main__':
    main()
