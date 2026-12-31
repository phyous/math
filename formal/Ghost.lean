import Std

/-! Finite parts of the coded-aperture argument. The trace and limit theorems
use the written proof, as does the interpretation of the Galois group. -/
namespace StudyGhost
open Lean.Grind

-- Select a subset of list positions and multiply its entries.
-- Carry the empty, singleton and higher selections separately.
def linear : List Rat → Rat
 | [] => 0
 | a::xs => a + linear xs

def mixed : List Rat → Rat
 | [] => 0
 | a::xs => (1+a)*mixed xs + a*linear xs

def factors : List Rat → Rat
 | [] => 1
 | a::xs => (1+a)*factors xs

-- Applied to -rho_i chi(x-a_i) in the pixel expansion, or to rho_i^2
-- in the sum of the variances of all orders at least two.
theorem allOrders (xs : List Rat) :
    factors xs = 1 + linear xs + mixed xs := by
  induction xs with
  | nil => rw [linear, mixed, factors]; grind
  | cons a xs h => rw [linear, mixed, factors, h]; grind

-- Average over one sign in each factor when computing the mean pixel variance.
theorem twoSigns {R : Type} [CommRing R] (r a : R) :
    a*(1-r)*(1-a*(1-r)) + a*(1+r)*(1-a*(1+r)) =
      2*(a - a^2*(1+r^2)) := by grind

-- Bracket on a test coordinate, using u = <v,x> and z = <w,x>,
-- c = <v,w>. V and W are the corresponding coordinates of v and w.
theorem transvection {R : Type} [CommRing R] (V W u z c : R) :
    (z*c)*V - (u*(-c))*W = c*(z*V+u*W) := by grind

-- Every source in the six-source example has a prime witnessing a
-- collision at trial position 0 and no second collision elsewhere.
def pos (i : Fin 7) : Nat := ([0,29,31,37,41,43,47] : List Nat).get i
def prime (p : Nat) : Bool :=
  decide (p ≥ 2) && (List.range p).all (fun j => decide (j ≤ 1 ∨ p%j ≠ 0))

set_option maxRecDepth 8000 in
set_option maxHeartbeats 2400000 in
theorem isolated :
    ∀ i : Fin 7, i ≠ 0 →
    prime (pos i) = true ∧ ∀ j k : Fin 7, j < k →
      (pos j % pos i = pos k % pos i ↔ (j = 0 ∧ k = i)) := by decide +kernel

theorem sixVariance :
    mixed (List.replicate 6 (1/4 : Rat)) = 5385/4096 := by decide +kernel

theorem twoSourceConstants :
    (4/9 : Rat) * ((11/16 : Rat) + (1+1/4)^2) = 1 ∧
    2*(11/16 : Rat) = (11/2)*(1/2)^2 := by decide +kernel

-- beta over two exceeds both the most negative systematic score and
-- the competing positive extreme plus the noise allowance.
theorem faintMargin (B noise beta : Rat) :
    (-B + beta/2 > B + noise) ↔ beta > 4*B + 2*noise := by grind

#print axioms allOrders
#print axioms twoSigns
#print axioms transvection
#print axioms isolated
#print axioms sixVariance
#print axioms twoSourceConstants
#print axioms faintMargin
end StudyGhost
