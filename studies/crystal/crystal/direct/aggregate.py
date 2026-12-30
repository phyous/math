import csv,math,statistics as stat
from pathlib import Path
here=Path(__file__).parent
rows=[]
for i in (0,8,16):
    with (here/f'zone{i}.csv').open() as f:rows+=list(csv.DictReader(f))
assert len(rows)==24*2*8
labels=['DOS','T','F100','F110','F111']
record={}
for r in rows:
    assert int(r['k'])==2**20
    key=(int(r['seed']),float(r['width']),int(r['E']))
    assert key not in record
    record[key]=[float(r[q]) for q in labels]
f=1/(6*math.pi)
print('T, F100, F110, F111 in vanishing width limit',math.log(4/3)/(4*math.pi**2),f,f/math.sqrt(2),f*math.sqrt(3)/2)
print('Gaussian width, DOS, T, F100, F110, F111. Mean (standard error over 24 scrambles)')
print('samples',24*(2**20))
res=[]
for i in range(8):
    width=.2*(.5**i)
    for E in (0,2):
        a=[record[seed,width,E] for seed in range(7301,7325)]
        m=[stat.mean(v) for v in zip(*a)]
        se=[stat.stdev(v)/math.sqrt(len(v)) for v in zip(*a)]
        res.append([width,E,*m,*se])
        if E==2:print(width,*[f'{x:.8f} ({dx:.8f})' for x,dx in zip(m,se)])
print('max discrepancy of paired observables',max(abs(x-y) for (s,w,e),v in record.items() for x,y in zip(v,record[s,w,2-e])))
with (here/'averages.csv').open('w') as f:
    o=csv.writer(f)
    o.writerow(['sigma','energy',*labels,*['se'+l for l in labels]])
    o.writerows(res)
