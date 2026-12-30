import Std

namespace StudyTriangle

/- D(k) = order imbalance at angle theta+beta+k alpha on a shell.
   E(k) is the corresponding quantity on the next larger shell at
   theta+k alpha. Neither can absorb a nonzero alternating sequence. -/
theorem rotationObstruction (D E : Nat → Int) (K : Nat)
    (alt : ∀ k, D (k+1) + D k = 0)
    (linked : ∀ k, E (k+1) + E k + D k = 0)
    (hb : ∀ k, -(K : Int) ≤ E k ∧ E k ≤ (K : Int)) : D 0 = 0 := by
  have evenD (k : Nat) : D (2*k) = D 0 := by
    induction k with
    | zero => rfl
    | succ k ih =>
      rw [show 2*(k+1) = 2*k+1+1 by omega]
      have a := alt (2*k)
      have b := alt (2*k+1)
      omega
  have evenE (k : Nat) : E (2*k) = E 0 + (2*(k:Int))*D 0 := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [show 2*(k+1) = 2*k+1+1 by omega, Int.natCast_add]
      have a := linked (2*k)
      have b := linked (2*k+1)
      have c := alt (2*k)
      have d := evenD k
      grind
  have p := evenE (K+1)
  have h0 := hb 0
  have h1 := hb (2*(K+1))
  have hk : 0 ≤ 2*((K+1:Nat):Int) := by omega
  by_cases t : 0 < D 0
  · have z := Int.mul_le_mul_of_nonneg_left (show 1 ≤ D 0 by omega) hk
    rw [Int.mul_one] at z
    omega
  by_cases w : D 0 < 0
  · have z := Int.mul_le_mul_of_nonneg_left (show D 0 ≤ -1 by omega) hk
    rw [Int.mul_neg_one] at z
    omega
  omega

/- a,b,c and d,e,f stand for the three samples of the visibility of
   a component and their conjugates in cyclic order. -/
theorem cycleProduct {R : Type} [Lean.Grind.CommRing R] (a b c d e f : R) :
    (a*e)*(b*f)*(c*d) = (d*b)*(e*c)*(f*a) := by grind

abbrev G := Int × Int
def times (a b : G) : G := (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def root (j : Int) : G :=
  match j % 4 with
  | 0 => (1,0)
  | 1 => (0,1)
  | 2 => (-1,0)
  | _ => (0,-1)
def shifted (u j : Int) : G := (u + (root j).1, (root j).2)
def visibility (sign x y : Int) : G :=
  times (times (shifted 2 (sign*x)) (shifted 2 (-sign*y))) (shifted 3 (2*x+3*y))
def triple (s : Int) : Int :=
  (times (times (visibility s (-2) 1) (visibility s 1 (-1))) (visibility s 1 0)).1

theorem unequalTriangle : triple 1 = 1440 ∧ triple (-1) = 0 ∧
    (1440:Rat) / (36^3) = 5/162 := by decide +kernel

#print axioms rotationObstruction
#print axioms cycleProduct
#print axioms unequalTriangle
end StudyTriangle
