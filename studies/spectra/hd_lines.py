"""Compare a later HD line list. The pinned source and column units are in the paper."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations as comb
import csv
l = {}
with Path(__file__).with_name("labels.csv").open() as f:
    for label,wave,k in list(csv.reader(f))[1:]:
        l[label]=F(wave),F(k)*F("299.792458")
assert len(l)==28
S=F('7.42919')
def solve(names,tilt=F('0.2'),E=F(1)):
    sec=[]
    for a,b in comb(names,2):
        x,k=l[a]
        y,g=l[b]
        sec.append(((k-g)/(x-y), S/5+4*E/abs(x-y), a+'-'+b))
    if tilt is not None:sec.append((F(0),tilt*S,'cap'))
    # Exact feasibility at radius R is intersection of the slope intervals.
    best,A,B=min(((h+j)/abs(u-v),a,b) for (u,h,a),(v,j,b) in comb(sec,2) if u!=v)
    def slack(r):
        return min(u*r+h for u,h,_ in sec)-max(u*r-h for u,h,_ in sec)
    assert slack(best)==0 and slack(best*F(100001,100000))<0
    return float(best),A,B
L=['L'+str(i) for i in range(10)]
for lines in (L+['W0'],L,L[1:-1]+['W0'],L[1:-1]+['W0','W1'],list(l),[k for k in l if k!='W0'],[k for k in l if k.startswith('L')]):
    print(lines[:1],len(lines),lines[-2:], 'cap',solve(lines),'no cap',solve(lines,None))
assert solve(l)[0]==solve([t for t in l if t!="W0"])[0]
assert abs(solve(l)[0]-.65119)<5e-6
assert abs(solve(L+["W0"])[0]-.98270)<5e-6
assert abs(solve(L)[0]-23.64590)<5e-6
print('PASS')
