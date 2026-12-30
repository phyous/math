import Std

/-!
Three algebraic steps for the nonlinear cusp transition.
The localization hypotheses are supplied analytically in the paper.
-/
namespace StudyCusp
open Lean.Grind

-- If 0 < d ≤ c*m and m^2 ≤ a*q then d^2 ≤ a*c^2*q.
-- Here d is the deficit, m is the mass in the cusp tail,
-- and q is its quartic integral. The implication on rationals
-- checks the positive-multiplier argument used over the reals.
theorem tailCost (d c m a q : Rat)
    (hd : 0 < d) (hm : d ≤ c*m) (hq : m*m ≤ a*q) :
    d*d ≤ a*c*c*q := by
  have h1 := Rat.mul_nonneg (show 0 ≤ c*m-d by grind) (show 0 ≤ c*m+d by grind)
  have hc : 0 ≤ c*c := by
    by_cases h : 0 ≤ c
    · exact Rat.mul_nonneg h h
    · have hneg : 0 ≤ -c := by grind
      have hsq := Rat.mul_nonneg hneg hneg
      grind
  have h2 := Rat.mul_nonneg hc (show 0 ≤ a*q-m*m by grind)
  grind

-- Exact certificate after completing the square in squared amplitude.
theorem bestGain {R : Type} [CommRing R] (d q b : R) :
    d^2 - q*(2*b*d - q*b^2) = (d - q*b)^2 := by grind

-- Cancellation in the integrated fourth power of a damped sine.
-- The two lower powers of x disappear, a necessary power count.
theorem sineFourth {R : Type} [CommRing R] (x : R) :
    3*(1+4*x)*(1+16*x) - 4*(1+16*x) + (1+4*x) = 192*x^2 := by grind

-- The two old functions are interchanged. Their difference is odd.
theorem swap {R : Type} [CommRing R] {X : Type}
    (w : X → X) (f g : X → R) (h : ∀ x, f (w x) = g x) (j : ∀ x, g (w x) = f x)
    (x : X) : f (w x)-g (w x) = -(f x-g x) := by
  rw [h x, j x]
  grind

#print axioms tailCost
#print axioms bestGain
#print axioms sineFourth
#print axioms swap
end StudyCusp
