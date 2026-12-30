# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Independent local Euler factors from resultants. Also compare actual paths."""
import csv,ast
from math import isqrt,comb
from itertools import product
from flint import nmod_poly, fmpz_poly

def primes(X):
 mark=bytearray([1])*(X+1)
 for k in range(2,X+1):
  if mark[k]:
   yield k
   mark[k*k::k]=bytes(len(range(k*k,X+1,k)))

def counts(p,a):
 # Count every path exactly as a Python integer by circular dynamic programming.
 m=(p-1)//2;v=[1]+[0]*(2*m-1)
 for k in range(m):
  v=[x+y+z for x,y,z in zip(v,v[-a:]+v[:-a],v[-7:]+v[:-7])]
 assert sum(v)==3**m
 return v[0]-1,v[m]-1
def multinom(p,a):
 # Count moves by type. Target position b*m, 0<=b<=7.
 m=p//2;num=[1]
 for j in range(1,m+1):num.append(num[-1]*j%p)
 inv=[0]*m+[pow(num[m],-1,p)]
 for j in range(m,0,-1):inv[j-1]=j*inv[j]%p
 hist=[0]*8
 for b in range(8):
  for s in range(max(0,((b-a)*m+6-a)//(7-a)),min(m,b*m//7)+1):
   q,r=divmod(b*m-7*s,a)
   if r:continue
   assert q>=0 and m-q-s>=0
   hist[b]+=num[m]*inv[q]*inv[s]*inv[m-q-s]
 return ((sum(hist[::2])-1+m)%p-m,(sum(hist[1::2])-1+m)%p-m)
def charpoly(p,a):
 # Euler product: sum Legendre(resultant(g,f)) over all monic g of each degree.
 f=nmod_poly([int(i in (0,7,a)) for i in range(8)],p)
 sq={i*i%p for i in range(p)}
 vals=[0 if i==0 else 1 if i in sq else -1 for i in range(p)]
 S=[]
 for k in (1,2,3):
  S.append(sum(vals[int(nmod_poly([*c,1],p).resultant(f))] for c in product(range(p),repeat=k)))
 return [p**3,S[0]*p*p,S[1]*p,S[2],S[1],S[0],1]
def local():
 # Validate the collision, all supplied good point counts and all witnesses.
 disc={};witnesses=[19,23,29,17,7,19]
 for a,bad in enumerate([11,17,5,5,17,11],1):
  coeff=[int(i in (0,7,a)) for i in range(8)]
  f=fmpz_poly(coeff)
  disc[a]=-int(f.resultant(f.derivative()))
  assert disc[a]%bad==0 and disc[a]%(bad*bad)
  h=nmod_poly(coeff,bad);assert h.gcd(h.derivative()).degree()==1
 data={}
 for line in csv.DictReader(open('small.csv')):
  p=int(line['p']);a=int(line['jump'])
  g=charpoly(p,a)
  assert g==ast.literal_eval(line['charpoly_ascending']),(p,a,g,line)
  data[a,p]=g
 assert set(data)=={(a,p)for a in range(1,7)for p in primes(31)if p>2 and disc[a]%p}
 for a,p in enumerate(witnesses,1):
  g=data[a,p];assert g[5]!=0
  ip=nmod_poly(g,131)
  assert ip.factor()[1]==[(ip,1)]
 assert len({(abs(data[a,19][5]),abs(data[a,31][5]))for a in range(1,7)})==6
 print('verified',len(data),'local factors via resultants; six irreducibility tests; all pairs distinguished')
 return disc
if __name__=='__main__':
 disc=local()
 D={int(r[0]):list(map(int,r[1:]))for r in list(csv.reader(open('survey.csv')))[1:]}
 assert list(D)==[p for p in primes(1000000) if p>144 and all(k%p for k in disc.values())]
 cnt=0;k=0;eg=0
 for p,t in D.items():
  assert len(t)==6 and max(map(abs,t))**2<=36*p and all((i-j)%2==0 for i,j in zip(t,t[::-1]))
  if p<=10007 or p in [10009,15991,31231,55663,99991,199999,250007,499979,750019,999983]:
   for a in [1,2,3]:
    r=multinom(p,a);assert r==(t[a-1],t[-a]),(p,a,r,t)
    cnt+=2
    if p<=501:
     c=counts(p,a)
     assert tuple((x+p//2)%p-p//2 for x in c)==r
     k+=2
     if p==149 and a==1:print('worked example p=149',c,r)
 print('direct count checks',cnt,'of which',k,'also checked by integer dynamic programming')
