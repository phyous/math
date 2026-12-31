"""Adversarial alternatives to an absolute tolerance. Standard library only."""
from fractions import Fraction as Q
import csv
assert __debug__
def m(y,j=1): return y**j/(1-y**j)
def pair(a,b): return Q('.02131668213471375')+Q('.6528425691431696')*(a-4*b)
def main():
    y=Q(99,100)
    guess=pair(m(y)*Q(999,1000),m(y,4)*Q(1001,1000))
    print('Opposite calibration shifts at y=.99:',float(guess),'click loss',float(y-guess))
    assert y-guess>Q(1,8)
    with open('calibration.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['relative','hot_mass','ordinary_y','hot_y','max_relative_shift','lower'])
        for digits in [1,3,6,8,12,16]:
            z=10**digits
            eta=Q(1,z)
            for a in [100,1000,10**6]:
                lam=Q(1,a)
                q=1-lam
                t=1-Q(1,1+a*a*z)
                assert 0<q<t<1
                # Population A emits the hot pulse against dark. In B the dark
                # trials are replaced with q. Reporting A's true means works
                # for both, since each increase is at most eta times A's means.
                bound=(1-lam)*m(q)/(lam*m(t))
                assert bound<eta
                assert all(0<(1-lam)*m(q,j)/(lam*m(t,j))<=bound for j in [1,2,3,4,11,32,100])
                # The proof for infinitely many channels follows by factoring
                # 1 - y**j. See the accompanying note.
                gap=(1-lam)*q/2
                w.writerow([eta,lam,q,t,bound,gap])
                if digits==3:print('Relative noise',float(eta),'mass',float(lam),'forces',float(gap))
                assert gap>(1-2*lam)/2
if __name__=='__main__': main()
