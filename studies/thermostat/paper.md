## Abstract

In the FaIR experiment of Jansma, all fourteen Shapley values for cumulative temperature above 2 K can be recovered from **17 raw temperature trajectories**, including the baseline. The model response is nearly additive. Applying the threshold after reconstruction preserves a small 14-way term of about 0.039 K-years, just 0.028% of the total in the reference scenario. We prove a separation between two observation models. When the annual response lies in a known interaction span of dimension $d$, exact attribution generically needs $d$ raw trajectories even with adaptive queries. For a forest of pair interactions a single year satisfying an explicit separation condition certifies the lower bound on the given input. The published scenario meets this test. With only the integrated exceedances available, $2^n-1$ answers can be necessary even for additive temperatures. We validate the reconstruction against 49,152 direct FaIR trajectories across three scenarios. The largest annual error for the 17-run design was below $5\times10^{-15}$ K. These are results about a specified experiment and its data requirements.

## 1. The experiment and the question

[Jansma, §6, equation (29)](https://arxiv.org/abs/2609.11948v1) compares methods for separating the effects of fourteen climate forcings. For a coalition $S$ of the switches let $T_t(S)$ be the raw global surface temperature output in year $t$, with all other switches at baseline. Let

$$
 Y_t(S)=T_t(S)-T_t(\varnothing),\qquad
 v(S)=\sum_t w_t [Y_t(S)-H]_+,\quad [z]_+=\max(0,z).
$$

Here $H=2$ K. For 1750 through 2100 the annual weights $w_t$ are one year except at the endpoints where they are half a year. A contribution in K-years measures both duration and amplitude. For $n$ switches we seek the Shapley vector

$$
 \phi_i(v)=\frac1n\sum_{S\subseteq[n]\setminus\{i\}}
 \frac{v(S\cup\{i\})-v(S)}{\binom{n-1}{|S|}}.
 \tag{1}
$$

Equivalently this is the mean change at switch $i$ in a random permutation. Hence the vector sums to $v([n])-v(\varnothing)$ and is linear in $v$. The monomial $\prod_{j\in A}x_j$, with $x_j=1_{\{j\in S\}}$ and $A\ne\varnothing$, pays $1/|A|$ to each of its members by the probability of coming last among them.

The paper identifies the Shapley interpretation of climate factor separation. Its exact benchmark used $2^{14}=16{,}384$ model trajectories. Its reversal-paired sample of 50 permutations used a median 546 distinct trajectories and had median maximum absolute factor error 0.52 K-years over 200 trials. Our question is whether one can retain exactness while using even fewer runs **when each run returns the temperature history**. We count simulated coalitions, including the reference, regardless of batching. We still evaluate (1) on all $16{,}384$ reconstructed scalars. We make no claim of an equal reduction in execution time or in the number of arithmetic operations.

## 2. What is linear in this experiment?

Use the configuration in the [replication notebook at revision b802e53](https://github.com/AJnsm/climate_shapley_values/blob/b802e53e890f53b0b9955557c5b9e71184977e4a/fair_shapley_sampling.ipynb) and FaIR 2.3.0. Denote the switches for atmospheric concentrations of carbon dioxide, methane and nitrous oxide by $c,m,b$ respectively. The remaining eleven switches supply prescribed effective radiative forcings. Off means a constant 1750 concentration or zero forcing anomaly. The gas concentrations at each date have two possible values each, irrespective of other switches.

**Proposition 1.** In exact arithmetic the resulting temperature at every date has the form

$$
 T_t(x)=a_{\varnothing,t}+\sum_{i=1}^{14}a_{i,t}x_i
                      +p_t c b + r_t m b .
 \tag{2}
$$

**Proof.** In [the Meinshausen formulation used here](https://github.com/OMS-NetZero/FAIR/blob/v2.3.0/src/fair/forcing/ghg.py#L222-L265), with concentrations $C,M,B$ and fixed reference values, the three gas forcing expressions, up to fixed scaling and offsets, have forms

$$
 \begin{aligned}
  &(f(C)+u\sqrt B)\log(C/C_*),\\
  &(v\sqrt M+w\sqrt B+d)(\sqrt M-\sqrt{M_*}),\\
  &(e\sqrt C+j\sqrt B+k\sqrt M+l)(\sqrt B-\sqrt{B_*}).
 \end{aligned}
$$

Here $f$ is a piecewise function of $C$ alone. Every univariate function of a switch is affine on its two values. The only possible pair products are $cb$ and $mb$. In particular the sum of the two overlaps in the third line produces no three-gas product. The eleven other forcings add only single-switch terms. All forcing coefficients and efficacies are fixed.

The [FaIR update](https://github.com/OMS-NetZero/FAIR/blob/v2.3.0/src/fair/fair.py#L1570-L1605) applies fixed linear feedback and sums the forcings before the [linear energy balance step](https://github.com/OMS-NetZero/FAIR/blob/v2.3.0/src/fair/energy_balance_model.py#L440). In this setting the initial state is common and stochastic forcing is disabled. Any diagnostic emissions calculation leaves the prescribed concentrations unchanged. The other forcings are supplied as histories, with no calculation from changing emissions or chemistry. Induct on time in the state update $z_{t+1}=A z_t+u F_{t+1}$, absorbing any common linear feedback into $A$. This proves (2).

Thus simulate the empty coalition, the fourteen singletons and the pairs $cb,mb$. The baseline and singleton differences give the first fifteen coefficients. For example

$$
 p_t=T_t(\{c,b\})-T_t(\{c\})-T_t(\{b\})+T_t(\varnothing).
$$

This determines all annual histories and hence *any* downstream functional of those histories once its definition is supplied. In particular no approximation to the positive part is required. One can change the threshold or time window without a further simulation. A guarantee based only on a completely arbitrary three-gas table and eleven additive inputs would instead need eight gas trajectories and eleven additional singletons for reconstruction.

## 3. What an exact algorithm has to observe

The next question is statistical design with the equations hidden. The user of the model knows a linear space $\mathcal V$ of possible per-date responses on the cube. It has dimension $d$ and contains the constant and all singleton functions. A raw query chooses a coalition and receives its entire trajectory. The coefficient vectors may vary freely from year to year. A method must be exact for **every** such set of trajectories. Inputs and answers are ideal real numbers. A separate scalar query model supplies only $v(S)$. Take $H>0$ and at least one positive time weight.

**Theorem 2.** With raw queries $d$ trajectories suffice and are necessary on all inputs outside a finite union of proper affine hyperplanes. If the baseline is already supplied, the count of additional trajectories is $d-1$. With scalar queries the worst-case answer is $2^n-1$, even if $\mathcal V$ contains only constants and singletons. The lower bounds allow adaptive choices and randomization with zero error.

**Proof.** For the upper bound choose a full-rank set of evaluation rows of a basis of $\mathcal V$. Such rows exist by independence of the functions. A supplied baseline gives a nonzero evaluation row that can be extended to a basis. With scalars take all nonempty masks, since $v(\varnothing)=0$.

For the raw lower bound fix a positive-weight date. For each possible deficient nonempty set of queried rows, choose a fixed nonzero $f\in\mathcal V$ vanishing on those rows, including the baseline row if supplied. Then $g=f-f(\varnothing)$ is nonzero and zero at the empty coalition. Perturb the raw response at this date only, by $\lambda f$. The same replies force the same transcript. For each $S$ with $g(S)\ne0$, the contribution at $S$ changes slope at

$$
 \lambda_S=(H-Y_t(S))/g(S).
$$

Outside finitely many proper affine hyperplanes all these locations are distinct. Indeed equality for two different nonempty masks imposes a nontrivial equation on the singleton coefficients since their distinct binary vectors cannot be proportional. At any one of the resulting breakpoints the vector slope jumps by $w_t|g(S)|\phi(1_S)$, where $1_S$ denotes the function supported on the single mask $S$ with value one there. This vector is nonzero by (1), using any member of $S$. The Shapley result therefore cannot be constant along the line. Taking the finite union over deficient query sets proves the assertion. With no observations one can vary the attribution of a singleton directly.

For the scalar bound, answer every query by zero. Fix any nonempty unqueried mask $A$ of size $k$. At one date give each member effect $H/(k-1/2)$ and each nonmember its negative. All remaining dates have zero anomalies. For $S$ the excess before clipping is

$$
 \frac{H}{k-1/2}\left(\frac12-|S\mathbin{\triangle}A|\right).
$$

Only $A$ has positive value. Its contribution to (1) is nonzero, while every queried scalar agrees with the all-zero case. This proves the scalar lower bound even with a single useful date and additive temperatures.

For a randomized exact method, a positive probability of fewer queries at a fixed input implies a fixed deficient set with positive probability, because there are only finitely many sets. Choose one alternative input for that set and couple the random seeds. On that event the outputs must agree, contradicting almost sure correctness on the two inputs. This also applies to the next theorem.

## 4. Certifying the lower bound at a specified input

A generic statement need not describe an actual numerical experiment. The following check uses only strict inequalities at one date.

**Theorem 3.** Let $\mathcal V$ have the basis $1,x_i,x_i x_j$ for the $n$ singletons and the edges of a given forest. Suppose that at one positive-weight date every coalition containing a particular factor $C$ is strictly above threshold and every other coalition is strictly below it. On this input an exact method for the full span needs all $d=1+n+|E|$ raw queries, or $d-1$ additional queries with a supplied baseline.

**Proof.** As above perturb along an invisible direction $f$ in one year and write $g=f-f(\varnothing)$. If the output is unchanged for all $\lambda$, both extreme slopes vanish. The slope at large positive $\lambda$ is proportional to $\phi([g]_+)$. At large negative $\lambda$ it is proportional to $-\phi([-g]_+)$. Their sum gives $\phi(g)=0$ after dividing out the date weight. The singleton coefficients are therefore fixed by the edge coefficients, since a pair pays half to either member. We get

$$
 g=\sum_{ij\in E} b_{ij}\left(x_i x_j-\frac{x_i+x_j}{2}\right).
$$

At $\lambda=0$ the derivative is proportional to $\phi(x_Cg)$ by the assumed strict inequalities. Ignore component $C$ in this vector. For an incident edge $Ci$ the column of $b_{Ci}$ is $e_i/4$, where $e_i$ is the corresponding unit vector. For a disjoint edge $ij$ it is $(e_i+e_j)/12$. Indeed the latter coefficients are $1/3-1/4$ from a triple and a pair. The column matrix is obtained from the unsigned incidence matrix by deleting row $C$ and multiplying its columns by positive constants.

Its columns are independent. Any nonempty forest with an edge has a leaf other than $C$ in a nontrivial component. The row at that leaf forces the coefficient of its only edge to vanish. Remove the edge and repeat. Hence $g=0$, contradicting the construction. This proves the theorem. The same proof works whenever the row-deleted incidence matrix has full column rank.

The condition identifies **inputs at which** the lower bound holds. It is not side information promised on every possible input. The proof compares with other members of the span that may violate it. In particular it uses large excursions along the null direction. If one is given the forcing histories, governing equations, parameters and numerical solver, direct computation can replace queries. We assert no lower bound in that setting, nor for the smaller collection of physically realizable histories.

In SSP5–8.5 the two edges join nitrous oxide to carbon dioxide and to methane. In the reconstructed table at 2066, the maximum anomaly when carbon dioxide is held at 1750 is 1.5933 K, while the minimum when its concentration follows the scenario is 2.4029 K. In fact the separation at 2 K holds in every year from 2059 to 2100. Thus the observed 17-run input satisfies this stronger certificate for the span. Its raw empty trajectory reaches about $-0.00579$ K in this implementation. Setting its *anomaly* to zero does not supply its raw values.

## 5. A second design for noisy trajectories

The minimum count need not give stable extrapolation. Here is a balanced 24-run alternative. Write each singleton as a sign $z_i=2x_i-1$, and let $\chi(x)$ contain the constant, the fourteen signs and the two sign products $z_c z_b,z_m z_b$. The span is unchanged. An orthogonal design with $m_0$ runs has matrix $X$ of these rows satisfying $X^T X=m_0 I$. Estimate the centered-basis coefficients each year by $X^T T/m_0$.

No smaller orthogonal design exists for this span. The 17 columns require at least 17 rows. All nonempty products on the three gas signs have mean zero by orthogonality, including the triple from $z_c z_b$ against $z_m$. Expanding the eight gas cell indicators shows that every cell has exactly $m_0/8$ runs. Hence $m_0\ge24$.

For existence, take a normalized Hadamard matrix $H_{12}$ of order 12. The replay builds one by bordering an eleven-by-eleven array with ones, using $+1$ for differences $1,3,4,5,9$ modulo 11 and $-1$ otherwise, and verifies the Gram matrix in integers. Form the two-by-two Hadamard matrix tensored with $H_{12}$. With columns numbered from zero, use $1,2,12$ for $c,m,b$, columns 3 through 11 and 15,16 for the other eleven signs. The gas products are columns 13 and 14. All 17 required columns, including the constant, are orthogonal.

Under independent mean-zero errors of common variance $\sigma^2$ across runs at a fixed date, the design minimizes the worst variance of a linear unbiased estimator of a raw temperature among all designs of this size. Indeed for any full-rank sign design the least-squares variance of a prediction at $x$ is $\sigma^2\chi(x)^T(X^T X)^{-1}\chi(x)$. Any other linear unbiased weight vector differs from the least-squares one by an orthogonal vector. On averaging over all masks the variance is $\sigma^2\operatorname{tr}((X^TX)^{-1})$, at least $17\sigma^2/m_0$ by Cauchy–Schwarz and the fixed trace $17m_0$. Orthogonality achieves equality for every mask. This is a design result for raw outputs. The threshold can bias a plug-in estimate in the presence of noise.

A distribution-free bound also follows. At each date let the vector of errors on the 24 raw observations have root mean square at most $\epsilon$. An anomaly uses feature difference $\chi(x)-\chi(0)$, with squared norm at most 60. At most 15 nonconstant signs can change, since flipping all singletons preserves both pairs. The bound is attained by flipping every switch except $b$. Orthogonality gives an error at most $\sqrt{60}\epsilon$ by Cauchy–Schwarz. The positive part is 1-Lipschitz. By (1) any attributed share then has error at most $2\sqrt{60}\epsilon\sum_t w_t$ relative to the noiseless model in the span.

## 6. Numerical tests

The primary comparison used the published SSP5–8.5 experiment. Two further tests used SSP2–4.5 and SSP1–2.6 with the same factors and configuration. For each scenario we ran the 17 and 24 designs separately. We also integrated all $16{,}384$ coalitions directly per scenario, including those in each design. There is no regression fit or tuning on the control table. All three runs used World data from RCMIP v5.1.0. The table reports the maximum over masks and 351 dates for each raw-temperature comparison, and the largest attribution difference for the 17-run design over all fourteen factors and thresholds 1.5, 2, 3 and 4 K.

| Scenario | Annual gap, 17 (K) | Annual gap, 24 (K) | Share gap (K-years) |
|:--|--:|--:|--:|
| SSP5–8.5 | $4.45\times10^{-15}$ | $6.22\times10^{-15}$ | $2.85\times10^{-14}$ |
| SSP2–4.5 | $3.11\times10^{-15}$ | $3.56\times10^{-15}$ | $8.00\times10^{-15}$ |
| SSP1–2.6 | $2.67\times10^{-15}$ | $3.11\times10^{-15}$ | $1.43\times10^{-14}$ |

Entries are rounded up for this run. Floating-point discrepancies can depend on hardware and summation order. The prespecified acceptance tolerances were $10^{-10}$ K and $10^{-7}$ K-years, with 0.015 K-years for comparison to the three rounded published targets below. The control computation used half-weight endpoints and differences of layer totals. Specifically the coefficient of $v(S)$ for $|S|=k$ and $i\in S$ is $1/(n\binom{n-1}{k-1})$ and otherwise $-1/(n\binom{n-1}k)$. The 17-run calculation evaluated (1) by paired differences. The 24-run calculation had maximum share discrepancy below $3\times10^{-14}$ K-years across all trials.

At 2 K the primary total is 141.2975 K-years. The carbon dioxide and methane shares are 126.8072 and 17.4541 K-years. These match the reported 141.30, 126.81 and 17.45 at their stated precision. The sum of singleton responses is 108.8469. Treating the scalar responses as additive would miss 32.4506 K-years. Omitting only the carbon dioxide overlap, only the methane overlap, or both from (2) gives the following errors.

| Scenario | Largest share error without $cb$ | Without $mb$ | Without both | Total bias without both |
|:--|--:|--:|--:|--:|
| SSP5–8.5 | 0.349 | 0.350 | 0.699 | +1.722 |
| SSP2–4.5 | 0.221 | 0.238 | 0.460 | +1.136 |
| SSP1–2.6 | 0.126 | 0.122 | 0.248 | +0.612 |

All entries are in K-years. These tests delete the pair coefficients with every other fitted value in (2) fixed. Even a model adding the **temperatures** correctly for every isolated forcing has a detectable error if it omits the overlap terms.

Two further diagnostics explain why an exact scalar shortcut based on low order would be inappropriate.

* The alternating sum $\sum_S(-1)^{14-|S|}v(S)$ at 2 K under SSP5–8.5 is about 0.038978 K-years. This is the coefficient of the full 14-way product. A second computation rounded the stored inputs to $10^{-12}$ K and used only integer temperature arithmetic and rational Shapley weights. Conditional on $b$, each trajectory is a baseline difference plus at most thirteen differences, so the rounding error is at most $14\times10^{-12}$ K per anomaly. Even summing the errors over all years and masks gives less than $0.000081$ K-years for the alternating sum. This proves nonvanishing for the decimal trajectory reconstruction. A rigorous arithmetic error bound on the original FaIR simulator is outside this test.
* For SSP2–4.5 at 4 K, the all-on simulation has zero integrated exceedance. Yet 136 of the 16,384 combinations have positive exceedance, reaching about 4.56 K-years. The sum of absolute shares is about 0.072 K-years and their signed sum is zero. These are contributions under the specified switch experiment. They do not assert independent physical feasibility of every coalition.

## 7. Scope, comparisons and replication

The two experiments in Theorem 2 differ in what the simulator returns. Work on exact recovery from scalar games, including [Uribarri and Matakos, Theorem 1](https://arxiv.org/abs/2612.00325v1), studies restrictions on the interaction order of that scalar. Those bounds do not apply by treating the annual order in (2) as the order after thresholding. Conversely the unrestricted scalar all-coalitions bound alone would not imply our lower bound for exceedances of additive histories. The distinction is that this restricted nonlinear class already contains games supported on each separate nonempty mask. [Zhou, Mee, Hamers and Zheng (2025)](https://doi.org/10.1080/01621459.2025.2529027) already connect Shapley values with two-level factorial effects and, under conditions on the scalar game, recover shares exactly from a fractional design. Their abstract reports fewer than $4n^2-4$ evaluations in that setting. Here each query returns a whole trajectory. We exploit a known span **before** applying a nonlinear threshold. This is a different source of information, so the smaller run count is not a direct improvement on that scalar-query guarantee. Experimental designs for selected pair interactions are established, for example [the treatment of selected interactions in the fractional factorial design literature](https://doi.org/10.1007/b105081_7). The orthogonal matrix and interpolation are tools. The results here are the observation bounds, their checkable lower-bound condition and their application to the specified climate configuration. We do not claim a new Shapley identity or a revision to Jansma's estimates.

The argument requires prescribed concentrations, forcing histories independent of the gas calculation, fixed energy balance dynamics and the indicated gas overlap structure. Emissions-driven feedback, changing ocean parameters, endogenous aerosol chemistry or a different radiative transfer law require a new analysis of the response space. A strong numerical fit to a few trajectories would not prove exactness in a different model. The scenarios are conditional model inputs. Quantities in this study do not measure observed warming or its uncertainty.

**Offline replay.** Run the [primary calculation](https://github.com/phyous/math/blob/main/studies/thermostat/check.py) and the [integer reconstruction](https://github.com/phyous/math/blob/main/studies/thermostat/challenge.py) on the three archived sets of 17 series. The offline scripts do not run all 49,152 simulations. They compare the reconstructions to saved control summaries and 17 additional simulated trajectories per scenario. These probes use the bitwise complements of the training masks within fourteen bits. They are disjoint from the training masks, and complementing signs preserves column rank, so these probes span the fitted space too. The offline test checks them directly, including dates and mask order. These validation runs are additional checks on the simulator experiment. They are unnecessary for reconstruction given the assumed span. For new controls, use the full simulation below. Each first column is year. Following column names encode the coalition as an integer with the low bit representing carbon dioxide, then methane, nitrous oxide, aerosol–radiation interactions, aerosol–cloud interactions, tropospheric ozone, stratospheric ozone, land use, absorbing particles on snow and ice, stratospheric water vapour, contrails, other well-mixed greenhouse gases, solar and volcanic forcing. The JSON files store the reference vectors, floating comparison errors and ablations. The second calculation conditions on the nitrous oxide switch, extends an additive table on each face by doubling, and accumulates exact rational Shapley values for the rounded inputs. It does not re-run the simulator.

**Fresh experiment.** The [simulation program](https://github.com/phyous/math/blob/main/studies/thermostat/simulate.py) takes two local RCMIP v5.1.0 files, [annual radiative forcing](https://rcmip-protocols-au.s3-ap-southeast-2.amazonaws.com/v5.1.0/rcmip-radiative-forcing-annual-means-v5-1-0.csv) and [annual concentrations](https://rcmip-protocols-au.s3-ap-southeast-2.amazonaws.com/v5.1.0/rcmip-concentrations-annual-means-v5-1-0.csv). Retain their original names. SHA-256 checksums, variable names and package versions are in the script. Missing annual inputs are linearly interpolated with constant endpoint extension. The three heat capacities are $4,12,80$, transfer coefficients $1.1,0.7,0.3$, deep ocean efficacy 1.1 and quadrupling forcing 7.4, as in the notebook. Use the following command with a fresh output directory.

    uv run --python 3.12 simulate.py data fresh --all --balanced --probes

Omit all three flags to simulate only the 17 raw trajectories per scenario. The probe flag generates the extra validation table. The control mode performs 16,384 additional runs per scenario and the balanced flag adds 24. Simulation, the algebraic theorem and the finite arithmetic checks are separate forms of evidence.
