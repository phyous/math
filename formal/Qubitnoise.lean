import Std

namespace StudyQubitnoise

open Lean.Grind

-- A pure-output channel in adapted bases. Its entry c has real and
-- imaginary parts p,q. Its other off-diagonal z has parts v,w.
theorem pure_input_determinant {R : Type} [CommRing R]
    (t d p q v w : R) :
    (1 + (1-d)*t^2)*(d*t^2) - ((p*t+v*t^2)^2 + (q*t+w*t^2)^2) =
      (d-p^2-q^2)*t^2 - 2*(p*v+q*w)*t^3 + (d*(1-d)-v^2-w^2)*t^4 := by
  grind

-- The determinant floor for the partially dephased, noisy projector.
theorem phase_floor_identity {R : Type} [CommRing R]
    (e k a b : R) (h : a^2 + b^2 = 1) :
    (e + (1-2*e)*a^2)*(e + (1-2*e)*b^2) -
      (k*(1-2*e)*a*b)^2 =
      e*(1-e) + (1-k^2)*(1-2*e)^2*a^2*b^2 := by
  have he : e*(1-2*e)*(a^2 + b^2) = e*(1-2*e) := by rw [h]; grind
  grind

-- Algebra of the top spectral projector. A weight that tends to zero
-- can still contribute to the leading exponential.
theorem off_diagonal_weight {R : Type} [CommRing R]
    (gap u v : R) (h : u^2 + v^2 = 1) :
    gap^2*u^2 - (gap*u*v)^2 = gap^2*u^4 := by
  have hw : gap^2*u^2*(u^2 + v^2) = gap^2*u^2 := by rw [h]; grind
  grind

-- All constants are rational. The proof in the text gives the two
-- transcendental bounds used here, 2L < 96 and exp(L/8) = 64.
theorem finite_certificate :
    (1:Rat)/100 < (1-(2/5:Rat)^2)*(99/100:Rat)^2*(63/64)*(1/64) ∧
    (1:Rat)/24^2 < (2/5:Rat)^2*(99/100:Rat)^2*(63/64)*(1/64) ∧
    (64:Rat) < ((2:Rat)^48/100)*(1/2)*(1/12)^2/96^2 ∧
    (64:Rat) < (2:Rat)^48/100^6 := by
  decide +kernel

#print axioms pure_input_determinant
#print axioms phase_floor_identity
#print axioms off_diagonal_weight
#print axioms finite_certificate
end StudyQubitnoise
