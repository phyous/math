import Std
/-! Algebra for the feedback-edge reduction.
An arbitrary finite list can serve as the signed currents on one shell
or the weighted label copies at one hub. The network construction and
complexity classification remain mathematical arguments in the paper. -/
namespace StudyRadial

theorem layer (xs : List Int) (m : Int) :
    (xs.map (fun x => (x-m)^2)).sum =
    (xs.map (fun x => x^2)).sum - 2*m*xs.sum + xs.length*m^2 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, ih]
    grind

theorem penalty (xs : List Int) (m : Int) (h : xs.sum = xs.length*m) :
    (xs.map (fun x => x^2)).sum =
    xs.length*m^2 + (xs.map (fun x => (x-m)^2)).sum := by
  rw [layer]
  grind

theorem guard (x y z : Int) (hx : -1 ≤ x ∧ x ≤ 1)
    (hy : -1 ≤ y ∧ y ≤ 1)
    (h : x + 2*y - 4*z = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by omega

def moment (xs : List (Int × Int)) (k : Nat) : Int :=
  (xs.map (fun t => t.1*t.2^k)).sum

def spread (xs : List (Int × Int)) (z : Int) : Int :=
  (xs.map (fun t => t.1*(t.2-z)^2)).sum

theorem variance (xs : List (Int × Int)) (z : Int) :
    spread xs z = moment xs 2 - 2*z*moment xs 1 + z^2*moment xs 0 := by
  induction xs with
  | nil => simp [moment,spread]
  | cons t xs ih =>
    simp only [spread, moment, List.map_cons, List.sum_cons] at *
    rw [ih]
    grind

theorem nonneg (xs : List (Int × Int)) (z : Int) (h : ∀ t ∈ xs, 0 < t.1) :
    0 ≤ spread xs z := by
  induction xs with
  | nil => simp [spread]
  | cons t xs ih =>
    have ht := h t (by simp)
    have hs := ih (fun u hu => h u (by simp [hu]))
    have h2 : 0 ≤ (t.2-z)^2 := by
      by_cases H : 0 ≤ t.2-z
      · have aux := Int.mul_nonneg H H
        grind
      · have hn : 0 ≤ -(t.2-z) := by omega
        have aux := Int.mul_nonneg hn hn
        grind
    have term := Int.mul_nonneg (Int.le_of_lt ht) h2
    simp only [spread,List.map_cons,List.sum_cons] at *
    omega

theorem equalCopies (xs : List (Int × Int)) (z : Int)
    (h : ∀ t ∈ xs, 0 < t.1)
    (h1 : moment xs 1 = z*moment xs 0) (h2 : moment xs 2 = z^2*moment xs 0) :
    ∀ t ∈ xs, t.2 = z := by
  have zero : spread xs z = 0 := by rw [variance, h1, h2]; grind
  clear h1 h2
  induction xs with
  | nil => simp
  | cons t xs ih =>
    have ht := h t (by simp)
    have sub : ∀ u ∈ xs, 0 < u.1 := fun u hu => h u (by simp [hu])
    have hs := nonneg xs z sub
    have e : t.1*(t.2-z)^2 + spread xs z = 0 := zero
    have first : t.2=z := by
      apply Classical.byContradiction
      intro hf
      have pos : 0 < (t.2-z)^2 := by
        by_cases H : 0 < t.2-z
        · have aux := Int.mul_pos H H
          grind
        · have hn : 0 < -(t.2-z) := by omega
          have aux := Int.mul_pos hn hn
          grind
      have positive := Int.mul_pos ht pos
      omega
    have rem : spread xs z = 0 := by grind
    intro t' ht'
    rcases List.mem_cons.mp ht' with h' | h'
    · simpa [h']
    · exact ih sub rem t' h'

#print axioms layer
#print axioms penalty
#print axioms guard
#print axioms variance
#print axioms nonneg
#print axioms equalCopies

/- The targets may vary along and across spokes. Equal sums, rather than
   equal layer profiles, cancel the linear terms when the shifts sum to zero. -/
def shiftCost (xs : List Int) (d : Int) :=
  (xs.map fun m => (m+d)^2).sum

theorem shifted (xs : List Int) (d : Int) :
    shiftCost xs d = shiftCost xs 0 + 2*d*xs.sum + xs.length*d^2 := by
  induction xs with
  | nil => simp [shiftCost]
  | cons x t ih =>
    simp only [shiftCost, List.map_cons, List.sum_cons, List.length_cons,
      Int.natCast_add, Int.natCast_one] at *
    grind

def excess (sp : List (List Int × Int)) :=
  (sp.map fun e => shiftCost e.1 e.2 - shiftCost e.1 0).sum

theorem profile_cost (sp : List (List Int × Int)) (l : Nat) (s : Int)
    (h : ∀ e ∈ sp, e.1.length = l ∧ e.1.sum = s) :
    excess sp = 2*s*(sp.map Prod.snd).sum + (l : Int)*(sp.map fun e => e.2^2).sum := by
  induction sp with
  | nil => simp [excess]
  | cons e t ih =>
    have hd := h e (.head _)
    have ht := ih (fun u hu => h u (.tail _ hu))
    simp only [excess, List.map_cons, List.sum_cons] at *
    have he := shifted e.1 e.2
    rw [hd.1, hd.2] at he
    grind

theorem profile_penalty (sp : List (List Int × Int)) (l : Nat) (s : Int)
    (h : ∀ e ∈ sp, e.1.length = l ∧ e.1.sum = s)
    (balance : (sp.map Prod.snd).sum = 0) :
    excess sp = (l : Int)*(sp.map fun e => e.2^2).sum := by
  rw [profile_cost sp l s h, balance]
  simp

theorem detour (a b g : Int) :
    b + (b*(g-1))*a + (a-1)*b = a*b*g := by grind

/-- Two endpoint choices with integer weights preserve the mean and the
    quadratic penalty is exactly the curvature times the product of gaps. -/
theorem round_cost (a l c x p q : Int) :
    q*(a*(x-p)^2+l*(x-p)+c) + p*(a*(x+q)^2+l*(x+q)+c)
    = (p+q)*((a*x^2+l*x+c)+a*p*q) := by grind

theorem gap_bound (p q h : Int) (h₁ : 0 ≤ p+q) (h₂ : p+q ≤ 2*h) :
    p*q ≤ h^2 := by
  have ha : 0 ≤ (p-q)^2 := Int.sq_nonneg _
  have hb := Int.mul_nonneg (show 0 ≤ 2*h-p-q by omega)
      (show 0 ≤ 2*h+p+q by omega)
  grind

#print axioms shifted
#print axioms profile_cost
#print axioms profile_penalty
#print axioms detour
#print axioms round_cost
#print axioms gap_bound
end StudyRadial
