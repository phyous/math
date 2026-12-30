# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Exact phase integration for each row apart from floating point operations."""
import csv, hashlib
from pathlib import Path
import numpy as np

def data():
    assert hashlib.sha256(Path('ps.csv').read_bytes()).hexdigest()=='85d78b9afdfbafe3a0b9a5fa5341c9cf7dc1c8f40282528873b8825a5fa99606'
    rows = list(csv.DictReader(open('ps.csv')))
    assert len({r['pl_name'] for r in rows})==len(rows)
    return [(r['pl_name'],float(r['pl_orbper']),float(r['pl_trandur'])/24) for r in rows
            if r['tran_flag']=='1' and r['pl_orbperlim']==r['pl_trandurlim']=='0'
            and 1<=float(r['pl_orbper'])<=50 and 0<float(r['pl_trandur'])<24]

def times(n,tag,seed=3036):
    if tag=='random':
        # stratified jitter, a single common sequence for the whole population
        return (np.arange(n*3)+np.random.Generator(np.random.PCG64(seed)).random(n*3))/3
    h={'even':[0,8,16],'shift':[0,4,12],'close':[0,1,12]}[tag]
    return (np.arange(n)[:,None]+np.array(h)[None,:]/24).flatten()
def miss(period,duration,t):
    end=t/period
    start=end-duration/period
    # Transit start s is covered whenever s lies in the union of
    # [t_i-duration,t_i] on the line. Truncate overlaps before projecting.
    start[1:]=np.maximum(start[1:],end[:-1])
    s=start%1;e=end%1
    base=np.count_nonzero(e<s)
    points=np.concatenate((s,e))
    ix=points.argsort()
    mass=np.diff(points[ix],append=1.)
    count=base+np.cumsum(np.where(ix<len(t),1,-1))
    tail=points[ix[0]]
    assert count[-1]==base and count.min()>=0
    return (np.abs((mass*(count<1)).sum()+tail*(base<1)),np.abs((mass*(count<3)).sum()+tail*(base<3)))
def run(seed=3036):
    sample=data()
    print(len(sample),'rows at 1 to 50 days')
    compact=[]
    with open('population.csv','w') as fp:
        wr=csv.writer(fp)
        wr.writerow(['days','planet','period','duration_days']+[f'{s}_k{k}' for s in ['even','shift','close','random'] for k in (1,3)])
        for n in [365,1095]:
            sched=[times(n,tag,seed) for tag in ['even','shift','close','random']]
            u=[]
            for name,period,duration in sample:
                if n!=365 and period>20:continue
                out=sum((list(miss(period,duration,t)) for t in sched),[])
                wr.writerow([n,name,period,duration]+['%.12g'%x for x in out])
                u.append((name,period,out))
            for limit in ([20,10,50] if n==365 else [20]):
                names=[r[0] for r in u if r[1]<=limit]
                m=np.array([r[2] for r in u if r[1]<=limit])
                for stride in [1,0]:
                    v=m[:,stride::2]
                    change=v[:,0]-v[:,1]
                    avg=v.mean(axis=0)
                    ix=np.argsort(-np.abs(change))
                    print(n,limit,len(v),2*stride+1,'mean %',*[round(100*t,6) for t in avg], 'cut',round(100*(1-avg[1]/avg[0]),4),'%')
                    print('effects > 1e-9',int((change>1e-9).sum()),int((change< -1e-9).sum()),'top',[(names[i],round(change[i],6)) for i in ix[:3]])
                    print('leave-one bounds on percentage points',100*(change.sum()-max(change))/(len(v)-1),100*(change.sum()-min(change))/(len(v)-1))
                    compact.append([n,limit,len(v),2*stride+1,*avg,float(1-avg[1]/avg[0]),int((change>1e-9).sum()),int((change< -1e-9).sum()),float((change.sum()-max(change))/(len(v)-1)),float((change.sum()-min(change))/(len(v)-1))])
    with open('summary.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['days','max_period','planets','min_events','even','shift','close','random','relative_cut','shift_wins','shift_loses','drop_min','drop_max'])
        w.writerows(compact)
if __name__=='__main__':run()
