import Std
namespace StudyHeatmodes
open Lean.Grind

-- Occupation changes along the interval [u,v] compared with [0,x],
-- with (1-u^2)*x^2 = v^2-u^2.
theorem endpoint_comparison {R : Type} [CommRing R] (u v t : R) :
    (1-u^2)-(v^2-u^2)*t^2 - (1-(u+(v-u)*t)^2) = 2*u*(v-u)*t*(1-t) := by
  grind

-- tau = 1-r is the probability of leaving the emitting lead.
-- y and s are the conditional first and second moments of the
-- incoming occupation. The last square subtracts its total mean.
theorem one_mode_noise {R : Type} [CommRing R] (p y s r : R) :
    (1-r)*(p*(1-p)+y-s) +
    (r*p^2+(1-r)*s-(r*p+(1-r)*y)^2) =
    (1-r)*(p*(1-p)+y*(1-y)+r*(p-y)^2) := by
  grind

-- x,y are the two return logits. The off-diagonal squared of
-- the shifted compression is r*rho*(1-rho)*(x-y)^2.
theorem shifted_spectrum {R : Type} [CommRing R] (r ρ x y t : R) :
    let v := ρ*x+(1-ρ)*y
    let b := (1-ρ)*x+ρ*y
    (t-((1-r)*x+r*v))*(t-b)-r*ρ*(1-ρ)*(x-y)^2 =
      (t-x)*(t-((1-r)*b+r*y)) := by
  grind

-- The split penalty is bounded by a weighted three-term inequality,
-- with residuals a = p-d, b = d-t, c = t-q.
theorem split_slack {R : Type} [CommRing R] (r a b c : R) :
    (1+r)*((1-r)*a^2+r*b^2+(1-r)*c^2)-r*(1-r)*(a+b+c)^2 =
      ((1-r)*a-r*b)^2+((1-r)*c-r*b)^2+r*(1-r)*(a-c)^2 := by
  grind

-- At rho = 1/2 the entropy minimizer has v = tanh(2 atanh x - atanh(x/2)).
theorem double_angle {R : Type} [CommRing R] (x : R) :
    (2*(2*x)-x*(1+x^2)) = (3*x-x^3)*(1+x^2-x^2) ∧
    4-(3*x-x^3)^2 = (1-x^2)^2*(4-x^2) := by
  grind

#print axioms endpoint_comparison
#print axioms one_mode_noise
#print axioms shifted_spectrum
#print axioms split_slack
#print axioms double_angle
end StudyHeatmodes
