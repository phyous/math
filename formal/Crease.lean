import Std

namespace StudyCrease
open Lean.Grind Lean.Grind.OrderedRing
set_option maxHeartbeats 2200000

variable {R : Type} [CommRing R]

-- Joint Hessian lower form in (7) multiplied by six.
-- The identity on the right gives a sum of squares after doubling.
theorem integratedCurvature (u w y : R) :
    2 * (3*u^2 + 2*u*w + w^2 + 6*y^2) =
      (2*u)^2 + 2*(u+w)^2 + 12*y^2 := by grind

-- Quartic prototype. Twice the tangent remainder is the squared
-- displacement times curvature plus a positive square.
theorem quarticExposure (p q v a : R) :
    q^4 + 2*(v^2-a)*q^2 - (p^4+2*(v^2-a)*p^2)
      - 4*(p^3+(v^2-a)*p)*(q-p) =
    (q-p)^2 * (2*(p^2+v^2-a)+(p+q)^2) := by grind

-- KL and KR are the two secant remainders K, D is height
-- over the tangent, m the derivative relative to that tangent.
theorem secantBalance (u w D m KL KR : R)
    (hl : u^2*KL=2*(-D+u*m)) (hr : w^2*KR=2*(-D-w*m)) :
    u*w*(u*KL+w*KR) = -2*(u+w)*D := by
  calc
    _ = w*(u^2*KL) + u*(w^2*KR) := by grind
    _ = _ := by rw [hl,hr]; grind

-- The monotonicities of the two elasticity fractions in section 9,
-- expressed without division.
theorem elasticity (x y : R) :
    2*(y-1)*(x+2)-2*(x-1)*(y+2)=6*(y-x) ∧
    2*(y-1)*(4*x-1)-2*(x-1)*(4*y-1)=6*(y-x) := by grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

-- If both remainders are ≥−E and 24D ≥ u²w², a hidden
-- point must have u*w ≤ 12*E. This controls the symmetric difference.
theorem endpointLayer (u w D m KL KR E : R)
    (hu : 0 < u) (hw : 0 < w)
    (hl : u^2*KL=2*(-D+u*m)) (hr : w^2*KR=2*(-D-w*m))
    (hD : u^2*w^2 ≤ 24*D)
    (hL : -E ≤ KL) (hR : -E ≤ KR) :
    u*w ≤ 12*E := by
  have hs := secantBalance u w D m KL KR hl hr
  have hu' : 0 ≤ u := by grind
  have hw' : 0 ≤ w := by grind
  have hl' := mul_nonneg hu' (show 0 ≤ KL+E by grind)
  have hr' := mul_nonneg hw' (show 0 ≤ KR+E by grind)
  have h0 := mul_nonneg (mul_nonneg hu' hw')
    (show 0 ≤ u*KL+w*KR+(u+w)*E by grind)
  have h1 := mul_nonneg (show 0 ≤ u+w by grind)
    (show 0 ≤ 24*D-u^2*w^2 by grind)
  by_cases hc : u*w ≤ 12*E
  · exact hc
  have h2 := mul_pos (mul_pos (mul_pos hu hw) (show 0 < u+w by grind))
    (show 0 < u*w-12*E by grind)
  grind

-- A ratio comparison between two neighboring sample scales.
theorem centerResolution (k : Int) (h : 5 ≤ k) :
    4*(k-1) > 15 ∧ 4*(k-3) > 5 ∧ 2*(k-2) > 5 := by omega

#print axioms integratedCurvature
#print axioms quarticExposure
#print axioms secantBalance
#print axioms endpointLayer
#print axioms elasticity
#print axioms centerResolution
end StudyCrease
