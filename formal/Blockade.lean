import Std

namespace StudyBlockade
open Lean.Grind
variable {R : Type} [CommRing R]

-- All equally likely choices between two tile patterns at each of k slots.
def cube (c d : R) : Nat → R
  | 0 => c^2
  | k+1 => cube c d k + cube (c+d) d k

def count : Nat → R
  | 0 => 0
  | k+1 => count k + 1

def ways : Nat → R
  | 0 => 1
  | k+1 => 2 * ways k

-- Sum of squared errors for an arbitrary center. The second term
-- inside parentheses is irreducible when d is nonzero and k is positive.
theorem residualFloor (c d : R) (k : Nat) :
    4 * cube c d k = ways k * ((2*c + count k*d)^2 + count k*d^2) := by
  induction k generalizing c with
  | zero => simp [cube,ways,count] <;> grind
  | succ k ih =>
    rw [cube,ways,count]
    have h₀ := ih c
    have h₁ := ih (c+d)
    grind

-- Forward and backward counts for a list of vacancy or bulk tiles.
-- A 'some m' is a rod covering m+1 cells. 'none' is a vacancy.
def rod : Option Nat → Int
  | none => 0
  | some _ => 1

def unitTile : Option Nat → Int
  | some 0 => 1
  | _ => 0

def spanB : Option Nat → Int
  | none => 0
  | some m => m

-- For an open chain a final bulk tile also admits a last B flip.
def firstRod (ts : List (Option Nat)) : Int :=
  match ts with
  | [] => 1
  | t::_ => rod t

def up : List (Option Nat) → Int
  | [] => 0
  | t::ts => (1 - rod t) + rod t * firstRod ts + up ts

def down : List (Option Nat) → Int
  | [] => 0
  | t::ts => unitTile t + spanB t + down ts

def cells : List (Option Nat) → Int
  | [] => 0
  | t::ts => 1 + spanB t + cells ts

def correction : List (Option Nat) → Int
  | [] => 0
  | t::ts => 2 - rod t - unitTile t + rod t * firstRod ts + correction ts

theorem diagonal (ts : List (Option Nat)) :
    up ts - down ts = correction ts - cells ts := by
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    rw [up, down, correction, cells]
    omega

-- Scaled derivative difference at the dilute endpoint, denominator 72.
theorem dilute (t : R) :
    (36-72*t+72*t^2-53*t^3) - (36-72*t+72*t^2-57*t^3) = 4*t^3 := by
  grind

#print axioms residualFloor
#print axioms diagonal
#print axioms dilute
end StudyBlockade
