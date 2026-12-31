import Std
/-! Compute C(H) for the two schedules using only the primitive-pair
formula of the paper. Both sets of times are represented in sixths of a day.
The passage to this average and optimality across all schedules are separate. -/
namespace Cadence
def cubeSum (a x y : Nat) : Nat :=
  let u := a*x%6
  let v := a*y%6
  (min u v)^3 + (max u v-min u v)^3 + (6-max u v)^3

def pairs := (List.range 6).flatMap fun a =>
  ((List.range 6).filter (fun b => Nat.gcd (Nat.gcd a b) 6 == 1)).map fun b => (a,b)
def C (x y : Nat) : Rat :=
    ((pairs.map fun p => cubeSum p.1 x y).sum : Nat) / (pairs.length * (216 : Rat))

theorem schedules : pairs.length = 24 ∧ C 1 3 = 7/24 ∧ C 2 4 = 1/3 ∧
    8*C 1 3 = 7*C 2 4 := by decide +kernel

-- Every choice of three distinct times on the four-hour grid, modulo translation.
theorem grid : ((List.range 6).all fun y =>
    (List.range y).all fun x => x == 0 || (decide (C 1 3 ≤ C x y ∧ C x y ≤ C 2 4))) = true := by
  decide +kernel

theorem gapIdentity {R : Type} [Lean.Grind.CommRing R] (x y z : R) (h : x+y+z=1) :
    2*(x^3+y^3+z^3)=2-3*(x*(1-x)+y*(1-y)+z*(1-z))+6*x*y*z := by
  have hz : z = 1 - x - y := by grind
  rw [hz]
  grind
#print axioms schedules
#print axioms grid
#print axioms gapIdentity
end Cadence
