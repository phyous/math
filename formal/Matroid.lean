import Std

namespace StudyMatroid

/- A finite codebook X of binary strings stored low bit first in natural
   numbers. Repetitions are harmless. Channel probabilities have common
   denominator a+b+l. The shared masses are a at 0 and b at 1. The
   distinguishing mass l is placed on the input bit. All expressions
   below are numerators before division by (a+b+l)^n. -/

def best (f : Nat → Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => max (f x) (best f xs)

def skip (X : List Nat) := X.map (fun x => x / 2)
def keep (i : Nat) : List Nat → List Nat
  | [] => []
  | x :: xs => if x%2 = i then x/2 :: keep i xs else keep i xs

def cell (i c l : Nat) (f : Nat → Nat) (x : Nat) :=
  (c + if x%2 = i then l else 0) * f (x/2)

theorem one (i c l : Nat) (f : Nat → Nat) (X : List Nat) :
    best (cell i c l f) X ≤ c * best f (skip X) + l * best f (keep i X) := by
  induction X with
  | nil => simp [best, skip, keep]
  | cons x xs ih =>
    have h₀ : c * f (x / 2) ≤ c * best f (skip (x::xs)) :=
      Nat.mul_le_mul_left _ (Nat.le_max_left _ _)
    have h₁ : c * best f (skip xs) ≤ c * best f (skip (x::xs)) :=
      Nat.mul_le_mul_left _ (Nat.le_max_right _ _)
    rw [best, keep]
    apply Nat.max_le.mpr
    by_cases h : x%2 = i
    · rw [ite_eq_left h, best]
      unfold cell
      rw [ite_eq_left h, Nat.add_mul]
      exact ⟨Nat.add_le_add h₀ (Nat.mul_le_mul_left _ (Nat.le_max_left _ _)),
        Nat.le_trans ih (Nat.add_le_add h₁ (Nat.mul_le_mul_left _ (Nat.le_max_right _ _)))⟩
    · rw [ite_eq_right h]
      unfold cell
      rw [ite_eq_right h, Nat.add_zero]
      exact ⟨Nat.le_trans h₀ (Nat.le_add_right _ _),
        Nat.le_trans ih (Nat.add_le_add_right h₁ _)⟩

/-- Sum over all possible output strings. -/
def total : Nat → (Nat → Nat) → Nat
  | 0, f => f 0
  | n+1, f => total n (fun y => f (2*y)) + total n (fun y => f (2*y+1))

theorem boundTotal (n c l : Nat) (f g h : Nat → Nat)
    (hh : ∀ y, f y ≤ c*g y+l*h y) :
    total n f ≤ c*total n g + l*total n h := by
  induction n generalizing f g h with
  | zero => exact hh 0
  | succ n ih =>
    rw [total,total,total,Nat.mul_add,Nat.mul_add,Nat.add_add_add_comm]
    exact Nat.add_le_add (ih _ _ _ (fun y => hh (2*y))) (ih _ _ _ (fun y => hh (2*y+1)))

def law (a b l : Nat) : Nat → Nat → Nat → Nat
  | 0, _ => fun _ => 1
  | n+1, y => cell (y%2) (if y%2 = 0 then a else b) l (law a b l n (y/2))

def mass (a b l n : Nat) (X : List Nat) :=
  total n (fun y => best (law a b l n y) X)

/-- Weight of the distinct traces on an independent reveal mask. When a
    bit is hidden we drop it. When visible we split by its two values.
    At the leaves every nonempty class counts exactly once. -/
def traces (c l : Nat) : Nat → List Nat → Nat
  | 0, X => if X = [] then 0 else 1
  | n+1, X => c*traces c l n (skip X) +
      l*(traces c l n (keep 0 X) + traces c l n (keep 1 X))

theorem projection (a b l n : Nat) (X : List Nat) :
    mass a b l n X ≤ traces (a+b) l n X := by
  induction n generalizing X with
  | zero =>
    simp only [mass,total,law,traces]
    induction X with
    | nil => simp [best]
    | cons x xs ih =>
      rw [best, ite_eq_right (List.cons_ne_nil x xs)]
      apply Nat.max_le.mpr
      split at ih <;> omega
  | succ n ih =>
    let V := fun Z y => best (law a b l n y) Z
    have h₀ : total n (fun y => best (law a b l (n+1) (2*y)) X) ≤
        a * mass a b l n (skip X) + l * mass a b l n (keep 0 X) := by
      apply boundTotal n a l _ (V (skip X)) (V (keep 0 X))
      intro y
      rw [law, show 2*y%2 = 0 by omega, show 2*y/2 = y by omega, ite_eq_left rfl]
      exact one 0 a l _ X
    have h₁ : total n (fun y => best (law a b l (n+1) (2*y+1)) X) ≤
        b * mass a b l n (skip X) + l * mass a b l n (keep 1 X) := by
      apply boundTotal n b l _ (V (skip X)) (V (keep 1 X))
      intro y
      rw [law, show (2*y+1)%2 = 1 by omega, show (2*y+1)/2 = y by omega,
        ite_eq_right (by decide : (1:Nat) ≠ 0)]
      exact one 1 b l _ X
    rw [mass,total,traces,Nat.add_mul,Nat.mul_add,Nat.add_add_add_comm]
    apply Nat.le_trans (Nat.add_le_add h₀ h₁)
    exact Nat.add_le_add
      (Nat.add_le_add (Nat.mul_le_mul_left _ (ih _)) (Nat.mul_le_mul_left _ (ih _)))
      (Nat.add_le_add (Nat.mul_le_mul_left _ (ih _)) (Nat.mul_le_mul_left _ (ih _)))

#print axioms one
#print axioms boundTotal
#print axioms projection

end StudyMatroid
