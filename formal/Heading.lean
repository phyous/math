import Std

namespace StudyHeading
open Lean.Grind

-- The time component after a boost, a rotation by angle with
-- cosine r and a reverse boost. x is sin(angle/2)^2.
theorem reverse_trace {R : Type} [CommRing R] (c s r x : R)
    (boost : c^2-s^2 = 1) (angle : r = 1-2*x) :
    c*c-s*r*s = 1 + 2*s^2*x := by
  grind

-- Finite weighted kernel estimate. Each triple records a pair of
-- input coefficients and a nonnegative bound on its matrix element.
structure Term where
  a : Rat
  b : Rat
  k : Rat
  pos : 0 ≤ k

def quadratic : List Term → Rat
  | [] => 0
  | t :: l => t.k*(t.a*t.b) + quadratic l

def rows : List Term → Rat
  | [] => 0
  | t :: l => t.k*(t.a^2+t.b^2) + rows l

theorem schur (l : List Term) : 2*quadratic l ≤ rows l := by
  induction l with
  | nil => simp [quadratic, rows]
  | cons t l ih =>
    have sq : 0 ≤ (t.a-t.b)*(t.a-t.b) := by
      by_cases h : t.b ≤ t.a
      · exact Rat.mul_nonneg (by grind) (by grind)
      · have h' : 0 ≤ (t.b-t.a)*(t.b-t.a) := Rat.mul_nonneg (by grind) (by grind)
        grind
    have h := Rat.mul_nonneg t.pos sq
    dsimp [quadratic, rows]
    grind

-- For the light cells, the surviving sum of squares is at most
-- the mass threshold times total mass, for any finite partition.
def light (u : Rat) : List Rat → Rat
  | [] => 0
  | x :: l => (if x ≤ u then x*x else 0) + light u l

theorem light_cells (u : Rat) (hu : 0 ≤ u)
    (l : List Rat) (hp : ∀ x ∈ l, 0 ≤ x) :
    light u l ≤ u*l.sum := by
  induction l with
  | nil => simp [light]
  | cons x l ih =>
    have hx := hp x (by simp)
    have h := ih (by grind)
    dsimp [light]
    split
    · have := Rat.mul_nonneg hx (show 0 ≤ u-x by grind)
      grind
    · have := Rat.mul_nonneg hu hx
      grind

-- A packet outside the useful error threshold is excluded. The
-- remaining false-alarm volumes are each bounded by scale times
-- their cell probability.
theorem volumes (scale : Rat) (l : List (Rat × Rat))
    (h : ∀ x ∈ l, x.2 ≤ scale*x.1) :
    (l.map Prod.snd).sum ≤ scale*(l.map Prod.fst).sum := by
  induction l with
  | nil => simp
  | cons p l ih =>
    have hp := h p (by simp)
    have tail := ih (by grind)
    rw [List.map_cons, List.map_cons, List.sum_cons, List.sum_cons]
    grind

-- Combining the last completed-flight time s and a precision budget b.
theorem effective (t s b : Rat) :
    s + max 0 (t-s-b) = max s (t-b) := by
  grind

#print axioms reverse_trace
#print axioms schur
#print axioms light_cells
#print axioms volumes
#print axioms effective
end StudyHeading
