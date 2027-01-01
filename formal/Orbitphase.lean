import Std
namespace StudyOrbitphase

/-- Each entry stores the weight in a normalized row, then the defect. -/
def mass : List (Rat × Rat) → Rat
  | [] => 0
  | (p, _) :: xs => p + mass xs

def loss : List (Rat × Rat) → Rat
  | [] => 0
  | (p, s) :: xs => p*s + loss xs

def retained : List (Rat × Rat) → Rat
  | [] => 0
  | (p, s) :: xs => p*(1-s) + retained xs

theorem row_moment (xs : List (Rat × Rat)) :
    loss xs + retained xs = mass xs := by
  induction xs with
  | nil => simp [loss, retained, mass] <;> grind
  | cons x xs ih =>
    rcases x with ⟨p,s⟩
    simp only [loss, retained, mass]
    grind

/-- Monotone tilting. The prefix and complement have masses a,b and
    average squared radii r,s. p is the next prefix mass. -/
theorem prefix_tilt (a b r s p : Rat)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a+b=1)
    (hrs : r ≤ s) (ht : 0 < a*r+b*s) (hp : p*(a*r+b*s)=a*r) :
    p ≤ a := by
  have h := Rat.mul_nonneg (Rat.mul_nonneg ha hb) (show 0 ≤ s-r by grind)
  have h1 : (a+b)*(a*r)=a*r := by rw [hab]; grind
  apply Classical.byContradiction
  intro no
  have h2 := Rat.mul_pos (show 0 < p-a by grind) ht
  grind

/-- Per-mode entries for a finite observation horizon and an interior cutoff. -/
structure Entry where
  s : Rat
  first : Rat
  rest : Rat

def spent (cut : Rat) : List Entry → Rat
  | [] => 0
  | e :: es => (if cut ≤ e.s then (e.first+e.rest)*e.s else 0) + spent cut es

def late (cut : Rat) : List Entry → Rat
  | [] => 0
  | e :: es => (if cut ≤ e.s then e.rest*e.s else 0) + late cut es

def early (cut : Rat) : List Entry → Rat
  | [] => 0
  | e :: es => (if cut ≤ e.s then 0 else e.first*e.s) + early cut es

def observed : List Entry → Rat
  | [] => 0
  | e :: es => e.first*e.s + observed es

theorem cumulative (xs : List Entry) (cut : Rat) :
    observed xs = spent cut xs - late cut xs + early cut xs := by
  induction xs with
  | nil => simp [observed, spent, late, early] <;> grind
  | cons x xs ih =>
    simp only [observed, spent, late, early]
    split <;> grind

/-- Formula (19), before division by the positive denominator. -/
theorem disk_identity (a b c d : Rat) :
    (1-a*c-b*d)^2 + (a*d-b*c)^2 - ((a-c)^2+(b-d)^2) =
      (1-a^2-b^2)*(1-c^2-d^2) := by
  grind

/-- Numerator of the binary phase from the first n reversed digits. -/
def rev : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, x => 2^n*(x%2) + rev n (x/2)

theorem rev_bound (n x : Nat) : rev n x < 2^n := by
  induction n generalizing x with
  | zero => simp [rev]
  | succ n ih =>
    have h := ih (x/2)
    rw [rev, Nat.pow_succ]
    rcases (show x%2=0 ∨ x%2=1 by omega) with he | he
    · rw [he, Nat.mul_zero]; omega
    · rw [he, Nat.mul_one]; omega

theorem aligned (n x k : Nat) : rev n (x+2^n*k) = rev n x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [rev, rev, Nat.pow_succ]
    have h : 2^n*2*k = 2^n*k*2 := by
      rw [Nat.mul_assoc, Nat.mul_comm 2 k, Nat.mul_assoc]
    rw [h, show (x+2^n*k*2)%2=x%2 by omega,
        show (x+2^n*k*2)/2=x/2+2^n*k by omega, ih]

/-- The aligned set of numerators occupies all positions of its grid. -/
theorem distinct (n x y : Nat) (hx : x < 2^n) (hy : y < 2^n)
    (he : rev n x = rev n y) : x=y := by
  induction n generalizing x y with
  | zero => simp at hx hy; omega
  | succ n ih =>
    rw [Nat.pow_succ] at hx hy
    rw [rev, rev] at he
    have he1 := rev_bound n (x/2)
    have he2 := rev_bound n (y/2)
    have hm : x%2=y%2 := by
      rcases (show x%2=0 ∨ x%2=1 by omega) with xx|xx <;>
        rcases (show y%2=0 ∨ y%2=1 by omega) with yy|yy <;>
        simp only [xx, yy, Nat.mul_zero, Nat.mul_one] at he <;> omega
    rw [hm] at he
    have hh := ih (x/2) (y/2) (by omega) (by omega) (by omega)
    omega

#print axioms row_moment
#print axioms prefix_tilt
#print axioms cumulative
#print axioms disk_identity
#print axioms rev_bound
#print axioms aligned
#print axioms distinct
end StudyOrbitphase
