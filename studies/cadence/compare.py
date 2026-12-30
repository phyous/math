# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Integrate over frequency a second way, without arranging resonant clusters."""
import numpy as np
import csv
from fractions import Fraction as F
from itertools import combinations
from catalogue import miss
from survey import exact,bounds

def check(hrs,days,X):
    f0=F(1,X)
    hours=sorted([int(h+24*i) for h in hrs for i in range(days)])
    t=np.array(hours)/24
    # All order changes of projected interval endpoints have the form
    # (f * slope/24) = integer or integer +/- duty fraction. Include 0 as a
    # reference and include switches in whether consecutive intervals merge.
    slopes={b-a for a,b in combinations([0]+hours,2) if a!=b}
    cuts={F(1),f0}
    for k in slopes:
        for h in range(0,2+k//24):
            for sign in [-1,0,1]:
                z=F((h*X+sign)*24,k*X)
                if f0<z<1:cuts.add(z)
    cuts=sorted(cuts)
    total=np.zeros(2)
    for l,r in zip(cuts,cuts[1:]):
        p=2/float(l+r)
        total+=float((r-l)/(1-f0))*np.array(miss(p,p/X,t))
    sites=[F(x,24) for x in hrs]
    a=exact(sites,f0,days)
    lo,hi=bounds(sites,f0,days,3)
    assert abs(total[0]-float(a))<1e-11
    assert lo<total[1]<hi
    print(hrs,days,X,len(cuts),float(total[0]),float(a),float(total[1]),float(lo),float(hi),flush=True)
for day,X in [(64,4),(82,5),(103,6)]:
    for hh in [[0,8,16],[0,4,12],[0,1,12]]:
        check(hh,day,X)
