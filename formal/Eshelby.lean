import Std

namespace StudyEshelby
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 1000000

variable {R : Type} [CommRing R]
variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

private theorem nonnegSquare (x : R) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact mul_nonneg h h
  · have g : 0 ≤ -x := by grind
    have h' := mul_nonneg g g
    grind

-- The signed rank inequality integrated along one column.
theorem rankLoss (s r : R) : 0 ≤ (2*s^2-2*s*r)-(s^2-r^2) := by
  have h := nonnegSquare (s-r)
  grind

-- Both the tangent inequality and its remainder for projected widths.
theorem columnTangent (u v : R) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    0 ≤ u^3-v^3-3*v^2*(u-v) ∧
    u^3-v^3-3*v^2*(u-v)=(u-v)^2*(u+2*v) := by
  have h := mul_nonneg (nonnegSquare (u-v)) (show 0 ≤ u+2*v by grind)
  grind

-- When s = r² with r³ the relative volume, each direction d is
-- at most 1-s³, while the whitened mean D is at least 1-s.
theorem concentration (s d D : R) (hs : 0 ≤ s) (hl : 1-s ≤ D)
    (hu : d ≤ 1-s^3) : d ≤ (1+s+s^2)*D := by
  have hp : 0 ≤ 1+s+s^2 := by
    have hx := nonnegSquare s
    grind
  have h := mul_nonneg hp (show 0 ≤ D-(1-s) by grind)
  grind

-- Pointwise comparison after subtracting the constant at the
-- filling radius. Integrating cancels that constant.
theorem filledCap (a t f cap : R) [Decidable (t<a)] (ha : 0 ≤ a) (ht : 0 ≤ t)
    (hf : 0 ≤ f) (hh : f ≤ cap) :
    0 ≤ (t^2-a^2)*(f-(if t<a then cap else 0)) := by
  split
  · have h := mul_nonneg (mul_nonneg (show 0 ≤ a-t by grind)
      (show 0 ≤ a+t by grind)) (show 0 ≤ cap-f by grind)
    grind
  · have h := mul_nonneg (mul_nonneg (show 0 ≤ t-a by grind)
      (show 0 ≤ t+a by grind)) hf
    grind

-- X = 3*E(t²) U² and z = D / D_whitened. Combine X ≥ z²
-- and X z ≥ beta / Lambda by multiplying nonnegative slacks.
theorem tiltBalance (X z B : R) (hb : 0 ≤ B)
    (hz : z^2 ≤ X) (hm : B ≤ X*z) : B^2 ≤ X^3 := by
  have h := mul_nonneg (nonnegSquare X) (show 0 ≤ X-z^2 by grind)
  have g := mul_nonneg (show 0 ≤ X*z-B by grind) (show 0 ≤ X*z+B by grind)
  grind

-- Two spherical subintervals, written after the change of variables.
omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem tails (x y c : R) :
    (x+1-y)*c - (x-x^3-y+y^3)
      = (x^3-(1-c)*x)+c-(y^3-(1-c)*y) := by grind

-- Test a lower bound for this cubic at the only possible interior minimum.
theorem cubicInterior (x r : R) (hx : 0 ≤ x) (hr : 0 ≤ r) :
    -2*r^3 ≤ x^3-3*r^2*x := by
  have h := mul_nonneg (nonnegSquare (x-r)) (show 0 ≤ x+2*r by grind)
  grind

#print axioms rankLoss
#print axioms columnTangent
#print axioms concentration
#print axioms filledCap
#print axioms tiltBalance
#print axioms tails
#print axioms cubicInterior
end StudyEshelby
