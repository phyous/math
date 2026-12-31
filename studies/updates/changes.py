"""Rate of improvement at a fixed long-run loss probability."""
from check import direct, F
p = F(1,2)
for lam, reference in [(-F(4,5),5399593),(F(1,4),324762),(p,89331),(F(3,4),8075),(F(9,10),234)]:
    a = direct([1,2]*10, p, lam)
    b = direct([1]*10+[2]*10, p, lam)
    gain = 100*(1-a/b)
    print(lam, float(a), float(b), float(gain))
    assert abs(gain-F(reference,100000)) < F(1,100000)
