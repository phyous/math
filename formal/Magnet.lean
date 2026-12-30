import Std
/- Coefficients are produced by direct spin enumeration in check.py. -/
namespace StudyMagnet
open Lean.Grind
variable {R : Type} [CommRing R]

def diff (x y t : R) : R :=
  0
    + 8*y^4*t^4
    - 16*y^4*t^6
    + 8*y^4*t^8
    - 16*x^1*y^3*t^4
    + 32*x^1*y^3*t^6
    - 16*x^1*y^3*t^8
    + 8*x^1*y^5*t^3
    - 8*x^1*y^5*t^5
    - 8*x^1*y^5*t^7
    + 8*x^1*y^5*t^9
    - 16*x^2*y^4*t^3
    + 16*x^2*y^4*t^5
    + 16*x^2*y^4*t^7
    - 16*x^2*y^4*t^9
    + 8*x^2*y^6*t^4
    - 16*x^2*y^6*t^6
    + 8*x^2*y^6*t^8
    + 16*x^3*y^1*t^4
    - 32*x^3*y^1*t^6
    + 16*x^3*y^1*t^8
    - 16*x^3*y^5*t^4
    + 32*x^3*y^5*t^6
    - 16*x^3*y^5*t^8
    - 8*x^4*t^4
    + 16*x^4*t^6
    - 8*x^4*t^8
    + 16*x^4*y^2*t^3
    - 16*x^4*y^2*t^5
    - 16*x^4*y^2*t^7
    + 16*x^4*y^2*t^9
    - 8*x^5*y^1*t^3
    + 8*x^5*y^1*t^5
    + 8*x^5*y^1*t^7
    - 8*x^5*y^1*t^9
    + 16*x^5*y^3*t^4
    - 32*x^5*y^3*t^6
    + 16*x^5*y^3*t^8
    - 8*x^6*y^2*t^4
    + 16*x^6*y^2*t^6
    - 8*x^6*y^2*t^8

set_option maxHeartbeats 1500000 in
theorem separates (x y t : R) :
    diff x y t =
    -8*t^3*(t^2-1)^2*(t+x*y)*(x-y)^3*(x+y)*(t*x*y+1) := by
  unfold diff
  grind

-- Multiplying the two-state transfer matrix by its inverse with
-- the determinant cleared gives this trace with two spin insertions.
theorem localTrace (a b c d : R) :
    (a*d+(-b)*(-c)+(-c)*(-b)+d*a) = 2*(a*d-b*c)+4*b*c := by
  grind

-- Finite repeat-height recurrence in eigenvalue form.
theorem recurrence (a b u v : R) :
    (a+b)*(a*u-b*v) - (a*b)*(u-v) = a^2*u-b^2*v := by
  grind

#print axioms separates
#print axioms localTrace
#print axioms recurrence
end StudyMagnet
