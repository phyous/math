import Std

namespace StudyDispersion

-- All cuts x, ..., x+R-1. Absolute lattice coordinates can be negative.
def count (f : Int → Bool) (x : Int) : Nat → Int
  | 0 => 0
  | n+1 => count f x n + if f (x+n) then 1 else 0

def interval (a b : Int) (t : Int) : Bool := decide (a ≤ t ∧ t < b)

theorem overlap (x a b : Int) (R : Nat) :
    count (interval a b) x R = max 0 (min (x+R) b - max x a) := by
  induction R with
  | zero => simp [count]; omega
  | succ n ih =>
    simp only [count, ih, interval, decide_eq_true_eq]
    split <;> omega

-- Two cut assignments disagree on the symmetric difference of the intervals.
theorem disagreement (x y : Int) (R : Nat) :
    (R : Int) - count (interval y (y+R)) x R +
      ((R : Int) - count (interval x (x+R)) y R)
    = 2 * min (R : Int) (max (x-y) (y-x)) := by
  rw [overlap, overlap]
  omega

def blocked (r : Nat) : List Int → Int → Bool
  | [], _ => false
  | i::l, t => interval (i-r) (i+r+1) t || blocked r l t

theorem union_bound (f g : Int → Bool) (x : Int) (R : Nat) :
    count (fun i => f i || g i) x R ≤ count f x R + count g x R := by
  induction R with
  | zero => simp [count]
  | succ n ih =>
    simp only [count]
    simp only [Bool.or_eq_true]
    split <;> split <;> split <;> grind

theorem near (x : Int) (R r : Nat) (sites : List Int) :
    count (blocked r sites) x R ≤ (2*(r:Int)+1)*sites.length := by
  induction sites with
  | nil =>
    simp [blocked]
    induction R with
    | zero => simp [count]
    | succ n ih => simpa [count] using ih
  | cons i l ih =>
    have h := union_bound (interval (i-r) (i+r+1)) (blocked r l) x R
    rw [overlap] at h
    change count (fun t => interval (i-r) (i+r+1) t || blocked r l t) x R ≤ _
    rw [List.length_cons, show ((↑(l.length + 1) : Int)) = (l.length:Int)+1 by omega, Int.mul_add, Int.mul_one]
    omega

theorem both_sides (x z t : Int) (R : Nat) (sites : List Int)
    (hx : x ∈ sites) (hz : z ∈ sites)
    (diam : x+R ≤ z) (cut : interval x (x+R) t) :
    (∃ i ∈ sites, i ≤ t) ∧ (∃ j ∈ sites, t < j) := by
  simp [interval] at cut
  exact ⟨⟨x, hx, cut.1⟩, ⟨z, hz, by omega⟩⟩

#print axioms overlap
#print axioms union_bound
#print axioms disagreement
#print axioms near
#print axioms both_sides
end StudyDispersion
