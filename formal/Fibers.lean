import Std

namespace StudyFibers

/- For lambda = x / d, a, b, e have denominators d³, d², d⁴. -/
def a (x d : Int) := x*(d^2-x^2)
def b (x d : Int) := d^2-x^2
def e (x d : Int) := x^2*(d^2-x^2)

theorem cubicCoefficient (x d : Int) :
    a x d - 3*x*b x d = -2*a x d := by
  unfold a b
  grind

theorem fourthCoefficient (x d : Int) :
    (d^4-x^4) - 4*x*a x d + 6*x^2*b x d =
       d^2*b x d + 3*e x d := by
  unfold a b e
  grind

theorem shapeSeparation (x d : Int) :
    a x d ^ 2 = b x d * e x d ∧ d^2*b x d - b x d ^ 2 = e x d := by
  unfold a b e
  constructor <;> grind

theorem tiedBranches (x y d : Int) :
    a y d - a x d = (y-x)*(d^2-x^2-x*y-y^2) := by
  unfold a
  grind

theorem weakContrast (x y d : Int) :
    e y d - e x d = y*(a y d - a x d)+a x d*(y-x) := by
  unfold a e
  grind

theorem tiedExample :
    a 3 7 = 120 ∧ a 5 7 = 120 ∧ e 3 7 = 360 ∧ e 5 7 = 600 := by
  decide

theorem jetMinors (x : Int) :
    x*(3*x^2)-x^3 = 2*x^3 ∧ x^2*(4*x^3)-x^4*(2*x) = 2*x^5 := by
  constructor <;> grind

theorem derivativeSpan (x d : Int) :
    (2*x*d^2-4*x^3) - x*(d^2-3*x^2) = a x d := by
  unfold a
  grind

#print axioms cubicCoefficient
#print axioms fourthCoefficient
#print axioms shapeSeparation
#print axioms tiedBranches
#print axioms weakContrast
#print axioms tiedExample
#print axioms jetMinors
#print axioms derivativeSpan

end StudyFibers
