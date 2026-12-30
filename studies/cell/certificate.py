"""Only integer and rational comparisons are used in this report."""
from fractions import Fraction as F
from math import comb
import csv
from centers import S
def read(path):
 return list(csv.DictReader(open(path)))
def bounds(l):
 return tuple(F(int(l[x+'_ticks']),S*int(l['slabs'])) for x in ('lo','hi'))
def atan_inv(n):
 a=sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(18))
 return a,a+F(1,37*n**37)
a,b=atan_inv(5);c,d=atan_inv(239)
# Machin's formula and alternating bounds.
domainlo=(16*a-4*d-1)/3;domainhi=(16*b-4*c-1)/3
def pct(a,up):
 v=a*10000000/(domainlo if up else domainhi)
 n=v.numerator//v.denominator+int(up)
 return '%d.%05d'%(n//100000,n%100000)
def fullreport():
 base={v['case']:bounds(v) for v in read('bounds.csv')}
 G=read('grid.csv');T=read('refined.csv')
 assert len(base)==61 and len(T)==34
 assert len(set(r['case'] for r in T))==len(T)
 def out(tag,cnt,nsets,subs,lo,hi,second='',narrow=''):
  row=[tag,cnt,nsets,subs,pct(lo,False),pct(hi,True),second,narrow]
  print(*row);w.writerow(row)
 with open('optimal.csv','w') as f:
  w=csv.writer(f);w.writerow(['group','tested','shortlisted','sizes','percent_lo','percent_hi','runner_upper_percent','initial_max_upper_percent'])
  best={1:'432_fine',2:'pair',3:'trio',4:'four',5:'five'}
  assert len(G)==len(T)+10
  for j in range(1,6):
   rows=[r for r in G if int(r['size'])==j]
   ns={r['choices']:F(int(r['upper_boxes']),int(r['grid'])**2) for r in rows}
   assert len(ns)==len(rows)
   assert ns.pop('tested')*2048**2==comb(51,j)
   killed=ns.pop('discarded')
   valid={r['case']:bounds(r) for r in T if len(r['case'].split('-'))==j}
   assert valid.keys()==ns.keys()
   for k in valid:
    iv=list(map(int,k.split('-')))
    assert sorted(set(iv))==iv and iv[0]>=400 and iv[-1]<=450
    assert valid[k][0]<=min(valid[k][1],ns[k])
   winner=max(valid,key=lambda k:valid[k][0])
   other=max([killed]+[b[1] for k,b in valid.items() if k!=winner])
   lo,hi=base[best[j]]
   assert lo<=hi and lo>other and valid[winner][0]>other
   fixed=['432','420-432','420-432-450','420-432-440-450','420-424-432-440-450'][j-1]
   assert fixed==winner and max(valid[winner][0],lo)<=min(valid[winner][1],hi)
   if j==4:assert max(ns.values())<F(9,10)*domainlo
   if j==5:assert lo>F(9,10)*domainhi
   out(j,comb(51,j),len(ns),winner,lo,hi,pct(other,True),pct(max(ns.values()),True))
  for k in ('449_fine','450_fine','primes','all'):
   out(k,1,1,k,*base[k])
 print('optimality gaps and minimum list length verified')
if __name__=='__main__':fullreport()
