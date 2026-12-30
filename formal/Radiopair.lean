import Std
namespace StudyRadiopair

/- Quantities scaled by 18 to clear rational denominators. -/
def phase18 {R : Type} [Lean.Grind.CommRing R] (t : R) :=
  (3*t-t^2)^2 - (9*t^2+6*t^3-2*t^4)
def group18 {R : Type} [Lean.Grind.CommRing R] (l t : R) :=
  l^2*(3*t-t^2)^2 + l*(9*t^2+6*t^3-2*t^4)

theorem cancellation {R : Type} [Lean.Grind.CommRing R] (t : R) :
    group18 1 t = 18*t^2 - t^4 ∧
    group18 1 t = group18 1 (-t) ∧
    phase18 t-phase18 (-t) = -24*t^3 := by
  unfold group18 phase18
  grind

theorem split {R : Type} [Lean.Grind.CommRing R] (l m h : R)
    (fold : 2*(2+l)*m = 3*(l-1)) :
    3*(group18 l (m+h) - group18 l (m-h)) =
      4*h*(3+4*m)*(6*l*(3*m-m^2) - 4*(l-1)*h^2) := by
  have z : 2*l*m - 3*l + 4*m + 3 = 0 := by grind
  have p : 3*(group18 l (m+h) - group18 l (m-h)) =
      4*h*(3+4*m)*(6*l*(3*m-m^2) - 4*(l-1)*h^2)
      + 4*h*(3*h^2*l-4*h^2+3*l*m^2-9*l*m)*(2*l*m-3*l+4*m+3) := by
    unfold group18
    grind
  rw [p, z]
  grind

def group6 {R : Type} [Lean.Grind.CommRing R] (a t : R) :=
  3*(t+(a-1)*t^2)^2+3*t^2+2*(3*a-1)*t^3+3*a*(a-1)*t^4

theorem perturb {R : Type} [Lean.Grind.CommRing R] (a t : R) :
    group6 a t - group6 a (-t) = 8*(3*a-2)*t^3 := by
  unfold group6
  grind

#print axioms cancellation
#print axioms split
#print axioms perturb
end StudyRadiopair
