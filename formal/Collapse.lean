import Std

namespace StudyCollapse
open Lean.Grind
variable {R : Type} [CommRing R]

-- Double-angle recurrence for cos(2 n θ) and sin(2 n θ) / sin θ.
def cs (a : R) : Nat → R × R
  | 0 => (1, 0)
  | n + 1 =>
    let p := cs a n
    ((2*a^2-1)*p.1-2*a*(1-a^2)*p.2, 2*a*p.1+(2*a^2-1)*p.2)

-- The upper 2-by-2 corner of BA, acting on (q1,q2/sqrt r), divided by r.
def sweep (a x y : R) : Nat → R × R
  | 0 => (x, y)
  | n + 1 =>
    let p := sweep a x y n
    ((4*a^2-1)*p.1+2*a*p.2, -2*a*p.1-p.2)

theorem sweepFormula (a x y : R) (n : Nat) :
    (sweep a x y n).1 = ((cs a n).1+a*(cs a n).2)*x + (cs a n).2*y ∧
    (sweep a x y n).2 = -(cs a n).2*x + ((cs a n).1-a*(cs a n).2)*y := by
  induction n with
  | zero => simp [cs, sweep] <;> grind
  | succ n ih =>
    rw [sweep, cs]
    dsimp
    rw [ih.1, ih.2]
    constructor <;> grind

theorem blockDet (a : R) (n : Nat) :
    (cs a n).1^2 + (1-a^2)*(cs a n).2^2 = 1 := by
  induction n with
  | zero => simp [cs] <;> grind
  | succ n ih =>
    rw [cs]
    dsimp
    grind

-- Principal 2-by-2 minors of the reflected return matrix. Entries in
-- the first row are multiplied by three to stay in a commutative ring.
theorem minors (a b c d z : R) (unitDet : a*d-b*c = 1) :
    (1-z*(a+2*c))*(z*d) - (2-z*(b+2*d))*(z*c) - 3*z*a =
      -z*(z+3*a+2*c-d) := by
  grind

-- Evaluating the characteristic polynomial at sqrt(z)=w, divided by
-- w^2 and multiplied by three. Two additional terms have known signs.
theorem rootSplit (w c h : R) :
    3*w - (1+w^2*(2*c-h)) - w*(w^2+2*c+h) + 3*w^2 =
    -(1+w)*(w^2-6*w+1) - 2*(c+1)*(w+w^2) - h*w*(1-w) := by
  grind

theorem sumPairs (l m v : R) :
    (l+m+v)*(l*m+m*v+v*l) - l*m*v = (l+m)*(m+v)*(l+v) := by
  grind

def F (c h z : R) : R := (1+z*(2*c-h))*(z+2*c+h)-9*z

-- The directional derivative of the sign test, grouped by derivatives.
theorem derivative (c h z dc dh dz : R) :
    (dz*(2*c-h)+z*(2*dc-dh))*(z+2*c+h) +
      (1+z*(2*c-h))*(dz+2*dc+dh) - 9*dz =
      2*(1+z^2+4*z*c)*dc + (1-z^2-2*z*h)*dh +
      (4*c^2-h^2-8+2*z*(2*c-h))*dz := by
  grind

theorem traceTest (c h z : R) :
    (1+z*(2*c-h))*(-z*(z+2*c+h))+9*z^2 = -z * F c h z := by
  unfold F
  grind

#print axioms sweepFormula
#print axioms blockDet
#print axioms minors
#print axioms rootSplit
#print axioms sumPairs
#print axioms derivative
#print axioms traceTest
end StudyCollapse
