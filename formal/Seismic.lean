import Std

namespace StudySeismic
open Lean.Grind Lean.Grind.OrderedRing

/- For the empirical Gini statistic, d is the old sum of
   unordered pair distances and s the old sum of energies. -/
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.IsLinearOrder R]
    [Std.LawfulOrderLT R] [OrderedRing R]

omit [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R] in
theorem giniChange (x y n d s : R) :
    (d+n*y-s)*(s+x) - (d+n*x-s)*(s+y) = (y-x)*((n+1)*s-d) := by
  grind

theorem increasing (x y n d s : R) (h : x < y)
    (hs : 0 < s) (hd : d ≤ n*s) :
    (d+n*x-s)*(s+y) < (d+n*y-s)*(s+x) := by
  have hp := mul_pos (show 0 < y-x by grind) (show 0 < (n+1)*s-d by grind)
  have hx := giniChange x y n d s
  grind

theorem jointLimit (n : Nat) :
    (865*(n+1) < 1000*n ∧ 865*(n+2) < 1000*(n+1)) ↔ 7 ≤ n := by
  omega

theorem separated (n : Nat) :
    865*(n+1) ≠ 1000*n ∧ 865*(n+2) ≠ 1000*(n+1) := by
  omega

/- A comparison is encoded by the order of the two scores.
   Each win contributes two points, a tie one, a loss zero.
   A comparison in distinct cycles is grouped with its image
   under the exchange of the two ordered histories. Scaling a
   fixed point by two is also allowed. -/

inductive Group where
  | across (ord : Ordering)
  | withinCycle (ord : Ordering)

def win : Ordering → Nat
  | .lt => 0
  | .eq => 1
  | .gt => 2

def count : Group → Nat
  | .across _ => 2
  | .withinCycle _ => 1

def raw : Group → Nat
  | .across o => win o + win o.swap
  | .withinCycle o => win o

def adjusted : Group → Nat
  | .across o => win o + win o.swap
  | .withinCycle _ => 1

def affected : Group → Nat
  | .across _ => 0
  | .withinCycle _ => 1

def total (f : Group → Nat) : List Group → Nat
  | [] => 0
  | g :: gs => f g + total f gs

theorem comparison (g : Group) :
    adjusted g = count g ∧ raw g ≤ count g + affected g ∧ count g ≤ raw g + affected g := by
  cases g with
  | across o => cases o <;> decide
  | withinCycle o => cases o <;> decide

theorem neutral (gs : List Group) :
    total adjusted gs = total count gs ∧
    total raw gs ≤ total count gs + total affected gs ∧
    total count gs ≤ total raw gs + total affected gs := by
  induction gs with
  | nil => simp [total]
  | cons g gs ih =>
    have hg := comparison g
    simp only [total]
    omega

theorem sharp (gs : List Group) (h : ∀ g ∈ gs, g = Group.withinCycle .lt → False)
    (h' : ∀ g ∈ gs, g = Group.withinCycle .eq → False) :
    total raw gs = total count gs + total affected gs := by
  induction gs with
  | nil => simp [total]
  | cons g gs ih =>
    have step := ih (by grind) (by grind)
    have hg : raw g = count g + affected g := by
      have hn := h g (by simp)
      have hn' := h' g (by simp)
      cases g with
      | across o => cases o <;> decide
      | withinCycle o =>
        cases o
        · exact False.elim (hn rfl)
        · exact False.elim (hn' rfl)
        · decide
    simp only [total]
    omega

#print axioms giniChange
#print axioms increasing
#print axioms jointLimit
#print axioms separated
#print axioms comparison
#print axioms neutral
#print axioms sharp

end StudySeismic
