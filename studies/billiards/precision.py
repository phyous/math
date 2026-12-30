"""Guaranteed tolerances for the 22 combined observations. Only uses rational comparisons."""
from fractions import Fraction as F
import csv,math
assert __debug__
def main():
    lower={int(r['N']):F(r['Q_T_lower']) for r in csv.DictReader(open('moments.csv'))}
    bounds={int(r['N']):F(r['Q_T_upper']) for r in csv.DictReader(open('moments.csv'))}
    worst=F(1);worst_abs=F(1)
    with open('tolerances.csv','w') as f:
        w=csv.writer(f);w.writerow(['N','absolute_per_probability','relative_per_probability','guaranteed_margin'])
        for r in csv.DictReader(open('signs.csv')):
            if r['series']!='difference':continue
            n=int(r['N'])
            margin=min(abs(F(r['low'])),abs(F(r['high'])))
            assert F(r['low'])*F(r['high'])>0
            root=F(math.isqrt(n*10**40)+1,10**20)
            assert root**2>n
            relbound=sum(abs(k)*bounds[i*n] for k,i in [(1,1),(12,2),(48,4),(64,8)])
            a=margin/(F(22,7)**2/2*n*n*root*729)
            b=margin/(n*root*relbound)
            worst_abs=min(worst_abs,a);worst=min(worst,b)
            down=lambda x:(x*10**26).__floor__()
            show=lambda y:'0.'+str(down(y)).zfill(26)
            if n==249008:
                maxmargin=max(abs(F(r['low'])),abs(F(r['high'])))
                low_sum=lower[n]+12*lower[2*n]+48*lower[4*n]+64*lower[8*n]
                assert n*(root-F(1,10**20))*low_sum*F(3,10**11)>maxmargin
                print('At N=249008 opposite errors of relative size 3e-11 can reverse the sign.')
            w.writerow([n,show(a),show(b),show(margin)])
    print('common sufficient thresholds rounded down',show(worst_abs),show(worst))
if __name__=='__main__': main()
