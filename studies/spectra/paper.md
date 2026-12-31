## Abstract

Quasar absorption lines can test whether the proton-to-electron mass ratio differs between cosmic epochs. Wavelength calibration errors can imitate such a change. We give an exact worst-case error formula for a linearized centroid experiment with arbitrary shared laboratory offsets, a separate affine calibration drift per spectrum, a bounded residual calibration slope and bounded centroid errors. Two differences of line slopes at the endpoint redshifts attain the optimum. Even infinitely many intervening redshifts cannot improve this deterministic guarantee under the stated error model. For the eleven ground-state hydrogen-deuteride transitions in Malec et al. (2010), six centroids suffice at the benchmark error settings. The best guaranteed error rises from 0.983 to 139 parts per million if the Werner transition is removed and the affine drift is unrestricted. With a bounded drift it rises from 0.983 to 23.7. With a larger 28-line table the bounded-drift error is about 0.651 with or without this transition. These are design calculations, not measurements of cosmological variation.

## Measurement model

For transition $j$, let $\lambda_j$ be the nominal rest wavelength in angstroms and $K_j=d\log\lambda_j/d\log\mu$, with $\mu=m_p/m_e$. Write $k_j=299.792458K_j$ in m/s per part per million (ppm). In the usual small-shift model [1,2], a fractional change of $m_i$ ppm in the mass ratio at absorber $i$ contributes $k_j m_i$ in velocity. We adopt the molecular sensitivities as supplied, including the mass-scaling assumptions for hydrogen deuteride (HD).

Let $r_i=1+z_i$ and consider residual velocity observations

$$
 Y_{ij}=k_j m_i+\ell_j+a_i+b_i r_i\lambda_j
             +D_i(r_i\lambda_j)+e_{ij}.
$$

Each $\ell_j$ is an unknown laboratory offset common to all spectra. The velocity zero point $a_i$ is arbitrary. The calibration tilt satisfies $|b_i|\le M$, where $M$ may be infinite. The remaining function $D_i$ is $L$-Lipschitz in observed wavelength, and $|e_{ij}|\le E$. These bounds apply separately to each spectrum and permit correlated signs. The sampled wavelengths are nominal. Unresolved velocities, line saturation, blends and centroid extraction must be included in the error budget if present. We assume the transitions in one absorber trace a common velocity component.

Take the two endpoint redshifts $z_0<z_1$ and a finite list of distinct rest wavelengths observed at both endpoints. Intermediate systems may observe any subset of that list. The target is $d=m_1-m_0$. We allow arbitrary behavior in between, or impose that $m$ be affine in redshift with unknown intercept. Both cases give the same answer.

## Exact guaranteed error

Set $S=r_0+r_1$. For each distinct wavelength pair $P=(j,k)$ introduce

$$
 u_P=\frac{k_j-k_k}{\lambda_j-\lambda_k},\qquad
 h_P=LS+\frac{4E}{|\lambda_j-\lambda_k|}.
$$

When $M<\infty$ add a virtual pair with $u_*=0$, $h_*=MS$. Let $F_j=Y_{1j}-Y_{0j}$, $T_P=(F_j-F_k)/(\lambda_j-\lambda_k)$ and $T_*=0$.

**Theorem.** The smallest possible worst-case absolute error of any estimator is

$$
 R=\min_{P,Q:\,u_P\ne u_Q}\frac{h_P+h_Q}{|u_P-u_Q|}.
$$

An empty minimum means unbounded error. Otherwise an optimal estimator is $(T_P-T_Q)/(u_P-u_Q)$ for a minimizing pair. It uses at most four lines at each endpoint.

**Upper bound.** The shared laboratory terms cancel in $F$. Writing $b=b_1r_1-b_0r_0$, every secant satisfies

$$
 |T_P-du_P-b|\le h_P .
$$

The virtual pair enforces $|b|\le MS$. Subtracting any two secants proves the stated guarantee. It remains to show that the individual error bounds can conspire against *every* estimator.

**Matching lower bound.** Seek a zero-data example with $d=R$. The intervals $[R u_P-h_P,R u_P+h_P]$ overlap pairwise by definition of $R$, and hence have a common point $b$. The empty-minimum case permits any positive proposed $R$ by the same reasoning. Set $y_j=Rk_j-b\lambda_j$. For every $j,k$,

$$
 |y_j-y_k|\le LS|\lambda_j-\lambda_k|+4E.
$$

Define a real function $q(x)=\min_j(y_j+2E+LS|x-\lambda_j|)$. This finite lower envelope is $LS$-Lipschitz. At a data point $y_j-2E\le q(\lambda_j)\le y_j+2E$, so there exist $|e_j|\le2E$ with

$$
 Rk_j=b\lambda_j+q(\lambda_j)+e_j .
$$

For an intermediate absorber put $t_i=(z_i-z_0)/(z_1-z_0)$ and $c_i=[t_i r_1-(1-t_i)r_0]/S$. Define the nuisance term

$$
 N_{ij}=c_i[b\lambda_j+q(\lambda_j)]+(t_i-1/2)e_j .
$$

Since $|c_i|S\le (1-t_i)r_0+t_i r_1=r_i$, both the affine coefficient in observed wavelength and the Lipschitz budget are respected. The centroid contribution is bounded by $E$. The identity $N_{ij}-N_{0j}=t_i Rk_j$ follows by subtraction.

Choose $m_i=t_iR$, the common laboratory terms $\ell_j=N_{0j}$, and spectrum-specific nuisances $-N_{ij}$. All observations vanish. Reversing all signs gives the same data with $d=-R$. At least one of these cases incurs error $R$ for any estimator at zero data. This proves the theorem, even with arbitrarily many intermediate systems and an affine signal. The deterministic conclusion would change if independent noise were averaged statistically or calibrations shared additional structure.

## An HD design from published wavelengths

Use the eleven ground-state HD entries of Malec et al. [1, Table 2], including Lyman L0R0 through L9R0 and Werner W0R0. All numbers used in the calculation are in the accompanying program. This is a fixed historical benchmark. For new observations, update the spectroscopic data and uncertainty budget using current compilations such as [2].

From Kosenko et al. [3, Table 2], take the nine sightlines with listed HD redshifts between 2.3 and 3.1 and the stronger listed component for J0812+3208. The endpoints are J1232+0815 at 2.3377 and J2100−0641 at 3.09149. We use their redshifts for a proposed experiment. We have not established that every listed line is usable in the observed spectra.

Choose $L=0.2$ m/s per angstrom and test several independent values of $E,M$. Whitmore and Murphy [4] found typical long-range slopes around $\pm200$ m/s per 1,000 angstroms. That motivates an order of magnitude. A measured long-range slope supplies no guarantee on residual short-range behavior. In particular the two separate slope budgets in our model can add.

| Centroid error $E$ (m/s) | Tilt cap $M$ (m/s per angstrom) | All 11 lines (ppm) | Lyman only (ppm) |
|:--|--:|--:|--:|
| 0 | unrestricted | 0.626 | 116.06 |
| 1 | unrestricted | 0.983 | 139.23 |
| 1 | 0.2 | 0.983 | 23.72 |
| 1 | 0 | 0.950 | 12.16 |
| 10 | unrestricted | 4.204 | 256.50 |
| 10 | 0.2 | 4.204 | 27.84 |

At $E=1$ with unrestricted tilt the optimum uses

| Transition | Rest wavelength | $K$ | Weight on $F_j$ (ppm per m/s) |
|:--|--:|--:|--:|
| L8R0 | 1011.46180 | 0.0319 | 0.05045990 |
| L9R0 | 1001.89413 | 0.0353 | 0.03900960 |
| W0R0 | 1007.29020 | $-0.0039$ | $-0.08946951$ |

Weights are rounded here. The two Lyman lines bracket the Werner wavelength while their sensitivities differ sharply from the Werner value. An affine calibration cancels in the resulting contrast. The six nominal observed wavelengths fall between 3344.02 and 3375.96 angstroms at the first endpoint and between 4099.24 and 4138.39 at the second.

The observational obstacle is real. The $z\simeq2.34$ study [5] lists ten HD transitions, including W1R0 and nine that overlap the older list. Those nine are L1R0 through L8R0 and W0R0 among the HD transitions used, without L9R0. Restricting both endpoints to those nine lines raises the benchmark radius to 1.478 ppm. Whether any line meets the assumed error depends on saturation, blending, wavelength coverage, laboratory inputs and exposure quality.

## Falsification and scope

The program enumerates all secant pairs using rational arithmetic. It constructs zero-data adversaries at the exact radius and verifies every line constraint over the nine redshifts. Increasing the radius by one part in a million makes the slope intervals disjoint. Independently, we evaluate the chosen linear contrast against the largest allowed calibration term by summing the absolute cumulative weights times the consecutive wavelength gaps. This is exact because a Lipschitz function can choose its slope sign independently on each gap.

For $E=1$ and unrestricted tilt, the same worst-case radii also hold with *known* laboratory centers. Applying the envelope argument separately to one row replaces $S$ by $r_i$ and $4E$ by $2E$. The two rows have the same minimizing secants, so their separate radii sum to the reported joint radius. Opposite hidden endpoint shifts with no laboratory offsets and linear interpolation of their nuisance terms attain it.

A further test perturbs each $K_j$ by up to 0.00015, comparable to the typical scale discussed in [1]. Bounding each difference of secants by its absolute coefficient sum encloses the reoptimized eleven-line radius in $[0.9755,0.9914]$ ppm and the Lyman-only radius in $[88.63,205.90]$ ppm. This tests conditioning of the design, assuming the perturbed sensitivities are then known. It does not bound bias from using wrong coefficients. Lean checks secant cancellation, the overlap inequalities and the algebra and budget of the hidden histories.

The value of Werner lines for breaking calibration degeneracies is explicit in Malec et al. [1, §4.2.2]. The added results here are the sharp deterministic bound, a construction showing why intervening redshifts alone need not improve it, and the resulting minimal contrast for this HD list. The unrestricted-tilt comparison lets the adversary use large slopes, which explains the importance of the bounded-tilt controls. No evidence for a change in $\mu$ or an achieved instrumental precision follows.

## Checking a larger line list

We used the [spectro file named Table 3](https://github.com/balashev/spectro/blob/5c5fe95d8d54177f771fca17c6f4202c6ad758d6/data/H2/Table3_HD_Lyman_Werner_transitions.dat) at the indicated commit. The header gives the three source sets and coefficient conventions consistent with [Ubachs et al. §3](https://arxiv.org/abs/1812.03628). The `labels.csv` file contains just the 28 ground-state labels, wavelengths and sensitivities needed for `hd_lines.py`. The electronic CDS original was unavailable. This is a sensitivity test with a public secondary copy. It does not certify that the file and journal table agree byte for byte.

We kept the same endpoints, the 1 m/s worst-case centroid error, residual slope 0.2 m/s per ångström, and arbitrary shared line offsets. We recomputed the limiting pair of secants with exact fractions for the given decimal numbers. For each case the allowable common slope interval shrinks to a point at the stated optimum and becomes empty on increasing the answer by a factor 1.00001. The table gives worst-case radii in parts per million.

| HD ground-state lines allowed in both spectra | Tilt cap 0.2 | No cap |
|---|---:|---:|
| Same eleven labels as in the paper with updated numbers | 0.98270 | 0.98270 |
| Same ten Lyman labels, dropping W0 | 23.64590 | 131.55100 |
| Nine old labels also in Daprà et al. | 1.47639 | 1.47639 |
| All ten labels in Daprà et al. including W1 | 1.47639 | 1.47639 |
| All 28 R(0) labels in the file | 0.65119 | 0.65119 |
| All 28 except W0 | 0.65119 | 0.65119 |
| All 22 Lyman R(0) labels | 13.91003 | 13.91003 |

On the small list L8, L9 and W0 still win. On the expanded list the best comparison uses L13 with W2 and L15 with W3, leaving out W0. [Daprà et al., Table 2](https://arxiv.org/abs/1611.05191) have ten HD labels in the lower-redshift system, nine in common with Malec. No availability at both endpoints, blending tolerance, near-UV throughput, accuracy of the sensitivities or 1 m/s precision follows. The mathematical result concerns the deliberately worst-case model. It is not a measurement of the proton-to-electron mass ratio.

## References

1. A. L. Malec et al., [Keck telescope constraint on cosmological variation of the proton-to-electron mass ratio](https://arxiv.org/abs/1001.4078), Table 2 and §4.2.2.
2. W. Ubachs et al., [H$_2$/HD molecular data for analysis of quasar spectra in search of varying constants](https://arxiv.org/abs/1812.03628), definitions and molecular line list.
3. D. N. Kosenko et al., [HD molecules at high redshift](https://arxiv.org/abs/2103.10676), Table 2.
4. J. B. Whitmore and M. T. Murphy, [Impact of instrumental systematic errors on fine-structure constant measurements with quasar spectra](https://arxiv.org/abs/1409.4467).
5. M. Daprà et al., [Constraint on a varying proton-to-electron mass ratio from H$_2$ and HD absorption at redshift 2.34](https://arxiv.org/abs/1611.05191), fitted transition list.
