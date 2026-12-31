"""Exact moments and certified blind Bayes scores. Python 3.10+, no packages."""
from fractions import Fraction as F
from math import comb,factorial as fac,isqrt
from functools import cache
from csv import writer
def rising(a,n):
 r=F(1)
 for k in range(n):r*=a+k
 return r
H=F(1,2)
# P=prod_i (1 - u*l_i - v*(1-2*l_i^2)), for sum l_i=0, sum l_i^2=1, t=sum l_i^3
# Each tuple is (u degree, v degree, t degree, coefficient).
P=[(0,1,0,-1),(2,0,0,-H),(1,1,1,2),(3,0,1,-F(1,3)),(2,1,0,H),(1,2,1,-F(4,3)),(0,3,2,F(8,9))]
@cache
def coef(i,j):
 # coefficient of u^i v^j in P^(-1/2), a polynomial in t
 if i+j==0:return {0:F(1)}
 d=i+j
 result={}
 for a,b,r,w in P:
  if i>=a and j>=b:
   scale=-w*F(2*d-a-b,2*d)
   for h,v in coef(i-a,j-b).items():
    result[h+r]=result.get(h+r,0)+scale*v
 return {k:x for k,x in result.items() if x}
@cache
def moments(k):
 # normalized Haar average of the k-th power of squared diagonal length.
 # Return coefficients in powers of the squared shape statistic.
 A=[F(0) for i in range(k//3+1)]
 for j in range(k+1):
  i=2*(k-j)
  w=sum(comb(k-j,h)*F(3,2)**(k-j-h)*H**h*F(comb(2*(h+j),h+j),4**(h+j)) for h in range(k-j+1))
  q=w*comb(k,j)*F(fac(i)*fac(j),1)/rising(F(3,2),i+j)
  q*=rising(F(5,2),k)/fac(k)
  for r,v in coef(i,j).items():
   assert r%2==0
   A[r//2]+=q*v/(6**(r//2))
 assert sum(a/(2*j+1) for j,a in enumerate(A))==1
 return tuple(A)
def shell(n):
 count=0;four=0
 for x in range(-isqrt(n),isqrt(n)+1):
  m=n-x*x
  for y in range(-isqrt(m),isqrt(m)+1):
   q=m-y*y
   if isqrt(q)**2==q:
    r=1+int(q!=0)
    count+=r;four+=r*x**4
 if not count:return 0,None
 m=F(four,n*n*count)
 return count,3*(5*m-1)/(9*m-1) if 9*m!=1 else None
def score(c,K):
 assert -1<c<1 and c!=0
 a=[F(0)]*(1+K//3)
 for k in range(K+1):
  for i,v in enumerate(moments(k)):
   a[i]+=(1-c)*c**k*v
 a[0]-=1
 assert abs(a[1])>sum(j*abs(a[j]) for j in range(2,len(a)))
 def val(x):return sum(y*x**(2*j) for j,y in enumerate(a))
 def inte(x):return sum(y*x**(2*j+1)/(2*j+1) for j,y in enumerate(a))
 assert val(0)*val(1)<0
 lo,hi=F(0),F(1)
 for i in range(60):
  mid=(lo+hi)/2
  if val(mid)*a[0]>0:lo=mid
  else:hi=mid
 # Triangle inequality in L1. Each normalized moment is nonnegative with unit integral.
 tail=(1-c)*abs(c)**(K+1)/(1-abs(c))
 abs_integral=abs(inte(lo))+abs(inte(1)-inte(hi))
 low=H+(abs_integral-tail)/4
 high=H+(abs_integral+(hi-lo)*sum(map(abs,a))+tail)/4
 return low,high,lo,hi
def aligned(c):
 r=1-float(c)
 h=(1-r**.4)/(1-r)
 q=r*h/(1-h+r*h)
 return .5+.5*abs((1-q)**1.5-(1-h)**1.5)
def decimal(x,n,up=False):
 q=x*10**n
 z=q.numerator//q.denominator+int(up)
 return f'{z//10**n}.{z%10**n:0{n}d}'
if __name__=='__main__':
 assert __debug__
 assert [moments(i) for i in range(3)]==[(F(1),)]*3
 assert moments(3)==(F(141,143),F(6,143))
 print('third moment',moments(3))
 with open('moments.csv','w') as f:
  w=writer(f);w.writerow(['k','coefficients in ascending powers of shape squared'])
  for k in range(33):w.writerow([k,*map(str,moments(k))])
 with open('accuracy.csv','w') as f:
  w=writer(f);w.writerow(['shell','N','contrast','aligned','blind_lo','blind_hi','truncated_crossing'])
  for n in [5,11,13,17,21,41,101,1001]:
   N,c=shell(n); low,high,lo,hi=score(c,32)
   assert high-low<F(1,10**11)
   row=[n,N,str(c),'%.12f'%aligned(c),decimal(low,13),decimal(high,13,True),round(float(lo),10)]
   print(*row,flush=True);w.writerow(row)
 with open('series.csv','w') as f:
  w=writer(f);w.writerow(['contrast','aligned','blind_lo','blind_hi','blind_excess_over_abs_c_cubed'])
  for sign in [-1,1]:
   for j in [2,3,4,5,6,7,8,9,10,15]:
    c=F(sign,2**j)
    low,high,lo,hi=score(c,32)
    w.writerow([str(c),aligned(c),decimal(low,20),decimal(high,20,True),float((low-H)/abs(c)**3)])
 print('tests passed')
