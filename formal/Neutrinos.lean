import Std

namespace StudyNeutrinos

/- Writing F2 = |f|², G2 = |g|² and dot = f·g, this identity clears the
   denominator of ||f/A - g/B||² - (a/A - b/B)² after substitution for
   F2 and G2. It verifies the equality circle criterion. -/
theorem circle {R : Type} [Lean.Grind.CommRing R] (a b A B dot : R) :
  ((a^2-2*A)*B^2+(b^2-2*B)*A^2-2*A*B*dot)-(a*B-b*A)^2
    = A*B*((a^2-2*A)+(b^2-2*B)-2*dot-(a-b)^2) := by grind

/- The excess over the signed-only bound for equal masses. -/
theorem extraOverlapBound {R : Type} [Lean.Grind.CommRing R] (s t : R) :
    (1-s)^2 + t^2 - 2*(1-s)*t = (s+t-1)^2 := by grind

def s : Rat := 4/5
def c : Rat := 999/1000
def beta : Rat := c*(1+c)/2
def m : Rat := s*(1+c)/2
def z : Rat := beta*s^2 + (1-beta)/3
def v : Rat := (1-beta)/3 + beta*(1-s^2)/20

-- For h between 2v/(1-z) and z+2v define a=h(h-2v), b=(1-h)(z-h+2v).
-- The threshold compares m to sqrt(a) + sqrt(b) by clearing radicals.
def criterion (h : Rat) : Bool :=
  let a := h*(h-2*v)
  let b := (1-h)*(z-h+2*v)
  let q := m^2-a-b
  decide (a ≥ 0 ∧ b ≥ 0 ∧ (q ≤ 0 ∨ q^2 ≤ 4*a*b))

def lo : Rat := 12237972/100000000
def hi : Rat := 12237973/100000000

theorem capBracket :
    s^2 < 2*c^2-1 ∧ z > m^2 ∧ m^2 > z*(z+2*v) ∧
    2*v/(1-z) < lo ∧ lo < hi ∧ hi < z+2*v ∧ z+2*v < 1 ∧
    criterion lo = true ∧ criterion hi = false ∧
    (1-hi)/2 > 43881/100000 := by decide +kernel

#print axioms circle
#print axioms extraOverlapBound
#print axioms capBracket
end StudyNeutrinos
