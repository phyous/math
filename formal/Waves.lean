import Std
/-! Positive cubic orbit rule on shell 81. Check all 35 even-exponent
monomials of total degree ≤ 8. The other monomials through degree 9
vanish by sign symmetry. The impossibility search on earlier shells
is a separate integer/rational computation in proof.py. -/
namespace Shell
set_option maxRecDepth 6000
set_option maxHeartbeats 6000000
structure Orbit where
  x : Nat
  y : Nat
  z : Nat
  count : Nat
  num : Nat
def denom := 15052800
def rule : List Orbit :=
  [⟨0,0,9,6,237020⟩,⟨1,4,8,48,164025⟩,⟨3,6,6,24,193968⟩,⟨4,4,7,24,45927⟩]
def oddProd : Nat → Nat
  | 0 => 1
  | n+1 => (2*n+1)*oddProd n
def orbitSum (o : Orbit) (i j k : Nat) : Nat :=
  let x := o.x^2
  let y := o.y^2
  let z := o.z^2
  let m := fun a b c : Nat => a^i*b^j*c^k
  o.count*o.num*(m x y z + m x z y + m y x z + m y z x + m z x y + m z y x)
def exact (i j k : Nat) : Bool :=
  let n := i+j+k
  (rule.map (fun o => orbitSum o i j k)).sum * oddProd (n+1) ==
    6*denom*81^n*oddProd i*oddProd j*oddProd k

theorem size : (rule.map Orbit.count).sum = 102 ∧
    (rule.all fun o => o.num > 0 && o.x^2+o.y^2+o.z^2 == 81) = true := by decide +kernel
theorem table : ((List.range 5).all fun i => (List.range 5).all fun j =>
    (List.range 5).all fun k => i+j+k > 4 || exact i j k) = true := by decide +kernel
theorem moments (i j k : Nat) (h : i+j+k ≤ 4) : exact i j k = true := by
  have H := table
  simp only [List.all_eq_true, List.mem_range, Bool.or_eq_true, decide_eq_true_eq] at H
  exact (H i (by omega) j (by omega) k (by omega)).resolve_left (by omega)
#print axioms size
#print axioms table
#print axioms moments
end Shell
