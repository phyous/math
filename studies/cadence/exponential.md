# Alternate survey using exponential frequencies


The following test isolates the even quadratic character modulo five. It uses a different, idealized frequency distribution. It is a way to express a mathematical conjecture in scheduling terms, without any plan to settle it using data.

Draw positive frequency from the density $\lambda e^{-\lambda f}$ with fixed $\lambda>0$, and use a uniform initial phase. At the start of a survey choose two or three snapshots per day with equal probability, keeping that choice throughout. Compare spacing $1/5$ day with spacing $2/5$ day. In either schedule the first snapshot is at zero. Let $D_\lambda(w)$ be the limit of $N$ times the difference in one-event miss probabilities, shorter spacing first.

Write $\chi(1),\dots,\chi(5)=1,-1,-1,1,0$ and repeat periodically. With $y_+=\max(y,0)$ define

$$K(y)=(4/5-y)_+^2-3(2/5-y)_+^2+2(1/5-y)_+^2.$$

Listing the five possible numerator residues shows that the sum of the two gap contrasts is exactly $\chi(a)K(qw)$. The zero frequency cancels. Applying the same triangle argument to each unit frequency interval, with the exponential tail supplying a summable majorant, gives

$$D_\lambda(w)=\frac{\lambda}2\sum_{q\ge1}\frac{K(qw)}{q}
 \sum_{\substack{a\ge1\\(a,q)=1}}\chi(a)e^{-\lambda a/q}.$$

Put $A(x)=e^{-x}(1-e^{-x})(1-e^{-2x})/(1-e^{-5x})$ and $J_\lambda(z)=\sum_{q\ge1}q^{-z}A(\lambda/q)$. Since $A(x)=O(x)$ at zero, $J$ is holomorphic for $\Re z>0$. Then for **every** fixed $\lambda>0$ and every $\epsilon>0$ the estimate

$$D_\lambda(w)=\frac{\lambda K(0)J_\lambda(1)}{2L(1,\chi)}
 +O_{\lambda,\epsilon}(w^{1/2-\epsilon})$$

holds if and only if the Riemann hypothesis holds for this $L$-function. The assertion is about the family of rates, with no uniformity in $\lambda$.

Indeed the Mellin transform of $D_\lambda$ is

$$\frac{\lambda(2^{s+2}-1)(2^{s+2}-2)}{5^{s+2}s(s+1)(s+2)}
 \frac{J_\lambda(s+1)}{L(s+1,\chi)}.$$

The formula follows by expanding the coprimality indicator and summing a geometric series. The choice of two and three visits cancels an otherwise troublesome factor in the numerator. Neither displayed exponential factor vanishes in the strip $-1/2<\Re s<0$. The forward direction follows by the same contour shift.

Conversely, after removal of the constant term the estimates continue the transform to that strip. At a putative zero $z$ with $1/2<\Re z<1$, the numerator $J_\lambda(z)$ would therefore vanish for every positive $\lambda$. For any real $-1<u<\Re z-1$,

$$\int_0^\infty J_\lambda(z)\lambda^{u-1}d\lambda
=\zeta(z-u)\int_0^\infty A(x)x^{u-1}dx\ne0.$$

Absolute convergence holds because of the bounds at zero and exponential decay at infinity. The last integral is strictly positive and $\Re(z-u)>1$. This contradiction excludes the zero, and the functional equation gives the other half. The supplied numerical comparisons check the algebra of the transform at finite scales. They cannot test the truth of the hypothesis.

