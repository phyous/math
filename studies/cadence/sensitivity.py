# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""After seeing the primary result, vary the timing and repeat with fresh seeds."""
import csv
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from catalogue import data,times,miss
def run(seed):
    s=[(p,d) for name,p,d in data() if p<=20]
    jitter=np.random.Generator(np.random.PCG64(seed)).uniform(-.5,.5,365*3)/24
    # A common shift to keep within the observing year has no effect.
    outputs=[]
    for tag,t in [('random',times(365,'random',seed)),('even_jitter',times(365,'even')+jitter+.5/24),('shift_jitter',times(365,'shift')+jitter+.5/24)]:
        values=np.array([miss(p,d,t) for p,d in s])
        outputs.append([seed,tag,*values.mean(axis=0)])
    return outputs
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=4) as ex:
        result=sum(ex.map(run,range(4101,4125)),[])
    with open('sensitivity.csv','w') as f:
        w=csv.writer(f);w.writerow(['seed','schedule','miss_one','miss_three']);w.writerows(result)
    for tag in ['random','even_jitter','shift_jitter']:
        scores=np.array([r[2:] for r in result if r[1]==tag])
        print(tag,'percentages 1,3')
        print('min',100*scores.min(axis=0),'mean',100*scores.mean(axis=0),'max',100*scores.max(axis=0))
