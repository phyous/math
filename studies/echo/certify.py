# /// script
# dependencies=["python-flint"]
# ///
"""Analytic bounds using real and complex balls. No large dense matrix needed."""
import csv
from flint import arb,acb,ctx
ctx.prec=160
pi=arb.pi()
y0=(arb(66050)/66049).sqrt()
w0=acb(1,1)/arb(2).sqrt()
def jet(w):
 # Return f, angular derivative and angular second derivative at w,
 # initially keeping n=1 through 7. Only coefficients 1 and -1 are nonzero here.
 z=acb(0,1)*y0*(1+w)/(1-w); dz=-2*y0*w/(1-w)**2;ddz=acb(0,-2)*y0*w*(1+w)/(1-w)**3
 x,y=z.real,z.imag
 F=Fx=Fy=Fxx=Fxy=Fyy=arb(0)
 for j,a in [(1,1),(2,-1)]:
  k=2*pi*j
  K=(k*y).bessel_k(0);L=(k*y).bessel_k(1)
  s,c=(k*x).sin(),(k*x).cos()
  g=a*y.sqrt()*K
  h=g/(2*y)-a*y.sqrt()*k*L
  F+=c*g
  Fx-=k*s*g
  Fy+=c*h
  Fxx-=k*k*c*g
  Fxy-=k*s*h
  Fyy+=(k*k-1/(4*y*y))*c*g
 return [F,Fx*dz.real+Fy*dz.imag,
  Fxx*dz.real**2+2*Fxy*dz.real*dz.imag+Fyy*dz.imag**2+Fx*ddz.real+Fy*ddz.imag]
def gap(r):
 a,b=jet(w0*r),jet(-w0*r)
 return [(x-y)/2 for x,y in zip(a,b)]
def tail(t,m,d):
 # sum n^m exp(-n t), n >= 8; use a geometric majorant
 r=(-arb(t)).exp()
 return d*8**m*r**8/(1-r*(arb(9)/8)**m)
def go():
 # The group of ideal classes and the twist fix a2=-1 and make 3,5,7 inert.
 assert all(pow(257,(q-1)//2,q)==q-1 for q in [3,5,7])
 assert pow(2,64,257)==1 and 15**2-257==-32 and 16**2-257==-1
 assert 2*(16+arb(257).sqrt()).sqrt()*arb(2).sqrt()/arb(257).sqrt()<1 
 base=jet(acb(0))[0]
 assert arb('0.000915')<base-tail(6,1,2)<arb('0.000916')-2*tail(6,1,2)
 rho=arb(1)/20
 assert 2*pi*(1-rho)/(1+rho)>arb('5.6')
 err=tail('5.6',3,1000)
 assert err<arb('2e-14')
 L,D,H=gap(rho)
 for v in (base,L,D,H,err):print(v.str(18))
 assert L+err<arb('-0.00039') and L-err>arb('-0.000391')
 assert abs(D)+err<arb('0.00045') and abs(H)+err<arb('0.002')
 # For |complex angular increment| <= 1/2 bound the complex coordinates
 # separately by bounding z and its reflected analytic function.
 R=rho*(arb(1)/2).exp()
 d=2*y0*R/(1-R)
 x=2*pi*(y0-2*d)
 assert x>arb('3.9')
 A=(y0+d).sqrt()*(pi/(2*x)).sqrt()*(-x).exp()/(1-(-x).exp())**2
 assert A<arb('0.016')
 rows=list(csv.DictReader(open('angles.csv')))
 assert len(rows)==10
 norm=sum((arb(abs(int(r['cosine_numerator'])))/int(r['prime'])).asin() for r in rows)
 print('delta sum',norm.str(16),'analytic maximum <=',A.str(12))
 delta=arb('.0143')
 assert norm<delta
 u=delta*2
 ratio=(arb('.00045')*delta+arb('.001')*delta**2+arb('.016')*u**3/(1-u))/arb('.00039')
 print('relative perturbation <=',ratio.str(12),'condition <=',((1+ratio)/(1-ratio)).str(12))
 assert ratio<arb('.0181') and (1+ratio)/(1-ratio)<arb('1.037')
 axis=(jet(acb('.05'))[0]-jet(acb('-.05'))[0])/2
 assert abs(axis)-err>arb('.00059') and arb('.016')*u/(1-u)<arb('.00048')
 # locations opposite in the disk are separated by four times atanh(rho).
 assert 4*rho.atanh() < 2*(1/(2*y0)).asinh()
 # A larger displacement can have a zero of the constant column
 assert 2*pi*(arb(74)/126)>arb('3.6') and tail('3.6',1,2)<arb('1e-10')
 left,right=gap(arb('.25'))[0],gap(arb('.26'))[0]
 assert left<arb('-1e-5') and right>arb('1e-5')
 print('zero bracket',left.str(8),right.str(8))
if __name__=='__main__':go()
