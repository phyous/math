import Std
/-! The dispersive determinant, plane sections and directional second moment.
No assumption about the Bloch matrix or the value of the integral is hidden here. -/
namespace Transport
open Lean.Grind
variable {R : Type} [CommRing R]

def band (s a b c : R) := (s^2-3)^2 - 4*(a^2+b^2+c^2) + 8*s*a*b*c

theorem exchange (s a b c : R) :
    band (2-(s+1)-1) a b c = band s a b (-c) := by unfold band; grind

theorem sheet (a b c : R) :
    band 1 a b c = 4*((1-a^2)*(1-b^2)-(c-a*b)^2) := by unfold band; grind

theorem onPlane (a b u v : R) (h : a^2 + u^2 = 1) (k : b^2 + v^2 = 1) :
    band 1 a b (a*b-u*v) = 0 ∧ band 1 a b (a*b+u*v) = 0 := by
  rw [sheet, sheet]
  grind

theorem isotropic (x y z : R) :
   (x+y+z)^2+(x+y-z)^2+(x-y+z)^2+(x-y-z)^2 = 4*(x^2+y^2+z^2) := by grind

#print axioms exchange
#print axioms sheet
#print axioms onPlane
#print axioms isotropic
end Transport
