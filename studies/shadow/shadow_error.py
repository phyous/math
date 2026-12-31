# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Numerical test of the exponents for fixed weights. mpmath, 134 digits."""
import mpmath as mp
mp.mp.dps=134
def compare(d,L,h):
    if L==0:
        knots=[0]+[h*mp.cos(mp.pi*j/(2*d+1)) for j in range(d,0,-1)]+[h]
    else:
        knots=[L]+[L+h*(1+mp.cos(mp.pi*j/(d+1)))/2 for j in range(d,0,-1)]+[L+h]
    assert all(u<v for u,v in zip(knots,knots[1:]))
    def alt(f):return sum((-1)**(i+1)*(f(b)-f(a)) for i,(a,b) in enumerate(zip(knots,knots[1:])))
    for i in range(d):
        k=(1 if L else 2)*i+1
        assert abs(alt(lambda x:(x-L)**k/k))<mp.mpf('1e-120')
    def gap(alpha):
        def antideriv(y):
            return (2-alpha)*y/5+mp.mpf(2)/5*(y*mp.sqrt(alpha-y*y)+alpha*mp.asin(y/mp.sqrt(alpha)))+y**3/15
        return abs(alt(antideriv))
    return max(gap(mp.mpf(".42")+mp.mpf(".025")*j) for j in range(d+1))
for m in range(1,7):
    for d in (2*m-1,2*m):
        for L in (mp.mpf(0),mp.mpf('.31')):
            h=mp.mpf('.00025')
            x=compare(d,L,h)
            y=compare(d,L,h/2)
            k=(1 if L else 2)*d+1
            exponent=mp.log(x/y,2)
            print(m,d,'away' if L else 'touching',k,float(exponent),mp.nstr(x,6))
            assert abs(k-exponent)<.025
print('PASS')
