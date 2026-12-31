import Std

namespace StudySelection
open Lean.Grind Lean.Grind.OrderedRing
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
  [Std.LawfulOrderLT R] [OrderedRing R]

/- An edge with two unsaturated prices has reciprocal-degree sum at most 1/p.
   We use the cleared-denominator form to avoid any division. -/
theorem pairCoverage (p a b : R)
    (threshold : 1 ≤ 3*p) (a0 : 0 < a) (b0 : 0 < b)
    (price : p*(a+b) ≤ a*b) :
    1+p ≤ a+b := by
  by_cases ok : 1+p ≤ a+b
  · exact ok
  · have h := mul_pos (show 0 < a+b by grind) (show 0 < 4*p-a-b by grind)
    have q : 0 ≤ (a-b)*(a-b) := by
      by_cases up : a ≤ b
      · have t := mul_nonneg (show 0 ≤ b-a by grind) (show 0 ≤ b-a by grind)
        grind
      · exact mul_nonneg (by grind) (by grind)
    grind

/- Odd cycle of length n. A matching of size k=(n-1)/2 covers n-1
vertices. With probability f one more edge covers all n vertices.
Here t denotes the desired budget fraction and z the expected count covered. -/
theorem oddCycle (n k t z f : R)
    (size : 3 ≤ n) (odd : n = 2*k+1)
    (budget : n*t = k+f) (cover : z = 2*k+f) :
    n*t*3+n ≤ 3*z := by
  grind

/- Combining the nonbipartite marginal with either type of neighbor. -/
theorem incident (p a b : R)
    (lo : 1 ≤ 3*p)
    (own : 3*p+1 ≤ 3*a)
    (other : 3*p+1 ≤ 3*b ∨ 2*p ≤ b ∨ 1 ≤ b) :
    1+p ≤ a+b := by grind

theorem gridBlock (p b norm cost : R) (lo : 1 ≤ 3*p) (hi : 2*p ≤ 1)
    (mass : 0 < b) (cost0 : 0 ≤ cost)
    (trace : 4 ≤ norm*b) (scale : 16*norm*cost ≤ 25) :
    1 ≤ 4*p ∧ cost < (1-p)*b := by
  have t := mul_nonneg cost0 (show 0 ≤ norm*b-4 by grind)
  have u := mul_nonneg (show 0 ≤ b by grind) (show 0 ≤ 25-16*norm*cost by grind)
  have v := mul_nonneg (show 0 ≤ b by grind) (show 0 ≤ 1-2*p by grind)
  grind

theorem anchorBudget (d r s : Int) (n : 0 ≤ d)
    (base : d ≤ 3*s) (rank : 3 ≤ r) :
    d-r ≤ 3*(s-1) ∧ s*(d-r) ≤ d*(s-1) := by
  have h := Int.mul_nonneg (show 0 ≤ s by omega) (show 0 ≤ r-3 by omega)
  grind

/- Pointwise estimate for one coordinate T of a normalized relation.
   Taking expectations cancels its linear term. -/
theorem variance (a T : R) (lo : 0 ≤ a*T+1-a) (hi : T ≤ 1) :
    a*T*T ≤ 1-a+(2*a-1)*T := by
  have h := mul_nonneg lo (show 0 ≤ 1-T by grind)
  grind

#print axioms pairCoverage
#print axioms oddCycle
#print axioms incident
#print axioms gridBlock
#print axioms anchorBudget
#print axioms variance
end StudySelection
