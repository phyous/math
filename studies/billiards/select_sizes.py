# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
from flint import arb,acb,ctx
import csv
ctx.prec=225
def select():
    r=next(csv.DictReader(open('residues.csv')))
    assert r['power']=='1' and r['setting']=='3/8'
    R=acb(arb(r['real'],'1e-16'),arb(r['imaginary'],'1e-16'))
    z=acb.zeta_zero(1)
    with open('test_plan.csv','w') as f:
        w=csv.writer(f);w.writerow(['series','k','N','sign','predicted'])
        for name,M in [('difference',R*(acb(2)**z-1)**3),('raw',R)]:
            print(name,'first-pair amplitude',2*abs(M))
            for k in range(1,90):
                x=((k*arb.pi()-M.arg())/z.imag).exp()
                n=int((x+arb(.5)).floor().unique_fmpz())
                if not 2048<=n<=262144:continue
                val=2*(M*(acb(0,z.imag*arb(n).log())).exp()).real
                assert val*(-1)**k>0
                w.writerow([name,k,n,(-1)**k,val.str(12,radius=False)])
if __name__=='__main__':select()
