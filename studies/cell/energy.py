# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Nearest shape and dipole-image gap measured relative to a triangular array of equal area."""
import numpy as np
from scipy.special import kv,zeta
import csv
from math import pi,sqrt
H=sqrt(3)/2
def E(x,y):
 # Unit-area Epstein sum at s=3/2. 12 Fourier terms are sufficient for y>=sqrt(3)/2.
 assert np.min(y)>H-1e-10
 ans=2*zeta(3)*y**1.5 +4*zeta(2)/np.sqrt(y)
 for k in range(1,13):
  s=sum(1/(j*j) for j in range(1,k+1) if k%j==0)
  ans+=16*pi*np.sqrt(y)*k*s*kv(1,2*pi*k*y)*np.cos(2*pi*k*x)
 return ans
def distance(x,y):
 return 2*np.arcsinh(np.hypot(.5-abs(x),y-H)/(2*np.sqrt(y*H)))
def report():
 d=np.genfromtxt('cells.csv',delimiter=',',names=True)
 E0=E(.5,H)
 print('Etri',E0)
 ref=6*H**1.5*zeta(1.5)*(zeta(1.5,1/3)-zeta(1.5,2/3))/3**1.5
 assert abs(E0-ref)<2e-13
 columns=[];statistics=[]
 for key in ['one','band']:
  x=d[key+'_x'];y=d[key+'_y']
  r=distance(x,y)
  assert np.max(abs(x))<=.5 and np.min(x*x+y*y)>1-1e-10
  e=E(x,y)/E0-1
  gap=1-np.sqrt(H/y)
  assert min(gap)>-1e-10 and min(e)>-1e-12
  assert np.max(gap-(1-np.exp(-r/2)))<1e-12
  statistics.extend((r,gap,e))
  columns.extend((key+'_distance',key+'_spacing_deficit',key+'_image_excess'))
 assert max(statistics[3]-statistics[0])<1e-10
 rng=np.random.default_rng(304702)
 ix=np.where(d['id']>=0)[0][:4096]
 resamples=rng.integers(0,len(ix),size=(600,len(ix)))
 with open('summary.csv','w') as f,open('controls.csv','w') as g:
  w=csv.writer(f);v=csv.writer(g)
  w.writerow(['P','largest_prime','primes','cells','parents']+['median_'+q for q in columns]+['p90_band_distance','p90_band_excess','energy_better_fraction','ratio_medians','boot_lo','boot_hi','median_paired_ratio','median_area_fraction'])
  v.writerow(['P','case','base','one_p','band_p']+columns)
  for p in sorted(set(d['budget'])):
   pick=(d['budget']==p)&(d['id']>=0)
   rows=d[pick]
   a,b,c,e,h,k=[u[pick] for u in statistics]
   med=[np.median(t) for t in [a,b,c,e,h,k]]
   bs=np.median(c[resamples],axis=1)/np.median(k[resamples],axis=1)
   ci=np.quantile(bs,[.025,.975])
   head=[int(p),int(rows['one_p'][0]),int(rows['prime_count'][0]),int(rows['cells'][0]),len(a)]
   row=head+med+[np.quantile(e,.9),np.quantile(k,.9),(k<c-1e-13).mean(),med[2]/med[5],*ci,np.median(c/k),np.median(rows['band_p']/rows['one_p'])]
   print(*head,'med d',f'{med[0]:.6g} {med[3]:.6g}','gap',f'{med[2]:.6g} {med[5]:.6g}', 'improvement',round(row[-5],3),[round(float(x),2) for x in ci],round(float(row[-6]),3))
   w.writerow(row)
   for j in np.where((d['budget']==p)&(d['id']<0))[0]:
    v.writerow([int(p),int(d['id'][j]),str(complex(d['x'][j],d['y'][j])),int(d['one_p'][j]),int(d['band_p'][j])]+[t[j] for t in statistics])
 vals=(d['id']>=0)&(d['budget']==6400)
 print('asymptotic coefficient, median',np.median(statistics[5][vals]/statistics[3][vals]**2))
if __name__=='__main__':report()
