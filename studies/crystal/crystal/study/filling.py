# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=2","sympy>=1.13"]
# ///
"""Independent occupied band count at the two singular energies.
Use the 12-site Hamiltonian in the full cubic cell. Midpoint grids avoid all
Fermi planes because a signed sum of three odd multiples of pi/N is odd.
"""
from verify import bloch
from math import pi
import numpy as np

if __name__=='__main__':
    for n in (1,2,3,4,5,6,7,10,13,14,18,22,25,26,30,36):
        grid=(np.arange(n)+.5)*(2*pi/n)
        pts=np.stack(np.meshgrid(grid,grid,grid),axis=-1).reshape(-1,3)
        filled=np.zeros(2,dtype=int)
        for pos in range(0,len(pts),1000):
            E=np.linalg.eigvalsh(bloch(pts[pos:pos+1000]))
            assert (np.minimum(abs(E),abs(E-2))>1e-10).all()
            filled+=np.array([(E<t).sum() for t in (0,2)])
        ncell=12*n**3
        assert list(3*filled)==[20*n**3+4*n,28*n**3-4*n],(n,filled)
        print(n,*filled,*(filled/ncell))
