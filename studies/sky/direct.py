# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Toy Sachs-Wolfe weighting. All shells allowed. Evaluate with a convergent tail estimate."""
from scipy.special import spherical_jn
import numpy as np
from math import sqrt,pi
import csv
R=300
M=R**2
m=np.arange(M+1)
t=np.zeros(M+1)
a=np.arange(R+1)
t[a*a]=2;t[0]=1
from scipy.signal import fftconvolve
r2=np.rint(fftconvolve(t,t)[:M+1])
N=np.rint(fftconvolve(r2,t)[:M+1])
A=np.rint(fftconvolve(r2,t*m**2)[:M+1])
H=A[1:]/m[1:]**2
D=(9*H-N[1:])*1.25
O=(N[1:]-3*H)*2.5
assert D.min()>-1e-7 and O.min()>-1e-7
def eval(ratio):
 q=pi/ratio
 f=spherical_jn(2,q*np.sqrt(m[1:]))**2/m[1:]**1.5
 d,o=float(np.sum(f*D)),float(np.sum(f*O))
 h=sqrt(3)/2
 tail=((1+3/(q*R)+3/(q*R)**2)/q)**2*(1+h/R)**5*2*pi/(R-h)**2
 c=1-o/d; lo=1-(o+(5/3)*tail)/d;hi=1-o/(d+2.5*tail)
 return c,lo,hi
with open('direct.csv','w') as out:
 w=csv.writer(out)
 w.writerow(['side_over_diameter','truncated_c','tail_lo','tail_hi','image_c'])
 for row in csv.DictReader(open('broad.csv')):
  r=float(row['cube_side_over_diameter'])
  c,a,b=eval(r);h=float(row['contrast_lo'])
  assert a<h<b and abs(c-h)<.001
  w.writerow([r,c,a,b,h])
print('independent Fourier check passed')
