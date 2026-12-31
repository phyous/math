## Abstract

At a plasma fold two radio rays normally approach one another as their magnifications grow and their group-delay difference shrinks. We characterize a special class in which the two rays have **exactly the same group delay** at one frequency throughout an interval of source positions, despite different phases and directions. The necessary and sufficient condition is an integral relation between the midpoint and separation of the images. Equality at an isolated position can occur in ordinary lenses. Here it persists across a range. An explicit smooth local lens produces a stationary spectral interference pattern with quadratic phase variation. For a reference frequency of 1 GHz and a delay unit of 1 ms the model predicts a full phase cycle about 2.24 MHz to either side of the stationary channel. A direct diffraction integral tests the two-ray approximation. We give perturbations that restore a delay and distinguish this special fold from a generic one.

## The link between a bright pair and its timing

Near a fold, a source can have two highly magnified images close to one another. Spectral interference, the magnification and the separation of pulse copies are often used together to diagnose plasma lensing. Beniamini and Kumar [1] distinguish the relative phase from the group delay and derive a set of predictions for a one-dimensional Gaussian lens. Their generic near-fold product of magnification and group-delay splitting motivates asking when the leading delay can disappear.

Use a one-dimensional, static, cold, unmagnetized thin screen. Let $f=\nu/\nu_0>0$, $\lambda=f^{-2}$, and let $t_0$ set the unit of time. Write the dimensionless **phase delay** as

$$
P(x;y,\lambda)=\tfrac12(x-y)^2-\lambda\psi(x).
$$

Here $\psi$ is proportional to the electron column at the reference frequency in the chosen units. The phase in cycles is $\nu_0 t_0 f P$. Real rays satisfy

$$
y=g_\lambda(x)=x-\lambda\psi'(x).
$$

Differentiating the stationary phase in frequency at fixed $y$ gives the dimensionless **group delay**

$$
G=\frac{d(fP)}{df}=\tfrac12(x-y)^2+\lambda\psi(x).
$$

Thus $G=(x-y)^2-P$. The opposite signs of the plasma terms are essential [1, 2]. The pair considered here may be part of a larger image system.

## A criterion for a missing delay

The caustic moves with frequency [5]. At a fixed frequency assume $g'(x_c)=0$, $A=g''(x_c)>0$, and let $y_c=g(x_c)$. A local reflection handles the other sign. Write $x_+(y)>x_-(y)$ for the merging pair on the bright side, $d=x_+-x_-$ and $m=(x_++x_-)/2$. We write $\Delta G=G(x_+)-G(x_-)$ and similarly for $P$. Since each ray is stationary with respect to $x$,

$$
\frac{d}{dy}\Delta P=-d(y),\qquad
\Delta P(y)=-\int_{y_c}^y d(z)\,dz .
$$

Therefore the following identity holds throughout the regular two-branch interval adjoining the fold.

$$
\boxed{\Delta G(y)=2d(y)[m(y)-y]+\int_{y_c}^y d(z)\,dz .} \tag{1}
$$

In particular, the two group delays agree throughout this interval **if and only if**

$$
m(y)=y-\frac{\int_{y_c}^y d(z)\,dz}{2d(y)} . \tag{2}
$$

The second term is positive. The rays keep different phases even when the timing difference vanishes. Equation (1) uses positions at one frequency and a fold as the zero of the relative phase. Guo [3] obtains a related finite-band timing drift from separations at both band edges for general dispersion and consistent ray branches. Here the cold-plasma law and the shared fold endpoint determine the absolute pair splitting at one frequency.

### Generic and exceptional orders

Let $s=y-y_c$ and suppose the lens is smooth. The fold inverse has $d=D\sqrt{s}+O(s^{3/2})$, with $D=2\sqrt{2/A}$, and $m=x_c+m_1s+O(s^2)$. Expanding $g$ gives $m_1=-g'''(x_c)/(3A^2)$. The total absolute ray magnification of the pair is $\mu=dx_+/dy-dx_-/dy=d'(y)$ and hence $\mu\sim D/(2\sqrt{s})$. Dividing (1) by $d$ yields

$$
\frac{\Delta G}{d}
 =2(x_c-y_c)+(2m_1-4/3)s+O(s^2). \tag{3}
$$

For a nonzero deflection $x_c-y_c$, the split is of order $\mu^{-1}$. At a zero-deflection fold the first coefficient vanishes. Unless $m_1=2/3$, the leading order is then $\mu^{-3}$. Matching the midpoint at all orders through (2) can make the split identically zero. A zero-deflection fold requires both $\psi'(x_c)=0$ and $\lambda\psi''(x_c)=1$. It is a critical ray at a column minimum. It is isolated in frequency on its local fold branch, since the zero of $\psi'$ is isolated and fixes $\lambda$. Ordinary nonzero-deflection Gaussian folds do not satisfy this condition.

## An explicit smooth lens

At $f=1$, take $y_c=x_c=0$. Parametrize the screen by $t$ near zero and a shape constant $a$ via

$$
\begin{aligned}
x(t)&=t+a t^2,\\
\psi(x(t))&=\tfrac12 t^2+\tfrac{3a-1}{3}t^3
                       +\tfrac{a(a-1)}2t^4 .
\end{aligned}
$$

The coordinate is monotone on $|t|\le0.2$ for the examples here. Differentiation gives $\psi'(x(t))=t+(a-1)t^2$. The map at the reference frequency is $y=t^2$, so $d=2\sqrt y$, $m=ay$ and $\mu=1/\sqrt y$. The column is nonnegative on this patch for the stated examples and can be continued by a smooth cutoff outside the patch. A common column offset changes neither delay difference. This is a local construction and other images from an extension are allowed.

Take $a=2/3$. The midpoint satisfies (2). Direct substitution gives

$$
G(t)=t^2-t^4/18,\qquad P(t)=-2t^3/3+t^4/6.
$$

At every $0<y<0.04$, the pair $t=\pm\sqrt y$ has the same group delay but $\Delta P=-4y^{3/2}/3$. More generally

$$
\Delta G=4(a-2/3)y^{3/2}\qquad(f=1).
$$

Changing the shape to $a=0.68$ restores about 53.33 ns of splitting at $y=0.01$ for $t_0=1$ ms. The ray separation and pair magnification at that position stay unchanged.

## A spectral prediction away from the stationary channel

For $a=2/3$ put $K=(2+\lambda)/3$. The map becomes $y=(1-\lambda)t+Kt^2$. Define

$$
t_c=\frac{\lambda-1}{2K},\qquad
C=-\frac{(1-\lambda)^2}{4K},\qquad
h=\sqrt{(y-C)/K}.
$$

The two rays are $t_c\pm h$ while they remain inside the patch. Their separation is $d=2\lambda h/K$. Using (1), or subtracting the two group delays directly, gives

$$
\Delta G=d(\lambda-1)
  \left[\frac{\lambda(\lambda+5)}{6K^2}
            -\frac{4(y-C)}{9K}\right]. \tag{4}
$$

In particular the signed group delay crosses zero as the channel passes through $f=1$. Since $d(f\Delta P)/df=\Delta G$,

$$
f\Delta P(f)=\Delta P(1)
      -2\sqrt y(1-4y/9)(f-1)^2+O((f-1)^3).
$$

A locally constant shift due to the different stationary-phase indices of the rays does not affect this derivative. Setting the leading change in cycles to one gives the approximate fractional displacement

$$
|f-1|\simeq[2\nu_0 t_0\sqrt y(1-4y/9)]^{-1/2}.
$$

The ordinary reciprocal-delay formula for locally linear fringes cannot be extrapolated through a stationary channel. In the example $\nu_0=1$ GHz, $t_0=1$ ms and $y=0.01$, the pair magnification is 10 and the reference phase difference has magnitude about 1,333 cycles. The leading displacement is 2.241 MHz. Solving the exact two-ray phase equation gives 2.235 MHz below and 2.247 MHz above the reference frequency. These are displacements for one phase cycle, not necessarily distances from an intensity maximum at the central channel.

## Testing the ray prediction with a diffraction integral

The accompanying code integrates in the physical screen coordinate $x$ with a window $W$ isolating the local pair. It equals one for $|t|\le0.15$ and falls to zero at $|t|=0.20$ using a quintic taper. With $N=\nu_0 t_0$ the field convention is

$$
E(f)=e^{-i\pi/4}\sqrt{N f}\int W(x)e^{2\pi i N f P(x)}\,dx .
$$

For each ray use amplitude $|g_\lambda'(x)|^{-1/2}$, the stationary phase, and the extra factor $-i$ on the negative-curvature branch. At fractional offsets $0,\pm0.001,\pm0.002$, the absolute field error of the two-ray expression divided by $\sqrt{\mu}$ stays below $1.9\times10^{-5}$ against a 100,000-panel midpoint calculation. Comparing 50,000 and 100,000 panels changes the normalized result by less than $2\times10^{-8}$. This is a numerical convergence check on the local aperture. It does not establish an error theorem for all frequencies.

Nearer the actual fold the separate-ray approximation breaks down and uniform wave asymptotics are needed [4]. Radio coherence, source extent, scattering, magnetization, intrinsic spectral structure and unrelated images can obscure the pair. The example predicts a possible systematic failure of a delay-only search and a corresponding curvature signature. It makes no identification of a particular burst or claim that the precise cancellation is common.

## References

1. Beniamini & Kumar, [Correlated Signatures of Plasma Lensing in Fast Radio Bursts](https://arxiv.org/abs/2609.31842), §§3–4 and Table 1.
2. Jow & Pen, [Measuring lens dimensionality in extreme scattering events through wave optics](https://arxiv.org/abs/2110.07119), equations (5)–(7).
3. Guo, [Testing single-screen lensing with chromatic astrometry and delay drifts](https://arxiv.org/abs/2611.38098), equations (3)–(8) and discussion of merging branches.
4. Grillo & Cordes, [Wave Asymptotics and Their Application to Astrophysical Plasma Lensing](https://arxiv.org/abs/1810.09058), fold-caustic uniform asymptotics.
5. Shi & Xu, [Plasma microlensing dynamic spectrum probing fine structures in the ionized interstellar medium](https://arxiv.org/abs/2104.00940), §2.3, characteristic curves and frequency-dependent caustics.
