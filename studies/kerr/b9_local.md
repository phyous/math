**Discovery calculation.** This document describes the original source-moment model. For the subsequent derivation from the separated equation, see [the radial calculation](matching.md) and [projected source](derivation.md).

# A candidate completion of the 9.5PN angular momentum flux

**Scope.** This is an exact orbit average in a leading-spin quadrupole model. Its identification with the full Kerr perturbation calculation for every eccentricity remains to be established. The calculation uses no catalogued flux coefficients as inputs. The tests following the calculation use [Castillo et al., Eqs. B1–B10](https://arxiv.org/abs/2611.30437) and [their 28 December data](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133).

## Candidate

With \(x=e^2\), \(D=1-x\), and spin \(q=a/M\), the proposed coefficient inside the authors' brackets is
\[
\mathcal C_{19/2}^{S9}=q^9[P(x)+D^{3/2}Q(x)]
\]
\[
P=-\frac{45115}{48}-\frac{162765}{32}x-\frac{887113}{256}x^2-\frac{83933}{192}x^3
+\frac{569857}{4096}x^4+\frac{134193}{4096}x^5-\frac{15}{1024}x^6,
\]
\[
Q=\frac{45115}{48}+\frac{34535}{16}x+\frac{82303}{128}x^2+
\frac{37851}{512}x^3+\frac{18573}{2048}x^4 .
\]
The sign of \(q^9\) is included as written. The paper factors out a minus sign. In the full flux, multiply by
\((32/5)(\mu^2/M) D^{3/2}p^{-13}\).
The assumptions are a nonspinning test body, an eccentric equatorial orbit, \(0\le e<1\), and the outgoing flux of axial angular momentum to infinity. This is a coefficient of a weak-field series.

## Formal scaling and orbit

Set \(M=1\), \(v=p^{-1/2}\), \(A=qv^2\), and \(\tau=t/p^{3/2}\). A dot means differentiation in \(\tau\). A term \(q^jv^k\) then becomes \(A^jv^{k-2j}\). The even leading terms sit at degree zero in \(v\) and odd ones at degree one. Keep \(A\) formal while taking this degree. No physical black hole with \(|q|>1\) is required.

In oblate flat-space coordinates on the equator, write \(u=p/r=1+e\cos\chi\) with Boyer–Lindquist radius \(r\), and
\[
Z=(u^{-2}+A^2)^{1/2}e^{i\phi}.
\]
At fixed scaled radius and formal \(A\), expanding the equatorial Kerr metric to first order in \(v\) after dividing the orbital action by its leading factor \(v^2\) gives
\[
\mathcal L=\tfrac12|\dot Z|^2+u-2vAu\dot\phi + O(v^2).
\]
Indeed the \(M=0\) spatial metric is flat in \(Z\), the time component contributes \(1/r\), and \(g_{t\phi}=-2a/r\). Corrections to the spatial metric and special-relativistic kinetic terms start at the omitted order. The magnetic force is the velocity crossed with a vertical field \(2vAu^3\). Consequently
\[
\ddot Z=-u^3 Z-2ivAu^3\dot Z,\quad
H=\mathrm{Im}(\bar Z\dot Z)-2vAu,\quad
E=\tfrac12|\dot Z|^2-u .
\]

The radial turning points \(u_\pm=1\pm e\) and conservation of \(E,H\) imply
\[
\dot u^2/u^4=(2E+2u)(1+A^2u^2)-(H+2vAu)^2u^2
=(-u^2+2u-D)\,[1-(D+2u)K]+O(v^2),
\qquad K=A^2-2vAh .
\]
Comparing cubic coefficients gives
\[
2E=-D+D^2K,\qquad
H=h-vA(4-D+D^2A^2),\qquad h=\sqrt{1+(4-2D)A^2+D^2 A^4}.
\]
Hence \(d\tau/d\chi=u^{-2}W\) with \(W=[1-(D+2u)K]^{-1/2}\). These relations can also be checked by expanding the geodesic expressions in Sec. II of Castillo et al.

## Local radiation law

Use the leading velocity expansion of the source moments in [Siemonsen, Steinhoff & Vines, Eqs. 47 and 68](https://arxiv.org/abs/1712.08603). That paper's final flux specializes to circular motion. This calculation uses the source moments before that specialization and averages them on an eccentric orbit.

Let \(R=pZ\) point from the primary to the small body, and \(V=dR/dt\). The primary's center-of-mass position to the required order is \(-(\mu/M)(R+ia V)\). The \(iaV\) term follows from the boost correction \(-(\mathbf v_1\times\mathbf S_1)/M\), with complex components in the orbital plane. In the current quadrupole, the displacement of the primary spin therefore contributes \(-3ia^2 V/2\), and the explicit velocity-spin-spin term gives \(+ia^2 V\), for a net \(-ia^2 V/2\) after stripping out \(\mu\). The primary's intrinsic mass quadrupole is constant and drops out on differentiation. Terms higher than first order in \(\mu\) in the radiative amplitudes are dropped.

After division of both quadrupoles by \(\mu p^2\), define the complex mass variable \(I=I_{xx}-I_{yy}+2i I_{xy}\) and current variable \(J=2(J_{xz}+iJ_{yz})\). Then
\[
 I=Z^2,\qquad J=-\tfrac32 A Z+v\left[L Z-\tfrac{i}{2}A^2\dot Z\right],
 \qquad L=\mathrm{Im}(\bar Z\dot Z)=H+2vAu .
\]
Since \(\dot L=O(v)\), derivatives of \(L\) in \(vLZ\) can be discarded to this order. For planar motion the [angular-momentum contractions in Henry and Khalil, Eq. 2.8b](https://arxiv.org/pdf/2308.13606#page=4) with \(\epsilon_{zab}\) give
\[
 F=\frac5{32}\left[\frac15\mathrm{Im}(\overline{\ddot I}\dddot I)+
 \frac8{45}\mathrm{Im}(\overline{\ddot J}\dddot J)\right].
\]
The factors \(1/5\) and \(8/45\) come from \(2/5\) and \(32/45\) in the tensor formula times \(1/2\) and \(1/4\) from these complex projections. This normalization yields \(1+7e^2/8\) after the orbit average at zero spin.

**Power counting.** At fixed \(A\), each extra radiative multipole rank beyond quadrupole costs one power of \(v\) in an amplitude, even for intrinsic multipoles of size \(a^\ell\), because \(a/p=A\) is fixed while each extant time derivative adds \(p^{-3/2}\). Orthogonality of the angular-momentum flux forbids interference between different spherical multipole ranks, so higher ranks start at order \(v^2\) in the flux. Higher velocity corrections to the displayed source moments start at \(v^2\). The ordinary monopole tail carries \(M\omega=O(v^3)\). This argument covers the leading local radiation model. Applying it to *all* pieces of the black-hole response requires a further matching argument.

## Exact orbit average

Eliminate the orbital phase with
\[
T=|Z|^2=u^{-2}+A^2,\quad P_r=\mathrm{Re}(\bar Z\dot Z),
\quad \dot Z/Z=(P_r+iL)/T,\quad P_r^2=T(2u+2E)-L^2.
\]
The remaining local angular-momentum flux is polynomial in \(u\) after cancellation. For the uniform anomaly average define \(\mathcal A[g]=\int_0^{2\pi}u^{-2}g\,d\chi/(2\pi)\). Compute
\[
 C=\frac{\mathcal A[WF]}{D^{3/2}\mathcal A[W]}
 \pmod {v^2, A^{11}}.
\]
For \(j\ge2\) use
\[
\mathcal A[u^j]=\sum_{k=0}^{\lfloor(j-2)/2\rfloor}
\binom{j-2}{2k}\binom{2k}{k}(x/4)^k,\qquad
\mathcal A[1]=D^{-3/2},\quad\mathcal A[u]=D^{-1/2}.
\]
Expanding the time weight by the binomial theorem gives finite algebra at each \(A\) order. Only after this integration is the normalized ratio formed. The coefficient of \(v A^9\) is the candidate above. The dependence on \(D^{3/2}\) thus emerges from averaging. No polynomial degrees are fitted.

## What still needs checking

The target is an **explicit** \(q^9\) term in a particular decomposition. A Taylor expansion about \(q=0\) mixes in physically distinct terms. For example the authors' 9.5PN data contain \(2380194\,q^5\log\sqrt{1-q^2}/1225\), which contributes at ninth Taylor order. A formal large-spin degree separates the explicit term in the published data. It does not automatically establish equality in every term of the infinite eccentricity expansion.

The script `b9_grade.py` checks the 9.5PN entry of the December 28 angular-momentum data in the source convention. Set \(\deg q=\deg\kappa=1\) for \(\kappa=\sqrt{1-q^2}\) and count logarithms separately at degree zero. To bound a polygamma of order \(r\), the argument \(1\pm i\sigma q/\kappa\) approaches an integer with displacement \(O(q^{-2})\). A pole has order \(r+1\), so the degree is bounded above by \(2(r+1)\). Even with this conservative bound, terms involving polygammas have degree at most 7, algebraic \(\kappa\) terms at most 4, and log \(\kappa\) terms without polygammas at most 5. The only degree-9 terms are the ten explicit \(q^9\) monomials. This check covers the published series through \(e^{20}\) only.

A decisive next test is independent evaluation of the explicit \(q^9\) terms at \(e^{22},e^{24},e^{26}\) with a separately implemented eccentric Kerr source and a frequency-domain Teukolsky expansion. Exact agreement would validate new predictions. A proof also needs an all-eccentricity bound on omitted response terms or direct reduction of the relevant sum to the local formula above. Prior work must be checked before claiming priority.

## Reproduction

Run Python 3 with SymPy 1.14.0. The first script performs the calculation and checks the ten controls and all published B9 terms. The second uses only the standard library and the authors' data file, verified by SHA-256.

    python b9_local.py
    python b9_grade.py data/L_Flux_EccEq_PN_10_Inf_v3.txt

The extra coefficients predicted for \(\mathcal C_{19/2}^{S9}/q^9\) are
\(107157425/16777216\), \(494399533/100663296\), and \(520057741/134217728\)
at orders 22, 24, and 26 in \(e\). At \(e=1/2\) the full proposed function divided by \(q^9\) equals approximately \(-1446.49042090445085\).
