import Std
/- Algebra and count bounds for a moving detector on a square torus.
   The product-of-amplitudes argument is separate. -/
namespace StudyWatch
open Lean.Grind
variable {R : Type} [CommRing R]

-- For odd period, the automorphism z ↦ z² supplies the second relation.
-- Over C the conclusion forces c to equal either a or b.
theorem oddSpectrum (a b c d : R) (h : a+b = c+d)
    (h₂ : (a^2-2)+(b^2-2) = (c^2-2)+(d^2-2)) :
    2*(c-a)*(c-b)=0 := by grind

-- Coefficients of each fourth-order horizontal recurrence.
theorem recurrence (x a b : R) :
    (x^2-a*x+1)*(x^2-b*x+1) =
    x^4-(a+b)*x^3+(2+a*b)*x^2-(a+b)*x+1 := by grind

-- Unvisited positions cannot include a whole adjacent row pair.
-- A zero-containing strip with at least half the rows occupied has
-- enough visits when every such row contributes at least two amplitudes.
-- At the exceptional alternating minimum at least one row contributes three.
theorem strip (rows empty occupied weight : Nat)
    (split : rows = empty + occupied)
    (apart : empty ≤ occupied+1)
    (twice : 2*occupied ≤ weight)
    (isolated : empty = occupied+1 → 2*occupied + 1 ≤ weight) :
    rows ≤ weight := by omega

-- On the 4×4 torus, two transversal diagonals of r samples each
-- cannot both pass the erasure test with both opposing diagonals if r is odd.
theorem fourLower (r a b : Nat) (odd : r % 2 = 1) (count : a+b = r)
    (left : r + 2*a ≤ 2*r) (right : r + 2*b ≤ 2*r) :
    False := by omega

-- For a route of length nine inside two rows, fewer than eight
-- independent samples can remain after one deletion in the shorter row.
theorem twoRows (a b : Nat) (h : a+b = 9) (ord : a ≤ b) :
    (a-1)+4 < 8 := by omega

#print axioms oddSpectrum
#print axioms recurrence
#print axioms strip
#print axioms fourLower
#print axioms twoRows
end StudyWatch
