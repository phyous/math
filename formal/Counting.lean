import Std

namespace StudyCounting
set_option maxHeartbeats 1000000

-- Sites are numbered 0,...,L-1. Rotate the proposed interval to [0,d].
-- I(t,r) contains both endpoints, is no longer, and d+1 is short.
theorem short_arc {L d t r i j : Nat}
    (short : 2*d < L) (start : t < L) (size : r ≤ d)
    (left : i ≤ r) (right : j ≤ r)
    (zero : t+i=0 ∨ t+i=L) (last : t+j=d ∨ t+j=d+L) :
    t=0 ∧ r=d ∧ i=0 ∧ j=d := by
  omega

theorem wrap_lift {L t i b : Nat} (_hp : 0 < L)
    (ht : t < L) (hi : i < L) (h : (t+i)%L=b) :
    t+i=b ∨ t+i=b+L := by
  by_cases hl : t+i < L
  · rw [Nat.mod_eq_of_lt hl] at h
    exact Or.inl h
  · rw [Nat.mod_eq_sub_mod (by omega : L ≤ t+i),
        Nat.mod_eq_of_lt (by omega : t+i-L < L)] at h
    omega

theorem unique_start {L d t r i j : Nat}
    (short : 2*d < L) (start : t < L) (size : r ≤ d)
    (left : i ≤ r) (right : j ≤ r)
    (zero : (t+i)%L=0) (last : (t+j)%L=d) :
    t=0 ∧ r=d := by
  have x := wrap_lift (by omega : 0 < L) start (by omega : i < L) zero
  have y := wrap_lift (by omega : 0 < L) start (by omega : j < L) last
  have z := short_arc short start size left right (by omega) y
  exact ⟨z.1, z.2.1⟩

-- Discrete second differences at a fixed integer-valued coefficient.
-- Sum d_k for k = 1,...,n, with the index of d beginning at 0.
def accum (u : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => accum u n + u n

def diff (u : Nat → Int) (n : Nat) := u (n+1) - u n
def mark (u : Nat → Int) (n : Nat) :=
  diff u n - if n=0 then 0 else diff u (n-1)

theorem bulk (u : Nat → Int) (n : Nat) :
    accum (mark u) (n+1) = diff u n := by
  induction n with
  | zero => simp [accum, mark]
  | succ n ih =>
    rw [accum, ih]
    simp [mark]
    omega

theorem surface (u : Nat → Int) (hu : u 0 = 0) (n : Nat) :
    accum (fun i => (i : Int) * mark u i) n =
    (n : Int) * accum (mark u) n - u n := by
  induction n with
  | zero => simp [hu, accum]
  | succ n ih =>
    have b := bulk u n
    rw [accum] at b
    rw [accum, ih, accum]
    unfold diff at b
    push_cast
    grind

theorem reconstruct (u : Nat → Int) (hu : u 0 = 0) (n : Nat) :
    (n : Int) * accum (mark u) n -
    accum (fun i => (i : Int) * mark u i) n = u n := by
  rw [surface u hu]
  omega

#print axioms short_arc
#print axioms wrap_lift
#print axioms unique_start
#print axioms bulk
#print axioms surface
#print axioms reconstruct
end StudyCounting
