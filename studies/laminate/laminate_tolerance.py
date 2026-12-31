"""Compare exact and approximate balance using the integrated stiffness
weights in the model. Run with a C++17 compiler available as c++."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import pairwise
from tempfile import TemporaryDirectory
import subprocess
def test(word,delta):
    n=len(word)
    H=word[::-1]+word
    for p in range(4):
        groups=[sum((z+1)**(p+1)-z**(p+1)for z,g in enumerate(H,-n)if int(g)==k) for k in range(4)]
        assert max(groups)==min(groups)
    D=[sum(Q((z+1)**3-z**3,3)+delta*Q((z+1)**5-z**5,5*n*n)
           for z,g in enumerate(H,-n)if int(g)==k)for k in range(4)]
    return (max(D)-min(D))*4/sum(D),sum(abs(int(a)-int(b))==2 for a,b in pairwise(H))
with TemporaryDirectory()as d:
    command=Path(d)/'search'
    subprocess.run(['c++','-O3','-std=c++17',Path(__file__).with_suffix('.cpp'),'-o',command],check=True)
    text=subprocess.check_output([command],text=True)
rows=text.strip().splitlines()
assert len(rows)==12
for j,line in enumerate(rows):
    N,mode,t,num,*data=line.split()
    assert int(N)==16*(j//2+1) and mode==('no90'if j%2 else 'all')
    if j<4:
        assert int(num)==0
        continue
    spread,angle,word=data
    n=len(word)
    assert 2*n==int(N) and int(num)>0 and (mode!='no90' or int(angle)==0)
    for delta in [Q(1,10),Q(-1,10),Q(1)]:
        D,jumps=test(word,delta)
        assert jumps==int(angle) and D==12*abs(delta)*int(spread)/((5+3*delta)*n**5)
        print(N,mode,str(delta),'% spread',f'{float(100*D):.10f}',jumps,'opposite transitions',word)
base='000111233223320132102310'
for delta in [Q(1,10),Q(-1,10),Q(1)]:
    print('48 original example',str(delta),'% spread',float(test(base,delta)[0]*100))
