"""All summary statistics and the USp(6) moments. No random samples."""
import csv,math
from itertools import permutations,combinations
from fractions import Fraction as F
from collections import Counter
from statistics import mean,correlation
def theory(K):
 # Integral of each even power for the semicircle probability law is a Catalan number.
 def single(a):
  return math.comb(a,a//2)//(a//2+1) if a%2==0 else 0
 ans=[F(0)]*(K+1)
 for v in permutations(range(3)):
  h=[F((-1)**sum(v[i]>v[j] for i,j in combinations(range(3),2)))]
  for i,j in enumerate(v):
   z=[F(single(k+i+j),math.factorial(k)) for k in range(K+1)]
   h=[sum(h[l]*z[k-l] for l in range(min(k+1,len(h))))for k in range(K+1)]
  ans=[a+b for a,b in zip(ans,h)]
 ans=[x*math.factorial(k) for k,x in enumerate(ans)]
 assert all(t.denominator==1 for t in ans)
 return list(map(int,ans))
def sign(x):return '+' if x>0 else '-'
def report():
 with open('survey.csv')as f:
  h=csv.reader(f);titles=next(h)[1:]
  data=[list(map(int,r)) for r in h]
 assert len(data)==78461
 for full in [False,True]:
  W=[[v+int(full)for v in r[1:]] for r in data]
  assert all(max(map(abs,w))<=r[0]//2 and all((w[i]-w[5-i])%2==0 for i in range(3))for r,w in zip(data,W))
  pattern=Counter(''.join(map(sign,w)) for w in W if all(w))
  n=sum(pattern.values())
  print('including trivial paths',full,'eligible',len(W),'all nonzero',n,'zero rows',len(W)-n,'range',min(pattern.values()),max(pattern.values()),min(pattern.values())/n,max(pattern.values())/n)
  if not full:
   assert len(pattern)==64
   with open('signs.csv','w')as f:
    w=csv.writer(f);w.writerow(['signs_in_survey_order','count','fraction_of_all','fraction_of_no_zeros'])
    for a,c in sorted(pattern.items()):w.writerow([a,c,c/len(W),c/n])
 moments=theory(10)
 print('theory',moments)
 assert moments[:9]==[1,0,1,0,3,0,15,0,104]
 # A strict sign needs six nonzero values. A moment uses all rows.
 for selected,count,expected in [(data,78461,103.89770226760751),([z for z in data if all(z[1:])],78068,104.08816395732255)]:
  pooled=mean(sum(v**8 for v in z[1:])/(6*z[0]**4) for z in selected)
  assert len(selected)==count and abs(pooled-expected)<1e-11
  print("rows and eighth moment",count,pooled)
 X=[[v/math.sqrt(z[0])for v in z[1:]]for z in data]
 with open('moments.csv','w')as f:
  w=csv.writer(f);w.writerow(['order','predicted','pooled',*titles])
  for k in range(1,9):
   obs=[mean(t**k for t in col)for col in zip(*X)]
   w.writerow([k,moments[k],mean(obs),*obs]);print(k,mean(obs))
 with open('pairs.csv','w')as f:
  w=csv.writer(f);w.writerow(['a','b','corr','pairs_nonzero','matching_sign_fraction','matching_parity_fraction'])
  for i,j in combinations(range(6),2):
   c=correlation([t[i]for t in X],[t[j]for t in X])
   valid=[t for t in data if t[i+1]*t[j+1]]
   pair=mean(t[i+1]*t[j+1]>0 for t in valid)
   odd=mean((t[i+1]-t[j+1])%2==0 for t in data)
   w.writerow([titles[i],titles[j],c,len(valid),pair,odd])
   if i+j==5:print(titles[i],titles[j],len(valid),c,pair,odd)
if __name__=='__main__':report()
