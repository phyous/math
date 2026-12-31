"""Exact worst-case ratio for the shear-layer design.
Numerical checks of cardinal signs, removal of the zero node and the
achieving even polynomial. Python 3 standard library only."""
from math import pi, cos, sin, sqrt, log
for n in (1,2,3,7,10,20,50,100,500,5000,50000):
    m=2*n+1
    h=2*pi/m
    def D(x):return (1. if abs(x)<1e-12 else sin(m*x/2)/(m*sin(x/2)))
    sharp=2/m*sum(1/cos(pi*j/m) for j in range(1,n+1))
    if n<500:
        def f(x):
            return sum((-1)**(n-j)*(D(x-j*h)+D(x+j*h)) for j in range(1,n+1))
        assert abs(f(pi)-sharp)<1e-10
        for j in range(1,n+1):assert abs(abs(f(j*h))-1)<1e-10
        for i in range(801):
            x=pi*i/800
            y=x%h-h/2
            weight=sum(abs(D(x-j*h)) for j in range(-n,n+1))
            trig=(1+2*sum(cos(j*y)/cos(pi*j/m) for j in range(1,n+1)))/m
            assert abs(trig-weight)<1e-9
            assert abs(f(x))<=weight-abs(D(x))+1e-10<=sharp+1e-9
    assert 0<sharp<=sqrt(2*n)
    print(n,'sharp, old upper, leading term',sharp,sqrt(2*n),2/pi*log(n))
print('PASS')
