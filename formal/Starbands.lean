import Std

namespace StudyStarbands

/- Two independent filters separate the two polynomial masks. -/
theorem twoFilters {R : Type} [Lean.Grind.CommRing R] (a b u v : R)
    (hu : (1-u)*a+u*b=0) (hv : (1-v)*a+v*b=0) :
    (v-u)*a=0 ∧ (v-u)*b=0 := by grind

/- The m=3 null vector, after removing a common nonzero factor.
   S denotes sin(i)^2 and c denotes cos(i). -/
theorem degreeSix {R : Type} [Lean.Grind.CommRing R] (S c z u v : R) :
    (1-v)*(-5*c*z)*(2*u*z*(S-z^2)) +
    v*(2*(S-z^2))*(5*(1-u)*c*z^2) =
    10*c*z^2*(S-z^2)*(v-u) := by grind

/- Adding one possible azimuthal order contributes another
   triangular row of real modes. -/
def nullity : Nat → Nat
| 0 => 0
| n+1 => nullity n + 2*(n-1)

theorem countReal (n : Nat) : nullity n = (n-1)*(n-2) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [nullity, ih]
    cases n with
    | zero => rfl
    | succ n =>
      cases n with
      | zero => rfl
      | succ n => simp; grind

/- A root at squared Chebyshev coordinate r and normalized
   measured coordinate y determines C=cos(i)^2. -/
theorem recoverTilt {R : Type} [Lean.Grind.CommRing R] (C r y : R)
    (root : y*(C+(1-C)*r)=r) :
    y*(1-r)*C = r*(1-y) := by grind

#print axioms twoFilters
#print axioms degreeSix
#print axioms countReal
#print axioms recoverTilt
end StudyStarbands
