import Std

/-!
Algebraic ingredients of the critical-window and covering arguments.
These identities only use commutative rings. Geometric inequalities,
asymptotic counts and the scattering-free physical setup are in the article.
-/
namespace StudyHall
open Lean.Grind

theorem chart {R : Type} [CommRing R] (b d u v i j k l : R)
    (h : i*j - k*l = 1) :
    (d*i - v*k)*(b*j - u*k) - b*d =
      k*(b*d*l - d*u*i - b*v*j + u*v*k) := by
  calc
    _ = (d*i - v*k)*(b*j - u*k) - b*d*(i*j-k*l) := by rw [h]; grind
    _ = _ := by grind

-- x is the nearest abscissa on the unit hyperbola to (t,0).
-- LHS is the squared distance difference times x^3 s^2.
theorem hyperbola {R : Type} [CommRing R] (s x t : R)
    (h : t*x^3 = x^4 - 1) :
    x^3*s^2*((s-t)^2-(x-t)^2) + x^3 - x*s^2 =
    (s-x)^2*(x^3*s^2+2*s+x) := by
  calc
    _ = (s-x)^2*(x^3*s^2+2*s+x) -
        2*s^2*(s-x)*(t*x^3 - (x^4-1)) := by grind
    _ = _ := by rw [h]; grind

-- The polynomial conditions for the competing line, respectively point.
theorem diagonal {R : Type} [CommRing R] (x : R) :
    (x^4-1)^2-2*(1+x^4) = x^8-4*x^4-1 := by grind
theorem tip {R : Type} [CommRing R] (x : R) :
    (x^4-1)^2-(1+x^4) = x^4*(x^4-3) := by grind

#print axioms chart
#print axioms hyperbola
#print axioms diagonal
#print axioms tip
end StudyHall
