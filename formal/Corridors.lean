import Std
namespace StudyCorridors
open Lean.Grind
variable {R : Type} [CommRing R]

def shape (v : List (R × R)) (x : R) : R :=
  match v with
  | [] => 0
  | (w,l) :: ts => w * (1-l*x)^2 + shape ts x

-- One interval keeps a fixed list of contributing directions.
theorem spline (v : List (R × R)) (x h : R) :
    shape v x - 3*shape v (x+h) + 3*shape v (x+2*h) - shape v (x+3*h) = 0 := by
  induction v with
  | nil => simp [shape] <;> grind
  | cons t ts ih =>
    rcases t with ⟨w,l⟩
    simp only [shape]
    grind

-- Multiply the signed third difference of x^(-k) by the product
-- of all four denominators. Each coefficient on the right is positive.
def tail (x h : R) (k : Nat) : R :=
  ((x+h)*(x+2*h)*(x+3*h))^k -
   3*(x*(x+2*h)*(x+3*h))^k +
   3*(x*(x+h)*(x+3*h))^k -
   (x*(x+h)*(x+2*h))^k

set_option maxHeartbeats 3000000 in
theorem dimensionSeven (x h : R) :
    tail x h 6 = 12*h^3*(3*h+2*x)*(3*h^2+3*h*x+x^2)*
      (432*h^12 + 4032*h^11*x + 17220*h^10*x^2 + 44604*h^9*x^3 +
      78309*h^8*x^4 + 98658*h^7*x^5 + 90846*h^6*x^6 + 60732*h^5*x^7 +
      28875*h^4*x^8 + 9450*h^3*x^9 + 2016*h^2*x^10 + 252*h*x^11 + 14*x^12) := by
  unfold tail
  grind

set_option maxHeartbeats 4000000 in
theorem dimensionEight (x h : R) :
    tail x h 7 = 6*h^3*
      (46656*h^18 + 598752*h^17*x + 3619728*h^16*x^2 + 13709304*h^15*x^3 +
       36491868*h^14*x^4 + 72594018*h^13*x^5 + 112037443*h^12*x^6 +
       137309928*h^11*x^7 + 135428951*h^10*x^8 + 108112284*h^9*x^9 +
       69835143*h^8*x^10 + 36309672*h^7*x^11 + 15043399*h^6*x^12 +
       4888926*h^5*x^13 + 1217118*h^4*x^14 + 223776*h^3*x^15 + 28602*h^2*x^16 +
       2268*h*x^17 + 84*x^18) := by
  unfold tail
  grind

#print axioms spline
#print axioms dimensionSeven
#print axioms dimensionEight
end StudyCorridors
