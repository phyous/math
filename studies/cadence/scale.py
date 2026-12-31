"""Enclose the smallest common fraction of all quoted half-ranges that can reverse the comparison."""
from pathlib import Path
import sys,csv,subprocess,tempfile,io
from fractions import Fraction as F
from threshold import read,v,band

step=100000
exe=Path('vertices').absolute()
cert={int(r['line']) for r in read('ranges.csv') if r['mode']=='joint' and r['lo']==r['hi']=='0'}
raw=[[int(s) for s in row.split()] for row in open('rectangles.dat')]
def solve(x,outward):
    with tempfile.TemporaryDirectory() as wd:
        with open(Path(wd)/'rectangles.dat','w') as f:
            for i,pl,p,ph,dl,d,dh,mask in raw:
                def change(amount):
                    return 0 if i in cert else (x*amount+(step-1 if outward else 0))//step
                print(i,p-change(p-pl),p,p+change(ph-p),d-change(d-dl),d,d+change(dh-d),mask,file=f)
        out=subprocess.run([exe],text=True,capture_output=True,cwd=wd,check=True).stdout
    points=list(csv.DictReader(io.StringIO(out)))
    assert len(points)==3477
    return sum(v(r,'joint_min') for r in points)*100/len(points)
def main():
    a=0;b=step
    with open('scale.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['fraction','rounding','min_pp_lo','min_pp_hi'])
        def trial(x,outer):
            y=solve(x,outer)
            w.writerow([x/step,'outer' if outer else 'inner',*band(y)])
            f.flush()
            print(x/step,'outer' if outer else 'inner',float(y),flush=True)
            return y
        while b-a>1:
            m=(b+a)//2
            if trial(m,True)>0:a=m
            elif trial(m,False)<0:b=m
            else:break
        assert trial(a,True)>0 and trial(b,False)<0
        print('bracket',a/step,b/step)
if __name__=='__main__':main()
