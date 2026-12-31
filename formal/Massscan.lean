import Std

namespace StudyMassscan

/- Entries are (layer height, phase cosine at the farther endpoint).
   The start value indexes the closer phase cosine. -/
def byLayers {R : Type} [Lean.Grind.CommRing R] : R → List (R × R) → R
| _, [] => 0
| left, (v,right) :: rest => v*(left-right) + byLayers right rest

def byJumps {R : Type} [Lean.Grind.CommRing R] : R → R → List (R × R) → R
| prev, left, [] => -prev*left
| prev, left, (v,right) :: rest => (v-prev)*left + byJumps v right rest

theorem telescope {R : Type} [Lean.Grind.CommRing R]
    (prev left : R) (xs : List (R × R)) :
    byJumps prev left xs = byLayers left xs - prev*left := by
  induction xs generalizing prev left with
  | nil => rw [byJumps, byLayers]; grind
  | cons x xs ih =>
    cases x
    rw [byJumps, byLayers, ih]
    grind

/- Removing a known coincident term, then undoing a unit phase. -/
theorem isolate {R : Type} [Lean.Grind.CommRing R] (a b c d v w x y : R)
    (phase : a^2+b^2=1) (re : x = a*v+c*w) (im : y = b*v+d*w) :
    a*(x-c*w)+b*(y-d*w)=v := by grind

/- A term of degree j in inverse energy needs a non-vacuum insertion
   as well. Only even orders r contribute to real probabilities. -/
theorem degreeBound (n r j : Nat) (hn : n ≥ 2) (h : j ≥ n-1)
    (insert : r ≥ j+1) (even : r%2=0) :
    r ≥ 2*((n+1)/2) := by omega

theorem examples :
    2*((17+1)/2 : Nat) = 18 ∧
    (32:Rat)/81 + (-8/81)/2 = 28/81 ∧
    (32/81:Rat)^2+(32/81)*(-8/81)+(-8/81)^2/2 = 800/6561 := by decide +kernel

#print axioms telescope
#print axioms isolate
#print axioms degreeBound
#print axioms examples
end StudyMassscan
