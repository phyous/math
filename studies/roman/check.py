"""Audit summary arithmetic and link the formal example back to the public tables."""
from pathlib import Path
from collections import Counter
from decimal import Decimal
import csv
root = Path(__file__).resolve().parent
def read(file):
    with (root / file).open() as f:
        return list(csv.DictReader(f))

def inputs():
    motion=read('data/motion.csv')
    assert len(motion)==len(set(t['ref'] for t in motion))==133
    compact=[]
    for t in motion:
        gap=Decimal(t['gap'] or '1000')*1000
        assert gap==int(gap) and gap>=0
        compact.append((int(t['ref'][1:]),int(bool(t['identifier'])),int(t['passes']),
                        int(Decimal(t['pix'] or 0)>0),int(gap)))
    samples=read('readouts/measurements.csv')
    visits=[r for r in samples if r['sample']=='Candidate']
    forward=[(int(r['ref'][1:]),int(float(r['along'])>0),
              int(all(float(r[f'p{i}'])<float(r[f'p{i+1}']) for i in [1,2,3]))) for r in visits]
    return compact,forward

def lean_data():
    a,b=inputs()
    def tuples(rows): return ',\n    '.join('('+','.join(map(str,r))+')' for r in rows)
    return 'def tracks : List Track :=\n   ['+tuples(a)+']\n\ndef exposures : List Exposure :=\n   ['+tuples(b)+']\n'

def main():
    a,b=inputs()
    use=[i for i,k,p,s,d in a if k==0 and p==3 and s>0 and d<750]
    motion=read('data/motion.csv')
    assert use==[int(t['ref'][1:]) for t in motion if t['strict']=='True']
    assert len(use)==9 and sum(1-k for _,k,_,_,_ in a)==131
    assert sum(not k and p>=1 for _,k,p,_,_ in a)==118
    assert sum(not k and p==3 for _,k,p,_,_ in a)==34
    assert Counter(i for i,_,_ in b)=={int(t['ref'][1:]):int(t['n']) for t in motion if t['strict']=='True'}
    assert len(b)==98 and sum(f for _,f,_ in b)==98 and sum(t for _,_,t in b)==96
    offset=read('review/motion/controls23.csv')
    assert int(offset[0]['passes'])==103 and Counter(int(r['passes']) for r in offset[1:])=={0:35,1:1}
    cand=[r for r in read('readouts/measurements.csv') if r['sample']=='Candidate']
    assert len(set((t['uid'],t['ref']) for t in cand))==98
    assert all(float(t['forward'])>float(t['reverse']) for t in cand)
    assert Counter(t['verdict'] for t in read('review/pairs/verdicts.csv'))=={
        'Strong shared-motion candidate':1,'Shared motion plausible':3,
        'Motion inconclusive':4,'Resolved only':12}
    assert len(read('review/variables/verdicts.csv'))==3
    from statistics import mean
    assert len(read('data/additional.csv'))==25
    field=read('data/clusters.csv')
    for suffix,count,expected in [('a',47,0.00729),('b',45,0.00646),('c',51,0.00885)]:
        dots=[float(t['t_'+suffix]) for t in field if t['t_'+suffix]]
        assert len(dots)==56 and sum(x>0 for x in dots)==count
        assert abs(mean(dots)-expected)<5.1e-6
    print('Motion IDs, follow-up filters, detector table, shifts, pairs and variables checked.')
if __name__=='__main__': main()
