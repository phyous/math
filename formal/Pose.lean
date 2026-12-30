import Std

/-! Identities for the impossibility proof and the ellipse design.
    Write complex numbers as real pairs. In secant, v₁=(a,b), v₂=(h,k),
    R₁=(c,s), R₂=(d,q) are pose coordinates in the body frame.
    Polynomial remainders make the identities valid over any commutative
    ring. In the application the rotations and body tags are unit vectors. -/

namespace StudyPose
open Lean.Grind

theorem secant {F : Type} [CommRing F] (a b h k c s d q : F) :
    let x := c*a-s*b-d*h+q*k
    let y := s*a+c*b-q*h-d*k
    (a^2+b^2-h^2-k^2)*((c-d)^2+(s-q)^2)
      - 2*(x*((c-d)*(a-h)-(s-q)*(b-k)) + y*((s-q)*(a-h)+(c-d)*(b-k)))
    = -((a-h)^2+(b-k)^2)*(c^2+s^2-d^2-q^2) := by
  dsimp
  grind

-- (x,y) is the translation, (a m,b n) is the anchor and (m,n) the tag.
theorem harmonics {F : Type} [CommRing F] (x y a b m n c s : F) :
    (x+c*m-s*n-a*m)^2+(y+s*m+c*n-b*n)^2
      - (a*m)^2 - (b*n)^2 - m^2 - n^2 =
    x^2+y^2 - (a+b)*c
      + 2*((c*x+s*y-a*x)*m+(-s*x+c*y-b*y)*n)
      + (b-a)*(c*(m^2-n^2)-s*(2*m*n))
      + (c^2+s^2-1)*(m^2+n^2) - (a+b)*c*(m^2+n^2-1) := by
  grind

-- One mechanism for a collision with four cardinal directions.
theorem four (a b m n : Int) (h : m*n = 0) :
    (-n-a*m)^2+(m-b*n)^2 = (n-a*m)^2+(-m-b*n)^2 := by
  grind

#print axioms secant
#print axioms harmonics
#print axioms four
end StudyPose
