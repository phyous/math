# Does the physical horizon affect the proposed spin calculation?

**1 January 2027 · Numerical test and scope correction**

The [outside calculation](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/independent-ode-check-e44-and-slow-21-branch.md) agreed with the proposed formula through $e^{44}$. Its direct radial route assumes the continued ingoing boundary condition and the spin selection. Its reconstruction at fixed spins shares parts of our calculation. Agreement therefore leaves a physical question open. Can the horizon mix in the other radial solution? Testing two logarithmic resonances need not detect every homogeneous addition.

## A test at ordinary physical spins

We integrate the ingoing solution itself for the quadrupole. Set $M=1$, $h^2=1-a^2$, $\Delta=(r-1)^2-h^2$, $K=\omega(r^2+a^2)-ma$ and $\alpha=ima$. Write the spin $-2$ wave as $\Delta^2\exp(-i\int K/\Delta)\,H$. The radial equation in the conventions of [Castillo et al.](https://arxiv.org/abs/2611.30437) becomes

$$
\Delta H''+[6(r-1)-2iK]H'+(4-\lambda-10i\omega r)H=0 .
$$

Use the regular series at $1+h$, with $H=1$ there. The code diagonalizes the angular equation at each tested spin and frequency. It then integrates to the measurement radius, continues along the vertical complex ray and divides by the incoming solution's inverse-radius asymptotic series. On this ray the outgoing exponential decays relative to the incoming one. Overall phase at real $r$ drops out of the modulus.

For a separate prediction put $\theta=i\omega$. The angular eigenvalue is $4+10\alpha\theta/3+O(\theta^2)$, and $H=1+\theta H_1+O(\theta^2)$ at fixed radius. Substitution gives

$$
 H_1'=5/3+10G,\qquad
 \Delta G'+(6(r-1)+2\alpha)G=1,\qquad G(1+h)=1/(6h+2\alpha).
$$

This equation retains the physical horizon term. Its large-radius tail starts with $G=1/(5r)+(1/5-\alpha/10)/r^2+O(r^{-3})$. In the normalization of the [fixed-spin derivation](fixedproof/fixed-spin.md), the prediction for the incidence-normalized modulus $F=|R/W|/(\omega^4\Delta^2)$ is

$$
 \frac{\log(F(a,\omega,r)/F(-a,\omega,r))}{2\omega}
 \longrightarrow \frac{5ma}{9}+\int_r^\infty 10\,\operatorname{Im} G(v)\,dv .
$$

The $5ma/9$ term is the inverse incoming normalization. At fixed $Z=2i\omega r$ the first regular mass-free correction is $m[{}_1F_1(5;6;Z)-{}_1F_1(5;7;Z)]/9$ per unit $a\omega$. The ratio of the two algebraic incoming coefficients is $\Gamma(7)\Gamma(1)/(\Gamma(6)\Gamma(2))=6$, giving $-5m/9$ before inversion. The radial integral has the indicated sign because $\operatorname{Re}(iH_1')=-\operatorname{Im} H_1'$ and the normalization is at infinity. The integration to $10^7$ includes the leading tail $-ma/10^7$.

## What would falsify this local prediction?

Run `uv run --python 3.12 shooting.py` here. The [code](shooting.py) uses no projected wave, orbit or MST routine from the original calculation. It takes both signs of $a$, with $|a|=0.3,0.9$, $m=1,2$ and $r=2.2,7$. At all eight combinations the discrepancies decrease on halving $\omega$ from $2^{-8}$ through $2^{-12}$. The largest last discrepancy is below $5.8\times10^{-7}$ on our run. Moving the horizon starting offset from $0.11h$ to $0.16h$, taking angular cutoffs 18 and 26, using 17 and 24 inverse-radius corrections, increasing the terminal imaginary coordinate from $100/\omega$ to $147/\omega$ and tightening the tolerance together change the measured slopes by less than $1.6\times10^{-8}$. These are floating-point comparisons, without rigorous error bounds.

Omit the integral and the prediction has the wrong sign at all four smaller-radius points. For example, with $a=0.9,m=2,r=2.2$ the normalized slope is about $-0.182744$, against $+1$ without the response. The local boundary matters even where an argument later drops terms of lower spin degree.

This supports the first variation of the modulus. It does not test the full phase or prove that the horizon response drops out of every relevant highest-spin coefficient. That step still requires the [order counting](fixedproof/extension.md) and a justified reduction to the formal flux. Agreement at finite eccentricity orders does not establish uniform asymptotics of the original infinite mode sum. The proposed coefficient in Eq. B9 and the [conditional rule at arbitrary spin order](family/combined.md) remain distinct claims.
