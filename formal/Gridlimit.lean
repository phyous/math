import Std
namespace StudyGridlimit

/- Rank and counting steps. The analytic input about differentials and
   the existence of a sparse block decomposition are paper arguments. -/

theorem copyMinimum (extra missing base copied : Nat)
    (h : extra ≤ missing + copied) :
    base + extra ≤ missing + base + copied := by omega

theorem emptyMin (e x r g : Nat) (h : x ≤ e) :
    e - x + r + g ≤ e ↔ r + g ≤ x := by omega

theorem rigidBlocks (v blocks sizes rank edges : Nat)
    (nonempty : 1 ≤ blocks)
    (split : rank + 3 * blocks = 2 * sizes)
    (upper : rank + 3 ≤ 2 * v)
    (sparse : edges + 5 * blocks ≤ 3 * sizes) :
    edges + 2 ≤ rank + v := by omega

theorem witness (edges v rank graphic : Nat)
    (enough : 3*v ≤ edges+4)
    (plane : rank+3 ≤ 2*v) (forest : graphic+1 ≤ v) :
    rank + graphic ≤ edges := by omega

theorem bipartite (a b : Nat) :
    4*(a*b) ≤ (a+b)*(a+b) := by
  have h : 2*(a*b) ≤ a*a+b*b := by
    rcases Nat.le_total a b with h|h
    · obtain ⟨c,rfl⟩ := Nat.exists_eq_add_of_le h
      simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm c a]
      omega
    · obtain ⟨c,rfl⟩ := Nat.exists_eq_add_of_le h
      simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm c b]
      omega
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm b a]
  omega

theorem atLeastEleven (v e : Nat)
    (nv : 2 ≤ v) (edges : 3*v ≤ e+4) (cap : 4*e ≤ v*v) :
    11 ≤ v := by
  by_cases h : 11 ≤ v
  · exact h
  have low := Nat.mul_le_mul_left v nv
  have t := Nat.mul_le_mul_right (v-2) (show v ≤ 10 by omega)
  rw [Nat.mul_sub] at t
  rw [Nat.mul_comm v 2] at low t
  omega

theorem leastPairs (a b e : Nat) (nv : 2 ≤ a+b)
    (edges : 3*(a+b) ≤ e+4) (cap : e ≤ a*b) :
    29 ≤ e := by
  have h := bipartite a b
  have k := atLeastEleven (a+b) e nv edges (by omega)
  omega

theorem splitEleven (a b : Nat) (v : a+b = 11)
    (cap : 29 ≤ a*b) :
    (a = 5 ∧ b = 6) ∨ (a = 6 ∧ b = 5) := by
  have h : a ≤ 11 := by omega
  revert b
  -- Small finite split after the unbounded area argument.
  match a with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 =>
    intro b hv hb
    omega
  | _+12 => omega

/- Every complete grid containing a witness has area at least 30,
   with equality only for the indicated shapes. -/
theorem completeGrid (a b n m e : Nat)
    (nv : 2 ≤ a+b) (edges : 3*(a+b) ≤ e+4) (cap : e ≤ a*b)
    (left : a ≤ n) (right : b ≤ m) :
    30 ≤ n*m ∧ (n*m = 30 → (n = 5 ∧ m = 6) ∨ (n = 6 ∧ m = 5)) := by
  have h := bipartite a b
  have k := atLeastEleven (a+b) e nv edges (by omega)
  have full := Nat.mul_le_mul left right
  by_cases s : n*m ≤ 30
  · have split := splitEleven a b (by omega) (by omega)
    rcases split with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
    · have p := Nat.mul_le_mul_left n right
      have q := Nat.mul_le_mul_right m left
      omega
    · have p := Nat.mul_le_mul_left n right
      have q := Nat.mul_le_mul_right m left
      omega
  · omega

theorem firstWitness : 3 * (5+6) = 29+4 ∧ 29+1 = 5*6 := by decide

/- Each block has u+2 vertices, hence four times its deletion
   capacity before rounding is u²−8u. -/
theorem merge (x y d e : Nat)
    (hx : 4*d+8*x ≤ x*x) (hy : 4*e+8*y ≤ y*y) :
    4*(d+e)+8*(x+y) ≤ (x+y)*(x+y) := by
  simp only [Nat.add_mul, Nat.mul_add]
  omega

def feasible (t u : Nat) := 4*(t+1) + 8*u ≤ u*u

theorem collapse (parts : List (Nat × Nat))
    (caps : ∀ item ∈ parts, 4*item.2+8*item.1 ≤ item.1*item.1) :
    4*(parts.map Prod.snd).sum + 8*(parts.map Prod.fst).sum ≤
      (parts.map Prod.fst).sum * (parts.map Prod.fst).sum := by
  induction parts with
  | nil => decide
  | cons item rest ih =>
    have a := caps item (by simp)
    have b := ih (by intro y h; exact caps y (by simp [h]))
    simpa using merge _ _ _ _ a b

theorem robustCost (parts : List (Nat × Nat)) (t cutoff E : Nat)
    (least : ∀ u, feasible t u → cutoff ≤ u)
    (pos : 1 ≤ parts.length)
    (caps : ∀ item ∈ parts, 4*item.2+8*item.1 ≤ item.1*item.1)
    (survives : t+1 ≤ (parts.map Prod.snd).sum)
    (cost : (parts.map Prod.snd).sum + 3*(parts.map Prod.fst).sum +
        parts.length ≤ E) :
    3*(cutoff+2)+t ≤ E+4 ∧
      (3*(cutoff+2)+t = E+4 → parts.length = 1) := by
  have h := collapse parts caps
  have q := least (parts.map Prod.fst).sum (by unfold feasible; omega)
  omega

#print axioms copyMinimum
#print axioms emptyMin
#print axioms rigidBlocks
#print axioms witness
#print axioms bipartite
#print axioms atLeastEleven
#print axioms leastPairs
#print axioms splitEleven
#print axioms completeGrid
#print axioms firstWitness
#print axioms merge
#print axioms collapse
#print axioms robustCost

end StudyGridlimit
