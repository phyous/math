import Std

namespace StudySlide

-- A possible competing pair (x,y) in a coordinate where both intended
-- labels equal ref. Equality of the linear digits is x+y = 2*ref.
structure Coord where
  ref : Int
  x : Int
  y : Int
  balance : x+y = 2*ref

def excess : List Coord → Int
  | [] => 0
  | c::cs => c.x^2+c.y^2-2*c.ref^2 + excess cs

theorem square (z : Int) : 0 ≤ z^2 := by
  by_cases h : 0 ≤ z
  · have := Int.mul_nonneg h h; grind
  · have := Int.mul_nonneg (show 0 ≤ -z by omega) (show 0 ≤ -z by omega); grind

theorem lower (cs : List Coord) : 0 ≤ excess cs := by
  induction cs with
  | nil => decide
  | cons c cs ih =>
    have b := c.balance
    have id : c.x^2+c.y^2-2*c.ref^2 = 2*(c.x-c.ref)^2 := by
      have : c.y=2*c.ref-c.x := by omega
      rw [this]
      grind
    have := square (c.x-c.ref)
    simp only [excess,id]
    omega

theorem neutral (cs : List Coord) (zero : excess cs = 0) :
    ∀ c ∈ cs, c.x = c.ref ∧ c.y = c.ref := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    have b := c.balance
    have id : c.x^2+c.y^2-2*c.ref^2 = 2*(c.x-c.ref)^2 := by
      have : c.y=2*c.ref-c.x := by omega
      rw [this]
      grind
    have := square (c.x-c.ref)
    have l := lower cs
    simp only [excess,id] at zero
    have eq : (c.x-c.ref)^2 = 0 := by omega
    have val : c.x = c.ref := by
      by_cases h1 : c.x < c.ref
      · have := Int.mul_pos (show 0 < c.ref-c.x by omega) (show 0 < c.ref-c.x by omega); grind
      by_cases h2 : c.ref < c.x
      · have := Int.mul_pos (show 0 < c.x-c.ref by omega) (show 0 < c.x-c.ref by omega); grind
      omega
    intro d hd
    rcases List.mem_cons.mp hd with r | r
    · subst d;omega
    · exact ih (by omega) d r

-- Move the one changing coordinate to the front. Equal linear and
-- squared-norm digits force the unique unordered unit edge in all dimensions.
theorem uniqueEdge (a x y : Int) (cs : List Coord)
    (sum : x+y = 2*a+1)
    (norm : x^2+y^2+excess cs = a^2+(a+1)^2) :
    ((x=a ∧ y=a+1) ∨ (y=a ∧ x=a+1)) ∧
    ∀ c ∈ cs, c.x = c.ref ∧ c.y = c.ref := by
  have l := lower cs
  have id : 2*(x-a)*(x-a-1)+excess cs=0 := by
    have : y=2*a+1-x := by omega
    rw [this] at norm
    grind
  have ends : x=a ∨ x=a+1 := by
    by_cases h : x<a
    · have pos := Int.mul_pos (show 0 < 2*(a-x) by omega) (show 0 < a+1-x by omega)
      grind
    by_cases h' : a+1<x
    · have pos := Int.mul_pos (show 0 < 2*(x-a) by omega) (show 0 < x-a-1 by omega)
      omega
    omega
  constructor
  · omega
  · apply neutral
    rcases ends with eq | eq <;> rw [eq] at id <;> grind

#print axioms square
#print axioms lower
#print axioms neutral
#print axioms uniqueEdge
end StudySlide
