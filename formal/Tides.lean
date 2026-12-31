import Std
namespace StudyTides

variable {R : Type} [Lean.Grind.CommRing R]

/- D and N give the radius and density parametrization of the shell state. -/
def D (w u : R) := u+(1-u)*w^3
def N (w u : R) := 39*u+(35-39*u)*w^5
def Qu (w u : R) := (39-39*w^5)*D w u - N w u*(1-w^3)
def Qw (w u : R) := 5*(35-39*u)*w^4*D w u - 3*N w u*(1-u)*w^2

theorem momentDerivative (w u : R) :
    Qu w u = w^3*(1-w)*(4*w^4+4*w^3+4*w^2+39*w+39) := by
  unfold Qu D N
  grind

theorem jacobian (w u : R) :
    Qu w u * (-3*u*(1-u)*w^2) - Qw w u * w^3 =
    10*w^7*(9*u-7)*D w u := by
  unfold Qu Qw D N
  grind

theorem radialMotion (w u : R) :
    -w*Qw w u = 195*u*D w u-(3*u+2*D w u)*N w u := by
  unfold Qw D N
  grind

/- The lower comparison z = 1 - 3q/5. Denominators cleared. -/
theorem otherFence (f q : R) :
    (5-3*q)*(3*q)+6*f*(1-(5-3*q))+3*(5*f-(3*f+2)*q) =
      9*(q-f)*(1-q) := by grind

/- Uniform shells preserve v' = 5v(1-v), v = z + 3f/5. -/
theorem uniformFlow (z f : R) :
    25*z*(1-z)+6*f*(1-5*z)+9*f*(1-f) =
    (5*z+3*f)*(5-5*z-3*f) := by grind

theorem matchedCore :
    let a : Rat := 101/91
    let d : Rat := 229/91
    let v := 1-3/5*(d-a)/d
    let z := v/(v+(1-v)/32)-3/5*a/(9/7)
    a+(d-a)/8 = 9/7 ∧ a+(d-a)/32 = 15/13 ∧
    (7/15-z)/(z+2/5) = 21/130616 := by decide +kernel

#print axioms momentDerivative
#print axioms jacobian
#print axioms radialMotion
#print axioms otherFence
#print axioms uniformFlow
#print axioms matchedCore
end StudyTides
