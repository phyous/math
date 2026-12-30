import Std
namespace StudyPulsars

/- A non-antipodal pair has u = v = -1 at its complex intersection. -/
def num {R : Type} [Lean.Grind.CommRing R] (k u v : R) :=
  2*(k-u*v)^2 - (1-u^2)*(1-v^2)

theorem residue {R : Type} [Lean.Grind.CommRing R] (k : R) :
    num k (-1) (-1) = 2*(k-1)^2 := by unfold num; grind

theorem intersection {R : Type} [Lean.Grind.CommRing R] (k : R) :
    (1+1+2*k) - (1-k^2) = (1+k)^2 := by grind

theorem opposite {R : Type} [Lean.Grind.CommRing R] (x : R) :
    num (-1) x (-x) = (1+x)*(1-x)*(1-x^2) := by unfold num; grind

theorem det {R : Type} [Lean.Grind.CommRing R] (x y z c s : R)
    (n : x^2+y^2+z^2=1) (a : c^2+s^2=1) :
    num (s^2-c^2) (c*x+s*y) (-c*x+s*y)
    = (1-(c*x+s*y)^2)*(1-(-c*x+s*y)^2) - 8*c^2*s^2*z^2 := by
  unfold num
  grind

theorem den {R : Type} [Lean.Grind.CommRing R] (x y z c s : R)
    (n : x^2+y^2+z^2=1) (a : c^2+s^2=1) :
    (1+(c*x+s*y))*(1+(-c*x+s*y)) = (y+s)^2 + c^2*z^2 ∧
    (1-(c*x+s*y))*(1-(-c*x+s*y)) = 1-x^2-2*s*y+s^2*(1-z^2) := by
  grind

theorem means :
    let w : Rat := 5 - 7*(1/3+1/3+1/3)
    1+w/30=14/15 ∧ 1-w/30=16/15 ∧
    5*((1:Rat)/15+2/3-1) - 7*(1/105+2/15-1/3)=0 := by
  decide +kernel

#print axioms residue
#print axioms intersection
#print axioms opposite
#print axioms det
#print axioms den
#print axioms means
end StudyPulsars
