# Supplement · exact values at the dispersive center

Use the [same band model and normalization](README.md). At E=1 the two quartics meet throughout a surface. The crossing warrants care when taking velocities. Each quartic has a simple root in its local labeling at the surface. Its derivative is well defined even though the full determinant has a double zero.

At this center the per-site quantities satisfy

$$
\rho(1)=\frac{\sqrt3}{3\pi^2},\qquad
G(1+i0)=\frac19-\frac{i\sqrt3}{3\pi},\qquad
\tau(1)=\frac{2\,\operatorname{artanh}(\sqrt3/2)-\sqrt5\,\operatorname{artanh}(\sqrt{3/5})}{6\pi^2}.
$$

[Varma and Monien, §III](https://arxiv.org/abs/1211.5666) discuss the nonzero DOS at their energy 1/2. [Nasr and Maillard, §10, Eq. 37](https://arxiv.org/pdf/2608.28141v3#page=24) give the real part 1/9. The new calculation here supplies the full boundary value and a transport analogue. Priority has not been independently established.

## Reduction to a simplex

Set s=E−1, xᵢ=2cos(kᵢ/2), aᵢ=4−xᵢ²=4sin²(kᵢ/2). Under uniform momentum the aᵢ have independent densities 1/[π√(aᵢ(4−aᵢ))] on (0,4). At s=0 both factors reduce to D=∑aᵢ−3. On the resulting simplex each xᵢ²≥1 and |Dₛ|=|x₁x₂x₃|. Consequently both factors have local analytic branches with opposite slopes. At least one component of the momentum gradient is nonzero everywhere on the surface. Coarea for each branch is regular there, and the two contributions add.

In the delta formula for either band use δ(E−λ)=|Dₛ|δ(D). The derivative cancels the factors √(4−aᵢ). The factor two for the two bands combines with the per-site denominator 12 to give

$$
\rho(1)=\frac{1}{6\pi^3}\int_{a_i>0}\delta(a_1+a_2+a_3-3)
\frac{da_1\,da_2\,da_3}{\sqrt{a_1a_2a_3}}.
$$

The Dirichlet integral equals √3·Γ(1/2)³/Γ(3/2)=2π√3. For the convention G(z)=∫ρ(E)/(z−E)dE, the imaginary part is −πρ(1). The dispersive principal value is zero by reflection. The flat states of weight 1/3 at −2 give 1/9.

## Velocity weighting

Implicit differentiation in the third momentum coordinate gives

$$
v_3^2=\frac{4\sin^2 k_3}{x_1^2x_2^2x_3^2}
=\frac{a_3}{(4-a_1)(4-a_2)}.
$$

In the simplex integral fix t=a₃. The sum a₁+a₂=3−t yields

$$
\frac{1}{(4-a_1)(4-a_2)}
=\frac{1}{5+t}\left(\frac{1}{4-a_1}+\frac{1}{4-a_2}\right).
$$

Either term without 1/(5+t), integrated against da₁/√(a₁a₂), gives π/[2√(1+t)] by a₁=(3−t)sin²θ. This leaves

$$
\tau(1)=\frac1{6\pi^2}\int_0^3\frac{\sqrt{t/(1+t)}}{5+t}\,dt.
$$

With u=√(t/(1+t)) the integrand becomes 2/(1−u²)−10/(5−4u²), integrated from 0 to √3/2. This proves the stated value.

## Direct check at degeneracy

Run `uv run --python 3.12 center.py`. The script uses the twelve-site Hamiltonian. At each sampled point on the center surface it projects the velocity operator ∂H/∂k₃ onto the two-dimensional eigenspace at energy 1 and diagonalizes the resulting Hermitian matrix. Taking the diagonal in an arbitrary eigenbasis at the degeneracy would give basis-dependent, generally incorrect answers.

The coarea quadrature uses first-octant parameters sin(kᵢ/2)=(√3/2)(sin U, cos U sin V, cos U cos V)ᵢ with U,V in [0,π/2]. The projected Jacobian for k₁,k₂ is 3cos²U cos V/[cos(k₁/2)cos(k₂/2)]. The eigenvalue slopes enter as inverse absolute speeds for the DOS and as absolute speeds for the transport density. The resulting 24- and 32-point tensor Gauss checks agree with ρ(1)=0.0584978126505152 and τ(1)=0.00552070451006549 to absolute error below 2×10⁻¹⁶. This verifies the derivative and normalization numerically, and uses the analytic surface to choose the quadrature nodes.
