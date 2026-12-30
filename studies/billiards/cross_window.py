# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Attack the rational-window calculation with full endpoint partitions."""
import math,finite,windows,csv
from fractions import Fraction as Q
from flint import arb,ctx
ctx.prec=192
def run():
    with open('window_cross.csv','w') as f:
        w=csv.writer(f);w.writerow(['N','T','offset_turns','all_knots','probability','upper_error'])
        for n,t in [(4,41),(6,64),(11,121),(12,144),(17,177)]:
            offsets=[Q(0),Q(1,8*t),Q(1,2*t),Q(1,t),Q(3,8*n)]
            first=windows.direct(n,t,offsets,True)
            for d,u in zip(offsets,first):
                r=Q(1,2)+d
                D=math.lcm(2*n,r.denominator)
                finite.D=D;finite.WIDTH=D//n
                v,k=finite.direct(t,int(r*D))
                finite.trig.cache_clear()
                assert u.overlaps(v) and abs(u-v)<arb('1e-39'),(n,t,d,u,v)
                w.writerow([n,t,d,k,u.str(25,radius=False),'1e-39'])
                print(n,t,d,k,float(u),flush=True)
if __name__=='__main__':run()
