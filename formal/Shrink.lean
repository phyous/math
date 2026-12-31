import Std

namespace StudyShrink
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

private theorem sq (x : R) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact mul_nonneg h h
  · have k : 0 ≤ -x := by grind
    have j := mul_nonneg k k
    grind

/- If the removed sum so far has mean a and second moment b,
   an independent Bernoulli(p) removal of x adds this variance. -/
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem addVariance (p a b x : R) :
    (1-p)*b + p*(b+2*a*x+x*x) - (a+p*x)*(a+p*x) =
      b-a*a + p*(1-p)*x*x := by grind

/- A coordinate of the squared norm bound in (2). u represents HW,
   v represents the triggered sum, j times its squared column energies
   is bounded below by v squared. -/
theorem binEstimate (p u v j w z : R)
    (hp : 0 ≤ p) (hb : p ≤ 1) (hz : 0 ≤ z) (hv : v*v ≤ j*w) :
    (p*u+(1-p)*v)*(p*u+(1-p)*v)+p*(1-p)*z ≤
      2*p*u*u + 2*(1-p)*(1-p)*j*w + p*z := by
  have a := sq (p*u - (1-p)*v)
  have b := mul_nonneg (mul_nonneg hp (show 0 ≤ 1-p by grind)) (sq u)
  have c := mul_nonneg (sq (1-p)) (show 0 ≤ j*w-v*v by grind)
  have d := mul_nonneg (sq p) hz
  grind

/- Finite spherical obstruction with squared dual norm bounded by 1.446.
   l is the left square in (1) and b and e bound the two right terms. -/
theorem noNineTenths (a l b e : R)
    (ha : 9 ≤ 10*a) (hl : 6000*a ≤ 1446*l)
    (hbb : b*b ≤ 3)
    (hee : 1000*e*e ≤ 358*(1-a)) :
    (b+e)*(b+e) < l := by
  have c := sq (b-9*e)
  grind

/- An objective normalized to one can still suffer an error in its
   penalty term. This controls the loss without assuming u = 0. -/
theorem scoreLoss (d u e v h w : R)
    (ht : v ≤ w) (hd : d-h ≤ e) :
    (d-u)-h-2*w-w*w ≤ e-(u+2*v+w*w) := by grind

#print axioms addVariance
#print axioms binEstimate
#print axioms noNineTenths
#print axioms scoreLoss

end StudyShrink
