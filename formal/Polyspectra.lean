import Std
namespace StudyPolyspectra
open Lean.Grind.AddCommGroup Lean.Grind.AddCommMonoid

/- A sampled product with a single exceptional term fixes it. -/
theorem singleton {H : Type} [Lean.Grind.AddCommGroup H] (v c s : H)
    (h : v+s=0) (h' : c+s=0) : v=c :=
  (add_left_inj s).mp (h.trans h'.symm)

/- Compare two zero-sum tuples differing by a displacement h and -h. -/
theorem movePair {H : Type} [Lean.Grind.AddCommGroup H] (x y xh yh s : H)
    (h : x+yh+s=0) (h' : xh+y+s=0) : xh-x=yh-y := by
  apply sub_eq_iff.mpr
  apply (add_left_inj y).mp
  rw [add_comm (yh-y) x, add_assoc, sub_add_cancel]
  exact (add_left_inj s).mp (h'.trans h.symm)

/- The mode increments at h, k and h+k agree by telescoping. -/
theorem telescope {H : Type} [Lean.Grind.AddCommGroup H] (x xh xhk a b c : H)
    (h : xh-x=a) (k : xhk-xh=b) (hk : xhk-x=c) : c=a+b := by
  rw [← hk]
  apply sub_eq_iff.mpr
  rw [add_comm a b, add_assoc, ← sub_eq_iff.mp h, ← sub_eq_iff.mp k]

theorem countIndicators (j : Nat) :
    j ≤ (if j=1 then 1 else 0)+j*(j-1) ∧
    (if 2≤j then 2 else 0) ≤ j*(j-1) := by
  by_cases h : j≤1
  · have : j=0 ∨ j=1 := by omega
    rcases this with t|t <;> subst t <;> decide
  · have : 2 ≤ j := by omega
    have h1 : j * 1 ≤ j*(j-1) := Nat.mul_le_mul_left _ (by omega)
    split <;> omega

/- The extra finite sign ambiguity for seven sampled products. -/
def rows : List (Nat × Nat × Nat) :=
  [(5,2,0),(6,6,2),(1,5,1),(0,6,1),(6,4,4),(4,2,1),(3,1,3)]

def sign (i : Nat) : Int := if i=3 then -1 else 1
def good (r : Nat × Nat × Nat) : Bool :=
  (r.1+r.2.1+r.2.2)%7 == 0 && sign r.1 * sign r.2.1 * sign r.2.2 == 1

theorem coveredException :
    rows.all good = true ∧
    (List.range 7).all (fun k => rows.any (fun r =>
       k==r.1 || k==r.2.1 || k==r.2.2)) = true ∧
    good (3,0,4) = false := by decide +kernel

#print axioms singleton
#print axioms movePair
#print axioms telescope
#print axioms countIndicators
#print axioms coveredException
end StudyPolyspectra
