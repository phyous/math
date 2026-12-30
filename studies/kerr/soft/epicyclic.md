# Independent low-eccentricity check of the precession correction

[epicyclic.py](epicyclic.py) recovers all **162** \(e^4\) corrections from spin 19 through 100 for angular momentum and spin 21 through 100 for energy. It expands in \(v\) at 103 fixed, subextremal rational spins. The precession polynomial in \(qv\) and its logarithmic recurrence never enter the solver.

| Bracket | First two corrections multiplying \(e^4\) |
|---|---|
| Angular momentum | \(\frac{1415879746037}{84833493174144}q^{19}v^{39}+\frac{31902379453963}{9501351235504128}q^{20}v^{40}\) |
| Energy | \(\frac{393807779245}{28213854064704}q^{21}v^{43}+\frac{377382794278093}{149646281959190016}q^{22}v^{44}\) |

## Calculation

For \(m=2,n=-2\) use the exact coordinate-time circular frequencies in units \(v^3/M\),
\[
 f_\phi=(1+qv^3)^{-1},\qquad
 f_r=f_\phi\sqrt{1-6v^2+8qv^3-3q^2v^4},\qquad
 w=2(f_\phi-f_r).
\]
The code also verifies \(f_r^2\) from \(-R''/(2r^4(u^t)^2v^6)\) at \(M=1,r=v^{-2}\) using the Carter radial potential and circular constants of motion.

The Newtonian mass moment and time weight in true anomaly \(\chi\) together give
\((1-e^2)^{3/2}e^{-2i\chi}(1+e\cos\chi)^{-4}\). Its constant Fourier coefficient starts at \(10e^2/4\). Squaring already supplies \(e^4\), so the circular limit suffices for the frequency and all remaining eccentricity factors.

For a separate normalization calculation set \(X=i\omega r,\ b=iM\omega\). In Schwarzschild the spin \(-2\) quadrupole equation for \(f=R^{\rm in}/\Delta^2\), multiplied by \(1-2b/X\), is
\[
 (X-2b)^2f''+6(X-b)(1-2b/X)f'+(-X^2-4X+12b)f=0.
\]
Normalize the regular growing part to one. The terms needed through the resonance at \(b^2 X^0\) are
\[
 1+\tfrac23 X+\tfrac{11}{42}X^2
 +\tfrac{37}{63} b X
 +b^2\left(\tfrac2X+\tfrac{214}{105}\log X\right).
\]
There is no first-order logarithm. The squared flux therefore has relative log multiplier \(\alpha=-428/105\), since \(b^2=-(M\omega)^2\). The solver applies this multiplier to
\[
 (5/2)^2 (w/2)^p (v^3w)^2 \log(vw),\qquad
 p=5\ \text{for angular momentum},\quad p=6\ \text{for energy}.
\]
Here the moment has been divided by \(e^2\), and the factors \(2^{-p}\) normalize the paired circular quadrupole to unity at \(w=2\).

## Extraction and scope

After factoring \(v^{2p+10}\), the coefficient of \(v^k\) has spin degree at most \(k\). Indeed \(w/v^2\) has this property by the square-root and geometric series above, and its constant is 6. The property survives products and the log of the corresponding unit series. Thus the \(k\)th forward difference on a grid of spacing \(h=1/52\), divided by \(k!h^k\), extracts the exact \(q^k\) term. Two translated grids agree. The coefficient multiplying the separate \(\log(6v^3)\) vanishes at every tested order.

**Assumptions.** The [source](../derivation.md) supplies the quadrupole radiation law and mode weights. The [matching](../matching.md) and [frequency analysis](README.md) supply regular-branch selection through this order, absence of an independent normalization log, spin independence of the logarithmic multiplier at the relevant weight, and exclusion of competing modes or source corrections. This check isolates the precession contribution at \(e^4\). It does not recompute the whole 19.5PN flux or the higher eccentricity dependence. Only the final comparison reads [the combined table](../family/leading.json) and subtracts the projected contribution at the four tied orders.

From the project directory run

    uv run --no-project --with python-flint==0.9.0 python soft/epicyclic.py
