# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Turn tail estimates into conservative finite-horizon bounds."""
import csv
from fractions import Fraction as F
from certify import L,weights,sample
from flint import arb
def closed(W,X,i):
    return [F(v,L*(8*X)**2) for v in sample(W,X,8,i)]
def scale(p,clock):
    if clock!='2p':return p
    # The two mixed definitions have coefficients in ratio pi/2.
    return (p[0]*F(3141592653,2*10**9),p[1]*F(3141592654,2*10**9))
assert arb(3141592653)/10**9 < arb.pi() < arb(3141592654)/10**9
def run():
    rows=[]
    for X in [64,100,1024]:
        for tag,j in [('1',1),('2p',2),('2pp',2),('3',3)]:
            W=weights(X,j)
            A=scale(closed(W,X,0),tag)
            B=scale(closed(W,X,3),tag)
            for factor in [500,1000,2000,2500,5000]:
                T=X*factor
                e=F(12,factor)
                add=F(180,T)
                loose=(1+e)/(1-e)
                lo=1-(loose*B[1]+add)*loose/A[0]
                hi=1-B[0]/(loose*(loose*A[1]+add))
                if X==64 and factor>=2500:assert lo>F(1,10)
                rows.append([X,tag,T,float(lo),float(hi),str(lo),str(hi)])
                if X==64 and factor in [2000,2500]:print(X,tag,T,float(lo),float(hi))
    with open('bounds.csv','w') as f:
        w=csv.writer(f);w.writerow(['X','j','T','relative_cut_lo','relative_cut_hi','exact_lo','exact_hi']);w.writerows(rows)
if __name__=='__main__':run()
