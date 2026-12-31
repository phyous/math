import Std
namespace StudyPrecisiongap

/- For the contraction in Theorem 3 use a list of
   (square-root weight, real coordinate, multiplicity correction).
   The third coordinate is true for the repeated index. -/
abbrev Node := Rat × Rat × Bool

def lens (b : Bool) : Rat := if b then 2 else 1
def mass : List Node → Rat
  | [] => 0
  | (x,_,b) :: l => lens b*x*x + mass l

def cost : List Node → Rat
  | [] => 0
  | (_,y,b) :: l => (if b then (1/2 : Rat) else 1)*y*y + cost l

def pairing : List Node → Rat
  | [] => 0
  | (x,y,_) :: l => x*y + pairing l

theorem sq_nonneg (t : Rat) : 0 ≤ t*t := by
  by_cases h : 0 ≤ t
  · exact Rat.mul_nonneg h h
  · have k : 0 ≤ -t := by grind
    have q := Rat.mul_nonneg k k
    grind

theorem contraction_squares (l : List Node) (a b : Rat) :
    0 ≤ a*a*mass l - 2*a*b*pairing l + b*b*cost l := by
  induction l with
  | nil => simp [mass, pairing, cost] <;> grind
  | cons t l ih =>
    obtain ⟨x,y,flag⟩ := t
    cases flag
    · have sq := sq_nonneg (a*x-b*y)
      simp only [mass, pairing, cost, lens]
      grind
    · have sq := sq_nonneg (2*a*x-b*y)
      simp only [mass, pairing, cost, lens]
      grind

theorem contraction_bound (l : List Node) (h : 0 < mass l) :
    pairing l * pairing l ≤ mass l * cost l := by
  have pol := contraction_squares l (pairing l) (mass l)
  apply Classical.byContradiction
  intro hi
  have factor : 0 < pairing l * pairing l - mass l * cost l := by grind
  have bad := Rat.mul_pos h factor
  grind

/- The five-cycle edge inequality, using an explicit bipartition
   after merging a and c with the more favorable two neighbors. -/
theorem cycle_bound (a b c d e : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (he : 0 ≤ e) :
    4*(a*b + b*c + c*d + d*e + e*a) ≤ (a+b+c+d+e)^2 := by
  by_cases u : d ≤ e
  · have f : 0 ≤ e-d := by grind
    have z := Rat.mul_nonneg hc f
    have y := Rat.mul_nonneg hb hd
    have k := sq_nonneg (a+c+d-b-e)
    grind
  · have f : 0 ≤ d-e := by grind
    have z := Rat.mul_nonneg ha f
    have y := Rat.mul_nonneg hb he
    have k := sq_nonneg (a+c+e-b-d)
    grind

/- Scalar coefficient identities for D=I+tA on C5.
   The error away from t²+t=1 is displayed explicitly. -/
theorem pentagon_certificate (t : Rat) :
    (1+2*t^2)-(2-t)-t^2 = t^2+t-1 ∧
    2*t-(2-t)*t-t^2 = 0 ∧
    (1+2*t)^2 - 5 = 4*(t^2+t-1) := by
  grind

#print axioms sq_nonneg
#print axioms contraction_squares
#print axioms contraction_bound
#print axioms cycle_bound
#print axioms pentagon_certificate
end StudyPrecisiongap
