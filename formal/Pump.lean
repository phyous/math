import Std

namespace StudyPump
open Lean.Grind
variable {R : Type} [CommRing R]

-- a,b,c are stage-one edge currents on the oriented triangle.
-- u,v,w are the second-stage currents when only edge 1 is doubled.
theorem triangle (a b c u v w : R)
    (first : a+b+c = 0) (second : u+2*v+2*w = 0)
    (periodic₁ : a+u = b+v) (periodic₂ : a+u = c+w) :
    15*(a+u) = (b-a)-(a-c) := by
  grind

-- Six independent rows of the K4 design. Edges are 01 02 03 12 13 23.
-- The first three are frozen. The next two move together, then the last.
theorem fullRank (a b c d e f : R)
    (one : -a+d+e = 0) (two : -b-d+f = 0) (three : -c-e-f = 0)
    (four : -b-2*d+f = 0) (five : -c-2*e-f = 0)
    (six : -b-d+2*f = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 := by
  grind

def row (a b c t : R) := a+b*t+c*t^2

-- Three surviving settings recover every coefficient, after clearing
-- the Vandermonde denominator.
theorem recover (a b c x y z : R) :
    let det := (x-y)*(x-z)*(y-z)
    let u := (y-z)*row a b c x
    let v := (z-x)*row a b c y
    let w := (x-y)*row a b c z
    y*z*u+z*x*v+x*y*w = det*a ∧
    -(y+z)*u-(z+x)*v-(x+y)*w = det*b ∧
    u+v+w = det*c := by
  dsimp [row]
  grind

#print axioms triangle
#print axioms fullRank
#print axioms recover
end StudyPump
