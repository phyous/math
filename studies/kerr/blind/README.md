# Independent source-moment calculation of the ninth-spin angular momentum flux

Run `python3 blind.py` and `python3 validate.py` with the standard library. The first program computes the result from the equations below, without importing any published coefficients. The second verifies the saved hashes, compares the results with the published numbers, and raises the spin cutoff by one to include the known tenth-order result.

I consulted the trajectory, normalization and lower-order terms through spin eight in arXiv:2611.30437, and the source and flux formulas in arXiv:1712.08603 and arXiv:2308.13606. I wrote and hashed `blind.py` and `predictions.json` before reading the ninth- and tenth-spin coefficient lists. All ten nonzero published ninth-spin terms match exactly, as do the closed forms for orders one through eight and ten. The calculation is independent of fitting those series. It uses the leading-spin source-moment prescription, so it does not independently test that prescription against the full Teukolsky equation beyond the published orders.

## Result

Write \(x=e^2\). In the positive normalization \((32/5)(\mu^2/M)v^7(1-e^2)^{3/2}\), the signed coefficient of \(q^9v^{19}\) is \(P(x)+(1-x)^{3/2}Q(x)\), where

\[
\begin{aligned}
P &= -\frac{45115}{48}-\frac{162765}{32}x-\frac{887113}{256}x^2
     -\frac{83933}{192}x^3+\frac{569857}{4096}x^4
     +\frac{134193}{4096}x^5-\frac{15}{1024}x^6,\\
Q &= \frac{45115}{48}+\frac{34535}{16}x+\frac{82303}{128}x^2+
     \frac{37851}{512}x^3+\frac{18573}{2048}x^4.
\end{aligned}
\]

The new Taylor coefficients at \(e^{22}, e^{24}, e^{26}\) are respectively \(107157425/16777216\), \(494399533/100663296\) and \(520057741/134217728\). Reverse all signs when factoring out the paper's \(-q^9\).

## Orbit and formal grading

Use \(b=qv^2\), \(v=p^{-1/2}\) and retain terms modulo \((v^2,b^{10})\) in the normalized flux. This is a formal operation on explicit powers of spin. It does not require a physical family of Kerr black holes with unbounded dimensionless spin. It does not expand polygamma functions around zero spin.

Measure length in \(M/v^2\) and time in \(M/v^3\). Write a dot for differentiation in the scaled time, \(u=1+e\cos\chi\), \(s=1-e^2\), \(H=v\mathcal L_z/M\), \(B=(v^2\hat{\mathcal L})^2\), \(W=1+b^2u^2\). By the equatorial geodesic equations of arXiv:2611.30437, proper and coordinate time rates differ only from order \(v^2\) onward. In \(\dot u^2/u^4\) the radial polynomial is
\[
 E_*+2u+(b^2 E_*-H^2)u^2+2Bu^3
 =(2u-s-u^2)[1-(s+2u)B],
 \quad E_*=(\mathcal E^2-1)/v^2.
\]
The right-hand factorization uses the two turning points \(1\pm e\). Thus \(E_*=-s+s^2 B\) and \(H^2=1-s b^2+(4-s+s^2 b^2)B\). Taking the positive branch gives
\[
H_0=\sqrt{1+(4-2s)b^2+s^2b^4},\quad
B=b^2-2vb H_0,\quad H=H_0-vb(4-s+s^2b^2).
\]
In the equatorial flat limit the oblate coordinate radius \(1/u\) corresponds to Cartesian radius \(R=\sqrt W/u\). Gravitational corrections to the transformation start at relative \(M/r=O(v^2)\). Set \(Z=R\exp(i\varphi)\). Then
\[
D=1-(s+2u)B,\qquad V=\dot u^2=u^4(2u-s-u^2)D,\qquad
h=R^2\Omega=H+2vbu,\qquad \Omega=\dot\varphi.
\]
The anomaly weight is \(w=dt_{\rm scaled}/d\chi=u^{-2}D^{-1/2}\).

## Quadrupoles and contraction

Take particle position relative to the primary to be \(Z\), opposite to the relative vector convention in arXiv:1712.08603. Divide both quadrupoles by \(\mu (M/v^2)^2\). The complex components in Eqs. (47) and (68) are
\[
 I=I_{xx}-I_{yy}+2iI_{xy}=Z^2,\qquad
 J=2(J_{xz}+iJ_{yz})=\left(vh-\frac32 b\right)Z-\frac{i}{2}vb^2\dot Z.
\]
The intrinsic mass quadrupole is constant, and the mass terms involving the primary's velocity and displacement simultaneously are quadratic in the mass ratio. For the current quadrupole, the orbital particle term gives \(vhZ\). Equation (47) gives the primary's position proportional to \(-Z-i vb\dot Z\), since an in-plane velocity crossed into the positive spin axis acts as multiplication by \(-i\). The displaced spin contribution is therefore \(-3b Z/2-3ivb^2\dot Z/2\). The direct velocity-spin-squared term in Eq. (68b) adds \(+ivb^2\dot Z\), yielding the displayed combination.

For \(\ell=2\) the angular momentum contraction in arXiv:2308.13606 Eq. (2.8b) has prefactors \(2/5\) and \(32/45\). The planar mass contraction gives \(\operatorname{Im}(\overline{\ddot I}\dddot I)/2\), and the current contraction gives \(\operatorname{Im}(\overline{\ddot J}\dddot J)/4\). The azimuthally symmetric mass component drops out. Each additional multipole order carries two more powers of velocity after squaring, since an extra spatial moment times an extra time derivative scales as \(v\) at fixed \(b\). This counting applies to the instantaneous leading-spin sector. The normalized result is
\[
\frac{\left\langle w\left[
 \tfrac1{32}\operatorname{Im}(\overline{\ddot I}\dddot I)+
 \tfrac1{36}\operatorname{Im}(\overline{\ddot J}\dddot J)
\right]\right\rangle_\chi}{s^{3/2}\langle w\rangle_\chi}.
\]

## Exact Fourier coefficient

For each \(m=2,1\) write the amplitude as \(Z^m(A+i\dot u B_m)\). For the mass quadrupole the pair is \((1,0)\). For the current it is \((vh-3b/2+vb^2\Omega/2, vb^2/(2uW))\). The common factor cancels in the conjugate pairing except for \(R^{2m}\). Differentiation acts on the remaining factor via \(d/dt_{\rm scaled}+\dot u L+im\Omega\), with \(L=-m/(uW)\) and \(\ddot u=V'/2\). The second and third derivatives have respective residual factors \(A_2+i\dot u B_2\) and \(\dot u a_3+i c_3\), so the required imaginary part is \(R^{2m}(A_2 c_3-VB_2a_3)\).

Once expanded in \(b,v\), the weighted numerator has no negative powers of \(u\), a property checked by the program. The mean is the coefficient of \(z^0\) after substituting \(u=1+e(z+z^{-1})/2\). It follows that
\[
\langle u^j\rangle_\chi=\sum_{n=0}^{\lfloor j/2\rfloor}\binom j{2n}\binom{2n}{n}\frac{(1-s)^n}{4^n}.
\]
The period additionally uses \(\langle u^{-1}\rangle=s^{-1/2}\) and \(\langle u^{-2}\rangle=s^{-3/2}\). The normalized period has constant term one in spin, so finite binomial inversion suffices. This gives the closed form before any Taylor expansion in \(e\). The calculation uses the zero harmonic of the instantaneous flux in the anomaly, without requiring a frequency-by-frequency radiation calculation.
