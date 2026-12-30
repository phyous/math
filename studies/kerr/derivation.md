# Spin −2 quadrupole source on the first two spin diagonals

Conventions follow the radial and angular equations of arXiv:2611.30437 and the
point-particle operators of Sasaki & Tagoshi, [gr-qc/0306120](https://arxiv.org/abs/gr-qc/0306120),
Sec. 2, in particular their two $B_2$ operators and three $C$ projections. An
overall sign of the Weyl scalar has no effect on fluxes. Run source_checks.py
with SymPy 1.14 for exact checks of the algebra.

## Counting and notation

Use $pM$ as the local length unit. Write $r$ for the scaled Boyer–Lindquist radius,
$A=a/(pM)=qv^2$, $v=p^{-1/2}$, $T=v^3 t_{\rm phys}/M$, $D=r^2+A^2$,
$u=dr/dT$ and $L=D\,d\phi/dT$. The physical Fourier kernel becomes
$\exp(iwT-im\phi)$, so the frequency in local units is $\omega=vw$.
The local mass parameter is $\epsilon=M/(pM)=v^2$. Then $E=1+O(v^2)$,
$u^t=1+O(v^2)$, $dr_{\rm phys}/d\tau=vu+O(v^3)$ and
$\mathcal L_z/(pM)=vL+O(v^2)$. The last relation makes $L$ constant to
zeroth order. Only the explicitly velocity-suppressed correction uses this
property. The leading sources still depend on the complete orbit through
order $v$ at fixed $A$.

This is a formal power count in the far-field series. At fixed $A$ only
orders 1 and $v$ are needed for powers $q^k v^{2k}$ and $q^k v^{2k+1}$.
The regular spin −2 multipole at small frequency has
$R_\ell^{\rm in}/W_\ell\propto \omega^{\ell+2}r^{\ell+2}$ times a dimensionless
function of $A/r$. Hence the diagonal flux sum suppresses $\ell>2$ by at
least $v^{2(\ell-2)}$. The angular flux removes $m=0$ and the simultaneous
$(m,n)\leftrightarrow(-m,-n)$ symmetry permits doubling $m=1,2$.

## Angular function

Set $x=\cos\theta$, $c=A\omega$, $m=1,2$. With full solid-angle normalization
the $\ell=2$ unperturbed functions after dropping $e^{im\phi}$ are
$S^0_{22}=s_*(1+x)^2$, $S^0_{21}=2s_*(1+x)\sqrt{1-x^2}$ with
$s_*=\sqrt5/(8\sqrt\pi)$. The mean of $x$ in either state is $m/3$.
Substitution in the angular equation and orthogonality give
$$
S=S^0_{2m}[1+\tfrac23 c(x-m/3)],\qquad
\lambda=4-\tfrac{10}3mc
$$
to first order. Define $\mathcal L^\dagger_j=\partial_\theta-m\csc\theta+
c\sin\theta+j\cot\theta$. At the equator,
$$
H=\frac{\mathcal L^\dagger_2S}{S}=-2m+\frac c3,\qquad
G=\frac{\mathcal L^\dagger_1\mathcal L^\dagger_2S}{S}
=4m^2-4-\frac43mc .
$$

## Radial function and its normalization

Set $\Delta=D-2\epsilon r$, $K=D\omega-mA$, and write $R=Y h$ for
$$Y=\Delta^2\exp[-i\int K\,dr/\Delta].$$
The exact homogeneous radial equation reduces to
$$
\Delta h''+[6(r-\epsilon)-2iK]h'+(4-\lambda-10ir\omega)h=0.
$$
The ingoing solution at zero frequency has $h=1$. The linear correction
$h_1$ in $h=1+\omega h_1+\cdots$ solves
$$
\Delta h_1''+[6(r-\epsilon)+2imA]h_1'=10ir-\tfrac{10}3mA.
$$
The trial $5ir/3$ leaves a residual $-10i\epsilon$. Let $r_\pm$ be
the roots of $\Delta$, $d_H=r_+-r_-$, $y=(r-r_+)/(r-r_-)$,
$\alpha=2imA/d_H$. An integrating factor $\Delta^3 y^\alpha$
selects the horizon-regular solution
$$
h_1'-5i/3 =
\frac{10i\epsilon}{d_H}\,(1-y)^6 y^{-3-\alpha}
\int_0^y \frac{t^{2+\alpha}}{(1-t)^6}\,dt .
$$
The integration constant for the derivative is zero by regularity. At
nonzero fixed $A$ the continued roots approach $\pm i A$ up to exchange;
$\alpha$ tends to $\pm m$. For $m=1,2$ the integral is regular at its
lower endpoint in either case, and the path can be continued avoiding
$t=1$ for finite positive $r$. At $A=0$ the correction is $O(\epsilon/r)$
for fixed $r>0$, as seen from the upper endpoint $y\to1$.
Thus at the orders retained $h_1=5ir/3+\mathrm{const}$. This use of the
oblate limit is formal, without assigning a physical horizon to a
superextremal spacetime. The physical black-hole mass enters at $O(v^2)$
locally and $O(\epsilon\omega)$ in the wave zone.

In the wave variable $z=\omega r$, $b=mA\omega$, the operator is
$$
\mathscr D + b(4/3-4i/z)+O(v^2),\qquad
\mathscr D=z^2\partial_z^2-2z\partial_z+z^2-4iz-4.
$$
The zeroth-order regular solution, with overall factor $\omega^{-4}$ omitted, is
$$
f=z^4e^{-iz}{}_1F_1(5;6;2iz)
=5z^4e^{-iz}\int_0^1 y^4 e^{2izy}dy.
$$
Its incoming part equals $15i\,e^{-iz}/(4z)$ from the lower endpoint.
Since $\mathscr D(f'-f/z)=(-4i-12/z)f$,
$$f+b[-i(f'-f/z)/3+f/3]$$
solves the wave equation with that same incoming coefficient at first order.
The small-$z$ expansion $f=z^4(1+2iz/3+\cdots)$ gives the relative
correction $b[-i/z+5/9+O(z)]$. Matching to the local solution yields
$$
R=D^2 W_m[1+\omega(2ir/3+5mA/9)],\qquad
W_m=\frac{D^{m/2}}{(r+iA)^m}.
$$
Here $W_m=1-imA/r+\cdots$ in the overlap. The invariant radial Wronskian
is $\mathcal W=2i\omega B^{\rm inc}=-(15/2)\omega^{-4}$ through relative
order $v$. Corrections common to $R$ and $\mathcal W$ cancel in their ratio.

## Equatorial source

Let $P=D+v(r^2u-AL)$, $B=A-vL$, $\mathcal J=\partial_r-iK/D$.
At the order in question the three particle projections are
$$
 C_{nn}=\frac{P^2}{4r^6},\qquad C_{\bar m n}=-\frac{iBP}{2\sqrt2r^5},
 \qquad C_{\bar m\bar m}=-\frac{B^2}{2r^4}.
$$
Integrating the four Sasaki–Tagoshi source operators by parts in $r,\theta$
gives the following coefficients multiplying the respective $C$'s, with $S$
evaluated at the equator factored out.
$$
-\frac{2r^4}{D^2}R(G-2iAH/r),\quad
-\frac{2\sqrt2 r^3}{D}H(\mathcal J R-2R/r),\quad
-r^2(\mathcal J^2 R-2\mathcal J R/r).
$$
In particular the two mixed operators combine before taking the short expression
above. Derivatives act on the homogeneous fields before evaluation at the
particle. The script checks these identities from the two original $B_2$
operators for arbitrary test functions, even with $\Delta$ left unexpanded.

With $j=\mathcal J R/R=(4r+2imA)/D-i\omega/3$, the local source divided
by $-6s_*$ and stripped of $\exp(-im\phi)$ is
$$
f_m=-\frac{S^0_{2m}(\pi/2)}{6s_*}\frac{D^2W_m}{2r^2}
 [1+\omega(2ir/3+mA/3)]
 \left[
 -\frac{P^2}{D^2}(G-2iAH/r)
 +\frac{2iBP}{D}H(j-2/r)
 +B^2(j'+j^2-2j/r)
 \right].
$$
Here $j'$ is a radial partial derivative. Normalized by $S^0$ the angular
correction $-2mc/9$ combines with $+5mc/9$ from the radial field.

Expanding $f_m=f_0+v(uf_u+Lf_L+wf_w)$ and writing $d=\sqrt D$ gives

| mode | $f_0$ | $f_u$ | $f_L$ | $f_w$ |
| --- | --- | --- | --- | --- |
| 2 | $D$ | $2(r-iA)(3r+iA)/3$ | $-4i(r-iA)/3$ | $2iD(r-iA)/3$ |
| 1 | $2iAd$ | $4iAd(2r+iA)/[3(r+iA)]$ | $-4id(r+2iA)/[3(r+iA)]$ | $-2Ad(2r-iA)/3$ |

## Reduction to local moments

Under the Fourier integral the boundary term vanishes over a radial period
because $w=m\Omega_\phi+n\Omega_r$ in $T$ units. Integration by parts
replaces $wf_w$ by $iu\partial_r f_w+mLf_w/D$. With
$X=\sqrt D\,e^{-i\phi}$ and a dot meaning $d/dT$, the resulting moments are
$$
F_2=X^2,\qquad
F_1=2iAX+v\left[\frac23 A^2\dot X-\frac{4i}{3}LX\right].
$$
This local identity holds for any equatorial trajectory satisfying the boundary
condition and $L=D\,d\phi/dT$. For a geodesic, in the explicit $v$ term
$L$ can be replaced by its constant leading part. Thus
$\widehat F_{1n}=i[2A-v(2A^2w/3+4L/3)]\widehat X_n$.

Sasaki–Tagoshi use $S_{\rm ST}=\sqrt{2\pi}S$. Their $1/\sqrt{2\pi}$ source
factor cancels this conversion, and the discrete Fourier comb supplies $2\pi$.
The net amplitude prefactor $2\pi(-6s_*)/(-15/2)=\sqrt{\pi/5}$ gives
$Z_{2mn}=\sqrt{\pi/5}\,\mu\omega_{\rm phys}^4(pM)^2\widehat F_{mn}$
up to overall sign. Consequently
$$
\frac{\langle dL_z/dt\rangle_\infty}{(32/5)(\mu^2/M)v^7}
=\frac1{64}\sum_{m=1,2}\sum_n m\,w_{mn}^5|\widehat F_{mn}|^2+O(v^2)
=\frac1{64}\sum_{m=1,2}m\left\langle
\operatorname{Re}[i\overline{\ddot F_m}\dddot F_m]\right\rangle+O(v^2).
$$
The paper's $(1-e^2)^{3/2}$ prefactor remains inside this normalized quantity.
Using $r=1$, $\Omega_\phi=1-vA$ on circular orbits gives
$1+33A^2/16+17A^4/16-v(61A/12+505A^3/48+87A^5/16)$.
