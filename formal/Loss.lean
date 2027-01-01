import Std

namespace StudyLoss

/- Scalar charging for signed allocations. The grid is in integer units and
   repeated values in the sample represent arbitrary rational weights.
   The only constraint on allocation increments comes from neighboring
   incentive inequalities at integer types. -/
def sale (p t : Nat) := if p ≤ t then p else 0

def take (xs : List Nat) (f : Nat → Nat) := (xs.map f).sum

def layers (a : Nat → Int) : Nat → Nat → Nat
  | 0, _ => 0
  | k+1, t => layers a k t + ((a (k+1)).toNat - (a k).toNat) * sale (k+1) t

theorem affineSum (xs : List Nat) (f g : Nat → Nat) (c : Nat) :
    take xs (fun t => f t + c * g t) = take xs f + c * take xs g := by
  induction xs with
  | nil => simp [take]
  | cons x xs ih =>
    simp only [take, List.map_cons, List.sum_cons, Nat.mul_add] at *
    omega

theorem enoughLayers (a : Nat → Int) (k t : Nat) (ht : t ≤ k) :
    layers a k t = layers a t t := by
  induction k with
  | zero =>
    have h : t = 0 := by omega
    rw [h]
  | succ n ih =>
    by_cases h : t = n+1
    · rw [h]
    · have hn : ¬ n+1 ≤ t := by omega
      rw [layers, ih (by omega)]
      simp [sale, hn]

theorem allSold (a : Nat → Int) (k t : Nat) (ht : k ≤ t) :
    layers a k t = layers a k k := by
  induction k generalizing t with
  | zero => rfl
  | succ n ih =>
    simp only [layers]
    rw [ih t (by omega), ih (n+1) (by omega)]
    simp [sale, ht]

theorem diagonal (a : Nat → Int) (u : Nat → Nat)
    (low : ∀ k : Nat, (u k : Int) + a k ≤ (u (k+1) : Int))
    (high : ∀ k : Nat, (u (k+1) : Int) ≤ (u k : Int) + a (k+1))
    (t : Nat) :
    (a t).toNat * t ≤ u t + layers a t t := by
  induction t with
  | zero => simp
  | succ n ih =>
    have l := low n
    have h := high n
    have step : (a n).toNat ≤ (a (n+1)).toNat := by omega
    have split : (a (n+1)).toNat * (n+1) =
        (a n).toNat * n + (a n).toNat +
        ((a (n+1)).toNat - (a n).toNat) * (n+1) := by
      rw [← Nat.mul_succ, ← Nat.add_mul, Nat.add_sub_of_le step]
    rw [layers, allSold a n (n+1) (by omega), sale, ite_eq_left (Nat.le_refl _)]
    by_cases hn : 0 ≤ a n
    · omega
    · have eq : (a n).toNat = 0 := by omega
      rw [eq, Nat.zero_mul] at split
      rw [eq]
      omega

theorem scalarCharge (a : Nat → Int) (u : Nat → Nat)
    (low : ∀ k : Nat, (u k : Int) + a k ≤ (u (k+1) : Int))
    (high : ∀ k : Nat, (u (k+1) : Int) ≤ (u k : Int) + a (k+1))
    (n t : Nat) (ht : t ≤ n) :
    (a t * t - u t).toNat ≤ layers a n t := by
  rw [enoughLayers a n t ht]
  have d := diagonal a u low high t
  by_cases hn : 0 ≤ a t
  · have p : (a t * (t : Int)).toNat = (a t).toNat * t := by
      rw [Int.toNat_mul hn (by omega)]
      simp
    omega
  · have p : a t * (t : Int) ≤ 0 :=
      Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
    omega

theorem expectedLayers (xs : List Nat) (a : Nat → Int)
    (ma : ∀ k, (a k).toNat ≤ (a (k+1)).toNat)
    (r : Nat) (rev : ∀ p, take xs (sale p) ≤ r)
    (n : Nat) : take xs (layers a n) ≤ (a n).toNat * r := by
  induction n with
  | zero =>
    have zeroeq : take xs (layers a 0) = 0 := by
      clear rev
      induction xs with
      | nil => rfl
      | cons x xs ih =>
        simp only [take, List.map_cons, List.sum_cons, layers] at *
        omega
    omega
  | succ k ih =>
    let c := (a (k+1)).toNat - (a k).toNat
    have h : layers a (k+1) = fun t => layers a k t + c * sale (k+1) t := by
      funext t; rfl
    rw [h, affineSum]
    apply Nat.le_trans (Nat.add_le_add ih (Nat.mul_le_mul_left c (rev (k+1))))
    rw [← Nat.add_mul, Nat.add_sub_of_le (ma k)]
    exact Nat.le_refl _

theorem aggregate (xs : List Nat) (f g : Nat → Nat)
    (bound : ∀ t ∈ xs, f t ≤ g t) : take xs f ≤ take xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    exact Nat.add_le_add (bound x (by simp)) (ih (fun t h => bound t (by simp [h])))

theorem signedScalarRevenue (xs : List Nat) (a : Nat → Int) (u : Nat → Nat)
    (low : ∀ k : Nat, (u k : Int) + a k ≤ (u (k+1) : Int))
    (high : ∀ k : Nat, (u (k+1) : Int) ≤ (u k : Int) + a (k+1))
    (n : Nat) (ht : ∀ t ∈ xs, t ≤ n)
    (e : Nat) (ceiling : a n ≤ (e : Int))
    (r : Nat) (rev : ∀ p, take xs (sale p) ≤ r) :
    take xs (fun t => (a t * t - u t).toNat) ≤ e * r := by
  have ma : ∀ k, (a k).toNat ≤ (a (k+1)).toNat := by
    intro k
    have l := low k
    have h := high k
    omega
  have ha : (a n).toNat ≤ e := by omega
  apply Nat.le_trans _ (Nat.mul_le_mul_right r ha)
  apply Nat.le_trans _ (expectedLayers xs a ma r rev n)
  exact aggregate _ _ _ (fun t h => scalarCharge a u low high n t (ht t h))

/- Holding all other item caps fixed, the only varying portion of the residual
   is min((v-c)₊, M), with M the largest other excess. Pairs are sample
   values and those other maxima. All revenues are scaled by sample size. -/

def capped (s : List (Nat × Nat)) (c : Nat) :=
  (s.map (fun p => min p.1 c)).sum

def remaining (s : List (Nat × Nat)) (c : Nat) :=
  (s.map (fun p => min (p.1 - c) p.2)).sum

theorem capMotion (s : List (Nat × Nat)) (c d : Nat) (h : c ≤ d) :
    remaining s d ≤ remaining s c ∧
    capped s c + remaining s c ≤ capped s d + remaining s d := by
  induction s with
  | nil => simp [capped, remaining]
  | cons x xs ih =>
    simp only [capped, remaining, List.map_cons, List.sum_cons] at *
    omega

theorem optimalCap (s : List (Nat × Nat)) (r c d : Nat) (h : capped s c = r) :
    max r (capped s c) + remaining s c ≤ max r (capped s d) + remaining s d := by
  by_cases ord : c ≤ d
  · have b := capMotion s c d ord
    omega
  · have b := capMotion s d c (by omega)
    omega

#print axioms affineSum
#print axioms enoughLayers
#print axioms allSold
#print axioms diagonal
#print axioms scalarCharge
#print axioms expectedLayers
#print axioms aggregate
#print axioms signedScalarRevenue
#print axioms capMotion
#print axioms optimalCap

end StudyLoss
