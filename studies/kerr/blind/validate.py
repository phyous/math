"""Independent comparisons added after freezing blind.py and predictions.json."""
from pathlib import Path
import json, hashlib
from fractions import Fraction as F
here=Path(__file__).resolve().parent
for row in (here/'sha256.txt').read_text().splitlines():
    digest,fn=row.split()
    assert hashlib.sha256((here/fn).read_bytes()).hexdigest()==digest
doc=json.loads((here/'predictions.json').read_text())
# Increase cutoff by one spin order for a post-prediction cross-check.
namespace={'__name__':'verification'}
code=(here/'blind.py').read_text().replace('\nN=9\n','\nN=10\n')
exec(compile(code,'blind-10.py','exec'),namespace)
assert namespace['series'](9)==doc['coefficients']
# arXiv:2611.30437 appendix, outer minus absorbed.
ref9='0 -69405/16 -1461117/256 -705875/1536 1783217/4096 304479/2048 2693335/49152 1882187/65536 9331969/524288 37778015/3145728 4497015/524288'
for j,c in enumerate(ref9.split()):
    assert F(doc['coefficients'][str(2*j)])==F(c)
print('PASS 9th spin order, all terms e^0 through e^20, and truncation-invariant through e^26.')
# All surrounding closed expressions from the same appendix, signs expanded.
forms={
0:('1 7/8',''),
1:('-61/12 -119/8 -183/32',''),
2:('33/16 95/16 311/128',''),
3:('-793/48 -1165/16 -7345/128 -1031/64','6 21/4'),
4:('41/16 91/8 1029/128 143/64','-3/2 -21/16'),
5:('-887/16 -3479/12 -71851/384 -5785/96 -15439/1024','50 1299/16 657/32'),
6:('227/32 2361/64 4475/256 1743/512 87/128','-227/32 -349/32 -597/256'),
7:('-22403/96 -80399/64 -202743/256 -192223/1536 -7779/2048 -2407/512','22403/96 14557/32 39651/256 1557/64'),
8:('735/32 3755/32 14537/256 375/256 -63/32','-735/32 -2651/64 -2377/256 -261/256'),
10:('9385/128 12231/32 56481/256 3417/512 -198827/16384 -783/512','-9385/128 -41363/256 -29991/1024 -55/2048')
}
for k,(p,q) in forms.items():
    for z,row in [(0,p),(3,q)]:
        assert namespace['split'](k,z)=={i:F(a) for i,a in enumerate(row.split())},(k,z)
print('PASS all closed forms at spin orders 0 through 8 and 10.')
