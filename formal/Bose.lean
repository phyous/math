import Std

/-! Integer occupation test and the finite overlap estimate.
The limit theorem, trace formula and Selberg bridge are outside this file. -/
namespace StudyBose
open Lean.Grind

-- At most two labels per cycle. Twelve times the survival probability,
-- cut off at occupation five. Counts from the permutation recurrence.
def avoid : Nat → Nat
  | 0 => 12
  | 1 => 12
  | 2 => 12
  | 3 => 8
  | 4 => 5
  | _ => 0

theorem smallCycle : ∀ n : Fin 4,
    (n.val+1)*avoid (n.val+1) = avoid n.val + (if n.val=0 then 0 else avoid (n.val-1)) :=
  by decide +kernel

-- 12^7 times the occupation weight for 1/2, 1/3 and 1/4.
def partition (w : Nat → Nat) : Nat :=
  ((List.range 8).map fun i =>
    ((List.range (8-i)).map fun j =>
      ((List.range (8-i-j)).map fun k =>
        6^i*4^j*3^k*12^(7-i-j-k)*w i*w j*w k).sum).sum).sum

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2400000 in
theorem finiteJoint :
    141710965 * partition avoid =
    130048668 * 12^3 * partition (fun _ => 1) := by decide +kernel

-- If the two exceedance probabilities are a and b, and their joint
-- probability is c, the product error on this mode is c - a*b.
theorem jointError {R : Type} [CommRing R] (a b c : R) :
    (1-a-b+c)-(1-a)*(1-b) = c-a*b := by grind

-- The exact mixed tail for one occupation. Geometric ratios are in [0,1).
def tail (q : Rat) (n : Nat) : Rat :=
  match n with
  | 0 => 0
  | k+1 => 1+q*tail q k

theorem finiteTail (q : Rat) (n : Nat) :
    (1-q)*tail q n = 1-q^n := by
  induction n with
  | zero => rw [tail, Rat.pow_zero]; grind
  | succ k ih =>
    rw [tail,Rat.pow_succ]
    calc
      _ = (1-q) + q*((1-q)*tail q k) := by grind
      _ = _ := by rw [ih]; grind

-- Sum of (a+j)q^j from j=0 up to n-1, with denominators cleared.
def weighted (q a : Rat) (n : Nat) : Rat :=
  match n with
  | 0 => 0
  | k+1 => a+q*weighted q (a+1) k

theorem overlapMoment (q a : Rat) (n : Nat) :
    (1-q)^2*weighted q a n = (1-q)*a+q-q^n*((1-q)*(a+(n:Rat))+q) := by
  induction n generalizing a with
  | zero => rw [weighted,Rat.pow_zero]; grind
  | succ k ih =>
    rw [weighted,Rat.pow_succ]
    calc
      _ = (1-q)^2*a+q*((1-q)^2*weighted q (a+1) k) := by grind
      _ = _ := by rw [ih]; grind

#print axioms smallCycle
#print axioms finiteJoint
#print axioms jointError
#print axioms finiteTail
#print axioms overlapMoment
end StudyBose
