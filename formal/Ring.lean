import Std
/-! Count walk words with horizontal total congruent to 0 modulo 148.
Fast exact expansion in the multinomial basis. Compare the six signed
remainders against independent point counts of the six plane curves.
The test at 149 does not assert a distribution over all primes. -/
namespace Board
set_option maxRecDepth 8000
set_option maxHeartbeats 12000000
def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fac n
def words (j t : Nat) :=
  fac 74 / (fac j * fac t * fac (74-j-t))
def routes (a : Nat) :=
  ((List.range 75).map fun j =>
   ((List.range (75-j)).map fun t =>
     if (a*j+7*t)%148=0 then words j t else 0).sum).sum - 1
def center (n : Nat) : Int := (((n+74)%149 : Nat):Int) - 74
-- Euler's criterion. Sum the negatives of the signed character values.
def trace (a : Nat) : Int :=
  ((List.range 149).map fun x =>
    let e := (1+x^a+x^7)^74 % 149
    if e = 1 then (-1:Int) else if e = 148 then 1 else 0).sum

theorem six : [1,2,3,4,5,6].map (fun a => center (routes a)) =
    [3,6,-7,9,8,-7] := by decide +kernel
theorem curves : [1,2,3,4,5,6].map trace = [3,6,-7,9,8,-7] := by decide +kernel

-- If each move s is replaced by 7-s, a multiple of 2m is sent to
-- the opposite site m. Here the original sum is 2mk, k ≤ 3.
theorem opposite (m k : Nat) (h : 0 < m) (hk : k ≤ 3) :
    (7*m-2*m*k)%(2*m)=m := by
  have h1 : k=0 ∨ k=1 ∨ k=2 ∨ k=3 := by omega
  have a : m % (2*m) = m := Nat.mod_eq_of_lt (by omega)
  have b (z : Nat) : (m + z*(2*m)) % (2*m) = m := by
    rw [Nat.add_mul_mod_self_right,a]
  rw [show 7*m-2*m*k=m+(3-k)*(2*m) by
         rcases h1 with h'|h'|h'|h' <;> rw [h'] <;> omega]
  exact b _
#print axioms six
#print axioms curves
#print axioms opposite
end Board
