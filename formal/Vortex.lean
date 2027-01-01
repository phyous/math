import Std

namespace StudyVortex
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2400000
variable {R : Type} [CommRing R]

-- Two signs with absolute masses a,b, sampled with probabilities q,1-q.
-- Multiply the excess over the optimal second moment by q(1-q).
theorem signVariance (a b q : R) :
    (1-q)*a^2 + q*b^2 - q*(1-q)*(a+b)^2 = ((1-q)*a-q*b)^2 := by grind

-- Hessian of sqrt(1+x²+y²) applied in direction (v,w), after
-- multiplication by (1+x²+y²)^(3/2).
theorem horizontalTest (x y v w : R) :
    (1+x^2+y^2)*(v^2+w^2)-(x*v+y*w)^2=v^2+w^2+(x*w-y*v)^2 := by grind

-- The coefficient for the sign-changing vorticity profile
-- exp(-s)(1-s) in the stretching column, after removing exp(-s).
theorem radialEigenvalue (s : R) :
    s*(3-s)+(1+s)*(s-2)+(1-s) = -(1-s) := by grind

-- The independent radial moment equation with exp(-c s) factored out.
theorem secondMoment (s c a b d : R) :
    let f := a+b*s+d*s^2
    s*(2*d-2*c*(b+2*d*s)+c^2*f) + (1+s)*(b+2*d*s-c*f)+2*f =
    (2-c)*a + b + ((3-3*c)*b+4*d)*s+(4-5*c)*d*s^2 - (c-c^2)*s*f := by
  dsimp
  grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Marginal sign loss over a window. With k=1/C0 and 2z≤e k
-- this gives a factor 1+z, keeping the row-norm deduction.
theorem gain (f g d b e c k z : R)
    (hd : 0 ≤ d) (hf : 0 ≤ f) (he : 0 ≤ e) (hz : 0 ≤ z)
    (h : f ≤ g) (hrow : 2*b ≤ d+2*c*(g-f)) (hec : e*c ≤ 1)
    (hfd : k*f ≤ d) (hgain : 2*z ≤ e*k) :
    (1+z)*(f-e*d) ≤ g-e*b := by
  have j : 0 ≤ (1-e*c)*(g-f) := mul_nonneg (by grind) (by grind)
  have t : 0 ≤ e*(d+2*c*(g-f)-2*b) := mul_nonneg he (by grind)
  have u : 0 ≤ f*(e*k-2*z) := mul_nonneg hf (by grind)
  have v : 0 ≤ e*(d-k*f) := mul_nonneg he (by grind)
  have w : 0 ≤ e*(z*d) := mul_nonneg he (mul_nonneg hz hd)
  grind

theorem manyWindows (B : Nat → R) (z : R) (hz : 0 ≤ z)
    (h : ∀ n, (1+z)*B n ≤ B (n+1)) (n : Nat) :
    (1+z)^n*B 0 ≤ B n := by
  induction n with
  | zero => rw [Semiring.pow_zero]; grind
  | succ n ih =>
    rw [Semiring.pow_succ]
    have k : 0 ≤ (1+z)*(B n-(1+z)^n*B 0) := mul_nonneg (by grind) (by grind)
    have l := h n
    grind

-- Comparison of N_n and M_n before (23). Constant a is
-- chosen to absorb c/(1-q).
theorem compare (M N : Nat → R) (a c q : R)
    (ha : 0 ≤ a) (hq : 0 ≤ q) (hab : q*a+c ≤ a)
    (hm : ∀ n, M n ≤ M (n+1)) (hp : ∀ n, 0 ≤ M n)
    (hn : N 0 ≤ a*M 0) (h : ∀ n, N (n+1) ≤ q*N n+c*M (n+1)) (n : Nat) :
    N n ≤ a*M n := by
  induction n with
  | zero => exact hn
  | succ n ih =>
    have j : 0 ≤ q*(a*M n-N n) := mul_nonneg hq (by grind)
    have i := hm n
    have k : 0 ≤ q*a*(M (n+1)-M n) := mul_nonneg (mul_nonneg hq ha) (by grind)
    have l : 0 ≤ (a-q*a-c)*M (n+1) := mul_nonneg (by grind) (hp (n+1))
    have r := h n
    grind

-- Lower bound on exact multiples when products can be concatenated.
theorem concat (N : Nat → R) (a : R) (ha : 0 ≤ a)
    (hp : ∀ n, 0 ≤ N n) (h : ∀ n m, a*N n*N m ≤ N (n+m))
    (n m : Nat) :
    (a*N n)^m*N n ≤ N (n*m+n) := by
  induction m with
  | zero => simp [Semiring.pow_zero,Semiring.one_mul]
  | succ m ih =>
    rw [Semiring.pow_succ, Nat.mul_succ]
    have i : 0 ≤ (a*N n)*(N (n*m+n)-(a*N n)^m*N n) :=
      mul_nonneg (mul_nonneg ha (hp n)) (by grind)
    have j := h (n*m+n) n
    grind

-- Exact covariance margin on the 64-angle tangent test, scaled by 4.
theorem tangent (x y z a b c : R) (orth : x*a+y*b+z*c=0)
    (hn1 : x^2+y^2+z^2=1) (hn2 : a^2+b^2+c^2=1) :
    1 ≤ 2*((1-x^2)*a^2+(1-y^2)*b^2+(1-z^2)*c^2) := by
  have t : (x^2+y^2+z^2)*(a^2+b^2+c^2)=1 := by rw [hn1,hn2]; grind
  have u : (x*a+y*b+z*c)^2=0 := by rw [orth]; grind
  have i : 0 ≤ (x*b+y*a)^2 := sq_nonneg
  have j : 0 ≤ (x*c+z*a)^2 := sq_nonneg
  have k : 0 ≤ (y*c+z*b)^2 := sq_nonneg
  have id : 2*((1-x^2)*a^2+(1-y^2)*b^2+(1-z^2)*c^2) =
      2*(a^2+b^2+c^2)-(x^2+y^2+z^2)*(a^2+b^2+c^2)-(x*a+y*b+z*c)^2
      +(x*b+y*a)^2+(x*c+z*a)^2+(y*c+z*b)^2 := by grind
  rw [id,t,u,hn2]
  grind

#print axioms signVariance
#print axioms horizontalTest
#print axioms radialEigenvalue
#print axioms secondMoment
#print axioms gain
#print axioms manyWindows
#print axioms compare
#print axioms concat
#print axioms tangent
end StudyVortex
