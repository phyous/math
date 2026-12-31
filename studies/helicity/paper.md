## Abstract

Which fields can give the same polarized radio emission over an entire cone? In a homogeneous emitting slab we characterize the exact information in internal Faraday rotation. The horizontal field integrated from the front face traces a plane curve. If the curve is simple and regular, polarization on one oblique viewing cone determines its shape and speed. An open curve gives a unique field. Closing the curve leaves exactly two possible orientations and opposite signs of magnetic helicity. This ambiguity uses Buffoli’s depth reversal [4]. Even observing every viewing angle cannot separate the two orientations. A single line of sight does not meet the hypotheses of the uniqueness theorem. A second construction preserves the magnetic field at both faces and a nonzero net rotation measure while reversing the integrated current helicity of a force-free slab. These are identifiability statements for a specific radiative model.

## Motivation and data

Synchrotron polarization records the orientation of magnetic fields where radio waves are emitted. Along their way out those waves can rotate in intervening magnetized plasma. A gentle intrinsic twist can compensate this rotation at certain wavelengths. This offers a way to infer the handedness of a field under structural assumptions [1,2]. Conversely a statistic sensitive to the square of a helicity spectrum may lose its sign [3]. Recent jet models explicitly analyze field reversal, reflection through the sky plane and the role of ordering along each ray [4,5]. We ask which ambiguities survive internal rotation when we even allow a family of viewing directions.

Let $B=(B_x(z), B_y(z),0)$ in a horizontally uniform slab $0\leq z\leq L$. We also write $B$ for its two horizontal components. The field is solenoidal. Set

$$
F(z)=\int_0^z B(s)\,ds .
$$

Take known constant thermal and relativistic electron densities, an optically thin synchrotron source with electron index 3, and internal Faraday rotation. We omit conversion, absorption, circular polarization and external screens. For $0<c<1$ let $\eta=(\cos\varphi,\sin\varphi)$, $\eta^\perp=(-\sin\varphi,\cos\varphi)$. A ray extends from the front face into the source along $(\sqrt{1-c^2}\,\eta,c)$. The sky basis is $(c\eta,-\sqrt{1-c^2})$ and $(\eta^\perp,0)$. Write $X=\eta\cdot B$, $Y=\eta^\perp\cdot B$. With a fixed sign convention for Faraday rotation and all known scale, path and frequency factors removed, the data are

$$
P_c=Q+iU=\int_0^L (cX+iY)^2 e^{ik\cdot F(z)}\,dz,
\qquad k=2\lambda^2 K n_e \frac{\sqrt{1-c^2}}{c}\,\eta ,
$$
$$
I_c=\int_0^L(c^2X^2+Y^2)\,dz .
$$

Here $K n_e>0$ is the known Faraday coefficient including electron density. A background source would also measure net rotation proportional to $\eta\cdot F(L)$. The square in $P_c$ includes the conventional rotation between the field and electric vector as an overall known sign.

## One inclination suffices for simple curves

**Theorem.** Assume $F$ is a $C^2$ regular embedded arc or a simple closed regular curve with its base point at the origin. Take all azimuths at one known $0<c<1$ over any open interval of positive $\lambda^2$. Exact complex $P_c$ determines $F$ as a set and its speed as a function of position. Within this class it determines the field uniquely for an arc. For a closed curve there are exactly two possibilities, $B(z)$ and $-B(L-z)$. Both give equal $P,I$ and net rotation at every inclination.

**Proof.** Define the finite matrix measure $M$ by transporting $BB^T dz$ to $F(z)$, and use the Fourier convention $e^{ik\cdot F}$. On each line in $k$ the integral extends to an entire function of radial frequency by compact support. Thus an open band suffices in exact arithmetic. For a difference of two candidate measures, write $D=\widehat{M_1-M_2}(k)$ in the frame $(\eta,\eta^\perp)$. The polarization difference at this azimuth and the conjugate difference at opposite azimuth give

$$
c^2D_{11}-D_{22}+2icD_{12},\qquad
c^2D_{11}-D_{22}-2icD_{12}.
$$

Both vanish. This leaves one apparently missing component of a symmetric tensor. The geometry of the support removes it. Put $N=M_1-M_2$ and $W=(1+c^2)N-\operatorname{tr}(N)\operatorname{Id}$. The two equations say exactly that $\widehat W(k)k=0$, including trivially at zero. Hence $\operatorname{div}W=0$ in distributions by Fourier uniqueness.

On any isolated smooth arc of one curve, $M=|B|\,tt^T ds$ with $s$ arclength and $t$ the unit tangent. Locally the same representation holds for the difference on a shared arc with signed density $a=|B_1|-|B_2|$. In either case the normal-normal component of $W$ is $-a\,ds$. In a thin tubular neighborhood choose a vector test field $r\,\chi(s)n(s)$ times a radial cutoff equal to one on the arc, where $n$ is a unit normal, $r$ the signed normal distance and $\chi$ any smooth compactly supported function along the arc. Its gradient on the arc is $\chi nn^T$. The weak divergence equation now gives $\int a\chi\,ds=0$. These $C^1$ tests are permitted by smooth approximation since $W$ is a finite measure.

Distinct compact supports would leave an open arc of one missing from the other, contradicting the strictly positive speed. Once the supports agree, the same argument yields identical speed on each interior arc and by continuity at its ends. The origin fixes the initial endpoint on an open arc. On a loop it fixes the initial point and leaves two directions. Integrating $dz=ds/|B|$ determines the parametrization for either direction.

For the reversed field $\widetilde B=-B(L-z)$ we have $\widetilde F(z)=F(L-z)-F(L)$. The square in $P$ removes the overall minus sign. Substitution thus multiplies $P$ by $e^{-ik\cdot F(L)}$. This is unity for a closed path. In that case the net rotation vanishes and $I$ agrees as well. The two directions are distinct by simplicity. $\square$

## Helicity and a nonzero rotation measure

For a closed path use a horizontal periodic cell of unit area and a vector potential $A=(F_y,-F_x,0)$, so $\nabla\times A=B$. The normal field vanishes on both faces, and zero total horizontal flux removes dependence on a constant potential. The magnetic helicity per horizontal area is

$$
\int_0^L A\cdot B\,dz = \oint(F_y\,dF_x-F_x\,dF_y),
$$

minus twice the signed area. Its magnitude follows from the theorem. Its sign cannot follow even with all inclinations. For example on $[0,2\pi]$, $(\cos z,\sin z,0)$ and $(-\cos z,\sin z,0)$ are force-free fields with curls $-B$ and $+B$, respectively. They give helicities $-2\pi$ and $+2\pi$. Oblique rays see internal rotation even though the total is zero.

One may suspect that net rotation or measured boundary vectors would always fix the problem. Leave the simple-curve class and draw $F$ as a straight segment of length $1/2$ along positive $x$, then a loop based at its end, then a straight segment of length $1/4$ along negative $x$. In coordinates relative to its base the loop is

$$
x=u,\qquad y=8u^3w,\qquad
u=t(1-t),\quad w=2t-1,\quad 0\leq t\leq1.
$$

Use arclength as physical depth. Its derivative in $t$ is $(-w,8u^2(2u-3w^2))$, which never vanishes. The endpoint tangents are $+e_x,-e_x$ and curvature vanishes there. Traversing just the loop in reverse preserves both joins. Each field $B=F'$ is $C^1$, unit length and force-free. The straight parts are identical, and loop reversal preserves its entire contribution to $I,P$ by the same substitution with fixed base. Both fields have $F(L)=(1/4,0)$ and identical boundary vectors.

The integrated current helicity $\int B\cdot(\nabla\times B)\,dz$ is minus the net turn of the tangent. On the loop its $x$ component changes sign only once, at a positive vertical tangent. Thus the continuous angle turns by $\pi$ for the displayed order and $-\pi$ for the reverse. The straight parts contribute zero. This sign ambiguity with nonzero rotation measure concerns current helicity, which avoids a vector-potential convention for the open path. For a separate check the signed line integral on the loop is $\int_0^1 16u^3(1-5u)\,dt=-4/315$ and changes sign as well.

## Checks, prior limits and interpretation

Direct midpoint integration at nine azimuths and five radial frequencies for each pair gives maximum disagreement below $10^{-11}$ in normalized $I,P$ and net rotation. The polarization varies by more than 0.45 within each frequency sweep at a test azimuth. Adding a constant horizontal field 0.2 to the first circle leaves an open path. Reversing the whole new path changes $P$ by 1.17 at $c=0.57$, $\varphi=0$, $|k|=2$. The check also reconstructs the two Fourier combinations from opposite azimuths and compares to direct sums. Lean verifies the combination identities, the normal projection and the loop integrand algebra.

The sign-sensitive straight-axis helices of [1,2] use additional structure on the component along a ray. The statistical sign loss in [3] does not establish equality of the complex data. Buffoli [4, Proposition 4 and equation (12)] already derives a shift of the Faraday dispersion function under a depth transformation for one viewing geometry. The phase identity alone is therefore insufficient as a novelty claim. Our result uses the same physical field for a continuum of directions, characterizes exactly what a single cone fixes for simple paths, and gives a local loop reversal with matched faces and nonzero net rotation. Geometrically constrained jets [4,5] need not admit these ambiguities.

A real distant source is generally available from just one direction. The many-angle experiment is an upper bound on information for this slab. Analytic continuation need not be stable under noise. The practical implication is to identify which assumptions fix an inferred sign, and to seek separate depth constraints before attributing a handedness measurement to internal rotation alone.

## References

1. C. Horellou and A. Fletcher, [Magnetic field tomography, helical magnetic fields and Faraday depolarization](https://arxiv.org/abs/1401.4152), equations 11–17.
2. A. Brandenburg and R. Stepanov, [Faraday signature of magnetic helicity from reduced depolarization](https://arxiv.org/abs/1401.4102).
3. H. Junklewitz and T. A. Enßlin, [Imprints of magnetic power and helicity spectra on radio polarimetry statistics](https://arxiv.org/abs/1008.1243).
4. F. Buffoli, [Hamiltonian variational reconstruction of the 3D magnetic geometry of relativistic jets](https://arxiv.org/abs/2607.09569), sections 2.7 and 6.8.
5. S. Gull, M. Kurogi and K. Takahashi, [Probing the Three-Dimensional Structure of a Jet with Faraday Tomography](https://arxiv.org/abs/2608.24490).
