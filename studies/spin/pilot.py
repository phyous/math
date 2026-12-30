from collections import Counter
from math import isqrt
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def screen(limit=4096,Q=[16,8,2,-2,1],X=[16,16,8],Z=[16,-8,2]):
 q=[7*t for t in Q]
 C=[(0,0,0,0)]*4+[(1,0,0,0)]
 for j in range(limit):
  a,b,c,d=(0,0,0,0)
  fac=1
  for k in range(min(j+1,4)):
   u,v,w,x=C[-1-k]
   y,z=(X[k]*fac,Z[k]*fac) if k<len(X) else (0,0)
   h=(j-k)*fac*q[k+1]
   a+=-h*u-y*v-z*w
   b+=-h*v+y*u+z*x
   c+=-h*w+z*u-y*x
   d+=-h*x+y*w-z*v
   fac*=q[0]*(j-k)
  C=C[1:]+[(a,b,c,d)]
  p=j+1
  if p<=7 or not prime(p): continue
  A,B,R,D=a%p,b%p,c%p,d%p
  assert A==0
  det=(B*B+D*D+R*R)%p
  st='full' if det else 'nil' if B or D or R else 'zero'
  yield p,st,B,R,D,det
if __name__=='__main__':
 L=list(screen(10000))
 print(Counter(x[1] for x in L))
 print(L[:12])
 print([r for r in L if r[1]!='full'][:40])
 print(Counter((q%7,t) for q,t,*_ in L))
