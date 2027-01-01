import Std

namespace StudyPlanar
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2200000

variable {R : Type} [CommRing R]

-- Before applying integration by parts in (12).
theorem curlExpansion (p q r s : R) :
    (r-q)^2 - (p^2+q^2+r^2+s^2) = -(p^2+2*q*r+s^2) := by grind

-- Completion of the two edge energies in (23), after multiplying by W.
theorem edgeBalance (L W b P t : R) :
    W*(b^2*L-2*b*P*t) + P^2*t^2 - W*(b^2*(L-W)) = (b*W-P*t)^2 := by grind

-- Excess in the squared form of (26). The right side is zero
-- on the semicircle because its tangent satisfies q*h=2*r.
theorem calibrationGap (q h r : R) (unit : h^2+r^2=1) :
    4+q^2 - (2*h+q*r)^2 = (2*r-q*h)^2 := by
  calc
    _ = (4+q^2)*(h^2+r^2) - (2*h+q*r)^2 := by rw [unit];grind
    _ = _ := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- Directional Hessian terms from (12), multiplied by four.
-- A and B are directional logarithmic derivatives of H and g.
-- X and Y are minus the directional Hessians divided by H and g.
theorem logWeightBalance (A B X Y : R) (hx : 0 ≤ X) (hy : 0 ≤ Y) :
    B^2 ≤ 4*(X + A^2) + 2*(Y + B^2) - B^2 := by
  have c : 0 ≤ A^2 := sq_nonneg
  grind

theorem calibration (p q h r : R)
    (hp : 0 ≤ p) (hyp : p^2=4+q^2) (unit : h^2+r^2=1) :
    q*r ≤ p-2+2*(1-h) := by
  have a := calibrationGap q h r unit
  have b : 0 ≤ (2*r-q*h)^2 := sq_nonneg
  by_cases ok : q*r ≤ p-2+2*(1-h)
  · exact ok
  have h₁ : 0 < 2*h+q*r - p := by grind
  have h₂ : 0 < 2*h+q*r + p := by grind
  have c := mul_pos h₁ h₂
  have ident : (2*h+q*r-p)*(2*h+q*r+p) = -((2*r-q*h)^2) := by
    rw [← a, ← hyp]
    grind
  rw [ident] at c
  grind

-- μ U ≤ Q and 1−C ε² Q ≤ U with normalized electric mass.
theorem inverseBound (μ Q U C : R) (hm : 0 ≤ μ)
    (energy : μ*U ≤ Q) (mass : 1-C*Q ≤ U) :
    μ ≤ Q*(1+C*μ) := by
  have a := mul_nonneg hm (show 0 ≤ U-(1-C*Q) by grind)
  grind

-- The low level charge in (23) after the arithmetic-geometric mean step.
theorem lowCharge (L W b P t : R) :
    W*(b^2*(L-W)) ≤ W*(b^2*L-2*b*P*t) + P^2*t^2 := by
  have a := edgeBalance L W b P t
  have c : 0 ≤ (b*W-P*t)^2 := sq_nonneg
  grind

#print axioms logWeightBalance
#print axioms curlExpansion
#print axioms edgeBalance
#print axioms calibrationGap
#print axioms calibration
#print axioms inverseBound
#print axioms lowCharge
end StudyPlanar
