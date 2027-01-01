import Std

namespace StudyKasner
open Lean.Grind
set_option maxHeartbeats 1500000
variable {R : Type} [CommRing R]

-- Kasner exponents are (x,y,z)/q. The trace and squared trace identities
-- kill the spatial and normal components of the Ricci tensor.
theorem kasnerVacuum (u : R) :
    let q := u^2 + u + 1
    let x := u * (u+1)
    let y := u+1
    let z := -u
    x+y+z=q ∧ x^2+y^2+z^2=q^2 := by
  dsimp
  grind

-- Two transverse curvatures on the axial ray, after removing the
-- common time power and clearing q². Opposite signs are essential.
theorem nullTide (u : R) :
    let q := u^2 + u + 1
    let x := u * (u+1)
    let y := u+1
    let z := -u
    let c := u * (u+1) * (2*u+1)
    y*(q+x-y)=c ∧ z*(q+x-z) = -c := by
  dsimp
  grind

-- Twice the leading variation of one covariant Riemann component
-- vanishes for a pure-gauge leading amplitude H = ξ ⊗ v + v ⊗ ξ.
theorem pureGauge (a b c d va vb vc vd : R) :
    b*c*(a*vd+va*d) + a*d*(b*vc+vb*c) -
    a*c*(b*vd+vb*d) - b*d*(a*vc+va*c) = 0 := by grind

-- In a null frame (l,m,e1,e2), a covariant tensor annihilating l
-- has only its screen terms left in the Lorentzian contraction.
def nullSquare (ll ln lx ly nn nx ny xx xy yy : R) :=
  2*ll*nn+2*ln^2-4*lx*nx-4*ly*ny+xx^2+2*xy^2+yy^2

theorem screenSquare (ll ln lx ly nn nx ny xx xy yy : R)
    (h₁ : ll=0) (h₂ : ln=0) (h₃ : lx=0) (h₄ : ly=0)
    (h₅ : xx+yy-2*ln=0) :
    nullSquare ll ln lx ly nn nx ny xx xy yy=2*(xx^2+xy^2) := by
  unfold nullSquare
  grind

-- Conjugating by a real screen rotation rotates a trace-free symmetric
-- polarization by twice the angle without changing the contraction norm.
theorem spinTransport (a b c s : R) (h : c^2+s^2=1) :
    let x := a*(c^2-s^2)+b*(2*c*s)
    let y := b*(c^2-s^2)-a*(2*c*s)
    x^2+y^2=a^2+b^2 := by
  dsimp
  have eq : (a*(c^2-s^2)+b*(2*c*s))^2+(b*(c^2-s^2)-a*(2*c*s))^2 =
            (a^2+b^2)*(c^2+s^2)^2 := by grind
  rw [eq,h]
  grind

-- If ν(2−κ)=4 then the doubled gain exponent and the threshold
-- from ν agree in sign after clearing the positive denominator.
theorem growthThreshold (ν κ j : R) (h : ν*(2-κ)=4) :
    ν*(2-(2*j-1)*κ) = 4*((ν-1)-j*(ν-2)) := by grind

#print axioms kasnerVacuum
#print axioms nullTide
#print axioms pureGauge
#print axioms screenSquare
#print axioms spinTransport
#print axioms growthThreshold
end StudyKasner
